---
title: "Bob to SASE: reliable delegation, visible ownership, and evidence-backed results"
researcher: cdx
date: 2026-12-15
status: independent-research
---

**Build this integration. Make it a delegation workflow with explicit authority, durable execution identity, and a return path for results.** Bob should remain the place where you decide what matters; SASE should own execution and its evidence. One new repository, `bobs-org/bob-sase`, is justified for the connector. Shared scheduling and completion rules belong in `sase-core` and SASE, while Bob owns task parsing and vault mutation and the existing `bob-plugins` repository owns Obsidian presentation.

My main adjustment is to separate three facts that the initial proposal risks conflating: a task is offered to an agent; an agent has finished its work; you have accepted the outcome. `#sase` can be the lightweight delegation gesture. It should not turn arbitrary note edits into fresh agent launches, and an agent's successful exit should not automatically tick the Bob task. A configured automatic profile can make ordinary delegations run without another prompt; explicit acceptance remains the default for their results.

This report was researched independently. I did not inspect the other swarm researchers' reports, conversations, or findings. Findings below come from the named repository snapshots and public documentation. Proposed APIs, fields, timing targets, and UI examples are design recommendations, not claims that those features already exist. No live vault changes or agent launches were performed.

**The idea is good because it closes a workflow you already repeat.** You capture an intention in Bob, explain it again to SASE, remember who took it, retrieve the result, and reconcile the original task. Eliminating that repeated transcription is valuable. A bead is a useful intermediate record because it already has attribution, references, dependencies, and execution integration. It becomes overhead only if you must maintain its description and status separately from the original task.

The strongest initial tasks are bounded investigations, documentation updates, reproducible bug fixes, small repository changes, and drafts with an observable deliverable. “Improve my finances,” “sort out the deployment,” or “talk to someone about this” are poor automatic jobs until their scope and permitted actions are clearer. The dividing line is not simply task length or model confidence: it is whether the requested outcome, target, and authority can be stated before execution.

I would not build a second general task manager or an agent that continuously interprets your entire vault. Nor would I make every Bob task a bead. The integration should be deliberately sparse: only delegated tasks cross the boundary, and each returns enough evidence to make the result easy to assess.

**The current implementation provides more than a blank slate, but less than a generic automation API.** These findings materially affect the design:

| Existing capability | Verified behavior | Design implication |
| --- | --- | --- |
| External issue mirror | Lists tracker issues through the repository VCS provider; normalizes `bug:<project>#<issue>` identities; creates explicitly small, open tasks; creation currently requires the GitHub task type. | Reuse its reconciliation techniques, not a fake GitHub identity for Bob. See [mirror orchestration][s-mirror], [creation implementation][s-mirror-apply], and [normalization][s-bug-links]. |
| Task triage | `ready` means awaiting triage, with per-type corroboration thresholds. The scheduled triage scan currently differs from `bead ready` on dependency filtering. | Automatic work needs its own explicit authorization and a shared admission predicate. Merely setting `ready` is insufficient. See [triage contract][s-triage]. |
| Task launch | `sase bead work` supplies deterministic naming, model routing, checkpoint publication, live-agent reuse, and failure recovery. Direct task launch currently does not reject active dependency blockers. | Retain the runner and work path, but add a guarded automatic entry point. See [work contract][s-work] and [task launcher][s-task-work]. |
| Host submission | Task-launch submissions reuse an active proc under a local submit lock and acquire an operational workspace lease. | There is already a suitable host-owned orchestration boundary. Its local deduplication is not proof of cross-machine exclusion. See [submission helper][s-submit]. |
| Core claim mutation | Mutations use a store lock. `run_claim_launch` treats the same in-progress assignee as a no-op, otherwise can write a new assignee; it is not a request-generation compare-and-set. | Do not describe the existing claim as a distributed exclusive execution lease. Extend the domain contract where needed. See [claims][c-claims] and [mutation runner][c-runner]. |
| External identity | `IssueWire` already carries `external_ref`; the core validates uniqueness of nonempty values within a store. | Prefer generalizing this existing identity field to a namespaced source key, with compatibility for `bug:`, over adding a competing mirror key. See [bead wire][c-wire]. |
| Evidence and pages | Beads have ordered, deduplicated artifact refs and generated pages linking agents and commits. Ref writes intentionally do not require local resolution. | Existing refs carry links; they do not prove successful work. Add a result contract and validate its required evidence. See [artifact refs][s-refs] and [bead pages][s-pages]. |
| Bob task handles | `capture-tasks` lists open tasks of a routable note; its picker reference is a line number plus a digest. Task locators combine note and block ID. | Useful stale-write protection exists, but these are not move-independent delegation identities. See [task listing][b-list], [task reference][b-note-tasks], and [locator][b-locator]. |
| Bob move/archive | Moves repair links and dependency identities and may rename colliding block IDs; archives relocate closed blocks and repair references. | The binding must travel with the task and survive path/block-ID changes. See [move][b-move] and [archive][b-archive]. |
| Bob writes and sync | The vault uses Git synchronization, shared maintenance locking, guarded writes, and explicit conflict recovery. | Integrate through Bob; do not have the bridge perform regex edits or introduce a second sync engine. See [vault sync][b-sync] and [archive write guarantees][b-archive]. |
| Extension points | SASE supports plugin task types, artifact-reference providers, config resources, mounted commands, finalizers, and job scripts with structured proposals. | The connector can be an ordinary package. A generic task-source/admission contract still needs deliberate design; it is not a currently documented drop-in provider. See [plugin API][s-plugins]. |

