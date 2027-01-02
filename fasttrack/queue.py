"""stable-queue.git: patches already selected for the next point release.

``queue-X.Y/series`` lists patch files in apply order. Each patch names
its mainline origin in one of the two forms the stable maintainers use:

    commit 0123abcd... upstream.
    [ Upstream commit 0123abcd... ]
"""

from __future__ import annotations

import datetime
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

_UPSTREAM = re.compile(
    r"^(?:commit ([0-9a-f]{40}) upstream\.?|\[\s*Upstream commit ([0-9a-f]{40})\s*\])",
    re.M | re.I,
)
_SUBJECT = re.compile(r"^Subject:\s*(?:\[[^\]]*\]\s*)?(.+(?:\n[ \t].+)*)", re.M)


@dataclass
class QueuedPatch:
    series: tuple[int, int]
    file: str
    upstream: Optional[str]
    subject: str
    body: str


def _subject(body: str) -> str:
    m = _SUBJECT.search(body)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def load_queue(root: Path, series: tuple[int, int]) -> list[QueuedPatch]:
    qdir = root / f"queue-{series[0]}.{series[1]}"
    sfile = qdir / "series"
    if not sfile.exists():
        return []
    out = []
    for line in sfile.read_text().splitlines():
        name = line.split("#", 1)[0].strip()
        if not name:
            continue
        p = qdir / name
        if not p.exists():
            continue
        body = p.read_text(encoding="utf-8", errors="surrogateescape")
        m = _UPSTREAM.search(body)
        up = (m.group(1) or m.group(2)) if m else None
        out.append(QueuedPatch(series, name, up, _subject(body), body))
    return out


# --------------------------------------------------------------------------- patches stable review dropped
#
# A patch can leave stable-queue in two ways. At a release, the queue moves to
# releases/X.Y.Z/ in one commit. When review finds a problem ("drop 39 patches
# based on RC review feedback"), the file is deleted and nothing is added. The
# -rc review mails and the author's own posts stay on the list either way, so a
# post alone does not show that the stable team took the patch out again: the
# queue's history does.

@dataclass
class Drop:
    upstream: str
    file: str
    commit: str
    date: str          # YYYY-MM-DDTHH:MM:SSZ, commit time of the drop in UTC


def _git(repo: Path, *args: str, stdin: Optional[str] = None) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], input=stdin, capture_output=True, text=True,
                          errors="surrogateescape", check=True).stdout


def _blobs(repo: Path, oids: list[str]) -> list[str]:
    """Contents of ``oids``, in order, with one ``git cat-file --batch``. In a partial
    clone the missing blobs are fetched first in one request (as git's own lazy
    fetch does, but for all of them at once: one by one takes minutes)."""
    subprocess.run(["git", "-C", str(repo), "-c", "fetch.negotiationAlgorithm=noop", "fetch", "--quiet", "--no-tags",
                    "--no-write-fetch-head", "--recurse-submodules=no", "--filter=blob:none", "--stdin", "origin"],
                   input="\n".join(oids) + "\n", capture_output=True, text=True)   # best effort: cat-file fetches the rest
    raw = subprocess.run(["git", "-C", str(repo), "cat-file", "--batch"], input="\n".join(oids).encode() + b"\n",
                         capture_output=True, check=True).stdout
    out, pos = [], 0
    for _ in oids:
        eol = raw.index(b"\n", pos)
        head = raw[pos:eol].split()
        if head[-1] == b"missing":
            out.append("")
            pos = eol + 1
            continue
        size = int(head[2])
        out.append(raw[eol + 1:eol + 1 + size].decode("utf-8", "surrogateescape"))
        pos = eol + 1 + size + 1
    return out


