# Highest-Impact sase Task Beads: Get Master Gate Green First

*Researcher `cld` (research.6y.cld) · 2026-12-16 · sase master `9e7f0e4305`*

## Bottom Line

The most important fact about sase's backlog today is not in any single bead. **Master
Gate has not passed on `master` in about three weeks.** The last 200 Master Gate runs (back
to 2026-11-27 23:30Z) include 199 failures, 1 cancelled run, and no passes. Every Full CI
run I checked since 2026-12-07 is red too. Per `decisions:ci-two-speed-split`, `ci_watch`
lets a release through only when the commit's fast gate is green and a recent Full CI run
is green. So the red gates block releases, and they hide every new regression from both
humans and agents.

I traced every Master Gate failure in the last 60 runs, plus 20 older sampled runs, to a
test node. Every recurring failing node already has a ready task bead. Three of them are
deterministic. They fail on every run, and each fix is one small test edit. I also turned
the fourth (`sase-1vj`, filed as a flake) into a **deterministic, order-dependent
reproduction** with a known mechanism.

I recommend closing **12 beads in 7 sequential phases** this round:

| Rank | Bead       | Type  | Size | Why it ranks here                                                                                  |
| ---- | ---------- | ----- | ---- | -------------------------------------------------------------------------------------------------- |
| 1    | `sase-1yg` | ci    | S    | Failed 80/80 sampled Master Gate runs since 11-28. Alone kept the gate red from 11-28 to 12-12.    |
| 2    | `sase-1xs` | ci    | S    | Failed 60/60 recent runs and every Full CI test leg (3.12/3.13/3.14) since 12-12.                  |
| 3    | `sase-1xt` | ci    | XS   | Failed 60/60 recent runs plus Full CI 3.12 since 12-12. One assertion.                             |
| 4    | `sase-1vj` | flake | S    | Failed 3 of the last 5 Master Gate runs. Now deterministic: order-dependent leak, cause identified. |
| 5    | `sase-1v2` | flake | L    | The most-hit flake: 14/80 Master Gate runs, many Full CI legs, +10, about 36 audited "is this mine?" reads. |
| 6    | `sase-1zf` | flake | M    | 7/60 recent Master Gate runs (~12%).                                                               |
| 7    | `sase-1ze` | flake | M    | 3/60 recent Master Gate runs, all in the last day.                                                 |
| 8    | `sase-1zd` | bug   | M    | Triage loses the bead-owner pointer in ~22% of failed checks, so every flake costs a manual hunt.  |
| 9    | `sase-1yf` | ci    | L    | Deterministic Full CI visual-test failure (`MONITOR TURN` heading missing).                        |
| 10   | `sase-1ye` | ci    | L    | 20 PNG goldens drift on every Full CI visual run, which hides any new screenshot regression.       |
| 11   | `sase-1yj` | bug   | L    | Real data loss: concurrent atomic writers share temp names (up to 60% of stress writes failed).    |
| 12   | `sase-1z6` | bug   | S    | Turn-backed gates silently expire after 24 h, although the `/sase_gate` skill promises "wait forever". |

Phases 1–3 (ranks 1–7) should leave Master Gate green on most pushes. Phase 5 (ranks 9–10)
is what Full CI's visual job needs. Ranks 11–12 are the two most consequential product
bugs that are cheap to verify.

## Method

1. Exported all 524 open task beads (`sase bead list -t task -n 0 -f json`) and ranked
   them by +1 count, reopen history, and recency of corroboration (+1s since 2026-11-25).
   I also checked which ones open epics already own. Only five are referenced by any open
   plan or phase (`sase-1f3`, `sase-1jd`, `sase-1nc`, `sase-1qj`, `sase-1r4`), and none of
   my picks are.
2. Pulled `gh run view --log-failed` for the **60 most recent Master Gate runs** and **20
   older runs sampled every 7th run back to 11-28**, then counted each `FAILED tests/...`
   node per run. Did the same for the three latest Full CI runs.
3. Mapped each recurring node to its bead by grepping bead titles, descriptions, and notes.
4. Reproduced or refuted locally on athena (Python 3.14, pytest-xdist 3.8.0 from
   `uv.lock`), and read the source each bead names.