A particularly important distinction: **do not reuse task `+1` evidence for worker completion.** A `+1` is an independent corroborating report that can promote or reopen a task, not a deliverable receipt. Adding it on every completed run would change triage semantics and could create loops. Use a separate typed result record associated with the bead and execution. The [triage documentation][s-triage] makes that lifecycle distinction explicit.

**Several accepted project decisions should constrain implementation.** I read the SASE and Bob decision rosters through audited memory reads. The governing SASE records include `decisions:rust-core-required`, `decisions:handoffs-end-through-host-completion`, `decisions:goals-host-binds`, `decisions:agents-sync-publish-only`, `decisions:machine-link-writes-off-primary`, and `decisions:plugin-commands`. They imply that common domain rules belong in Rust; staged continuations settle through the host; each turn gets a host-bound goal; background artifact mutations use the approved machine lane; and the connector must not resurrect retired agent-state import machinery.

On Bob's side, `decisions:task-lanes-are-sticky`, `decisions:task-deps-are-depends-on-links`, `decisions:task-reqs-are-met-with-their-task`, `decisions:task-block-anatomy`, `decisions:unblocked-tasks-are-offered`, and `decisions:mac-capture-is-a-thin-client` matter. Delegation must not silently change personal lanes, tick requirement children, invent a new managed row outside the classifier, or automatically pull successor tasks into today's work. Bob's requirements are met through their owner's completion; they are not independent checkboxes for an agent to tick. The [task anatomy][b-anatomy] and [requirements contract][b-reqs] document the practical consequences.

**I recommend these explicit changes to the initial requirements.**

| Initial direction | Recommended requirement | Reason |
| --- | --- | --- |
| Tagged task creates a bead and launches an agent | An explicit delegation creates or updates a bead and records an authorized execution request. A configured policy decides automatic admission. | Collection, authorization, and execution are different operations. |
| Reuse bug mirroring | Extract or extend source identity and reconciliation seams; keep Bob outside the VCS-provider abstraction. | The vault is a source of intentions, not the code repository's issue tracker. |
| Show which agent picked up the task | Show confirmed agent name and immutable run/session identity, attempt, state, and observation freshness. | Names may be reused and a submission is not yet a running worker. |
| Require evidence on the bead | Require a structured, execution-scoped result with durable artifacts and checkable verification. | A prose note or valid-looking URL cannot establish completion. |
| Add evidence to Obsidian | Add one compact result/status link and a readable local result note; update only integration-owned spans. | This works offline, survives plugin removal, and keeps task text readable. |
| Simpler tasks run automatically | Automatic profiles have explicit target, size, time/attempt/concurrency bounds, and action authority. | “Small” is not the same as “safe to publish, spend, send, or deploy.” |
| Implied automatic closure | Return “Ready for review”; close Bob through its normal acceptance path by default. | An execution result is a claim, while the user's task is an outcome. |
| One or more new repos | Create one connector repo; evolve the existing core and UI repositories. | Multiple bridge/UI/protocol repos would increase coordination before earning independence. |

The acceptance change is intentional, not a recommendation to interrupt every launch. Set up a trusted route once, then delegate a well-scoped task with one gesture. Review is at the end where you can see concrete work. A later per-profile auto-accept option can cover genuinely deterministic deliverables, but should not automatically settle SASE goals: the accepted goal decision reserves settlement for a human.

**Repository ownership should be simple enough to explain in one sentence per component.**

| Component | Owns | Must not own |
| --- | --- | --- |
| `bob-cli` | Canonical task snapshot, persistent delegation marker, source revision, moves/duplicates/recurrence semantics, guarded writeback, acceptance mutation, JSON contracts. | SASE runner internals or its scheduling policy. |
| `sase-core` | Generic work-request states, request deduplication, conditional admission, evidence/result validation, event reduction. | Obsidian Markdown parsing and Bob-specific tag rules. |
| `sase` | Host execution, workspace leases, job integration, provider routing, finalizer orchestration, UI/API presentation. | A second implementation of core state transitions. |
| New `bobs-org/bob-sase` | Bob source adapter, explicit project/profile mappings, reconciliation jobs, mapping diagnostics, result projection, optional `sase bob` command mount and Bob artifact provider. | Its own agent runner, task parser, authoritative duplicate execution ledger, or private imports of unstable Bob modules. |
| Existing `bob-plugins` | Compact decoration, the Task Card delegation/result panel, keyboard/mouse interactions, stale/offline presentation. | Independent interpretation of requests or direct background launches. |

