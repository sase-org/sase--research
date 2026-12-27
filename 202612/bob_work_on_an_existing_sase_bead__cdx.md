# Work on an existing SASE bead from Bob

Independent design review for `sase-25r` · cdx · 27 December 2026

**Build it.** Let Bryan paste a bead into the Task Card, give the agent a narrower assignment, and see that run from either end. Keep the original task as the record of the problem. Give each attempt the normal Bob run bead and **show the runs together** on the original. Offer to close the original after Bryan accepts a verified fix.

The best test is to use the same gesture for two assignments.

| Existing bead | What Bryan writes in Bob | What a successful run proves |
| --- | --- | --- |
| Nightly sync loses a renamed file | “Reproduce it on the Mac and add the regression test.” | The reproduction exists. The defect can still be open. |
| Keep every Python file within the project limit | “Split the one file that crossed the limit today.” | Today's exception is gone. Tomorrow's check still has a purpose. |

Even the first case defeats automatic closure. A test, diagnosis, workaround, or one of several fixes can satisfy the whole Bob assignment. The person reading the result knows whether it resolves the original.

## What I would change in the brief

1. **Nest the display, keep the records independent.** Reserve an existing task for one Bob run at a time. The original keeps its ID, reporter, type, evidence, priority signals, dependencies and history. The run owns its plan, attachments, agent, return and retries.
2. **Make closing a separate, named action.** Normal acceptance keeps the existing bead open. After a verified fix, offer **Close sase-abc** with the proof already filled in. No second copy-and-paste. No automatic close on run completion, checkbox edits or plain acceptance.
3. **Start with one target in the routed project.** Do not support cross-store writes, a list of targets, adoption of a running worker, or converting an existing task to type `bob`. These are deliberate limits. A project change invalidates the previous check.
4. **Prepare the relationship for repeated use.** Defer routine changes, standing-task policy, team ownership and any new scheduler requirement to the linked task. This design needs no invented “standing” status to work today.

## The interaction

The existing path is **Task Card → a → Agent**. Put **Work on** beside the model and machine controls. It is independent of Do, Plan or Research. Leave the empty state quiet. A concrete example with illustrative IDs follows.

```text
Agent                                                 Back
Fix the nightly rename bug

  1  Do       › 2  Plan       3  Research
  m  Default model            @  athena

  :  Work on    sase-abc   Nightly sync loses renamed files
                Bug · Ready · stays open after this run

  Writes        #agent      sase bead:sase-abc
                            #plan
  🔒 SASE · private · large                        ✓ Ready

  ↵ Launch      e Edit in note      Esc Back
```

