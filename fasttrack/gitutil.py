"""Thin wrappers around git. Everything shells out; no libgit2 dependency."""

from __future__ import annotations

import bisect
import functools
import logging
import os
import re
import subprocess
import time
from pathlib import Path
from typing import Optional

log = logging.getLogger(__name__)


class GitError(RuntimeError):
    pass


# Commits made inside scratch worktrees need an identity even on a bare runner.
_ENV = dict(os.environ)
for _k, _v in (("GIT_AUTHOR_NAME", "ksec-fasttrack"), ("GIT_AUTHOR_EMAIL", "fasttrack@localhost"),
               ("GIT_COMMITTER_NAME", "ksec-fasttrack"), ("GIT_COMMITTER_EMAIL", "fasttrack@localhost")):
    _ENV.setdefault(_k, _v)


# Patches may contain bytes that are not UTF-8 (old commit messages, binary diffs).
# surrogateescape carries them through str unchanged; every file write uses it too.
ENC = {"encoding": "utf-8", "errors": "surrogateescape"}


def _run(repo: Path, args: tuple, input: Optional[str] = None) -> subprocess.CompletedProcess:
    t = time.monotonic()
    proc = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, input=input, env=_ENV, **ENC)
    log.debug("git %s -> %d (%.2fs)", " ".join(args), proc.returncode, time.monotonic() - t)
    return proc


def git(repo: Path, *args: str, check: bool = True, input: Optional[str] = None) -> str:
    proc = _run(repo, args, input)
    if check and proc.returncode != 0:
        raise GitError(f"git {' '.join(args)}: {proc.stderr.strip()}")
    return proc.stdout


def ok(repo: Path, *args: str, input: Optional[str] = None) -> bool:
    return _run(repo, args, input).returncode == 0


def rev(repo: Path, ref: str) -> Optional[str]:
    return _run(repo, ("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}")).stdout.strip() or None


_MK = {k: re.compile(rf"^{k}\s*=\s*(\S*)", re.M) for k in ("VERSION", "PATCHLEVEL", "SUBLEVEL")}


def makefile_version(repo: Path, ref: str) -> tuple[int, int, int]:
    """Kernel version at ``ref``, read from the top-level Makefile."""
    body = git(repo, "show", f"{ref}:Makefile")
    vals = []
    for key in ("VERSION", "PATCHLEVEL", "SUBLEVEL"):
        m = _MK[key].search(body)
        vals.append(int(m.group(1)) if m and m.group(1).isdigit() else 0)
    return tuple(vals)  # type: ignore[return-value]


# Where to get a commit's patch when the local mirror lacks it: GitHub first,
# because git.kernel.org often answers 503 to many requests.
PATCH_URLS = [
    "https://github.com/armbian/linux/commit/{sha}.patch",
    "https://github.com/torvalds/linux/commit/{sha}.patch",
    "https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/patch/?id={sha}",
]


def present(repo: Path, sha: str) -> bool:
    return rev(repo, sha) is not None


def in_history(repo: Path, sha: str, ref: str) -> bool:
    """True when ``sha`` is an ancestor of ``ref``: the tree has that exact commit."""
    return bool(sha) and present(repo, sha) and ok(repo, "merge-base", "--is-ancestor", sha, ref)


_SUBJ = re.compile(r"^Subject:\s*(?:\[[^\]]*\]\s*)?(.+(?:\n[ \t].+)*)", re.M)
_DATE = re.compile(r"^Date:\s*(.+)$", re.M)


def commit_subject(repo: Path, sha: str, patch: str = "") -> str:
    if present(repo, sha):
        return git(repo, "log", "-1", "--format=%s", sha).strip()
    m = _SUBJ.search(patch)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def commit_times(repo: Path, shas: list[str]) -> dict[str, int]:
    """Commit time for local commits (via stdin: thousands of SHAs are fine)."""
    local = [s for s in shas if present(repo, s)]
    out: dict[str, int] = {}
    if local:
        for line in git(repo, "log", "--no-walk=unsorted", "--stdin", "--format=%H %ct",
                        input="\n".join(local) + "\n").splitlines():
            h, _, t = line.partition(" ")
            if t.isdigit():
                out[h] = int(t)
    return out


