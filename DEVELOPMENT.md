# Development

How the tool works, and how to use its output. For an overview, see [README.md](README.md). To contribute backports, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Quick start

```
./fasttrack.sh sync                         # pull sources; linux.git is shallow from v<oldest series>
./fasttrack.sh run                          # gather + verify; see report.md
./fasttrack.sh why CVE-2026-1234            # is a CVE covered, and if not, why
./fasttrack.sh cve --unpatched --claude     # backport every unpatched issue with Claude
```

## Using the patches

Each `patches/<series>/` directory is a patch set for one kernel series:

- `base` names the stable commit the set was verified on.
- `series.conf` gives the apply order.

Apply the patches in `series.conf` order on the commit in `base`. Each [release](https://github.com/armbian/cve/releases) also has every series as `armbian-cve-<series>-<tag>.tar.gz`.

## Repository layout

| Path | Contents |
|---|---|
| `patches/<series>/` | Verified fixes for a kernel series: `series.conf`, `base`, numbered `.patch` files and `fasttrack.json` provenance |
| `cve/<CVE>/<series>/` | Reviewed per-incident backports (same layout), included into `patches/` on the next run |
| `fasttrack/` | The Python backport tool (`python3 -m fasttrack.cli`) |
| `scripts/` | Helper scripts, including `build-test.sh` used by CI |
| `tests/` | Unit tests for the fasttrack tool |
| `docs/` | Documentation assets |
| `fasttrack.sh` | Thin wrapper that runs `python3 -m fasttrack.cli` |
| `report.md` | Latest gather-and-verify report, per series |
| `cve-report.md` | Latest per-incident resolution report |
| `unpatched.json`, `cves.json`, `attempts.json` | Machine-readable state consumed by the tool |
| `built-files/` | Sources each Armbian kernel config compiles, made by `scripts/built-files.py`; marks fixes in code no config builds as low priority; `armbian-config-profile.json` sorts the hardening failures of the full configs (`scripts/config-profile.py`) |

## Requirements

- Linux with about 10 GB of free disk space
- Python 3 with [PyYAML](https://pyyaml.org/)
- Kernel build tools (Debian/Ubuntu: `build-essential bc bison flex libelf-dev libssl-dev dwarves`)
- [Claude Code](https://docs.claude.com/en/docs/claude-code) on `PATH`, to make backports

The tool is written in Python 3. `fasttrack.sh` and `scripts/build-test.sh` are Bash. CI workflows are GitHub Actions YAML.

## Sources

| Source | Gives | Role |
|---|---|---|
| `stable-queue.git` | stable maintainers' backports queued for the next point release | preferred; days ahead of the release |
| `stable-queue.git` history | patches stable review dropped from the queue or from staging (`stable_queue_history_days`) | a post of a dropped patch is not taken |
| `vulns.git` | CVE records: mainline fix commits, per-series affected / fixed-in | decides what is a security fix and what is still open |
| `linux.git` `master` + `linux-X.Y.y` | the base to verify on; mainline commits to pick | — |
| kernel.org `releases.json` | latest release per series | warns when the mirror is stale |
| CISA KEV | actively exploited CVEs | urgency (issue in CI) |

`linux.git` is a **full clone of [armbian/linux](https://github.com/armbian/linux)** (about
4 GB). It mirrors linux-stable, with `master` and the `linux-X.Y.y` branches, and its heads
match kernel.org. Full history means every fix commit has its parent, so patches come
straight from git. `shallow: true` is still available; it cuts history at the oldest
series' release tag. Fixes that sit on that cut are then downloaded as patches from
git.kernel.org. A configured series with no stable branch yet
(trunk before its first point release) is skipped with a warning.

## `run`: gather, verify, list

Writes to the repository itself (`out: .`), and CI commits the result:

```
patches/6.18/series.conf                  apply order
patches/6.18/0001-<sha12>-<slug>.patch    upstream patch + X-Fasttrack-* provenance headers
patches/6.18/base                         stable commit the set was verified on
patches/6.18/fasttrack.json               provenance (CVE, source, KEV)
report.md                                 what was included, what was not, and why
unpatched.json                            open security issues: CVE, fix commit, files, prerequisite hints
cves.json                                 status of each CVE per series, for `why`
```

Each candidate gets one verdict:

| Verdict | Meaning |
|---|---|
| `accepted` | applies with no fuzz on the stable head plus all earlier accepted patches |
| `needs-backport` | does not apply unchanged; goes to `unpatched.json` |
| `already-present` | reverse-applies: stable has it even if the CVE record lags |
| `commit-missing` | fix commit not in the mirror yet |
| `backported` | does not apply unchanged; a reviewed backport from `cve/` in the set carries it |
| `superseded` | a `cve/` backport that is not needed: the fix applies unchanged or is in tree |

`run` adapts nothing itself. The patch set holds upstream patches unchanged, then the reviewed backports from `cve/`.

### Low priority: code no Armbian config builds

`built-files/<series>--<config>--<arch>.txt.xz` lists the sources each Armbian kernel config compiles
(vmlinux and modules, Armbian's patches and drivers included). A `needs-backport` fix is marked
`"priority": "low"` in `unpatched.json`, with `priority_reason`, when none of its files is built: no listed
source, no header a listed source includes, and no header Armbian's patches include. It stays open, under its own
heading in `report.md`, and `fasttrack cve --unpatched` takes it last: people who build their own kernels can
enable that code. Review can mark what the file rule cannot see, a fix that also touches built files while the
defect is only in code no config builds: `"priority": "low"` and `priority_reason` in the `attempts.json` entry of
that CVE and series, with `priority_files`, the files that hold the defect. Every CVE of the fix needs the
mark. The mark has no end date, so every run checks it again: it has no effect as soon as a config of that
series builds one of `priority_files`, or when the entry names no files.
A series is marked only when every config the framework builds for it has its list
(`built-files/index.json`, `complete`). The configs are all those that build a kernel of the series, from the
stable tree or from a vendor tree: 6.1 is built only from vendor trees (Rockchip, i.MX). The fixes do not reach
vendor kernels, but their lists say what Armbian builds of that series. `built-files/MAP.md` is the map of all
kernel configs: how many there are, which count, their tree and boards. The script writes it on every run.

Next to each list, `<series>--<config>--<arch>.config.xz` is the full kernel config the list was made with: the
config Armbian's framework prepares, after `olddefconfig` on that tree. The files in `config/kernel/` of
armbian/build are defconfigs and do not say what a default leaves on or off; this one does. `build` in
`index.json` records the kernel version, `ARCH`, `CROSS_COMPILE` and the framework's patching summary of
that build. They are written when a list is made, so they appear as the lists are made again. `MAP.md` links
each full config in the table of the configs that count.

`scripts/built-files.py --work <dir>` keeps the lists in step with armbian/build. Armbian's pre-computed
<https://github.armbian.com/image-info.json> gives the configs of each series. A list is made again only when
its `config/kernel/*.config` changed (sha256 in `index.json`), when the `weekly` branch changed its
`patches/<series>` (stable tree only: the tree is made with `KERNEL_CVE_PATCHES=yes`, and the framework applies
the series only while the stable branch is at the series `base`), or when armbian/build moves a vendor config to
another source or ref (`tree` in `index.json`). For each one, `scripts/built-files.sh` lets
`./compile.sh rewrite-kernel-config` prepare the real tree and lists the sources with `make -n vmlinux modules`
in Armbian's build container. It needs docker and about 20 GB of disk (7 GB of framework caches, the 6 GB build
image, room for one kernel tree); `--dry-run` says what it would make, in seconds and without docker.

`scripts/config-profile.py` checks each full config with
[kernel-hardening-checker](https://github.com/a13xp0p0v/kernel-hardening-checker) (the commit is fixed in
`built-files.yml`) and sorts every failed kernel config check: `arch` when every config of the architecture
fails it, `family` when every config of the family does (config name without `linux-` and the branch, families
of two or more configs), `line` when no other config fails it, `misaligned` otherwise. The first two are the Armbian
profile. `built-files/armbian-config-profile.json` is for armbian/build's kernel security check, which can keep
the profile failures of a PR collapsed and show the rest; `built-files/PROFILE.md` has the counts and the
misaligned options, one decision each, and the configs furthest from the profile, one decision each. With
`--build`, a line or misaligned failure is tagged `written` when its option is set in armbian/build's
`config/kernel/<config>.config` (a maintainer's choice), `not written` when it is not (the kernel's default or a value set by
another option), and `unknown` when armbian/build has no config file for that config. A failure whose option is not in the
full config at all is listed in `not_in_config`; that kernel can still have the option with a dependency off, and when another
config of the same kernel (version in the config header, architecture and source tree) has it, the failure is also in
`dependency_off`. A config that `index.json` knows without its full config here is listed in `unchecked`, and its architecture
and family in `provisional` (all of them while there are failed dumps): an Armbian failure there may be one of a single config.
A config whose architecture the checker does not support (loong64) is listed in `unsupported` and is in no category.
Only changed configs are checked again. The profile step does not hold back the lists: if the checker or the profile fails, the
lists are committed without it, and `config-profile.py --stale` makes the next plan run again for a missing or stale profile.

### Patches retire themselves

Nothing accumulates. `patches/<series>/` is rebuilt from scratch on every run, so a
fix drops out as soon as the stable head carries it, in either of two ways:

- **The CVE record says so:** it lists a fixed-in version at or below the stable head.
- **The stable tree shows it:** the patch reverse-applies on the stable head. This catches fixes
  that shipped while the CVE record still lags.

A series directory with nothing left is deleted. `report.md` records each drop as a
`retired` event.

`fasttrack prune` does the same for incident results under `cve/<ID>/<series>/`. It runs
hourly in CI, and a set is deleted once every patch in it reverse-applies on the stable
head, once the head has every upstream commit of the set (also as its own backport), or
once the head reaches the version that carries the fix.

## `cve`: specific incidents

```
./fasttrack.sh cve CVE-2026-1234 CVE-2026-5678     # by id
./fasttrack.sh cve --commit <sha> --id my-incident  # no CVE record yet: work from the fix commit
./fasttrack.sh cve --unpatched                      # everything the last run left open
     --series 6.18     only this series
     --adapt           also try a 3-way cherry-pick (marked "adapted", for review)
     --package         write a backport work package for what still does not apply
     --claude          work package + run Claude Code on it (implies --adapt)
     --retry           run Claude again where attempts.json already has a result
```

Per series it goes down a ladder and stops at the first rung that works:

1. Not affected, or already fixed at the stable head: nothing to do.
2. Stable-queue backport, applied unchanged.
3. Mainline commit, applied unchanged.
4. A backport the author posted to the stable mailing list, applied unchanged (`stable_list: true`),
   unless stable review dropped it (below).
5. 3-way cherry-pick (`--adapt`).
6. A Claude backport in a work package (`--claude`). With `--unpatched`, only for fixes
   older than `claude_min_age_days` (default 21): stable usually takes newer ones itself.

Results are written to `cve/<ID>/<series>/` (same layout as `patches/`), with a summary in `cve-report.md`.

### Posts that stable review dropped

The list search also finds the stable team's own -rc review mails (`[PATCH 6.18 336/588] ...`), and
an author's post stays on the list after the patch is queued. When review then finds a problem, the
stable team deletes the patch from `queue-X.Y/` ("drop 39 patches based on RC review feedback"),
and the posts are still there. A release instead moves the queue to `releases/X.Y.Z/` in one commit.

`sync` keeps `stable_queue_history_days` (default 180 in `fasttrack.yaml`, 0 turns it off) of
stable-queue history in `data/stable-queue-history`: a partial clone without file contents, about
35 MB. A patch whose last event in `queue-X.Y/` is a deletion that was not a release counts as
dropped. Candidates can also be dropped before they reach the queue: they wait in `staging-X.Y/`
("Fixes for all trees"), and every few days they move into `queue-X.Y/` under the same file name
("merge staging into queue"). A file that leaves `staging-X.Y/` in the commit that adds it to
`queue-X.Y/` was moved; one that leaves staging and does not enter the queue in that commit counts
as dropped, with `staging-X.Y/<name>` as its file. The removal of a copy is not a drop when the same
patch stays under another name. Its file is then read once, for its upstream commit. `cve` skips the posts of that commit
that are older than the drop, and logs it. A post newer than the drop (a fixed version) is still
taken. `fasttrack dropped` lists the `stable-list` patches already in `patches/<series>/` whose
commit was dropped after they were taken, and writes `dropped.json`.

Each result has one outcome: `patched`, `patched-needs-review`, `partial`, `unpatched`, `fixed-in-tree`, `not-affected`, `already-present` or `no-fix-known`. The exit code is 1 while anything is still unpatched.

## Making missing patches with Claude

`work/<ID>/<series>/` contains:

- `tree/`: a worktree at the stable head, with every part of the fix that did apply already committed
- `upstream-<sha12>.patch`: the fix that does not apply
- `BRIEF.md`: the CVE description, the conflicting files, and mainline commits on those files that the series lacks (likely prerequisites). It also gives the rules: smallest change, keep upstream logic, one commit per upstream commit with `commit <sha> upstream.` and a `[ Backport: ... ]` note, compile-check touched files, and write `RESULT.md`.
- Two more lists in `BRIEF.md`, for checks a build does not make:
  - **Prerequisites by behaviour:** the mainline commits the series lacks that change lines using a name the fix starts to use (`git log -G`). Unlike the first list, it does not stop at the 15 oldest commits on the files. For e498eb93f961 (virtio_ring) on 6.12 and 6.1 the first list ends before 03f05c4eeb7b, and the backport without it builds and hangs the guest at boot. This list has it.
  - **Same code elsewhere:** places in the stable tree where the lines the fix removes also stand, beyond the ones the fix changes.
  `RESULT.md` answers both, in `## Prerequisites checked` and `## Same defect elsewhere`.
- `.claude/skills/`: the Linux agent skills (`stable-tag`, `find-fixes`, `find-siblings`, ...), copied from mainline's `agents/skills/` when the mirrored mainline has it, so Claude Code finds them.

You can use it in two ways:

- **Interactive.** `cd work/CVE-…/6.18 && claude`, then ask it to follow BRIEF.md. You stay in the loop.
- **Headless.** `--claude` runs `claude_cmd` from `fasttrack.yaml` (default: `claude -p`, edits allowed, shell limited to git/make/grep/sed/ls/cat). Set `--claude-model` to choose the model.

`attempts.json` on `main` records every Claude run: date, outcome and cost. A CVE that Claude already tried is skipped, so a rerun of `--unpatched` pays only for new issues. Pass `--retry` to run it again.

Either way, the tool then takes Claude's commits and re-verifies the whole series, with no fuzz, on a fresh tree. It marks them `claude-backport` and the outcome `patched-needs-review`. A Claude backport arrives as a PR into `cve/`. A human reviews it there.

Once merged, the next `run` adds it to `patches/<series>/`, after the clean mainline picks. It is verified with the whole set, and it is all-or-nothing per `cve/` directory. `X-Fasttrack-Backport` names its source directory. Backports go in `made` order, oldest first: a later one can need an earlier one. A backport collected again keeps its `made`, so it keeps its place. A backport is left out when:

- the mainline fix now applies unchanged or is in tree. `report.md` counts it as no longer needed, and `prune` deletes it.
- it does not apply or build on top of the set. `report.md` lists it, and the fix shows as open again. Make it again with `--retry`.

## Automation

`.github/workflows/fasttrack.yml` runs on a standard GitHub-hosted runner by default. No special runner or persistent disk is needed.

- **Cache:** `data/` (the shallow `linux.git`, `vulns.git`, `stable-queue.git`) lives in the Actions cache. A fresh cache entry is made each ISO week, and between those every run starts from the last entry and fetches only what is new. Changing `fasttrack.yaml` starts a new cache.
- **Change check, every 15 minutes:** `fasttrack fingerprint` hashes the heads of `vulns.git`, `stable-queue.git` and the stable branches, the KEV and release feeds, and the tool's own files. It takes a few seconds. A full run starts only for a new hash.
- **Full run:** sync, `run`, then `prune`. Changes to `patches/`, `cve/` deletions, `report.md`, `unpatched.json`, `cves.json`, `state.json` and `events.json` go to `main` through a PR that the bot merges itself. A run with nothing new commits nothing. Opens an issue labelled `security` when a pending CVE is actively exploited.
- **Release:** when a full run changes `patches/`, the job tags `patches-YYYYMMDD-HHMM`. The release notes list the fixes per series (`fasttrack release-notes`). Each series is attached as `armbian-cve-<series>-<tag>.tar.gz`.
- **Runners:** repo variable `FASTTRACK_RUNNER` moves the full run to a self-hosted runner label, `BUILDTEST_RUNNER` the build test. Use a fixed runner for the full run, so `data/` stays on disk.
- **Built files:** `.github/workflows/built-files.yml` checks every hour, on a GitHub-hosted runner, whether a config, `image-info.json` or the `weekly` bases changed (`built-files.py --dry-run`). Only then it makes the changed lists on the runner named by repo variable `BUILTFILES_RUNNER` (docker, about 20 GB; keep it fixed so the caches stay) and merges them to `main` through a bot PR. Without the variable the lists are not updated.
- **Status:** <https://actions.armbian.com/?repo=cve> shows all workflows of this repository.
- **Manual dispatch:** takes CVE ids, or `unpatched`, plus an optional fix commit and a Claude toggle. Results go to `cve/` on a branch, with a PR into `main` for review. Claude in CI needs the `ANTHROPIC_API_KEY` secret.

## Build test

With `build_check: x86` in `fasttrack.yaml`, `run` and `cve` build the `.c` files each patch changes, with `allmodconfig`. A file that does not build even without the patch is not counted. A patch that applies but does not build is `needs-backport`, and its compiler errors go into BRIEF.md. A Claude backport that does not build is rejected. Its errors go to `build-errors.log` in the work package, and the next BRIEF.md shows them. Pass `--no-build` to skip the check.

`scripts/build-test.sh <arm64|arm|riscv|x86> [series dir ...]` applies each series on its stable base. It builds the changed `.c` files with `allmodconfig` and reports errors and new warnings. The `build-test` workflow runs it for each architecture on PRs and merges that change `cve/` or `patches/`. Logs are in the job artifacts.

## Tests

```
python3 -m unittest discover -s tests
```

The tests build a synthetic kernel history covering every verdict and outcome, including a 3-way adapt and a work package completed by a stand-in for `claude`.

## Limits

- **"Applies" is not "correct".** Verification proves textual application on the stable head. Compile and boot testing belong to the consumer. Claude is asked to compile-check, and reports what it could not verify.
- **Prerequisite hints are heuristic.** They list mainline commits on the same files whose subject is not in stable, and the ones among them that change lines using a name the fix relies on.
- **Claude backports need human review.** Read `RESULT.md` and the `[ Backport: ]` notes before shipping one.
- **`series:` is explicit.** Update it when trunk moves on.
