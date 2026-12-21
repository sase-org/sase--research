# Why toobig_split stalls after a failed file

Independent investigation for `sase.md#^fix-toobig-split` · cdx · 21 December 2026 · All times
Eastern

**Keep the job. Change how it sequences independent files and recover the stuck batch separately.**
The scanner found 61 files and split agents can land changes. Two different waits govern each
successor. The first accepts a failed predecessor as finished. The second requires that same
predecessor to succeed. One quota error was enough to keep four unrelated files waiting over a
five-day run. A newer index schema also appears to have stranded today's coordinator.

The smallest fix I verified uses the job's existing typed admission path. In `bugyi-chops`, omit
structured `wait_on` and prefix each proposal after the first with a bare `%wait` on its own line
before `%if::`. Keep the file check. This preserves sequential execution on Athena's current SASE
build. **Do not ship this unconditionally to older runtimes.** Their ordering guarantees differ.

## What needs fixing

The Bob task, its capture clip and the completed `^toobig-routine-working` task give a symptom and a
goal, without prescribing a design. I read “working” as three observable properties. Files crossing
the hard limit receive priority. Independent eligible files keep moving after a failure. The next
scan can run without someone repeatedly dismissing waiters.

At SASE `0a1e0236c3`, both scanner commands exited 0. I used
`.venv/bin/toobig --files-only TREE 1000 850 700` for each tree, then compared the paths with the
scheduled result and counted newline bytes. Boundary fixtures confirmed strict thresholds and the
scanner's treatment of a missing final newline.

| Python tree | 701–850 info | 851–1,000 warning | >1,000 violation |  Total |
| ----------- | -----------: | ----------------: | ---------------: | -----: |
| src         |           16 |                 4 |                0 |     20 |
| tests       |           23 |                13 |                0 |     36 |
| **Total**   |       **39** |            **17** |            **0** | **56** |

This is a real maintenance backlog. “56 failing files” would misstate its urgency. The first-parent
Git history shows when it formed. I counted tracked Python blobs under both trees at the last commit
before each local midnight. Counts above 850 include violations in this table.

| December           | Commit       | >700 | >850 | >1,000 |
| ------------------ | ------------ | ---: | ---: | -----: |
| 14                 | `6fddea8e51` |    0 |    0 |      0 |
| 15                 | `fa5ebf84b5` |    5 |    0 |      0 |
| 16                 | `e515f0cfcc` |   11 |    0 |      0 |
| 17                 | `5854e7dcd1` |   20 |    3 |      0 |
| 18                 | `cf62396637` |   44 |   13 |      2 |
| 19                 | `a90fd27f73` |   58 |   14 |      0 |
| 20                 | `ff4ca2e262` |   61 |   17 |      0 |
| 21, 10:30 checkout | `0a1e0236c3` |   56 |   17 |      0 |

Commit trailers credit `toobig-` agents with 14 commits December 12–14, zero December 15–20, then
five on December 21. This supports the user’s recollection that the job worked recently. The two
hard violations on December 18 also show why a passing snapshot today is insufficient evidence of
health.

## The failure sequence on Athena

I compared the job's saved run index, launch-admission journals, per-unit receipts, dismissed status
records and Git history. The scheduled job is `run_every/toobig_split[sase]`. The 60-second routine
ticks, the 60-minute minimum scan interval, `wait_runners: 5`, the `toobig-` clan guard and the two
trees all come from `chezmoi` at `f1393870`, `home/dot_config/sase/sase_athena.yml:28–61`. The
worker is the external `bugyi_chop_toobig_split` entry point. The old bundled workflow is gone.

- **December 15.** Five retained hourly no-ops through 15:59 agree with the small backlog. A stale
  process was reported at 17:06. The 17:07 run (`20261215T170748_682797`) proposed one file, waited
  until 23:46 to start work and failed at 01:16 with a provider weekly usage limit.
- **December 16–21.** Run `20261216T011704_168413` (`toobig-bg`) found five. The first,
  `_sync_git.py`, failed at 01:19:02 with the same quota error. The next was eligible at 01:19:04
  with a recorded failed predecessor. Its runner then waited on that predecessor by name. Each of
  the four followers was archived as `WAITING`, with no run start and the previous name in
  `waiting_for`. Their dismissals occurred Dec 16 08:04, Dec 18 06:18, Dec 20 07:00 and Dec 21
  07:12. Each of the first three dismissals was followed within about two seconds by eligibility of
  the next file. After the last dispatch, the clan guard inhibited fresh work on
  `toobig-bg.test_plan_validate.0`. The run closed `action_failed` at 07:12 on Dec 21, almost 126
  hours after it began.