5. Read `decisions:ci-two-speed-split` and
   `decisions:triage-annotates-does-not-change-exit-codes`. Both govern this work.

A prior swarm (`research.6x`, earlier today) filed `sase-1zd`, `sase-1ze`, and `sase-1zf`.
I did not read that swarm's report. I re-measured those failures from the raw CI logs
myself, and my counts agree with what those beads say.

## The Evidence: What Keeps `master` Red

### Master Gate, last 60 runs (2026-12-12 19:17Z → 2026-12-16 13:27Z)

| Failing node                                                                                        | Runs failed | Bead       |
| --------------------------------------------------------------------------------------------------- | ----------- | ---------- |
| `tests/test_bead/test_beads_db_single_owner.py::test_coordinated_writers_keep_unique_child_ids`     | **60/60**   | `sase-1yg` |
| `tests/test_agent_escalate_cli.py::test_escalate_help_documents_sorted_options`                     | **60/60**   | `sase-1xt` |
| `tests/test_contention_shards.py::test_a_real_sharded_xdist_run_imports_and_runs_every_file_exactly_once` | **60/60** | `sase-1xs` |
| `tests/ace/tui/test_refresh_warmup_gc.py::test_auto_refresh_merge_live_hints_and_warmup_release_obsolete_payloads` | 9/60 | `sase-1v2` |
| `tests/ace/tui/test_link_follow_entry_points.py::test_matrix_closed_epic_via_links_panel`            | 7/60        | `sase-1zf` |
| `tests/axe/test_axe_chop_batch_process_recovery.py::test_typed_clan_kill_after_pause_stays_cancelled` | 3/60 (3 of last 5) | `sase-1vj` |
| `tests/ace/tui/widgets/test_prompt_stack_keymaps_add_pane.py::test_ctrl_g_minus_adds_bottom_pane_from_insert` | 3/60 | `sase-1ze` |
| `tests/turns/test_turns_substrate.py::test_shell_done_marker_writers_stamp_finished_at_through_shared_helper` | 4/60 (12-12/13 only, not since) | — (appears fixed) |
| `tests/tool/test_admission.py::test_waiter_prints_counts_then_the_grant_and_records_the_wait`       | 2/60        | — (rare)   |

### Older sample (20 runs, 2026-11-28 → 2026-12-12)

`sase-1yg`'s node failed in **20/20**. `sase-1v2`'s failed in 5/20. `sase-1xs` and `sase-1xt`
start on 2026-12-12 (5/20 and 4/20, all on that date). Before 12-12, `sase-1yg` was the
only deterministic red, so fixing that one test would have made the gate mostly green for
two weeks.

### Full CI (runs 49739575396, 49542835491, 49307145489)

- **test (3.12):** `sase-1yg`, `sase-1xs`, `sase-1xt` on every run.
- **test (3.13) and test (3.14):** `sase-1xs` on every run. Occasional `sase-1v2` and
  `sase-1vx` failures.
- **visual-test:** fails on every run. The jump-panel and deck goldens drift (the
  `sase-1ye` set), and `test_agent_session_conversation_monitor_phase_png_snapshot` fails
  (`sase-1yf`).

Also note: open release PR #327 (`chore(master): release 0.19.1`) has been waiting since
2026-11-12. The release steward's latest tick reports `"active train is not yet
publishable"`. I did not prove that red CI is the only blocker, but `ci_watch` requires
both gates green, so the CI fixes must come before any release.

## Ranked Beads, With Fix Leads and Verification

### 1. `sase-1yg`: `test_coordinated_writers_keep_unique_child_ids`, "flush of closed file" on Python 3.12

- **Impact:** red on every Master Gate run since at least 2026-11-28, and on every Full CI
  3.12 leg.
- **Cause, confirmed in source:**
  `tests/test_bead/test_beads_db_single_owner.py` ~L449-466 writes `GO`, calls
  `proc.stdin.close()`, then calls `proc.communicate()`. Python 3.12's `communicate()`
  flushes `self.stdin` without checking whether it is closed (3.13+ checks), so it raises
  `ValueError`. It passes locally because athena's venv runs 3.14.
- **Fix:** after closing stdin, set `proc.stdin = None`, or read stdout and `wait()`
  instead of calling `communicate()`. Test-only change.
