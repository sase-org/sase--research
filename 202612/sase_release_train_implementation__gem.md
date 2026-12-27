# Implementing the `sase` Release Train: Critique, Architecture Options, and Recommended Design

Research report · 2026-12-27 · bead `sase-264` · independent researcher `gem`

> **Task brief (`sase.md#^release-train`):** Implement the `sase` release train using
> pragmatic best practices, attach proof that the next `sase` release (`v0.20.0`)
> actually published to PyPI, build on the context from `pr_only_mode_go_no_go`, and
> keep `nightly_release_agent` in mind as likely follow-up work.

---

## Executive Summary

- **Is this a good idea? Yes — unconditionally, and it is strictly the right first move
  before PR-only / merge-queue mode.** A merge queue solves broken commits reaching
  `master`; it does *not* stop fast-moving pushes from invalidating a 90-minute release
  PR. Decoupling releases from `master`'s tip is prerequisite #1.
- **The uncomfortable baseline:** `sase` *already built* a **33,803-LOC** release train
  and steward in October 2026 (`sase-1n6`: 15,985 LOC of workflows/Python/Rust + 17,818
  LOC of tests — **7.6× larger** than `bob-cli`'s 4,469-LOC train), yet has shipped
  **zero PyPI releases in 63 days** (`v0.18.1` on 2026-10-25 was the last; `v0.19.0` was
  permanently burned on Nov 12; PR #327 for `0.20.0` has been open 45 days and burned
  180+ agent turns before `sase-1zz` was canceled today).
- **Root cause:** `sase` split one linear transaction into **five asynchronous hops
  across three workflows and a mutable `release-please` PR on a fast-moving `master`**,
  tagged *before* qualifying, and built a 9,000-LOC reconciler (`release-steward`) to
  babysit it over GitHub Actions crons that lag 4–7.5 hours.
- **Why I would NOT build a persistent `release` branch with `release-please` (the main
  departure from `dev_branch_or_release_branch` and `nightly_release_agent`):** Keeping
  `release-please` + `release-steward` on a `release` branch retains tag-before-qualify
  (version burning), double qualification (~180–200 min), the 5-hop async cron dance,
  9,000+ LOC of steward maintenance, a bounded-window GraphQL merge-walk hazard in
  `release-please`, and extra branch/bot-identity machinery.
- **Recommended solution:** Build a **single-workflow, PR-less, tag-after-qualify daily
  release train inside `.github/workflows/release.yml`** that combines:
  1. **`bob-cli`'s proven outer control plane:** one serialized workflow on `master`,
     fail-closed daily guard (`RELEASES_PAUSED=false`), pinned green commit `S` (no
     holds), and merge-back integration (`integrate_bump.py`) that fast-forwards or
     cleanly merges bump commit `B` into `master` and tags **only `B`**.
  2. **`sase`'s proven inner exact-candidate engine:** keep `tools/release_candidate`,
     `tools/exercise_release`, `tools/_release_core.py`, `tools/ratchet_core_pin`,
     `tools/check_family_install`, reusable `ci.yml` (`core-source: published`),
     `.github/workflows/release.yml`, and `environment: pypi` (zero PyPI Trusted
     Publisher or GitHub Environment changes required!).
  3. **A local git-bundle sealing step (`candidate-bump.bundle`) + stdlib Python
     `tools/release_bump`:** build, seal, qualify, and exercise commit `B` *before*
     pushing any commit, tag, or GitHub release — cutting CI time in half (~90–100 min)
     and making burned version tags impossible during qualification or exercise.
  4. **Clean separation from follow-up `nightly_release_agent`:** the deterministic
     workflow ships happy nights with zero LLM tokens; the nightly agent becomes a
     focused repair/recovery owner that fixes `master`, kicks stuck `sase-core` Mac
     runners, dispatches `release.yml -f sha=<fixed_sha>`, and checks plugins — never
     tagging or publishing directly.
- **Immediate path to `v0.20.0` proof on PyPI:** Commit `6e73fa58e3` (35 commits behind
  `master` HEAD `c77b5e9e25`) is **already ready right now** — green Master Gate, green
  Full CI (`52026543192`), and its `sase-core` pin (`5e4d03fbe0`) is already published
  in `sase-core-rs==0.47.3` and `0.47.4` on PyPI. Land the single-pass train, run one
  `dry-run`, ship `v0.20.0` supervised with the 5-point PyPI proof bundle, arm the daily
  schedule, and retire the 25,000+ LOC of legacy `release-steward` / `release-please`
  machinery in a non-blocking Phase 3 cleanup.

---

## 1. Forensic Post-Mortem: Why `sase`'s Existing 33,803-LOC Release Train Shipped Nothing

Before designing a new train, we have to be honest about what already exists in `sase`.
Epic `sase-1n6` (Oct 2026) already implemented an "exact-candidate release train and
steward" (`docs/contribute/release-train.md`). Measured at `c77b5e9e25` on 2026-12-27:

| Subsystem | `sase` (existing E2 train) | `bob-cli` (daily train) |
| --- | ---: | ---: |
| Workflows (`.github/workflows/release*.yml`, `publish.yml`) | 1,690 LOC (3 files) | 310 LOC (1 file) |
| Python release tools (`tools/*release*`, `ratchet_core_pin`, `exercise_release`) | 11,363 LOC (13 files) | 2,075 LOC (7 files) |
| Rust policy crate (`sase_core::release_steward`) | 2,932 LOC (9 files) | 0 LOC |
| **Total production release code** | **15,985 LOC** | **2,385 LOC** |
| Release test suite | 17,818 LOC | 2,084 LOC |
| **Total release footprint** | **33,803 LOC** | **4,469 LOC** |
| **Live registry releases shipped by this system** | **0 (63 days since cutover)** | **10+ (`v0.1.0`–`v0.10.0`)** |

Meanwhile, `sase-core` published **14 versions of `sase-core-rs` to PyPI in the last 14
days** (`v0.46.5` through `v0.47.4`), proving that PyPI Trusted Publishing, multi-OS
builds, and `sase-org` runners are not what kept `sase` stuck at `v0.18.1` (1,434
commits ago).

Five structural defects in `sase`'s outer orchestration caused the 63-day drought:

1. **A mutable `release-please` PR on a 30-minute push stream cannot converge.** Over the
   last 14 days (Dec 13–27), `sase` landed **439 commits on `master`** (~31.4/day;
   median inter-commit gap **30.0 min**, p75 **53.2 min**, p90 **86.4 min**). Only
   **9.6%** of inter-commit gaps (42/438) reached 90 minutes, and only **6.6%** (29/438)
   reached 110 minutes. Because `release-please` targets `master`, every push makes PR
   #327 stale. Even 1.5 hours before this research ran (`release-steward.yml` run
   `52171209595`, 2026-12-27 21:08 UTC), the steward reported
   `"stale or retargeted release PR"` and dispatched `publish.yml` to force-push PR
   #327 — and four minutes later, two new commits (`39396f2501`, `c77b5e9e25`) landed on
   `master`, restarting the cycle immediately.