- **December 21.** Run `20261221T071255_464399` (`toobig-bh`) found 61 files. Its first five landed
  in `5a6cebd0d1`, `02541b8b7a`, `dae704a32d`, `5aeb092e6a` and `9430ae78df`. Those are exactly the
  five paths missing from the current 56. Unit 6, `statistics_pane_rendering.py`, failed at 10:12:37
  with `AgentArtifactGroupLookupUnavailable` reporting `newer_schema`, fallback and schema 40. Unit
  7 passed its predicate at 10:12:39, launched at 10:13:04 and was dismissed at 10:36:37 still
  waiting on unit 6. At 11:01 the batch still had **7 dispatched, 54 pending**, zero predicate or
  launch errors in its receipt, and no journal progress since 10:13. Two dispatched files still
  needed splitting. A successful dispatch does not establish that the file changed.

For reproduction, use `sase axe job list -j` and
`sase axe job run -n -L run_every 'toobig_split[sase]'`. The latter reported pending recovery and
launched nothing. Under the SASE state root, compare
`axe/lumberjacks/run_every/chops/toobig_split[sase]/runs/<run>.json` with
`typed_launches/axe-chop-<run>/launch_admission/{journal.jsonl,receipt.json,units/unit-N.json}`.
Match the timestamp from that unit's launch to `dismissed_bundles/202612/<timestamp>.json` if
dismissed. Use the journal and preserved status fields for chronology. A generic “DONE (dismissed)”
display and the initial one-launch summary both hide important distinctions.

## How the two waits interact

**The files need to run one at a time. They can succeed independently.** The implementation
expresses both.

1. In `bbugyi200/bugyi-chops` at `5828753`, `src/bugyi_chops/toobig_split.py:288–346,517–558` emits
   one proposal per path in scan order with `wait_on=prior_id`, a common clan, `@medium`, a Bash
   size predicate and `%auto #split_file`. It sets no deduplication key, so a path can be retried on
   a later scan.
2. SASE turns `wait_on` into a named wait in `src/sase/axe/chop_proposal_models.py:87–94`. The typed
   planner consumes that sibling wait as a logical dependency. Since SASE `40490f4b33` and sase-core
   `10fc781f` (December 12), local dependencies wait for the predecessor's whole session to settle.
   Failure is a terminal fact available to the predicate. See
   `src/sase/core/agent_launch_facade.py::next_admission_actions` and core
   `crates/sase_core/src/agent_launch/admission.rs::resolved_logical_wait_outcome`.
3. On dispatch, `src/sase/axe/_chop_typed_admission_dispatch.py:107–116,228–256,374–390` recovers
   the nearest launched ancestor from receipts and **adds a named wait back**. That runner waits for
   successful completion. A failed file, even across a skipped middle file, can park the next
   eligible file indefinitely. The two contracts are explicit in
   `docs/reference/automation/scheduler-jobs.md:215–233`,
   `docs/reference/macros/directive-syntax.md:436–448` and `directive-launch.md:127–142`.
4. A live coordinator holds recovery in `_chop_typed_admission_batch.py:190–207`. The routine
   processes recovery before new scans in `_lumberjack_tick.py:37–61,108–125`. After dispatch
   finishes, the active-clan guard can still inhibit a new run. Lowering the interval or forcing a
   scan won't clear pending recovery. Removing the guard risks overlapping edits.

The August repair (`plan:202608/restore_chop_wait_chains.md`, commit `fdd76b580a`) intentionally
restored named waits when logical waits released at launch. That prevented simultaneous edits.
December's change made settlement sufficient for ordering on this host and changed where the
undispatched tail waits. It did not create the success requirement. The quota incident exposed that
requirement. Keep it for genuine dependencies such as a documentation audit following an update. The
existing SASE tests in `tests/test_axe_chop_proposal_launch_clan_dispatch_wait.py` and `…_e2e.py`
correctly protect that behavior.

### Why the current run may still be stuck after dismissal

Unit 6's schema error is confirmed. The explanation for the subsequent lack of progress is a
**strong inference**. The detached coordinator started at 07:13 before core `e6fec6af` raised the
index schema from 39 to 40 at 09:41. It still mapped a replaced native library. The scheduler had
restarted around 10:43. The original coordinator was still alive at 11:01 and refreshing its
receipt. A fresh `sase agent index status` reported ready. The catalog also warned that its Python
schema list ended at 39. That warning alone cannot diagnose the coordinator.

I replayed only the saved state and next-action calculation, without applying any action. With the
current binding, the dismissed unit 7 resolved as failed and the next action was to check unit 8.
With the lookup wire's `forced_unavailability="newer_schema"`, fallback was truncated, the wait was
unresolved and there were zero actions. See core `agent_scan/index/lookup.rs::classify_index` and
`recover`, plus SASE `agent/launch_producer_settlement.py:106–129` and
`agent/launch_admission_engine.py:124–156` under `src/sase`. An incomplete lookup is retried. The
coordinator log was empty, so I cannot prove the precise branch the running process took. The older
December 16 incident predates this schema change.