- **Verify:** run the node under a Python 3.12 interpreter (for example a throwaway
  `uv venv --python 3.12`). The landed SHA's Master Gate must show the node passing.
- I recorded a +1 with the 80/80 measurement.

### 2. `sase-1xs`: `ShardScheduling.add_node_collection()` rejects pytest-xdist 3.9's new argument

- **Impact:** red on every Master Gate run and every Full CI test leg (all three Python
  versions) since 2026-12-12. The bead also notes that the real sharded contention lane
  uses the same scheduler.
- **Cause:** `tests/_contention_shards.py:90` defines `add_node_collection(self, node,
  collection)`. CI's `setup-sase` action installs with `uv pip install -e ".[dev]"` and
  does not use `uv.lock`, so hosted runners float to **pytest-xdist 3.9.0** (seen in the
  install log of job 153456400344). xdist 3.9.0 passes an extra positional argument. Local
  agent venvs still have the `uv.lock` pin **3.8.0**, where the test passes (14 passed
  locally). **This red cannot be reproduced locally until someone's venv is reinstalled.**
- **Fix:** accept and forward the extra argument (`*args, **kwargs` through to
  `super().add_node_collection`), keeping 3.8 compatibility. Recommended addition: the
  phase should state in its notes whether CI ought to install from the lock. That float
  is the systemic reason this broke silently.
- **Verify:** run the test under xdist 3.9.0 (`uv pip install pytest-xdist==3.9.0` in a
  throwaway venv) and under 3.8.0.
- I recorded a +1 with the lock-drift finding.

### 3. `sase-1xt`: `test_escalate_help_documents_sorted_options` assumes 3.13+ argparse help formatting

- **Impact:** red on every Master Gate run and Full CI 3.12 leg since 2026-12-12.
- **Cause:** the test asserts `"-p, --plan FILE"`. Python 3.12's argparse prints `"-p FILE,
  --plan FILE"`. The help itself is correct.
