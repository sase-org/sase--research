# What still blocks sase 0.20.0, and how to get it onto PyPI

Research report · 2026-12-22 (evidence through about 19:10 EST, 2026-12-23 00:10 UTC) · bead `sase-23j`

## Question

The `CI REPAIRS` gate left by `sase-1zz.6.4.2` asks someone to own the outstanding CI repairs. `sase-23j` now owns them
and stays open until sase 0.20.0 is on PyPI. What is actually broken, what fixes it, who else is on it, and what else
stands between a green master and a published release?

## Short answer

1. **Three repairs are needed in `sase`, and all three have a known cause.** One of them, the TUI startup budget, is the
   only thing keeping Master Gate red. The fix suggested in the gate **does not clear it any more**: a later commit
   added more bytes. A different, equally small fix clears it with 528 KB to spare.
2. **One repair is worth making in `sase-core`:** the `sase-1vv` timing flake. It has already failed two core release
   candidates, and a core release is required before sase can ship.
3. **Repairs alone will not ship the release.** Every commit to master makes the release PR stale and voids its
   rehearsal. A rehearsal takes 90 minutes and the median gap between master commits is 26 minutes. The plan needs a
   quiet window or a changed rehearsal rule, and that is Bryan's decision.
4. **Nobody else is working on this now.** Reuse the existing release phases (`sase-1zz.6.4.2` and `.3`) for
   qualification and publication instead of planning a second release path.

## State on 2026-12-22

