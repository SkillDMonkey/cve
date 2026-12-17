"""Pull every upstream source into the data directory. Incremental after the first run.

    vulns.git         kernel CNA CVE records (fix commits, per-series fixed-in)
    stable-queue.git  patches queued for the next point release of each series
    linux.git         mainline + linux-X.Y.y for each configured series

GitHub mirrors of these repositories keep their sync workflow on their default
branch, so the tool names the branch it reads (``master``), never HEAD.
    releases.json     kernel.org's latest release per series (staleness check)
    kev.json          CISA known-exploited catalogue (urgency only)

linux.git is fetched shallow by default: history starts right after the release
tag of the oldest tracked series (v6.18 for 6.18 + 7.3). That is enough for
everything the tool does. A CVE fix that landed before vX.Y means X.Y is
unaffected, so every fix it can need is newer than the tag. Nothing needs the
fork point itself: prerequisite hints are "mainline commits before the fix that
the stable branch does not contain", which is a plain ``fix^ ^stable`` range. Set ``shallow: false`` for a full mirror
(~5 GB). Either way, keep the data directory on persistent disk.
"""

from __future__ import annotations

import logging
import os
import subprocess
import time
import urllib.request
from pathlib import Path

KORG = "https://git.kernel.org/pub/scm/linux"
DEFAULTS = {
    "vulns": f"{KORG}/security/vulns.git",
    "stable_queue": f"{KORG}/kernel/git/stable/stable-queue.git",
    "linux": f"{KORG}/kernel/git/stable/linux.git",
    "releases": "https://www.kernel.org/releases.json",
    "kev": "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json",
}


log = logging.getLogger(__name__)


# git.kernel.org sometimes answers 502. Retry network commands before the sync fails.
RETRY_DELAYS = (30, 120)


def _retry(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    for delay in (*RETRY_DELAYS, None):
        try:
            return subprocess.run(cmd, check=True, **kw)
        except subprocess.CalledProcessError:
            if delay is None:
                raise
            print(f"warn: {' '.join(cmd[:4])} failed; retry in {delay} s")
            time.sleep(delay)
    raise AssertionError("unreachable")


def _git(*args: str, cwd: Path | None = None) -> None:
    # Verbose: let git print its clone/fetch progress.
    if log.isEnabledFor(logging.INFO):
        args = tuple(a for a in args if a != "--quiet")
    log.info("$ git %s", " ".join(args))
    t = time.monotonic()
    sub = args[2] if args[0] == "-C" else args[0]
    if sub in ("clone", "fetch"):
        _retry(["git", *args], cwd=cwd)
    else:
        subprocess.run(["git", *args], cwd=cwd, check=True)
    log.info("git %s: %.1fs", sub, time.monotonic() - t)


BRANCH = "master"   # the branch of vulns.git and stable-queue.git that the tool reads


def _origin(dest: Path, url: str) -> None:
    """A cached clone follows a changed source URL."""
    _git("-C", str(dest), "remote", "set-url", "origin", url)


def _sparse_queue(url: str, dest: Path) -> None:
    """stable-queue, but only its queue-X.Y/ directories: the releases/ archive
    of every past patch is ~3 GB and never read."""
    if not (dest / ".git").is_dir():
        _git("clone", "--quiet", "--depth", "1", "--no-checkout", "--branch", BRANCH, url, str(dest))
    _origin(dest, url)
    _git("-C", str(dest), "sparse-checkout", "set", "--no-cone", "/queue-*/")
    _git("-C", str(dest), "fetch", "--quiet", "--depth", "1", "origin", BRANCH)
    _git("-C", str(dest), "reset", "--quiet", "--hard", "FETCH_HEAD")


def queue_history(url: str, dest: Path, days: int) -> None:
    """stable-queue with the last ``days`` of history, without file contents: a
    patch the stable team dropped after review shows only there (queue.dropped).
    Commits and trees are a few MB; the few dropped files are fetched on demand."""
    since = f"--shallow-since={days} days ago"
    if not (dest / "objects").is_dir():
        _git("clone", "--quiet", "--bare", "--single-branch", "--branch", BRANCH, "--filter=blob:none",
             since, url, str(dest))
    else:
        _git("-C", str(dest), "remote", "set-url", "origin", url)
        _git("-C", str(dest), "fetch", "--quiet", since, "origin", f"+refs/heads/{BRANCH}:refs/heads/{BRANCH}")


def _shallow(url: str, dest: Path) -> None:
    if (dest / ".git").is_dir():
        _origin(dest, url)
        _git("-C", str(dest), "fetch", "--quiet", "--depth", "1", "origin", BRANCH)
        _git("-C", str(dest), "reset", "--quiet", "--hard", "FETCH_HEAD")
    else:
        _git("clone", "--quiet", "--depth", "1", "--branch", BRANCH, url, str(dest))


def _download(url: str, dest: Path) -> bool:
    tmp = dest.with_suffix(dest.suffix + ".tmp")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "ksec-fasttrack"})
        with urllib.request.urlopen(req, timeout=60) as r, open(tmp, "wb") as fh:
            fh.write(r.read())
        os.replace(tmp, dest)
        return True
    except Exception as e:  # enrichment only; never fail the sync for it
        print(f"warn: {url}: {e}")
        tmp.unlink(missing_ok=True)
        return False


def oldest_tag(series: list[str]) -> str:
    major, minor = min(tuple(int(x) for x in str(s).split(".")[:2]) for s in series)
    return f"v{major}.{minor}"


