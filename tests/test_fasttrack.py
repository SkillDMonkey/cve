"""End-to-end tests on a synthetic kernel history.

    master:        base ─ A ─ B ─ C ─ D ─ E                (fixes for CVE-1..4, 6)
    linux-6.18.y:  base ─ rework(baz, adapt) ─ B' ─ "Linux 6.18.2"

    CVE-1  A  unfixed, applies unchanged              → mainline pick
    CVE-2  B  fixed in 6.18.2 (= head)                → nothing to do
    CVE-3  C  unfixed, stable reworked the same lines → needs backport (Claude case)
    CVE-4  D  unfixed, queued in stable-queue         → stable-queue patch
    CVE-5  -  fixed in mainline 6.17                  → not affected
    CVE-6  E  unfixed, context differs nearby         → strict: needs backport; --adapt: 3-way ok
"""

from __future__ import annotations

import json
import os
import re
import stat
import subprocess
import tempfile
import unittest
import unittest.mock
from pathlib import Path

from fasttrack import build, built, cli, emit, engine, followups, incident, queue, sync, vulns
from fasttrack.queue import load_queue


def sh(cwd, *args, input=None):
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, input=input).stdout


def sh_bytes(cwd, *args):
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True).stdout


def commit(repo, msg, **files):
    for name, body in files.items():
        (repo / name).write_text(body)
    sh(repo, "git", "add", "-A")
    sh(repo, "git", "commit", "-q", "-m", msg)
    return sh(repo, "git", "rev-parse", "HEAD").strip()


def makefile(sub):
    return f"VERSION = 6\nPATCHLEVEL = 18\nSUBLEVEL = {sub}\nEXTRAVERSION =\n"


def lines(tag, n=12):
    return "".join(f"{tag} line {i}\n" for i in range(n))


def fix(tag, *subs):
    body = lines(tag)
    for a, b in subs:
        body = body.replace(a, b)
    return body


AFFECTED = [{"version": "5.10", "status": "affected"},
            {"version": "0", "lessThan": "5.10", "status": "unaffected", "versionType": "semver"},
            {"version": "6.19-rc3", "lessThanOrEqual": "*", "status": "unaffected",
             "versionType": "original_commit_for_fix"}]


