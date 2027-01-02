"""Which kernel sources Armbian builds: low priority for fixes in code no Armbian config compiles.

``built-files/<series>--<config>--<arch>.txt.xz`` lists, one path per line, every source file
that Armbian kernel config compiles (vmlinux and modules, Armbian's own patches and drivers
included). ``scripts/built-files.py`` makes the lists with Armbian's build framework
and records in ``built-files/index.json`` the armbian/build commit and the configs behind each
series. A series whose lists are missing or incomplete is never marked: without a full list we
cannot tell.

A needs-backport fix is low priority when none of its files is built: no listed source, and
no header that a listed source includes (followed up to a few levels through the series tree).
It stays open in unpatched.json; people who build their own kernels can enable that code.
"""

from __future__ import annotations

import json
import lzma
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

from . import gitutil

LOW = "low"
SOURCES = (".c", ".h", ".S", ".rs")
IGNORED = ("Documentation/", "tools/testing/selftests/")
DEPTH = 6
INCLUDE = re.compile(r'#\s*include\s*[<"]([^>"]+)[>"]')


@dataclass
class Built:
    series: str
    files: set[str]
    configs: list[str]
    arches: set[str]                                        # kernel arch/ names the configs use
    armbian_includes: set[str] = field(default_factory=set)  # headers Armbian's patches #include
    _includers: dict = field(default_factory=dict, repr=False)

    def includers(self, repo: Path, ref: str, header: str) -> list[str]:
        """Files of the series tree at ``ref`` that #include ``header`` (matched by basename)."""
        if header not in self._includers:
            base = header.rsplit("/", 1)[-1]
            hits = gitutil.git(repo, "grep", "-l", "-F", base, ref, "--", "*.c", "*.h", "*.S", "*.rs",
                               check=False).splitlines()
            out = []
            for hit in hits:
                path = hit.split(":", 1)[1] if hit.startswith(ref + ":") else hit
                if path == header:
                    continue
                text = gitutil.git(repo, "show", f"{ref}:{path}", check=False)
                if any(m.group(1).rsplit("/", 1)[-1] == base for m in INCLUDE.finditer(text)):
                    out.append(path)
            self._includers[header] = out
        return self._includers[header]

    def used(self, repo: Path, ref: str, path: str, seen: set, depth: int = 0) -> Optional[list[str]]:
        """The include chain from ``path`` to a built source, or None."""
        if path in self.files:
            return [path]
        if depth > DEPTH or path in seen:
            return None
        seen.add(path)
        for f in self.includers(repo, ref, path):
            chain = self.used(repo, ref, f, seen, depth + 1)
            if chain:
                return [path] + chain
        return None

    def not_built(self, repo: Path, ref: str, files: list[str]) -> Optional[str]:
        """Why no Armbian config builds ``files``; None when one does, or when we cannot tell."""
        files = [f for f in files if not f.startswith(IGNORED)]
        if not files:
            return None
        why = []
        for f in files:
            m = re.match(r"arch/([^/]+)/", f)
            if m and m.group(1) not in self.arches:
                why.append(f"{f}: arch {m.group(1)}")
                continue
            if not f.endswith(SOURCES):
                return None                      # Kconfig, Makefile, dts...: the lists do not decide those
            if not gitutil.ok(repo, "cat-file", "-e", f"{ref}:{f}"):
                return None                      # not in this series (renamed, or mainline only): we cannot tell
            if self.used(repo, ref, f, set()):
                return None
            if f.rsplit("/", 1)[-1] in self.armbian_includes:
                return None
            why.append(f"{f}: not compiled or included")
        return (f"no Armbian {self.series} config builds it ({len(self.configs)} configs): " + "; ".join(why))


KARCH = {"arm64": "arm64", "armhf": "arm", "riscv64": "riscv", "amd64": "x86", "loong64": "loongarch"}


def load(root: Path, series: str) -> Optional[Built]:
    """The list of a series from ``root`` (built-files/), or None when it is missing or incomplete."""
    try:
        index = json.loads((root / "index.json").read_text())
    except (OSError, ValueError):
        return None
    entry = index.get("series", {}).get(series)
    if not entry or not entry.get("complete") or not entry.get("configs") or index.get("failed_dumps"):
        return None
    files: set[str] = set()
    for c in entry["configs"]:
        try:
            files |= set(lzma.decompress((root / f"{series}--{c}.txt.xz").read_bytes()).decode().split())
        except (OSError, lzma.LZMAError):
            return None
    arches = {KARCH.get(c.rsplit("--", 1)[-1], "?") for c in entry["configs"]}
    inc = root / "armbian-includes.txt"
    return Built(series, files, list(entry["configs"]), arches, set(inc.read_text().split()) if inc.exists() else set())


def mark_reviewed(results, attempts: dict, repo: Optional[Path] = None, built_root: Optional[Path] = None) -> int:
    """Low priority from review, for what the file rule cannot see: a fix that also touches built files while the
    defect itself is only in code no Armbian config builds. attempts.json carries ``"priority": "low"``,
    ``priority_reason`` and ``priority_files`` (the files that hold the defect) for that CVE and series, and every
    CVE of the fix needs the mark. The mark has no end date, so each run checks it again: it has no effect when a
    config of the series builds one of ``priority_files``, when the entry names no files, or when the series has
    no complete lists. The fix stays open like any other low priority one."""
    n = 0
    lists: dict = {}
    for r in results:
        for c in r.candidates:
            if c.priority or c.verdict != "needs-backport" or c.backport:
                continue
            entries = [(attempts.get(cve) or {}).get(r.series) or {} for cve in c.cves]
            if not entries or not all(x.get("priority") == LOW for x in entries):
                continue
            files = sorted({f for x in entries for f in (x.get("priority_files") or [])})
            if r.series not in lists:
                lists[r.series] = load(built_root, r.series) if built_root and repo else None
            b = lists[r.series]
            if not files or b is None or not b.not_built(repo, r.head, files):
                continue            # no files named, no complete lists, or a config builds the code now
            c.priority = LOW
            c.priority_reason = (next((x["priority_reason"] for x in entries if x.get("priority_reason")), "")
                                 or "marked low priority in attempts.json")
            n += 1
    return n


def mark(repo: Path, ref: str, candidates, built: Optional[Built]) -> int:
    """Low priority on the needs-backport candidates no config builds; returns how many."""
    if built is None:
        return 0
    n = 0
    for c in candidates:
        if c.verdict != "needs-backport" or c.backport:
            continue
        files = c.files or gitutil.patch_files(c.patch)
        why = built.not_built(repo, ref, files)
        if why:
            c.priority, c.priority_reason = LOW, why
            n += 1
    return n