def release_time(repo: Path, label: str, remote: str = "origin") -> Optional[int]:
    """Commit time of the "Linux X.Y" release that the stable branch starts from."""
    ref = rev(repo, f"{remote}/linux-{label}.y") or rev(repo, f"linux-{label}.y")
    if not ref:
        return None
    out = git(repo, "log", "-1", "--first-parent", "--format=%ct", f"--grep=^Linux {label}$", ref, check=False)
    return int(out) if out.strip().isdigit() else None


def patch_time(patch: str) -> int:
    import email.utils
    m = _DATE.search(patch)
    try:
        return int(email.utils.parsedate_to_datetime(m.group(1)).timestamp()) if m else 1 << 62
    except (TypeError, ValueError):
        return 1 << 62


def is_boundary(repo: Path, sha: str) -> bool:
    """True when ``sha`` sits on the shallow cut: its parent object is not here,
    so a local diff would be against an empty tree (the whole kernel)."""
    body = git(repo, "cat-file", "-p", sha, check=False)
    parents = [l.split()[1] for l in body.splitlines() if l.startswith("parent ")]
    if not parents:
        return bool(body)                         # a true root commit: no useful diff either
    return not ok(repo, "cat-file", "-e", f"{parents[0]}^{{commit}}")


def _fetch_patch(sha: str) -> Optional[str]:
    import urllib.request
    for tmpl in PATCH_URLS:
        url = tmpl.format(sha=sha)
        log.info("download %s", url)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "ksec-fasttrack"})
            with urllib.request.urlopen(req, timeout=60) as r:
                body = r.read().decode(**ENC)
            if "\ndiff --git " in body:
                return body
            log.info("download %s: not a patch", url)
        except Exception as e:
            log.info("download %s: %s", url, e)
    return None


def upstream_patch(repo: Path, sha: str) -> str:
    """The upstream commit as an mbox patch: from the mirror when it has the commit
    and its parent, otherwise downloaded (cached next to the mirror). The second
    case covers mainline fixes newer than every mirrored stable branch, and
    commits on a shallow cut."""
    if present(repo, sha) and not is_boundary(repo, sha):
        return format_patch(repo, sha)
    cache = Path(repo) / "fasttrack-patches" / f"{sha}.patch"
    if cache.exists():
        return cache.read_text(**ENC)
    body = _fetch_patch(sha)
    if body is None:
        raise GitError(f"{sha[:12]} is on the shallow boundary and its patch could not be downloaded")
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(body, **ENC)
    return body


def format_patch(repo: Path, sha: str) -> str:
    """Single commit as an mbox patch, stable across runs (no signature, fixed From line)."""
    return git(repo, "format-patch", "-1", "--stdout", "--no-signature", "--zero-commit", sha)


class Worktree:
    """Disposable detached worktree at ``ref``; removed on exit."""

    def __init__(self, repo: Path, ref: str, path: Path):
        self.repo, self.ref, self.path = repo, ref, path

    def __enter__(self) -> "Worktree":
        if self.path.exists():
            git(self.repo, "worktree", "remove", "--force", str(self.path), check=False)
        git(self.repo, "worktree", "add", "--detach", "--quiet", str(self.path), self.ref)
        return self

    def __exit__(self, *exc) -> None:
        git(self.repo, "worktree", "remove", "--force", str(self.path), check=False)

    def check(self, patch: str, reverse: bool = False) -> bool:
        args = ["apply", "--check"] + (["-R"] if reverse else [])
        return ok(self.path, *args, input=patch)

    def apply(self, patch: str) -> None:
        git(self.path, "apply", "--index", input=patch)

    def commit(self, message: str) -> None:
        git(self.path, "commit", "--quiet", "--no-verify", "-m", message or "fasttrack")

    def apply3(self, patch: str, message: str) -> tuple[bool, list[str]]:
        """3-way apply of a patch (for commits whose parent is not in the mirror)."""
        if ok(self.path, "apply", "-3", "--index", input=patch):
            self.commit(message)
            return True, []
        files = git(self.path, "diff", "--name-only", "--diff-filter=U", check=False).split()
        git(self.path, "reset", "--quiet", "--hard", check=False)
        return False, files

    def cherry_pick(self, sha: str) -> tuple[bool, list[str]]:
        """3-way cherry-pick with full history. Returns (ok, conflicting files)."""
        if ok(self.path, "cherry-pick", "-x", sha):
            return True, []
        files = git(self.path, "diff", "--name-only", "--diff-filter=U", check=False).split()
        git(self.path, "cherry-pick", "--abort", check=False)
        return False, files