| Item | State |
| --- | --- |
| PyPI `sase` | 0.18.1 (published 2026-10-25). 0.19.0 was abandoned as a draft |
| sase master | `4bd59363ff`. Master Gate [51199444888](https://github.com/sase-org/sase/actions/runs/51199444888) red, shard 7 only |
| Last six Master Gate runs | All red, and all six fail the startup budget test |
| Full CI | Latest [51174790459](https://github.com/sase-org/sase/actions/runs/51174790459) on `3f0930375a` red: `visual-test` and `test (3.12)` |
| Release PR 327 | 0.20.0, head `c62fcfa604`, 10 commits behind master. `release-core-floor-smoke` red. Still pins `sase-core-rs==0.44.2` |
| Core pin | `15db61c1de`, in no published core. Both `ratchet_core_pin --check` calls exit 3, `CORE_LAG` |
| PyPI `sase-core-rs` | 0.46.14 |
| Core PR 363 (v0.47.0) | Head `020798e1`. Ubuntu, smoke and scripts green, macOS still running in [51196760149](https://github.com/sase-org/sase-core/actions/runs/51196760149) |
| `release_watch --once` | Primary `core_lag`, core cut suppressed (merge authority is off). Secondary `install_broken` on macOS does not block |

## The three `sase` repairs

### 1. TUI startup budget (blocks Master Gate)

`tests/ace/tui/test_app_import_budget.py::test_tui_app_import_stays_under_startup_budget` measures 11,904,411 bytes
against a strict cap of 11,896,376, so it is **8,035 bytes over**. The last green commit, `024b227e66`, measured
11,890,072. Growth since then, from `tools/tui_import_closure --diff`:

| Commit | Bytes | Main contributors |
| --- | --- | --- |
| `0a2e780423` (foreign-clone commits) | +10,062 | `sase._observed_repo_markers` +5,718, `opened_workspaces` +1,593, `finalizers.declaration_*` and `baseline_capture_failures` |
| `007e664bcf` (monitoring count) | +4,277 | 26 small changes in agent list and display modules |

The gate was written before `007e664bcf` landed. The larger cause is older: `sase.tool.view_vocabulary` imports four
color names from `sase.finalizers.view_vocabulary`, and `sase/finalizers/__init__.py` eagerly imports `controller` and
`plan`. That puts 66 finalizer modules (346,130 bytes) on the TUI startup path.

Measured in throwaway copies of `4bd59363ff`, with the guard's own metric:

| Candidate | Bytes | Against the cap |
| --- | --- | --- |
| Master today | 11,904,411 | 8,035 over |
| A. Defer `_observed_repo_markers` only (the gate's suggestion) | 11,898,709 | **2,333 over, still red** |
| B. Make `sase/finalizers/__init__.py` lazy (PEP 562 `__getattr__`) | 11,368,023 | 528,353 under |
| C. Both | 11,362,321 | 534,055 under |

**Recommend C.** B fixes the cause and A is cheap. Details for the implementer:

- Only `run_finalizers` is imported through the package, from `llm_provider/_invoke.py` and `_invoke_errors.py`. About
  20 places in `tests/` patch `sase.finalizers.run_finalizers`, so that name must stay patchable. Keep the public names
  and `__all__`.
- For A, import `OBSERVED_REPOS_FILENAME` and `observed_repo_records` where `opened_workspaces.py` uses them, and keep
  `ObservedRepoRecord` under `TYPE_CHECKING`.
- Add `sase.finalizers.controller` to `_DEFERRED_MODULES` so the edge cannot return unnoticed.
- With C, the current cap would leave about 534 KB of slack and stop catching growth. Lower the baseline by hand to the
  new measurement and name the cause, as the comment in that test requires. Do not raise the cap.

### 2. Python 3.12 worker crash (blocks the release's `test (3.12)`)

`tests/agents_sync/test_rendering.py::test_relative_page_url_normalized_paths_match_posixpath_without_abspath` replaces
`posixpath.abspath` for the whole process. On Python 3.12 `posixpath.realpath` calls `abspath`, so coverage's own path
handling raises and kills the xdist worker. A direct probe confirmed it: 3.12.13 raises, 3.13.13 and 3.14.7 do not.

Fix the test only. Replace `rendering_markdown.posixpath` with an object that raises on **any** attribute access.
Blocking only `abspath` there would be too weak, because `posixpath.relpath` would call the real `abspath` unseen.

### 3. Two stale Statistics images (keep Full CI red, advisory for the release)

`76402da3e1` changed "burn pace" to "burn rates" but refreshed only three images. Still stale:

- `config_center_statistics_help_120x40.png`, tracked by `sase-23d` (ready, unassigned)
- `statistics_view_picker_last_dark_120x40.png`, in `test_ace_png_snapshots_statistics_view_picker.py`, not in
  `sase-23d`'s scope

Regenerate both with a targeted `just fix-tui-screenshots -- <test files>` and confirm only the Usage text changed.
`.github/release-qualification.json` lists `visual-test` as **advisory**, so these images cannot stop the release. They
matter because the qualification phase also asks for a green Full CI.

### How far these were tested

Repairs 1C and 2 were applied to a throwaway tree outside the workspace. Seven related test files passed there (88
tests, Python 3.14), including the budget guard, the opened-workspace loader, `test_rendering.py`,
`test_llm_provider_invoke.py` and `test_final_prepare.py`. Not tested: `sase tool run check`, the 3.12 coverage lane
with the new test, and the image refresh.

## The `sase-core` repair

`identical_revalidate_is_cheaper_than_cold_decode` (`crates/sase_core/src/agent_scan/index/tests/query_cache.rs:213`)
asserts that one warm timing beats one cold timing. Under load the order flips. It failed a core release
cut (CI run 50326999420) and PR 363's previous head (51126421001). It is tracked as `sase-1vv` (ready, four +1s).

The deterministic proof is already in the test: 40 records decoded cold, 0 decoded warm. Keep those assertions and make
the timing comparison robust, for example best of several samples. Do not simply delete it.

**Sequencing matters.** A new core commit changes PR 363's head and restarts its CI. If PR 363 is green when the plan
starts, cut 0.47.0 first and land this fix afterwards. If it is red on this test, fix it first.

## Why qualification keeps failing to converge

**Every master commit restarts it.** `tools/_release_watch_facts.py` marks the PR stale when master has any commit the
PR lacks, and `release_steward/policy.rs` then asks for a metadata refresh. A refresh makes a new PR head, and the epic
plan never accepts a rehearsal from an older head.

| Measurement | Value |
| --- | --- |
| Master commits, last 7 days | 253, median gap 26 minutes |
| Last full rehearsal (50453492856) | 90 minutes |
| Gaps of 100 minutes or more, last 7 days | 15 of 252 |
| Commits in the last 48 hours that are `refactor` | 35 of 85, many from the automatic `toobig` splits |

Master Gate, the refresh, the rehearsal and Bryan's approval must all fit in one gap. The 12 longest gaps, 125 minutes
and up, were mostly overnight or at the weekend.

**Intermittent failures cost more restarts.** Of the last 44 finished Master Gate runs, 19 failed. I read the logs of
18: 5 were the budget, 3 the shard-collector bug fixed by `59382eae3a`, and 10 were intermittent. The repeat offenders:

- `test_matrix_closed_epic_via_links_panel`, 4 runs (`sase-1zf`). Cause not established.
- `test_getter_never_starts_thread_after_warmup`, 2 runs (`sase-1vf`). Likely cause known: the test races its own
  refresher thread. A small test-only fix.

**The scheduled workflows run far less often than configured.** GitHub started Full CI every 4 to 10 hours rather than
every 2, and the steward every 3 to 10 hours rather than every 15 minutes. Full CI was green in 1 of its last 14 runs.
`full.yml` accepts a manual dispatch, so the plan need not wait for the schedule.

**The rehearsal is our rule, not the steward's.** The steward requires a green Master Gate at master's tip, a current
PR with three green checks, and a complete core. `release.yml` then runs the same blocking tests and install checks
again at the tag before it uploads anything. A rehearsal protects against burning a version number, as happened to
0.19.0. It does not protect PyPI from an unqualified build.

## Who else is on this

No running agent in any project is working on these repairs or on the release.

| Bead or gate | State | What to do |
| --- | --- | --- |
| `sase-1zz.6.4.2` (qualify) | In progress, parked on the `CI REPAIRS` gate | Keep. It owns the core cut, PR refresh and rehearsal |
| `sase-1zz.6.4.3` (publish and prove) | Agent waiting on `.2` | Keep. It owns the merge gate and the PyPI proof |
| `sase-1zz.6.4.land` | Agent waiting | Leave alone |
| `sase-23d` (help image) | Ready, unassigned | Cover in repair 3, then close with evidence |
| `sase-1vv`, `sase-1vf`, `sase-1zf` (flakes) | Ready, unassigned | Close the ones the plan fixes |
| `sase-21t` (previous CI repair) | Closed | Its fixes are on master. No overlap left |
| `sase-126`, `sase-10w`, `sase-1jz`, `sase-1i5.9.1.2.1` | In progress for 2 to 3 months, no agent | Older releases and CI pushes. Not the same work |

Notes pointing at `sase-23j` go on `.2`, `.3`, `sase-23d`, `sase-1vv` and `sase-1vf`.

## Answering the gate

The gate (`custom-07231080-fcce-436c-b323-d36e6bc6b99e`) offers three answers. None of them grants merge authority.

- **`recheck`** resumes `sase-1zz.6.4.2`. **Recommended, but only once the repairs are on master and Master Gate is green
  there.** Before that, it would find the same red master and raise another gate.
- `track` (feedback required) also resumes the phase at once, only to watch.
- `hold` ends the gate with no follow-up and would strand the release phases.

The answer should name the repair commits and the green run, say the target is 0.20.0 only, and ask the phase to send
new blockers to `sase-23j` instead of raising another gate.

## Recommended path

1. **Land the three `sase` repairs together**, plus the small `sase-1vf` test fix. Require a green Master Gate on that
   commit.
2. **Get core 0.47.0 published.** Use the already approved `core_cut = dispatch` once PR 363 is green. PyPI has about
   2.7 GB free for `sase-core-rs` and a release is about 134 MB, so space is not a blocker now (`sase-224` tracks it).
3. **Answer the gate with `recheck`**, with evidence.
4. **Open a quiet window**, then let `.2` refresh PR 327 and rehearse that exact head.
5. **Bryan approves the merge** at the gate `.3` raises. That approval is separate, was explicitly kept by
   `merge_approval = gate` and the 0.20.0 scope decision, and is not covered by permission to answer the `CI REPAIRS`
   gate.
6. **Follow the release to PyPI**, then close `sase-23j` with proof: `https://pypi.org/pypi/sase/0.20.0/json` returning
   the wheel and sdist unyanked, digests matching the sealed manifest, and a clean public install.

### Decisions for Bryan

| Decision | Options | Recommendation |
| --- | --- | --- |
| How to get a quiet window | Pause automatic `toobig` splits and hold new sase landings for the window · Wait for a natural overnight gap · Accept a rehearsal of a slightly older head | Pause. It is the only option that makes the window predictable without weakening a check |
| Whether to dispatch a live steward tick after the merge | Dispatch `release-steward.yml` with `live=true` · Wait for the schedule | Dispatch. Otherwise each step after the merge can wait hours. Earlier plans told agents to follow the schedule, so this needs his yes |

## Open questions for the planner

- Whether PR 363's macOS job finished green. macOS runners were unavailable for several core runs on 2026-12-22.
- How to pause the `toobig` routine and hold landings, and how to undo both. I did not check the mechanism. Agent holds
  expire (2 hours by default, 12 at most) and fail open (`decisions:hold-pull-fail-open`), so they are a courtesy, not a
  guarantee.
- Whether `sase-1zf` should be fixed before the window. It is the most frequent intermittent failure, but its cause is
  unknown. The existing rule of one failed-job rerun per run covers it otherwise.

## Rules that already apply

- `decisions:ci-two-speed-split`, `decisions:check-full-is-explicit`, `decisions:guarded-recipes`,
  `decisions:rust-core-required`, `decisions:host-owned-completion`
- From the approved release plans: never dispatch `release.yml` in `release` or `resume` mode, never change
  `RELEASE_STEWARD_MERGE_ENABLED`, never edit release metadata by hand, and report the version as 0.20.0 only

## Sources

- Beads `sase-1zz`, `sase-1zz.6`, `sase-1zz.6.4` (notes 1–3), `sase-1zz.6.4.2` (notes 72–87), `sase-1zz.6.4.3`,
  `sase-21t`, `sase-23d`, `sase-1vv`, `sase-1vf`, `sase-1zf`, `sase-224`
- `plan:202612/qualify_and_ship_sase_0_19_1.md`, `plan:202612/finish_sase_0_19_1_release.md`
- `docs/contribute/release-train.md`, `.github/release-qualification.json` and the `full`, `publish`, `release` and
  `release-steward` workflows, all at `4bd59363ff`
- GitHub Actions run history, PyPI JSON, and local measurements made for this report