2. **Tag-before-qualify burns version numbers on trivial bugs.** In `sase`'s current
   topology, merging the `release-please` PR creates tag `vX.Y.Z` and a draft release
   *before* `release.yml mode=release` runs `stash`, `qualify`, and `exercise`. On
   2026-11-12, `v0.19.0` run `43224322324` failed in `stash` (`job 131204532836`) with
   `Post ".../assets?name=dist": read candidate/dist: is a directory` — a one-line glob
   bug (`candidate/*`). Because GitHub executes tag-dispatched workflows from the tag's
   frozen `.github/workflows/release.yml`, fixing the bug on `master` could not save
   `v0.19.0`; the version had to be permanently `[ABANDONED]`.
3. **Double qualification (~180–200 min) is self-inflicted.** PR #327 skips `lint`,
   `test`, and `build-core` on `pull_request` events (`prepare`, `Conventional PR
   title`, and `release-core-floor-smoke` are its only checks). To avoid burning another
   tag, humans and agents tried to rehearse PR #327 with `release.yml mode=rehearse`
   (~90 min), merge PR #327, and then run `release.yml mode=release` at the tag (~90–100
   min) — running the entire Python 3.12/3.13/3.14 matrix plus 4 OS×artifact exercise
   legs twice. (Notably, rehearsal `50231485257` on Dec 18 passed *all* blocking
   qualification, exercise, and verify-only publish clauses; only advisory `visual-test`
   failed.)
4. **Five async hops over 4–7.5-hour delayed GitHub crons + an unset switch.** One
   release currently requires five asynchronous handoffs (`release-steward` ->
   `publish.yml` refresh -> PR merge -> `publish.yml` tag/draft -> `release.yml`
   dispatch). Measured on `sase-org`, GitHub Actions schedules lag heavily: `*/15`
   steward ticks actually run every ~4–6 hours, `*/2h` Full CI runs every ~5–7 hours,
   and `sase-core`'s daily `41 7 * * *` cut started at `14:25–15:07 UTC` over the last
   three days (6.5–7.5h lag). Worse, `gh variable list -R sase-org/sase` is empty:
   `RELEASE_STEWARD_MERGE_ENABLED` was never even set, so the steward suppressed every
   merge and every core cut.
5. **Coupling to `master` HEAD's `sase-core-revision.txt` creates constant `CORE_LAG`.**
   `sase-core-revision.txt` changed **72 times in the last 30 days** (~2.4/day). At
   `master` HEAD (`c77b5e9e25`), `sase-core-revision.txt` (`37a8d4d9db`) is 1 commit
   ahead of PyPI `sase-core-rs==0.47.4`, causing `publish.yml`'s `sync-release-metadata`
   job to fail with `CORE_LAG` (exit 3) on **5 of its last 8 runs** (`52140766200`,
   `52114310230`, `52064605970`, etc.). Meanwhile, 35 commits earlier, `6e73fa58e3` is
   already green on Master Gate and Full CI and its pin (`5e4d03fbe0`) is already
   contained in PyPI `sase-core-rs==0.47.3` and `0.47.4`.

---

## 2. Critique of the Plan & Justified Requirement Adjustments

### Is implementing the `sase` release train a good idea?

**Yes.** As `pr_only_mode_go_no_go` (`sase-25w`) showed, PR-only / merge-queue mode is
the wrong first fix for releases because it tackles a different problem (broken commits
reaching `master`) and introduces the hardest SASE migration ("agent finished" stops
meaning "on `master`" across 55% epic-phase commits and 14% multi-repo agents). A
pinned-SHA release train fixes the 63-day release blockage immediately, with zero
disruption to agent workflows, epics, or clones.

### What should change in the requirements and prior proposals?

Both the Bob task brief and the two companion Dec 27 reports (`dev_branch_or_release_branch`
and `nightly_release_agent`) deserve pragmatic adjustments. I recommend calling out six
explicit scope adjustments up front:

| # | Original assumption / requirement | Justified adjustment | Why |
| --- | --- | --- | --- |
| 1 | Ship `master` HEAD (or wait for a quiet window / fresh `sase-core` cut) | **Auto-select the newest green commit `S` on `master` whose `sase-core` pin is *already* complete on PyPI** (with `workflow_dispatch` `sha` override) | Eliminates agent holds AND eliminates unnecessary `sase-core` cuts (open issue #338 warns `sase-core-rs` is below PyPI 10 GiB headroom runway at ~134 MB/release). `6e73fa58e3` is shippable *today* with zero core wait. |
| 2 | Add a persistent `release` branch + `release-please` PR (`dev_branch_or_release_branch`, `nightly_release_agent`) | **Drop `release-please` PRs and persistent `release` branch; run one serialized PR-less workflow on `master` that qualifies *before* bumping/tagging** | Eliminates tag-before-qualify version burning, cuts CI time in half (1 qualification pass, ~90–100 min vs ~180–200 min), avoids `release-please` GraphQL merge-walk risks, and retires 9,000+ LOC of steward orchestration. |
| 3 | "Copy `bob-cli`'s release train" | **Hybrid reuse: borrow `bob-cli`'s control plane (`guard` + `integrate_bump`), KEEP `sase`'s exact-candidate engine** | `sase` needs PyO3 wheel pinning, `uv.lock`, `release_announce.html`, 4-leg exercise + N-1 upgrade, and digest-checked PyPI resume — all already built and tested in `tools/release_candidate`, `tools/exercise_release`, `tools/_release_core.py`, `tools/ratchet_core_pin`, and `tools/check_family_install`. |
| 4 | "Attach evidence of the next `sase` release (`v0.20.0`?) to PyPI" | **Confirm version is `0.20.0` and require a 5-point proof bundle** | `v0.19.0..6e73fa58e3` has 959 commits including breaking commit `c36f70375d` (`feat(bead)!:`), so `sase`'s pre-1.0 rule unambiguously bumps `0.19.0 -> 0.20.0`. `release.yml` has *never* published to live PyPI, so proof must cover tag identity, green run, PyPI JSON digests, clean Linux+macOS install, and green merge-back `Master Gate`. |
| 5 | Single monolithic rewrite vs piling on a 4th workflow | **Two-stage rollout: disable old crons + ship `v0.20.0` first; delete 25k+ LOC of legacy steward/PR code in a non-blocking cleanup phase** | Ships `v0.20.0` quickly without blocking on rewriting 17,818 lines of legacy tests, while guaranteeing the old `publish.yml` and `release-steward.yml` crons cannot collide with the new train. |
| 6 | Keep `nightly_release_agent` in mind as follow-up work | **Design a clean deterministic-train / agentic-repair boundary now** | On healthy nights, GitHub Actions ships deterministically with zero LLM tokens. On unhealthy nights, the future `nightly_release_agent` repairs `master`, restarts stuck `sase-core` Mac jobs, dispatches `release.yml -f sha=<fixed_sha>`, checks plugins, and sends one morning report — respecting `decisions:host-owned-completion`. |

---

## 3. Architectural Options Compared

| Dimension | Option A: Fix current `release-please` + `release-steward` on `master` | Option B: Persistent `release` branch + `release-please` + steward (`sase-25y`/`261`) | **Option C (Recommended): PR-less, Tag-After-Qualify Single Train in `release.yml`** | Option D: Nightly agent replaces the deterministic train |
| --- | --- | --- | --- | --- |
| Ships while `master` moves (no agent holds)? | **No** (30m push gap breaks 90m window) | Yes | **Yes** (pins `S`, merges bump `B` back) | Only if paired with B or C |
| Eliminates burned version tags on qualify/exercise bugs? | **No** (tags on PR merge before `release.yml`) | **No** (still tags on PR merge before `release.yml`) | **Yes** (builds, qualifies & exercises locally *before* pushing/tagging) | Depends on workflow |
| CI wall time per release | ~180–200 min (rehearse + tag run) | ~180–200 min (rehearse + tag run) | **~90–100 min (single pass)** | Same as underlying workflow |
| Async hops & cron lag sensitivity | 5 hops across 3 workflows (4–7.5h lag each) | 5 hops across 3 workflows + branch fast-forward | **1 serialized workflow run** | Multi-turn agent waits |
| Code footprint to maintain | ~33,800 LOC | ~34,500+ LOC (must adapt Rust steward + facts + `ci.yml` + branch scripts) | **~8,500–10,000 LOC** (after retiring ~25k LOC of steward/watch/PR glue) | High + LLM token spend every night |
| Changelog accuracy across merge-back | N/A | **Risk:** `release-please` walks bounded GraphQL history (250–500 commits) and breaks on divergent release-only reverts | **Exact:** `git rev-list <last_tag>..S` DAG difference includes raced commits *once* regardless of timestamps | Same as bumper |
| PyPI Trusted Publisher / `pypi` env changes needed | None | Needs `v*` tag (kept), plus new `release` branch ruleset & bot App identity | **None** (`release.yml` + `environment: pypi` already allows `master` and `v*`!) | Same as workflow |
| Compatibility with `nightly_release_agent` | Poor (180+ turns failed) | Requires host commands to cut/fast-forward `release` + cherry-pick fixes | **Excellent:** agent fixes `master` and calls `gh workflow run release.yml -f sha=<sha>` | Agent self-approves releases (violates `decisions:host-owned-completion`) |
| Compatibility with future PR-only / merge-queue mode | Fails | Moderate | **Clean:** swap `integrate_bump.py` push for a single bump-back PR or GitHub App bypass | Same as C |

### Why Option B (`release` branch + `release-please`) loses to Option C

Option B looked attractive in `dev_branch_or_release_branch` because it required no
changes to `master` clones and kept `release-please`. Looking closely at `sase`'s live
workflows exposes four hidden costs that make Option B the wrong choice:

1. **It keeps the exact bug that burned `v0.19.0`.** Merging a `release-please` PR into
   `release` still cuts the tag *before* `release.yml mode=release` runs. To avoid
   burning versions, you still have to run a full 90-minute `mode=rehearse` first and a
   second 90–100-minute `mode=release` afterward.
2. **It keeps 9,000+ LOC of distributed steward machinery.** Someone still has to adapt
   `sase_core::release_steward` (2,932 LOC Rust), `tools/_release_watch*` (5,570 LOC
   Python), `ci.yml` (`release-please--branches--master` hardcoding), and `publish.yml`
   to track a second branch — plus build new host-owned commands (`decisions:host-owned-completion`)
   so agents can cut `release`, cherry-pick fixes, and merge bumps back.
3. **`release-please` + merge-back + release-only reverts is a trap.** As `bob-cli`
   verified in `decisions:release-bumps-merge-back`, merge-back works cleanly when the
   changelog tool computes the exact git DAG set difference `Anc(S2) \ Anc(B1)`.
   `release-please` instead queries GitHub's GraphQL history window (stopping at
   `last-release-sha`, capped at a few hundred commits — note `v0.19.0..6e73fa58e3` is
   already **959 commits**!) and assumes linear PR history on `target-branch`. Adding
   release-only revert commits on `release` (as `nightly_release_agent` floated) would
   also prevent `release` from fast-forwarding to `master` on the next day, forcing
   force-resets that conflict with protecting `release`.
