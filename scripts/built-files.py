#!/usr/bin/env python3
"""Keep built-files/ in step with armbian/build: which sources each Armbian kernel config compiles.

    scripts/built-files.py --work <dir> [--out built-files] [--dry-run] [--image-info URL|FILE]

1. ``<work>/build`` is a clone of armbian/build, brought to its main branch.
2. Inventory: Armbian's pre-computed https://github.armbian.com/image-info.json gives each board
   and branch its kernel config, arch and kernel source. The targets are the (series, config, arch)
   that build a kernel of a series in fasttrack.yaml, each with one board that uses it: the stable
   tree, and also vendor and other trees (6.1 is built only from vendor trees). The fixes do not
   reach those kernels, but their code is code that Armbian builds.
3. A target gets a new list when it has none, when its config/kernel/<config>.config is not the
   one the list was made from (sha256 in index.json), or when the 'weekly' branch of this
   repository, which Armbian's builds follow, changed its patches/<series>: the tree is made with
   KERNEL_CVE_PATCHES=yes, and a CVE patch can change what a config builds (Kconfig). The framework
   applies the patches to the stable tree only; a list from another tree is made again when
   armbian/build moves the board to another source or ref ("tree" in index.json).
   scripts/built-files.sh makes it with Armbian's framework.
   Lists of targets that are gone are removed.
4. ``built-files/<series>--<config>--<arch>.txt.xz`` are the lists, ``<same name>.config.xz`` the full
   kernel config each list was made with (the framework's config after olddefconfig; "build" in
   index.json has the kernel version, ARCH, CROSS_COMPILE and the patching summary), ``index.json`` the armbian/build
   commit, the targets and per series whether every target has its list ("complete"),
   ``armbian-includes.txt`` the headers that Armbian's kernel patches #include, ``MAP.md`` the map of
   all kernel configs: how many there are, which count for this repository, their tree and boards.
   It is written again on every run, and a run is started when it would change.

fasttrack marks a needs-backport fix low priority only in a complete series (fasttrack/built.py).
A board whose entry is not config_ok makes every series incomplete: its config might be the one that builds the code.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import lzma
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STABLE = ("git.kernel.org/pub/scm/linux/kernel/git/stable/linux", "mirrors.tuna.tsinghua.edu.cn/git/linux-stable",
          "mirrors.bfsu.edu.cn/git/linux-stable", "kernel.googlesource.com/pub/scm/linux/kernel/git/stable/linux")
IMAGE_INFO = "https://github.armbian.com/image-info.json"
WEEKLY = "weekly"


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout


def series_from_config() -> list[str]:
    text = (ROOT / "fasttrack.yaml").read_text()
    block = re.search(r"^series:\n((?:\s+- .*\n)+)", text, re.M)
    return re.findall(r'"([\d.]+)"', block.group(1)) if block else []


def load_entries(source: str = IMAGE_INFO) -> list:
    if "://" in source:
        with urllib.request.urlopen(source, timeout=300) as r:
            return json.load(r)
    return json.loads(Path(source).read_text())


def config_map(series: list[str], entries: list, build: Path, lists: dict) -> str:
    """built-files/MAP.md: every kernel config of armbian/build, and what it is to this repository."""
    def ver(v):
        return tuple(int(x) for x in re.findall(r"\d+", v or "0"))
    rows, boards_all = {}, set()
    for e in entries:
        v, d = e.get("in", {}).get("vars", {}), e.get("out") or {}
        cfg, mm = d.get("LINUXCONFIG"), d.get("KERNEL_MAJOR_MINOR")
        if not (e.get("config_ok") and cfg and mm):
            continue
        src = (d.get("KERNELSOURCE") or "").split("://")[-1].removesuffix(".git")
        tree = "stable" if src in STABLE else f"{src.split('/', 1)[-1]} {(d.get('KERNELBRANCH') or '').split(':', 1)[-1][:24]}".strip()
        rows.setdefault((mm, cfg, d.get("ARCH") or "", tree), set()).add(v.get("BOARD"))
        boards_all.add(v.get("BOARD"))
    files = sorted(p.name.removesuffix(".config") for p in (build / "config" / "kernel").glob("*.config"))
    used = {k[1] for k in rows}
    mine = sorted((k for k in rows if k[0] in series), key=lambda k: (ver(k[0]), k[3] != "stable", k[1]))
    other = sorted((k for k in rows if k[0] not in series), key=lambda k: (ver(k[0]), k[1]))
    has = [k for k in mine if "--".join(k[:3]) in lists]
    o = ["# Map of the Armbian kernel configs", "",
         "Written by `scripts/built-files.py` on every run; do not edit. Sources: `config/kernel/*.config` of",
         "armbian/build, <https://github.armbian.com/image-info.json>, `series:` in `fasttrack.yaml`, `index.json`.", "",
         "## The count", "", "| Step | Configs | Meaning |", "|---|---|---|",
         f"| files in `config/kernel/` | {len(files)} | every kernel config in armbian/build |",
         f"| used by at least one board | {len(used)} | `LINUXCONFIG` of a board/branch entry in `image-info.json` ({len(boards_all)} boards) |",
         f"| on a series this repository follows | {len(mine)} | {', '.join(sorted(series, key=ver))} |",
         f"| with a list of built files | {len(has)} | `built-files/<series>--<config>--<arch>.txt.xz` |", "",
         "A config counts when a board builds it and its kernel is of a followed series, from the stable tree or from a",
         "vendor tree. The fixes reach stable-tree kernels only; the lists say what Armbian builds of a series. A series",
         "with a missing list is not complete, and nothing in it gets low priority.", "",
         "## Per series", "", "| Series | Stable configs | Vendor configs | With a list | Boards |", "|---|---|---|---|---|"]
    for s in sorted(series, key=ver):
        ks = [k for k in mine if k[0] == s]
        o.append(f"| {s} | {sum(k[3] == 'stable' for k in ks)} | {sum(k[3] != 'stable' for k in ks)} | "
                 f"{sum(k in has for k in ks)} of {len(ks)} | {len(set().union(*(rows[k] for k in ks)) if ks else ())} |")
    def full(k):   # the full config published with the list, when the list was made with it
        name = "--".join(k[:3])
        return f"[config]({name}.config.xz)" if "build" in lists.get(name, {}) else ""
    o += ["", "## The configs that count", "",
          "`Full config` is the kernel config the list was made with, after `olddefconfig` (`xz -dc` to read it).", "",
          "| Series | Config | Arch | Tree | Boards | List | Full config |", "|---|---|---|---|---|---|---|"]
    o += [f"| {k[0]} | `{k[1]}` | {k[2]} | {k[3]} | {len(rows[k])} | {'yes' if k in has else '**missing**'} | {full(k)} |" for k in mine]
    o += ["", "## Configs on series this repository does not follow", "",
          "No patch set exists for these series, so no list is made.", "",
          "| Series | Config | Arch | Tree | Boards |", "|---|---|---|---|---|"]
    o += [f"| {k[0]} | `{k[1]}` | {k[2]} | {k[3]} | {len(rows[k])} |" for k in other]
    o += ["", "## Config files no board uses", "", "Not in `image-info.json`: no Armbian image builds them.", "",
          ", ".join(f"`{f}`" for f in files if f not in used) or "None.", ""]
    return "\n".join(o)


def inventory(series: list[str], source=IMAGE_INFO) -> tuple[dict, list[str]]:
    """{(series, config, arch): (board, branch, tree)} and the board/branch pairs that are not config_ok.

    ``tree`` is "" for the stable tree and "<source> <ref>" for any other."""
    entries = source if isinstance(source, list) else load_entries(source)
    targets, failed = {}, set()
    for e in entries:
        v, d = e.get("in", {}).get("vars", {}), e.get("out") or {}
        board, branch = v.get("BOARD"), v.get("BRANCH")
        if not e.get("config_ok"):
            failed.add(f"{board} {branch}")
            continue
        src = (d.get("KERNELSOURCE") or "").split("://")[-1].removesuffix(".git")
        mm = d.get("KERNEL_MAJOR_MINOR")
        if src and mm in series and d.get("LINUXCONFIG") and d.get("ARCH") and board and branch:
            tree = "" if src in STABLE else f"{src} {d.get('KERNELBRANCH') or ''}".strip()
            targets.setdefault((mm, d["LINUXCONFIG"], d["ARCH"]), (board, branch, tree))
    return dict(sorted(targets.items())), sorted(failed)


def weekly_patches(series: str) -> str:
    """The git tree id of patches/<series> on the 'weekly' branch; "" when it has none."""
    subprocess.run(["git", "-C", str(ROOT), "fetch", "-q", "origin", f"+refs/heads/{WEEKLY}:refs/remotes/origin/{WEEKLY}"],
                   capture_output=True)
    p = subprocess.run(["git", "-C", str(ROOT), "rev-parse", f"origin/{WEEKLY}:patches/{series}"],
                       capture_output=True, text=True)
    return p.stdout.strip() if p.returncode == 0 else ""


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


def update(work: Path, out: Path, dry_run: bool = False, image_info: str = IMAGE_INFO, make_lists=None) -> dict:
    build = work / "build"
    if not (build / ".git").exists():
        subprocess.run(["git", "clone", "-q", "--depth", "1", "https://github.com/armbian/build.git", str(build)], check=True)
    git(build, "fetch", "-q", "--depth", "1", "origin", "+refs/heads/main:refs/remotes/origin/main")
    git(build, "checkout", "-q", "--", ".")          # configs the framework rewrote last time
    git(build, "reset", "-q", "--hard", "origin/main")
    head = git(build, "rev-parse", "HEAD").strip()
    series = series_from_config()
    entries = load_entries(image_info)
    targets, failed = inventory(series, entries)
    weekly = {s: weekly_patches(s) for s in series}
    try:
        index = json.loads((out / "index.json").read_text())
    except (OSError, ValueError):
        index = {}
    lists = index.get("lists", {})
    want = {}
    # The weekly patches go only on the stable tree: a list from another tree does not follow them.
    tree = {t: (*targets[t], "")[2] for t in targets}
    patches = {t: "" if tree[t] else weekly[t[0]] for t in targets}
    for t in targets:
        k = key(t)
        sha = sha256(build / "config" / "kernel" / f"{t[1]}.config")
        if not sha:
            continue
        old = lists.get(k, {})
        if (old.get("config_sha256") != sha or old.get("weekly_patches", "") != patches[t] or old.get("tree", "") != tree[t]
                or not all((out / f"{k}{x}").exists() for x in (".txt.xz", ".config.xz"))):
            want[t] = sha
    gone = sorted(set(lists) - {key(t) for t in targets})
    # A config whose dump fails (or comes back) changes no list, but the published index must say so:
    # with a failed dump no series is complete, and fasttrack gives no low priority.
    old_map = (out / "MAP.md").read_text() if (out / "MAP.md").exists() else ""
    result = {"armbian_build": head[:12], "targets": len(targets), "remake": [key(t) for t in want],
              "gone": gone, "failed_dumps": failed, "failed_changed": failed != index.get("failed_dumps", []),
              "map_changed": config_map(series, entries, build, lists) != old_map}
    if dry_run:
        return result
    made, bad = [], []
    out.mkdir(parents=True, exist_ok=True)
    if want:
        (work / "lists").mkdir(exist_ok=True)
        for t in want:
            for suffix in (".txt", ".config", ".build"):
                (work / "lists" / f"{key(t)}{suffix}").unlink(missing_ok=True)
        with tempfile.NamedTemporaryFile("w", dir=work, suffix=".targets", delete=False) as f:
            f.write("".join(" ".join((*t, *targets[t][:2])) + "\n" for t in want))
        try:
            (make_lists or _make_lists)(work, Path(f.name))
        finally:
            os.unlink(f.name)
            git(build, "checkout", "-q", "--", "config")
        for t, sha in want.items():
            k, src = key(t), work / "lists" / f"{key(t)}.txt"
            if src.exists() and src.stat().st_size:
                (out / f"{k}.txt.xz").write_bytes(lzma.compress(src.read_bytes(), preset=9))
                lists[k] = {"config_sha256": sha, "weekly_patches": patches[t], "armbian_build": head[:12],
                            "board": " ".join(targets[t][:2])}
                if tree[t]:
                    lists[k]["tree"] = tree[t]
                # What the list was made with: the full kernel config and the facts of that build.
                cfg, info = src.with_suffix(".config"), src.with_suffix(".build")
                if cfg.exists() and cfg.stat().st_size:
                    (out / f"{k}.config.xz").write_bytes(lzma.compress(cfg.read_bytes(), preset=9))
                else:
                    (out / f"{k}.config.xz").unlink(missing_ok=True)
                if info.exists():
                    lists[k]["build"] = dict(line.split("=", 1) for line in info.read_text().splitlines() if "=" in line)
                made.append(k)
            else:
                (out / f"{k}.txt.xz").unlink(missing_ok=True)
                (out / f"{k}.config.xz").unlink(missing_ok=True)
                lists.pop(k, None)
                bad.append(k)
    for k in gone:
        (out / f"{k}.txt.xz").unlink(missing_ok=True)
        (out / f"{k}.config.xz").unlink(missing_ok=True)
        lists.pop(k, None)
    per_series = {}
    for s in series:
        mine = [key(t) for t in targets if t[0] == s]
        per_series[s] = {"configs": [k.split("--", 1)[1] for k in mine if k in lists],
                         "missing": [k for k in mine if k not in lists],
                         "complete": bool(mine) and all(k in lists for k in mine) and not failed}
    (out / "index.json").write_text(json.dumps({"armbian_build": head, "weekly_patches": weekly,
                                                "series": per_series, "lists": lists,
                                                "failed_dumps": failed}, indent=1, sort_keys=True) + "\n")
    (out / "armbian-includes.txt").write_text("".join(h + "\n" for h in armbian_includes(build)))
    (out / "MAP.md").write_text(config_map(series, entries, build, lists))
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
    a.add_argument("--image-info", default=IMAGE_INFO, help="URL or file of Armbian's image-info.json")
    o = a.parse_args(argv)
    o.work.mkdir(parents=True, exist_ok=True)
    r = update(o.work.resolve(), o.out.resolve(), o.dry_run, o.image_info)
    print(json.dumps(r, indent=1))
    return 1 if r.get("not_made") else 0


if __name__ == "__main__":
    sys.exit(main())
