# One worker queue rule for a planning session and its epic

Independent design research for `bead:sase-2a0` · cdx · 31 December 2026

**Build it. A planner asking for worker resources should keep the whole-machine request path.** The useful distinction is between assigning a job and temporarily increasing what its current agent holds. A planner doing a costly check still has a plan to deliver. A coder taking that plan has a new job.

I would type this on the planning prompt.

```text
+sase %q(1/2, role=worker) #plan Improve the queue inspector
```

Read it as “When this work needs an ordinary worker to enter the queue, use half the live machine limit.” The planner can start normally. Approval can produce a single coder or an epic without making me re-enter the limit. A heavy check during planning works exactly as it would without that line.

## What the selector means

| Operation | Effect |
| --- | --- |
| `%role:worker` | Assign the worker role to this turn, subject to host assignment. This is the separate Better Agent Roles feature. |
| `%q(1/2, role=worker)` | Supply queue settings for regular work assigned to `worker`. Creates no worker and requests no units. |
| `sase role request worker …` | Ask to hold the project's worker weight temporarily. The approved request policy governs both instant and deferred grants. |
| `%q:1` | Keep the existing unqualified launch behavior. No new inheritance. |

The [Better Agent Roles task](https://github.com/sase-org/sase--beads/blob/main/pages/sase-29t/README.md) already settles part of this. I checked `plan:202612/worker_role_requests.md` against **the final reviewer selections on [sase-29t.1](https://github.com/sase-org/sase--beads/blob/main/pages/sase-29t/sase-29t.1.md)**. The reviewer chose `request_limit = machine`, `worker_limit = three_quarters` and `other_projects = only_three`. The plan still displays the rejected worker-limit option for requests.

The earlier study `research:202612/worker_role_requests/worker_role_requests__final.md` found that 100% of its replayed requests fit immediately against the machine versus 53% against the worker budget. Those figures describe its historical replay only.

### A case where it matters

Take a 20-unit machine, a planner holding 1, workers weighing 4 and the proposed half-machine rule. Assume no holds or earlier eligible waiters. Other load excludes the planner's own unit. Capacity governs whether the candidate fits alongside **all** other load. Weight measures how many units it holds. The selector changes which candidates receive the setting. It creates no pool, reservation or epic concurrency quota.

| Other units busy | Ordinary worker with this rule, limit 10 | Ordinary worker at configured ¾, limit 15 | Planner requesting worker, limit 20 |
| ---: | --- | --- | --- |
| 0–6 | Fits | Fits | Fits |
| 7–11 | Waits | Fits | Fits |
| 12–16 | Waits | Waits | Fits |
| 17–19 | Waits | Waits | Stage a successor |

At 16 busy, the grant replaces the planner's 1 with 4. Total load becomes 20. Charging 1 plus 4 would incorrectly defer it. At 17 busy, release the original claim as the turn ends. When load falls to 16, the successor can compete for 4. **If that successor waited for load to fall to 6, a one-unit change at request time would have changed the rule for the rest of the wait.** This is the most important regression test.

I enumerated every integer other-load value from 0 through 19 with the existing Rust `runner_capacity_snapshot` binding. I supplied weight 4 with an explicit 0.5 multiplier, a role-derived 0.75 multiplier, and no private budget respectively. The respective budgets admitted the candidate in 7, 12 and 17 cases. These are counts of synthetic states. The last column uses ordinary machine-budget eligibility to check the arithmetic. The actual request lifecycle follows the linked approval and was unavailable in this checkout.

## Scope and changes I recommend

1. **Default to the session and each epic created directly by its approved plan.** This covers the common case with just the requested keyword. A single-turn launch carries the rule from the start, including if it later becomes a session. In a swarm put the rule on the unit that will propose the plan. A sibling, a task follower, a clan name, a dependency and an unrelated launch in the same project confer no inheritance.
2. **Add optional `scope=session|epic|both` only alongside `role=`.** This is my addition to make “and/or” precise. `both` is the default. `session` stops at the plan boundary to a new epic. `epic` leaves all work in the originating session alone, including a tale coder. If no epic is created it has no effect. The existing `%wait(..., for_epic=false)` is a useful precedent for default propagation. A boolean would express only two of the three choices. If trimming scope, ship the default first and document that limitation.
3. **Cross one epic boundary.** Each phase and the lander receive the epic's rules as session rules. A large or xlarge phase that plans first carries the worker rule through to its coder. A second-generation epic requires a new explicit rule. This bounds surprises in legends and nested plans. An existing epic being resumed keeps its own policy. Skip, reject or an unrelated later manual launch creates no implicit link.
4. **Support all configured roles and the three existing fields.** Use `%role`’s validation and the catalog of the project being launched. `default` matches the actual default role only. No wildcard, automatic role creation, new short alias, configuration change or selectable temporary-grant mode. Never infer role from size, bead ownership, model, human job title, weight or a name such as `--worker`. For example, the linked plan says the research plugin can initially run as `default`. A researcher selector cannot identify those turns until the plugin declares the role.

| Work descended from the example | Does its ordinary queue use ½? |
| --- | --- |
| Planner, planning feedback, researcher | No |
| Immediate upgrade, staged upgrade, monitor using the temporary grant | No. Preserve the worker rule for later ordinary work. |
| Approved tale coder, including a detached coder with a host worker assignment | Yes, when acquiring capacity |
| Direct phase and lander | Yes, separately |
| Large phase planner, then its coder | No for the planner, yes for the coder's acquisition |
| Gate, epic-launch monitor, standalone proc | No. Reject a role selector authored on a proc. |
| Already running worker | No retroactive change |

### A narrow grammar

```text
%queue(role=worker, capacity=1/2, priority=20)
%q(1, role=worker, scope=session) %q(3/4, role=worker, scope=epic)
%q(p=5) %q(role=worker, p=20) %q(role=worker, w=4)
```

Each occurrence owns its selector, independent of argument order. Preserve positional capacity, aliases, fractions and the colon shorthand for unqualified capacity. Require at least one actual setting alongside a selector. Keep existing validation, including positive capacity, nonnegative integer priority, explicit zero weight and explicit defaults. Warn in the preview that a zero-weight worker holds no units. Lower priority numbers go first. A priority of 20 can yield even when the worker fits.

Expand `both` into two target maps. Detect duplicates by **destination, exact role and canonical field** within one expanded launch unit. Fixed and relative capacities share a field. The last example gives the launching planner priority 5 and workers priority 20 with weight 4. Repeating the worker priority as `priority=20` would fail even if equal. Reject overlapping `both` and `epic` writes to the same slot. Different scopes with no overlap can differ. Show both source spans. Keep the existing ban on combining `%dispatch` and `%queue`.

Validate names lexically in core and against the target project's merged roles once the project is known, before spawning anything. Use the linked plan's `[a-z][a-z0-9_]*` rule. Validate all expanded units, including custom macros, before starting a partial swarm. Offer “Unknown role `wroker` in sase. Did you mean `worker`?” and “Choose capacity, priority or weight. To assign the role, use `%role:worker`.” A valid selector that never matches is harmless.

## How to keep requests independent

Use two pieces of data the host already has, **the ordinary assignment** and **why capacity is being acquired**. Represent admission as a tagged choice in core, conceptually `Ordinary { assigned_role, … }` or `TemporaryGrant { base_role, requested_role, … }`. Immediate and staged describe the delivery of the grant. Use a pending or active grant from Better Agent Roles to choose the request path before queue resolution, including on a recovered handoff. An ended grant is history. A monitor or gate can carry the policy without applying it.

| Rust decision | Reads | Returns |
| --- | --- | --- |
| Ordinary start | Host assignment, allowed prompt role, predecessor, role settings, authored fields and inherited rules | Role, requested weight, capacity expression, priority, per-field sources and claim action |
| Temporary request | Current claim, configured requested weight, machine limit, holds and eligible waiters | Linked feature's grant, stage, already-enough or refusal decision. No role-specific queue overrides from either role. |
| Return from a grant | Saved ordinary assignment and weight, unchanged policy | Restore ordinary state before selecting the next turn. Keep the approved monitor exception, including a zero override. |

This is stronger than checking `agent_role == "worker"` at poll time. A normal coder and a queued grant can have identical labels and weights. Grant eligibility must also bypass the ordinary role-capacity fallback when no explicit capacity is present. Leaving the budget empty and stamping `worker` would otherwise reapply the configured ¾ on the next poll. Use an explicit machine-budget source for grants. Never set a synthetic `%q:20` to mean “machine”. The live limit can change.

Keep the approved admission lock, single charging, fairness, hold behavior, refusal below the required weight, recovery and grant expiry. A rule such as `%q(role=worker, w=0, p=0)` must neither make a request free nor move it ahead of waiting agents. Conversely, a planner's own ordinary weight can affect the amount it already holds. A grant should use that real claim. An actual worker explicitly launched as a worker follows ordinary policy even if its prompt describes a quick check.

### Precedence and limits

Treat the scoped settings as explicit, inheritable defaults. Resolve each field independently. These are my proposed tie-breaks.

1. A live edit of this waiter, then a reviewer or explicit epic launch override for the launches it already controls. Preserve existing errors for a conflicting epic flag and a macro's ordinary authored field. Blank approval inputs keep defaults. An untouched preview sends no override.
2. A matching role rule written on this unit, then this unit's ordinary `%q`. This makes a same-prompt exception more specific and a child's explicit ordinary choice stronger than a remote ancestor. Plain fields keep today's lifetime.
3. For **weight**, keep an uninterrupted same-role predecessor's settled weight before consulting inherited rules. A panel choice must survive a question or monitor. Resolve any missing fields from the nearest matching inherited settings, then the linked feature's project-aware role lookup and ordinary fallback. Preserve implied priority and the default of 10 when omitted.

For example, a parent sets worker capacity ½ and priority 20. The coder's additional prompt requests `%q:9`. Its capacity is 9 and its priority is 20. A reviewer entering weight 3 changes just the weight. A sibling worker still gets ½ and 20. An explicit **all phases** panel value keeps its existing reach, including planners. Label this before submission. It is unsafe to prefill that input from a workers-only preview.

**Keep authored capacity semantics.** A role selector only changes who receives an explicit budget. An explicit budget is lifted to the candidate's weight, fractions scale on every poll, and typed budgets can exceed the machine limit. A configured role default remains capped by the machine after lifting. In a binding probe on an idle machine limited to 2, an explicit half with weight 4 admitted at 4, while a role-derived half stopped at 2. This surprising difference already exists. Warn when a preview exceeds the current machine limit, including after lifting. If Bryan wants a hard ceiling for all typed budgets, that deserves a separate change to the entire directive. The temporary request still refuses an impossible 4 on 2.

**Keep queue semantics on claim reuse.** I verified with a live serial parent holding 1, other load 8, limit 16 and a half-budget successor weighing 1 that core returns `reuse_existing_claim`. With the parent released it blocks. A live successor asking for 4 on that same claim produces `active-claim-weight-conflict`. This matters in projects where planner and worker both weigh 1. A role change by itself gives no new queue turn. Show “Reusing 1 unit · worker limit applies on next acquisition”. For a heavier coder use the existing release-before-wait path. Forcing every role change to release even an equal claim would turn this into a scheduling barrier and introduce avoidable gaps and races.

## How it should look

Give the user a quiet preview exactly where a limit might be misunderstood. These are text sketches for the same machine, with 12 other units busy.

```text
Planning       Queue    Holding 1 · machine limit 20
               Workers  ½ × 20 = 10 · session + epic

Epic approval  Planners 1 unit each · machine limit 20
               Workers  4 units each · limit 10 of 20 · from prompt
                        Direct phases, later coders and lander
               Capacity [blank]  Override all initial launches

Queued coder   Queue    Needs 4 · 12 in use · worker limit 10
                        Waiting for 6 units to free up · from epic

During a check Role     ↑worker · temporary · until this turn ends
               Queue    Holding 4 · machine limit 20
```

Use the existing Queue detail's value column and wrapping. Keep current queue badges, order and blockers. Reserve `↑worker` for the approved temporary grant. Show the dormant rule in the selected agent's details and approval preview only. A short terminal can fold the source onto the next line. Show the fraction when the live limit is unavailable. For custom roles, use the actual name. Prefer exact input syntax in completion and a numeric explanation beside it. Offer `role=` in the parenthesized forms, complete known project roles, and suggest `scope=` after a role. Include the hint “Regular workers only. Temporary requests use machine capacity.”

Use the same resolved data for the CLI, approval channels and Agents tab. Previewing or scrolling should never open the creator's files. Send the source and effective fields through the existing scan and refresh path. Keep ordinary rows and unscoped approvals visually unchanged.

## Implementation evidence and the smallest reliable path

I traced [SASE 57add0caa5](https://github.com/sase-org/sase/commit/57add0caa5d9ff7ecc43b409f6e600eef2af1eb1) and [sase-core c8457d30](https://github.com/sase-org/sase-core/commit/c8457d30a74ec407d44718e86107ecc31a141466). The host pins core at `db0d2c65`, the named-role change immediately before that core checkout. The project role resolver and capacity math are present. The linked plan's role directive, temporary request and grant UI are design dependencies at these revisions. Recheck their landed wire names before implementation. I ran read-only Python and PyO3 probes with the workspace source and the installed `0.48.0+9.gc8457d30a` extension. The workspace's older `0.48.0` wheel rejected named-role input, so I excluded it from the measurements. I used synthetic records only. I did not launch an agent, request a grant or create a test epic.

### 1. Preserve the author's intent through parsing and editing

- [Core collection](https://github.com/sase-org/sase-core/blob/c8457d30a74ec407d44718e86107ecc31a141466/crates/sase_core/src/queue_directive.rs#L456-L518) returns one flat `QueueFieldsWire`. The Python occurrence scanner already passed `role=worker` as a named argument. Core returned `unknown-queue-keyword`. Add an optional role policy alongside the flat fields. Parse each occurrence completely before routing it to a bucket. Reuse the capacity, priority and weight validators. Keep the collector free of project I/O. Add a canonical formatter for the whole set, including stable ordering, alias normalization and source-aware errors.
- Update [typed planning](https://github.com/sase-org/sase-core/blob/c8457d30a74ec407d44718e86107ecc31a141466/crates/sase_core/src/agent_launch/typed_units.rs#L610-L625), `AgentUnitWire`, [dispatch reconstruction](https://github.com/sase-org/sase-core/blob/c8457d30a74ec407d44718e86107ecc31a141466/crates/sase_core/src/agent_launch/admission.rs#L484-L549), the PyO3 bindings, Python wire conversions, `PromptDirectives`, [extraction](https://github.com/sase-org/sase/blob/57add0caa5d9ff7ecc43b409f6e600eef2af1eb1/src/sase/macro/_directive_extract.py#L217-L243), and [editor metadata](https://github.com/sase-org/sase-core/blob/c8457d30a74ec407d44718e86107ecc31a141466/crates/sase_core/src/editor/directive/metadata.rs#L414-L432) plus queue-specific completion. Keep unqualified fields empty on a launch carrying only dormant rules. Leave dependency waits and implied priority alone.
- [Queue and wait editors](https://github.com/sase-org/sase/blob/57add0caa5d9ff7ecc43b409f6e600eef2af1eb1/src/sase/macro/_directive_edit_wait.py#L80-L178) rewrite all queue occurrences from a flat tuple today. My probe editing `%q(1/2, p=2) %queue(weight=4)` to capacity 3 produced one `%queue(capacity=4, priority=2, weight=4)`. A flat rewrite would erase other roles or let their weight raise a planner's capacity. Edit one bucket, preserve the others and leave fenced text alone.
- **Compatibility canary.** I gave `agent_unit_dispatch_prompt` a synthetic unknown `queue_by_role` object plus the prompt “Example”. It returned only “Example”. [The old unit struct](https://github.com/sase-org/sase-core/blob/c8457d30a74ec407d44718e86107ecc31a141466/crates/sase_core/src/agent_launch/wires.rs#L267-L350) tolerates unknown keys. Require capability support wherever a nonempty policy crosses a boundary. Reject unsupported readers before dispatch. Keep old records equivalent to an empty policy. Ratchet the CI pin, coordinate wire versions and round-trip through the real approval store. A successful parse alone proves very little.

### 2. Resolve once per ordinary turn and carry the rules forward

Keep the normalized policy separate from the effective fields in `agent_meta.json`. A compact representation for the first example could be

```json
{
  "queue_policy": {
    "version": 1,
    "session": {"worker": {"capacity": "0.5x"}},
    "epic": {"worker": {"capacity": "0.5x"}}
  }
}
```

Only authored settings travel. Store the original capacity expression in canonical form, including irreducible fractions. Record source per winning field. Merge local rules over the predecessor by field. A role change starts from the new role's fields, leaving the maps available if the old role returns. A re-exec of the same turn reuses its snapshot. Replaying the same local source cannot count as two authored occurrences.

Extend [Rust's turn resolver](https://github.com/sase-org/sase-core/blob/c8457d30a74ec407d44718e86107ecc31a141466/crates/sase_core/src/runner_capacity/role_weight.rs#L196-L303), following `decisions:rust-core-required`. Feed both [fresh launches](https://github.com/sase-org/sase/blob/57add0caa5d9ff7ecc43b409f6e600eef2af1eb1/src/sase/axe/run_agent_directive_metadata_build.py#L403-L465) and [in-process successors](https://github.com/sase-org/sase/blob/57add0caa5d9ff7ecc43b409f6e600eef2af1eb1/src/sase/axe/run_agent_helpers_artifacts.py#L357-L384) through it. The latter currently reads [capacity and priority from the new prompt](https://github.com/sase-org/sase/blob/57add0caa5d9ff7ecc43b409f6e600eef2af1eb1/src/sase/axe/run_agent_successor_admission.py#L55-L101), while the fresh runner reads them from extracted directives. Use the resolved fields on both paths. Keep the current distinction between weight pinning and authorship. Core already marks named roles explicit for accounting. That bit alone cannot identify a user choice.

At [slot admission](https://github.com/sase-org/sase/blob/57add0caa5d9ff7ecc43b409f6e600eef2af1eb1/src/sase/axe/run_agent_wait_slots.py#L164-L248), retain expression scaling on each poll, live config lookup for uncovered role budgets and frozen requested weight. Preserve marker edits and FIFO timestamps. A snapshot of the role config may refresh. An authored role selector must survive that refresh. The [role capacity flag](https://github.com/sase-org/sase-core/blob/c8457d30a74ec407d44718e86107ecc31a141466/crates/sase_core/src/runner_capacity/waiters.rs#L144-L176) currently controls the machine clamp. Keep it separate from disclosure of a match.

Carry the maps through the existing gate and monitor allowlists, staged handoffs, restart, retry, edited relaunch, hijack and the direct-approval coder path. Read the actual predecessor. A stale root copy can describe the planner while its coder runs. Carry grant state through recovery separately and restore base state according to the linked plan. Keep host adoption after finalizers and existing hold rules per `decisions:handoffs-end-through-host-completion` and `decisions:hold-pull-fail-open`.

### 3. Make an approved epic reproducible

I rendered a synthetic small phase, large phase and lander with [the current epic builder](https://github.com/sase-org/sase/blob/57add0caa5d9ff7ecc43b409f6e600eef2af1eb1/src/sase/bead/work_prompt.py#L178-L268). [Preflight](https://github.com/sase-org/sase/blob/57add0caa5d9ff7ecc43b409f6e600eef2af1eb1/src/sase/bead/work_queue_capacity.py#L289-L327) classified them as worker, no initial worker role, worker. Passing `--capacity 0.5x` through [the launch command](https://github.com/sase-org/sase/blob/57add0caa5d9ff7ecc43b409f6e600eef2af1eb1/src/sase/bead/epic_launch.py#L56-L89) produced the same unqualified limit on **all three**. Filtering just the first and last segments fixes the planner but loses its later coder.

Freeze the epic map as trusted launch data with the approved response, bound to the project and plan. Carry that snapshot through the monitored and detached launch and any pre-creation retry. The existing creator-artifacts argument can locate a host snapshot. Include its reference in failure recovery and require it when advertised. Validate role names and macro conflicts before spawning. Never scrape the planner's prose or depend on the best-effort [created-epics backlink](https://github.com/sase-org/sase/blob/57add0caa5d9ff7ecc43b409f6e600eef2af1eb1/src/sase/core/created_epics.py#L152-L201).

At [epic creation](https://github.com/sase-org/sase/blob/57add0caa5d9ff7ecc43b409f6e600eef2af1eb1/src/sase/bead/epic_from_plan.py#L156-L200) store one optional immutable policy on the epic in its create event. Return it through [the core work plan](https://github.com/sase-org/sase-core/blob/c8457d30a74ec407d44718e86107ecc31a141466/crates/sase_core/src/bead/work.rs#L29-L60). This buys deterministic partial, land-only and cross-process resumes without depending on the planner directory. The cost is a bead schema change. Cover `BeadCreateRequestWire`, `IssueWireRaw`, `IssueWire`, event replay and Python mirrors. Those types derive `Eq`. Use validated canonical decimal strings for weights and capacity tokens in the stored map, avoiding raw floating-point fields there.

Project the snapshot as **session defaults** for every launched member, including planners. Carry it separately from local authored directives and global CLI overrides. Never re-export it as the phase's own epic map. Reuse the snapshot on idempotent resume, even after the creator's live records disappear. Treat malformed advertised data as a recoverable launch error, with the affected project, role and field. Never quietly drop the rule. I would test crash recovery at this boundary before spending time on the UI.

## Alternatives and release tests

A project-wide setting is simpler when every worker should have the same budget. Here the user wants one run. Filtering the current role at parse time misses future workers. Rewriting all child prompts loses scope and duplicates fields during replay. A dedicated worker pool would change accounting across the whole machine. Two useful precedents are [GitHub Actions' per-setting defaults](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/set-default-values-for-jobs) for local overrides and [Kubernetes' separate class selector](https://kubernetes.io/docs/concepts/policy/resource-quotas/#priorityclass-scope) for matching an assigned class. SASE should keep its existing all-load arithmetic.

I would require these checks before enabling the syntax.

| Test | Passing result |
| --- | --- |
| Parser, editor, launch approval and Bob SASE block | Canonical round trip, including `5/8`, zero, omitted defaults and multiple roles. Same-target alias collisions fail before side effects. Mixed-version handoff cannot drop a rule. |
| Request invariance | Vary dormant worker capacity, priority and weight. For identical ordinary planner claims and load, grant result, requested units, place in line, monitor charge and restored state stay identical. Force staging, replay and cancellation. |
| Mixed epic and tale | Direct, in-process, detached, automatic approval and human approval agree. A planning phase can borrow worker resources, return to planning, then hand off to a coder that obeys the saved limit. Verify all three scopes and no nested or sibling leakage. |
| Recovery and editing | Restart after a partial launch, remove creator availability, rerun by epic ID and compare decisions. Edit a queued worker and a planner independently. Preserve the original rules for other agents. |
| Capacity and UI | Check 20 → 8 while queued, 4 → 2 under both budget sources, claim reuse versus reacquisition, priority deference, hold release and two simultaneous upgrades. Compare CLI, inspector and narrow/wide terminal previews. Ordinary screenshots stay unchanged. |

Start with `tests/test_queue_role_weight_turns.py`, `tests/test_capacity_gate_to_admission.py`, `tests/test_launch_approval_queue_capacity.py`, `tests/test_queue_capacity_multiplier_edits.py` and `tests/test_bead/test_work_queue_capacity.py`. Add the grant cases to the linked feature's actual tests once it lands.

## Recommended solution

Ship `%q(1/2, role=worker)` after the Better Agent Roles request contract is available. Let it follow regular worker admissions in the session and its directly created epic, with optional scope for either alone. Persist the rule across handoffs and resolve it in Rust against the ordinary assignment. Keep temporary requests on the approved machine path from the first ask through a recovered queued successor. **The user should be able to set the rule before planning, see exactly who will inherit it at approval, and trust that borrowing four units for a check cannot change the next coder's queue.**
