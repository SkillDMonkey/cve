"""ksec-fasttrack: gather kernel security patches, verify them, list what is unpatched,
and build the missing ones (optionally with Claude).

    fasttrack sync                          pull all upstream sources
    fasttrack run                           patches/<series>/ + report + unpatched.json
    fasttrack cve CVE-2026-1234 [...]       one or more specific incidents
    fasttrack cve --commit <sha> --id NAME  incident with no CVE record yet
    fasttrack cve --unpatched               every issue the last run could not patch
    fasttrack prune                         delete incident patches stable has absorbed
    fasttrack dropped                       stable-list patches in the sets that stable review dropped
    fasttrack why CVE-2026-1234 [...]       is a CVE covered, and if not, why
        --adapt     also try a 3-way cherry-pick (marked for review)
        --claude    build a work package and let Claude Code make the backport
"""

from __future__ import annotations

import argparse
import concurrent.futures
import functools
import json
import logging
import os
import shutil
import subprocess
import sys
import time
from dataclasses import asdict
from pathlib import Path

import yaml

from . import build, built, emit, engine, feeds, followups, gitutil, incident, lore, queue, sync, vulns

log = logging.getLogger("fasttrack")


def _logging(verbose: int) -> None:
    """-v: progress per step and per patch. -vv: also every git command."""
    log.setLevel((logging.WARNING, logging.INFO, logging.DEBUG)[min(verbose, 2)])
    if not log.handlers:
        h = logging.StreamHandler(sys.stdout)
        h.setFormatter(logging.Formatter("%(asctime)s %(message)s", "%H:%M:%S"))
        log.addHandler(h)


def _series(text: str) -> tuple[int, int]:
    a, b = str(text).split(".")[:2]
    return int(a), int(b)


def _cfg(args) -> dict:
    cfg = yaml.safe_load(Path(args.config).read_text()) or {}
    cfg.setdefault("data", "data")
    cfg.setdefault("out", "out")
    if getattr(args, "out", None):
        cfg["out"] = args.out
    return cfg


def cmd_fingerprint(args) -> int:
    """Print a hash that changes when a run could give a different result."""
    cfg = _cfg(args)
    # cve/ backports join the patch set, so a merged one is a new input too.
    # attempts.json too: a reviewed "not affected" changes the report.
    code = sorted(Path(__file__).parent.glob("*.py")) + [Path(args.config)] + \
        sorted(Path(cfg["out"]).glob("cve/*/*/*")) + sorted(Path(cfg["out"]).glob("attempts.json"))
    print(sync.fingerprint([str(s) for s in cfg["series"]], cfg.get("sources"), code))
    return 0


def cmd_sync(args) -> int:
    cfg = _cfg(args)
    sync.sync(Path(cfg["data"]), [str(s) for s in cfg["series"]], cfg.get("sources"),
              shallow=bool(cfg.get("shallow", True)), mainline=bool(cfg.get("mainline_branch", True)),
              mainline_ref=str(cfg.get("mainline_ref", "master")),
              queue_days=int(cfg.get("stable_queue_history_days", 0)))
    return 0


def _drops(data: Path):
    """series label → {upstream sha: queue.Drop}, read once per series; None without the history clone."""
    history = data / "stable-queue-history"
    if not (history / "objects").is_dir():
        return None
    return functools.lru_cache(maxsize=None)(lambda label: queue.dropped(history, _series(label)))


def _stable_list(cfg: dict, data: Path):
    """lore.backports, without the posts that stable review dropped from the queue."""
    if not cfg.get("stable_list"):
        return None
    drops = _drops(data)
    if drops is None:
        return lore.backports

    def posts(sha: str, label: str) -> list[str]:
        found = lore.backports(sha, label)
        try:
            drop = drops(label).get(sha) if found else None
        except (OSError, subprocess.CalledProcessError) as e:     # e.g. the fetch of a dropped file failed
            log.warning("%s: stable-queue history not read (%s); stable-list posts not checked for drops", label, e)
            return found
        kept = queue.not_dropped(found, drop)
        if len(kept) < len(found):
            log.info("%s %s: %d stable-list post(s) skipped: stable dropped %s on %s (stable-queue %s)",
                     sha[:12], label, len(found) - len(kept), drop.file, drop.date, drop.commit[:12])
        return kept
    return posts