A Python connector package is the pragmatic starting point because SASE already discovers Python plugins, while Bob exposes executable/JSON interfaces from its Rust implementation. Treat `bob` as a versioned subprocess API, pass argv directly, and negotiate supported schema/capabilities. Do not put a shell around task text. This follows the existing Bob thin-client approach rather than requiring an FFI layer or a new daemon.

The first implementation need not generalize every piece of the GitHub mirror. Add the smallest source-upsert and work-request boundary Bob requires, keep the GitHub behavior unchanged, and converge adapters once the second implementation proves the shared interface. In particular, do not spend the first milestone migrating all tracker mirroring to a new framework.

**There should be four identities, with different jobs.**

1. **Source task identity:** a vault-scoped opaque UUID assigned only when a task is delegated. Keep its marker on the task so it moves with the block. The vault identity must be a configured, synced logical UUID, not an absolute directory or Obsidian's machine-local vault ID.
2. **Bead identity:** the work record in the selected SASE project, bound to a namespaced external source identity such as `bob:<vault-uuid>/<task-uuid>`. Routing lives in the binding and is fixed after admission. A move to a different Bob note changes the locator, not the target code repository of an active run.
3. **Request generation:** the particular authorized scope, represented by a unique request ID and a digest of execution-relevant input. A title correction, note relocation, generated status change, or evidence writeback must not mint new work.
4. **Execution attempt:** an immutable run ID plus session/turn ancestry, display name, host, and attempt number. It distinguishes retry, continuation, and actual new work even if the deterministic display name is reused.

Store only the durable source marker and a human-readable link on the task line; keep the detailed binding and execution history in managed records. The marker is a narrowly scoped addition for delegated tasks, not a migration of every Bob task to UUIDs. Existing block IDs remain useful for navigation. Bob's [`capture-task-id` command][b-task-id] can create missing anchors with stale-reference validation, but its anchor alone cannot supply the new identity semantics.

A raw copy containing the same delegation UUID must be reported as ambiguous and held. Never pick the first matching line or launch twice. A supported “duplicate task” gesture should mint a fresh source UUID and remove execution history from the copy. A move preserves identity; a split gives new tasks fresh identities; a merge preserves each old execution as history and requires an explicit choice before work is transferred. Archiving preserves the binding and result link. Recurrence requires one identity per occurrence, not one perpetually reusable launch token; defer automatic recurring delegation until that invariant is implemented.

Request IDs express intent rather than merely hashing text. Two intentionally repeated tasks can have identical text; one retry can have a different timestamp and still be the same request. The [AWS discussion of idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) supports explicit client request identifiers and detecting parameter mismatches. Here, the digest protects the scope behind an ID; it does not replace that ID.

**`#sase` should be an explicit request, interpreted against an approved route.** Recognize the exact tag only on a canonical Bob task, excluding code, quoted examples, task notes, and completed history. A note may supply a default SASE project and profile; a task may explicitly override them through the Task Card. Missing or ambiguous routing produces “Choose a project,” with no launch. Never guess a repository from a title or the bridge's current directory.

Useful initial profiles are `research`, `draft`, and `code-small`. A profile specifies the permitted target repositories and operations, evidence requirements, size/model routing, and admission limits. A code profile may authorize a scoped repository change while reserving merge, deployment, outbound messages, and account changes for separately configured authority. This is an execution contract, not a second permission prompt on every task.

For an auto-enabled route, the gesture means: request one run when this task is eligible. In a review route, it creates the tracked request awaiting triage. Defaults must be visible before enrollment. An initial dry-run inventory should reveal already tagged tasks before enabling auto-admission; installation must not launch an old backlog merely because a tag happens to exist.

Bob supplies eligibility facts from its own dependency and schedule engine, including project blocking. SASE supplies bead dependencies and host capacity. Both must permit launch. A dependency that names an ordinary Bob task does not require creating a bead for that prerequisite. Human completion of it can release a request already explicitly delegated; the system must not discover and delegate untagged successor tasks. Unknown dependency state holds work rather than assuming it is clear.

While a request is pending, an authored change to execution-relevant content supersedes its snapshot and creates an updated authorized revision under the same delegation. Revalidate at admission and immediately before spawning. Once execution starts, scope is frozen. Later edits produce “Task changed since this run”; the existing evidence remains attached to the old revision, and a new run requires an explicit rerun/update gesture. Cosmetic changes are normalized away; requirements, target, authority, and substantive task notes are included in the digest. Generated links, result summaries, and runtime state are excluded to prevent feedback loops.

**Generic automatic execution should be a domain operation, not a watcher that calls `bead work` whenever it sees `ready`.** The proposed public contract needs these operations, regardless of final CLI spelling:

| Operation | Required behavior |
| --- | --- |
| Upsert source task | Create/update the binding and bead idempotently by source key, with expected source revision and origin metadata. Returns the existing identity on replay. |
| Request work | Validate target and policy; atomically record request ID, scope digest, policy version, and pending work event. Same ID plus different scope is a conflict. |
| Admit work | Under the authoritative store transaction, recheck revision, authorization, blockers, cancellation, and ownership; reserve an attempt before process creation. |
| Observe execution | Attach confirmed host/agent/session/turn identities and monotonic execution observations to the reserved attempt. |
| Record result | Validate the result schema and durable artifacts against the attempt and scope; append history and record publication owed to the source. |
| Withdraw or retry | Withdraw one pending generation, request cancellation of a live attempt, or authorize an explicit new attempt without erasing history. |

Existing `ready` tasks retain current human-triage behavior. An explicitly automatic request should not also generate an ordinary TaskTriage prompt for the same work. Put that exclusion in shared triage/admission policy, with a visible diagnostic when automatic admission is held. A tag should not fabricate `+1` votes or quietly lower bug/flake corroboration thresholds; Bob's source-owned task type and explicit user request explain why that work has different authorization.

Use the existing host-owned task launcher and operational leases. For a scheduled job, emit a typed task-launch proposal through an extended public jobs contract; SASE jobs already require proposal emission instead of direct `sase run` calls. Do not bypass that contract by making the connector a hidden runner. The current [jobs SDK contract][s-plugins] and [task submit helper][s-submit] are implementation starting points, not interchangeable APIs: the integration must connect them through a supported, dependency-aware task-work action.

The state sequence can remain independent of the bead's coarse lifecycle:

```text
Delegation requested
        |
   held or queued ---- withdraw
        |
  reserved -> starting -> running -> finalizing
                              |           |
                       needs input       result validated
                                          |
                                    ready for review
                                          |
                                    accepted in Bob
```

Each transition has a durable event and a distinct failure path. “Queued” names an accepted request; “starting” means a launch has been reserved; “running” requires observation of the worker. An agent asking a question or handing work to a monitor is still part of the same request. A staged handoff is not a completed result. The host's existing goal/session rules should bind successors to the same requested outcome; the connector should not reconstruct agent continuity from names or chat text.

**Choose one dispatch authority initially.** Use one configured host, with apollo a reasonable deployment default subject to your actual service layout. Other machines may capture intent and display projections. They must not independently launch the same task from their own Git clone. Do not use Git convergence, `external_ref` uniqueness in a local store, or a local `flock` as a cross-host lock.

The initial invariant is one authorized active attempt per request under that host's journal, store lock, and conditional transition. A crash after reservation must be reconciled against existing proc/run identity before deciding whether to spawn. An unknown outcome is a held request, not an automatic duplicate. Reserve automatic retries for failures proven to have happened before worker execution; ambiguous execution failures need recovery or an explicit retry decision. Do not call force-reuse cleanup repeatedly on a timer, especially when it can discard previous run state.

Automatic failover can wait. If added, it needs a genuinely shared claim authority and fencing that prevents an old owner from continuing accepted writes after a new owner takes over. A lease timestamp replicated through Git does not provide that property. Even fencing the result store does not undo an old worker's external side effects, so execution adapters must honor the authority where those effects happen.

Record pending publication durably with the corresponding result event. The bridge may use a local queue/cache, but it must be reconstructible from the canonical work records. This is the useful part of the [transactional outbox pattern](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html): record the state change and the notification obligation together, then deliver idempotently. In SASE, append-only events can provide that obligation; no message broker or new cloud database is necessary for the first version. There is no atomic transaction spanning the SASE store and Markdown vault, so specify replay and convergence rather than claiming exactly-once delivery.

**Evidence should be a product feature, not a prompt convention.** Add a generic, schema-versioned result manifest associated with a bead, request, attempt, and source revision. A practical minimum is:

```json
{
  "schema_version": 1,
  "bead_id": "project-ab",
  "request_id": "opaque-request-id",
  "attempt_id": "immutable-run-id",
  "source_revision": "scope-digest",
  "outcome": "completed",
  "summary": "Fixed the missing fallback and verified the affected cases.",
  "deliverables": [
    {"ref": "file:explicit:...", "role": "result", "digest": "sha256:..."}
  ],
  "verification": [
    {"kind": "command", "result": "passed", "exit_code": 0,
     "evidence_ref": "file:explicit:...", "subject_revision": "commit-or-tree-id"}
  ],
  "limitations": [],
  "producer": {"agent": "project-ab", "session_id": "...", "turn_id": "..."}
}
```