- **Fix:** make the assertion accept both formats (for example, match option strings with
  a regex, or compare the parser's actions). XS.

### 4. `sase-1vj`: `test_typed_clan_kill_after_pause_stays_cancelled` (filed as a flake, actually order-dependent)

- **Impact:** failed 3 of the last 5 Master Gate runs.
- **New finding, deterministic repro:** on master 9e7f0e4305,
  `.venv/bin/python -m pytest -n0
  tests/test_agent_hijack_recover_preparation.py::test_real_preview_and_continuation_are_prepared_before_cas
  tests/axe/test_axe_chop_batch_process_recovery.py::test_typed_clan_kill_after_pause_stays_cancelled`
  gives **2 passed, 1 failed** with the same `launch request is missing`. The typed test
  alone passes. Every CI failure path points into an **earlier test's** tmp dir
  (`popen-gw0/test_real_preview_and_continua0/.sase/typed_launches/...` in Master Gate
  49807639814 and 49719176871, and `test_claim_contention_is_a_ter0/...` in 49719046258).
- **Likely mechanism:** `tests/_agent_hijack_recover_helpers.py:265-270` (`Flow`)
  monkeypatches `sase.core.paths.sase_subdir` to a lambda over `<tmp>/.sase`. Meanwhile
  `src/sase/agent/direct_typed_launch.py:33` imports the function by name at module level
  (`from sase.core.paths import sase_subdir`). When that module is first imported during
  the hijack test, it binds the test lambda permanently. Later tests on the same xdist
  worker then resolve typed-launch bundles under a deleted tmp dir.
- **Fix:** resolve the function through the module at call time (`paths.sase_subdir(...)`),
  and/or have `Flow` patch `SASE_HOME` instead of the function. Add a regression test
  that runs the pair in this order. Also grep for other module-level
  `from sase.core.paths import sase_subdir` consumers that the hijack helper's patch could
  capture (`src/sase/agent/hijack/ledger.py:23` has the same shape).
- I recorded a +1 with the repro.

### 5. `sase-1v2`: refresh-warmup GC test leaks one `FinalizerInventoryWorkerResult`

- **Impact:** the most-hit flake in the project. It appears in 14 of 80 sampled Master
  Gate runs and in several Full CI 3.13/3.14 legs. It has +10 corroborations (9 since
  11-25) and about 36 audited ownership reads, where agents stopped to ask "is this mine?".
- **What is already known:** `sase-1vb.4` (5db9dbf33b) already made the test drain wait
  for prompt-inventory delivery, and the leak survived. `sase-1vb.land` traced the residue
  to Textual: `Worker._run` calls `active_worker.set(self)` and discards the token. For
  thread workers, that set lands in the pooled executor thread's persistent context, which
  pins the finished `Worker → _result` until another worker reuses that thread.
- **Fix direction:** stop widening drain waits. Either break the pin at the source (have
  the scheduling widget drop its reference so the `FinalizerInventoryWorkerResult` is not
  part of a cycle, or reset `active_worker` in the worker thread after completion), or, if
  the pin is purely Textual's, exclude that exact type from `_sase_garbage` with a
  documented, type-specific rationale. A fix only counts if a loop of about 20 loaded runs
  shows no failure. Serial reruns already pass, so they prove nothing.
- Related: `sase-1vx` (countdown-tick `Strip`/`FIFOCache` garbage) may share the
  Textual-pin cause. The phase should check that and note it, but not close it unless it
  is proven fixed.

### 6. `sase-1zf`: `test_matrix_closed_epic_via_links_panel` lands on `id:alpha-open`

- **Impact:** 7/60 recent Master Gate runs (~12%). It also failed once on 12-02.
- **Lead:** after the `sase-1vj` finding, first try the order-dependence approach: run the
  node after the other tests in its shard, and look for module-level captures of patched
  bead-store or selection state. It passes in isolation.

### 7. `sase-1ze`: `test_ctrl_g_minus_adds_bottom_pane_from_insert` gets `+home ` instead of `#git:home `

- **Impact:** 3/60 recent runs, all 12-16 01:05Z–02:59Z on Python 3.12 hosted runners. New
  and active. The bead links it to the multi-project-tag work (`sase-1y4`), and composer
  project-tag defaults are the likely suspect.
- Group it with `sase-1zf` in one phase. Both are ACE TUI widget tests that pass in
  isolation.

### 8. `sase-1zd`: triage's owner-candidate gatherer times out, so known flakes show as "NEW, no owner"

- **Impact:** it multiplies the cost of every flake above. When the owner lookup times
  out, an agent's failed `sase tool run check` points at no bead, and the agent hunts by
  hand. `sase-1v2`'s 36 ownership reads are the visible cost.
- **My independent timing** (athena load avg 17–21): `gather_owner_candidates(<root>)` took
  **1.445 s cold**, then 0.56 s and 0.49 s warm (349 candidates). Every `sase tool run` is a
  fresh process, so triage always pays the cold path, and that already exceeds
  `_TRIAGE_GATHERER_SECONDS = 1.0` (`src/sase/tool/executor_triage.py:37`). The gatherer
  also runs **last** in a serial 5 s budget (L100-102), so earlier gatherers can starve it.
  I recorded a +1.
- **Fix:** give owner candidates their own reserved slice, run the gatherers concurrently,
  or prefetch the projection before the test stage. Add a test proving that a slow earlier
  gatherer cannot starve owner matching. Per
  `decisions:triage-annotates-does-not-change-exit-codes`, this changes only the
  annotation, never classification or exit codes (the bead's note #1 already corrects its
  original impact claim). If the fix caches the Rust `bead_triage_owner_candidates`
  projection, the caching belongs in `sase-core`. A Python budget or concurrency change
  can stay in this repo.

### 9. `sase-1yf`: `test_agent_session_conversation_monitor_phase_png_snapshot`, `MONITOR TURN` not on the page

- **Impact:** a deterministic Full CI visual-test failure, on every attempt across
  commits. The test stops before comparing its PNG, so that golden is also unverified.
- **Lead:** the heading is rendered by
  `src/sase/ace/tui/widgets/prompt_panel/_agent_monitor_section.py:273`. The page shows
  `MONITOR` but not the heading, so either the Reply card no longer lands on the monitor
  block or the block's heading changed. That makes this a possible real UI regression, not
  only a stale test. Find the first bad commit before editing the test.

### 10. `sase-1ye`: 20 Agents-tab and question-panel PNG goldens drift on master

- **Impact:** Full CI's visual-test job is red on every run, so a new screenshot regression
  would not be noticed.
- **Approach (from the bead):** for each drift group (deck, jump panel, runner-slot waits,
  tribe prompts, waiting child, question copy panel), find the commit that changed it and
  decide whether the new look is intended. Only then update goldens with
  `just fix-tui-screenshots` through `/sase_monitor`. The plan must name that command
  explicitly. Read the `partial`/`skipped` manifest, not just `counts:`. If any group turns
  out to be a real regression, fix it or split it into a new bead. Do not bless it.

### 11. `sase-1yj`: copied atomic-write helpers share temp names, so concurrent writers lose files

- **Impact:** the only true data-loss bug in this round. I confirmed the four temp-name
  schemes in source:
  - `src/sase/sdd/_store_records.py:112`: fixed `.{name}.tmp`.
  - `src/sase/workflows/commit/checkpoint.py:128`: fixed `target + ".tmp"`.
  - `src/sase/finalizers/declaration_store.py:410`: name is PID only.
  - `src/sase/file_hooks/runner.py:37`: name is PID only.

  The bead's stress loops lost or failed 44–60% of writes. A shared
  `src/sase/core/atomic_json.py` already exists.
- **Scope for this round:** move those four writers onto one shared, uniquely named writer
  plus a directory-fsync helper, add a multi-process and multi-thread regression test, and
  add the retired names to `RETIRED_NAMES` in `tools/check_shared_utilities`. The long tail
  (about 41 writers in 34 files) can become a follow-up bead if it does not fit. The lander
  should close `sase-1yj` only when the four named writers are fixed and the guard is in
  place.

### 12. `sase-1z6`: turn-backed gates silently get a 24 h timeout

- **Impact:** `src/sase/macros/skills/sase_gate.md:52` tells agents to omit
  `gate_timeout_seconds` to wait until answered. `src/sase/notification_gates/model_request.py`
  (~L336) applies `GATE_TURN_DEFAULT_TIMEOUT_SECONDS` (24 h, `model_turn.py:21`) whenever a
  request has a `turn` block. If the owner is away for more than a day, the gate is lost to
  its timeout branch. `tailnet-34` needed a 30-day stand-in.
- **Fix:** pick one. Either support an explicitly untimed turn-backed gate, or make the
  skill and gate docs state the 24 h default and how to extend it. Skill text is generated
  from `src/sase/macros/skills/`, so read `generated_skills.md` first. Put this phase last:
  the active epic `sase-1yx` is editing adjacent gate code (gate kill guard), so rebase
  before landing.

## Recommended Epic Shape (Sequential Phases)

| Phase | Beads                                      | Goal                                                       | Notes                                                                                     |
| ----- | ------------------------------------------ | ---------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| 1     | `sase-1yg`, `sase-1xs`, `sase-1xt`, `sase-1vj` | Remove every deterministic or order-dependent Master Gate red | All small and test-side. Verify with Python 3.12 and xdist 3.9.0. Land first, because every later phase's CI evidence depends on it. |
| 2     | `sase-1v2`                                 | Kill the most-hit flake                                    | Needs a loaded-loop proof, not serial reruns.                                              |
| 3     | `sase-1zf`, `sase-1ze`                     | Remaining recurring Master Gate TUI flakes                 | Try the `sase-1vj` order-dependence technique first.                                       |
| 4     | `sase-1zd`                                 | Triage names the owning bead again under load              | Python-side budget change, unless it caches in core.                                       |
| 5     | `sase-1yf`, `sase-1ye`                     | Full CI visual-test green                                  | Long-running. Plan must name `just fix-tui-screenshots`. Bisect before blessing goldens.   |
| 6     | `sase-1yj`                                 | No lost writes from shared temp names                      | Four writers, shared helper, `RETIRED_NAMES` guard.                                       |
| 7     | `sase-1z6`                                 | Gates do what the skill promises                           | Rebase over `sase-1yx` gate work.                                                         |

**The lander's job** (per the swarm brief, the lander verifies the fixes and closes the
beads):