def cmd_run(args) -> int:
    cfg = _cfg(args)
    data, out = Path(cfg["data"]), Path(cfg["out"])
    out.mkdir(parents=True, exist_ok=True)

    records = list(vulns.iter_records(data / "vulns", since_year=int(cfg.get("cve_since_year", 2024))))
    kev = feeds.load_kev(data / "kev.json")
    releases = feeds.load_releases(data / "releases.json")
    log.info("%d CVE records since %s, %d KEV entries, latest releases %s", len(records),
             cfg.get("cve_since_year", 2024), len(kev), releases or "unknown")
    queue_root = data / "stable-queue"
    drops = _drops(data)

    def series_drops(s):
        """{upstream: Drop} of the series, or None: cve/ backports are then not checked for drops."""
        if drops is None:
            return None
        try:
            return drops(s)
        except (OSError, subprocess.CalledProcessError) as e:
            log.warning("%s: stable-queue history not read (%s); cve/ backports not checked for drops", s, e)
            return None

    def one(s):
        return engine.run_series(data / "linux", _series(s), records,
                                 queue_root if queue_root.is_dir() else None,
                                 kev, releases, queue_mode=cfg.get("queue_mode", "cve"),
                                 arches=cfg.get("arches"), builder=_builder(cfg, args),
                                 cve_root=out / "cve", built_root=out / "built-files", drops=series_drops(s))

    # Series are independent (own worktree and build dir): verify them in parallel.
    series = args.series or [str(s) for s in cfg["series"]]
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(series) or 1) as pool:
        for s, fut in [(s, pool.submit(one, s)) for s in series]:
            try:
                results.append(fut.result())
            except gitutil.GitError as e:
                print(f"{s}: skipped ({e})")

    # CI verifies each series in its own job; one report job joins the results.
    if args.results:
        Path(args.results).write_text(json.dumps([asdict(r) for r in results]) + "\n")
        return 0
    return _publish(cfg, results)


def cmd_report(args) -> int:
    results = []
    for f in args.results:
        for r in json.loads(Path(f).read_text()):
            r["candidates"] = [engine.Candidate(**c) for c in r["candidates"]]
            results.append(engine.SeriesResult(**r))
    cfg = _cfg(args)
    order = [str(s) for s in cfg["series"]]
    results.sort(key=lambda r: order.index(r.series) if r.series in order else len(order))
    return _publish(cfg, results)


def _publish(cfg, results) -> int:
    """patches/<series>/, the report, unpatched.json, events and state from verified series."""
    out = Path(cfg["out"])
    state_file = out / "state.json"
    prev = json.loads(state_file.read_text()) if state_file.exists() else {}
    state, events = emit.diff_state(prev, results)

    for r in results:
        emit.write_series_dir(out, r)
    # Work-package results (attempts.json): a "not affected" leaves the open list.
    attempts_file = out / "attempts.json"
    attempts = json.loads(attempts_file.read_text()) if attempts_file.exists() else {}
    # reviewed low priority: the defect is only in code no config builds, checked again on every run
    built.mark_reviewed(results, attempts, Path(cfg["data"]) / "linux", out / "built-files")
    (out / "report.md").write_text(emit.report(results, events, attempts))
    (out / "unpatched.json").write_text(json.dumps(emit.unpatched(results), indent=2) + "\n")
    (out / "cves.json").write_text(json.dumps(emit.index(results, attempts), indent=2) + "\n")
    (out / "events.json").write_text(json.dumps(events, indent=2) + "\n")
    state_file.write_text(json.dumps(state, indent=2) + "\n")

    for r in results:
        counts: dict[str, int] = {}
        for c in r.candidates:
            counts[c.verdict] = counts.get(c.verdict, 0) + 1
        print(f"{r.series} @ {r.head_version}: "
              + (", ".join(f"{v}={n}" for v, n in sorted(counts.items())) or "nothing pending"))
    for e in events:
        print(f"event: {e}")
    print(f"report: {out / 'report.md'}")

    gh_out = os.environ.get("GITHUB_OUTPUT")
    if gh_out:
        flag = lambda p: "true" if any(e.startswith(p) for e in events) else "false"
        with open(gh_out, "a") as fh:
            fh.write(f"new_stable={flag('new-stable')}\nkev={flag('kev')}\n"
                     f"unpatched={len(emit.unpatched(results))}\n")
    return 0


