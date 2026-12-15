# When a coder finishes without a commit

Independent research by cdx for `sase.md#^coders-must-commit-or-var` · 2026-12-15

**Decision in brief.** Make the host explain every successful coding assignment that produced no
implementation commit. A planned verification phase can carry its explanation in the approved
plan. Otherwise the finishing coder should set `NO_COMMIT_REASON`. Put an unexplained miss
beside the completion status, even when the agent never asked for final context. Start with a
warning. A failed run would change scheduling and recovery behavior to solve a visibility
problem.

The most useful case to catch is a phase that calls `sase bead close`, leaves a clean checkout,
and reports success. A check for open beads misses it. The default phase prompt explicitly tells
workers to close their bead (`src/sase/default_config.yml:2558–2589`). A count of all commits
may see the system's own bookkeeping and give it credit. The reviewer's question is simple.
**Where is the change, or why was none needed?**

## What I verified

I read the named task with Bob's read-only task query. It asks for one or more commits or a SASE
variable from selected agents, a per-phase opt-out for commands or verification, instructions
for authors, and an assessment of a finalizer. The stated goal is visibility. It does not
specify which other workers count, what to do about handoffs, or whether a miss must fail a run.

I traced SASE at `7c70d5767e` and sase-core at `1b653ffc`. The host's CI pin was `3fcd576d58`.
The diff from the pin to the inspected core contained only Cargo files and changelogs. The CLI
and local test environment used `sase-core-rs 0.46.6`. Paths below are relative to SASE unless
prefixed with `core/`, which means `crates/sase_core/src/` in sase-core.

| Reproducible check                                                                                                                                                                                                                                 | Observation                                                                                                                                                                                                | Design implication                                                                                                                      |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| In a temporary directory, use `tests/finalizers_protocol_harness_test_helpers.py` with an empty dirty set, default plan, `agent_session_role=code`, mocked provider and no submission. Vary the variable between absent, empty and an explanation. | All three gave `submission_required=false`, zero recovery calls and one successful cycle with empty attempts, evidence and diagnostics.                                                                    | Today's clean path cannot distinguish a missed task from a verified no-op.                                                              |
| Write sample values through `set_agent_output_variables` and read them back.                                                                                                                                                                       | Boolean, integer, list, null, empty and whitespace-only strings all round-tripped, as did ordinary text.                                                                                                   | Validate a reason as text. Key presence and generic truthiness both fail.                                                               |
| Run `sase plan validate <fixture> -j` on a valid single-phase epic, then add one candidate key at a time.                                                                                                                                          | Baseline exited 0. Both `expect_commit: false` and `no_commit_reason: Run the integration suite` exited 1 with `unknown-key` on that phase field.                                                          | An instruction-only rollout cannot introduce either field.                                                                              |
| Convert synthetic ledger rows with `_landing_marker_fact`, then call Rust's `assess_repository_landing_proof` for the same repo and run.                                                                                                           | With a SHA and no attempts, both `create_commit` and `sdd_commit` returned landed. Wrong run, no SHA, unpushed, superseded and mismatched operation were rejected. A bound prepared executor was accepted. | Reuse the identity and retry rules. Preserve the method separately before conversion. This proof was designed for a different question. |

**44 existing tests passed** in 16.30 seconds. I ran the clean and empty-selection cases in
`tests/test_finalizers_protocol_harness.py`, the basic, retry and multi-repository commit
reconciliation files, staged declaration and prepared bridge coverage, the green no-model and
completed-receipt replay cases in `tests/monitor/`, and normalized epic phase validation. These
are baseline tests and controlled probes. They establish the gap and edge cases, without
estimating how often real coders miss work or testing a proposed implementation.

## Requirements I would change

1. **Expect a result per coding assignment.** Start at a host launch that actually assigns
   implementation. Follow only its explicit successors until it finishes. A source turn may hand
   edits to a monitor, or commit before handing verification to a clean successor. Counting
   separately per turn produces false alarms in both directions. Counting the entire session
   lets an unrelated earlier commit excuse a new assignment.