- For phases 1–3, cite at least one Master Gate run on a SHA that contains the fix, where
  the bead's node passed. For phase 1, the target is a fully green Master Gate run. For
  phases 2–3, a flake can only be closed with a loaded-repeat proof recorded in the phase
  notes; one green CI run is not enough.
- For phase 5, the next scheduled Full CI `visual-test` job must be green, or its only
  failures must have their own new beads.
- For phases 4, 6, and 7, use the targeted regression tests from the phase plus `sase tool
  run check`.
- Close each bead with `sase bead close` and the evidence. Never hand-edit status (see
  `sase_beads.md`). If a bead's fix is only partial (for example the `sase-1yj` long tail),
  file the remainder through `/sase_new_task` and record it on the phase bead.
- Do not run `just check-full` unless the plan names it (`decisions:check-full-is-explicit`).

## Considered and Deferred (Next Round, in Order)

- **`sase-1z7`**: agent-name allocation reuses names of purged runs, so old `agent:` refs
  resolve to the wrong run. Real ref-integrity bug, but it only triggers after a purge or
  archive. L.
- **`sase-1sz`**: a nested plans clone is treated as a project root and keeps syncing (+1
  today: 5 stray clones on athena/apollo). L.
- **`sase-f7`**: two truncated July artifact files keep `sase agent index verify` from ever
  passing (+1 today, reopened). S, but it is an operation on user data plus a
  quarantine-policy decision.