def cmd_cve(args) -> int:
    cfg = _cfg(args)
    data, out = Path(cfg["data"]), Path(cfg["out"])
    series = [_series(s) for s in (args.series or cfg["series"])]
    queue_root = data / "stable-queue"
    queue_root = queue_root if queue_root.is_dir() else None

    incidents: dict[str, list[str]] = {}
    from_list: set[str] = set()                 # from unpatched.json, not named by the user
    open_in: set[tuple[str, str]] = set()       # (CVE, series) that unpatched.json lists
    if args.unpatched:
        incidents.update(incident.load_unpatched(out / "unpatched.json"))
        from_list = set(incidents) - {i.upper() for i in args.ids}
        if (out / "unpatched.json").exists():
            open_in = {(c, r["series"]) for r in json.loads((out / "unpatched.json").read_text())
                       for c in r.get("cves", [])}
        if not incidents:
            print(f"nothing in {out / 'unpatched.json'}; run `fasttrack run` first")
    for cid in args.ids:
        incidents.setdefault(cid.upper(), [])
    if args.commit:
        name = args.id or (args.ids[0].upper() if len(args.ids) == 1 else f"manual-{args.commit[0][:12]}")
        incidents.setdefault(name, [])
        incidents[name] += [c for c in args.commit if c not in incidents[name]]
    if not incidents:
        print("give CVE ids, --commit, or --unpatched")
        return 2

    log.info("%d incident(s) on %s", len(incidents), ", ".join(f"{a}.{b}" for a, b in series))
    min_age = int(cfg.get("claude_min_age_days", 0))
    newest_release = max((gitutil.release_time(data / "linux", f"{a}.{b}") or 0 for a, b in series), default=0)
    claude_cmd = cfg.get("claude_cmd") or incident.DEFAULT_CLAUDE_CMD
    if args.claude_model:
        claude_cmd = list(claude_cmd) + ["--model", args.claude_model]
    if args.claude and not args.collect and not shutil.which(claude_cmd[0]):
        print(f"{claude_cmd[0]}: not found; add it to PATH or set claude_cmd", file=sys.stderr)
        return 2

    # Claude attempts already made, so a rerun does not pay for them again.
    attempts_file = out / "attempts.json"
    attempts = json.loads(attempts_file.read_text()) if attempts_file.exists() else {}

    def stack(res):
        return incident.series_stack(out, res.series, res.head, f"{res.cve}/{res.series}")

    stable_list = _stable_list(cfg, data)

    resolutions = []
    for cid, extra in incidents.items():
        rec = vulns.find(data / "vulns", cid) if cid.startswith("CVE-") else None
        fixes = list(dict.fromkeys((rec.fix_commits if rec else []) + extra))
        if not rec and not fixes:
            print(f"{cid}: not in vulns.git; pass --commit <mainline sha> to work from the fix directly")
        for s in series:
            # A CVE from the list only where it is open: elsewhere the set or a backport has it.
            if cid in from_list and (cid, f"{s[0]}.{s[1]}") not in open_in:
                continue
            done = attempts.get(cid, {}).get(f"{s[0]}.{s[1]}")
            if args.claude and done and not args.retry:
                print(f"{cid} {s[0]}.{s[1]}: Claude tried on {done['date']} ({done['outcome']}); --retry to run again")
                continue
            try:
                res = incident.resolve(data / "linux", s, cid, fixes, rec, queue_root,
                                       adapt=args.adapt or args.claude,
                                       stable_list=stable_list,
                                       builder=_builder(cfg, args))
            except gitutil.GitError as e:
                print(f"{cid} {s[0]}.{s[1]}: skipped ({e})")
                continue
            wdir = out / "work" / cid / res.series
            if args.collect and res.outcome in ("unpatched", "partial") and (wdir / "start").exists():
                # Commits made in an existing work package (by hand or an earlier run); no Claude.
                incident.collect_work(data / "linux", res, wdir, _builder(cfg, args), stack(res))
                if cid in attempts and res.series in attempts[cid]:
                    attempts[cid][res.series]["outcome"] = res.outcome
                elif res.outcome == "not-affected-needs-review":
                    # A package done by hand: record it, so the CVE leaves the open list for review.
                    attempts.setdefault(cid, {})[res.series] = {
                        "date": time.strftime("%Y-%m-%d", time.gmtime()), "head": res.head_version,
                        "outcome": res.outcome, "cost": None, "run": os.environ.get("GITHUB_RUN_ID")}
            elif res.outcome in ("unpatched", "partial") and (args.claude or args.package):
                wdir = incident.prepare_work(data / "linux", res, out / "work", stack(res))
                young = _days_in_mainline(data / "linux", fixes, newest_release)
                if args.claude and cid in from_list and young < min_age:
                    res.note = (res.note + " " if res.note else "") + \
                        f"{young:.0f} days in mainline; Claude waits {min_age} days for stable"
                elif args.claude:
                    print(f"{cid} {res.series}: running Claude in {wdir} ...", flush=True)
                    rc = incident.run_claude(wdir, claude_cmd, timeout=args.claude_timeout)
                    if rc != 0:
                        res.note = (res.note + " " if res.note else "") + f"claude exited {rc}; see claude.log"
                    cost = incident.claude_cost(wdir)
                    if cost is not None:
                        res.note = (res.note + " " if res.note else "") + f"claude ${cost:.2f}"
                    incident.collect_work(data / "linux", res, wdir, _builder(cfg, args), stack(res))
                    if rc != 127:  # 127: Claude did not start; not an attempt
                        attempts.setdefault(cid, {})[res.series] = {
                            "date": time.strftime("%Y-%m-%d", time.gmtime()), "head": res.head_version,
                            "outcome": res.outcome, "cost": cost, "run": os.environ.get("GITHUB_RUN_ID")}
            # "made" orders backports in patches/<series>/: a later one is built on the earlier ones.
            made = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()) \
                if any(c.verdict == incident.CLAUDE for c in res.patches) else None
            # An open result keeps an earlier backport: retired only by prune or a new one.
            pdir = out / "cve" / cid / res.series
            made_before = (pdir / "fasttrack.json").exists() and \
                json.loads((pdir / "fasttrack.json").read_text()).get("made")
            # A refreshed set keeps its place: later sets can need its patches.
            if made and made_before:
                made = made_before
            if res.outcome not in ("unpatched", "partial") or (res.patches and (made or not made_before)):
                emit.write_patch_dir(pdir, res.series, res.head, res.head_version,
                                     res.patches, {"incident": cid, "outcome": res.outcome,
                                                   "fixed_in": res.fixed_in, "made": made})
            resolutions.append(res)
            print(f"{cid} {res.series} @ {res.head_version}: {res.outcome}"
                  + (f" ({len(res.patches)} patch(es))" if res.patches else "")
                  + (f" — {res.note}" if res.note else ""))

    if attempts:
        attempts_file.write_text(json.dumps(attempts, indent=2, sort_keys=True) + "\n")
    (out / "cve-report.md").write_text(emit.cve_report(resolutions))
    (out / "cve-result.json").write_text(json.dumps([r.public() for r in resolutions], indent=2) + "\n")
    print(f"report: {out / 'cve-report.md'}")
    return 1 if any(r.outcome in ("unpatched", "partial") for r in resolutions) else 0


