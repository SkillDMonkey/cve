#!/usr/bin/env python3
"""Sort the security hardening failures of Armbian's kernel configs into the Armbian profile.

    scripts/config-profile.py [--out built-files] --checker <kernel-hardening-checker checkout> [--build <armbian/build>]
    scripts/config-profile.py [--out built-files] --stale --checker-ref <commit>

Input: the full kernel configs in ``built-files/<series>--<config>--<arch>.config.xz`` (written by
scripts/built-files.py, the configs Armbian's framework really built). Each one is checked with
kernel-hardening-checker (``-m json``); only the kernel config checks count. A config whose sha256 is
the one already in the profile is not checked again.

Every failed check of a config falls in one category, in this order:

- ``arch``: it fails on every config of the architecture;
- ``family``: it fails on every config of the family (the config name without ``linux-`` and the
  branch; only families with two or more configs);
- ``line``: only this config fails it (counting every config that fails it, profile failures included);
- ``misaligned``: the rest, a check that several configs fail but not their whole architecture or family.

The first two are the Armbian profile: what Armbian does the same way everywhere, or in a whole family.
``line`` is for the maintainer of that config, ``misaligned`` is one decision for Armbian per option.
A failure whose option is not in the full config at all is also listed in ``not_in_config`` (read from the config, not
from the checker's words). That does not mean the kernel lacks the option: an option it depends on can be off. When
another config of the same kernel (the same version in the config header, the same architecture and the same source
tree in index.json) has the option, set or "is not set", that kernel has it, and the failure is also listed in
``dependency_off``. Without that evidence the failure stays only in ``not_in_config``.

The groups are only as complete as the full configs: a config that index.json knows but whose full config is not here
(a failed dump, or a list made before the full configs were published) is listed in ``unchecked``, and the conclusions
for its architecture and its family are listed in ``provisional`` (all of them while index.json has failed dumps,
which name a board and not a config). A provisional ``arch`` or ``family`` failure may be one of a single config.
With ``--build`` (the armbian/build checkout the configs were built from), a ``line`` or ``misaligned`` failure is
tagged ``written`` when the option is set in ``config/kernel/<config>.config`` (a maintainer's choice), ``not written``
when it is not (the value is the kernel's default or comes from another option, which is seldom a choice), and
``unknown`` when armbian/build has no ``config/kernel/<config>.config`` for that config.

Output, written again on every run:

- ``built-files/armbian-config-profile.json``: the checker commit, the armbian/build commit, per
  architecture and per family the options of the profile, per config its failures by category, and per
  misaligned option the configs that fail it. The kernel security check of armbian/build reads it to
  keep the profile failures of a PR collapsed and show the rest.
- ``built-files/PROFILE.md``: the same, to read: the counts and the misaligned options.

A config of an architecture the checker does not support (loong64) is in no category: ``unsupported`` lists it.

``--stale`` checks nothing: it prints how many full configs the profile does not cover with the checker commit
``--checker-ref`` (new, changed or removed configs, or all of them with another checker commit or no profile), for the
workflow's plan.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import lzma
import re
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROFILE = "armbian-config-profile.json"
TAG = {True: "written", False: "not written", None: "unknown"}
OPTION = re.compile(r"^(?:# )?(CONFIG_\w+)(?:=| is not set)", re.M)
VERSION = re.compile(r"^# Linux/\S+ (\S+) Kernel Configuration", re.M)
FAR = 10   # misaligned failures from which a config is listed among the furthest from the profile
BRANCH = re.compile(r"-(current|edge|legacy|oldlts|vendor|cloud)(-[a-z0-9]+)?$")


class Unsupported(Exception):
    """The checker does not know the architecture of the config."""


def family(config: str) -> str:
    """linux-rockchip64-current -> rockchip64, linux-k3-beagle-vendor-rt -> k3-beagle, linux-uefi-x86-cloud -> uefi-x86."""
    name = config.removeprefix("linux-")
    return BRANCH.sub("", name)


def check(checker: Path, text: str) -> list[dict]:
    """kernel-hardening-checker -m json on one full config: every check, with its type and result."""
    with tempfile.NamedTemporaryFile("w", suffix=".config") as f:
        f.write(text)
        f.flush()
        p = subprocess.run([sys.executable, "-I", "-c",
                            "import sys; sys.path.insert(0, sys.argv[1]); sys.argv = ['kernel-hardening-checker', '-c', sys.argv[2], '-m', 'json'];"
                            "from kernel_hardening_checker import main; main()", str(checker), f.name],
                           capture_output=True, text=True, timeout=300)
    if p.returncode and "failed to detect architecture" in p.stdout + p.stderr:
        raise Unsupported
    if p.returncode or not p.stdout.strip().startswith("["):
        raise RuntimeError(f"kernel-hardening-checker rc={p.returncode}: {(p.stderr or p.stdout)[-300:]}")
    return json.loads(p.stdout)


def written(build: Path | None, config: str) -> set[str] | None:
    """The options set in armbian/build's config/kernel/<config>.config, "# CONFIG_X is not set" included;
    None without --build or when armbian/build has no such file."""
    f = build / "config" / "kernel" / f"{config}.config" if build else None
    if not f or not f.exists():
        return None
    return set(OPTION.findall(f.read_text(errors="replace")))


def classify(configs: dict[str, dict], checks: dict[str, dict], build: Path | None = None,
             present: dict[str, set[str]] | None = None, kernel: dict[str, str | None] | None = None,
             expected: set[str] | None = None, failed_dumps: list[str] | None = None) -> dict:
    """configs: key -> {"fail": [option], "not_in_config": [option]}; checks: option -> {"decision", "reason"};
    present: key -> the options its full config has, set or "is not set"; kernel: key -> the kernel it was built from
    (version, architecture, source tree), None when the config does not say; expected: every config index.json knows;
    failed_dumps: index.json's boards whose dump failed.
    Returns the profile and each config's failures by category."""
    arch_of = {k: k.rsplit("--", 1)[1] for k in configs}
    fam_of = {k: f"{family(k.split('--')[1])}/{arch_of[k]}" for k in configs}
    by_arch, by_fam = defaultdict(list), defaultdict(list)
    for k in configs:
        by_arch[arch_of[k]].append(k)
        by_fam[fam_of[k]].append(k)
    fails = {k: set(c["fail"]) for k, c in configs.items()}
    arch = {a: set.intersection(*(fails[k] for k in ks)) for a, ks in by_arch.items()}
    fam = {f: set.intersection(*(fails[k] for k in ks)) - arch[f.rsplit("/", 1)[1]]
           for f, ks in by_fam.items() if len(ks) > 1}
    rest = {k: fails[k] - arch[arch_of[k]] - fam.get(fam_of[k], set()) for k in configs}
    # how many configs fail an option, profile failures included: a line failure is one no other config fails
    failing = defaultdict(int)
    for opts in fails.values():
        for o in opts:
            failing[o] += 1
    holders = defaultdict(list)
    for k, opts in rest.items():
        for o in opts:
            holders[o].append(k)
    # the options each kernel has, from the configs built from it: same version, architecture and source tree
    in_kernel = defaultdict(set)
    for k, opts in (present or {}).items():
        if (kernel or {}).get(k):
            in_kernel[kernel[k]] |= opts
    unchecked = sorted((expected or set()) - set(configs))
    if failed_dumps:
        provisional = {"arch": sorted(by_arch), "family": sorted(by_fam)}
    else:
        provisional = {"arch": sorted({k.rsplit("--", 1)[1] for k in unchecked}),
                       "family": sorted({f"{family(k.split('--')[1])}/{k.rsplit('--', 1)[1]}" for k in unchecked})}
    lines, set_in = {}, {}
    for k in sorted(configs):
        line = sorted(o for o in rest[k] if failing[o] == 1)
        w = written(build, k.split("--")[1])
        set_in[k] = w
        same = in_kernel[kernel[k]] if (kernel or {}).get(k) else set()
        lines[k] = {"family": fam_of[k],
                    "arch": len(fails[k] & arch[arch_of[k]]),
                    "family_profile": len(fails[k] & fam.get(fam_of[k], set())),
                    "line": line,
                    "misaligned": sorted(o for o in rest[k] if failing[o] > 1),
                    "not_in_config": sorted(configs[k]["not_in_config"]),
                    "dependency_off": sorted(set(configs[k]["not_in_config"]) & same),
                    "provisional": arch_of[k] in provisional["arch"] or fam_of[k] in provisional["family"]}
        if w is not None:
            lines[k]["written"] = sorted(rest[k] & w)
        if build:
            # the tag on every line and misaligned failure: "written" (a maintainer set it), "not written", or
            # "unknown" when armbian/build has no config file for it
            lines[k]["tag"] = {x: TAG[None if w is None else x in w] for x in sorted(rest[k])}
    misaligned = {}
    for o, ks in sorted(holders.items()):
        if failing[o] > 1:
            misaligned[o] = {"configs": sorted(ks), "families": len({fam_of[k] for k in ks}),
                             "written": sorted(k for k in ks if set_in[k] is not None and o in set_in[k]),
                             "not_written": sorted(k for k in ks if set_in[k] is not None and o not in set_in[k]),
                             "unknown": sorted(k for k in ks if set_in[k] is None), **checks.get(o, {})}
    return {"arch": {a: sorted(v) for a, v in sorted(arch.items())},
            "family": {f: sorted(v) for f, v in sorted(fam.items())},
            "configs": lines, "misaligned": misaligned,
            "unchecked": unchecked, "failed_dumps": sorted(failed_dumps or []), "provisional": provisional}