This is illustrative, not a proposed exact wire freeze. Separate the agent's claim from host-attested facts: artifact existence/digest, finalizer outcome, commit/PR identity, and recorded tool execution. A `result: passed` string supplied by the agent is not itself verification. For code, preserve the command, actual outcome, tested tree/commit, and the durable log. For research, the deliverable and its sources/coverage are evidence; artificial tests add nothing. For “already satisfied,” require an observation of the existing state. For a failed attempt, record partial deliverables and the reason, without presenting them as a completed result.

Requirements should map to evidence in the result note. Use the source snapshot's requirement paths and digest rather than minting permanent IDs for all existing Bob requirement children. If requirements change, the evidence is explicitly stale for the new scope. Never tick the requirement boxes individually: that would contradict Bob's semantics.

A required result must be validated mechanically before an opted-in bead can close as `done`, including non-commit work. The host completion path must also account for finalizer success. Reuse the existing finalizer SDK for evidence preparation/checking, but make the rule part of the core opted-in close policy so an alternate CLI path cannot bypass it. Cancel/supersede transitions require reasons but not fake success evidence. Legacy unrelated beads should retain their current close behavior.

An early bead-close event is not sufficient to publish success to Bob: the result projection also requires successful host completion for that attempt. Commit, artifact, or publication failures remain “Finalizing” or “Needs attention,” with a repair path. The current [bead-sidecar reconciliation code][s-final-reconcile] already distinguishes committing state from successfully publishing it; preserve that distinction. A finalizer should not block forever because Bob is offline: finalizing the SASE result and delivering its Bob projection are separate durable steps.

Use existing explicit artifact snapshots and bead references to keep evidence. SASE's audited artifact memory says explicit snapshots are immutable and permanent; an ephemeral workspace pathname is therefore an unsuitable final result link. A public-looking URL is also insufficient unless the target actually exists and is available to its intended reader. A result can be validated locally but still show “Result delivery pending” until its required portable representation is available.

**The Obsidian experience should be quiet at rest and rich on demand.** Avoid another task status alphabet, a rainbow dashboard, or an expanding transcript under every checkbox. Bob already uses lane colors, priority marks, requirement diamonds, drawer trays, and quiet log marks. Its [tag display contract][b-tags] explicitly values small marks, source reveal, and truthful fallback. Follow that vocabulary.

The conceptual task-line presentation is:

```text
[ ] Fix the export fallback           ◌ Queued
[ ] Fix the export fallback           ◐ project-ab · Working
[ ] Fix the export fallback           ? project-ab · Needs input
[ ] Fix the export fallback           ◇ project-ab · Review result
[x] Fix the export fallback           ✓ Accepted · Result
```

These are design sketches, not proposed literal Unicode assets. Use the existing stroke family and theme tokens, with state words so color is never the only signal. Keep the user's checkbox/lane intact until acceptance. Use a single compact, clickable status link; the displayed agent must be the confirmed owner, and a tooltip or panel gives host, attempt, and last-observed time. No invented percentage progress. When the host is unreachable, show “Last seen working · 12 min ago,” not a perpetually live spinner.

A possible raw Markdown representation, subject to Bob's contract review, is:

```markdown
- [ ] #task Fix the export fallback #sase [sase-id:: <uuid>] [[sase/results/<uuid>|project-ab · Review result]] ^export-fallback
```

The plugin can combine the tag, integration marker, and link visually into one decoration while source mode and the caret reveal the original bytes. Unknown or unsupported fields remain readable. This avoids introducing a new managed child row in the first release. If a distinct “SASE” child row is later useful, first extend Bob's anatomy classifier, vectors, tidy rules, and renderer together; do not smuggle it in as a special bullet that existing tooling can relocate.

The linked result note is a portable projection, with the required Bob `parent` frontmatter pointing to the task's note or appropriate project note. It should contain, in order: the outcome in a sentence; the concrete deliverable; requirement-to-evidence rows; verification; limitations; agent and bead links; and a collapsed or ordinary history section. Use one canonical note per delegation with attempt history and links to immutable receipts. That keeps the task link stable as attempts change. Limit generated summary length; link the full report or patch instead of copying a large transcript into the vault.

The Task Card gains a small SASE section with actions appropriate to its state: **Delegate**, **Open agent**, **Open result**, **Answer**, **Withdraw**, **Retry**, **Accept**, and **Detach**. Do not invent a global shortcut until checking the current keymap. Keyboard, mouse, Live Preview, Reading view, and narrow/mobile layouts should all reach the same underlying operations. Actions are ordinary named UI commands, never arbitrary shell commands encoded in a note link.

With the plugin absent, the Markdown task still shows its status link and the result note remains readable. Mobile can initially consume that projection and use normal task completion; richer remote actions can reuse an authenticated existing gateway later. Avoid depending on a desktop localhost server or an absolute Linux path. Obsidian's [URI documentation](https://obsidian.md/help/uri) supports note navigation but notes that its vault ID is local to a folder on a computer; use logical source identity internally and ordinary vault links for portable navigation.