def _builder(cfg: dict, args):
    """Compile-check factory from ``build_check: <arch>``; --no-build turns it off."""
    arch = cfg.get("build_check")
    if not arch or getattr(args, "no_build", False):
        return None
    return functools.partial(build.Builder, arch=arch)


def _days_in_mainline(repo: Path, fixes: list[str], not_before: int = 0) -> float:
    """Days since the newest fix commit landed. A fix not in the mirror landed
    after the newest tracked release (``not_before``); its patch has only the
    author date, which can be weeks older."""
    when = gitutil.commit_times(repo, fixes)
    for sha in fixes:
        if sha not in when:
            try:
                when[sha] = max(gitutil.patch_time(gitutil.upstream_patch(repo, sha)), not_before)
            except gitutil.GitError:
                pass
    return (time.time() - max(when.values())) / 86400 if when else float("inf")


def cmd_release_notes(args) -> int:
    cfg = _cfg(args)
    out = Path(cfg["out"])
    events_file = out / "events.json"
    events = json.loads(events_file.read_text()) if events_file.exists() else []
    print(emit.release_notes(out, events, args.title))
    return 0


def cmd_prune(args) -> int:
    cfg = _cfg(args)
    removed = incident.prune(Path(cfg["data"]) / "linux", Path(cfg["out"]) / "cve")
    for r in removed:
        print(f"retired: {r}")
    if not removed:
        print("nothing to retire")
    return 0