# How stable backports name their upstream commit.
_UPSTREAM_REF = r"^(commit ([0-9a-f]{40}) upstream|\[ Upstream commit ([0-9a-f]{40}) \])"
# How a revert names the commit it undoes; one written by hand can abbreviate the sha.
# Stable reverts often go on with "which is\ncommit <sha> upstream.", which reads like
# a backport of that commit.
_REVERTS = r"^This reverts commit ([0-9a-f]{12,40})"


@functools.lru_cache(maxsize=None)
def stable_backports(repo: Path, ref: str) -> dict[str, str]:
    """Upstream sha → stable commit that backports it, from the messages in ``ref``.
    Catches backports that differ from upstream, so neither apply check matches.
    A backport that a later commit of ``ref`` reverts is not carried, and neither does
    the revert carry the upstream commit it names; a reverted revert leaves its target.
    Scans the whole history (~20 s on linux.git); cached per ref."""
    out = git(repo, "log", "--no-merges", "-E", f"--grep={_UPSTREAM_REF}", f"--grep={_REVERTS}",
              "--format=%x1e%H%n%B", ref)
    commits: list[tuple[str, list[str], list[str]]] = []      # newest first: sha, upstream refs, reverted shas
    for rec in out.split("\x1e")[1:]:
        sha, _, body = rec.partition("\n")
        commits.append((sha, [a or b for _, a, b in re.findall(_UPSTREAM_REF, body, re.M)],
                        re.findall(_REVERTS, body, re.M)))
    refs = {sha: ups for sha, ups, _ in commits}
    order = sorted(refs)

    def full(sha: str) -> str:
        i = bisect.bisect_left(order, sha)
        hits = [s for s in order[i:i + 2] if s.startswith(sha)]
        return hits[0] if len(hits) == 1 else sha

    found: dict[str, str] = {}
    reverted: set[str] = set()                                # a revert is read before its target
    for sha, ups, targets in commits:
        if sha in reverted:
            continue
        targets = [full(t) for t in targets]
        reverted.update(targets)
        undone = {u for t in targets for u in refs.get(t, ())}
        for u in ups:
            if u not in undone:
                found.setdefault(u, sha)
    log.info("%s: %d stable backports cite an upstream commit", ref[:12], len(found))
    return found


_DIFF_FILE = re.compile(r"^diff --git a/(\S+) b/(\S+)$", re.M)
# Quilt format, as in stable-queue: no "diff --git" line, only the ---/+++ pair.
# /dev/null stands for a new or a deleted file.
_QUILT_FILE = re.compile(r"^--- (?:a/(\S+)|/dev/null)[^\n]*\n\+\+\+ (?:b/(\S+)|/dev/null)", re.M)


def patch_files(patch: str) -> list[str]:
    """Files a patch touches, in order, from its diff headers (git or quilt format)."""
    out: list[str] = []
    for a, b in _DIFF_FILE.findall(patch) + _QUILT_FILE.findall(patch):
        for f in (a, b):
            if f and f not in out:
                out.append(f)
    return out


def files_in(repo: Path, sha: str) -> list[str]:
    """Files a commit touches. Read from its real patch, because on the shallow
    boundary `git show --name-only` would list the entire tree."""
    return patch_files(upstream_patch(repo, sha))


_NAME = re.compile(r"\b[A-Za-z_][A-Za-z0-9_]{2,}\b")
_C_WORDS = set("""auto break case char const continue default do double else enum extern float for goto if inline int
long register return short signed sizeof static struct switch typedef union unsigned void volatile while bool true false
NULL u8 u16 u32 u64 s8 s16 s32 s64 size_t ssize_t err ret out unlikely likely""".split())


def _changed(patch: str, sign: str) -> list[str]:
    """The ``+`` or ``-`` lines of a patch's hunks, without the sign; file headers left out."""
    return [line[1:] for line in patch.splitlines()
            if line.startswith(sign) and not line.startswith(("+++ ", "--- "))]