class Fixture(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        r = self.repo = self.tmp / "linux"
        r.mkdir()
        sh(r, "git", "init", "-q", "-b", "master")
        sh(r, "git", "config", "user.email", "t@t")
        sh(r, "git", "config", "user.name", "t")
        self.rc1 = commit(r, "Linux 6.18-rc1", Makefile=makefile(0))
        base = commit(r, "base", Makefile=makefile(0), **{f"{t}.c": lines(t) for t in
                                                         ("foo", "bar", "baz", "qux", "adapt")})
        self.A = commit(r, "foo: fix overflow", **{"foo.c": fix("foo", ("foo line 6", "foo line 6 FIXED"))})
        self.B = commit(r, "bar: fix uaf", **{"bar.c": fix("bar", ("bar line 6", "bar line 6 FIXED"))})
        self.C = commit(r, "baz: fix race", **{"baz.c": fix("baz", ("baz line 6", "baz line 6 FIXED"))})
        self.D = commit(r, "qux: fix leak", **{"qux.c": fix("qux", ("qux line 6", "qux line 6 FIXED"))})
        self.E = commit(r, "adapt: fix bounds", **{"adapt.c": fix("adapt", ("adapt line 6", "adapt line 6 FIXED"))})

        sh(r, "git", "checkout", "-q", "-b", "linux-6.18.y", base)
        commit(r, "stable-only rework", **{
            "baz.c": fix("baz", ("baz line 5", "baz line 5 REWORKED"), ("baz line 6", "baz line 6 REWORKED")),
            "adapt.c": fix("adapt", ("adapt line 3", "adapt line 3 STABLE"))})
        sh(r, "git", "cherry-pick", self.B)
        commit(r, "Linux 6.18.2", Makefile=makefile(2))
        sh(r, "git", "checkout", "-q", "master")

        q = self.tmp / "data" / "stable-queue" / "queue-6.18"
        q.mkdir(parents=True)
        patch_d = sh(r, "git", "format-patch", "-1", "--stdout", self.D)
        (q / "qux-fix-leak.patch").write_text(patch_d.replace("\n\n", f"\n\ncommit {self.D} upstream.\n\n", 1))
        (q / "unrelated.patch").write_text("Subject: [PATCH] misc: tidy\n\ncommit " + "e" * 40 + " upstream.\n")
        (q / "series").write_text("qux-fix-leak.patch\nunrelated.patch\n")

        pub = self.tmp / "data" / "vulns" / "cve" / "published" / "2026"
        pub.mkdir(parents=True)

        def rec(cve, sha, versions):
            body = {"cveMetadata": {"cveId": cve}, "containers": {"cna": {
                "title": cve + " title", "descriptions": [{"lang": "en", "value": cve + " description"}],
                "affected": [{"product": "Linux", "vendor": "Linux", "versions": versions}]}}}
            (pub / f"{cve}.json").write_text(json.dumps(body))
            (pub / f"{cve}.sha1").write_text(sha + "\n")

        rec("CVE-2026-0001", self.A, AFFECTED)
        rec("CVE-2026-0002", self.B, AFFECTED + [
            {"version": "6.18.2", "lessThanOrEqual": "6.18.*", "status": "unaffected", "versionType": "semver"}])
        rec("CVE-2026-0003", self.C, AFFECTED)
        rec("CVE-2026-0004", self.D, AFFECTED)
        rec("CVE-2026-0005", "f" * 40, [{"version": "5.10", "status": "affected"},
                                        {"version": "6.17", "lessThanOrEqual": "*", "status": "unaffected",
                                         "versionType": "original_commit_for_fix"}])
        rec("CVE-2026-0006", self.E, AFFECTED)
        self.data = self.tmp / "data"
        self.records = list(vulns.iter_records(self.data / "vulns"))

        # the data layout `fasttrack sync` produces: bare mirror with remote-tracking refs
        sh(self.tmp, "git", "clone", "-q", "--bare", str(r), str(self.data / "linux"))
        sh(self.tmp, "git", "-C", str(self.data / "linux"), "fetch", "-q", str(r),
           "+refs/heads/master:refs/remotes/origin/master",
           "+refs/heads/linux-6.18.y:refs/remotes/origin/linux-6.18.y")
        self.cfg = self.tmp / "fasttrack.yaml"
        self.out = self.tmp / "out"
        self.cfg.write_text(f"series: ['6.18']\ndata: {self.data}\nout: {self.out}\ncve_since_year: 2020\n")

    def run_618(self, kev=None, mode="cve"):
        return engine.run_series(self.repo, (6, 18), self.records, self.data / "stable-queue",
                                 kev or {}, {"6.18": "6.18.2"}, queue_mode=mode, remote="none")

    def resolve(self, cve, adapt=False, commits=None):
        rec = vulns.find(self.data / "vulns", cve)
        return incident.resolve(self.data / "linux", (6, 18), cve, commits or (rec.fix_commits if rec else []),
                                rec, self.data / "stable-queue", adapt=adapt)


class TestVulns(Fixture):
    def test_status_per_series(self):
        by = {r.cve: r for r in self.records}
        self.assertEqual(by["CVE-2026-0001"].status((6, 18))[0], "unfixed")
        self.assertEqual(by["CVE-2026-0002"].status((6, 18)), ("fixed-in", (6, 18, 2, 99)))
        self.assertEqual(by["CVE-2026-0005"].status((6, 18))[0], "unaffected")
        self.assertEqual(by["CVE-2026-0001"].status((5, 4))[0], "unaffected")
        self.assertEqual(by["CVE-2026-0001"].status((7, 3))[0], "unaffected")
        self.assertEqual(by["CVE-2026-0001"].description, "CVE-2026-0001 description")

    def test_split_entries(self):
        # Real records: git ranges first, the mainline fix version in a second entry.
        p = self.tmp / "CVE-2024-26670.json"
        p.write_text(json.dumps({"containers": {"cna": {"affected": [
            {"product": "Linux", "versions": [
                {"version": "a" * 40, "lessThan": "b" * 40, "status": "affected", "versionType": "git"},
                {"version": "6.1.57", "lessThan": "6.2", "status": "affected", "versionType": "semver"}]},
            {"product": "Linux", "versions": [
                {"version": "6.6", "status": "affected"},
                {"version": "6.8", "lessThanOrEqual": "*", "status": "unaffected",
                 "versionType": "original_commit_for_fix"}]}]}}}))
        self.assertEqual(vulns.parse_record(p).status((6, 18))[0], "unaffected")
        # Bug added in 6.6, but stable took it into 6.1.57 and has no 6.1 fix.
        self.assertEqual(vulns.parse_record(p).status((6, 1))[0], "unfixed")
        self.assertEqual(vulns.parse_record(p).status((5, 15))[0], "unaffected")

    def test_stable_backport_by_reference(self):
        # stable carries C under its own content; only the message names C
        sh(self.repo, "git", "checkout", "-q", "linux-6.18.y")
        commit(self.repo, f"baz: fix race\n\ncommit {self.C} upstream.",
               **{"baz.c": fix("baz", ("baz line 5", "baz line 5 REWORKED"), ("baz line 6", "baz line 6 OWN FIX"))})
        sh(self.repo, "git", "checkout", "-q", "master")
        c = {c.upstream: c for c in self.run_618().candidates}[self.C]
        self.assertEqual(c.verdict, engine.PRESENT)
        self.assertIn("stable backport", c.reason)

    def test_stable_backport_reverted(self):
        # stable took C under its own content, then reverted it: C is not carried
        from fasttrack import gitutil
        own_fix = fix("baz", ("baz line 5", "baz line 5 REWORKED"), ("baz line 6", "baz line 6 OWN FIX"))
        reworked = fix("baz", ("baz line 5", "baz line 5 REWORKED"), ("baz line 6", "baz line 6 REWORKED"))
        sh(self.repo, "git", "checkout", "-q", "linux-6.18.y")
        own = commit(self.repo, f"baz: fix race\n\ncommit {self.C} upstream.", **{"baz.c": own_fix})
        self.assertEqual(gitutil.stable_backports(self.repo, own).get(self.C), own)
        rev = commit(self.repo, f"Revert \"baz: fix race\"\n\nThis reverts commit {own}.\n\nIt does not build here.",
                     **{"baz.c": reworked})
        self.assertNotIn(self.C, gitutil.stable_backports(self.repo, rev))
        # the revert is reverted: the backport is carried again
        again = commit(self.repo, f"Revert \"Revert \"baz: fix race\"\"\n\nThis reverts commit {rev}.",
                       **{"baz.c": own_fix})
        self.assertEqual(gitutil.stable_backports(self.repo, again).get(self.C), own)
        # the usual stable wording repeats the upstream reference at the start of a line:
        # the revert is not a backport of C
        named = commit(self.repo, f"Revert \"baz: fix race\"\n\nThis reverts commit {own} which is\n"
                                  f"commit {self.C} upstream.\n\nIt breaks the build.", **{"baz.c": reworked})
        self.assertNotIn(self.C, gitutil.stable_backports(self.repo, named))
        c = {c.upstream: c for c in self.run_618().candidates}[self.C]
        self.assertEqual(c.verdict, engine.CONFLICT)
        # a revert written by hand abbreviates the sha
        back = commit(self.repo, f"Revert \"Revert \"baz: fix race\"\"\n\nThis reverts commit {named[:12]} "
                                 f"(\"Revert \"baz: fix race\"\").", **{"baz.c": own_fix})
        self.assertEqual(gitutil.stable_backports(self.repo, back).get(self.C), own)
        sh(self.repo, "git", "checkout", "-q", "master")

    def test_stable_backport_applied_twice_one_reverted(self):
        # stable applied C twice and reverted the second copy: the first one still carries it
        from fasttrack import gitutil
        sh(self.repo, "git", "checkout", "-q", "linux-6.18.y")
        body = fix("baz", ("baz line 5", "baz line 5 REWORKED"), ("baz line 6", "baz line 6 OWN FIX"))
        first = commit(self.repo, f"baz: fix race\n\ncommit {self.C} upstream.", **{"baz.c": body})
        second = commit(self.repo, f"baz: fix race\n\ncommit {self.C} upstream.", **{"baz.c": body + "again\n"})
        rev = commit(self.repo, f"Revert \"baz: fix race\"\n\nThis reverts commit {second} which is\n"
                                f"commit {self.C} upstream.\n\nIt was applied twice.", **{"baz.c": body})
        self.assertEqual(gitutil.stable_backports(self.repo, rev).get(self.C), first)
        sh(self.repo, "git", "checkout", "-q", "master")

    def test_stable_backport_of_an_upstream_revert(self):
        # stable backports the upstream commit that reverts C: that commit is carried, like any backport
        from fasttrack import gitutil
        undo = commit(self.repo, f"Revert \"baz: fix race\"\n\nThis reverts commit {self.C}.",
                      **{"baz.c": lines("baz")})
        sh(self.repo, "git", "checkout", "-q", "linux-6.18.y")
        own = commit(self.repo, f"Revert \"baz: fix race\"\n\ncommit {undo} upstream.\n\n"
                                f"This reverts commit {self.C}.", **{"baz.c": lines("baz") + "x\n"})
        self.assertEqual(gitutil.stable_backports(self.repo, own).get(undo), own)
        sh(self.repo, "git", "checkout", "-q", "master")

    def test_other_arch(self):
        arches = ["arm", "arm64", "riscv", "x86"]
        self.assertTrue(engine.other_arch(["arch/s390/kernel/a.c", "arch/parisc/b.c"], arches))
        self.assertFalse(engine.other_arch(["arch/s390/a.c", "mm/b.c"], arches))
        self.assertFalse(engine.other_arch(["arch/arm64/a.c"], arches))
        self.assertFalse(engine.other_arch(["arch/s390/a.c"], None))

    def test_claude_cost(self):
        (self.tmp / "claude.log").write_text('$ claude -p\n\n{"type": "result", "total_cost_usd": 1.234}\n')
        self.assertAlmostEqual(incident.claude_cost(self.tmp), 1.234)

    def test_find(self):
        self.assertEqual(vulns.find(self.data / "vulns", "cve-2026-0003").fix_commits, [self.C])
        self.assertIsNone(vulns.find(self.data / "vulns", "CVE-2026-9999"))


class TestBuilt(Fixture):
    """Low priority for fixes in code no Armbian config builds (built-files/, scripts/built-files.py)."""

    def lists(self, built_files=("adapt.c", "foo.c"), complete=True, failed=()):
        import lzma
        d = self.out / "built-files"
        d.mkdir(parents=True, exist_ok=True)
        (d / "6.18--linux-x-current--arm64.txt.xz").write_bytes(lzma.compress("".join(f + "\n" for f in built_files).encode()))
        (d / "index.json").write_text(json.dumps({"series": {"6.18": {"configs": ["linux-x-current--arm64"],
                                                                       "complete": complete}},
                                                  "failed_dumps": list(failed)}))
        return d

    def run_with(self, d):
        return engine.run_series(self.repo, (6, 18), self.records, self.data / "stable-queue", {}, {"6.18": "6.18.2"},
                                 remote="none", built_root=d)

    def test_needs_backport_in_code_no_config_builds_is_low_priority_and_stays_open(self):
        res = self.run_with(self.lists())
        v = {c.upstream: c for c in res.candidates}
        self.assertEqual((v[self.C].verdict, v[self.C].priority), (engine.CONFLICT, built.LOW))     # baz.c: not built
        self.assertIn("baz.c: not compiled or included", v[self.C].priority_reason)
        self.assertEqual(v[self.E].priority, "")                                                  # adapt.c: built
        rows = {r["upstream"]: r for r in emit.unpatched([res])}
        self.assertEqual(rows[self.C]["priority"], "low")                                         # still open
        self.assertNotIn("priority", rows[self.E])
        self.assertEqual(emit.index([res])["CVE-2026-0003"]["6.18"][0]["status"], "low-priority")
        self.assertIn("### Needs a backport, low priority (no Armbian config builds the code) (1)", emit.report([res], []))
        # --unpatched: low priority last
        p = self.tmp / "unpatched.json"
        p.write_text(json.dumps(emit.unpatched([res])))
        self.assertEqual(list(incident.load_unpatched(p)), ["CVE-2026-0006", "CVE-2026-0003"])
        # reviewed low priority: adapt.c is built, but review found the defect only in baz.c, which no config builds
        d = self.out / "built-files"
        mark = {"outcome": "unpatched", "priority": "low", "priority_files": ["baz.c"],
                "priority_reason": "the defect is only in baz.c, which no config builds"}
        attempts = {"CVE-2026-0006": {"6.18": dict(mark)}}
        v[self.E].cves.append("CVE-2026-0007")   # a second CVE without the mark keeps the fix at normal priority
        self.assertEqual((built.mark_reviewed([res], attempts, self.repo, d), v[self.E].priority), (0, ""))
        v[self.E].cves.remove("CVE-2026-0007")
        attempts["CVE-2026-0006"]["6.18"]["priority_files"] = []            # a mark without files has no effect
        self.assertEqual(built.mark_reviewed([res], attempts, self.repo, d), 0)
        attempts["CVE-2026-0006"]["6.18"]["priority_files"] = ["adapt.c"]   # a config builds that file: no effect
        self.assertEqual(built.mark_reviewed([res], attempts, self.repo, d), 0)
        self.assertEqual(built.mark_reviewed([res], {"CVE-2026-0006": {"6.18": dict(mark)}}, self.repo), 0)  # no lists
        attempts["CVE-2026-0006"]["6.18"] = dict(mark)
        self.assertEqual(built.mark_reviewed([res], attempts, self.repo, d), 1)
        self.assertEqual((v[self.E].priority, v[self.E].priority_reason),
                         (built.LOW, "the defect is only in baz.c, which no config builds"))
        self.assertEqual({r["upstream"]: r for r in emit.unpatched([res])}[self.E]["priority"], "low")  # still open
        self.assertEqual(built.mark_reviewed([res], attempts, self.repo, d), 0)                        # once
        # a later config builds baz.c: the next run leaves the fix at normal priority
        res = self.run_with(self.lists(built_files=("adapt.c", "foo.c", "baz.c")))
        v = {c.upstream: c for c in res.candidates}
        self.assertEqual((built.mark_reviewed([res], attempts, self.repo, d), v[self.E].priority), (0, ""))

    def test_no_marking_without_complete_lists(self):
        for d in (self.lists(complete=False), self.lists(failed=["board edge"]), self.tmp / "nothing"):
            self.assertTrue(all(c.priority == "" for c in self.run_with(d).candidates))
        self.assertIsNone(built.load(self.tmp / "nothing", "6.18"))

    def test_headers_count_when_a_built_source_includes_them(self):
        commit(self.repo, "headers", **{"inc.h": "int x;\n", "lone.h": "int y;\n",
                                        "foo.c": lines("foo") + '#include "inc.h"\n', "Kconfig": "config X\n"})
        ref = sh(self.repo, "git", "rev-parse", "HEAD").strip()
        b = built.Built("6.18", {"foo.c"}, ["linux-x-current--arm64"], {"arm64"}, {"patched.h"})
        self.assertIsNone(b.not_built(self.repo, ref, ["inc.h"]))                    # foo.c includes it
        self.assertIn("lone.h", b.not_built(self.repo, ref, ["lone.h"]))
        self.assertIsNone(b.not_built(self.repo, ref, ["Kconfig"]))                  # not a source: we cannot tell
        self.assertIsNone(b.not_built(self.repo, ref, ["drv/patched.h"]))            # an Armbian patch includes it
        self.assertIn("arch s390", b.not_built(self.repo, ref, ["arch/s390/a.c", "lone.h"]))
        self.assertIsNone(b.not_built(self.repo, ref, ["Documentation/a.rst"]))
        self.assertIsNone(b.not_built(self.repo, ref, ["include/linux/new_in_mainline.h"]))  # not in the series

    def test_built_files_script_remakes_only_changed_configs(self):
        import importlib.util
        import lzma
        spec = importlib.util.spec_from_file_location("built_files", Path(__file__).resolve().parent.parent / "scripts" / "built-files.py")
        bf = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(bf)
        up = self.tmp / "armbian-build"
        (up / "config" / "kernel").mkdir(parents=True)
        (up / "patch" / "kernel" / "x").mkdir(parents=True)
        sh(up, "git", "init", "-q", "-b", "main")
        sh(up, "git", "config", "user.email", "t@t")
        sh(up, "git", "config", "user.name", "t")
        (up / "patch" / "kernel" / "x" / "a.patch").write_text('+#include <linux/armbian.h>\n')
        commit(up, "base", **{"config/kernel/linux-a-current.config": "A=y\n", "config/kernel/linux-b-edge.config": "B=y\n"})
        work, out = self.tmp / "work", self.tmp / "bf"
        sh(self.tmp, "git", "clone", "-q", str(up), str(work / "build"))
        targets = {("6.18", "linux-a-current", "arm64"): ("board-a", "current"), ("7.3", "linux-b-edge", "armhf"): ("board-b", "edge")}
        made = []

        def make(w, tfile):
            for line in tfile.read_text().splitlines():
                s, c, a, *_ = line.split()
                made.append(c)
                (w / "lists" / f"{s}--{c}--{a}.txt").write_text("drv/a.c\n")
                (w / "lists" / f"{s}--{c}--{a}.config").write_text(f"CONFIG_{c[6]}=y\n".upper())
                (w / "lists" / f"{s}--{c}--{a}.build").write_text(f"kernel={s}.9\narch=arm64\ncross_compile=aarch64-linux-gnu-\npatching=3 applied; 0 with problems\n")
                (w / "build" / "config" / "kernel" / f"{c}.config").write_text("REWRITTEN\n")   # the framework does this

        bases = {"6.18": "b618", "7.3": "b73"}
        failed = []
        with unittest.mock.patch.object(bf, "inventory", lambda *a: (targets, failed)), \
             unittest.mock.patch.object(bf, "load_entries", lambda s: []), \
             unittest.mock.patch.object(bf, "weekly_patches", lambda s: bases[s]), \
             unittest.mock.patch.object(bf, "series_from_config", lambda: ["6.18", "7.3"]):
            r = bf.update(work, out, make_lists=make)
            self.assertEqual((r["made"], made), (["6.18--linux-a-current--arm64", "7.3--linux-b-edge--armhf"], ["linux-a-current", "linux-b-edge"]))
            self.assertEqual(sh(work / "build", "git", "status", "--short"), "")
            commit(up, "b changes", **{"config/kernel/linux-b-edge.config": "B=m\n"})
            made.clear()
            self.assertEqual(bf.update(work, out, dry_run=True)["remake"], ["7.3--linux-b-edge--armhf"])
            r = bf.update(work, out, make_lists=make)
            self.assertEqual(made, ["linux-b-edge"])
            # weekly moved 6.18 to another kernel: its lists are made again, 7.3's are not
            bases["6.18"] = "c618"
            made.clear()
            bf.update(work, out, make_lists=make)
            self.assertEqual(made, ["linux-a-current"])
            # a list from a vendor tree does not follow the weekly patches, it follows the tree
            targets[("6.18", "linux-v-vendor", "arm64")] = ("board-v", "vendor", "github.com/vendor/linux branch:v1")
            commit(up, "vendor config", **{"config/kernel/linux-v-vendor.config": "V=y\n"})
            made.clear()
            bf.update(work, out, make_lists=make)
            self.assertEqual(made, ["linux-v-vendor"])
            bases["6.18"] = "d618"
            made.clear()
            bf.update(work, out, make_lists=make)
            self.assertEqual(made, ["linux-a-current"])
            targets[("6.18", "linux-v-vendor", "arm64")] = ("board-v", "vendor", "github.com/vendor/linux branch:v2")
            self.assertEqual(bf.update(work, out, dry_run=True)["remake"], ["6.18--linux-v-vendor--arm64"])
            made.clear()
            bf.update(work, out, make_lists=make)
            self.assertEqual(made, ["linux-v-vendor"])
            lv = json.loads((out / "index.json").read_text())["lists"]["6.18--linux-v-vendor--arm64"]
            self.assertEqual((lv["tree"], lv["weekly_patches"]), ("github.com/vendor/linux branch:v2", ""))
            # next to each list: the full config it was made with, and the facts of that build in the index
            self.assertEqual(lzma.decompress((out / "6.18--linux-v-vendor--arm64.config.xz").read_bytes()), b"CONFIG_V=Y\n")
            self.assertEqual(lv["build"], {"kernel": "6.18.9", "arch": "arm64", "cross_compile": "aarch64-linux-gnu-",
                                           "patching": "3 applied; 0 with problems"})
            # a list made before the full configs were published has no .config.xz: it is made again
            (out / "6.18--linux-a-current--arm64.config.xz").unlink()
            self.assertEqual(bf.update(work, out, dry_run=True)["remake"], ["6.18--linux-a-current--arm64"])
            made.clear()
            bf.update(work, out, make_lists=make)
            self.assertEqual(made, ["linux-a-current"])
            self.assertTrue((out / "6.18--linux-a-current--arm64.config.xz").exists())
            del targets[("6.18", "linux-v-vendor", "arm64")]
            bf.update(work, out, make_lists=make)
            self.assertFalse((out / "6.18--linux-v-vendor--arm64.config.xz").exists())   # gone with its list
            # a board stops giving its config while another board still covers the target: no list changes,
            # but the index is published again, without complete series; and again when the dump comes back
            self.assertFalse(bf.update(work, out, dry_run=True)["failed_changed"])
            failed.append("board-c edge")
            r = bf.update(work, out, dry_run=True)
            self.assertEqual((r["remake"], r["gone"], r["failed_changed"]), ([], [], True))
            bf.update(work, out, make_lists=make)
            idx = json.loads((out / "index.json").read_text())
            self.assertEqual((idx["failed_dumps"], idx["series"]["7.3"]["complete"]), (["board-c edge"], False))
            self.assertIsNone(built.load(out, "7.3"))
            self.assertFalse(bf.update(work, out, dry_run=True)["failed_changed"])
            failed.clear()
            self.assertTrue(bf.update(work, out, dry_run=True)["failed_changed"])
            bf.update(work, out, make_lists=make)
            self.assertFalse(bf.update(work, out, dry_run=True)["failed_changed"])
        idx = json.loads((out / "index.json").read_text())
        self.assertTrue(idx["series"]["7.3"]["complete"])
        self.assertEqual((out / "armbian-includes.txt").read_text(), "armbian.h\n")
        b = built.load(out, "7.3")
        self.assertEqual((b.files, b.arches), ({"drv/a.c"}, {"arm"}))
        self.assertEqual((idx["weekly_patches"], idx["lists"]["6.18--linux-a-current--arm64"]["weekly_patches"]),
                         ({"6.18": "d618", "7.3": "b73"}, "d618"))

    def test_built_files_inventory_from_image_info(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("built_files", Path(__file__).resolve().parent.parent / "scripts" / "built-files.py")
        bf = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(bf)
        stable = "https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git"

        def entry(board, branch, ok=True, **out):
            return {"config_ok": ok, "in": {"vars": {"BOARD": board, "BRANCH": branch}}, "out": out}

        f = self.tmp / "image-info.json"
        f.write_text(json.dumps([
            entry("a", "current", KERNELSOURCE=stable, KERNEL_MAJOR_MINOR="6.18", LINUXCONFIG="linux-x-current", ARCH="arm64"),
            entry("b", "current", KERNELSOURCE=stable, KERNEL_MAJOR_MINOR="6.18", LINUXCONFIG="linux-x-current", ARCH="arm64"),
            entry("c", "vendor", KERNELSOURCE="https://github.com/vendor/linux", KERNELBRANCH="branch:rk-6.1",
                  KERNEL_MAJOR_MINOR="6.1", LINUXCONFIG="linux-v", ARCH="arm64"),
            entry("d", "edge", KERNELSOURCE=stable, KERNEL_MAJOR_MINOR="7.4", LINUXCONFIG="linux-y-edge", ARCH="arm64"),
            entry("e", "edge", ok=False)]))
        targets, failed = bf.inventory(["6.18", "6.1"], str(f))
        # 6.1 is built only from a vendor tree: it is a target too, with its tree
        self.assertEqual(targets, {("6.1", "linux-v", "arm64"): ("c", "vendor", "github.com/vendor/linux branch:rk-6.1"),
                                   ("6.18", "linux-x-current", "arm64"): ("a", "current", "")})
        self.assertEqual(failed, ["e edge"])
        # the map counts every config file: with a list, on a series not followed, used by no board
        build = self.tmp / "b"
        (build / "config" / "kernel").mkdir(parents=True)
        for c in ("linux-x-current", "linux-v", "linux-y-edge", "linux-unused"):
            (build / "config" / "kernel" / f"{c}.config").write_text("")
        m = bf.config_map(["6.18", "6.1"], bf.load_entries(str(f)), build, {"6.18--linux-x-current--arm64": {}})
        for line in ("| files in `config/kernel/` | 4 |", "| used by at least one board | 3 |", "| with a list of built files | 1 |",
                     "| 6.1 | `linux-v` | arm64 | vendor/linux rk-6.1 | 1 | **missing** |",
                     "| 6.18 | `linux-x-current` | arm64 | stable | 2 | yes |", "| 7.4 | `linux-y-edge` | arm64 | stable | 1 |",
                     "`linux-unused`"):
            self.assertIn(line, m)
        # a list made with its full config links it; one made before does not
        self.assertIn("| 6.18 | `linux-x-current` | arm64 | stable | 2 | yes |  |", m)
        m = bf.config_map(["6.18", "6.1"], bf.load_entries(str(f)), build, {"6.18--linux-x-current--arm64": {"build": {"kernel": "6.18.9"}}})
        self.assertIn("| 6.18 | `linux-x-current` | arm64 | stable | 2 | yes | [config](6.18--linux-x-current--arm64.config.xz) |", m)


class TestConfigProfile(unittest.TestCase):
    """scripts/config-profile.py: the hardening failures of the full configs, sorted into the Armbian profile."""

    def test_categories_and_cache(self):
        import importlib.util
        import lzma
        spec = importlib.util.spec_from_file_location("config_profile", Path(__file__).resolve().parent.parent / "scripts" / "config-profile.py")
        cp = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cp)
        self.assertEqual([cp.family(c) for c in ("linux-rockchip64-current", "linux-k3-beagle-vendor-rt", "linux-uefi-x86-cloud",
                                                 "linux-rk35xx-vendor-next", "linux-uefi-arm64-dt-edge")],
                         ["rockchip64", "k3-beagle", "uefi-x86", "rk35xx", "uefi-arm64-dt"])
        fails = {"6.18--linux-a-current--arm64": "A B C L", "7.3--linux-a-edge--arm64": "A B C M",
                 "6.18--linux-b-current--arm64": "A C M", "6.18--linux-d-current--arm64": "A C", "6.18--linux-c-current--armhf": "A"}
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            # b-current has L as "is not set": the 6.18.9 arm64 kernel has L, so on a-current it is left out by a dependency
            head = {"6.18": "6.18.9", "7.3": "7.3.1"}
            # a config has the options it fails, with another value; L is not in a-current at all
            text = {k: k + f"\n# Linux/{k.rsplit('--', 1)[1]} {head[k.split('--')[0]]} Kernel Configuration\n"
                    + "".join(f"# CONFIG_{o} is not set\n" for o in fails[k].split() if o != "L")
                    + ("# CONFIG_L is not set\n" if k == "6.18--linux-b-current--arm64" else "") for k in fails}
            for k in fails:
                (out / f"{k}.config.xz").write_bytes(lzma.compress(text[k].encode()))
            (out / "index.json").write_text('{"armbian_build": "abc"}')
            calls = []

            def check(checker, text):
                calls.append(text)
                return [{"type": "kconfig", "option_name": f"CONFIG_{o}", "check_result_bool": False,
                         "check_result": "FAIL: is not found" if o == "L" else "FAIL: \"y\"", "decision": "kspp", "reason": "self_protection"}
                        for o in fails[text.splitlines()[0]].split()] + [{"type": "cmdline", "option_name": "x", "check_result_bool": False}]

            # armbian/build: a-edge sets M in its config file, b does not (M is the kernel's default there)
            kconf = out / "build" / "config" / "kernel"
            kconf.mkdir(parents=True)
            (kconf / "linux-a-edge.config").write_text("CONFIG_X=y\n# CONFIG_M is not set\n")
            for c in ("linux-a-current", "linux-b-current", "linux-c-current", "linux-d-current"):
                (kconf / f"{c}.config").write_text("CONFIG_X=y\n")
            with unittest.mock.patch.object(cp, "check", check), \
                    unittest.mock.patch.object(cp.subprocess, "run", return_value=unittest.mock.Mock(stdout="c0ffee\n")):
                self.assertEqual(cp.update(out, out), {"configs": 5, "misaligned": 1})
                self.assertNotIn("written", json.loads((out / cp.PROFILE).read_text())["configs"]["7.3--linux-a-edge--arm64"])
                self.assertIn("| `CONFIG_M` | 2 | 2 | kspp | self_protection |", (out / "PROFILE.md").read_text())   # no tags
                self.assertEqual(cp.update(out, out, out / "build"), {"configs": 5, "misaligned": 1})
                p = json.loads((out / cp.PROFILE).read_text())
                # A and C fail on every arm64 config: architecture; B on both configs of family a: family;
                # L only on a-current: line (and not in its config, with the 6.18 kernel having it); M on a-edge and b,
                # not on a whole group: misaligned
                self.assertEqual(p["arch"], {"arm64": ["CONFIG_A", "CONFIG_C"], "armhf": ["CONFIG_A"]})
                self.assertEqual(p["family"], {"a/arm64": ["CONFIG_B"]})
                a = p["configs"]["6.18--linux-a-current--arm64"]
                self.assertEqual((a["arch"], a["family_profile"], a["line"], a["misaligned"], a["not_in_config"], a["dependency_off"]),
                                 (2, 1, ["CONFIG_L"], [], ["CONFIG_L"], ["CONFIG_L"]))
                self.assertEqual(p["misaligned"], {"CONFIG_M": {"configs": ["6.18--linux-b-current--arm64", "7.3--linux-a-edge--arm64"],
                                                                "families": 2, "written": ["7.3--linux-a-edge--arm64"],
                                                                "not_written": ["6.18--linux-b-current--arm64"], "unknown": [],
                                                                "decision": "kspp", "reason": "self_protection"}})
                self.assertEqual(p["configs"]["7.3--linux-a-edge--arm64"]["written"], ["CONFIG_M"])
                self.assertEqual(p["configs"]["6.18--linux-b-current--arm64"]["written"], [])
                # the tag on each line and misaligned failure
                self.assertEqual(p["configs"]["7.3--linux-a-edge--arm64"]["tag"], {"CONFIG_M": "written"})
                self.assertEqual(p["configs"]["6.18--linux-b-current--arm64"]["tag"], {"CONFIG_M": "not written"})
                self.assertEqual(a["tag"], {"CONFIG_L": "not written"})
                self.assertEqual((p["checker"], p["armbian_build"]), ("c0ffee", "abc"))
                md = (out / "PROFILE.md").read_text()
                for line in ("| Line | only this config fails it | 1 |", "| `CONFIG_M` | 2 | 1 | 1 | 0 | 2 | kspp | self_protection |",
                             "For 1 of them another config of the same kernel (version, architecture and source tree) has the option",
                             "| `CONFIG_L` (not written) | 0 |", "| 1 (1 written, 0 not written) |", "| 1 (0 written, 1 not written) |"):
                    self.assertIn(line, md)
                # armbian/build has no config file for b: its tags are unknown, not "not written"
                (kconf / "linux-b-current.config").unlink()
                cp.update(out, out, out / "build")
                p = json.loads((out / cp.PROFILE).read_text())
                self.assertEqual(p["configs"]["6.18--linux-b-current--arm64"]["tag"], {"CONFIG_M": "unknown"})
                self.assertNotIn("written", p["configs"]["6.18--linux-b-current--arm64"])
                self.assertEqual((p["misaligned"]["CONFIG_M"]["written"], p["misaligned"]["CONFIG_M"]["not_written"],
                                  p["misaligned"]["CONFIG_M"]["unknown"]),
                                 (["7.3--linux-a-edge--arm64"], [], ["6.18--linux-b-current--arm64"]))
                md = (out / "PROFILE.md").read_text()
                for line in ("| `CONFIG_M` | 2 | 1 | 0 | 1 | 2 | kspp | self_protection |", "| 1 (0 written, 0 not written, 1 unknown) |",
                             "for 1, armbian/build has no config file for that config (unknown)."):
                    self.assertIn(line, md)
                (kconf / "linux-b-current.config").write_text("CONFIG_X=y\n")
                # an unchanged config is not checked again
                calls.clear()
                cp.update(out, out)
                self.assertEqual(calls, [])
                # b changes and no longer fails M: M is left only on a-edge, a line failure
                fails["6.18--linux-b-current--arm64 "] = "A C"
                (out / "6.18--linux-b-current--arm64.config.xz").write_bytes(lzma.compress(b"6.18--linux-b-current--arm64 "))
                self.assertEqual(cp.update(out, out), {"configs": 5, "misaligned": 0})
                self.assertEqual(len(calls), 1)
                p = json.loads((out / cp.PROFILE).read_text())
                self.assertEqual(p["configs"]["7.3--linux-a-edge--arm64"]["line"], ["CONFIG_M"])

    def test_unsupported_architecture_and_oldlts(self):
        """A config the checker does not support does not stop the profile; an oldlts config is in its family."""
        import importlib.util
        import lzma
        spec = importlib.util.spec_from_file_location("config_profile", Path(__file__).resolve().parent.parent / "scripts" / "config-profile.py")
        cp = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cp)
        self.assertEqual(cp.family("linux-bcm2711-oldlts"), cp.family("linux-bcm2711-current"))
        a, loong = "7.3--linux-a-current--arm64", "7.3--linux-l-current--loong64"

        def run(cmd, **kw):
            if cmd[0] == "git":
                return unittest.mock.Mock(stdout="c0ffee\n")
            if "loong64" in Path(cmd[-1]).read_text():
                return unittest.mock.Mock(returncode=1, stdout="", stderr="[-] ERROR: failed to detect architecture in kconfig\n")
            return unittest.mock.Mock(returncode=0, stderr="", stdout=json.dumps(
                [{"type": "kconfig", "option_name": "CONFIG_S", "check_result_bool": False}]))
        with tempfile.TemporaryDirectory() as d, unittest.mock.patch.object(cp.subprocess, "run", run):
            out = Path(d)
            for k in (a, loong):
                (out / f"{k}.config.xz").write_bytes(lzma.compress(f"{k}\n".encode()))
            (out / "index.json").write_text(json.dumps({"lists": {a: {}, loong: {}}}))
            self.assertEqual(cp.update(out, out)["configs"], 1)
            p = json.loads((out / cp.PROFILE).read_text())
            self.assertEqual((list(p["configs"]), list(p["unsupported"]), p["unchecked"]), ([a], [loong], []))
            self.assertIn(f"does not support the architecture of `{loong}`", (out / "PROFILE.md").read_text())
            # the plan does not count it again, until it changes
            self.assertEqual(cp.stale(out, "c0ffee"), 0)
            (out / f"{loong}.config.xz").write_bytes(lzma.compress(b"loong64 changed\n"))
            self.assertEqual(cp.stale(out, "c0ffee"), 1)
            # any other checker error still stops the profile
            with unittest.mock.patch.object(cp.subprocess, "run", return_value=unittest.mock.Mock(returncode=1, stdout="", stderr="boom")):
                with self.assertRaises(RuntimeError):
                    cp.check(out, "x")

    def test_counts_evidence_and_completeness(self):
        """Review of armbian/cve#410: line failures count every failing config, dependency evidence comes from the same
        kernel, an unchecked config makes its groups provisional, absence is read from the config, the plan sees a stale profile."""
        import importlib.util
        import lzma
        spec = importlib.util.spec_from_file_location("config_profile", Path(__file__).resolve().parent.parent / "scripts" / "config-profile.py")
        cp = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cp)
        f1, f2, g, h = ("6.12--linux-f-current--arm64", "6.12--linux-f-edge--arm64", "6.12--linux-g-current--arm64",
                        "6.12--linux-h-current--arm64")
        configs = {f1: {"fail": ["CONFIG_B"], "not_in_config": []}, f2: {"fail": ["CONFIG_B"], "not_in_config": []},
                   g: {"fail": ["CONFIG_B", "CONFIG_K"], "not_in_config": ["CONFIG_K"]}, h: {"fail": [], "not_in_config": []}}
        present = {f1: set(), f2: set(), g: set(), h: {"CONFIG_K"}}
        # B is family f's, and g fails it too: misaligned, not a line failure of g
        p = cp.classify(configs, {}, present=present, kernel={k: "6.12.9 arm64" for k in configs})
        self.assertEqual(p["family"], {"f/arm64": ["CONFIG_B"]})
        self.assertEqual((p["configs"][g]["line"], p["configs"][g]["misaligned"]), (["CONFIG_K"], ["CONFIG_B"]))
        self.assertEqual(p["misaligned"]["CONFIG_B"]["configs"], [g])
        # h has K: with the same kernel, K is off by a dependency on g; with another tree, or no version, it is not known
        self.assertEqual(p["configs"][g]["dependency_off"], ["CONFIG_K"])
        p = cp.classify(configs, {}, present=present, kernel={f1: None, f2: None, g: "6.12.9 arm64 t1", h: "6.12.9 arm64 t2"})
        self.assertEqual(p["configs"][g]["dependency_off"], [])
        self.assertEqual(cp.classify(configs, {}, present=present, kernel={k: None for k in configs})["configs"][g]["dependency_off"], [])
        # a known config without its full config: its architecture and family are provisional; a failed dump: everything
        p = cp.classify(configs, {}, expected=set(configs) | {"6.12--linux-f-legacy--arm64"})
        self.assertEqual((p["unchecked"], p["provisional"]), (["6.12--linux-f-legacy--arm64"], {"arch": ["arm64"], "family": ["f/arm64"]}))
        self.assertTrue(p["configs"][f1]["provisional"])
        self.assertEqual(cp.classify(configs, {}, failed_dumps=["board x current"])["provisional"]["family"],
                         ["f/arm64", "g/arm64", "h/arm64"])
        self.assertEqual(cp.classify(configs, {})["provisional"], {"arch": [], "family": []})
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            for k in (f1, g):
                (out / f"{k}.config.xz").write_bytes(lzma.compress(f"{k}\nCONFIG_A=y\n".encode()))
            (out / "index.json").write_text(json.dumps({"armbian_build": "abc", "lists": {f1: {}, g: {}},
                                                        "series": {"6.12": {"missing": [h]}}, "failed_dumps": []}))
            self.assertEqual(cp.stale(out, "c0ffee"), 2)   # no profile yet

            def check(checker, text):
                # the checker reports S, absent from the config, without the words "is not found"
                return [{"type": "kconfig", "option_name": "CONFIG_S", "check_result_bool": False, "check_result": "FAIL: \"y\""}]
            with unittest.mock.patch.object(cp, "check", check), \
                    unittest.mock.patch.object(cp.subprocess, "run", return_value=unittest.mock.Mock(stdout="c0ffee\n")):
                cp.update(out, out)
                p = json.loads((out / cp.PROFILE).read_text())
                self.assertEqual(p["configs"][g]["not_in_config"], ["CONFIG_S"])
                self.assertEqual((p["unchecked"], p["provisional"]["arch"]), ([h], ["arm64"]))
                self.assertIn("**Provisional:** 1 known configs have no full config here (`6.12--linux-h-current--arm64`)",
                              (out / "PROFILE.md").read_text())
                # a cached result from before: its absence is computed again from the config
                p["checked"][g]["not_in_config"] = []
                (out / cp.PROFILE).write_text(json.dumps(p))
                cp.update(out, out)
                self.assertEqual(json.loads((out / cp.PROFILE).read_text())["checked"][g]["not_in_config"], ["CONFIG_S"])
            # the workflow's plan: nothing to do, another checker commit, a changed config, a removed one
            self.assertEqual((cp.stale(out, "c0ffee"), cp.stale(out, "beef")), (0, 2))
            (out / f"{g}.config.xz").write_bytes(lzma.compress(b"changed\n"))
            self.assertEqual(cp.stale(out, "c0ffee"), 1)
            (out / f"{g}.config.xz").unlink()
            self.assertEqual(cp.stale(out, "c0ffee"), 1)