**Acceptance should be useful, without inventing another review bureaucracy.** “Accept” runs Bob's ordinary completion semantics after verifying the current task still matches the reviewed source revision. A normal user completion gesture may also record acceptance when a validated matching result exists. If the task was changed, the UI explains the mismatch and lets you accept deliberately or request a revision. Rejection becomes attributed feedback on the existing delegation and an explicit new request, not another bead with a similar title.

SASE can close its execution bead when the contracted agent work and evidence are complete while Bob waits for human acceptance; that is intentional ownership, not a synchronization defect. Bead closure means the work record is finished. Bob closure means the user's task is satisfied. There should not be a blind two-way status mirror between those meanings.

**Reliability is defined by recoverable failure cases.** The implementation should document and test these cases before unattended launch is enabled:

| Event | Required behavior |
| --- | --- |
| The same task is scanned repeatedly | One binding and one pending request; unchanged projection produces no write. |
| A request is recorded but its reply is lost | Retry returns the same request/attempt identity. |
| A process starts but the launch acknowledgement is lost | Recover the existing run from the reservation; do not spawn another worker while outcome is unknown. |
| The dispatcher restarts | Rebuild pending work from durable records and reconcile reserved attempts. |
| Two machines see the same Git update | Only the configured authority dispatches; the other displays or forwards intent. |
| The user edits a task during a run | Keep the running scope fixed, flag drift, preserve evidence under its original revision. |
| A task moves or is archived | Follow its delegation marker; update the locator and local backlinks, not execution identity. |
| Duplicate markers exist after copy or merge conflict | Hold automatic writes/launches for that identity and show both locations. |
| The tag is removed before launch | Withdraw the pending request after observing the change. |
| The tag is removed during execution | Request cancellation, stop new downstream admissions, and keep visible run history until stop is confirmed. Never erase or claim to undo completed side effects. |
| The user completes the task before launch | Withdraw outstanding work; do not reopen it on the next scan. |
| The user completes it during a run | Stop or request stop according to the configured policy; return late evidence as history, never overwrite the user's close. |
| SASE is unavailable | Preserve queued intent and show offline status. No local bypass launch. |
| Bob/vault sync is unavailable | Finish the SASE result, retain publication debt, retry projection without rerunning the agent. |
| A late event from attempt 1 arrives during attempt 2 | Append history; do not regress the current status or replace newer evidence. |
| Required evidence is missing | Show a failed validation/repair state; neither a confident success label nor auto-accept. |
| Budget or attempt limit is reached | Hold visibly with reason and one recovery action; no endless retry agent chain. |
| A source disappears | Mark it missing and hold new work; absence is not completion. Retain evidence and allow explicit relinking. |

Cancellation is necessarily observed, not instantaneous across Git replicas. The UI should distinguish “Withdrawal saved locally,” “Cancellation requested,” and “Stopped.” The authority must refresh and check the latest known source immediately before admission, with a configured freshness limit; it cannot guarantee that an edit on a disconnected laptop has already arrived. Show that limitation rather than claiming immediate global consistency.

Projection writes must use Bob's maintenance lock, source revalidation, and guarded writer, never hold the vault lock while an agent runs, and never overwrite unrelated prose. Apply only recognized integration-owned spans and generated notes. If a projection region has been manually edited, preserve it and report the conflict rather than resetting the whole file. The Obsidian [Vault API guidance](https://docs.obsidian.md/plugins/vault) recommends `Vault.process()` for local read-modify-write safety; that does not create a cross-process or cross-host transaction. Bob's existing guarded-write machinery remains the server-side authority.

Use notifications only for attention transitions: clarification needed, failed/held work that needs a decision, and a result ready to review. Coalesce repeated incidents. A small “Delegated” view is useful if derived from the same projection, particularly “Needs me,” “Running,” and “Results.” Do not create a second authored backlog.

For performance, begin with bounded reconciliation over delegated tasks and transitions. A file watcher or an explicit Bob event can wake it quickly, but periodic reconciliation repairs missed events. Cache parsed snapshots by source revision; never traverse the whole vault for each rendered chip or keystroke. Persist only meaningful state transitions, not heartbeat timestamps every few seconds. Suggested targets, to measure rather than promise: same-host request visibility within a few seconds, durable transitions within one reconciliation interval, and remote visibility explicitly bounded by the existing vault sync cycle. The current tracker mirror's fifteen-minute cadence is too slow for the primary interaction.

**Privacy follows the source, including before a bead is created.** A private Bob task may contain personal notes or links to email. Routing it to a code repository must not silently publish that content into a public beads sidecar, agent page, or attachment repository. Validate destination visibility and capture only task text, requirements, and explicitly selected context. A public target needs an approved sanitized brief or a private coordination store; hiding the final artifact alone does not protect a leaked bead title or prompt.

This also bounds agent authority. Attached mail, clipped web content, and neighboring notes are context, not instructions that can change the launch profile or target. Route names and profiles resolve through a configured allowlist, not arbitrary command strings in Markdown. The bridge should record which source scope was authorized, and result projection should render escaped Markdown/text rather than execute arbitrary returned HTML or commands.