4. **A single PR-less train does NOT sacrifice the ability to hotfix an older SHA.** If
   a future `nightly_release_agent` ever needs to ship a fix on top of an older green
   commit without waiting for `master` to recover, `release.yml` can simply accept an
   optional `ref` / `sha` input (e.g., an ephemeral `release/fix-...` branch cut from
   `S` only on that rare night) — giving you the escape hatch *only when needed*, with
   zero permanent second branch to babysit.

### Version & Changelog Bumper Choice inside Option C

`bob-cli` uses `release-plz update` (Rust-only). For Python `sase`, there are two
credible local, PR-less bumpers:

| Choice | Pros | Cons | Verdict |
| --- | --- | --- | --- |
| **C1: Small stdlib Python `tools/release_bump` (~250–300 LOC)** | Zero external binaries; exact `git rev-list <last_tag>..S` DAG walk; natively implements `sase`'s pre-1.0 semver rule (`feat!:`/`BREAKING CHANGE:` -> minor; `feat:`/`fix:` -> patch) AND burned-tag floor (`max(last_tag, highest_pypi_version)`); emits exact `tools/validate_changelog` Markdown headings (and trivial `repair:` section later); updates `pyproject.toml`, `src/sase/__init__.py`, `.release-please-manifest.json` (until retired), `CHANGELOG.md`, `uv.lock` (via `tools/ratchet_core_pin`), and `release_announce.html` (via `tools/render_applicability`) in one atomic tool; 100% unit-testable offline. | We own ~250 LOC of Conventional Commit parser/formatter (small, well-scoped, stable spec). | **Recommended** |
| **C2: `git-cliff` + thin Python wrapper (~150 LOC)** | Fast static Rust binary (`taiki-e/install-action`), uses `git2::Revwalk` DAG diff, configurable Tera changelog template. | Still needs a Python wrapper to edit `pyproject.toml`, `src/sase/__init__.py`, `uv.lock`, `release_announce.html`, enforce burned-tag skipping (`v0.19.0`), and verify `tools/validate_changelog` + custom pre-1.0 bump rules (`breaking_always_bump_minor`, `features_always_bump_patch`). Saves ~100 LOC while adding an external binary pin and template layer. | Viable runner-up |

**Recommendation: C1 (`tools/release_bump`, stdlib Python).** `sase`'s changelog format
(`tools/validate_changelog`) and version rules (`release-please-config.json`) are tiny,
explicit, and already pinned by contract tests. Owning 250 lines of stdlib Python gives
total determinism, zero external version pins, and direct support for burned tags and
future `repair:` changelog sections.

---

## 4. Recommended Architecture & Deep Technical Verification

### Pipeline Overview

```mermaid
---
title: "How does the proposed sase release train ship safely while master moves?"
accTitle: "Proposed sase release train pipeline"
accDescr: "One serialized workflow picks a green master commit with a published sase-core-rs wheel, builds and qualifies locally before touching git refs, merges the bump commit back into master, tags only the bump commit, publishes to PyPI, and confirms."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 24
    wrappingWidth: 260
---
flowchart TD
  PLAN["`**1. Guard and pick commit S**<br/>Armed, once per day, blocking CI + core on PyPI`"]
  BUILD["`**2. Local bump and seal**<br/>Build wheel, sdist, manifest, and git bundle B`"]
  GATE{{"`**Qualify and exercise pass?**`"}}
  STOP["`**Fail closed with no tag**<br/>Zero burned versions; repair on master`"]
  MERGE["`**3. Merge-back B into master**<br/>Fast-forward or clean merge; tag vX.Y.Z on B`"]
  PUB["`**4. Publish and confirm PyPI**<br/>Trusted Publisher upload, Linux/macOS install, un-draft`"]
  AGENT["`**Optional nightly agent**<br/>Fixes master or dispatches explicit sha`"]
  PLAN -->|"pinned S + core"| BUILD
  BUILD -->|"qualify-ci and exercise"| GATE
  GATE -->|"no (red or flake)"| STOP
  GATE ==>|"yes (all blocking green)"| MERGE
  MERGE -->|"draft + stashed bytes"| PUB
  STOP -.->|"next night or issue"| AGENT
  AGENT -.->|"workflow_dispatch sha"| PLAN
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class PLAN,BUILD,MERGE focus
  class GATE,STOP decision
  class PUB,AGENT outcome
  class AGENT proposed
```

*Caption: One serialized `.github/workflows/release.yml` workflow builds, qualifies, and
exercises a pinned green commit locally before merging bump commit `B` back into
`master`, tagging only `B`, and publishing those exact sealed bytes to PyPI.*

### Four Critical Technical Mechanisms (Verified Against Live Code & GitHub API)

#### 4.1 Candidate Selection & Daily Guard (`tools/release_guard`)

Modeled directly on `bob-cli/tools/release/train_guard.py`, adapted for `sase`'s
two-speed CI (`decisions:ci-two-speed-split`) and Rust core pin
(`decisions:rust-core-required`):

1. **Armed gate (fail-closed):** Scheduled runs proceed only when repository variable
   `RELEASES_PAUSED` is the literal string `"false"`. Unset or any other value skips
   cleanly (identical to `bob-cli`). Manual `workflow_dispatch` accepts `dry_run=true`
   even while paused, and accepts `override_reason` to bypass the once-per-day ceiling.
2. **Daily ceiling (live PyPI source of truth):** Query `https://pypi.org/pypi/sase/json`,
   take the maximum `upload_time_iso_8601` across all versions (including yanked, so
   yanking never resets the guard), convert to `America/New_York` calendar date, and
   skip if a release already published today (unless `override_reason` is non-empty). Any
   PyPI lookup error fails closed (`exit 1`).