class TestPatchFiles(unittest.TestCase):
    def test_git_and_quilt_headers(self):
        from fasttrack import gitutil
        git = "diff --git a/mm/a.c b/mm/a.c\nindex 1..2 100644\n--- a/mm/a.c\n+++ b/mm/a.c\n@@ -1 +1 @@\n"
        # stable-queue patches have no "diff --git" line; /dev/null marks new and deleted files.
        quilt = ("--- a/drivers/x.c\t2026-01-01\n+++ b/drivers/x.c\n@@ -1 +1 @@\n"
                 "--- /dev/null\n+++ b/drivers/new.h\n@@ -0,0 +1 @@\n"
                 "--- a/drivers/old.c\n+++ /dev/null\n@@ -1 +0,0 @@\n")
        self.assertEqual(gitutil.patch_files(git), ["mm/a.c"])
        self.assertEqual(gitutil.patch_files(quilt), ["drivers/x.c", "drivers/new.h", "drivers/old.c"])


class TestQueue(Fixture):
    def test_upstream_marker(self):
        q = load_queue(self.data / "stable-queue", (6, 18))
        self.assertEqual([p.upstream for p in q], [self.D, "e" * 40])
        self.assertEqual(q[0].subject, "qux: fix leak")


class TestRun(Fixture):
    def test_verdicts(self):
        res = self.run_618()
        v = {c.upstream: (c.source, c.verdict) for c in res.candidates}
        self.assertEqual(v[self.D], ("stable-queue", engine.ACCEPTED))
        self.assertEqual(v[self.A], ("mainline", engine.ACCEPTED))
        self.assertEqual(v[self.C], ("mainline", engine.CONFLICT))
        self.assertEqual(v[self.E], ("mainline", engine.CONFLICT))      # strict: no fuzz, no 3-way
        self.assertNotIn(self.B, v)
        self.assertNotIn("e" * 40, v)
        self.assertEqual([c.upstream for c in res.accepted], [self.D, self.A])

    def test_already_present(self):
        sh(self.repo, "git", "checkout", "-q", "linux-6.18.y")
        sh(self.repo, "git", "cherry-pick", self.A)
        sh(self.repo, "git", "checkout", "-q", "master")
        self.assertEqual({c.upstream: c.verdict for c in self.run_618().candidates}[self.A], engine.PRESENT)

    def test_queue_mode_all(self):
        q = [c for c in self.run_618(mode="all").candidates if c.source == "stable-queue"]
        self.assertEqual([c.verdict for c in q], [engine.ACCEPTED, engine.CONFLICT])

    def queue(self, name, body):
        q = self.data / "stable-queue" / "queue-6.18"
        (q / name).write_text(body)
        (q / "series").write_text((q / "series").read_text() + name + "\n")

    def test_queued_fix_for_unaffected_series_is_not_open(self):
        # Stable queues the fix of CVE-2026-0005 (record: 6.18 not affected); it does not apply.
        self.queue("unaffected.patch", "Subject: [PATCH] misc: fix\n\ncommit " + "f" * 40 + " upstream.\n")
        res = self.run_618()
        c = next(c for c in res.candidates if c.upstream == "f" * 40)
        self.assertEqual((c.cves, c.unaffected, c.verdict), (["CVE-2026-0005"], True, engine.CONFLICT))
        self.assertNotIn("f" * 40, [r["upstream"] for r in emit.unpatched([res])])
        self.assertEqual(emit.index([res])["CVE-2026-0005"]["6.18"][0]["status"], "not-affected-record")

    def test_queued_fix_for_unaffected_series_still_applies(self):
        # The record can be wrong: a queued fix that applies stays in the set.
        foo = (self.repo / "foo.c").read_text().replace("foo line 11", "foo line 11 FIXED")
        F = commit(self.repo, "foo: other fix", **{"foo.c": foo})
        body = sh(self.repo, "git", "format-patch", "-1", "--stdout", F)
        self.queue("applies.patch", body.replace("\n\n", f"\n\ncommit {F} upstream.\n\n", 1))
        (self.data / "vulns" / "cve" / "published" / "2026" / "CVE-2026-0005.sha1").write_text(F + "\n")
        self.records = list(vulns.iter_records(self.data / "vulns"))
        v = {c.upstream: c.verdict for c in self.run_618().candidates}
        self.assertEqual(v[F], engine.ACCEPTED)

    def test_cli_run_writes_patches_and_unpatched_list(self):
        self.assertEqual(cli.main(["--config", str(self.cfg), "run"]), 0)
        d = self.out / "patches" / "6.18"
        series = [l for l in (d / "series.conf").read_text().splitlines() if l and not l.startswith("#")]
        self.assertEqual(len(series), 2)
        unp = json.loads((self.out / "unpatched.json").read_text())
        self.assertEqual(sorted(u["cves"][0] for u in unp), ["CVE-2026-0003", "CVE-2026-0006"])
        self.assertIn("baz.c", next(u for u in unp if u["upstream"] == self.C)["files"])
        # emitted files, provenance headers included, apply in order with plain git
        base = (d / "base").read_text().strip()
        wt = self.tmp / "wt"
        sh(self.repo, "git", "worktree", "add", "-q", "--detach", str(wt), base)
        for name in series:
            sh(wt, "git", "apply", str(d / name))
        self.assertIn("FIXED", (wt / "foo.c").read_text())

    def test_cli_why(self):
        import contextlib, io
        from unittest import mock
        cli.main(["--config", str(self.cfg), "run"])
        idx = json.loads((self.out / "cves.json").read_text())
        self.assertEqual(idx["CVE-2026-0001"]["6.18"][0]["status"], "included")
        self.assertEqual(idx["CVE-2026-0003"]["6.18"][0]["status"], "needs-backport")
        # a CVE that another CNA assigned: answered from the CVE.org API
        other = json.dumps({"cveMetadata": {"assignerShortName": "Chrome"}, "containers": {"cna": {
            "affected": [{"vendor": "Google", "product": "Chrome"}]}}}).encode()
        resp = mock.MagicMock()
        resp.__enter__.return_value = io.BytesIO(other)
        buf = io.StringIO()
        with mock.patch("urllib.request.urlopen", return_value=resp), contextlib.redirect_stdout(buf):
            self.assertEqual(cli.main(["--config", str(self.cfg), "why", "CVE-2026-0001", "cve-2026-0002",
                                       "CVE-2026-0003", "CVE-2026-0005", "CVE-2026-9923"]), 0)
        out = buf.getvalue()
        self.assertIn(f"6.18 (base 6.18.2): included: {self.A[:12]}", out)
        self.assertIn("6.18 (base 6.18.2): fixed in stable 6.18.2", out)
        self.assertIn("6.18 (base 6.18.2): not included: does not apply, needs a backport", out)
        self.assertIn("6.18 (base 6.18.2): not affected: fixed in mainline 6.17, before this series", out)
        self.assertIn("CVE-2026-9923: not covered: not a Linux kernel CVE (Chrome: Google Chrome)", out)

    def test_output_is_deterministic(self):
        cli.main(["--config", str(self.cfg), "run"])
        d = self.out / "patches" / "6.18"
        first = {p.name: p.read_text() for p in d.iterdir()}
        cli.main(["--config", str(self.cfg), "run"])
        self.assertEqual(first, {p.name: p.read_text() for p in d.iterdir()})

    def test_release_notes(self):
        res = self.run_618(kev={"CVE-2026-0004": "x"})
        emit.write_series_dir(self.out, res)
        md = emit.release_notes(self.out, ["added 6.18: 2 patch(es)"], "Patches 2026-10-31")
        self.assertIn("# Patches 2026-10-31", md)
        self.assertIn("- added 6.18: 2 patch(es)", md)
        self.assertIn(f"## 6.18 (base 6.18.2, {len(res.accepted)} fixes)", md)
        self.assertIn("CVE-2026-0004 🔥 KEV", md)
        self.assertIn(f"`{self.A[:12]}`", md)

    def test_release_notes_no_mention(self):
        # A kernel subject like "Make @flags handling consistent" must not mention user "flags".
        self.assertEqual(emit.no_mention("Make @flags handling"), "Make @\u200bflags handling")
        self.assertNotRegex(emit.no_mention("a @b and c@d"), r"@[A-Za-z0-9]")

    def test_events(self):
        res = self.run_618(kev={"CVE-2026-0004": "x"})
        state, events = emit.diff_state({"series": {"6.18": {"version": "6.18.1", "accepted": [self.A]}}}, [res])
        self.assertIn("new-stable 6.18: 6.18.1 → 6.18.2", events)
        self.assertTrue(any("CVE-2026-0004" in e for e in events))
        self.assertEqual(emit.diff_state(state, [res])[1], [])

    def test_report_groups(self):
        c = engine.Candidate("6.18", "a" * 40, "fix foo", "mainline", ["CVE-2026-0009"], verdict=engine.CONFLICT)
        res = engine.SeriesResult("6.18", "b" * 40, "6.18.2", None, [c])
        self.assertIn("Needs a backport (1)", emit.report([res], []))
        md = emit.report([res], [], {"CVE-2026-0009": {"6.18": {"outcome": "not-affected-needs-review"}}})
        self.assertIn("Not affected per work package (needs review) (1)", md)
        self.assertNotIn("Needs a backport", md)
        self.assertNotIn("fasttrack cve <ID>", md)
        # Another series keeps the row.
        self.assertIn("Needs a backport (1)",
                      emit.report([res], [], {"CVE-2026-0009": {"7.3": {"outcome": "not-affected-needs-review"}}}))

    def test_report_not_affected_but_set_adds_bug(self):
        # cve/ backport A brings the bug that C fixes: "not affected" from the work package is stale.
        a = engine.Candidate("6.18", "a" * 40, "foo: rework", "claude", ["CVE-2026-0008"],
                             verdict=engine.ACCEPTED, backport="CVE-2026-0008/6.18")
        c = engine.Candidate("6.18", "c" * 40, "foo: fix order", "mainline", ["CVE-2026-0009"],
                             verdict=engine.CONFLICT, bug_commits=["a" * 40])
        res = engine.SeriesResult("6.18", "b" * 40, "6.18.2", None, [a, c])
        md = emit.report([res], [], {"CVE-2026-0009": {"6.18": {"outcome": "not-affected-needs-review"}}})
        self.assertIn("Needs a backport (1)", md)
        self.assertIn("set adds bug aaaaaaaaaaaa", md)
        self.assertNotIn("Not affected", md)
        # A person checked it: "not affected" holds again.
        md = emit.report([res], [], {"CVE-2026-0009": {"6.18": {"outcome": "not-affected-needs-review",
                                                                "bug_in_set_ok": ["a" * 12]}}})
        self.assertIn("Not affected per work package (needs review) (1)", md)

    def test_record_bug_commits(self):
        p = self.tmp / "CVE-2026-0010.json"
        p.write_text(json.dumps({"cveMetadata": {"cveId": "CVE-2026-0010"}, "containers": {"cna": {
            "affected": [{"product": "Linux", "versions": [
                {"version": "a" * 40, "lessThan": "c" * 40, "status": "affected", "versionType": "git"}]},
                         {"product": "Linux", "versions": AFFECTED}]}}}))
        self.assertEqual(vulns.parse_record(p).bug_commits, ["a" * 40])

    def test_report_reviewed(self):
        c = engine.Candidate("6.18", "a" * 40, "fix foo", "mainline", ["CVE-2026-0009"], verdict=engine.CONFLICT)
        res = engine.SeriesResult("6.18", "b" * 40, "6.18.2", None, [c])
        md = emit.report([res], [], {"CVE-2026-0009": {"6.18": {
            "outcome": "not-affected-needs-review", "reviewed": "2026-10-31", "reason": "no foo driver"}}})
        self.assertIn("Not affected (reviewed) (1)", md)
        self.assertIn("fix foo — no foo driver", md)
        self.assertNotIn("needs review", md)

    def cve_backport(self, cve, upstream, old, new):
        """A cve/<cve>/6.18 set made on the stable head, as `fasttrack cve --collect` writes it."""
        wt = self.tmp / f"bp-{cve}"
        sh(self.repo, "git", "worktree", "add", "-q", "--detach", str(wt), "linux-6.18.y")
        f = wt / f"{old.split()[0]}.c"
        f.write_text(f.read_text().replace(old, new))
        sh(wt, "git", "commit", "-qam", "backport")
        c = engine.Candidate("6.18", upstream, "backport", "claude", [cve], verdict=engine.ACCEPTED,
                             filename=f"0001-{upstream[:12]}-backport.patch",
                             patch=sh(wt, "git", "format-patch", "-1", "--stdout"))
        emit.write_patch_dir(self.tmp / "cve" / cve / "6.18", "6.18", "h", "6.18.2", [c])

    def run_with_cve(self):
        return engine.run_series(self.repo, (6, 18), self.records, self.data / "stable-queue", {},
                                 {"6.18": "6.18.2"}, remote="none", cve_root=self.tmp / "cve")

    def test_cve_backport_joins_patch_set(self):
        self.cve_backport("CVE-2026-0003", self.C, "baz line 6 REWORKED", "baz line 6 FIXED")
        res = self.run_with_cve()
        v = {(c.upstream, c.backport): c.verdict for c in res.candidates}
        self.assertEqual(v[(self.C, "")], engine.BACKPORTED)
        self.assertEqual(v[(self.C, "CVE-2026-0003/6.18")], engine.ACCEPTED)
        self.assertNotIn(self.C, [r["upstream"] for r in emit.unpatched([res])])
        d = emit.write_series_dir(self.out, res)
        body = next(d.glob(f"*-{self.C[:12]}-*.patch")).read_text()
        self.assertEqual(body.count("X-Fasttrack-Source: claude"), 1)
        self.assertIn("X-Fasttrack-Backport: cve/CVE-2026-0003/6.18", body)
        self.assertIn("### Included (3)", emit.report([res], []))

    def test_cve_backport_for_missing_commit(self):
        # The fix commit is not in the mirror and cannot be downloaded; a reviewed backport carries it.
        from fasttrack import gitutil
        F = "c" * 40
        pub = self.data / "vulns" / "cve" / "published" / "2026"
        body = json.loads((pub / "CVE-2026-0003.json").read_text())
        body["cveMetadata"]["cveId"] = "CVE-2026-0008"
        (pub / "CVE-2026-0008.json").write_text(json.dumps(body))
        (pub / "CVE-2026-0008.sha1").write_text(F + "\n")
        self.records = list(vulns.iter_records(self.data / "vulns"))
        self.cve_backport("CVE-2026-0008", F, "bar line 3", "bar line 3 FIX")
        old = gitutil.PATCH_URLS
        gitutil.PATCH_URLS = ["file:///nonexistent/{sha}"]
        try:
            res = self.run_with_cve()
        finally:
            gitutil.PATCH_URLS = old
        v = {(c.upstream, c.backport): c.verdict for c in res.candidates}
        self.assertEqual(v[(F, "CVE-2026-0008/6.18")], engine.ACCEPTED)
        self.assertEqual(v[(F, "")], engine.BACKPORTED)
        self.assertNotIn(F, [r["upstream"] for r in emit.unpatched([res])])

    def test_cve_backport_stale_or_superseded(self):
        self.cve_backport("CVE-2026-0003", self.C, "baz line 6 REWORKED", "baz line 6 FIXED")
        self.cve_backport("CVE-2026-0001", self.A, "foo line 6", "foo line 6 FIXED")
        # The stable head moves under the baz backport.
        sh(self.repo, "git", "checkout", "-q", "linux-6.18.y")
        commit(self.repo, "baz rework 2", **{"baz.c": fix("baz", ("baz line 5", "baz line 5 REWORKED"),
                                                          ("baz line 6", "baz line 6 AGAIN"))})
        sh(self.repo, "git", "checkout", "-q", "master")
        res = self.run_with_cve()
        v = {(c.upstream, c.backport): c.verdict for c in res.candidates}
        self.assertEqual(v[(self.C, "CVE-2026-0003/6.18")], engine.CONFLICT)
        self.assertEqual(v[(self.C, "")], engine.CONFLICT)
        self.assertEqual(v[(self.A, "CVE-2026-0001/6.18")], engine.SUPERSEDED)
        self.assertEqual([r["upstream"] for r in emit.unpatched([res])].count(self.C), 1)
        self.assertIn("cve/ backport does not apply on this base (1)", emit.report([res], []))


    def test_followups_missing(self):
        sh(self.repo, "git", "checkout", "-q", "master")
        f = commit(self.repo, "foo: fix the fix", **{"foo.c": fix("foo", ("foo line 6", "foo line 6 FIXED AGAIN"))})
        sh(self.repo, "git", "commit", "-q", "--amend", "-m", f"foo: fix the fix\n\nFixes: {self.A[:12]} (\"foo: fix overflow\")")
        f = sh(self.repo, "git", "rev-parse", "HEAD").strip()
        d = self.tmp / "set"
        d.mkdir()
        (d / "0001-a.patch").write_text(f"From 0 Mon\nX-Fasttrack-Upstream: {self.A}\nSubject: [PATCH] foo: fix overflow\n")
        index = followups.fixes_index(self.repo, "master", since="2000-01-01")
        rows = followups.missing(self.repo, d, "linux-6.18.y", index)
        self.assertEqual([(r["patch"], r["followup"]) for r in rows], [("0001-a.patch", f[:12])])
        # The set carries the follow-up: nothing is missing.
        (d / "0002-f.patch").write_text(f"From 0 Mon\nX-Fasttrack-Upstream: {f}\nSubject: [PATCH] foo: fix the fix\n")
        self.assertEqual(followups.missing(self.repo, d, "linux-6.18.y", index), [])