def cmd_followups(args) -> int:
    """Mainline follow-ups (Fixes: tags) of patches/<series>/ upstreams that the set lacks."""
    cfg = _cfg(args)
    repo, out = Path(cfg["data"]) / "linux", Path(cfg["out"])
    series = [str(s) for s in cfg["series"]]
    newest = max(series, key=_series)
    # The newest stable branch carries mainline history up to its release.
    ref = gitutil.rev(repo, f"origin/linux-{newest}.y") or gitutil.rev(repo, f"linux-{newest}.y")
    index = followups.fixes_index(repo, ref)
    rows = []
    for s in series:
        d = out / "patches" / s
        if (d / "base").exists():
            rows += [{"series": s, **r} for r in followups.missing(repo, d, (d / "base").read_text().strip(), index)]
    for r in rows:
        print(f"{r['series']}: {r['patch']} needs {r['followup']} {r['subject']}")
    (out / "followups.json").write_text(json.dumps(rows, indent=2) + "\n")
    return 0


def cmd_dropped(args) -> int:
    """stable-list patches in patches/<series>/ whose upstream commit stable review dropped
    from the queue after the post was taken. Writes dropped.json; exit 1 when there are any."""
    cfg = _cfg(args)
    data, out = Path(cfg["data"]), Path(cfg["out"])
    drops = _drops(data)
    if drops is None:
        print(f"no {data / 'stable-queue-history'}: set stable_queue_history_days and run sync", file=sys.stderr)
        return 2
    rows = []
    for s in [str(x) for x in cfg["series"]]:
        meta = out / "patches" / s / "fasttrack.json"
        if not meta.exists():
            continue
        try:
            series_drops = drops(s)
        except (OSError, subprocess.CalledProcessError) as e:     # as in cve: report it, go on with the rest
            print(f"{s}: stable-queue history not read ({e}); not checked", file=sys.stderr)
            continue
        for p in json.loads(meta.read_text()).get("patches", []):
            d = series_drops.get(p.get("upstream", "")) if p.get("source") == "stable-list" else None
            if d:
                rows.append({"series": s, "patch": p.get("filename", ""), "upstream": d.upstream,
                             "backport": p.get("backport", ""), "dropped": d.date, "queue_file": d.file,
                             "queue_commit": d.commit})
    for r in rows:
        print(f"{r['series']}: {r['patch']} ({r['backport']}): stable dropped {r['queue_file']} "
              f"on {r['dropped']} (stable-queue {r['queue_commit'][:12]})")
    if not rows:
        print("no stable-list patch in the sets was dropped by stable review")
    (out / "dropped.json").write_text(json.dumps(rows, indent=2) + "\n")
    return 1 if rows else 0