def new_names(patch: str, limit: int = 10) -> list[str]:
    """Names the fix starts to use: in its added lines and not in its removed ones,
    C keywords and the usual locals left out; the longest (most specific) first."""
    def names(lines):
        return set(_NAME.findall(re.sub(r"/\*.*?\*/|//.*$", "", "\n".join(lines), flags=re.M | re.S)))
    found = names(_changed(patch, "+")) - names(_changed(patch, "-")) - _C_WORDS
    return sorted(found, key=lambda n: (-len(n), n))[:limit]


def behaviour_hints(repo: Path, stable_ref: str, sha: str, files: list[str], patch: str,
                    limit: int = 15) -> tuple[list[str], list[str]]:
    """(names, commits): the mainline commits before ``sha`` that the stable branch lacks
    and that change lines using a name the fix relies on, in the fix's files, oldest
    first. A backport can build and still be wrong when one of them changed what such
    a name means (e498eb93f961 needs 03f05c4eeb7b: without it the guest hangs at boot).
    Unlike :func:`prerequisite_hints` it does not stop at the oldest commits on the files."""
    names = new_names(patch)
    if not names or not files or not present(repo, sha) or is_boundary(repo, sha):
        return names, []
    rx = r"\b(" + "|".join(re.escape(n) for n in names) + r")\b"
    mainline = git(repo, "log", "--no-merges", "-E", f"-G{rx}", "--format=%H%x09%s", f"{sha}^", f"^{stable_ref}",
                   "--", *files, check=False).splitlines()
    in_stable = set(git(repo, "log", "--no-merges", "--format=%s", stable_ref, f"^{sha}",
                        "--", *files, check=False).splitlines())
    out = [f"{h[:12]} {s}" for h, _, s in (line.partition("\t") for line in reversed(mainline)) if s not in in_stable]
    return names, out[-limit:]


def same_code_elsewhere(repo: Path, stable_ref: str, patch: str, limit: int = 8) -> dict[str, list[str]]:
    """file → removed lines: where the lines the upstream fix removes also stand in the
    stable tree, beyond the copies the fix itself removes. The same defect can sit in a
    second place that upstream had already refactored away, or that the fix missed.
    Only distinctive lines count: 25 characters or more, with a call, an index or ``->``."""
    lines: list[str] = []
    for raw in _changed(patch, "-"):
        s = raw.strip()
        if len(s) >= 25 and re.search(r"[(\[]|->", s) and not s.startswith(("/*", "*", "//")) and s not in lines:
            lines.append(s)
    removed: dict[tuple[str, str], int] = {}
    current = None
    for line in patch.splitlines():
        if line.startswith("--- "):
            current = line[6:].strip() if line.startswith("--- a/") else None
        elif line.startswith("-") and current:
            removed[(current, line[1:].strip())] = removed.get((current, line[1:].strip()), 0) + 1
    out: dict[str, list[str]] = {}
    for s in lines[:limit]:
        count: dict[str, int] = {}
        for hit in git(repo, "grep", "-F", "-c", "-e", s, stable_ref, "--", "*.c", "*.h", check=False).splitlines():
            _, path, n = hit.rsplit(":", 2) if hit.count(":") >= 2 else ("", "", "0")
            count[path] = int(n)
        for path, n in sorted(count.items()):
            if n > removed.get((path, s), 0):
                out.setdefault(path, []).append(s)
    return out


def prerequisite_hints(repo: Path, stable_ref: str, sha: str, files: list[str], limit: int = 15) -> list[str]:
    """Mainline commits touching ``files`` that precede ``sha`` and are not in the
    stable branch, oldest first: the usual reason a fix will not apply.

    ``sha^ ^stable`` needs no merge-base, so it works on a mirror cut at the
    release tag. Stable carries backports under different SHAs, so subjects that
    also appear on stable since the fork are filtered out as well."""
    if not files or not present(repo, sha) or is_boundary(repo, sha):
        return []                                  # no parent here: nothing before it to list
    mainline = git(repo, "log", "--no-merges", "--format=%H%x09%s", f"{sha}^", f"^{stable_ref}",
                   "--", *files, check=False).splitlines()
    in_stable = set(git(repo, "log", "--no-merges", "--format=%s", stable_ref, f"^{sha}",
                        "--", *files, check=False).splitlines())
    out = []
    for line in reversed(mainline):
        h, _, subj = line.partition("\t")
        if subj not in in_stable:
            out.append(f"{h[:12]} {subj}")
    return out[:limit]