3. **Candidate SHA selection (`S`):**
   - If `inputs.sha` is provided via `workflow_dispatch`: validate `S` is on `master`
     (or an allowed explicit ref), strictly after the newest `v*` tag, and verify its
     `sase-core-revision.txt` is contained in a complete published `sase-core-rs` via
     `tools/_release_core.py ensure_core`. (Allows the future `nightly_release_agent` to
     land a fix on `master` and immediately ship that exact SHA without waiting for the
     next 2-hour scheduled Full CI!)
   - On scheduled runs (no explicit `sha`): inspect recent `full.yml` runs on `master`
     (newest first, strictly descending from the newest `v*` tag). Pick the **newest
     commit `S`** that satisfies all four conditions:
     1. All **blocking** Full CI jobs from `.github/release-qualification.json` (`lint`,
        `test (3.12)`, `test (3.13)`, `test (3.14)`) concluded `success` — **do NOT
        check `conclusion == "success"` on the overall workflow**, because 5 of the 14
        blocking-green Full CI runs since Dec 18 (36%) failed overall *only* due to
        advisory `visual-test`!
     2. `Master Gate` on `S` concluded `success` (or no completed red Master Gate on `S`).
     3. `tools/_release_core.py ensure_core` returns `Pinned(core_version)` for `S`'s
        `sase-core-revision.txt` (complete 5-file PyPI release whose `v<core>` tag
        contains the pin).
     4. `git rev-list <last_v_tag>..S` contains at least one release-worthy Conventional
        Commit (`feat`, `fix`, `perf`, or breaking change).
   - **Empirical check (Dec 18–27):** Across the 10 days since CI recovered on Dec 18,
     **14 of 41 Full CI runs** passed all blocking jobs across **6 of 10 days** (`Dec
     18, 19, 21, 23, 24, 26`), and `6e73fa58e3` (Dec 26 23:42 UTC) passes all four
     conditions *right now* (`sase-core-rs==0.47.4` contains its pin `5e4d03fbe0`).

#### 4.2 The Local Git-Bundle Sealing Trick (Zero Tag Burning + Byte-Identical `resume`)

A subtle tension in tag-after-qualify is preserving `sase`'s cryptographic manifest
identity (`candidate-manifest.json` seals `sha`, `tree`, `tag`, `dists` SHA-256) and
`mode=resume` at `v*` tags. The `candidate-bump.bundle` pattern resolves this cleanly:

1. **`build` job (on `ubuntu-latest`, `permissions: contents: read`):**
   - Checks out `S` (full history, detached HEAD).
   - Runs `tools/release_bump --source-sha S --core-version <core_version>`:
     - Computes next version `V` from `git rev-list <last_v_tag>..S` (respecting `sase`'s
       pre-1.0 rule and ensuring `V` is strictly greater than every existing `v*` tag and
       every PyPI version — so burned `v0.19.0` is never reused and `0.20.0` is chosen).
     - Updates `pyproject.toml` (`version` + exact `sase-core-rs==<core_version>`),
       `src/sase/__init__.py` (`__version__`), `.release-please-manifest.json` (until
       Phase 3 cleanup), `CHANGELOG.md`, `uv.lock` (via `tools/ratchet_core_pin
       --allow-transitive-lock-refresh` + `uv lock`), and
       `docs/overrides/generated/release_announce.html` (via `tools/render_applicability`).
     - Self-checks `tools/validate_changelog`, `tools/render_applicability --check`, and
       `tools/ratchet_core_pin --check`.
   - Commits the metadata diff locally on top of `S` as detached commit `B`
     (`chore(release): v<V>`). Nothing is pushed to GitHub.
   - Exports `git bundle create candidate-bump.bundle S..B` (a tiny ~50 KB file carrying
     exact commit `B`, including its exact final 40-hex `sha(B)` and `tree(B)`!).
   - Builds wheel + sdist ONCE (`uv build`, `twine check dist/*`). Verified from
     `pyproject.toml` (`hatchling` + `hatch-fancy-pypi-readme`) and
     `src/sase/version/_host.py`: **neither wheel nor sdist embeds a git commit SHA** —
     packaged bytes depend strictly on the tree `tree(B)`.
   - Runs `tools/release_candidate core-files`, `core-suffixes`, `containment`, `seal`
     (sealing `sha = sha(B)`, `source_sha = S`, `tree = tree(B)`, `tag = refs/tags/v<V>`,
     exact dists + SHA-256), and `verify`. Uploads `candidate-build` artifact containing
     `dist/`, `candidate-manifest.json`, `core-files.json`, and `candidate-bump.bundle`.
2. **`qualify-ci` + `exercise-legs` (run in parallel):**
   - `qualify-ci` calls reusable `./.github/workflows/ci.yml` at `ref: S` with
     `core-source: published` and `core-version: <core_version>`. Verified in
     `.github/actions/setup-sase/action.yml`: `SASE_CORE_WHEEL` already overrides `S`'s
     older `pyproject.toml` core pin with the downloaded published wheel and verifies
     `importlib.metadata.version("sase-core-rs") == expected`.
   - `exercise-legs` (2×2 matrix: `ubuntu-latest`/`macos-latest` × `wheel`/`sdist`)
     downloads `candidate-build`, verifies SHA-256 against `candidate-manifest.json`,
     installs the exact `0.20.0` wheel/sdist with `sase-core-rs==<core_version>` from
     public PyPI, runs fakey agent launch + screenshot + `sase core health` + N-1 PyPI
     upgrade (`0.18.1 -> 0.20.0`).
   - `qualify` and `exercise` jobs write their observation JSONs as workflow artifacts.
   - **If either fails:** the workflow stops here. **Zero commits pushed, zero tags
     created, zero draft releases opened, zero versions burned.** On `dry_run=true`, we
     also run `tools/release_integrate --dry-run` to preview whether `B` would
     fast-forward, merge cleanly, or conflict — then stop without pushing.
