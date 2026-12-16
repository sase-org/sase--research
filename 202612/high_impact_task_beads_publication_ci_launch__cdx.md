# Twelve SASE fixes for one sequential epic

Independent ranking by cdx · 16 December 2026 · SASE `9e7f0e4305`

**Start by keeping private files in their intended destination. Then restore the signal
from Master Gate before changing launch behavior.** I recommend 12 ready tasks in nine
phases. The last phase fixes the direct launch path only after the coordinator it can
route to handles fan-out and producer settlement correctly. The epic lander owns
independent verification and closure of all 12 source tasks.

## Work order

Read down the table, including within a shared phase. Make the first phase's
`depends_on` empty and give every subsequent phase exactly the preceding phase ID as its
sole dependency. Phase IDs below are suggestions for the planner, independent of the
existing task IDs.

| Rank | Task       | Phase ID         | Why it earns this position                                                                                                                                   |
| ---: | ---------- | ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
|    1 | `sase-1xj` | `archive`        | A clean checkout can still publish a previously committed private capture. Once sent, a later deletion cannot retract its history.                           |
|    2 | `sase-1xr` | `attachments`    | A push scoped to another project's bead can promote files from the caller's project. Reads and note corrections can also hit the wrong store.                |
|    3 | `sase-1xs` | `ci-compat`      | Five of five sampled pushes fail the real sharded xdist test. The same scheduler serves the contention suite.                                                |
|    4 | `sase-1yg` | `ci-compat`      | Five of five fail before the coordinated-writer test can prove unique child IDs on Python 3.12.                                                              |
|    5 | `sase-1xt` | `ci-compat`      | Five of five fail a help-format assertion. Small, certain repair in the same interpreter matrix.                                                             |
|    6 | `sase-1vj` | `ci-isolation`   | Three of five fail cancellation. The supposed flake has a reproducible test order and a specific leaked function.                                            |
|    7 | `sase-1xd` | `republish`      | One transient publication failure can permanently suppress a question or plan that requires a human.                                                         |
|    8 | `sase-1y1` | `swarm-projects` | A project branch with a model sends work to home and drops part of the requested swarm.                                                                      |
|    9 | `sase-1y2` | `swarm-projects` | Nested swarms lose an explicit inner project. Same expansion path, separate regression test.                                                                 |
|   10 | `sase-1y3` | `typed-fanout`   | A conditional launch can show one model for review and build a different, malformed payload. Repeats disappear.                                              |
|   11 | `sase-1xm` | `settlement`     | Typed dependents can run before the producer's epic closes or treat a recoverable hijack as failure.                                                         |
|   12 | `sase-1xz` | `direct-waits`   | Direct launches silently discard process and unit dependencies. Enabling more coordinator traffic before ranks 10–11 would expose their bugs to new callers. |

Phase sizes I would use, in order, are medium, medium, medium, small, medium, medium,
medium, large and medium. The isolation fix is smaller than its original estimate given
the reproduction below. Settlement deserves explicit design work because the wire,
persistence and per-consumer policy interact. Use
`docs/reference/work-units/plan-format.md` for the phase fields. Keep shared phases
serial internally. Use the normal epic land agent and avoid launching the individual
tasks separately.

## Evidence and selection

I screened all 524 active tasks with `sase bead list -t task -n 0` (511 ready, 10 open,
three snoozed), checked the shortlist against `sase bead ready`, and used audited
`sase bead read` for the detailed evidence. All twelve were ready and unblocked. I
screened active plan and phase titles, then checked likely overlaps against bead details
and recent commits. This is a snapshot, so recheck ownership at planning and landing.
Prior epics `sase-1xe` and `sase-1xx` are closed. Their follow-ups still reproduce.

I weighted hard-to-reverse effects first, then frequency across users and pushes, silent
failures, strength of evidence and cost to prove a fix. I used dependencies to break
ties. Repeated reports alone can reflect how often a test runs. The cutoff keeps the
round to two publication fixes, the recurring push failures, one lost decision and one
connected launch path. The scope excludes broad rewrites, host rollout and a promise to
turn all scheduled CI green.

### 1–2 · Keep data in scope

**1. Archive history.** In `src/sase/agents_sync/prompt_archive/`,
`archive_objects.py:61` lists untracked objects and `protection.py:574` looks at
worktree status. In a mock Git run of `git_sync_transaction._sync_project_transaction`
with a clean synthetic object, a public destination prober and one ahead commit, I
observed zero visibility probes, no new commit and a push request. The trace queried the
ahead count without inspecting the outgoing blobs. This establishes a missing check. I
found no evidence here of an actual disclosure and sent no files.