## Which fix survives a failed predecessor?

I exercised SASE's real proposal planner, typed admission journal, Rust planner and AXE dispatcher
with temporary state, a fake workspace lease, actual size predicates and a capturing launcher. Three
synthetic files started at 701 newline bytes. I left A running, recorded its failure, then reopened
admission using a fresh dispatcher. I repeated with B missing. The fake launcher marked later
dispatched agents completed to inspect their prompts. It did not execute the runner's wait loop or
call a model.

| Job output                                             | While A ran       | After A failed                  | After A failed and B was missing      |
| ------------------------------------------------------ | ----------------- | ------------------------------- | ------------------------------------- |
| Current structured `wait_on`                           | Only A dispatched | B's prompt required A's success | C's prompt still required A's success |
| Bare `%wait` before each later predicate, no `wait_on` | Only A dispatched | B had no runner wait            | B skipped, C had no runner wait       |
| Explicit `%wait(unit=unit-N)`, no `wait_on`            | Only A dispatched | Same result as bare             | Same result as bare                   |

I also ran `build_result` on the real checkout, transformed the proposals in memory and validated
both versions. With 56 paths both produced 55 consecutive logical edges and zero diagnostics. The
number of dispatch metadata entries with a predecessor for named-wait restoration fell from 55 to
zero. The injected queue capacity stayed 5 in the three-file trials. The bare form avoids coupling
the plugin to internal unit numbers. It loses the runner-side named wait and its visible
relationship in history. Show the sequence and selected paths in the job report.

**Compatibility matters.** With the current Rust planner's `require_settled_waits` switched off in a
control experiment, all three bare-wait units dispatched while A was unfinished. The plugin declares
`sase>=0.17.0,<0.18.0` and locks 0.17.0. Athena's editable host reported `0.19.0+764.g0a1e0236c`
with core `0.46.13+14.g31f25a441`. The control simulates the old semantics. It is not a test of the
released 0.17 binary. A version check against 0.19.0 alone would miss the December change.

## Requirement adjustments and trade-offs

These are proposed changes to the existing behavior. The Bob task does not mandate any of them.

- **Separate ordering from success only for independent splits.** Keep one live split at a time, the
  clan guard, the per-file fresh-workspace predicate, unique names, model policy and normal failure
  accounting. A failed split must remain visible in the final action result and eligible on a later
  scan. A successful sibling must be able to land. Do not make the scheduler reinterpret every
  plugin's `wait_on`. A typed SDK option for settlement-only ordering becomes worthwhile if multiple
  jobs need it. Shared policy and wire validation would belong in Rust under
  `decisions:rust-core-required`.
- **Send a small, ranked batch.** Start with a configurable maximum of three on Athena. This is a
  trial value. The first five completions took about 143 minutes including waits, roughly 29 minutes
  each. At that pace 56 files would occupy a single chain for about 27 hours even without another
  failure. Three gives roughly a 90-minute window to pick up new work and limits wasted attempts
  during a provider outage. One file per hourly scan is simpler and safe as a fallback, but caps
  throughput at 24 per day even before failures. The inventory grew by 24 in one sampled day.
- **Give urgent paths the earliest slots.** `_target_rows` sorts a truncated display, while
  `build_result` iterates the original list. The 964-line test was #47 in the 61-file run. Sort the
  full deduplicated entries by known size descending then path, unknowns last, before selecting.
  Keep violation priority and include tests from the start. When fewer than three violations exist,
  reserve one slot for rotation among the remaining candidates if the same top files persist. An
  hourly offset over sorted remaining paths is a cheap first approximation, with no fairness
  guarantee under irregular scheduling. Track repeated selections and escalate persistent blockers.
  Report total, selected and deferred separately. Never use the ten-row display as input.
- **Keep the thresholds for now.** The scanner includes counts strictly above 700. The queued
  predicate intentionally admits exactly 700
  (`tests/test_toobig_split.py::test_condition_body_gates_at_configured_floor`). This one-line
  discrepancy cannot explain the backlog. Preserve that edge unless changing the contract
  deliberately. Retain `src/sase/macros/split_file.md`'s 500-line output target and import,
  monkeypatch and verification safeguards. Review whether splitting every informational file pays
  for itself once warning counts fall. A numeric target alone can encourage thin facades and
  unnecessary churn.