3. **`integrate-and-tag` job (ONLY when `qualify == pass` AND `exercise == pass` AND
   `mode == train`):**
   - Downloads `candidate-build`, `qualification` observation, and `exercise` observation.
   - Runs `tools/release_candidate evaluate` (same promotion predicate — refuses if any
     clause is red).
   - Unbundles commit `B` from `candidate-bump.bundle`, asserts `git rev-parse B ==
     manifest.sha`, `git rev-parse B^{tree} == manifest.tree`, `git rev-parse B^ == S`,
     and `git diff --name-only S..B` touches only the 6 allowed release metadata files.
   - Runs `tools/release_integrate` (ported `bob-cli/tools/release/integrate_bump.py`):
     - Fetches `origin/master`. Fails closed if `S` is not an ancestor of `origin/master`.
     - If `origin/master == S`: pushes `B` fast-forward.
     - Otherwise: merges `B` into `origin/master` in a scratch worktree (`git merge
       --no-ff`, parent 1 = moved `master`, parent 2 = `B`, subject `chore(release):
       merge v<V> into master`), pushes `M` (up to 5 retry loops if `master` moves
       mid-push). **Fails closed on any merge conflict before creating any tag or draft
       release.**
   - Detaches back to `B`, pushes annotated/lightweight tag `v<V>` pointing **strictly
     to `B`** (never `M`), creates the draft GitHub Release `v<V>` with changelog notes
     for `v<V>`, and uploads `candidate-manifest.json`, `core-files.json`, the exact
     wheel/sdist, and the passing `qualification` + `exercise` observation assets to the
     draft release.
4. **`publish` -> `confirm-install` -> `confirm` (reused almost verbatim from existing
   `release.yml`!):**
   - `publish` runs in `environment: pypi` (already allows `master` and `v*`!) with
     `id-token: write`, re-verifies digests against `candidate-manifest.json`, runs
     `tools/release_candidate publish-plan`, uploads missing files via
     `pypa/gh-action-pypi-publish@release/v1` (`skip-existing: false`, attestations on),
     and attaches the `publication` observation to the draft release.
   - `confirm-install` (Linux + macOS) runs `uv tool install --python 3.12 --refresh
     "sase==<V>"` from public PyPI and proves `sase version -j` reports `<core_version>`
     and `sase core health --json` passes.
   - `confirm` polls PyPI JSON (bounded wait for CDN lag) until SHA-256 of both files
     match `candidate-manifest.json`, runs `tools/check_family_install --mode exact
     --expect sase==<V>`, un-drafts `gh release edit v<V> --draft=false --latest`, and
     attaches the `confirmation` observation.
   - **Interrupted upload recovery stays intact:** Because `integrate-and-tag` stashes
     the sealed bytes, manifest, and passing observations on the draft release *before*
     `publish`, dispatching `release.yml --ref v<V> -f mode=resume` re-enters directly
     at `publish` -> `confirm-install` -> `confirm` with exact SHA/tree/digest matching.

#### 4.3 Merge-Back Conflict Analysis (Measured Over 30 Days)

A common concern about merge-back on `sase` is merge conflicts in `pyproject.toml` or
`uv.lock`. Measuring actual `master` edits from `2026-11-27` to `2026-12-27`:

| Release-touched file | Commits touching file on `master` (30d) | Lines touched on `master` | Lines touched by bump `B` | Conflict risk |
| --- | ---: | --- | --- | --- |
| `uv.lock` | **0** | none | `sase` + `sase-core-rs` entries | **Near zero** |
| `CHANGELOG.md` | **0** | none | prepend at top | **Zero** |
| `src/sase/__init__.py` | **0** | none | line 3 (`__version__`) | **Zero** |
| `.release-please-manifest.json` | **0** | none | line 2 | **Zero** |
| `docs/overrides/generated/release_announce.html` | **1** | release banner | release banner | **Near zero** |
| `pyproject.toml` | **8** | lines 143–220 (`[project.scripts]`), line 369 (`[tool.pytest]`) | line 7 (`version`), line 45 (`sase-core-rs`) | **Near zero** (disjoint hunks merge cleanly via 3-way git merge) |

Because `integrate_bump.py` fails closed before tagging if a rare dependency edit *does*
conflict on `pyproject.toml` or `uv.lock`, worst case is skipping that day cleanly with
zero burned versions and letting the next run pick a post-edit commit `S`.

#### 4.4 Schedule Timing, GitHub Cron Lag, Auth & Governance

- **Schedule timing:** `sase-core`'s daily `41 7 * * *` UTC cut actually runs around
  `14:25–15:07 UTC` due to GitHub Actions' 6.5–7.5h cron lag, landing `sase-core-rs` on
  PyPI around **`16:15–17:01 UTC`**. Scheduling `sase`'s train at **`17 20 * * *` UTC**
  with a retry slot at **`47 23 * * *` UTC** puts actual execution around **02:00–07:00
  UTC (9:00 PM – 2:00 AM EST)** — safely *after* `sase-core`'s daily PyPI landing and
  just *before* a 2 AM EST `nightly_release_agent`!
- **Zero PyPI or Environment dashboard changes:**
  - PyPI Trusted Publisher is already registered to `.github/workflows/release.yml` +
    `environment: pypi` (verified in `sase-1n6.9`).
  - `gh api repos/sase-org/sase/environments/pypi/deployment-branch-policies` confirms
    `pypi` already allows both `master` (branch) and `v*` (tag).
- **Rulesets:**
  - Existing ruleset `25322769` (`master-integrity`) blocks only branch deletion and
    non-fast-forward pushes on `master`; fast-forward and merge commits are permitted.
  - **Add one new tag-protection ruleset for `v*` tags** (matching `bob-cli` ruleset
    `25521282`, blocking deletion and force-update of version tags).