def markdown(p: dict) -> str:
    cs = p["configs"]
    n = lambda cat: sum(len(c[cat]) if isinstance(c[cat], list) else c[cat] for c in cs.values())
    total = n("arch") + n("family_profile") + n("line") + n("misaligned")
    o = ["# Armbian kernel config profile", "",
         "Written by `scripts/config-profile.py` from the full configs in this directory, checked with "
         f"[kernel-hardening-checker](https://github.com/a13xp0p0v/kernel-hardening-checker) `{p['checker'][:12]}` "
         f"(armbian/build `{p['armbian_build'][:12]}`). Do not edit.", "",
         "Every failed kernel config check falls in one category:", "",
         "| Category | Rule | Failures |", "|---|---|---|",
         f"| Armbian, architecture | fails on every config of the architecture | {n('arch')} |",
         f"| Armbian, family | fails on every config of the family (families with two or more configs) | {n('family_profile')} |",
         f"| Line | only this config fails it | {n('line')} |",
         f"| Misaligned | several configs fail it, not their whole architecture or family | {n('misaligned')} |",
         f"| **All** | {len(cs)} configs | **{total}** |", "",
         f"Of these, {n('not_in_config')} are options that are not in the config at all. For "
         f"{n('dependency_off')} of them another config of the same kernel (version, architecture and source tree) has the "
         f"option, so that kernel has it and an option it depends on is off; for the other "
         f"{n('not_in_config') - n('dependency_off')}, it is not known whether that kernel has the option.", ""]
    if p.get("unchecked") or p.get("failed_dumps"):
        why = []
        if p.get("unchecked"):
            why.append(f"{len(p['unchecked'])} known configs have no full config here ("
                       + ", ".join(f"`{k}`" for k in p["unchecked"]) + ")")
        if p.get("failed_dumps"):
            why.append(f"{len(p['failed_dumps'])} boards failed their dump (" + ", ".join(f"`{b}`" for b in p["failed_dumps"]) + ")")
        pa, pf = p["provisional"]["arch"], p["provisional"]["family"]
        o += ["**Provisional:** " + "; ".join(why) + ". The conclusions for these architectures and families are provisional: "
              "an Armbian failure there may be one of a single config. Architectures: " + (", ".join(pa) or "none")
              + "; families: " + (", ".join(pf) or "none") + ".", ""]
    if p.get("unsupported"):
        o += ["**Not checked:** the checker does not support the architecture of "
              + ", ".join(f"`{k}`" for k in sorted(p["unsupported"])) + ".", ""]
    tagged = all("tag" in c for c in cs.values())
    if tagged:
        tags = [t for c in cs.values() for t in c["tag"].values()]
        unknown = tags.count(TAG[None])
        o += [f"Of the line and misaligned failures, {tags.count(TAG[True])} are set in armbian/build's `config/kernel/<config>.config` "
              f"(a maintainer's choice) and {tags.count(TAG[False])} are not (the kernel's default, or set by another option)"
              + (f"; for {unknown}, armbian/build has no config file for that config (unknown)." if unknown else "."), ""]
    far = sorted(((len(c["misaligned"]), k) for k, c in cs.items() if len(c["misaligned"]) >= FAR), reverse=True)
    if far:
        o += ["## Configs furthest from the profile", "",
              f"{len(far)} of {len(cs)} configs fail {FAR} or more misaligned checks. For these the decision can be one for the "
              "whole config (bring it to the profile) rather than one per option. `Not set` counts the failures whose option is "
              "not in the config file: the kernel's default, seldom a choice.", "",
              "| Config | Misaligned | Set in its config file | Not set |", "|---|---|---|---|"]
        def split(c, m):
            s = len(set(c["written"]) & set(c["misaligned"]))
            return f"{s} | {m - s} |"
        o += [f"| `{k}` | {m} | " + (split(cs[k], m) if "written" in cs[k] else "? | ? |") for m, k in far]
        o += [""]
    if tagged:
        o += ["Every line and misaligned failure carries a tag: **written** when its option is set in the config file, "
              "**not written** when it is not, **unknown** when armbian/build has no config file for that config.", ""]
    o += ["## Misaligned options", "",
          "One decision each: align the configs that fail it, or keep it as an Armbian choice.", ""]
    if tagged:
        o += ["| Option | Configs | Written | Not written | Unknown | Families | Checker list | Reason |", "|---|---|---|---|---|---|---|---|"]
        o += [f"| `{opt}` | {len(m['configs'])} | {len(m['written'])} | {len(m['not_written'])} | {len(m['unknown'])} | {m['families']} | "
              f"{m.get('decision', '')} | {m.get('reason', '')} |"
              for opt, m in sorted(p["misaligned"].items(), key=lambda x: (-len(x[1]["configs"]), x[0]))]
    else:
        o += ["| Option | Configs | Families | Checker list | Reason |", "|---|---|---|---|---|"]
        o += [f"| `{opt}` | {len(m['configs'])} | {m['families']} | {m.get('decision', '')} | {m.get('reason', '')} |"
              for opt, m in sorted(p["misaligned"].items(), key=lambda x: (-len(x[1]["configs"]), x[0]))]

    def line(c):
        return ", ".join(f"`{x}`" + (f" ({c['tag'][x]})" if "tag" in c else "") for x in c["line"]) or "0"

    def mis(c):
        n = len(c["misaligned"])
        if "tag" not in c or not n:
            return str(n)
        t = [c["tag"][x] for x in c["misaligned"]]
        u = t.count(TAG[None])
        return f"{n} ({t.count(TAG[True])} written, {t.count(TAG[False])} not written" + (f", {u} unknown)" if u else ")")
    o += ["", "## Per config", "", "| Config | Family | Arch profile | Family profile | Line | Misaligned |", "|---|---|---|---|---|---|"]
    o += [f"| `{k}` | {c['family']} | {c['arch']} | {c['family_profile']} | {line(c)} | {mis(c)} |" for k, c in cs.items()]
    return "\n".join(o) + "\n"