- Press `:` or click **Work on**. Accept a pasted `@bead:sase-abc` (what SASE's Beads pane copies with `y`), `bead:sase-abc`, or full ID. Offer a small, project-scoped search by title or suffix. A suffix must resolve uniquely before saving. Show type, state, title and full ID together. Never guess a project from a prefix.
- Keep keyboard focus in the picker. Arrows move, Enter selects and returns to the composer, Escape restores the prior choice. Swallow that Enter so it cannot also launch. **Remove** clears the selection without touching the machine or recipe. `b` may already be a configured extra. Handle `:` before the Shift guard like `@`.
- Paint the local draft immediately. Check the exact candidate asynchronously with the bridge, keyed by task revision, project, machine, recipe and target. Discard late replies and cancel a queued launch on any change. A saved-recipe estimate alone cannot authorize a new target. When candidate preview is unavailable, offer **Save draft and check**. A missing check must never launch standalone work.
- Show the reason and recovery in place. For example, **Already running in sase-def · Open run**, **Closed yesterday · Choose another bead**, or **Blocked by sase-xyz · Open blocker**. If access is uncertain, show **Cannot check this bead in SASE · Retry** with no private title. Text must work without color. On narrow cards wrap the title and keep the full ID visible.
- Use the familiar waiting, progress and Review surfaces. While running, show **Working on sase-abc** above the run ID. Editing the next recipe cannot retarget this run. Keep an explicit **Open original** from every result, including failures.

The existing Agent Card calls Enter **Accept & close**. With two tasks in sight that label is ambiguous. Qualify it only on attached runs. Keep the existing special wording and rules for email.

```text
Review                         Run sase-def · Plan
✓ Rename survives the nightly sync
  Verify    Rename a file, sync twice, inspect both copies.
  Evidence  81ac9e2

  ↵ Accept & close Bob task     r Request changes     Drop
  Original sase-abc stays open.
```

After acceptance, show **Bob task accepted · sase-abc open** with **Close sase-abc…** only when eligible. Show the original title, current scope and the run's evidence in the confirmation. Default focus stays off Close. On success replace the action with **Closed by this run**. On a stale result show **Accepted · original changed · Review original**. Retrying never repeats acceptance.

On the SASE side, give the existing task a short **Bob runs** list, newest first. Show a live run once, give its child plan its normal tree, and collapse old attempts behind a count. A derived “Working in sase-def” line replaces a competing launch button. Keep each real ID navigable. Avoid synthetic dotted IDs and misleading phase progress.

```text
sase-abc   Nightly sync loses renamed files                 Open
  Bob runs
    sase-def   Fix rename handling               Accepted   81ac9e2
    sase-bcd   Reproduce on the Mac              Partial    2d48db1
```

This follows Bob's `decisions:task-card-agent-stage` and `decisions:review-is-read-from-the-agent`. The UI details come from `bob-plugins/docs/task-card.md`, the `319f`, `319g` and `355` Agent fragments in `plugins/bob-navigation-hotkeys/src/`, and `plugins/bob-ledger-tools/src/142n-agent-card-model.js:42`. SASE's copy gesture is documented in `docs/reference/tui/tabs-and-panes.md:275`.

## Why a real child would be the wrong abstraction

| Approach | Useful property | Cost or failure |
| --- | --- | --- |
| Launch the existing task in place | One visible ID, natural ownership | A normal bug has its own immutable type. Bob needs a fresh request identity, mirrored task, recipe, attachments, agent note and return per generation. Redo and repeated occurrences would compete for one record. |
| Give a `bob` task a task parent | Attractive grouping | Rejected in three layers. It also imports descendant blocking, forced cancellation, reopening and removal semantics. A plain child close would still do nothing to its parent. |
| Mention the ID, add a related link, or add a dependency | Cheap navigation or ordering | No work assignment, exclusivity, live scope or safe close. A wait on the very thing being fixed can prevent its repair. |
| **Record which task the run works on** | One canonical problem, independent attempts, explicit ownership and proof | Requires a reverse lookup, admission guard and release path. These are the real engineering costs of reliable delegation. |

The constraints are concrete.

- `sase/src/sase/bead/model.py:512–517`, `sase-core/crates/sase_core/src/bead/wire.rs:1595–1608` and `bead/schema.rs` reject a task with a parent. The generic create API accepts a parent argument, then validates the resulting issue. `sase/src/sase/bead/_project_mutations_crud.py` also protects task type and stamps close policy at creation.
- `sase-core/crates/sase_core/src/bead/mutation/close_remove.rs:639–736` only follows a **plan** child upward. It checks a done resolution, an eligible parent (a phase or an opted-in task), closed siblings and required return or answer facts. It stages one parent. Missing proof can withhold that close. The correct use remains `Bob run → child plan → phases`. Keep `sase-bob/src/bob_sase/task_types.py:124–135,248–263` and the planner/land contract working as today.
- `sase-bob/src/bob_sase/draft.py:1176–1294,1559–1579` and `sase_api.py:1117–1234` create or recover a typed run using `bob:req:<digest12>` plus generation and recipe checks. `bob-cli/src/native/agents/bind.rs` binds the note to that request and bead. `sase-bob/src/bob_sase/bead_task.py` uses the run ID to find the Bob task even after a move. Replacing it with the target ID breaks this chain.
- `sase-bob/src/bob_sase/sase_api.py:847–975` enforces one redo lineage via `derives-from`. Ordinary linked-task edges are best effort and can be skipped. Neither proves delegation. Keep `derives-from` for redo. Never interpret a historical link, a note or a `+1` as permission to claim or close work.

Two outside precedents help separate the decisions. [GitHub sub-issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues) organize parts of a larger task, while [GitHub's linked pull requests](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue) can close an issue on a qualifying merge. [Linear distinguishes closing, contributing and related work](https://linear.app/docs/github). Bob's closest equivalent to a qualifying merge is an accepted, evidenced fix. Even then, a short assignment may cover only part of the original.

## Put the target on the envelope

Proposed Markdown for an existing, anchored task in Obsidian follows. The fence is a direct child, indented with a tab. The example uses the existing machine and Plan options.

````markdown
- [ ] #task Fix the nightly rename bug #agent ^fix-rename
	```sase @apollo bead:sase-abc
	#plan
	```
````

For Do, `sase bead:sase-abc` with an empty body is sufficient. Without `#agent` it is a draft. A new task or an explicit edit to an existing task can use Capture's existing child-fence shape. For example, this proposed Capture draft arms one existing task.

````text
@work+fix-rename %o:agent
```sase bead:sase-abc
#plan
```
````

**Why the opener?** Bob already owns the machine and fence boundaries. SASE owns the body. A target applies to the entire run even when the recipe is empty. Keep the body opaque and byte-exact. Keep `@bead:…` in prose and recipes a citation. No global directive, title regex, new tag, second block, or inferred target from a link. A task's inherited instructions cannot select the target.

Teach Bob the canonical order `sase [@machine] [bead:<full-id>]`. Parse at most one literal full ID, never a URL, expansion, path, partial ID or second token. Bob validates the envelope only. SASE resolves the identity and type. Reject malformed, duplicate or conflicting openers before any write. Preserve the target through moves, archive, tidy, claim and recipe-only edits. A split keeps it on the original. A merge with distinct targets refuses even when both bodies match. Keep a target-only fence present. Make clearing the whole block on an armed request explicit so it cannot become unintended standalone work. Keep nested examples inert and signed-agent protections intact.

Extending the opener costs coordinated parser and editor work. It buys a clean separation and unusually useful **old-reader refusal**. Use the child fence for Capture in the first release. A shorthand inside `%sase:` would take words away from a payload Bob currently promises to preserve.

### What I verified

These are small probes of current behavior using synthetic inputs. No live dispatch, real vault edits, or production bead changes were involved.

| Probe | Observed result | Design consequence |
| --- | --- | --- |
| `Issue.validate()` on a synthetic typed Bob task, first standalone and then with `parent_id` | Standalone passed. The parent case raised `ValueError: Task issues cannot have a parent_id`. | Literal nesting needs schema and lifecycle changes. |
| Installed Bob `0.10.0+307.g21e50e8`, grammar 64, `capture-parse` and `agents requests` on an isolated test fixture with `#plan` | Bare and machine openers worked. Both `sase bead:sase-abc` and `sase @apollo bead:sase-abc` reported `invalid_sase_opener`. | The current Bob reader catches the new syntax. An updated Bob must also protect an older bridge. |
| Same recipe with and without `@apollo` | Intent changed from `6c19d66fe270` to `db13c1dc4881`. Both payload revisions began `sha256:82b34eb58db2`. Empty named block was present, empty bare block absent. | Checking the body digest alone misses an opener edit. Test target-only Do separately. |
| `sase_core_rs` 0.47.2 plus `sase-bob`'s real static analyzer adapter, empty macro catalog and fixture project | `%target:sase-abc` was informational `unknown_directive`. Even two such tokens passed block analysis as direct work. `@bead:sase-abc` also classified as direct. `%id(bead=sase-abc)` was an error. | A novel directive or citation alone cannot safely distinguish attachment on older versions. This probe stopped at classification. |
| Synthetic closed-done `bob` records passed to `map_enforced_note` | Settled `partial` with evidence and settled `done` with evidence both gave `review`. Done without evidence gave `review_thin`. Failed finalization with evidence gave `failed`. | Check return outcome, evidence and host settlement independently. |

The implementation explains those results. See `bob-cli/src/native/sase_opener.rs`, `note_tasks/sase_blocks.rs:136–165`, `agents/requests.rs:489–554,579–605` and `capture_language/sase_block.rs`. On the other side see `sase-core/crates/sase_core/src/editor/sase_block/analyze.rs:708–735`, `sase-bob/src/bob_sase/sase_block.py:310–490`, `models.py:917–924`, `block_reservation.py:96–128` and `enforcement.py:264–307`. In core, `bead/mutation/close_gate.rs:26–38` checks for a required return's presence. Its presence alone does not establish a successful outcome.

## A contract that survives a retry

Use three distinct identities. In this section **target** is the existing task, **run** is the generated `bob` bead, and **request** is Bob's anchored block plus its generation and request ID. Names below are proposed fields.

| Owner | Durable fact | What must stay separate |
| --- | --- | --- |
| Bob task | Optional `target_bead` from the opener, alongside machine and opaque recipe | The editable choice for the next dispatch |
| Bridge reservation | Destination key, canonical target ID and creation identity, generation, exact payload digest or absence, visibility and authority facts | No vault prose, target description or copied attachments in the ledger |
| SASE run | Immutable `work_for` pointing to the target in this store, with a stable creation witness and the original request identity | Existing `external_ref`, task type, assignee, launch bead, return, plan tree and redo lineage |
| Agent note | Existing `bead` remains the run ID. Add a sparse, read-only `target_bead` for this generation | A later recipe edit cannot rewrite this note's identity |
| SASE read model | Reverse lookup from target to attempts, including the one holding it | History outlives release. Derive the list from recorded facts, never by scraping Markdown |

A **creation witness** identifies the precise record resolved when reserving the request, for example the verified creation event plus the store's proven ID relocation history. Full ID alone is unsafe after collision repair. The handwritten ID selects the current record at dispatch. A preview remains advisory. Reject a changed identity between picker and save, and never guess across ambiguous moves. Recheck the pinned identity on publish, recovery and close. Follow only proven moves. If proof is unavailable, show a conflict and ask for a fresh selection. Use a separate revision for scope changes. A new note must never make the original look like a different task.

### From selection to launch

1. **Read the envelope safely.** Extend Bob's shared opener, Capture spans, task writers, request export, queued changes, plugin parser twins and golden vectors together. Current `agents requests` emits 3 or 4, and `bob_client.py:104` accepts those two. Negotiate a target-aware response (proposed v5) across list, targeted, attachment and mail reads. For legacy requests, return an invalid-block diagnostic on targeted rows. Never return a plain successful row with an ignorable new key. In v5 always send `target_bead` as a full ID or explicit null, and preserve the waits verdict even when empty. Preserve the exact v3/v4 shape for unrelated tasks. Old Bob already rejects the opener. Keep old clients from silently removing an unfamiliar target. Gate authoring on reader and writer support.
2. **Resolve once per check.** Apply Bob eligibility, owner, waits, normal route including `+project`, then exposure for every output store. Resolve only inside the resulting project's refreshed store. Use display names in UI. Do not broaden a private target's audience through a public agent, plan, research report or repository. Refuse uncertain exposure before returning titles, copying files or writing public data. Reuse the same verdict for preview, scan, intake, fast starts, gate and approved launch.
3. **Check both sides.** Allow ordinary agent-filed tasks in `open` or `ready` with no active owner, outstanding blocker, active child plan or other reservation. Make a ready task's existing triage gate non-actionable while reserved. Respect snooze. Refuse closed, claimed, in-progress, missing, self, non-task, `bob`, flag and unsupported special-policy targets. Never wake, reopen, convert, claim by hand or silently make a different task. Preserve Bob's existing eligibility rules. Require enforced returns for targeted dispatch. Initially refuse a targeted `sase bob claim` if it cannot perform this same protocol. That command attaches an already-running agent and is a different operation.
4. **Pin the choice.** Include target identity and explicit absence in the request fingerprint, reservation, draft/adoption match, gate and approved grant recheck. Compare both the live opener and the stored run to the reservation. The bridge normalizes empty machine-only bodies to absent. Carry the target outside that normalization. Keep ordinary text live. A target edit before launch holds the request even when live updates are on. Take back and re-arm to change it. After launch, edits to the selector apply only to future runs. Never redirect current updates to another bead.
5. **Reserve against the original.** Add the typed relationship at run creation through a core mutation. Derive exclusive occupancy by target from the active relationship and record release durably. Check eligibility under the same lock as creation. Reuse Bob's exact external-ref recovery, including closed records. A mismatched target on replay is a conflict. Do not make a second bead or rely on the best-effort link writer. Preserve any existing `related` edge and redo's `derives-from`. The relationship must work with `linked_tasks.enabled` off.
6. **Publish before authorizing.** A ledger lock protects a single machine. Two Bob tasks on different machines can still choose the same target. Serialize competing admissions at a common authority. For a shared Git store, condition the reservation publish on the checked head, including the check that the target has no ordinary launch in flight. On contention refresh, re-evaluate the target and lose cleanly to an existing owner. Never merge two successful reservations and start both. Require published proof before binding or launching. Ordinary SASE launch paths must honor the same guard. Where this cannot be enforced yet, restrict targeted work to one authoritative writer and refuse competing admission paths. An offline copy cannot establish exclusivity.
7. **Recheck at the last boundary.** Guard task triage, stale answers, direct `sase bead work`, queued jobs, approved grants, retries and relaunch. Recheck immediately before the worker can start. `task_launch.py:123–171` currently deduplicates by the launched ID. Two different run IDs bypass that protection. Its `before_submit` callback also skips reused launches. Guard actual admission as well. The held-request hand-back in `launch_gate.py:519–540` must not turn an invalid targeted run into ordinary ready work. On confirmed abandonment, cancel the unused run, release the reservation and return the original to normal triage.

These checks belong in `sase-core` for shared task identity, eligibility, mutation, replay, reverse lookup, release and admission, exposed through `sase_core_rs`. Update SASE's binding adapters and `sase-core-revision.txt` in dependency order. Project the immutable run fact into the Bob worker brief and a reverse index keyed by store and target. Avoid a second manually editable link as a source of truth. Keep SASE host and UI glue in `sase`. Bob owns Markdown and human actions. `sase-bob` owns routing, the ledger, bridge recovery, prompts and harvest. Keep editor rendering in `bob-plugins`. A UI-only attachment with no admission guard would be a reference feature, too weak to call delegation.

## Work, review and recovery

**Give the worker a clear assignment.** Use the existing Bob run ID for `{{ bead_id }}`, ownership, delivery and returns. Supply a structured target reference and require an audited read of the current target, including its typed fields, notes and relevant evidence. The original describes the problem. The Bob task defines this attempt's scope. In a conflict, surface the discrepancy before acting. Never compile target prose, notes, attachments or feedback as a recipe. Do not copy the whole target into a possibly public Bob mirror. Carry the same instruction through ordinary Do, Plan, the research brief and planner or land handoff. Never ask a worker to close both IDs.

**Keep both inputs current.** Preserve live Bob edits on the run. Subscribe to relevant target changes as additional read obligations for the active assignment, including any executing plan. Use the existing event-ID and too-late rules. A link alone does not subscribe a second bead. An initial implementation can relay each relevant target change as one deduplicated run notification naming the target and event, provided the audited target read clears the obligation and a mere read of the relay cannot do so. Do not echo changes back and forth. Surface unseen changes at review. Lost tracking must follow the existing host rule, and uncertainty disables the optional close shortcut.

**Respect the user's stop intent.** Model active delegation explicitly in cancellation lookup. Canceling the original as a person stops its current delegated work and descendants with the existing provenance, save-work, hijack, finalization and `--keep-agents` rules. This requires extending stop/admission traversal because today's `scope.py` follows parent links. Only the active association participates. Canceling the Bob task or run stops that work alone. A normal Done checkbox is no cancel. Closing the original independently as done or superseded invalidates any pending close offer and prevents a new launch. Tell a live agent about it through normal change handling. Never reopen it automatically.

| Event | What happens to the original |
| --- | --- |
| Missing, busy or blocked during preview | Show why and offer a way back. No launch or replacement. |
| Crash after run creation, publish or bind | Find the exact request, generation, target and run. Repair only the missing step. Unknown publication or launch proof holds. |
| Settled Review or Review thin | Keep the reservation for the human decision. Show **Awaiting review** with the run link. No implicit close. |
| Request changes | Draft generation N+1 with feedback and normal redo lineage. Transfer occupancy without a gap. Require the same target. For a different target, use a new run. |
| Failed, declined, canceled, abandoned or dropped | Release once execution and any recovery have ended. A drop can leave a live worker, so note state alone is insufficient. A later retry reacquires. |
| Accepted | Settle Bob normally, release occupancy, restore normal eligibility. Offer the separate close only when all proof checks pass. |
| Stuck occupancy | Show holder, machine, last confirmed step and recovery action. Reconcile by request and live work. Never free on a clock alone. Allow a human to revoke pending grants and release after proving no worker can still start. |

Bob's queued claim v2 intentionally tolerates edits. Keep that for prose. Verify the pinned target separately when applying a queued claim to a changed task, with a capability/version check for the enrolled writer. If a stale claim cannot be applied safely, surface the conflict against the original generation. Never silently attach an old result to a new target or switch from the queue to direct edits.

### The optional close is a guarded SASE action

Have the Agent Card request a guarded close through the bridge, with SASE rechecking the authoritative records at confirmation. The human has accepted the exact dispatched note. Its request, generation, run and target match. The host has settled successfully, including any child plan and its land agent. The run is explicitly closed done and its own return says `done` with usable evidence. The result addresses the whole problem and the human confirms it. The target still has the reviewed identity and scope, no successor run or conflicting direct work, and all native close conditions pass. Withhold on a thin, partial, missing, stale or declined result, failed finalizer, uncertain recovery, unanswered question, pure research report or future standing policy. A committed plan alone proves no fix.

Run one compare-and-close against the reviewed revision. Attach a backlink to the accepted run and the verified evidence. If the target requires its own return, answer or special proof, use its native flow or withhold the shortcut. Never fabricate a return, use force or copy the run's close flags. Deduplicate by target identity, run, generation and reviewed close epoch. A lost reply can redisplay a verified prior success. A reopened or differently closed target needs fresh review. Ordinary acceptance must still work offline. If the original cannot be reached, leave it open with a visible retry. This separation avoids a distributed transaction between the vault and SASE.

### Scope of the standing-bug follow-up

The linked `linked-standing-bug.md` snapshot describes daily file limits, daily and weekly summaries, and documentation that depends on intervening commits. Each triggered occurrence should eventually create a **fresh, ordinary Bob task** with its own anchor and the same target. Deduplicate the trigger by rule, target and occurrence or input revision, independently of redo generations. A skipped check creates nothing. A second trigger during a live run can coalesce or wait under a future policy. The standing target should forbid the close shortcut and ordinary one-shot triage. That policy belongs on the standing record when designed. Do not infer it from a title.

Avoid relying on recurring Bob rows or weakening signed-agent restrictions. The later producer needs a trusted, narrowly authorized Bob creation path that uses normal routing and eligibility. This task changes no routines, creates no standing records, and does not turn a bead into a SASE Goal.

## How to decide it is ready

Ship the envelope readers, guard and recovery before exposing the composer. Require compatible dispatch hosts and queue writers. Existing untargeted tasks, stored recipes, notes and generations keep their prior behavior. If scope needs to shrink, cut title search and the close shortcut first. Full-ID paste, a truthful preview, safe admission, live scope, recovery and a link to the original are the minimum useful version. If rollout stops, disable new arming while continuing to harvest and release existing assignments. Never strip the target to downgrade.

| Acceptance exercise | Pass condition |
| --- | --- |
| Type or paste a target, select Plan, then change machine during a pending check | One final selection, no accidental launch, exact writes preview, keyboard and narrow display usable |
| Empty Do, existing-task Capture, merge, split, tidy, archive, signed write, old client and malformed second target | Preserve a single choice or refuse safely. No fallback launch |
| Change only the opener after reserve, after gate display, or on the enrolled machine | No stale launch. A running attempt keeps its original identity |
| Two hosts plus an already-open triage gate race for the same target | Exactly one admitted worker. The loser names the winning run. Repeat with push conflict, relocation, offline store and crash after each boundary |
| Agent edits target, user edits Bob, plan starts, then original is canceled | Relevant changes reach the right workers once. Cancellation reaches only the active work, including queued successors |
| Partial plus evidence, thin done, host failure, redo, successful acceptance, repeated close, later reopen | No false close, one durable proof on confirmed closure, no stale replay |
| Two successive maintenance occurrences | Two distinct Bob runs and evidence trails, one open target. No duplicate daily occurrence |
| Private source, private target with public output, unknown visibility, moved route | Refusal before disclosure. Inspect draft, logs, ledger, prompts, notes, preview and gates for sentinel leaks |

### Evidence map

I inspected `sase` at `99426f979afc`, its pinned `sase-core` at `11490581e779`, `sase-bob` at `fe6c1e8b162a`, `bob-cli` at `21e50e82362f` and `bob-plugins` at `327dfce31b25`. Short source paths above are relative to `src/sase/`, `crates/sase_core/src/`, `src/bob_sase/` or `src/native/` in the named repository. The probes describe the current system. The proposed controls, handshake and shared admission behavior still need implementation and multi-host testing.

- **Launch and ownership.** SASE `bead/cli_work_task.py:184–187,457–469`, `bead/work_sase_block.py:68–75,241–253`, `bead/work_sase_swarm.py`, `bead/task_launch.py`, `bead/relocation.py` and `agent/launch_admission_beads.py`.
- **Live work.** SASE `bead/changes/session.py`, `bead/changes/reads.py`, `agent/bead_stop/scope.py:100–120,166–201`. Bridge `live_updates.py`, `live_reach.py`, `claim.py:1–30`, `launch_gate.py:1205–1254` and `docs/dispatch.md` under Draft, Revoke, Card reactions, Harvest and Plan requests.
- **Bob ownership and review.** Bob `agents/requests_cli.rs:38–41,203–216`, `agent_tags.rs:422–449`, `note_queue/dispatch.rs:423–451`, `agents/accept.rs:74–106`. Bridge `reactions.py:209–252,462–517` and `ledger/states.py`. Useful regression homes include `tests/e2e/test_real_sase_{blocks,redo,live,plans,authority}.py` in the bridge and `scripts/obsidian-task-card-agent-e2e.cjs` in the plugins.
- **Governing decisions.** SASE `decisions:rust-core-required`, `decisions:live-bead-not-snapshot`, `decisions:canceled-bead-stops-agents`, `decisions:host-owned-completion`, `decisions:project-labels-never-keys`, `decisions:goal-ledger` and `decisions:goals-host-binds`. Bob `decisions:task-owned-sase-blocks`, `decisions:capture-edits-sase-blocks`, `decisions:machine-owns-agent-request`, `decisions:queued-claims-land-on-edited-tasks`, `decisions:agents-wait-on-their-tag` and `decisions:task-text-stays-live-on-its-bead`, plus the card decisions above.

## Recommended solution

Build **Work on** in the existing Agent stage. Store one explicit `bead:<id>` on the task's SASE opener. Keep the original task intact, reserve it for a normal Bob run, and make all attempts visible from the original. Preserve the working plan and return flow. Let acceptance settle the Bob assignment, then offer a separately confirmed, evidence-backed close of the original. This gives an agent-filed bug a practical path to resolution and lets tomorrow's maintenance run use the same gesture without losing the standing problem.