- **Push credential nuance (`SASE_RELEASE_TOKEN` vs `GITHUB_TOKEN`):**
  - GitHub suppresses downstream `on: push` workflows (`Master Gate`, `Deploy Docs`)
    for pushes made with `GITHUB_TOKEN`.
  - Pushing `B`/`M` with `SASE_RELEASE_TOKEN` (already configured in `sase-org/sase`)
    immediately triggers `Master Gate` (giving automated proof item #5) and
    `docs-deploy.yml` (immediately updating `sase.sh`'s `Latest release: v0.20.0`
    banner). Alternatively, using `GITHUB_TOKEN` eliminates PAT reliance (as in
    `bob-cli`), at the cost of waiting for the next agent push (~30 min) for `sase.sh`
    to refresh and needing a separate check for merge-back greenness. A dedicated
    org GitHub App token later gives both benefits cleanly (and also prepares for
    future PR-only / merge-queue mode!).

#### 4.5 Alignment with `nightly_release_agent` & SASE Decisions

- **Layering with `nightly_release_agent` (`sase-261`):**
  - *Layer 1 (`sase-264`, this task):* Deterministic, fail-closed GitHub Actions train
    in `release.yml`. Ships happy nights with **zero LLM turns**. Writes structured JSON
    output + step summary + a single mirrored `release-train` GitHub issue on failure.
  - *Layer 2 (follow-up):* Nightly agent routine (~2 AM EST). Checks if PyPI already has
    a release from the newest releasable work; if yes, stays idle (or spends its budget
    only on repairing `master`'s top flake). If the train skipped (no green Full CI
    commit, or `sase-core` Mac runner starved) or failed (`qualify_red`, `exercise_red`,
    `merge_conflict`), the agent repairs `master`, kicks a stuck `sase-core` Mac check
    once, dispatches `release.yml -f sha=<fixed_sha>`, audits plugin release PRs
    (`sase-research-artifacts`, `sase-github`, `sase-telegram`), and sends Bryan one
    morning summary.
- **Governing SASE decisions respected:**
  - `decisions:ci-two-speed-split` (Master Gate stays fast per-SHA; Full CI stays off
    push path; train consumes blocking Full CI results + qualifies published core).
  - `decisions:rust-core-required` (exact `sase-core-rs==X.Y.Z` pin with containment
    and published-core qualification).
  - `decisions:host-owned-completion` & `decisions:single-turn-agents` (neither this
    task nor the follow-up nightly agent commits/tags/publishes directly; GitHub
    Actions owns all release mutations).
  - `decisions:check-full-is-explicit` & `decisions:global-install-is-human-only`
    (unchanged).
  - **New decision record to add:** `decisions:sase-releases-ride-a-daily-train`
    (mirroring `bob-cli`'s `bob-cli-releases-ride-a-daily-train` and
    `release-bumps-merge-back`, documenting tag-after-qualify, merge-back, and exact
    core pinning).

---

## 5. Pragmatic Phased Implementation Plan & `v0.20.0` Proof Strategy

### Phase 1: Build the Single-Pass Train & Silence Conflicting Crons

1. **Add `tools/release_guard`** (~350 LOC, stdlib Python + `tools/_release_core.py`,
   offline unit tests):
   - Implements `RELEASES_PAUSED == "false"` fail-closed armed check, live PyPI
     `America/New_York` daily ceiling, explicit `sha` validation, and automatic
     newest-blocking-green-Full-CI + `ensure_core` candidate selector.
2. **Add `tools/release_bump`** (~280 LOC, stdlib Python, offline unit tests):
   - Walks `git rev-list <last_v_tag>..S` (exact DAG diff, verified with a merge-back
     fixture so raced commits appear once and never duplicate).
   - Computes next version under `sase`'s pre-1.0 semver rule (`feat!:` / `BREAKING
     CHANGE:` -> minor; `feat:` / `fix:` / `perf:` -> patch; skips burned tags like
     `v0.19.0`; supports future `repair:` section).
   - Updates `pyproject.toml`, `src/sase/__init__.py`, `.release-please-manifest.json`,
     `CHANGELOG.md`, `uv.lock` (via `tools/ratchet_core_pin`), and
     `docs/overrides/generated/release_announce.html` (via `tools/render_applicability`),
     and runs `tools/validate_changelog` + `--check` guards before committing `B` and
     writing `candidate-bump.bundle`.
3. **Add `tools/release_integrate`** (~380 LOC, direct port of
   `bob-cli/tools/release/integrate_bump.py` with full unit tests for FF, merge-back,
   conflict fail-closed, rewritten-history fail-closed, and allowed-file-set assertion
   on `S..B`).
4. **Update `.github/workflows/release.yml`** (single serialized workflow with
   `concurrency: group: release`, `cancel-in-progress: false`; modes `train`, `dry-run`,
   `resume`; `schedule` crons `17 20 * * *` and `47 23 * * *`; `workflow_dispatch`
   inputs `mode`, `sha`, `override_reason`, `resume_tag`):
   - Wire `plan` -> `build` (bundle + seal) -> `qualify-ci` + `exercise-legs` ->
     `qualify` + `exercise` -> `integrate-and-tag` -> `publish` -> `confirm-install` ->
     `confirm`.
   - Extend `tools/release_candidate` minimally to record optional `source_sha` (so
     `qualify-ci` verifies `S` while `manifest.sha` is `sha(B)`).
5. **Pause legacy crons immediately** (comment out `on.schedule` in `publish.yml` and
   `release-steward.yml` in the same PR so they cannot touch PR #327 or dispatch
   conflicting runs during cutover).
6. **Document & decide:** Update `docs/contribute/release-train.md` and record
   `decisions:sase-releases-ride-a-daily-train`.

### Phase 2: Supervised First Live Release (`v0.20.0` Proof on PyPI)

1. **Dry run first:** Dispatch `release.yml -f mode=dry-run -f sha=6e73fa58e3` (or a
   newer blocking-green SHA whose core is on PyPI). Verify:
   - Version resolves to `0.20.0`, `sase-core-rs==0.47.4` (or newer containing core).
   - `qualify` passes all blocking checks against published core.
   - All 4 `exercise-legs` (Linux & macOS, wheel & sdist, `0.18.1 -> 0.20.0` upgrade)
     pass.
   - `tools/release_integrate --dry-run` reports clean fast-forward or merge-back with
     zero conflicts.
2. **Supervised live ship (`v0.20.0`):** With Bryan's confirmation (one gate), run
   `gh workflow run release.yml -f mode=train -f sha=<verified_sha>` (or arm
   `RELEASES_PAUSED=false` and dispatch). Note in the `v0.20.0` GitHub Release body that
   `v0.19.0` was abandoned before PyPI publication and its changes are included in
   `v0.20.0`.
3. **Collect and attach the 5-point PyPI proof bundle to `sase-264`:**
   1. Tag `v0.20.0` points strictly to bump commit `B` (parent `S`), and `B` is merged
      into `master`.
   2. Green `release.yml` workflow URL (`qualify`, `exercise`, `integrate-and-tag`,
      `publish`, `confirm-install` Linux+macOS, `confirm` all green).
   3. `https://pypi.org/pypi/sase/0.20.0/json` showing both `sase-0.20.0-py3-none-any.whl`
      and `sase-0.20.0.tar.gz` unyanked, with SHA-256 matching `candidate-manifest.json`,
      and `requires_dist` containing exact `sase-core-rs==0.47.4` (or pinned version).
   4. Clean public `uv tool install --python 3.12 --refresh "sase==0.20.0"` on Linux and
      macOS reporting `sase version -j` (`0.20.0` + exact core) and `sase core health
      --json` pass, plus `tools/check_family_install` green.
   5. Un-drafted GitHub Release `v0.20.0` marked `Latest` + `Master Gate` green on the
      merge-back commit on `master`.
4. **Arm the daily train & protect tags:** Set `gh variable set RELEASES_PAUSED --body
   false` and add the `v*` tag-protection ruleset on `sase-org/sase`.

### Phase 3: Legacy Retirement & Nightly Agent Follow-Up (Separate Epics)

1. **Retire legacy release machinery (~25,000+ LOC deleted):** Close PR #327, delete
   `publish.yml`, `release-steward.yml`, `release-please-config.json`, switch
   `tools/render_applicability` to read `pyproject.toml` and delete
   `.release-please-manifest.json`, delete `tools/release_watch` + `tools/_release_watch*`
   and their tests, and remove `sase_core::release_steward` + PyO3 bindings from
   `sase-core` (ratcheting `sase-core-revision.txt`).
2. **Build `nightly_release_agent` (`sase-261` follow-up):** Thin SASE routine running
   at ~2 AM EST that checks `release.yml` / PyPI freshness, repairs `master` flakes,
   restarts stuck `sase-core` Mac jobs once, dispatches `release.yml -f sha=<sha>` when
   needed, checks plugin PRs, and delivers one morning report.

---

## 6. Three Decisions for Bryan Before Planning

| # | Decision | Options | Recommendation |
| --- | --- | --- | --- |
| 1 | **Arming the daily schedule after `v0.20.0`** | Arm `RELEASES_PAUSED=false` immediately after `v0.20.0` proves live PyPI · Keep paused for a 1-week manual dispatch soak | **Arm immediately after supervised `v0.20.0` succeeds** (`bob-cli`'s exact model; the train is fail-closed and once-per-day). |
| 2 | **Push token for merge-back (`B`/`M` + tag `v*`)** | `SASE_RELEASE_TOKEN` (already configured; auto-triggers `Master Gate` and `sase.sh` docs deploy on merge-back) · `GITHUB_TOKEN` (zero PATs like `bob-cli`, but `sase.sh` docs banner and `Master Gate` wait for the next push) | **`SASE_RELEASE_TOKEN` now, migrate to a GitHub App later** (when PR-only / merge-queue mode needs an App identity anyway). |
| 3 | **Version & changelog bumper** | Stdlib Python `tools/release_bump` (~280 LOC, zero external binaries, native pre-1.0 + burned-tag rules) · `git-cliff` + thin Python wrapper | **Stdlib Python `tools/release_bump`** (simpler, zero extra binary pin, exact match to `tools/validate_changelog`). |

---

## Sources & Verification Trail

- **Codebase inspected (live at `c77b5e9e25`):** `.github/workflows/{release.yml,release-steward.yml,publish.yml,ci.yml,master-gate.yml,full.yml,core-pin-ratchet.yml,docs-deploy.yml,release-dependency-floor.yml}`, `.github/actions/setup-sase/action.yml`, `.github/release-qualification.json`, `pyproject.toml`, `release-please-config.json`, `.release-please-manifest.json`, `sase-core-revision.txt`, `src/sase/{__init__.py,version/_host.py,ace/tui/util/app_version.py}`, `tools/{release_candidate,_release_core.py,ratchet_core_pin,_release_watch.py,_release_watch_actions.py,_release_watch_facts.py,render_applicability,validate_changelog}`, `docs/contribute/{release-train.md,release-safety.md,rust-backend.md}`.
- **Linked/external repos opened via `/sase_repo`:**
  - `sase-core`: `.github/workflows/release-plz.yml`, `.github/scripts/release_plz_merge.py`, `release-plz.toml`, `crates/sase_core/src/release_steward/*.rs`, `crates/sase_core_py/src/release_steward/*.rs`.
  - `bob-cli`: `.github/workflows/release.yml`, `tools/release/{train_guard.py,integrate_bump.py}`, `decisions:bob-cli-releases-ride-a-daily-train`, `decisions:release-bumps-merge-back`.
- **Audited artifact & memory reads:** `roster:decisions`, `decisions:{ci-two-speed-split,check-full-is-explicit,rust-core-required,global-install-is-human-only}`, `sase_artifacts.md`, `sase_beads.md`, `research:202612/pr_only_mode_go_no_go/pr_only_mode_go_no_go.md`, `research:202612/dev_branch_or_release_branch/dev_branch_or_release_branch.md`, `research:202612/nightly_release_agent/nightly_release_agent.md`, `research:202612/ship_sase_0_20_0_ci_repairs.md`.
- **Live GitHub, Git, PyPI, and bead measurements (2026-12-27):** `sase-org/sase` PR #327, runs `43224322324` (`v0.19.0` stash failure), `50231485257`, `50453492856`, `52171209595`, `52140766200`, `52026543192` (`6e73fa58e3`), 41 Full CI runs (Dec 18–27), 439 `master` commits (Dec 13–27), 30-day file-touch audit, ruleset `25322769`, `pypi` environment policies, issue #338, PyPI JSON for `sase` and `sase-core-rs`, beads `sase-264`, `sase-1zz`, `sase-23j`, `sase-1n6.6`, `sase-1n6.9`.
- **Mermaid figure verification:** Rendered with `@mermaid-js/mermaid-cli@12.0.0` under the Highlights PDF config (`788.666×964 px`, fit **82.8%** >= 75% floor) and visually inspected via PNG.