def shallow_boundary(series: list[str]) -> str:
    """Exclude the oldest series' release tag and everything before it."""
    return oldest_tag(series)


def fetch_linux(linux: Path, url: str, series: list[str], shallow: bool = True,
                mainline: bool = True, mainline_ref: str = "master") -> None:
    """Bare mirror with origin/linux-X.Y.y (and origin/master when ``mainline``).
    ``mainline_ref`` is the source branch with Linus' tree: ``master`` on
    kernel.org, ``mainline`` on armbian/linux. It is stored as origin/master.
    First fetch decides depth."""
    fresh = not (linux / "objects").is_dir()
    if fresh:
        _git("init", "--quiet", "--bare", str(linux))
        _git("-C", str(linux), "remote", "add", "origin", url)
    else:
        _git("-C", str(linux), "remote", "set-url", "origin", url)
    # No git maintenance in the background: CI saves data/ to its cache when the
    # job ends, and a lock a background job holds then breaks every later run.
    for key, val in (("gc.auto", "0"), ("maintenance.auto", "false"), ("fetch.writeCommitGraph", "false")):
        _git("-C", str(linux), "config", key, val)
    # The repository is ours alone while sync runs: any lock is stale.
    for lock in linux.glob("**/*.lock"):
        if not lock.is_relative_to(linux / "worktrees"):
            log.info("remove stale %s", lock)
            lock.unlink()
    log.info("list heads on %s", url)
    heads = set(_retry(["git", "ls-remote", "--heads", url], capture_output=True, text=True).stdout.split())
    refspecs = []
    if mainline:
        if f"refs/heads/{mainline_ref}" in heads:
            refspecs.append(f"+refs/heads/{mainline_ref}:refs/remotes/origin/master")
        else:
            print(f"warn: {mainline_ref} not on {url}; mainline fixes are downloaded")
    for s in series:
        if f"refs/heads/linux-{s}.y" in heads:
            refspecs.append(f"+refs/heads/linux-{s}.y:refs/remotes/origin/linux-{s}.y")
        else:
            # e.g. trunk before its first point release; run/cve skip it until it exists
            print(f"warn: linux-{s}.y not on {url}; skipped")
    if fresh and shallow:
        _git("-C", str(linux), "fetch", "--quiet", "--no-tags",
             f"--shallow-exclude={shallow_boundary(series)}", "origin", *refspecs)
    else:
        _git("-C", str(linux), "fetch", "--quiet", "--prune", "--no-tags", "origin", *refspecs)
    _git("-C", str(linux), "worktree", "prune")
    # Without a commit graph, "is this commit in stable?" walks the whole history:
    # about 3 s per mainline fix. --split adds only the new commits each time.
    # Only a speed-up: a failed write must not fail the sync.
    try:
        _git("-C", str(linux), "commit-graph", "write", "--reachable", "--split")
    except subprocess.CalledProcessError as e:
        log.warning("commit-graph write failed (%s); run is slower", e)


def sync(data: Path, series: list[str], urls: dict | None = None, shallow: bool = True,
         mainline: bool = True, log=print, mainline_ref: str = "master", queue_days: int = 0) -> None:
    u = {**DEFAULTS, **(urls or {})}
    data.mkdir(parents=True, exist_ok=True)

    log("==> vulns.git")
    _shallow(u["vulns"], data / "vulns")
    log("==> stable-queue.git")
    _sparse_queue(u["stable_queue"], data / "stable-queue")
    if queue_days:
        log(f"==> stable-queue.git history ({queue_days} days, no blobs)")
        queue_history(u["stable_queue"], data / "stable-queue-history", queue_days)

    what = ([mainline_ref] if mainline else []) + [f"linux-{s}.y" for s in series]
    log(f"==> linux.git ({' + '.join(what)}{', shallow' if shallow else ''})")
    fetch_linux(data / "linux", u["linux"], series, shallow, mainline, mainline_ref)

    log("==> feeds")
    _download(u["releases"], data / "releases.json")
    _download(u["kev"], data / "kev.json")
    log(f"==> done: {data}")


def fingerprint(series: list[str], urls: dict | None = None, extra: list[Path] = ()) -> str:
    """Hash of every input that can change a run's result, without cloning:
    vulns and stable-queue heads, the stable branch heads, the KEV and release
    feeds, and the tool's own files (``extra``). Mainline master is left out:
    it moves all the time, and a run reads it only for commits CVE records name."""
    import hashlib

    u = {**DEFAULTS, **(urls or {})}
    h = hashlib.sha256()
    heads = [(u["vulns"], f"refs/heads/{BRANCH}"), (u["stable_queue"], f"refs/heads/{BRANCH}")] + \
            [(u["linux"], f"refs/heads/linux-{s}.y") for s in series]
    for url, ref in heads:
        out = subprocess.run(["git", "ls-remote", url, ref], capture_output=True, text=True, timeout=120)
        if out.returncode != 0:
            raise RuntimeError(f"git ls-remote {url} {ref}: {out.stderr.strip()}")
        h.update(f"{url} {out.stdout.split()[0] if out.stdout else '-'}\n".encode())
    for url in (u["kev"], u["releases"]):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "ksec-fasttrack"})
            with urllib.request.urlopen(req, timeout=60) as r:
                h.update(hashlib.sha256(r.read()).digest())
        except Exception as e:  # a feed that is down does not block the check
            log.warning("%s: %s", url, e)
    for f in sorted(Path(p) for p in extra):
        h.update(f.as_posix().encode() + f.read_bytes())
    return h.hexdigest()