def dropped(history: Path, series: tuple[int, int], ref: str = "master") -> dict[str, Drop]:
    """Upstream sha → the drop, for patches whose last event in queue-X.Y/ or staging-X.Y/
    is a removal that was not a release or a move. ``history`` is a clone of stable-queue
    with history (a blob-less partial clone is enough: only the dropped files are read).

    staging-X.Y/ holds candidates before they reach the queue: every few days they move
    into queue-X.Y/ under the same file name ("merge staging into queue"). So a file that
    leaves staging-X.Y/ in the commit that adds it to queue-X.Y/ was moved; one that
    leaves staging and does not enter the queue in that commit was dropped there, and its
    ``Drop.file`` is ``staging-X.Y/<name>``."""
    label = f"{series[0]}.{series[1]}"
    released = re.compile(rf"releases/{re.escape(label)}\.\d+/(.+)$")
    dirs = (f"queue-{label}", f"staging-{label}")
    log = _git(history, "log", "--reverse", "--no-renames", "--format=@%H %ct", "--name-status",
               ref, "--", *(f"{d}/" for d in dirs), "releases/")
    commits: list[tuple[str, str, list[tuple[str, str, str]], set[str]]] = []
    for line in log.splitlines():
        if line.startswith("@"):
            sha, ts = line[1:].split()
            commits.append((sha, utc(datetime.datetime.fromtimestamp(int(ts), datetime.timezone.utc)), [], set()))
        elif line.strip() and commits:
            status, path = line[0], line.split("\t")[-1]
            top, _, name = path.partition("/")
            if top in dirs and name and name != "series":
                commits[-1][2].append((status, top, name))
            elif status == "A" and (m := released.match(path)):
                commits[-1][3].add(m.group(1))
    last: dict[str, tuple[str, str, str, str]] = {}     # file → (event, commit, date, directory)
    for sha, day, changes, rel in commits:
        queued_now = {name for status, top, name in changes if status == "A" and top == dirs[0]}
        for status, top, name in changes:
            if top == dirs[0]:
                if status == "A":
                    last[name] = ("queued", sha, day, top)
                elif status == "D":
                    last[name] = ("released" if name in rel else "dropped", sha, day, top)
            elif status == "A" and last.get(name, ("",))[0] != "queued":
                last[name] = ("staged", sha, day, top)
            elif status == "D" and name not in queued_now and last.get(name, ("",))[0] == "staged":
                last[name] = ("dropped", sha, day, top)
    gone = [(name, sha, day, top) for name, (event, sha, day, top) in last.items() if event == "dropped"]
    if not gone:
        return {}
    # Blob ids come from trees; cat-file then fetches the missing blobs of a partial clone.
    revs = [f"{sha}^:{top}/{name}" for name, sha, _, top in gone]
    try:
        oids = _git(history, "rev-parse", *revs).split()
    except subprocess.CalledProcessError:
        # A drop commit at the shallow boundary has no parent here: skip that file, read the rest.
        oids = []
        for rev in revs:
            try:
                oids.append(_git(history, "rev-parse", "--verify", "--quiet", rev).strip())
            except subprocess.CalledProcessError:
                oids.append("")
    # A second copy of a patch that stays under another name was not dropped ("drop duplicate staging patches").
    kept = {sha: set(_git(history, "ls-tree", "--format=%(objectname)", sha, *(f"{d}/" for d in dirs)).split())
            for sha in {sha for _, sha, _, _ in gone}}
    readable = [(g, oid) for g, oid in zip(gone, oids) if oid and oid not in kept[g[1]]]
    if not readable:
        return {}
    out: dict[str, Drop] = {}
    for (name, sha, day, top), body in zip([g for g, _ in readable], _blobs(history, [oid for _, oid in readable])):
        m = _UPSTREAM.search(body)
        if m:
            up = m.group(1) or m.group(2)
            if up not in out or out[up].date < day:
                out[up] = Drop(up, name if top == dirs[0] else f"{top}/{name}", sha, day)
    return out


def utc(t: datetime.datetime) -> str:
    """``t`` as YYYY-MM-DDTHH:MM:SSZ: drop and post compare by time, not by day (a fixed
    version can be posted the same day the first one was dropped)."""
    if t.tzinfo is None:                                     # "-0000": UTC, origin unknown
        t = t.replace(tzinfo=datetime.timezone.utc)
    return t.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def post_date(body: str) -> str:
    """UTC time (YYYY-MM-DDTHH:MM:SSZ) of a posted patch's Date: header, or "" when it has none."""
    import email.utils
    m = re.search(r"^Date:\s*(.+)$", body, re.M)
    try:
        return utc(email.utils.parsedate_to_datetime(m.group(1).strip())) if m else ""
    except (TypeError, ValueError):
        return ""


def not_dropped(posts: list[str], drop: Optional[Drop]) -> list[str]:
    """The posts stable review has not dropped: those newer than the drop (a fixed
    version posted after it), or all of them when the patch was never dropped."""
    if not drop:
        return posts
    return [p for p in posts if post_date(p) > drop.date]