def kernel_of(text: str, key: str, index: dict) -> str | None:
    """The kernel a full config was built from: its version (config header), architecture and source tree."""
    m = VERSION.search(text)
    if not m:
        return None
    return f"{m.group(1)} {key.rsplit('--', 1)[1]} {index.get('lists', {}).get(key, {}).get('tree', '')}".strip()


def stale(out: Path, commit: str) -> int:
    """How many full configs the profile does not cover with the checker commit: new, changed or removed ones."""
    files = {f.name.removesuffix(".config.xz"): f for f in sorted(out.glob("*--*--*.config.xz"))}
    try:
        prof = json.loads((out / PROFILE).read_text())
    except (OSError, ValueError):
        return len(files)
    old = {**prof.get("checked", {}), **prof.get("unsupported", {})} if prof.get("checker") == commit else {}
    n = sum(1 for k in old if k not in files)
    for k, f in files.items():
        text = lzma.decompress(f.read_bytes()).decode("utf-8", "replace")
        if old.get(k, {}).get("sha256") != hashlib.sha256(text.encode()).hexdigest():
            n += 1
    return n


def update(out: Path, checker: Path, build: Path | None = None) -> dict:
    prof = json.loads((out / PROFILE).read_text()) if (out / PROFILE).exists() else {}
    old, old_checks = prof.get("checked", {}), prof.get("checks", {})
    commit = subprocess.run(["git", "-C", str(checker), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    index = json.loads((out / "index.json").read_text()) if (out / "index.json").exists() else {}
    checked, checks, present, kernel, unsupported = {}, {}, {}, {}, {}
    for f in sorted(out.glob("*--*--*.config.xz")):
        k = f.name.removesuffix(".config.xz")
        text = lzma.decompress(f.read_bytes()).decode("utf-8", "replace")
        present[k] = set(OPTION.findall(text))
        kernel[k] = kernel_of(text, k, index)
        sha = hashlib.sha256(text.encode()).hexdigest()
        prev = old.get(k, {})
        if prev.get("sha256") == sha and prev.get("checker") == commit:
            fail = prev["fail"]
            checks.update({o: old_checks[o] for o in fail if o in old_checks})
        else:
            # only the kernel config checks: cmdline and sysctl are not in a .config
            try:
                rows = [r for r in check(checker, text) if r.get("type") == "kconfig" and not r.get("check_result_bool")]
            except Unsupported:
                unsupported[k] = {"sha256": sha}
                continue
            fail = sorted({r["option_name"] for r in rows})
            checks.update({r["option_name"]: {"decision": r.get("decision", ""), "reason": r.get("reason", "")} for r in rows})
        # not in the config: read from the full config itself, on a cached result too
        checked[k] = {"sha256": sha, "checker": commit, "fail": fail,
                      "not_in_config": sorted(o for o in fail if o not in present[k])}
    expected = set(index.get("lists", {})) | {k for s in index.get("series", {}).values() for k in s.get("missing", [])}
    expected -= set(unsupported)
    profile = {"checker": commit, "armbian_build": index.get("armbian_build", ""),
               **classify(checked, checks, build, present, kernel, expected, index.get("failed_dumps", [])),
               "unsupported": unsupported, "checked": checked, "checks": dict(sorted(checks.items()))}
    (out / PROFILE).write_text(json.dumps(profile, indent=1, sort_keys=True) + "\n")
    (out / "PROFILE.md").write_text(markdown(profile))
    return {"configs": len(checked), "misaligned": len(profile["misaligned"])}


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("--out", type=Path, default=ROOT / "built-files")
    a.add_argument("--checker", type=Path, help="checkout of a13xp0p0v/kernel-hardening-checker")
    a.add_argument("--build", type=Path, help="the armbian/build checkout the configs were built from (config/kernel/)")
    a.add_argument("--stale", action="store_true", help="only print how many full configs the profile does not cover")
    a.add_argument("--checker-ref", help="with --stale: the checker commit the workflow pins")
    o = a.parse_args(argv)
    if o.stale:
        if not o.checker_ref:
            a.error("--stale needs --checker-ref")
        print(stale(o.out.resolve(), o.checker_ref))
        return 0
    if not o.checker:
        a.error("--checker is required")
    print(json.dumps(update(o.out.resolve(), o.checker.resolve(), o.build.resolve() if o.build else None)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