- **Keep verification and concurrency policy stable during diagnosis.** `wait_runners: 5` becomes a
  capacity threshold. It does not grant five split workers. Capacity delays are real, but the four
  dismissed followers were waiting on names. Increasing parallelism risks conflicting edits and
  competing checks. `Justfile:349–378,647–649,1020–1023` and both CI lint workflows already enforce
  the hard limit through `just lint`. Keep the current split macro's focused checks and
  `sase tool run check` in line with `decisions:guarded-recipes`, `decisions:check-full-is-explicit`
  and `decisions:ci-two-speed-split`. Restoring the size gate to every agent's checks would spread
  unrelated failures.

## Implementation and recovery order

1. **Prepare the plugin change.** Add an explicit opt-in in `bugyi-chops` job variables for the
   tested ordering and a positive batch limit. For example, use `vars.ordering: settled` and
   `vars.max_files: 3` as new plugin settings. Reject unknown modes and invalid limits. Keep the
   existing default for other installations. On unverified hosts wanting the fix, select one file
   only. Add a bridge test against an actual supported SASE/core pair with settled waits before
   enabling multiple files. Update the plugin's dependency range, lock, CI and README together when
   publishing support. Do not infer compatibility from the presence of `%if` alone. Athena's opt-in
   and limit belong beside `vars.trees` in the chezmoi overlay. Verify the script resolved by
   `sase axe job list -j` actually uses the updated plugin.

   In the opted-in branch of `build_result`, select the ranked entries first. The proposal loop can
   then use the current SDK.

   ```python
   for position, entry in enumerate(selected):
       prompt = _admission_prompt(entry.path, min(limits))
       if position:
           prompt = "%wait\n" + prompt
       result.propose(
           prompt,
           target.workspace,
           proposal_id=f"split-{_path_digest(entry.path)}",
           agent_name=_agent_name(entry.path),
           clan=CLAN_TEMPLATE,
           clan_summary=clan_summary,
           model=PROPOSAL_MODEL,
           wait_on=None,
       )
   ```

   This assumes a single local target, no pre-plan deduplication of the first member, one unit per
   proposal and an active typed predicate. Keep those invariants under test. Reconsider structured
   ordering if the job gains filtering, project fan-out or remote dispatch.

2. **Handle the saved batch explicitly.** Recheck the latest run, pending manifest, active work and
   journal immediately before any intervention. An upgrade leaves the old prompts in the durable
   bundle. If the same generation is still stuck and there is no valuable active work, arrange
   operator-approved cancellation of that specific clan's remaining intent after preparing the
   replacement. The documented TUI clan-container kill routes through
   `src/sase/axe/_chop_batch_recovery_cancel.py::cancel_chop_batches_for_clan`. It can also kill
   live members. If the container is gone, use a reviewed maintenance operation scoped to routine,
   job, verified clan and generation through that same backend, checking the matched run first.
   Preserve bookkeeping for launched members, verify retirement and absence of a live owner, then
   dry-run and allow one fresh scan. Killing a member, restarting the scheduler or editing state
   files is unsuitable. No cancellation, restart or configuration change was made in this
   investigation.

3. **Guard against another silent stall.** Compare journal progress with actual activity. Expose the
   oldest unresolved unit, blocker, last transition and remaining count. Alert once when a terminal
   predecessor still has a parked successor, or when the same incomplete schema lookup persists
   across several polls. Distinguish active sessions, capacity waits and missing evidence. For a
   permanent schema mismatch, test a controlled exit between dispatches and recovery by a compatible
   coordinator using the same request, digest and receipts. Preserve single ownership and fail
   closed on ambiguous dispatch. Never convert unknown state into success. Avoid elapsed-time kills.
   This hardening is separate from the plugin repair.

4. **Prove the outcome.** Extend `tests/test_toobig_split.py` with a live A, failed A, missing B,
   successful C, all-skipped scan, first-survivor clan promotion, duplicate basenames, hard-limit
   exit 1 with output, scanner failure, ordering and overflow. Check both logical edges and captured
   runner directives. Restart between dispatches and verify no duplicate launch. Require an
   aggregate failure for failed A, a landed C and later eligibility for A. Test schema drift and
   cancellation with SASE's existing `tests/axe/` recovery fixtures. For the first 24 hours compare
   dispatched, started, skipped, failed and landed counts with new arrivals and the oldest remaining
   warning. Verify that the next due scan runs after the batch settles without a manual dismissal.
   Treat any newly parked success wait between split files as a failed rollout. Fall back to one
   proposal per scan and preserve the guard.

## Recommended solution

**Fix the plugin first, recover the saved batch once, and keep the shared success-wait contract
intact.** Enable bare typed waits on a verified Athena runtime, initially send up to three ranked
paths, and use one path per scan where settlement cannot be guaranteed. Prioritize the 17 warnings,
verify that a failed file no longer strands a healthy successor, and separately make persistent
index incompatibility visible and recoverable. Revisit capacity or the informational threshold only
if fresh scans still show arrivals outpacing useful splits.