- **`sase-14r`**: the immediate shard-drift red is gone (the table was refreshed 12-12;
  `measured_file_count` 5940). The durable fix is still open: the ratchet opens PRs that
  nobody merges. Six are open: #300, #320, #323, #326, #328, #330. S.
- **`sase-1el`**: the NameCollisionError half (monitor start for bead-assigned phase
  agents) is still undiagnosed. The gate-turn half was fixed 10-25. L.
- **Older high-+1 flakes** (`sase-lk` +13, `sase-xo` +11, `sase-1ht`, `sase-1vm`,
  `sase-1vv`, `sase-1vx`): heavily corroborated in the past, but none appears in the
  Master Gate data, and their last +1 is older. Revisit after phase 4 restores
  owner-pointing triage, which will give honest hit counts.
- **`sase-1w5`**: worked around in a89d86a46c (12-02) by moving the literal fixture date to
  `2027-12-01`, which the bead says not to do. The time bomb is now about a year out. Low
  priority, but it should not be closed as fixed.

## Watch Items (Unowned, Single Occurrence, No Bead Filed)

- `tests/pager/test_rendered_link_failures.py::test_copy_of_a_missing_path_keeps_the_logical_token`
  failed once in Full CI test (3.12), run 49739575396 (`assert [] ==
  ['Sources/DoesNotExist.swift']`), and passes locally. File a flake bead if it recurs.
- Lint failed twice (12-15 21:16Z, 12-16 04:32Z) in `_lint-symvision`. It has passed since.
- The systemic cause behind `sase-1xs` is that CI dependencies float. CI installs from
  `pyproject.toml` (`uv pip install -e ".[dev]"`), not from `uv.lock`, so the next breaking
  dev-dependency release will again turn CI red with no local reproduction. Phase 1 should
  decide whether to fix this or file it.

## Evidence I Added to Beads

- **+1 on `sase-1yg`:** 80/80 sampled Master Gate runs since 11-28; the sole deterministic
  red until 12-12.
- **+1 on `sase-1xs`:** CI floats to xdist 3.9.0 while the lock and local venvs have
  3.8.0.
- **+1 on `sase-1vj`:** deterministic order-dependent repro and the `sase_subdir`
  import-capture mechanism.
- **+1 on `sase-1zd`:** 1.445 s cold owner-candidate lookup against the 1.0 s cap.

## Governing Decisions

- `decisions:ci-two-speed-split`: Master Gate is the per-SHA fast gate. Full CI is the
  scheduled heavy lane. `ci_watch` requires both for release.
- `decisions:triage-annotates-does-not-change-exit-codes`: scopes `sase-1zd` to the
  annotation, never the exit code or the KNOWN class.
- `decisions:check-full-is-explicit`: phase plans must name `just fix-tui-screenshots` (and
  `just check-full`, if wanted) explicitly.
- `decisions:rust-core-required`: any owner-projection caching for `sase-1zd` belongs in
  `sase-core`.