Put the check immediately before publication, against the actual outgoing history after
any rebase. Check every newly reachable archive object, including one added and removed
before HEAD. A tip diff misses that case. Reuse the capture audience rule in
`crates/sase_core/src/note_attachment/capture.rs` and the existing text protection.
Withhold unverifiable content, preserve the local copy and give a value-free diagnostic.
Check full sync and retry (`git_sync_transaction.py:171,391`), queue drain and retry
(`_commit_publication_transaction_{engine,retry}.py`), direct archive publication
(`prompt_archive/publish.py:255`) and the repair and migration push paths. A
staged-files-only patch leaves ahead-only pushes exposed.

**Lander proof.** Extend `tests/agents_sync/test_capture_privacy_pending.py` with
disposable local remotes. Test clean-but-ahead, add-then-delete, new clean payload on
top, and retry after rebase. Inspect history reachable from the remote, preserve local
bytes and ensure blocked work is never acknowledged as published. Test verified private,
already-public, unknown visibility and ordinary clean cases. No live push or history
rewrite is needed.

**2. Project-scoped attachments.** `src/sase/bead/cli_attachment.py:455–504` passes the
selected bead's digest filter to the outbox drain but omits it from promotion.
`attachments/upload/protocol.py:578` opens an unqualified read view. With a fake local
store, a current-project note and a different destination key, `promote_local_only` made
one put to the other mock store. Pass the resolved bead context and digest scope through
both operations. Also fix `attachments/fetch.py:118` (discovery with `None`),
`upload/discovery.py:56` (role lookup from cwd) and `upload/secret_scan.py:123–182`
(unscoped read and mutation). Preserve the public clone guard.

**Lander proof.** Extend `tests/test_bead/test_attachment_project_key.py` with A as cwd,
two beads in B, different roles, one digest shared across projects and distinct
local-only files. Cold fetch, targeted push, background drain and descriptor narrowing
must use B's policy. Assert no A bytes, outbox writes or edits and no promotion of B's
unrelated bead on a targeted push. Repeat with B unavailable. Leave the separate
public-upload behavior of `sase-1xq` unchanged.

### 3–6 · Make the per-push test results useful again

I checked failed job logs for five consecutive commits. Ranks 3–5 failed together in
**all five**. The cancellation test failed three times. In aggregate the four selected
tests account for **18 of 19 failed test occurrences** in this sample. This counts
failed nodes, excluding a separate lint failure on the oldest commit.