class TestIncident(Fixture):
    def test_outcomes(self):
        self.assertEqual(self.resolve("CVE-2026-0001").outcome, "patched")
        self.assertEqual(self.resolve("CVE-2026-0002").outcome, "fixed-in-tree")
        self.assertEqual(self.resolve("CVE-2026-0005").outcome, "not-affected")
        r4 = self.resolve("CVE-2026-0004")
        self.assertEqual((r4.outcome, r4.patches[0].source), ("patched", "stable-queue"))
        self.assertEqual(self.resolve("CVE-2026-0003").outcome, "unpatched")

    def test_adapt_three_way(self):
        self.assertEqual(self.resolve("CVE-2026-0006").outcome, "unpatched")
        r = self.resolve("CVE-2026-0006", adapt=True)
        self.assertEqual((r.outcome, r.patches[0].verdict), ("patched-needs-review", incident.ADAPTED))
        self.assertIn("cherry picked from commit", r.patches[0].patch)
        self.assertEqual(self.resolve("CVE-2026-0003", adapt=True).outcome, "unpatched")  # real conflict stays

    def test_commit_without_cve_record(self):
        r = self.resolve("my-incident", commits=[self.A])
        self.assertEqual((r.status, r.outcome), ("unknown", "patched"))

    def test_work_package_and_claude(self):
        fake = self.tmp / "fake-claude"
        fake.write_text("""#!/bin/sh
set -e
p=$(ls upstream-*.patch | head -1); s=${p#upstream-}; s=${s%.patch}
full=$(git -C tree rev-parse "$s")
sed -i 's/baz line 6 REWORKED/baz line 6 REWORKED FIXED/' tree/baz.c
git -C tree -c user.name=c -c user.email=c@c commit -qam "baz: fix race" -m "commit $full upstream." -m "[ Backport: context reworked in stable ]"
echo ok > RESULT.md
""")
        fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
        with open(self.cfg, "a") as fh:
            fh.write(f"claude_cmd: ['{fake}']\n")
        rc = cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003", "--claude"])
        self.assertEqual(rc, 0)
        wdir = self.out / "work" / "CVE-2026-0003" / "6.18"
        brief = (wdir / "BRIEF.md").read_text()
        self.assertIn("CVE-2026-0003 description", brief)
        self.assertIn("baz.c", brief)
        result = json.loads((self.out / "cve-result.json").read_text())[0]
        self.assertEqual(result["outcome"], "patched-needs-review")
        self.assertEqual([c["verdict"] for c in result["candidates"]], ["superseded", incident.CLAUDE])
        pdir = self.out / "cve" / "CVE-2026-0003" / "6.18"
        patch = next(pdir.glob("0001-*.patch")).read_text()
        self.assertIn("X-Fasttrack-Source: claude", patch)
        self.assertIn(f"commit {self.C} upstream.", patch)

        # a second run does not pay again; --retry does
        self.assertEqual(json.loads((self.out / "attempts.json").read_text())
                         ["CVE-2026-0003"]["6.18"]["outcome"], "patched-needs-review")
        (wdir / "RESULT.md").unlink()
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003", "--claude"])
        self.assertFalse((wdir / "RESULT.md").exists())
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003", "--claude", "--retry"])
        self.assertTrue((wdir / "RESULT.md").exists())

    def _fake_claude(self, script):
        fake = self.tmp / "fake-claude"
        fake.write_text("#!/bin/sh\nset -e\n" + script)
        fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
        with open(self.cfg, "a") as fh:
            fh.write(f"claude_cmd: ['{fake}']\n")

    def _cve_outcome(self):
        return json.loads((self.out / "cve-result.json").read_text())[0]["outcome"]

    def test_short_sha_supersedes(self):
        # Claude cites the fix by a 12-character sha
        self._fake_claude(f"""sed -i 's/baz line 6 REWORKED/baz line 6 REWORKED FIXED/' tree/baz.c
git -C tree -c user.name=c -c user.email=c@c commit -qam "baz: fix race" -m "commit {self.C[:12]} upstream."
""")
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003", "--claude"])
        self.assertEqual(self._cve_outcome(), "patched-needs-review")

    def test_not_affected_by_work_package(self):
        self._fake_claude("printf 'Not affected\\n\\nThe code is not here.\\n' > RESULT.md\n")
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003", "--claude"])
        self.assertEqual(self._cve_outcome(), "not-affected-needs-review")

    def test_claude_not_found(self):
        with open(self.cfg, "a") as fh:
            fh.write(f"claude_cmd: ['{self.tmp}/no-claude']\n")
        self.assertEqual(cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003", "--claude"]), 2)
        self.assertFalse((self.out / "attempts.json").exists())

    def test_collect_existing_work_package(self):
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003", "--package"])
        tree = self.out / "work" / "CVE-2026-0003" / "6.18" / "tree"
        sh(tree, "sed", "-i", "s/baz line 6 REWORKED/baz line 6 REWORKED FIXED/", "baz.c")
        sh(tree, "git", "-c", "user.name=c", "-c", "user.email=c@c", "commit", "-qam", "baz: fix race",
           "-m", f"commit {self.C} upstream.")
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003", "--collect"])
        self.assertEqual(self._cve_outcome(), "patched-needs-review")
        self.assertTrue(tree.is_dir())

    def test_collect_not_affected_work_package(self):
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003", "--package"])
        wdir = self.out / "work" / "CVE-2026-0003" / "6.18"
        (wdir / "RESULT.md").write_text("Not affected\n\nThe code is not here.\n")
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003", "--collect"])
        self.assertEqual(self._cve_outcome(), "not-affected-needs-review")
        a = json.loads((self.out / "attempts.json").read_text())
        self.assertEqual(a["CVE-2026-0003"]["6.18"]["outcome"], "not-affected-needs-review")

    def test_open_result_keeps_backport(self):
        d = self.out / "cve" / "CVE-2026-0003" / "6.18"
        d.mkdir(parents=True)
        (d / "fasttrack.json").write_text("{}")
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003", "--package"])
        self.assertTrue((d / "fasttrack.json").exists())

    def test_partial_result_keeps_backport(self):
        # CVE-7 needs A (applies) and C (does not). A rerun gives "partial": the earlier
        # Claude backport of the whole fix stays.
        pub = self.data / "vulns" / "cve" / "published" / "2026"
        body = json.loads((pub / "CVE-2026-0003.json").read_text())
        body["cveMetadata"]["cveId"] = "CVE-2026-0007"
        (pub / "CVE-2026-0007.json").write_text(json.dumps(body))
        (pub / "CVE-2026-0007.sha1").write_text(f"{self.A}\n{self.C}\n")
        d = self.out / "cve" / "CVE-2026-0007" / "6.18"
        d.mkdir(parents=True)
        (d / "0002-backport.patch").write_text("backport\n")
        (d / "fasttrack.json").write_text(json.dumps({"made": "2026-11-01T00:00:00Z", "patches": [
            {"filename": "0002-backport.patch", "upstream": self.C, "source": "claude"}]}))
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0007", "--package"])
        self.assertEqual(self._cve_outcome(), "partial")
        self.assertTrue((d / "0002-backport.patch").exists())

    def test_work_package_on_patch_set(self):
        cli.main(["--config", str(self.cfg), "run"])
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003", "--package"])
        wdir = self.out / "work" / "CVE-2026-0003" / "6.18"
        tree = wdir / "tree"
        self.assertIn("fasttrack: patches/6.18 set", sh(tree, "git", "log", "--format=%s"))
        self.assertIn("FIXED", (tree / "foo.c").read_text())          # A from the set
        self.assertIn("current patch set", (wdir / "BRIEF.md").read_text())
        sh(tree, "sed", "-i", "s/baz line 6 REWORKED/baz line 6 REWORKED FIXED/", "baz.c")
        sh(tree, "git", "-c", "user.name=c", "-c", "user.email=c@c", "commit", "-qam", "baz: fix race",
           "-m", f"commit {self.C} upstream.")
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003", "--collect"])
        self.assertEqual(self._cve_outcome(), "patched-needs-review")
        meta = json.loads((self.out / "cve" / "CVE-2026-0003" / "6.18" / "fasttrack.json").read_text())
        self.assertTrue(meta["made"])
        # Collected again (a refresh): the set keeps its "made", so it keeps its place in the set.
        mf = self.out / "cve" / "CVE-2026-0003" / "6.18" / "fasttrack.json"
        mf.write_text(json.dumps(dict(meta, made="2026-01-01T00:00:00Z")))
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003", "--collect"])
        self.assertEqual(json.loads(mf.read_text())["made"], "2026-01-01T00:00:00Z")
        # The next run carries the backport in the one patch set.
        cli.main(["--config", str(self.cfg), "run"])
        self.assertIn("X-Fasttrack-Backport: cve/CVE-2026-0003/6.18",
                      "".join(p.read_text() for p in (self.out / "patches" / "6.18").glob("*.patch")))

    def test_stack_leaves_out_superseded_set(self):
        # cve/0001 holds a prerequisite and a backport of A. Mainline A is in patches/, so run
        # leaves cve/0001 out: a new backport must not be made on its prerequisite.
        cli.main(["--config", str(self.cfg), "run"])
        wt = self.tmp / "bp"
        sh(self.repo, "git", "worktree", "add", "-q", "--detach", str(wt), "linux-6.18.y")
        cands = []
        for i, (upstream, name, old, new) in enumerate((("d" * 40, "bar.c", "bar line 3", "bar line 3 PRE"),
                                                        (self.A, "foo.c", "foo line 6", "foo line 6 FIX")), 1):
            f = wt / name
            f.write_text(f.read_text().replace(old, new))
            sh(wt, "git", "commit", "-qam", "backport")
            cands.append(engine.Candidate("6.18", upstream, "backport", "claude", ["CVE-2026-0001"],
                                          filename=f"000{i}-{upstream[:12]}-backport.patch",
                                          patch=sh(wt, "git", "format-patch", "-1", "--stdout")))
        head = (self.out / "patches" / "6.18" / "base").read_text().strip()
        emit.write_patch_dir(self.out / "cve" / "CVE-2026-0001" / "6.18", "6.18", head, "6.18.2", cands,
                             {"made": "2026-11-01T00:00:00Z"})
        stack = incident.series_stack(self.out, "6.18", head, "CVE-2026-0003/6.18")
        self.assertEqual(len(stack), 2)                               # D and A from patches/
        self.assertFalse(any("cve/CVE-2026-0001/6.18" in t for t in stack))

    def test_stack_leaves_out_set_on_other_head(self):
        # A cve/ set that does not apply on the new stable head stays out of patches/.
        # build-test does not stack it, so a new backport must not be made on it.
        cli.main(["--config", str(self.cfg), "run"])
        head = (self.out / "patches" / "6.18" / "base").read_text().strip()
        for cve, base in (("CVE-2026-0008", "0" * 40), ("CVE-2026-0009", head)):
            cand = engine.Candidate("6.18", "e" * 40, "backport", "claude", [cve],
                                    filename=f"0001-{cve}.patch", patch=f"{cve} patch\n")
            emit.write_patch_dir(self.out / "cve" / cve / "6.18", "6.18", base, "6.18.2", [cand],
                                 {"made": "2026-11-01T00:00:00Z"})
        stack = "".join(incident.series_stack(self.out, "6.18", head, "CVE-2026-0003/6.18"))
        self.assertNotIn("CVE-2026-0008 patch", stack)
        self.assertIn("CVE-2026-0009 patch", stack)

    def test_unpatched_round_trip(self):
        cli.main(["--config", str(self.cfg), "run"])
        rc = cli.main(["--config", str(self.cfg), "cve", "--unpatched", "--adapt"])
        self.assertEqual(rc, 1)  # CVE-3 still needs a backport
        rows = {r["cve"]: r["outcome"] for r in json.loads((self.out / "cve-result.json").read_text())}
        self.assertEqual(rows, {"CVE-2026-0003": "unpatched", "CVE-2026-0006": "patched-needs-review"})

    def test_unpatched_only_where_open(self):
        # CVE-1 is open on 6.12 only: --unpatched leaves 6.18, where it is in the set.
        self.out.mkdir(parents=True)
        (self.out / "unpatched.json").write_text(json.dumps([
            {"series": "6.12", "cves": ["CVE-2026-0001"], "upstream": self.A}]))
        cli.main(["--config", str(self.cfg), "cve", "--unpatched", "--adapt"])
        self.assertEqual(json.loads((self.out / "cve-result.json").read_text()), [])
        self.assertFalse((self.out / "cve" / "CVE-2026-0001").exists())

    def test_stable_list_backport(self):
        # the author's backport of C onto the reworked stable code, as posted to the list
        sh(self.repo, "git", "checkout", "-q", "-b", "posted", "linux-6.18.y")
        commit(self.repo, f"baz: fix race\n\ncommit {self.C} upstream.",
               **{"baz.c": fix("baz", ("baz line 5", "baz line 5 REWORKED"), ("baz line 6", "baz line 6 REWORKED FIXED"))})
        posted = sh(self.repo, "git", "format-patch", "-1", "--stdout", "HEAD")
        sh(self.repo, "git", "checkout", "-q", "master")
        seen = []
        rec = vulns.find(self.data / "vulns", "CVE-2026-0003")
        res = incident.resolve(self.data / "linux", (6, 18), "CVE-2026-0003", rec.fix_commits, rec,
                               self.data / "stable-queue",
                               stable_list=lambda sha, s: seen.append((sha, s)) or ["junk", posted])
        self.assertEqual(seen, [(self.C, "6.18")])
        self.assertEqual(res.outcome, "patched")
        self.assertEqual(res.candidates[0].source, "stable-list")

    def test_young_fix_waits_for_stable(self):
        with open(self.cfg, "a") as fh:
            fh.write(f"claude_min_age_days: 100000\nclaude_cmd: ['false']\n")
        cli.main(["--config", str(self.cfg), "run"])
        cli.main(["--config", str(self.cfg), "cve", "--unpatched", "--claude"])
        self.assertFalse((self.out / "work" / "CVE-2026-0003" / "6.18" / "claude.log").exists())
        self.assertFalse((self.out / "attempts.json").exists())
        notes = {r["cve"]: r["note"] for r in json.loads((self.out / "cve-result.json").read_text())}
        self.assertIn("waits", notes["CVE-2026-0003"])


class TestDropped(Fixture):
    """stable-queue history: a patch that stable review dropped is not taken from the list."""

    def history(self):
        """queue-6.18/ over five dated commits: a release, a drop, and a queue moved aside and back."""
        src = self.tmp / "sq-src"
        src.mkdir()
        sh(src, "git", "init", "-q", "-b", "master")
        sh(src, "git", "config", "user.email", "t@t")
        sh(src, "git", "config", "user.name", "t")
        q, rel = src / "queue-6.18", src / "releases" / "6.18.3"

        def step(day, msg, add=(), rm=(), released=()):
            for name, sha in add:
                q.mkdir(exist_ok=True)
                (q / name).write_text(f"Subject: [PATCH] {name}\n\ncommit {sha} upstream.\n\n")
            for name in released:
                rel.mkdir(parents=True, exist_ok=True)
                (rel / name).write_text((q / name).read_text())
            for name in [*rm, *released]:
                (q / name).unlink()
            (q / "series").write_text("".join(f"{f.name}\n" for f in sorted(q.glob("*.patch"))))
            sh(src, "git", "add", "-A")
            env = {**os.environ, "GIT_AUTHOR_DATE": f"{day}T12:00:00Z", "GIT_COMMITTER_DATE": f"{day}T12:00:00Z"}
            subprocess.run(["git", "commit", "-q", "-m", msg], cwd=src, check=True, env=env)

        step("2026-10-01", "queue three", add=[("baz-fix-race.patch", self.C), ("qux-fix-leak.patch", self.D),
                                               ("foo-fix-overflow.patch", self.A)])
        step("2026-10-05", "Linux 6.18.3", released=["qux-fix-leak.patch"])
        step("2026-10-06", "drop baz patch based on review feedback", rm=["baz-fix-race.patch"])
        step("2026-10-07", "move queues out of the way", rm=["foo-fix-overflow.patch"])
        step("2026-10-08", "move queues back", add=[("foo-fix-overflow.patch", self.A)])
        h = self.data / "stable-queue-history"
        sh(self.tmp, "git", "clone", "-q", "--bare", str(src), str(h))
        return h

    def posted(self, date):
        """The author's backport of C onto the reworked stable code, as posted to the list on ``date``."""
        if not hasattr(self, "_post"):
            sh(self.repo, "git", "checkout", "-q", "-b", "posted", "linux-6.18.y")
            commit(self.repo, f"baz: fix race\n\ncommit {self.C} upstream.",
                   **{"baz.c": fix("baz", ("baz line 5", "baz line 5 REWORKED"), ("baz line 6", "baz line 6 REWORKED FIXED"))})
            self._post = sh(self.repo, "git", "format-patch", "-1", "--stdout", "HEAD")
            sh(self.repo, "git", "checkout", "-q", "master")
        body = self._post
        return re.sub(r"^Date: .*$", f"Date: {date}", body, count=1, flags=re.M)

    def test_only_the_drop_counts(self):
        drops = queue.dropped(self.history(), (6, 18))
        self.assertEqual(list(drops), [self.C])                    # not the release, not the queue moved aside
        self.assertEqual((drops[self.C].file, drops[self.C].date), ("baz-fix-race.patch", "2026-10-06T12:00:00Z"))
        self.assertEqual(queue.dropped(self.data / "stable-queue-history", (6, 1)), {})

    def test_staging_drops_count_and_moves_do_not(self):
        """staging-X.Y/: a file moved into the queue under the same name is not a drop; one
        that leaves staging without entering the queue is, and so is a later queue drop."""
        src = self.tmp / "sq-staging"
        src.mkdir()
        sh(src, "git", "init", "-q", "-b", "master")
        sh(src, "git", "config", "user.email", "t@t")
        sh(src, "git", "config", "user.name", "t")

        def step(day, msg, files):
            for path, sha in files.items():
                f = src / path
                if sha is None:
                    f.unlink()
                else:
                    f.parent.mkdir(parents=True, exist_ok=True)
                    f.write_text(f"Subject: [PATCH] {f.name}\n\ncommit {sha} upstream.\n\n")
            sh(src, "git", "add", "-A")
            env = {**os.environ, "GIT_AUTHOR_DATE": f"{day}T12:00:00Z", "GIT_COMMITTER_DATE": f"{day}T12:00:00Z"}
            subprocess.run(["git", "commit", "-q", "-m", msg], cwd=src, check=True, env=env)

        s, q = "staging-6.18", "queue-6.18"
        step("2026-10-01", "Fixes for all trees", {f"{s}/foo.patch": self.A, f"{s}/baz.patch": self.C,
                                                   f"{s}/qux.patch": self.D})
        step("2026-10-02", "drop baz from staging", {f"{s}/baz.patch": None})
        step("2026-10-03", "drop qux from staging", {f"{s}/qux.patch": None})
        step("2026-10-04", "Fixes for all trees", {f"{s}/qux.patch": self.D})
        step("2026-10-05", "merge staging into queue", {f"{s}/foo.patch": None, f"{q}/foo.patch": self.A,
                                                       f"{s}/qux.patch": None, f"{q}/qux.patch": self.D})
        step("2026-10-06", "drop foo from the queue", {f"{q}/foo.patch": None})
        drops = queue.dropped(src, (6, 18))
        self.assertEqual(sorted(drops), sorted([self.A, self.C]))   # qux came back and was moved: not a drop
        self.assertEqual((drops[self.C].file, drops[self.C].date), (f"{s}/baz.patch", "2026-10-02T12:00:00Z"))
        self.assertEqual((drops[self.A].file, drops[self.A].date), ("foo.patch", "2026-10-06T12:00:00Z"))
        # the same patch staged twice: the removal of the second copy is not a drop
        step("2026-10-07", "Fixes for all trees", {f"{s}/dup.patch": self.B, f"{s}/dup-123.patch": self.B})
        (src / s / "dup-123.patch").write_text((src / s / "dup.patch").read_text())
        sh(src, "git", "commit", "-qam", "byte for byte the same")
        step("2026-10-08", "drop duplicate staging patches", {f"{s}/dup-123.patch": None})
        self.assertNotIn(self.B, queue.dropped(src, (6, 18)))
        step("2026-10-09", "drop dup from staging", {f"{s}/dup.patch": None})
        self.assertEqual(queue.dropped(src, (6, 18))[self.B].file, f"{s}/dup.patch")

    def test_posts_before_the_drop_are_skipped(self):
        drop = queue.dropped(self.history(), (6, 18))[self.C]
        old, new = self.posted("Thu, 1 Oct 2026 08:00:00 +0000"), self.posted("Mon, 12 Oct 2026 08:00:00 +0000")
        self.assertEqual(queue.post_date(old), "2026-10-01T08:00:00Z")
        self.assertEqual(queue.not_dropped([new, old], drop), [new])
        # the same day as the drop (12:00 UTC): the post before it is skipped, the fixed one sent after it is kept
        before, after = self.posted("Tue, 6 Oct 2026 09:00:00 +0000"), self.posted("Tue, 6 Oct 2026 15:30:00 +0200")
        self.assertEqual(queue.post_date(after), "2026-10-06T13:30:00Z")
        self.assertEqual(queue.not_dropped([before, after], drop), [after])
        self.assertEqual(queue.not_dropped([old], None), [old])
        self.assertEqual(queue.post_date("no header"), "")

    def test_cve_does_not_take_a_dropped_post(self):
        from unittest import mock
        self.history()
        self.out.mkdir()
        with open(self.cfg, "a") as fh:
            fh.write("stable_list: true\n")
        for date, outcome in (("Thu, 1 Oct 2026 08:00:00 +0000", "unpatched"),
                              ("Mon, 12 Oct 2026 08:00:00 +0000", "patched")):
            post = self.posted(date)
            with mock.patch("fasttrack.lore.backports", return_value=[post]):
                cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003"])
            r = json.loads((self.out / "cve-result.json").read_text())[0]
            self.assertEqual(r["outcome"], outcome, date)

    def test_cve_without_readable_history_takes_posts_as_before(self):
        from unittest import mock
        self.history()
        self.out.mkdir()
        with open(self.cfg, "a") as fh:
            fh.write("stable_list: true\n")
        post = self.posted("Thu, 1 Oct 2026 08:00:00 +0000")
        with mock.patch("fasttrack.lore.backports", return_value=[post]), \
                mock.patch("fasttrack.queue.dropped", side_effect=subprocess.CalledProcessError(128, "git")):
            cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003"])
        self.assertEqual(json.loads((self.out / "cve-result.json").read_text())[0]["outcome"], "patched")

    def test_cli_lists_dropped_patches_in_the_sets(self):
        self.history()
        d = self.out / "patches" / "6.18"
        d.mkdir(parents=True)
        (d / "fasttrack.json").write_text(json.dumps({"patches": [
            {"filename": "0001-baz.patch", "upstream": self.C, "source": "stable-list", "backport": "cve/CVE-2026-0003/6.18"},
            {"filename": "0002-foo.patch", "upstream": self.A, "source": "stable-list"},
            {"filename": "0003-baz.patch", "upstream": self.C, "source": "mainline"}]}))
        self.assertEqual(cli.main(["--config", str(self.cfg), "dropped"]), 1)
        rows = json.loads((self.out / "dropped.json").read_text())
        self.assertEqual([(r["patch"], r["dropped"]) for r in rows], [("0001-baz.patch", "2026-10-06T12:00:00Z")])

    def test_cve_backport_of_a_dropped_fix_is_listed(self):
        """A cve/ backport whose fix stable review dropped from the series' queue stays in the set, in a list of its own."""
        drops = queue.dropped(self.history(), (6, 18))
        TestRun.cve_backport(self, "CVE-2026-0003", self.C, "baz line 6 REWORKED", "baz line 6 FIXED")
        res = engine.run_series(self.repo, (6, 18), self.records, self.data / "stable-queue", {}, {"6.18": "6.18.2"},
                                remote="none", cve_root=self.tmp / "cve", drops=drops)
        c = next(x for x in res.candidates if x.backport == "CVE-2026-0003/6.18")
        self.assertEqual(c.verdict, engine.ACCEPTED)
        self.assertEqual(c.stable_dropped, f"2026-10-06T12:00:00Z baz-fix-race.patch (stable-queue {drops[self.C].commit[:12]})")
        self.assertEqual([x.upstream for x in res.candidates if x.stable_dropped], [self.C])
        self.assertIn(f"### {emit.DROPPED} (1)", emit.report([res], []))
        e = [x for x in emit.index([res])["CVE-2026-0003"]["6.18"] if x.get("stable_dropped")]
        self.assertEqual((e[0]["status"], e[0]["source"]), ("included", "claude"))
        plain = engine.run_series(self.repo, (6, 18), self.records, self.data / "stable-queue", {}, {"6.18": "6.18.2"},
                                  remote="none", cve_root=self.tmp / "cve")
        self.assertNotIn(emit.DROPPED, emit.report([plain], []))
        # A person checked it: attempts.json "stable_drop_ok" takes it out of the list and keeps the reason.
        attempts = {"CVE-2026-0003": {"6.18": {"outcome": "patched", "stable_drop_ok": {self.C[:12]: "keeps the lock order"}}}}
        report = emit.report([res], [], attempts)
        self.assertNotIn(emit.DROPPED, report)
        self.assertIn(f"Checked against the stable drop (1): CVE-2026-0003 `{self.C[:12]}` — keeps the lock order", report)
        e = [x for x in emit.index([res], attempts)["CVE-2026-0003"]["6.18"] if x.get("stable_dropped")]
        self.assertEqual(e[0]["stable_drop_ok"], "keeps the lock order")
        other = {"CVE-2026-0003": {"6.18": {"stable_drop_ok": {"0123456789ab": "another fix"}}}}
        self.assertIn(f"### {emit.DROPPED} (1)", emit.report([res], [], other))

    def test_sync_keeps_history_without_blobs(self):
        self.history()
        src = self.tmp / "sq-src"
        sh(src, "git", "config", "uploadpack.allowFilter", "true")
        h = self.tmp / "synced"
        sync.queue_history(f"file://{src}", h, 100000)
        sync.queue_history(f"file://{src}", h, 100000)            # the second sync fetches
        self.assertEqual(list(queue.dropped(h, (6, 18))), [self.C])

    def test_cli_without_history(self):
        self.assertEqual(cli.main(["--config", str(self.cfg), "dropped"]), 2)

    def test_drop_at_the_shallow_boundary_is_skipped(self):
        self.history()
        h = self.data / "stable-queue-history"
        sh(self.tmp, "rm", "-rf", str(h))
        sh(self.tmp, "git", "clone", "-q", "--bare", "--shallow-since=2026-10-06",
           f"file://{self.tmp / 'sq-src'}", str(h))                  # the drop commit has no parent here
        self.assertEqual(queue.dropped(h, (6, 18)), {})
        d = self.out / "patches" / "6.18"
        d.mkdir(parents=True)
        (d / "fasttrack.json").write_text(json.dumps({"patches": [
            {"filename": "0001-baz.patch", "upstream": self.C, "source": "stable-list"}]}))
        self.assertEqual(cli.main(["--config", str(self.cfg), "dropped"]), 0)

    def test_cli_dropped_goes_on_when_history_cannot_be_read(self):
        from unittest import mock
        self.history()
        d = self.out / "patches" / "6.18"
        d.mkdir(parents=True)
        (d / "fasttrack.json").write_text(json.dumps({"patches": [
            {"filename": "0001-baz.patch", "upstream": self.C, "source": "stable-list"}]}))
        with mock.patch("fasttrack.queue.dropped", side_effect=subprocess.CalledProcessError(128, "git")):
            self.assertEqual(cli.main(["--config", str(self.cfg), "dropped"]), 0)


class FakeBuilder(build.Builder):
    """Compile check without make: a .c file "fails" when it contains ``broken``."""
    broken = ""

    def prepare(self):
        self.ready = True

    def _make(self, *targets, timeout=0):
        out = []
        for t in (t for t in targets if not t.startswith("-")):
            if self.broken and self.broken in (self.tree / (t[:-2] + ".c")).read_text():
                out += [f"{self.tree}/{t[:-2]}.c:7:1: error: broken build",
                        f"make[2]: *** [scripts/Makefile.build:287: {t}] Error 1"]
        return not out, "\n".join(out)


def fake_builder(broken):
    return lambda tree, out: type("B", (FakeBuilder,), {"broken": broken})(tree, out)


class TestBuildCheck(Fixture):
    def test_run_rejects_patch_that_does_not_build(self):
        res = engine.run_series(self.repo, (6, 18), self.records, self.data / "stable-queue", {},
                                {"6.18": "6.18.2"}, remote="none", builder=fake_builder("foo line 6 FIXED"))
        a = next(c for c in res.candidates if c.upstream == self.A)
        self.assertEqual(a.verdict, engine.CONFLICT)
        self.assertIn("foo.c:7:1: error: broken build", a.build_log)
        self.assertNotIn(str(self.tmp), a.build_log)
        self.assertEqual([c.upstream for c in res.accepted], [self.D])

    def quilt_queue(self, name, sha, body):
        """Queue ``body`` in quilt format, as stable-queue has it: no diff --git or index lines."""
        body = "\n".join(l for l in body.splitlines() if not l.startswith(("diff --git ", "index ")))
        q = self.data / "stable-queue" / "queue-6.18"
        (q / name).write_text(body.replace("\n\n", f"\n\ncommit {sha} upstream.\n\n", 1) + "\n")
        (q / "series").write_text((q / "series").read_text() + name + "\n")
        (self.data / "vulns" / "cve" / "published" / "2026" / "CVE-2026-0005.sha1").write_text(sha + "\n")
        self.records = list(vulns.iter_records(self.data / "vulns"))

    def test_quilt_format_queue_patch_is_build_checked(self):
        foo = (self.repo / "foo.c").read_text().replace("foo line 11", "foo line 11 BROKEN")
        F = commit(self.repo, "foo: queued fix", **{"foo.c": foo})
        self.quilt_queue("quilt.patch", F, sh(self.repo, "git", "format-patch", "-1", "--stdout", F))
        res = engine.run_series(self.repo, (6, 18), self.records, self.data / "stable-queue", {},
                                {"6.18": "6.18.2"}, remote="none", builder=fake_builder("BROKEN"))
        c = next(c for c in res.candidates if c.upstream == F)
        self.assertEqual(c.verdict, engine.CONFLICT)
        self.assertIn("broken build", c.build_log)
        self.assertNotIn(F, [c.upstream for c in res.accepted])

    def test_patch_without_readable_headers_is_rejected(self):
        foo = (self.repo / "foo.c").read_text().replace("foo line 11", "foo line 11 FIXED")
        F = commit(self.repo, "foo: queued fix", **{"foo.c": foo})
        body = sh(self.repo, "git", "format-patch", "-1", "--stdout", F)
        self.quilt_queue("noheader.patch", F, body.replace("--- a/foo.c", "--- foo.c"))
        res = engine.run_series(self.repo, (6, 18), self.records, self.data / "stable-queue", {},
                                {"6.18": "6.18.2"}, remote="none", builder=fake_builder("BROKEN"))
        c = next(c for c in res.candidates if c.upstream == F)
        self.assertEqual((c.verdict, c.reason), (engine.CONFLICT, "cannot read the changed files from the diff headers"))

    def test_file_broken_at_base_is_not_an_error(self):
        res = engine.run_series(self.repo, (6, 18), self.records, self.data / "stable-queue", {},
                                {"6.18": "6.18.2"}, remote="none", builder=fake_builder("foo line 3"))
        self.assertEqual([c.upstream for c in res.accepted], [self.D, self.A])

    def test_backport_on_top_of_backport_for_pick_that_does_not_build(self):
        # Mainline A applies but does not build. cve/0001 backports A; cve/0011 is made on top of it.
        wt = self.tmp / "bp"
        sh(self.repo, "git", "worktree", "add", "-q", "--detach", str(wt), "linux-6.18.y")
        for cve, upstream, old, new in (("CVE-2026-0001", self.A, "foo line 6", "foo line 6 FIX"),
                                        ("CVE-2026-0011", "f" * 40, "foo line 6 FIX", "foo line 6 FIX MORE")):
            f = wt / "foo.c"
            f.write_text(f.read_text().replace(old, new))
            sh(wt, "git", "commit", "-qam", "backport")
            c = engine.Candidate("6.18", upstream, "backport", "claude", [cve], verdict=engine.ACCEPTED,
                                 filename=f"0001-{upstream[:12]}-backport.patch",
                                 patch=sh(wt, "git", "format-patch", "-1", "--stdout"))
            emit.write_patch_dir(self.tmp / "cve" / cve / "6.18", "6.18", "h", "6.18.2", [c])
        res = engine.run_series(self.repo, (6, 18), self.records, self.data / "stable-queue", {},
                                {"6.18": "6.18.2"}, remote="none", builder=fake_builder("foo line 6 FIXED"),
                                cve_root=self.tmp / "cve")
        v = {(c.upstream, c.backport): c.verdict for c in res.candidates}
        self.assertEqual(v[(self.A, "")], engine.BACKPORTED)
        self.assertEqual(v[(self.A, "CVE-2026-0001/6.18")], engine.ACCEPTED)
        self.assertEqual(v[("f" * 40, "CVE-2026-0011/6.18")], engine.ACCEPTED)

    def test_backport_needs_prerequisite_from_superseded_set(self):
        # cve/0001 holds a prerequisite (bar.c) and the backport of A. Mainline A applies, so the
        # set is superseded in the first pass, but A and cve/0011 build only with the prerequisite.
        class B(FakeBuilder):
            def _make(self, *targets, timeout=0):
                out = []
                for t in (t for t in targets if not t.startswith("-")):
                    text = (self.tree / (t[:-2] + ".c")).read_text()
                    if ("foo line 6 FIXED" in text or "USES" in text) and \
                            "PROVIDED" not in (self.tree / "bar.c").read_text():
                        out.append(f"{self.tree}/{t[:-2]}.c:7:1: error: missing prerequisite")
                return not out, "\n".join(out)

        wt = self.tmp / "bp"
        sh(self.repo, "git", "worktree", "add", "-q", "--detach", str(wt), "linux-6.18.y")

        def made(filename, upstream, name, old, new):
            f = wt / name
            f.write_text(f.read_text().replace(old, new))
            sh(wt, "git", "commit", "-qam", "backport")
            return engine.Candidate("6.18", upstream, "backport", "claude", [], verdict=engine.ACCEPTED,
                                    filename=filename,
                                    patch=sh(wt, "git", "format-patch", "-1", "--stdout"))
        pre = made("0001-pre.patch", "d" * 40, "bar.c", "bar line 3\n", "bar line 3 PROVIDED\n")
        a = made("0002-a.patch", self.A, "foo.c", "foo line 6\n", "foo line 6 FIXED\n")
        emit.write_patch_dir(self.tmp / "cve" / "CVE-2026-0001" / "6.18", "6.18", "h", "6.18.2", [pre, a])
        q = made("0001-q.patch", "f" * 40, "qux.c", "qux line 0\n", "qux line 0 USES\n")
        emit.write_patch_dir(self.tmp / "cve" / "CVE-2026-0011" / "6.18", "6.18", "h", "6.18.2", [q])
        res = engine.run_series(self.repo, (6, 18), self.records, self.data / "stable-queue", {},
                                {"6.18": "6.18.2"}, remote="none", builder=B, cve_root=self.tmp / "cve")
        v = {(c.upstream, c.backport): c.verdict for c in res.candidates}
        self.assertEqual(v[(self.A, "")], engine.BACKPORTED)
        self.assertEqual(v[("d" * 40, "CVE-2026-0001/6.18")], engine.ACCEPTED)
        self.assertEqual(v[("f" * 40, "CVE-2026-0011/6.18")], engine.ACCEPTED)

    def test_pick_goes_after_sets_its_backport_was_made_on(self):
        # cve/0001 adds an API (bar.c). cve/0011 backports A on top of it. Mainline A applies,
        # so cve/0011 is superseded; A must still come after cve/0001.
        wt = self.tmp / "bp"
        sh(self.repo, "git", "worktree", "add", "-q", "--detach", str(wt), "linux-6.18.y")
        for cve, upstream, name, old, new in (("CVE-2026-0001", "d" * 40, "bar.c", "bar line 3\n", "bar line 3 API\n"),
                                              ("CVE-2026-0011", self.A, "foo.c", "foo line 6\n", "foo line 6 FIXED\n")):
            f = wt / name
            f.write_text(f.read_text().replace(old, new))
            sh(wt, "git", "commit", "-qam", "backport")
            c = engine.Candidate("6.18", upstream, "backport", "claude", [cve], verdict=engine.ACCEPTED,
                                 filename=f"0001-{upstream[:12]}-backport.patch",
                                 patch=sh(wt, "git", "format-patch", "-1", "--stdout"))
            emit.write_patch_dir(self.tmp / "cve" / cve / "6.18", "6.18", "h", "6.18.2", [c])
        res = engine.run_series(self.repo, (6, 18), self.records, self.data / "stable-queue", {},
                                {"6.18": "6.18.2"}, remote="none", cve_root=self.tmp / "cve")
        v = {(c.upstream, c.backport): c.verdict for c in res.candidates}
        self.assertEqual(v[(self.A, "CVE-2026-0011/6.18")], engine.SUPERSEDED)
        order = [(c.upstream, c.backport) for c in res.accepted]
        self.assertLess(order.index(("d" * 40, "CVE-2026-0001/6.18")), order.index((self.A, "")))

    def test_claude_backport_that_does_not_build(self):
        rec = vulns.find(self.data / "vulns", "CVE-2026-0001")
        bld = fake_builder("foo line 6 FIXED")
        res = incident.resolve(self.data / "linux", (6, 18), "CVE-2026-0001", rec.fix_commits, rec,
                               self.data / "stable-queue", builder=bld)
        self.assertEqual(res.outcome, "unpatched")
        wdir = incident.prepare_work(self.data / "linux", res, self.out / "work")
        self.assertIn("do not build", (wdir / "BRIEF.md").read_text())
        # the backport keeps the broken line: rejected, and the next brief shows why
        tree = wdir / "tree"
        sh(tree, "sed", "-i", "s/foo line 6/foo line 6 FIXED/", "foo.c")
        sh(tree, "git", "-c", "user.name=c", "-c", "user.email=c@c", "commit", "-qam", "foo: fix overflow",
           "-m", f"commit {self.A} upstream.")
        incident.collect_work(self.data / "linux", res, wdir, bld)
        self.assertEqual(res.outcome, "unpatched")
        self.assertTrue((wdir / "build-errors.log").exists())
        incident.prepare_work(self.data / "linux", res, self.out / "work")
        self.assertIn("earlier backport", (wdir / "BRIEF.md").read_text())
        # a backport that builds clears the log
        tree = wdir / "tree"
        sh(tree, "sed", "-i", "s/foo line 6/foo line 6 FIX/", "foo.c")
        sh(tree, "git", "-c", "user.name=c", "-c", "user.email=c@c", "commit", "-qam", "foo: fix overflow",
           "-m", f"commit {self.A} upstream.")
        incident.collect_work(self.data / "linux", res, wdir, bld)
        self.assertEqual(res.outcome, "patched-needs-review")
        self.assertFalse((wdir / "build-errors.log").exists())

    def test_target_for_included_c(self):
        t = self.tmp / "k"
        (t / "kernel").mkdir(parents=True)
        (t / "kernel" / "Makefile").write_text("obj-y += build_policy.o\n")
        (t / "kernel" / "build_policy.c").write_text('# include "ext.c"\n')
        b = build.Builder(t, t / "out")
        self.assertEqual(b.target("kernel/ext.c"), "kernel/build_policy.o")
        self.assertEqual(b.target("kernel/build_policy.c"), "kernel/build_policy.o")

    def test_blame_header_change_not_the_patch_on_the_file(self):
        # X changes drv/a.h; f.c, the 4th includer, then breaks. Y only touches f.c.
        class B(FakeBuilder):
            def _make(self, *targets, timeout=0):
                out = []
                for t in (t for t in targets if not t.startswith("-")):
                    if "OLD" in (self.tree / (t[:-2] + ".c")).read_text() and \
                            "NEW" in (self.tree / "drv" / "a.h").read_text():
                        out += [f"{self.tree}/{t[:-2]}.c:1:1: error: old call",
                                f"make[2]: *** [scripts/Makefile.build:287: {t}] Error 1"]
                return not out, "\n".join(out)

        t = self.tmp / "k"
        (t / "drv").mkdir(parents=True)
        sh(t, "git", "init", "-q")
        (t / "drv" / "a.h").write_text("api\n")
        for n in ("a1", "a2", "a3"):
            (t / "drv" / f"{n}.c").write_text('#include "a.h"\n')
        (t / "drv" / "f.c").write_text('#include "a.h"\nOLD\nline\n')
        sh(t, "git", "add", "-A")
        sh(t, "git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "base")
        patches = []
        for name, old, new in (("drv/a.h", "api", "NEW api"), ("drv/f.c", "line", "line fixed")):
            (t / name).write_text((t / name).read_text().replace(old, new))
            sh(t, "git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qam", name)
            patches.append(sh(t, "git", "format-patch", "-1", "--stdout"))
        bad = B(t, t / "out").batch_regressions(patches, build.worktree_flip(t))
        self.assertEqual(list(bad), [0])


class TestFingerprint(Fixture):
    def test_changes_with_upstream_heads(self):
        urls = {"vulns": str(self.data / "linux"), "stable_queue": str(self.data / "linux"),
                "linux": str(self.data / "linux"), "kev": "file:///nonexistent", "releases": "file:///nonexistent"}
        fp = lambda: sync.fingerprint(["6.18"], urls, [self.cfg])
        first = fp()
        self.assertEqual(fp(), first)
        sh(self.data / "linux", "git", "update-ref", "refs/heads/linux-6.18.y", self.A)
        self.assertNotEqual(fp(), first)

    def test_changes_with_attempts(self):
        # A reviewed "not affected" in attempts.json changes report.md: a run is due.
        import contextlib, io
        repo = str(self.data / "linux")
        with open(self.cfg, "a") as fh:
            fh.write(f"sources: {{vulns: {repo}, stable_queue: {repo}, linux: {repo}, "
                     "kev: 'file:///nonexistent', releases: 'file:///nonexistent'}\n")

        def fp():
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                cli.main(["--config", str(self.cfg), "fingerprint"])
            return buf.getvalue().split()[-1]
        first = fp()
        self.out.mkdir(parents=True, exist_ok=True)
        (self.out / "attempts.json").write_text('{"CVE-2026-0003": {"6.18": {"reviewed": "2026-11-01"}}}\n')
        self.assertNotEqual(fp(), first)


class TestExpiry(Fixture):
    def _land_in_stable(self, sha, sub):
        sh(self.repo, "git", "checkout", "-q", "linux-6.18.y")
        sh(self.repo, "git", "cherry-pick", sha)
        commit(self.repo, f"Linux 6.18.{sub}", Makefile=makefile(sub))
        sh(self.repo, "git", "checkout", "-q", "master")
        sh(self.tmp, "git", "-C", str(self.data / "linux"), "fetch", "-q", str(self.repo),
           "+refs/heads/linux-6.18.y:refs/remotes/origin/linux-6.18.y")

    def test_run_drops_patches_stable_absorbed(self):
        cli.main(["--config", str(self.cfg), "run"])
        self.assertEqual(len(list((self.out / "patches" / "6.18").glob("*.patch"))), 2)
        self._land_in_stable(self.A, 3)                       # CVE record still lags
        cli.main(["--config", str(self.cfg), "run"])
        names = [p.name for p in (self.out / "patches" / "6.18").glob("*.patch")]
        self.assertEqual(len(names), 1)
        self.assertNotIn(self.A[:12], " ".join(names))
        self.assertIn("retired 6.18: 1", (self.out / "report.md").read_text())

    def test_prune_retires_incidents(self):
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0001", "CVE-2026-0006", "--adapt"])
        cve = self.out / "cve"
        self.assertTrue((cve / "CVE-2026-0001" / "6.18").is_dir())
        cli.main(["--config", str(self.cfg), "prune"])
        self.assertTrue((cve / "CVE-2026-0001" / "6.18").is_dir())  # nothing landed yet
        self._land_in_stable(self.A, 3)
        cli.main(["--config", str(self.cfg), "prune"])
        self.assertFalse((cve / "CVE-2026-0001").exists())
        self.assertTrue((cve / "CVE-2026-0006" / "6.18").is_dir())

    def test_prune_retires_set_with_overlapping_patches(self):
        # The second patch changes the line the first one adds. Stable takes both.
        wt = self.tmp / "bp"
        sh(self.repo, "git", "worktree", "add", "-q", "--detach", str(wt), "linux-6.18.y")
        cands = []
        for i, (old, new) in enumerate((("foo line 6\n", "foo line 6 FIXED\n"),
                                        ("foo line 6 FIXED\n", "foo line 6 FIXED MORE\n")), 1):
            (wt / "foo.c").write_text((wt / "foo.c").read_text().replace(old, new))
            sh(wt, "git", "commit", "-qam", f"foo: part {i}")
            cands.append(engine.Candidate("6.18", "", f"part {i}", "claude", ["CVE-2026-0001"],
                                          filename=f"000{i}-part.patch",
                                          patch=sh(wt, "git", "format-patch", "-1", "--stdout")))
        d = self.out / "cve" / "CVE-2026-0001" / "6.18"
        emit.write_patch_dir(d, "6.18", "h", "6.18.2", cands)
        cli.main(["--config", str(self.cfg), "prune"])
        self.assertTrue(d.is_dir())                                    # nothing landed yet
        sh(self.repo, "git", "checkout", "-q", "linux-6.18.y")
        sh(self.repo, "git", "merge", "-q", "--ff-only", sh(wt, "git", "rev-parse", "HEAD").strip())
        commit(self.repo, "Linux 6.18.3", Makefile=makefile(3))
        sh(self.repo, "git", "checkout", "-q", "master")
        sh(self.tmp, "git", "-C", str(self.data / "linux"), "fetch", "-q", str(self.repo),
           "+refs/heads/linux-6.18.y:refs/remotes/origin/linux-6.18.y")
        cli.main(["--config", str(self.cfg), "prune"])
        self.assertFalse(d.exists())

    def test_prune_retires_set_stable_backported_differently(self):
        # Stable takes its own backport of A: the set does not reverse-apply, but it is not needed.
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0001", "--adapt"])
        d = self.out / "cve" / "CVE-2026-0001" / "6.18"
        self.assertTrue(d.is_dir())
        sh(self.repo, "git", "checkout", "-q", "linux-6.18.y")
        foo = (self.repo / "foo.c").read_text().replace("foo line 6\n", "foo line 6 FIXED BY STABLE\n")
        commit(self.repo, f"foo: fix the bug\n\ncommit {self.A} upstream.", **{"foo.c": foo})
        commit(self.repo, "Linux 6.18.3", Makefile=makefile(3))
        sh(self.repo, "git", "checkout", "-q", "master")
        sh(self.tmp, "git", "-C", str(self.data / "linux"), "fetch", "-q", str(self.repo),
           "+refs/heads/linux-6.18.y:refs/remotes/origin/linux-6.18.y")
        cli.main(["--config", str(self.cfg), "prune"])
        self.assertFalse(d.exists())

    def test_prune_keeps_set_when_stable_reverted_its_backport(self):
        # Stable takes its own backport of A and reverts it: the set is still needed.
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0001", "--adapt"])
        d = self.out / "cve" / "CVE-2026-0001" / "6.18"
        self.assertTrue(d.is_dir())
        sh(self.repo, "git", "checkout", "-q", "linux-6.18.y")
        plain = (self.repo / "foo.c").read_text()
        own = commit(self.repo, f"foo: fix the bug\n\ncommit {self.A} upstream.",
                     **{"foo.c": plain.replace("foo line 6\n", "foo line 6 FIXED BY STABLE\n")})
        commit(self.repo, f"Revert \"foo: fix the bug\"\n\nThis reverts commit {own} which is\n"
                          f"commit {self.A} upstream.\n\nIt does not build here.", **{"foo.c": plain})
        commit(self.repo, "Linux 6.18.3", Makefile=makefile(3))
        sh(self.repo, "git", "checkout", "-q", "master")
        sh(self.tmp, "git", "-C", str(self.data / "linux"), "fetch", "-q", str(self.repo),
           "+refs/heads/linux-6.18.y:refs/remotes/origin/linux-6.18.y")
        cli.main(["--config", str(self.cfg), "prune"])
        self.assertTrue(d.is_dir())


class TestHints(Fixture):
    def test_prerequisite_hint(self):
        pre = commit(self.repo, "baz: refactor locking", **{"baz.c": lines("baz") + "lock\n"})
        fixc = commit(self.repo, "baz: fix late", **{"baz.c": lines("baz").replace("baz line 2", "baz line 2 X") + "lock\n"})
        from fasttrack import gitutil
        hints = gitutil.prerequisite_hints(self.repo, "linux-6.18.y", fixc, ["baz.c"])
        self.assertEqual([h.split(" ", 1)[1] for h in hints], ["baz: fix race", "baz: refactor locking"])

    def test_new_names(self):
        from fasttrack import gitutil
        patch = ("--- a/x.c\n+++ b/x.c\n@@ -1,2 +1,2 @@\n-\tif (flags & F_NEXT)\n"
                 "+\tif (extra[i].flags & F_NEXT) /* use_shadow */\n+\treturn 0;\n")
        self.assertEqual(gitutil.new_names(patch), ["extra"])           # not comments, keywords or locals

    def test_behaviour_hint(self):
        """Only the commit that changed a line using the name the fix relies on, however many touch the file."""
        from fasttrack import gitutil
        body = lines("baz")
        shadow = commit(self.repo, "baz: keep shadow flags",
                        **{"baz.c": body.replace("baz line 3", "baz line 3 shadow_flags(desc)")})
        commit(self.repo, "baz: tidy comment", **{"baz.c": body.replace("baz line 3", "baz line 3 shadow_flags(desc)")
                                                  .replace("baz line 9", "baz line 9 /* tidy */")})
        fixc = commit(self.repo, "baz: use shadow flags", **{
            "baz.c": body.replace("baz line 3", "baz line 3 shadow_flags(desc)")
                         .replace("baz line 9", "baz line 9 /* tidy */")
                         .replace("baz line 7", "baz line 7 shadow_flags(desc) on detach")})
        patch = gitutil.format_patch(self.repo, fixc)
        names, hints = gitutil.behaviour_hints(self.repo, "linux-6.18.y", fixc, ["baz.c"], patch)
        self.assertIn("shadow_flags", names)
        self.assertEqual(hints, [f"{shadow[:12]} baz: keep shadow flags"])

    def test_same_code_elsewhere(self):
        from fasttrack import gitutil
        line = "x = table[index]->field(value);"
        sh(self.repo, "git", "checkout", "-q", "-b", "siblings", "linux-6.18.y")
        commit(self.repo, "two copies", **{"a.c": f"\t{line}\n", "b.c": f"\t{line}\n", "c.c": "\tshort(x);\n"})
        sh(self.repo, "git", "checkout", "-q", "master")
        patch = (f"--- a/a.c\n+++ b/a.c\n@@ -1 +1 @@\n-\t{line}\n+\tx = table[idx]->field(value);\n"
                 "--- a/c.c\n+++ b/c.c\n@@ -1 +1 @@\n-\tshort(x);\n+\tshort(y);\n")
        self.assertEqual(gitutil.same_code_elsewhere(self.repo, "siblings", patch), {"b.c": [line]})

    def test_work_package_carries_checks_and_skills(self):
        (self.repo / "agents" / "skills" / "stable-tag").mkdir(parents=True)
        commit(self.repo, "agents: add skills", **{"agents/skills/stable-tag/SKILL.md":
               "---\nname: stable-tag\nallowed-tools:\n  - Bash\n  - WebFetch\ndescription: tags\n---\nbody\n"})
        sh(self.tmp, "git", "-C", str(self.data / "linux"), "fetch", "-q", str(self.repo),
           "+refs/heads/master:refs/remotes/origin/master")
        self.out.mkdir()
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003", "--package"])
        wdir = self.out / "work" / "CVE-2026-0003" / "6.18"
        brief = (wdir / "BRIEF.md").read_text()
        self.assertEqual((wdir / ".claude" / "skills" / "stable-tag" / "SKILL.md").read_text(),
                         "---\nname: stable-tag\ndescription: tags\n---\nbody\n")   # no allowed-tools
        self.assertIn("are in `.claude/skills/` (`stable-tag`)", brief)
        self.assertIn("## Prerequisites checked", brief)
        self.assertIn("## Same defect elsewhere", brief)

    def test_work_package_without_skills(self):
        self.out.mkdir()
        cli.main(["--config", str(self.cfg), "cve", "CVE-2026-0003", "--package"])
        wdir = self.out / "work" / "CVE-2026-0003" / "6.18"
        self.assertFalse((wdir / ".claude").exists())
        self.assertNotIn(".claude/skills", (wdir / "BRIEF.md").read_text())


class TestShallowBoundary(Fixture):
    """A fix merged from a topic branch that started before the cut: in the mirror
    its parent is gone, so a local format-patch would emit the whole tree."""

    def test_boundary_fix_uses_real_patch(self):
        from fasttrack import gitutil
        r = self.repo
        sh(r, "git", "checkout", "-q", "-b", "topic", self.rc1)
        (r / "newdrv.c").write_bytes(b"int x; /* caf\xc0 */\n")     # not UTF-8 on purpose
        sh(r, "git", "add", "newdrv.c")
        sh(r, "git", "commit", "-q", "-m", "newdrv: fix bounds")
        F = sh(r, "git", "rev-parse", "HEAD").strip()
        sh(r, "git", "checkout", "-q", "master")
        sh(r, "git", "merge", "-q", "--no-ff", "-m", "Merge topic", "topic")
        sh(r, "git", "tag", "v6.18", self.rc1)
        pub = self.data / "vulns" / "cve" / "published" / "2026"
        (pub / "CVE-2026-0007.json").write_text(json.dumps({"cveMetadata": {"cveId": "CVE-2026-0007"},
            "containers": {"cna": {"title": "t", "affected": [{"product": "Linux", "versions": AFFECTED}]}}}))
        (pub / "CVE-2026-0007.sha1").write_text(F + "\n")

        mirror = self.tmp / "shallow"
        sync.fetch_linux(mirror, f"file://{r}", ["6.18"], shallow=True)
        self.assertTrue(gitutil.is_boundary(mirror, F))
        self.assertIn("Makefile", gitutil.format_patch(mirror, F))       # the bug: whole tree
        served = self.tmp / "served"
        served.mkdir()
        (served / f"{F}.patch").write_bytes(sh_bytes(r, "git", "format-patch", "-1", "--stdout", F))
        old = gitutil.PATCH_URLS
        gitutil.PATCH_URLS = [f"file://{served}/{{sha}}.patch"]
        try:
            records = list(vulns.iter_records(self.data / "vulns"))
            res = engine.run_series(mirror, (6, 18), records, None, {}, {})
            c = next(c for c in res.candidates if c.upstream == F)
            self.assertEqual(c.verdict, engine.ACCEPTED)
            self.assertNotIn("Makefile", c.patch)
            d = emit.write_series_dir(self.out, res)
            raw = next(d.glob(f"*{F[:12]}*")).read_bytes()
            self.assertIn(b"caf\xc0", raw)                                   # bytes preserved
            self.assertTrue((mirror / "fasttrack-patches" / f"{F}.patch").exists())  # cached
        finally:
            gitutil.PATCH_URLS = old

    def test_boundary_without_download_is_reported_not_fatal(self):
        from fasttrack import gitutil
        old = gitutil.PATCH_URLS
        gitutil.PATCH_URLS = ["file:///nonexistent/{sha}"]
        try:
            sh(self.repo, "git", "tag", "v6.18", self.rc1)
            mirror = self.tmp / "shallow"
            sync.fetch_linux(mirror, f"file://{self.repo}", ["6.18"], shallow=True)
            base = sh(mirror, "git", "rev-list", "--max-parents=0", "origin/master").split()
            self.assertTrue(base and gitutil.is_boundary(mirror, base[0]))
            with self.assertRaises(gitutil.GitError):
                gitutil.upstream_patch(mirror, base[0])
        finally:
            gitutil.PATCH_URLS = old


class TestStableBranchesOnly(Fixture):
    """mainline_branch: false — fixes not in any mirrored branch are downloaded."""

    def test_same_verdicts_without_master(self):
        from fasttrack import gitutil
        mirror = self.tmp / "two-branches"
        sync.fetch_linux(mirror, f"file://{self.repo}", ["6.18"], shallow=False, mainline=False)
        self.assertFalse(gitutil.present(mirror, self.A))
        served = self.tmp / "served"
        served.mkdir()
        for sha in (self.A, self.C, self.D, self.E):
            (served / f"{sha}.patch").write_bytes(sh_bytes(self.repo, "git", "format-patch", "-1", "--stdout", sha))
        old = gitutil.PATCH_URLS
        gitutil.PATCH_URLS = [f"file://{served}/{{sha}}.patch"]
        try:
            res = engine.run_series(mirror, (6, 18), self.records, self.data / "stable-queue", {}, {})
            v = {c.upstream: c.verdict for c in res.candidates}
            self.assertEqual(v[self.A], engine.ACCEPTED)
            self.assertEqual(v[self.C], engine.CONFLICT)
            self.assertEqual(v[self.E], engine.CONFLICT)
            self.assertEqual([c.upstream for c in res.accepted], [self.D, self.A])
            self.assertEqual(next(c for c in res.candidates if c.upstream == self.A).subject, "foo: fix overflow")
            self.assertEqual(next(c for c in res.candidates if c.upstream == self.C).files, ["baz.c"])
            r = incident.resolve(mirror, (6, 18), "CVE-2026-0006", [self.E],
                                 vulns.find(self.data / "vulns", "CVE-2026-0006"), None, adapt=True)
            self.assertEqual(r.outcome, "patched-needs-review")       # 3-way apply, not cherry-pick
        finally:
            gitutil.PATCH_URLS = old


class TestShallow(Fixture):
    def test_shallow_mirror_is_sufficient(self):
        # history before the release tag must not be needed
        sh(self.repo, "git", "checkout", "-q", "-b", "old", "master~5")
        commit(self.repo, "pre-release noise", **{"foo.c": lines("foo") + "old\n"})
        sh(self.repo, "git", "checkout", "-q", "master")
        base = sh(self.repo, "git", "merge-base", "master", "linux-6.18.y").strip()
        sh(self.repo, "git", "tag", "v6.18", self.rc1)    # cut below base; base is the first kept commit
        sh(self.repo, "git", "config", "uploadpack.allowFilter", "true")
        mirror = self.tmp / "shallow"
        sync.fetch_linux(mirror, f"file://{self.repo}", ["6.18", "7.3"], shallow=True)
        self.assertTrue((mirror / "shallow").exists())
        self.assertEqual(sync.shallow_boundary(["7.3", "6.18"]), "v6.18")
        self.assertNotIn(self.rc1, sh(mirror, "git", "rev-list", "--all"))           # history really cut
        res = engine.run_series(mirror, (6, 18), self.records, self.data / "stable-queue", {}, {})
        v = {c.upstream: c.verdict for c in res.candidates}
        self.assertEqual(v[self.A], engine.ACCEPTED)
        self.assertEqual(v[self.C], engine.CONFLICT)
        # hints work without a merge-base: a mainline baz.c change the stable branch lacks
        hint = next(c for c in res.candidates if c.upstream == self.C)
        self.assertEqual(hint.files, ["baz.c"])
        r = incident.resolve(mirror, (6, 18), "CVE-2026-0006", [self.E],
                             vulns.find(self.data / "vulns", "CVE-2026-0006"), None, adapt=True)
        self.assertEqual(r.outcome, "patched-needs-review")
        # second sync is a plain incremental fetch
        sync.fetch_linux(mirror, f"file://{self.repo}", ["6.18", "7.3"], shallow=True)


class TestMirrorSources(Fixture):
    """GitHub mirrors: Linus' tree on branch mainline, the workflow on the default branch."""

    def test_mainline_ref_is_stored_as_origin_master(self):
        sh(self.repo, "git", "branch", "mainline", self.A)
        mirror = self.tmp / "mirror"
        sync.fetch_linux(mirror, f"file://{self.repo}", ["6.18"], shallow=False, mainline_ref="mainline")
        self.assertEqual(sh(mirror, "git", "rev-parse", "refs/remotes/origin/master").strip(), self.A)

    def test_missing_mainline_ref_only_warns(self):
        mirror = self.tmp / "mirror"
        sync.fetch_linux(mirror, f"file://{self.repo}", ["6.18"], shallow=False, mainline_ref="nope")
        self.assertTrue(sh(mirror, "git", "rev-parse", "refs/remotes/origin/linux-6.18.y").strip())
        self.assertNotIn("refs/remotes/origin/master", sh(mirror, "git", "for-each-ref"))

    def test_master_is_read_not_the_default_branch(self):
        def source(name, files):
            r = self.tmp / name
            r.mkdir()
            sh(r, "git", "init", "-q", "-b", "master")
            for f in files:
                (r / f).parent.mkdir(parents=True, exist_ok=True)
            commit(r, "data", **files)
            sh(r, "git", "checkout", "-q", "--orphan", "armbian-mirror")
            sh(r, "git", "rm", "-q", "-rf", ".")
            commit(r, "workflow", **{"README.md": "mirror\n"})
            return r
        vulns = source("vulns-src", {"v.json": "{}\n"})
        sync._shallow(f"file://{vulns}", self.tmp / "vulns")
        self.assertTrue((self.tmp / "vulns" / "v.json").exists())
        self.assertFalse((self.tmp / "vulns" / "README.md").exists())
        queue = source("queue-src", {"queue-6.18/series": "a.patch\n", "releases/x": "old\n"})
        sync._sparse_queue(f"file://{queue}", self.tmp / "queue")
        self.assertTrue((self.tmp / "queue" / "queue-6.18" / "series").exists())
        self.assertFalse((self.tmp / "queue" / "releases").exists())
        # A cached clone follows a new source URL.
        moved = self.tmp / "vulns-moved"
        sh(self.tmp, "git", "clone", "-q", "--mirror", str(vulns), str(moved))
        sh(vulns, "git", "checkout", "-q", "master")
        commit(vulns, "more", **{"w.json": "{}\n"})
        sh(vulns, "git", "push", "-q", str(moved), "master")
        sync._shallow(f"file://{moved}", self.tmp / "vulns")
        self.assertEqual(sh(self.tmp / "vulns", "git", "remote", "get-url", "origin").strip(), f"file://{moved}")
        self.assertTrue((self.tmp / "vulns" / "w.json").exists())

    def test_fingerprint_reads_master(self):
        src = self.tmp / "fp-src"
        src.mkdir()
        sh(src, "git", "init", "-q", "-b", "master")
        commit(src, "data", **{"v.json": "{}\n"})
        sh(src, "git", "branch", "armbian-mirror")
        sh(src, "git", "symbolic-ref", "HEAD", "refs/heads/armbian-mirror")
        urls = {"vulns": str(src), "stable_queue": str(src), "linux": str(self.data / "linux"),
                "kev": "file:///nonexistent", "releases": "file:///nonexistent"}
        first = sync.fingerprint(["6.18"], urls, [self.cfg])
        sh(src, "git", "checkout", "-q", "master")
        commit(src, "new CVE", **{"w.json": "{}\n"})
        sh(src, "git", "symbolic-ref", "HEAD", "refs/heads/armbian-mirror")
        self.assertNotEqual(sync.fingerprint(["6.18"], urls, [self.cfg]), first)


class TestSyncRetry(unittest.TestCase):
    """A network git command that fails once (HTTP 502) is retried."""

    def setUp(self):
        self.calls, self.sleeps = [], []
        self._run, self._sleep = subprocess.run, sync.time.sleep
        sync.time.sleep = self.sleeps.append

    def tearDown(self):
        sync.subprocess.run, sync.time.sleep = self._run, self._sleep

    def fake(self, fails):
        def run(cmd, **kw):
            self.calls.append(cmd)
            if len(self.calls) <= fails:
                raise subprocess.CalledProcessError(128, cmd)
            return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")
        sync.subprocess.run = run

    def test_fetch_retried(self):
        self.fake(fails=1)
        sync._git("-C", "x", "fetch", "--depth", "1", "origin", "HEAD")
        self.assertEqual(len(self.calls), 2)
        self.assertEqual(self.sleeps, [sync.RETRY_DELAYS[0]])

    def test_fetch_gives_up(self):
        self.fake(fails=99)
        with self.assertRaises(subprocess.CalledProcessError):
            sync._git("clone", "url", "dest")
        self.assertEqual(len(self.calls), len(sync.RETRY_DELAYS) + 1)

    def test_local_command_not_retried(self):
        self.fake(fails=1)
        with self.assertRaises(subprocess.CalledProcessError):
            sync._git("-C", "x", "reset", "--hard", "FETCH_HEAD")
        self.assertEqual(len(self.calls), 1)


if __name__ == "__main__":
    unittest.main()