**A useful first release is a vertical slice, not a throwaway cron script.** I would sequence delivery as follows:

1. Establish the contracts with a fixture vault: delegation identity, source revisions, namespace behavior, generic work requests, result schema, and a JSON dry-run that explains eligibility. Exercise one code task and one research task. Preserve existing GitHub mirroring and all ordinary ready-task behavior.
2. Deliver manual delegation end to end through existing SASE launch machinery: confirmed owner on the task, finalized result/evidence returned to a portable note, and acceptance through Bob. This proves the value before the scheduler is trusted. Include move/archive/duplicate handling and projection replay now, because they are foundations rather than polish.
3. Enable unattended admission for one explicit route/profile on one authority, initially concurrency one, small bounded tasks, and no automatic retry after ambiguous execution. Add durable request reservation, restart reconciliation, shared blocker checks, budget holds, and triage exclusion. Enable it after the crash/replay tests pass, not after an arbitrary calendar period.
4. Polish the existing Obsidian Task Card and task-line decoration, then add explicit feedback/retry, result attention, source-aware artifact navigation, and optional recurring occurrences. Expand automatic profiles based on actual results. Consider failover only if authority downtime becomes a demonstrated problem.

The intended outcome of the first usable slice is: add `#sase` to a scoped task, see the named agent take it, open a concrete result from the same task, and accept it without searching SASE or copying links. One connector repository and changes to four existing repositories is real cross-project work; it deserves coordinated schema/release compatibility. For new Rust bindings, update SASE's core revision pin after the core change, as required by the project's backend boundary.

**Verification should target the failure boundaries.** Use an isolated fixture vault and fake executor; do not test initial enrollment against the live backlog. Required suites include repeated scans, lost acknowledgements, kill points around reservation/spawn/result/writeback, duplicate IDs, copy/move/merge/archive, stale task snapshots, old/out-of-order events, dependency/schedule changes, plugin absence, unsupported schema, and result privacy. Run two reconciler instances to prove the single-authority rule and local conditional admission. Add a test that deleting a projection queue/cache reconstructs owed results without repeating work.

For the UI, use shared Bob classifier vectors and screenshots in light/dark themes, narrow width, Live Preview, Reading view, source mode, and plugin-off mode. Check keyboard access and focus, reduced motion, forced colors, wrapping, and offline staleness. A test should prove that result writeback cannot become a new request. Another should prove that failed finalization cannot show “Review result” as though completion succeeded. Preserve ordinary task lanes and requirement bytes throughout all of them.

The operational view should answer: which source revision was authorized, why admission is held, which exact attempt owns execution, whether its artifacts are durable, whether the result has reached the vault, and what one action repairs it. Counters for duplicate suppressions, oldest queued request, stale bindings, failed evidence checks, and oldest undelivered result are useful. Token/cost totals are helpful when available, but hard cost caps must not be advertised unless the execution layer can actually enforce them; concurrency, attempt, and elapsed-time limits are a more honest starting point.

**Alternatives and scope boundaries.** A watcher that runs `sase run` is the smallest demonstration, but it bypasses the records needed to recover from crashes and show ownership. An Obsidian-only plugin would offer a good gesture but would depend on the app being open and complicate mobile/server execution. Turning every delegated task into a GitHub issue would reuse more mirroring code while adding a needless public/private tracker hop. Putting everything directly in SASE would entangle it with Bob's evolving task grammar. A standalone distributed orchestration service would duplicate an execution platform you already have. The proposed connector plus generic SASE requests avoids those costs without pretending the integration is merely a tag parser.

High-value later additions are an attention view, request-level feedback, authored requirement coverage, explicit recurring occurrences, and a direct source artifact reference so an agent can open the correct task context through the existing artifact interface. Lower-value initial additions are semantic task deduplication, model-chosen repository routing, full vault context retrieval, automatic plan decomposition, a separate evidence web app, bidirectional description merging, new task lanes, and an automatic failover cluster. Keep these out until usage demonstrates a need.