2. **Require an explanation from the agent, but warn on omission initially.** Keep unexplained,
   explained and planned cases visibly distinct. A valid explanation is an accountable
   statement, never proof the work is correct. A warning leaves a possible missed task marked
   successful, so dependencies can still proceed. That is the principal cost. A blocking release
   rule needs a separate decision about dependency release and already-closed beads.
3. **Use one reason-bearing phase field.** A bare Boolean permits silent opt-outs. A short
   explanation is reviewable and can be shown verbatim when the phase finishes. A planned
   exemption has a different author and time from a runtime explanation. Keep them separate.
4. **Honor the selected delivery method.** Count an attributable host commit in any obligated
   checkout, including linked-only work. A PR needs its underlying commit. A requested proposal
   with a host-verified saved diff is a separate successful delivery, visibly labeled as a
   proposal. It grants no bead-close authority. Counting only the primary repo penalizes
   legitimate cross-repository work.
5. **Keep the first cohort narrow.** Include approved implementation coders and direct epic
   phase workers. Exclude planning, feedback, research, landers, native helpers, generic ad hoc
   runs and standalone task workers by default. A task that actually launches an approved coder
   enters there. Consider other explicit launch intents after measuring misses. Phase size
   controls planning, never exemption.

There is a real incentive problem. A hard requirement rewards trivial edits, empty commits and
boilerplate excuses. Even a real commit may address only part of the request. Showing the reason
beside the outcome helps a reviewer triage. Git normally rejects an unchanged single-parent tree
and its post-commit hook runs only after a commit exists. Neither forcing empty commits nor a
Git hook addresses this case. See [Git's commit options](https://git-scm.com/docs/git-commit)
and [post-commit hook semantics](https://git-scm.com/docs/githooks#_post_commit).

## Where the host should decide

**Use the finalizer's evidence, then decide at completion.**
`src/sase/finalizers/declaration_store.py:268–343` derives repository obligations from dirty
state. `commit_execution.py:627–666` permits clean success without a declaration, after safety
checks. The shipped `src/sase/default_config.yml:2220–2229` selects `builtin@commit` by default
with no required instance. `%final:none` can yield an empty successful aggregate. A new
selectable finalizer would have to address that bypass, order, retries and eligibility for
prepared completion. The controller can run commit again after another executor dirties a tree.
Its no-model path rejects providers outside the built-in set
(`controller_run.py:208–271, 375–399, 496–519`). An `after: [commit]` executor has no guarantee
it is seeing the final result.

A prompt alone cannot catch an agent that missed the prompt. A new required manifest for every
clean run would invoke declaration recovery on a path that is intentionally cheap. A check in
`sase bead close` would run before host commits and miss coders without beads. Failed-close
recovery explicitly skips clean runs with no obligations
(`src/sase/finalizers/failed_close_recovery.py:17–30`). Turning a miss into a finalizer failure
would not reliably undo the close. It can also hold a staged handoff before the successor that
would finish the job.

The relevant contracts are `decisions:host-owned-completion`,
`decisions:handoffs-end-through-host-completion`, `decisions:single-turn-agents`,
`decisions:helpers-return-roots-declare` and `decisions:rust-core-required`. The model supplies
judgment. The host owns commits, outcome evidence and continuation. A coding expectation must
never change dirty repository obligations, typed deferral adjudication, prepared verification,
close authority, claim release or escalation budgets.

## How to implement it

### 1. Capture intent once at launch

Record a compact, host-authored `commit_expectation` with the project and origin run identity,
source (`approved_coder` or `epic_phase`), optional phase bead ID and approved waiver. Use
existing run identities, never display names. Keep an explicit inactive state for phase
planners. Resolve the actual commit method from the host's workflow. Do not manufacture a new
selector or let an output variable change the expectation.

| Entry point                            | What to do                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| -------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Plan gate approval                     | `src/sase/plan_gate_turn/create.py:300–320` distinguishes `code` from feedback. Stamp the selected coder branch as it spawns through `gate_turn/followup.py:115–139` and `turns/followup_records.py:39–75`. Both `approve` and `approve+commit` launch a coder. The latter also archives a plan, which earns no coding credit. The approved prompt builder in `axe/run_agent_exec_plan_accept.py:599–648` writes “Implement it now” directly. Editing only the coder macro misses this path. |
| Direct approval, recovery and fallback | Stamp `src/sase/main/plan_direct_approval_launch.py:63–95` at the common launch function, including standalone placements. Cover any in-process `SuccessorRequest` path as well. A manually attached suffix can map to role `code` (`agent/_agent_session_attach_resolution.py:298–309`), and a monitor successor can inherit that role. Treat it as supporting evidence only.                                                                                                               |
| Epic work                              | Use `src/sase/bead/work_env.py:20–60` per assignment. Only phases get `phase_bead_id`. `work_prompt.py:104–106, 216–218` adds `#plan` for large and xlarge. Carry phase intent through those planners, activate it at their approved coder, and give child epic phases their own decisions. The lander is separate.                                                                                                                                                                          |
| Manual `#coder`                        | Teach the bundled macro the same convention. For mechanical coverage, stamp a resolved built-in invocation if the expander can identify it reliably. Otherwise disclose manual launches as outside the first cohort. A text search also matches examples and shadowed macros.                                                                                                                                                                                                                |

Consume the launch stamp into run metadata before invoking the model and clear the environment
value for unrelated children. Preserve it on refresh, resume, retries and same-work handoffs.
Review `src/sase/axe/run_agent_directive_metadata_{inputs,preserved}.py` and
`run_agent_helpers_artifacts.py:258–289`. The latter copies a selected list of **truthy**
fields. A raw `false` exemption added to this loop disappears. Use an explicit object. A new
assignment starts fresh even in an existing session. For retries in the same artifact directory,
record the attempt ID alongside writes to this key or archive and clear only this key at retry.
`src/sase/axe/run_agent_exec_attempts.py:78–122` rotates finalizer results but leaves
`agent_meta.json` in place. A failed attempt’s reason should never satisfy a later one.

### 2. Make the waiver durable

After schema support lands, a verification phase that depends on `implement` could use this
entry.

```yaml
phases:
  - id: verify
    title: Verify the deployed build
    depends_on: [implement]
    size: small
    description: Run the smoke suite and record the result in the phase note.
    no_commit_reason: Verification only. Report regressions to the lander.
```

Omission means expected for coding phases. Accept an explicit nonblank single-line string on a
phase only, for example bounded at 500 characters. Reject booleans, null, lists, blank and
oversized values. Display the reason in approval and launch previews, and on the phase bead. A
waiver permits a clean finish. If a fix is made, normal host completion still commits it.

Follow the existing `size` route through `core/plan/validate.rs` (`PlanPhaseWire`, field specs,
validated keys and normalization), `src/sase/sdd/plan_validate.py` and `plan_decisions_wire.py`.
In `bead/epic_from_plan.py:170–191`, the exact phase spec and newly allocated bead coexist.
Persist the waiver there through the create facade, `core/bead/mutation/`, `IssueWire` and its
raw decoder, the creation event and read model. Check cache versioning and include the field in
both work-plan input paths, `core/bead/work.rs` and Python `bead/work_plan.py`. Use a
default-absent field with absent values omitted on serialization. No general bead-edit option is
needed.

This is the main cost of the waiver. The phase slug to bead mapping is local to creation.
Restarts schedule from stored issues, skip closed phases and regroup open phases by dependency
wave. Matching a live plan by position, free-text description or a numeric ID suffix is fragile.
Storing the approved value once also prevents a later plan edit from quietly changing the rule.
Old plans and existing phase beads need no rewrite. Upgrade readers before allowing authors to
use the new field.

### 3. Separate commit proof from the agent's explanation

Implement a small pure reducer in `core/finalizer/` with a PyO3 binding and round-trip tests.
Python gathers the existing facts and renders its result. Update the host's
`sase-core-revision.txt` after the core change. Keep ordinary landing proof semantics intact.

- Gather the settled aggregate, selected provider identities, host repository and operation
  records, and raw `commit_results.json` rows.
  `src/sase/workflows/commit/commit_tracking.py:137–196, 307–441` records method, run, checkout,
  SHA and publication information. `commit_result.json` is a singleton.
  `axe/run_agent_helpers_state.py:103–135` drops operation, push and supersession fields when
  summarizing. `finalizers/commit_repair_markers.py:49–94` emits flat evidence without method or
  run ID. None alone answers the question.
- Match the successful host stitch to its normalized checkout and assignment run, including a
  bound monitor executor. For `create_commit` or `create_pull_request`, require a real commit
  SHA and existing landing checks. Exclude machine reconciliation such as `sdd_commit`,
  unrelated runs, superseded rows and unresolved push failures. Reuse
  `core/finalizer/landing.rs` for run, repository and attempt coverage **after** selecting the
  right operations. Its input currently loses method in
  `_failed_close_recovery_assess.py:223–242`. Keep the new method filter local to this feature.
  A checkpoint resume can prove delivery even if the last cycle did no work.
- Preserve a compact positive fact once proven. Do not depend on the final live context still
  listing repositories after they became clean. An accepted declaration, a close, an empty tree,
  a new HEAD, a carry record or a prepared intent is insufficient evidence on its own. A
  successful requested proposal needs its own verified proposal record. Never infer a SHA from a
  PR URL or diff filename.
- Read `output_variables.NO_COMMIT_REASON` from the finishing agent's own `agent_meta.json`
  through `src/sase/core/agent_output_variables.py:42–75`. Accept a trimmed string with visible
  text, within the existing variable limits. Give examples of concrete evidence. Reject other
  types for this rule, without changing generic variable syntax. Keep ambient environment,
  historical selectors and predecessor reasons out. For a prepared finish, bind the creator's
  explanation to that intent because the monitor has no model. A recovery agent must explain its
  own clean finish.

### 4. Decide once when the work actually ends

Use the same assessment for the ordinary runner and the prepared monitor. For example, a coder
commits, then starts a monitor to run checks. A clean follow-up inherits the proven commit and
generates no warning. If instead the coder carries uncommitted edits, the follow-up inherits an
outstanding expectation. A new coding request in that session inherits neither.

| Facts at settlement                                                             | Result and user-facing treatment                                                                                                                                                                  |
| ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| No assignment, skipped repeat, workflow launched no agents, planning only       | Outside scope.                                                                                                                                                                                    |
| Failure, kill, cancellation, held handoff, upheld deferral or existing recovery | Preserve the existing result and its diagnostics. No duplicate warning. A reason cannot rescue failure.                                                                                           |
| A verified continuation is taking over                                          | Pass origin, phase waiver and any proven delivery forward. Carry or prepare alone leaves the decision pending.                                                                                    |
| Terminal success with qualifying commit or requested proposal                   | Show the delivery. A simultaneous reason is redundant. Never let it suppress the commit.                                                                                                          |
| Terminal success with only approved verification work                           | Show “No commit planned” and the approved reason in detail.                                                                                                                                       |
| Terminal success with no delivery and a valid run reason                        | Show “No commit” and the explanation beside the result.                                                                                                                                           |
| Terminal success with no delivery and absent or invalid reason                  | **Warn once** with the assignment and phase, for example “Expected a commit for verify-42. No implementation commit or NO_COMMIT_REASON was recorded.”                                            |
| Selected commit provider absent, or contradictory or unreadable evidence        | Show “Commit check unavailable” with the cause. Do not silently pass or accuse the worker. A missing ledger on a verified clean run with no attempts is normal and goes through the reason check. |

Use `src/sase/axe/run_agent_exec_finalize.py:320–411` after outcome and handoff classification,
before the current member's done marker and index update. A handoff can also appear as completed
in that marker. Use the original disposition. For prepared success use
`monitor/host_completion_complete.py:38–92`, where the receipt records the executor's commits,
and handle receipt replay in `monitor/host_completion_run.py:71–83`. A successful monitor with
action `none` can be terminal too (`monitor/outcome_policy.py:152–170`). Handle that branch in
settlement. Transfer responsibility only on an actual same-work continuation. End the parent as
delegated when a child epic takes over. Rejection, cancellation, suppression and failed launch
keep their existing dispositions. A successful stop without a successor must still be evaluated.

Store the outcome, origin ID, evidence reference and reason source alongside the terminal run's
metadata. Persist an idempotent result keyed by project and assignment origin. Emit the warning
only on its first terminal transition so receipt replay, root marker copies and retries cannot
emit it twice. Forward a compact summary on existing edges rather than scanning sessions or
adding a background service. Use a distinct unavailable result on read errors. Keep the warning
out of finalizer success, retry, bead and dependency status codes.

### 5. Put the signal where someone will see it

- Add a short note beside the existing deferral notes in
  `src/sase/axe/run_agent_runner_finalize.py:447–525`. Handoff notifications are suppressed
  there, so use the monitor's completion presentation for host finishes and persist the result
  for silent runs. Show it under Status in `src/sase/agents/cli_show.py` and in the agent detail
  view. Use one projection of the stored decision. Do not rely on a log or the presence of a
  variables panel to call attention to a missing value.
- At `sase final context`, expose an advisory `commit_expectation` next to `unscanned_writes` in
  `src/sase/finalizers/_declaration_context.py:339–353` and its pretty renderer. Show whether a
  prior commit already qualifies, a waiver applies, or the agent should give a reason if
  finishing clean. Keep the advisory outside declaration digests and `submission_required`.
  Never direct a coder to predict whether a pending dirty commit will succeed.
- Teach the planner in `src/sase/macros/skills/sase_plan.md` and the validator's `--explain` to
  use the field only when the deliverable really is observation or execution. Teach the worker
  in `sase_final.md` **before the no-payload return**, `sase_var.md`, the approved coder prompt,
  `src/sase/macros/coder.md` and the `bd/work_phase_bead` default. Use source templates and
  deploy generated skills after landing. Give the same short instruction on recovery. Never call
  Git directly, create filler changes, or set a variable after declaration.

A coder who verifies an existing fix could set the variable before finishing clean.

```sh
sase var set NO_COMMIT_REASON --value "Already fixed in a1b2c3d. The stale-cache regression test passed on the unchanged checkout."
```

Reasons are visible outside the local process. Keep them concise, redact sensitive details,
escape markup and bound the preview. Existing notification data carries output variables and the
portable agent metadata allowlist includes them (`agents_sync/v2_validation.py`,
`agents_sync/inventory_io.py`). A new status field needs its own projection if remote pages
should show it. Do not duplicate the raw reason in a second notification.

## Rollout and acceptance

Land the schema, persistence, reducer and bindings before enabling the prompts. Then wire both
completion paths and their displays. Test with synthetic cases before observing the selected
cohort with the guidance and waiver support in place. Run both the normal and no-model finish
paths through the same fixtures. Add specific regression cases for direct approval fallback,
false-looking opt-outs, phase relaunch by bead ID, re-exec, nested plans, stale variables on
retry, linked-only changes, bookkeeping-only rows, mixed commit and deferral, disabled
finalizers, a repaired conflict with no new commit, carried work, terminal monitors, and replay
of an already-consumed receipt. Assert one warning at most and no extra model call. Verify a
dirty checkout with a plausible reason still requires all existing decisions.

Track eligible assignments, delivered, planned, explained, unexplained and unavailable totals
separately. Review the first 20 unexplained cases and a sample of explanations against actual
assignment scope. This is a proposed calibration sample. A high share of legitimate verification
work means improve planning guidance. Warnings on delivered work mean fix attribution.
Boilerplate reasons mean the rule alone is a weak proxy for completion. Require evidence of
harmful misses and an explicit policy for waiting dependents before adding hard failure or paid
recovery.

## Recommended solution

**Adopt the commit-or-explain convention for approved coders and implementing epic phases.**
Give planners a reviewed `phases[].no_commit_reason` waiver and coders the requested
`NO_COMMIT_REASON` variable for unexpected clean outcomes. Reuse host commit evidence, preserve
the assignment across genuine handoffs and publish one conspicuous warning on unexplained
success. Leave repository enforcement to the current finalizers. This addresses the silent
success that motivated the task while keeping verification, recovery and legitimate no-change
work usable.
