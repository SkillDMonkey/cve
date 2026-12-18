#!/usr/bin/env python3
"""Keep built-files/ in step with armbian/build: which sources each Armbian kernel config compiles.

    scripts/built-files.py --work <dir> [--out built-files] [--dry-run] [--jobs 6]

1. ``<work>/build`` is a clone of armbian/build, brought to its main branch.
2. Inventory: ``./compile.sh config-dump-json`` for every board and branch in config/boards gives
   each one's kernel config, arch and kernel source. The targets are the (series, config, arch)
   that build the stable kernel of a series in fasttrack.yaml, each with one board that uses it.
3. A target gets a new list when it has none, or when its config/kernel/<config>.config is not
   the one the list was made from (sha256 in index.json): scripts/built-files.sh makes it with
   Armbian's framework. Lists of targets that are gone are removed.
4. ``built-files/<series>--<config>--<arch>.txt.xz`` are the lists, ``index.json`` the armbian/build
   commit, the targets and per series whether every target has its list ("complete"),
   ``armbian-includes.txt`` the headers that Armbian's kernel patches #include.

fasttrack marks a needs-backport fix low priority only in a complete series (fasttrack/built.py).
A board whose dump fails makes every series incomplete: its config might be the one that builds the code.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import lzma
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STABLE = ("git.kernel.org/pub/scm/linux/kernel/git/stable/linux", "mirrors.tuna.tsinghua.edu.cn/git/linux-stable",
          "mirrors.bfsu.edu.cn/git/linux-stable", "kernel.googlesource.com/pub/scm/linux/kernel/git/stable/linux")
BOARD_EXT = (".conf", ".csc", ".wip", ".eos", ".tvb")


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout


def series_from_config() -> list[str]:
    text = (ROOT / "fasttrack.yaml").read_text()
    block = re.search(r"^series:\n((?:\s+- .*\n)+)", text, re.M)
    return re.findall(r'"([\d.]+)"', block.group(1)) if block else []


def board_branches(build: Path) -> list[tuple[str, str]]:
    out = set()
    for f in sorted((build / "config" / "boards").iterdir()):
        if f.suffix not in BOARD_EXT:
            continue
        targets = re.findall(r"^\s*(?:declare -g +)?KERNEL_TARGET=[\"']?([^\"'\n]*)", f.read_text(errors="ignore"), re.M)
        for br in (targets[-1].replace(",", " ").split() if targets else []):
            out.add((f.stem, br))
    return sorted(out)


def dump(build: Path, board: str, branch: str) -> dict | None:
    env = dict(os.environ, PREFER_DOCKER="no", CONFIG_DEFS_ONLY="yes")
    p = subprocess.run(["./compile.sh", "config-dump-json", f"BOARD={board}", f"BRANCH={branch}"], cwd=build,
                       env=env, capture_output=True, text=True, timeout=600)
    try:
        return json.loads(p.stdout)
    except ValueError:
        return None


def inventory(build: Path, series: list[str], jobs: int) -> tuple[dict, list[str]]:
    """{(series, config, arch): (board, branch)} and the board/branch pairs whose dump failed."""
    pairs = board_branches(build)
    targets, failed = {}, []
    with concurrent.futures.ThreadPoolExecutor(jobs) as pool:
        for (board, branch), d in zip(pairs, pool.map(lambda p: dump(build, *p), pairs)):
            if d is None:
                failed.append(f"{board} {branch}")
                continue
            src = (d.get("KERNELSOURCE") or "").split("://")[-1].removesuffix(".git")
            mm = d.get("KERNEL_MAJOR_MINOR")
            if src in STABLE and mm in series and d.get("LINUXCONFIG") and d.get("ARCH"):
                targets.setdefault((mm, d["LINUXCONFIG"], d["ARCH"]), (board, branch))
    return dict(sorted(targets.items())), failed


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else ""


def key(t) -> str:
    return "--".join(t)


def armbian_includes(build: Path) -> list[str]:
    out = set()
    for p in (build / "patch" / "kernel").rglob("*.patch"):
        for line in p.read_text(errors="ignore").splitlines():
            m = re.match(r'\+\s*#\s*include\s*[<"]([^>"]+)[>"]', line)
            if m:
                out.add(m.group(1).rsplit("/", 1)[-1])
    return sorted(out)


def update(work: Path, out: Path, dry_run: bool = False, jobs: int = 6, make_lists=None) -> dict:
    build = work / "build"
    if not (build / ".git").exists():
        subprocess.run(["git", "clone", "-q", "https://github.com/armbian/build.git", str(build)], check=True)
    git(build, "fetch", "-q", "origin")
    git(build, "checkout", "-q", "--", ".")          # configs the framework rewrote last time
    git(build, "reset", "-q", "--hard", "origin/main")
    head = git(build, "rev-parse", "HEAD").strip()
    series = series_from_config()
    targets, failed = inventory(build, series, jobs)
    try:
        index = json.loads((out / "index.json").read_text())
    except (OSError, ValueError):
        index = {}
    lists = index.get("lists", {})
    want = {}
    for t in targets:
        k = key(t)
        sha = sha256(build / "config" / "kernel" / f"{t[1]}.config")
        if not sha:
            continue
        if lists.get(k, {}).get("config_sha256") != sha or not (out / f"{k}.txt.xz").exists():
            want[t] = sha
    gone = sorted(set(lists) - {key(t) for t in targets})
    result = {"armbian_build": head[:12], "targets": len(targets), "remake": [key(t) for t in want],
              "gone": gone, "failed_dumps": failed}
    if dry_run:
        return result
    made, bad = [], []
    out.mkdir(parents=True, exist_ok=True)
    if want:
        (work / "lists").mkdir(exist_ok=True)
        for t in want:
            (work / "lists" / f"{key(t)}.txt").unlink(missing_ok=True)
        with tempfile.NamedTemporaryFile("w", dir=work, suffix=".targets", delete=False) as f:
            f.write("".join(" ".join((*t, *targets[t])) + "\n" for t in want))
        try:
            (make_lists or _make_lists)(work, Path(f.name))
        finally:
            os.unlink(f.name)
            git(build, "checkout", "-q", "--", "config")
        for t, sha in want.items():
            k, src = key(t), work / "lists" / f"{key(t)}.txt"
            if src.exists() and src.stat().st_size:
                (out / f"{k}.txt.xz").write_bytes(lzma.compress(src.read_bytes(), preset=9))
                lists[k] = {"config_sha256": sha, "armbian_build": head[:12], "board": " ".join(targets[t])}
                made.append(k)
            else:
                (out / f"{k}.txt.xz").unlink(missing_ok=True)
                lists.pop(k, None)
                bad.append(k)
    for k in gone:
        (out / f"{k}.txt.xz").unlink(missing_ok=True)
        lists.pop(k, None)
    per_series = {}
    for s in series:
        mine = [key(t) for t in targets if t[0] == s]
        per_series[s] = {"configs": [k.split("--", 1)[1] for k in mine if k in lists],
                         "missing": [k for k in mine if k not in lists],
                         "complete": bool(mine) and all(k in lists for k in mine) and not failed}
    (out / "index.json").write_text(json.dumps({"armbian_build": head, "series": per_series, "lists": lists,
                                                "failed_dumps": failed}, indent=1, sort_keys=True) + "\n")
    (out / "armbian-includes.txt").write_text("".join(h + "\n" for h in armbian_includes(build)))
    return {**result, "made": made, "not_made": bad}


def _make_lists(work: Path, targets: Path) -> None:
    p = subprocess.run(["bash", str(ROOT / "scripts" / "built-files.sh"), str(work), str(targets)],
                       capture_output=True, text=True)
    sys.stdout.write(p.stdout)
    if "ESITO_FINE" not in p.stdout:
        raise RuntimeError(f"built-files.sh rc={p.returncode}: {p.stderr[-300:]}")


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("--work", required=True, type=Path, help="work directory; armbian/build is cloned in <work>/build")
    a.add_argument("--out", type=Path, default=ROOT / "built-files")
    a.add_argument("--dry-run", action="store_true", help="say what would be made, change nothing")
    a.add_argument("--jobs", type=int, default=6, help="parallel config dumps")
    o = a.parse_args(argv)
    o.work.mkdir(parents=True, exist_ok=True)
    r = update(o.work.resolve(), o.out.resolve(), o.dry_run, o.jobs)
    print(json.dumps(r, indent=1))
    return 1 if r.get("not_made") else 0


if __name__ == "__main__":
    sys.exit(main())