WHY = {"included": "included", "needs-backport": "not included: does not apply, needs a backport",
       "low-priority": "not included: needs a backport, low priority (no Armbian config builds the code)",
       "backport-stale": "not included: our backport does not apply on this base",
       "not-affected": "not affected (reviewed)", "not-affected-needs-review": "not affected per work package, not reviewed yet",
       "not-affected-record": "not affected per CVE record; stable queued a fix that does not apply",
       "in-tree": "fixed: the stable tree has it", "other-arch": "not needed: only architectures we do not build",
       "commit-missing": "not included: fix commit not found"}


def _record(data: Path, cve: str):
    """(CveRecord or None, assigner): from the vulns.git mirror, else from the CVE.org API."""
    if (data / "vulns").is_dir() and (rec := vulns.find(data / "vulns", cve)):
        return rec, "Linux"
    import tempfile
    import urllib.error
    import urllib.request
    try:
        with urllib.request.urlopen(f"https://cveawg.mitre.org/api/cve/{cve}", timeout=30) as fh:
            raw = fh.read()
    except (urllib.error.URLError, OSError) as e:
        return None, f"unknown ({e})"
    meta = json.loads(raw)
    assigner = meta.get("cveMetadata", {}).get("assignerShortName", "")
    if assigner != "Linux":
        aff = meta.get("containers", {}).get("cna", {}).get("affected", [{}])[0]
        return None, f"{assigner}: {aff.get('vendor', '?')} {aff.get('product', '?')}"
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / f"{cve}.json"
        p.write_bytes(raw)
        return vulns.parse_record(p), assigner