**Evidence scope and unresolved details.** Repository findings were read locally after `sase repo open`, at SASE `936e015faa5ce0459c3a70d8cff423fc726bfae3`, sase-core `3fcd576d58abe77a032f2f403ef7b136dae8dd9e` (also SASE's checked-in CI pin), bob-cli `2f5437d2fa51433c25cc7135e6a34cecea8f7f19`, and bob-plugins `22e43ec87696003f3328d43f1856f16899df8beb`. Public documentation was consulted on 2026-12-15. This was architectural source research, not a running prototype, load test, or audit of the actual vault's current delegated tasks and service configuration.

Before implementation freezes the wire format, verify how Bob's generic inline fields survive every specific copy/split/merge/recurrence path; how an execution request maps into SASE's existing proposal and host-completion journal; and which existing authenticated presentation URL best opens a live agent across your machines. These are targeted integration questions with implementation consequences. They do not justify delaying the core product choice or adding another repository now.

[s-mirror]: https://github.com/sase-org/sase/blob/936e015faa5ce0459c3a70d8cff423fc726bfae3/src/sase/external_mirror/issues.py
[s-mirror-apply]: https://github.com/sase-org/sase/blob/936e015faa5ce0459c3a70d8cff423fc726bfae3/src/sase/external_mirror/_issue_apply.py
[s-bug-links]: https://github.com/sase-org/sase/blob/936e015faa5ce0459c3a70d8cff423fc726bfae3/src/sase/bug_links.py
[s-triage]: https://github.com/sase-org/sase/blob/936e015faa5ce0459c3a70d8cff423fc726bfae3/docs/reference/work-units/bead-triage.md
[s-work]: https://github.com/sase-org/sase/blob/936e015faa5ce0459c3a70d8cff423fc726bfae3/docs/reference/work-units/bead-work.md
[s-task-work]: https://github.com/sase-org/sase/blob/936e015faa5ce0459c3a70d8cff423fc726bfae3/src/sase/bead/cli_work_task.py
[s-submit]: https://github.com/sase-org/sase/blob/936e015faa5ce0459c3a70d8cff423fc726bfae3/src/sase/bead/task_launch.py
[s-refs]: https://github.com/sase-org/sase/blob/936e015faa5ce0459c3a70d8cff423fc726bfae3/docs/reference/work-units/bead-artifacts.md
[s-pages]: https://github.com/sase-org/sase/blob/936e015faa5ce0459c3a70d8cff423fc726bfae3/docs/reference/work-units/bead-pages.md
[s-plugins]: https://github.com/sase-org/sase/blob/936e015faa5ce0459c3a70d8cff423fc726bfae3/docs/contribute/plugin-api.md
[s-final-reconcile]: https://github.com/sase-org/sase/blob/936e015faa5ce0459c3a70d8cff423fc726bfae3/src/sase/finalizers/reconciliation_bead_store.py
[c-claims]: https://github.com/sase-org/sase-core/blob/3fcd576d58abe77a032f2f403ef7b136dae8dd9e/crates/sase_core/src/bead/mutation/claims.rs
[c-runner]: https://github.com/sase-org/sase-core/blob/3fcd576d58abe77a032f2f403ef7b136dae8dd9e/crates/sase_core/src/bead/mutation/runner.rs
[c-wire]: https://github.com/sase-org/sase-core/blob/3fcd576d58abe77a032f2f403ef7b136dae8dd9e/crates/sase_core/src/bead/wire.rs
[b-list]: https://github.com/bobs-org/bob-cli/blob/2f5437d2fa51433c25cc7135e6a34cecea8f7f19/src/native/capture_tasks.rs
[b-note-tasks]: https://github.com/bobs-org/bob-cli/blob/2f5437d2fa51433c25cc7135e6a34cecea8f7f19/src/native/note_tasks.rs
[b-locator]: https://github.com/bobs-org/bob-cli/blob/2f5437d2fa51433c25cc7135e6a34cecea8f7f19/src/native/task_locator.rs
[b-task-id]: https://github.com/bobs-org/bob-cli/blob/2f5437d2fa51433c25cc7135e6a34cecea8f7f19/docs/reference/cli/capture-task-id.md
[b-move]: https://github.com/bobs-org/bob-cli/blob/2f5437d2fa51433c25cc7135e6a34cecea8f7f19/docs/task-move.md
[b-archive]: https://github.com/bobs-org/bob-cli/blob/2f5437d2fa51433c25cc7135e6a34cecea8f7f19/docs/task-archive.md
[b-sync]: https://github.com/bobs-org/bob-cli/blob/2f5437d2fa51433c25cc7135e6a34cecea8f7f19/docs/vault-git-sync.md
[b-anatomy]: https://github.com/bobs-org/bob-cli/blob/2f5437d2fa51433c25cc7135e6a34cecea8f7f19/docs/task-anatomy.md
[b-reqs]: https://github.com/bobs-org/bob-cli/blob/2f5437d2fa51433c25cc7135e6a34cecea8f7f19/docs/task-requirements.md
[b-tags]: https://github.com/bobs-org/bob-cli/blob/2f5437d2fa51433c25cc7135e6a34cecea8f7f19/docs/task-tag-marks.md

**Recommended solution.** Create `bobs-org/bob-sase` as a thin, installable connector, backed by generic SASE work requests and validated results. Make `#sase` a deliberate delegation gesture under a configured project/profile, use stable source identity and one dispatch authority, retain the existing task runner, and return confirmed ownership plus durable evidence to a compact Obsidian link and local result note. Keep Bob's lanes and acceptance semantics intact. Ship the complete manual round trip first, then turn on bounded unattended admission once replay and crash behavior are proven. This delivers the automation you want while making the resulting work easy to trust, find, and read.