| Master Gate run                                                         | Other failures beyond ranks 3–5 |
| ----------------------------------------------------------------------- | ------------------------------- |
| [9e7f0e4305](https://github.com/sase-org/sase/actions/runs/49807639814) | `sase-1vj`                      |
| [a7bc52cf64](https://github.com/sase-org/sase/actions/runs/49800484973) | Link-follow test, `sase-1zf`    |
| [3d92f8a70f](https://github.com/sase-org/sase/actions/runs/49728948673) | None                            |
| [fa5ebf84b5](https://github.com/sase-org/sase/actions/runs/49719176871) | `sase-1vj`                      |
| [0263557d84](https://github.com/sase-org/sase/actions/runs/49719046258) | `sase-1vj` and lint             |

**3. Shard scheduler.**
[Job 153456400344](https://github.com/sase-org/sase/actions/runs/49807639814/job/153456400344)
installed pytest-xdist 3.9.0. Its extra collection argument breaks the two-argument
override in `tests/_contention_shards.py:90`. The workspace and lock use 3.8.0. Support
both callback shapes and forward group metadata where supported. Keep crashed-worker
replacement shard-specific. Run `tests/test_contention_shards.py` against both versions,
including the real ten-test subprocess and the mismatched replacement case.

**4. Writer test.**
[Job 153456400439](https://github.com/sase-org/sase/actions/runs/49807639814/job/153456400439)
matches my reduced subprocess probe. Calling `communicate` after closing piped stdin
raises `ValueError` on 3.12.11 and succeeds on 3.14.7. In
`tests/test_bead/test_beads_db_single_owner.py:448–466`, keep the all-writers-ready and
send-all-GO barriers, detach each closed stdin reference before collecting, and preserve
timeouts and diagnostics. Re-run `test_coordinated_writers_keep_unique_child_ids` on
both versions with all identity assertions intact.

**5. Help rendering.**
[Job 153456400213](https://github.com/sase-org/sase/actions/runs/49807639814/job/153456400213)
and local argparse probes show `-p FILE, --plan FILE` on 3.12.11 and `-p, --plan FILE`
on 3.14.7. In `tests/test_agent_escalate_cli.py:53` check the rendered option rows for
both aliases, metavars and ordering. Change the position checks too, since `-p,` is also
version-specific. Verify JSON, plan, questions and reason on both interpreters.

**6. Cancellation isolation.** That same job reads a missing launch request under
`test_real_preview_and_continua0`, another test's directory. Run these nodes in one
fresh interpreter, then reverse them in another.

```sh
.venv/bin/python -m pytest -q --tb=short \
  tests/test_agent_hijack_recover_preparation.py::test_real_preview_and_continuation_are_prepared_before_cas \
  tests/axe/test_axe_chop_batch_process_recovery.py::test_typed_clan_kill_after_pause_stays_cancelled
```

On 3.14.7 I got two passes and one failure in that order, three passes reversed. At the
start of cancellation, `direct_typed_launch.sase_subdir` still pointed to
`tests._agent_hijack_recover_helpers.Flow.__init__.<locals>.<lambda>`. Restoring that
one binding in memory made the failing order pass 3/3. `Flow` patches the shared
function at lines 265–270, then `_recovery_admission_dispatch.py:38` imports a module
that binds it for the life of the interpreter. Prefer a fixture-local `SASE_HOME` over
patching that global function. Check similar hijack fixtures. Require both test orders
unmodified, durable cancellation, one receipt and no relaunch. Keep the missing-request
error.

For these four tasks the lander should match each exact test name to a passing hosted
job on a containing revision or reproduce the CI combination locally. Shard numbers
move. An unrelated failure still needs reporting, and a green 3.14-only run gives
insufficient evidence.

### 7 · Restore a withheld human decision

**7. Escalation replay.** I used the offline question fixture in
`tests/test_escalation_republish.py` and injected one `OSError` into
`sase.gate_turn.transaction.create_gate`. Across three calls to `publish_boundary` 60
simulated seconds apart, the creation function ran once. Two subsequent calls raised
`GateTurnError`. One failed member remained without a bundle, with zero notifications.

`agent/_escalation_publish_orchestrator.py:51–90` reuses the incident-derived ID.
`gate_turn/transaction.py:274–293` correctly refuses to reuse a terminal unpublished
member. Preserve that identity check. After checking for an existing bundle, durably
claim a bounded retry under a distinct attempt ID for a proven failed, unpublished
member. Reuse that attempt across crashes. On exhaustion deliver one actionable inbox
fallback carrying the original decision and reason. Keep pending and already-visible
adoption idempotent. This is delivery recovery under `decisions:escalation-floors`, with
no new model escalation.

**Lander proof.** Repeat the fault for questions, tale and epic plans. Race reconcilers
and restart before and after publication. Verify exactly one visible decision, preserved
draft and origin, no repeated launch, and bounded rows with a visible fallback on
persistent failure.

### 8–12 · Preserve project, prompt and dependency intent

I used the isolated home and macro catalog in `tests/_stubbed_launch_helpers.py`,
`plan_launch_slots`, and the typed planner. These are planning and fixture observations.
No live agents or remote processes were launched.

**8–9. Project inheritance.** Define `#pair` as two segments, `one` and `two`. The
control `%{+sase | +bob-cli} #pair` correctly plans four slots. Adding branch models
with `%{+sase %m:opus | +bob-cli %m:sonnet} #pair` yielded only three, with the last in
home. Separately, `+sase #team` where team expands to `prep` then `+bob-cli #pair`
yielded sase, bob-cli, home.

- For `sase-1y1`, `agent/project_axis.py:161` gives up on a branch containing multiple
  tokens. Recognize one project plus supported directives structurally. Preserve branch
  assignments in complete copies, or reject unsupported combinations before any spawn.
  Keep the existing leading-directive semantics.
- For `sase-1y2`, normalize a single inner tag before recursive inheritance in
  `agent/macro_swarm.py:228–309`. Respect explicit inner overrides and protected text.
  Require sase, bob-cli, bob-cli for the nested case.
- In `tests/test_launch_slots.py`, compare preview with stubbed launches and approval
  for each case. Verify projects, models, slot count, distinct names, existing
  side-by-side tags and ordinary home defaults. Record each task's proof separately.

**10. Typed fan-out.** With an active `%if::` bash fence containing `true`, then
`%{%m:opus | %m:sonnet} do x`, the single preview slot showed opus, while the typed unit
held sonnet and `%{ | } do x`. Replacing the alternation with `%r:2 do x` gave one unit
with no repeat. Prefer an explicit preflight error for unsupported combinations this
round. Detect them before lossy unit construction.
`launch_request_planning.needs_typed_admission` returns early for typed directives, and
a count comparison after collapse cannot detect them. Preserve already supported project
splits and separate valid segments. Verify direct and approved launches, macro-generated
variants, inert examples, process siblings and zero side effects on refusal. Use one
consistent rule for what the preview shows and what can run.

**11. Typed producer waits.** At core pin `b2b07fc402`,
`agent_launch/plan_resolution.rs:107–149` arms epic following. In my probe the raw Rust
binding returned `wait_for_epics_of=['planner']` for both an external planner and a
same-plan named producer. The Python round trip dropped the field while retaining the
digest. `src/sase/core/agent_launch_wire_records.py:240` and
`agent_launch_wire_from_dict.py:213` omit it. A simulated completed, sessionless
hijacked producer separately yielded `succeeded=False, outcome='failed'` in
`launch_producer_settlement.named_agent_settlement`.

Preserve the field through serialization and restart. Resolve hijack recovery and
launched epics using the existing wait semantics in
`docs/reference/macros/directive-launch.md:179–211`. **Test two consumers of one
producer with opposite follow policies.** Python's
`launch_admission_runtime.resolve_wait_facts` deduplicates by target, and Rust
`agent_launch/admission.rs:204,616–683` also keys facts by target. A blanket delay on
the producer breaks the opted-out consumer. Apply the policy per dependent. Exercise
this across restart in `tests/test_launch_admission_settlement.py`, plus successful
successor, actual terminal failure, explicit turn and plan-row waits, and old records
with the field absent. Keep the documented remote exception (`sase-1xl`) separate.

**12. Direct waits.** `main/query_handler/_launch.py:310` and
`agent/direct_typed_launch.py:196` only route active if/proc constructs. The approved
path already recognizes wait-only admission
(`docs/reference/macros/directive-syntax.md:410–446`). In
`tests._agent_names_extract_fixtures.run_extract`, direct `%wait(proc=build)`,
`%w(proc=build)` and `%wait(unit=unit-1)` yielded no wait fields, while `%wait:build`
recorded both the producer and epic follow. Use the protected directive scanner, align
direct classification, preview and the agent-only guard, and route valid waits through
admission. Refuse an invalid logical ID or unsupported combination before spawn. Test a
two-segment producer and consumer, external process, alias, macro, fence and disabled
region. Verify zero early starts, exactly one release after settlement across
coordinator restart, and unchanged ordinary waits. Avoid routing plain swarms through
typed admission (`sase-1xy`).

## What to leave out

- Treat `sase-1ot` as separate, urgent owner-led work. The historical scan's 27 hits
  require private triage and human rotation decisions. The bead records a prior approval
  in principle and a separate execution gate. No live credentials were inspected here.
  Rank 1 prevents future publication and cannot close that incident.
- Give `sase-1wh` a dedicated privileged-input review. Local executable review in
  `src/sase/sudo/models.py:367` and the gateway runner's argument handling still warrant
  attention. Agree on the reviewed-input guarantee across the manifest and runner before
  treating a UI warning as a complete fix.
- Avoid duplicating `sase-1qj` while `sase-1yx.2.1` integrates reboot recovery. Its
  closed first phase and recent commits already address this path. Its accepted-command
  failure phase covers a different point from rank 7, which fails before a gate is
  published.
- Next candidates are `sase-1ya` (my repeat probe generated a wait on nonexistent
  `audit.1`), `sase-1yj` (atomic writer migration across many callers) and `sase-1wo`
  (launch latency needs a fresh profile). Give those distinct acceptance work. Keep the
  high-report-count flakes outside this slice unless they recur on the integration
  revision.

## Landing contract

1. Re-read each selected bead and check the current base before editing. Workers record
   the failing case, fix revision, focused tests and remaining risks on their own phase
   beads. They leave the 12 task beads open for the lander. Record discovered work as
   `PROPOSED FOLLOW-UP:` on the phase.
2. Follow `decisions:rust-core-required` for shared rules. Keep filesystem, Git and
   process observation in Python. For changed Rust behavior, test the core, PyO3 binding
   and Python adapter together, then verify the landed core commit is an ancestor of the
   SASE pin. The linked checkout inspected here was `6f5a6e26ca`, ahead of the pin with
   no diff in the launch module.
3. The lander verifies the integrated tree, checks that each fix is actually present and
   reruns the evidence above. Record `sase tool run check` for each changed code
   repository and the matching Master Gate evidence. Follow
   `decisions:check-full-is-explicit`, `decisions:ci-two-speed-split` and
   `decisions:triage-annotates-does-not-change-exit-codes`. A known failure still has a
   nonzero result.
4. Close each proven task individually with
   `sase bead close <id> --note "<revision, reproduction before and after, test or run evidence>"`.
   Re-read to confirm closed/done. If evidence is missing, leave that task open and
   resolve the gap. Check phase notes, descendants and all 12 resolutions before closing
   the epic. Closing a parent never closes the standalone tasks.

This is an independent research recommendation. No production code or bead status
changed.