def cmd_why(args) -> int:
    """Per series: is the CVE in the patch set, and if not, why."""
    cfg = _cfg(args)
    data, out = Path(cfg["data"]), Path(cfg["out"])
    idx_file, state_file = out / "cves.json", out / "state.json"
    idx = json.loads(idx_file.read_text()) if idx_file.exists() else {}
    state = json.loads(state_file.read_text()).get("series", {}) if state_file.exists() else {}
    attempts_file = out / "attempts.json"
    attempts = json.loads(attempts_file.read_text()) if attempts_file.exists() else {}
    if not idx:
        print(f"note: no {idx_file}; answers come from the CVE record only")
    # (major, minor, patch, rc); rc 99 is the final release
    ver = lambda v: (f"{v[0]}.{v[1]}" + (f".{v[2]}" if v[2] else "") + (f"-rc{v[3]}" if v[3] != 99 else "")) if v else "?"
    for cve in dict.fromkeys(i.upper() for i in args.ids):
        rec, assigner = _record(data, cve)
        if rec is None:
            print(f"{cve}: not covered: not a Linux kernel CVE ({assigner}). armbian/cve tracks kernel CVEs only.\n")
            continue
        print(f"{cve}: {rec.title or rec.description[:100]}")
        for s in (str(x) for x in cfg["series"]):
            head = state.get(s, {}).get("version", "")
            label = f"  {s}" + (f" (base {head})" if head else "")
            entries = [e for e in idx.get(cve, {}).get(s, []) if e["status"] not in ("superseded", "backported")]
            if entries:
                for e in entries:
                    line = f"{label}: {WHY.get(e['status'], e['status'])}: {e['upstream']} {e['subject']}"
                    print(line + (f"\n      {e['patch']}" if e.get("patch") else "")
                          + (f"\n      {e['reason']}" if e.get("reason") and e["status"] != "included" else ""))
                continue
            st, fixed = rec.status(_series(s))
            if st == "unaffected":
                why = (f"bug added in {ver(rec.introduced)}" if rec.introduced and _series(s) < rec.introduced[:2]
                       else f"fixed in mainline {ver(rec.mainline_fixed)}")
                print(f"{label}: not affected: {why}, before this series" if "mainline" in why else f"{label}: not affected: {why}")
            elif st == "fixed-in":
                print(f"{label}: fixed in stable {ver(fixed)}")
            elif (a := attempts.get(cve, {}).get(s)):
                print(f"{label}: {a.get('outcome')}: {a.get('reason') or 'see cve-report.md'}")
            else:
                print(f"{label}: not in the last run: no fix commit known yet, or the record is newer than the run")
        print()
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="fasttrack", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--config", default="fasttrack.yaml")
    p.add_argument("--out", help="output directory (default from config)")
    p.add_argument("-v", "--verbose", action="count", default=0,
                   help="-v: progress per step and per patch; -vv: also every git command")
    p.add_argument("--no-build", action="store_true", help="skip the compile check (build_check)")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("sync", help="pull upstream sources").set_defaults(fn=cmd_sync)
    sub.add_parser("fingerprint", help="print a hash of the upstream heads and feeds; "
                   "a new hash means a run is due").set_defaults(fn=cmd_fingerprint)
    r = sub.add_parser("run", help="gather and verify; write patches, report, unpatched list")
    r.add_argument("--series", nargs="+", help="only these series, e.g. 6.18")
    r.add_argument("--results", help="write the verified series to this JSON file, not patches/ and reports")
    r.set_defaults(fn=cmd_run)
    r = sub.add_parser("report", help="write patches/, report and state from `run --results` files")
    r.add_argument("results", nargs="+")
    r.set_defaults(fn=cmd_report)

    sub.add_parser("prune", help="delete incident patches the stable head has absorbed").set_defaults(fn=cmd_prune)
    r = sub.add_parser("why", help="is a CVE covered, and if not, why (reads cves.json and the CVE record)")
    r.add_argument("ids", nargs="+", help="CVE ids")
    r.set_defaults(fn=cmd_why)
    sub.add_parser("followups", help="list mainline follow-ups (Fixes: tags) the patch sets miss"
                   ).set_defaults(fn=cmd_followups)
    sub.add_parser("dropped", help="list stable-list patches in the sets that stable review dropped "
                   "from the queue (needs stable_queue_history_days)").set_defaults(fn=cmd_dropped)
    r = sub.add_parser("release-notes", help="print release notes: the fixes in each patches/<series>/")
    r.add_argument("--title", default="Kernel security fixes")
    r.set_defaults(fn=cmd_release_notes)

    c = sub.add_parser("cve", help="resolve specific incidents")
    c.add_argument("ids", nargs="*", help="CVE ids")
    c.add_argument("--commit", action="append", help="mainline fix commit (repeatable)")
    c.add_argument("--id", help="name for a --commit incident without a CVE (default manual-<sha>)")
    c.add_argument("--series", nargs="+", help="override configured series, e.g. 6.18")
    c.add_argument("--unpatched", action="store_true", help="take every issue from the last run's unpatched.json")
    c.add_argument("--adapt", action="store_true", help="try a 3-way cherry-pick when it does not apply unchanged")
    c.add_argument("--package", action="store_true", help="write a backport work package for unpatched parts")
    c.add_argument("--claude", action="store_true", help="work package + run Claude Code headless on it (implies --adapt)")
    c.add_argument("--claude-model", help="model alias passed to claude --model")
    c.add_argument("--claude-timeout", type=int, default=3600)
    c.add_argument("--retry", action="store_true", help="run Claude again where attempts.json has a result")
    c.add_argument("--collect", action="store_true",
                   help="take commits from existing work packages; runs no Claude and keeps the trees")
    c.set_defaults(fn=cmd_cve)

    args = p.parse_args(argv)
    _logging(args.verbose)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
