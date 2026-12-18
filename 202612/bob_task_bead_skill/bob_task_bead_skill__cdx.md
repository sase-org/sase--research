# Claiming a Bob task from an agent already doing the work

*Independent engineering assessment · cdx · 18 December 2026*

**Build `/bob_task_bead` as a small front end to a guarded operation in `sase-bob`.** The useful gesture is “this agent is already doing this task, put its result on the task’s card.” The hard part is proving which run owns the result. Today the manual command can link the task, and tagged dispatch can deliver a verifiable review. Neither operation alone does both for an arbitrary running agent.

I would preserve one Bob task, one managed Agent Note per attempt, one accountable worker and a review backed by host evidence. I would explicitly drop the idea that claiming must repeat the launch. For work that has yet to start, ordinary delegation is still the best path.

## What the request commits us to

I read the requested `^bob-task-bead-skill` block in `sase.md`, its children, `bead:sase-1yx`, the active child `bead:sase-1yx.8.1`, and their plans `plan:202612/bob_loop_umbrella.md` and `plan:202612/bob_loop_epic4_real_mix.md`. The product test is whether the person reviewing the task in Obsidian can tell who took it, what happened, what to verify, and what action is available. A file named after an agent is only part of that contract.

The task itself illustrates two distinct decisions. The targeted Bob lookup found one eligible, untagged, unlinked Next task. On this host, `sase bob preview --task … -f json` resolved its project, reported public output stores, and refused direct dispatch (`not_dispatchable`) and plan/research (`later_epic`). **A task can be eligible in Bob while a particular host cannot dispatch it.** These are local observations, not a statement about the writer host. The umbrella still showed the plan/research work and rollout in progress. Installed code, enabled modes and proven deployment are separate facts.

I did not claim the task, change its state, or run a real delegation. Research into a proposed feature is not delivery of the feature. A swarm contributor also lacks authority to bind the swarm.

## Why the obvious implementation falls short

| Existing path | What it provides | What the skill would still lack |
| --- | --- | --- |
| `#bob(demo:parser)` at launch | Reads one task, quotes it as data, binds the lead, interprets the final `bob-return` block. Failure leaves the launch unbound. | It runs as workflow steps. Invoking a skill mid-turn cannot retroactively install the post-step. It uses manual result semantics. |
| `sase bob bind demo:parser NAME -r RUN` and `sase bob refresh` | Repairs a missed link, creates a manual running note, and can recover a finished run on its host. | No dispatch reservation, enforced return or delegated progress. Bind selects the newest matching local run if the key is omitted. Refresh skips terminal notes and other hosts. |
| `#agent`, `#agent_plan`, `#agent_research` | Writer-controlled intake, eligibility and exposure checks, one request generation and `bob` bead, guarded note writes, launch authorization, harvest and card reactions. | The system expects to launch the work. Submitting a second request can race the agent already working. |

The source establishes four consequential differences.

1. **A link can displace another owner.** [The repair command](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/bridge.py#L85-L143) passes no expected digest. [The macro](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/macro_steps.py#L105-L209) does pass one, but rereads and retries once. [Bob’s bind planner](https://github.com/bobs-org/bob-cli/blob/e4fcad51d36e2c4e694cd61ab0b10a84efcc799d/src/native/agents/bind.rs#L174-L365) can replace another link, consume a delegation tag, raise the lane and stamp the Work Log. A retry that only refreshes the digest can take over a freshly edited task.
2. **A manual review is weaker.** [Manual settlement](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/returns.py#L162-L176) can produce `review` from an agent’s own evidence strings and `review_thin` from a missing block. [Enforced settlement](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/enforcement.py#L212-L255) requires host settlement, a done-closed bead and its structured return for Review. An explicit no-evidence reason gives thin review. A missing return fails. [Refresh](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/bridge.py#L196-L327) cannot supply the missing contract.
3. **The distinction is visible.** [Chip activation](https://github.com/bobs-org/bob-plugins/blob/0ff2cc93d57f865e1d3d1add64ec9727649f80ff/plugins/bob-ledger-tools/src/142m-agent-chips.js#L430-L437), [card actions](https://github.com/bobs-org/bob-plugins/blob/0ff2cc93d57f865e1d3d1add64ec9727649f80ff/plugins/bob-ledger-tools/src/142n-agent-card-model.js#L263-L279), [dashboard inclusion](https://github.com/bobs-org/bob-plugins/blob/0ff2cc93d57f865e1d3d1add64ec9727649f80ff/plugins/bob-ledger-tools/src/244a-plugin-agents-dash-model.js#L185-L197) and [the reaction worker](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/reactions.py#L151-L176) all distinguish dispatch ownership. The dashboard also checks request/bead identity. Changing a frontmatter string would expose controls with no responsible backend.
4. **The bead and the running process have different identities.** The [task type](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/task_types.py#L72-L144) is bridge-created only. [Normal work](https://github.com/sase-org/sase/blob/93822a2202361c59ccf24a0762bb73712d297854/src/sase/bead/work_env.py#L88-L133) sets a bead at launch. [Finalizer context](https://github.com/sase-org/sase/blob/93822a2202361c59ccf24a0762bb73712d297854/src/sase/finalizers/_declaration_context.py#L318-L341) uses that assignment. [Direct and plan harvest](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/harvest.py#L229-L278) normally look up the worker by bead ID. A late claim cannot rename the running session, rewrite its launch history, or change its parent process by exporting a variable in a shell.

### What I reproduced

I ran the installed Bob CLI (`0.10.0+55.ge4fcad5`) on disposable Markdown fixtures with separate vault, home, configuration, writer pin and lock. The following are observed results, independent of the live vault.

| Probe | Observed result |
| --- | --- |
| Target an untagged `[*]` task, then bind A with its digest | `mode=null` on read. One `origin=bind`, `mode=manual`, `state=running` note, one link, one pickup and an In Progress task after bind. |
| Replay A with the original digest, then with the current digest | First exit 3, `digest_mismatch`. Second `changed=false`. A successful write itself changes the digest. |
| Bind the same A/run to a second task | Exit 2, `agent_run_bound`. |
| Bind B to the first task using its current digest, then run A again without an expectation | B replaced A. A replaced B. Three pickup rows, two notes, one visible link. |
| Try a blocked task, a done task and a tagged Ready task | Blocked gained a link and log while remaining blocked. Done refused. The Ready task lost `#agent_plan` and gained a manual-origin note with mode `plan`. |
| On the test writer, claim an untagged task with a request and bead, then replay and manually bind the same name | The claim succeeded. Exact replay with a fresh digest wrote nothing. Manual bind reported `adopted=true` and left the original request and claimed state intact. |
| Claim that task with a **different** request and **different** bead using the fresh digest | The link was replaced again. Bob’s per-agent conflict check is insufficient for task-wide exclusivity. |

The last two rows matter most. **Bob already accepts a dispatch claim against an untagged locator.** It needs the bridge to supply mode explicitly, enforce ownership before writing and own the resulting lifecycle. In the fixture, omitting mode on that claim yielded `manual`. See [slot matching](https://github.com/bobs-org/bob-cli/blob/e4fcad51d36e2c4e694cd61ab0b10a84efcc799d/src/native/agents/bind.rs#L634-L710) and [the bridge client](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/bob_client.py#L270-L331). Bob’s “adoption” means a later bind recognizes a pre-existing claim. It does not enroll an arbitrary run in SASE dispatch.

## Requirements I would change

| Adjustment | Reason and acceptance boundary |
| --- | --- |
| **Narrow “explicitly related” to “explicitly assigned as the work.”** | Accept an exact note plus block ID, a block link, or a trusted task selection and a clear instruction to deliver that task. A quoted link, dependency, mention in a note, example, similar title or background research gets no write. No vault-wide matching. |
| **Define parity by the result and controls.** | Preserve the chip, one Bob-owned note per generation, status, agent summary, verification, evidence, dashboard and human review actions. An already authorized worker needs no new launch gate, grant, queue entry or second model call. Keep all approval gates for future work. |
| **Keep the two meanings of claim separate.** | The agent requests an association. The bridge owns the request and Bob writes the note. SASE’s runner owns bead reservation. Never tell an agent to create `task(bob)`, set `claimed`, mark it ready, or close the Obsidian task. |
| **One accountable owner per generation.** | An exact replay returns the existing identity without a second pickup. Conflicting owners, a pending tag or a different assigned bead stop the write. New work on a returned task uses explicit human redo or re-delegation. Descendants inherit the association. |
| **No silent downgrade.** | A refused, unverified or unavailable claim must be visible. Continue independently authorized work when appropriate, without promising tracking or copying vault material into a public result. Manual bind stays a deliberate lower-capability repair. |

For example, “Implement the task at `[[demo#^parser]]`” qualifies. “Read `[[demo#^parser]]` for context on this bug” does not. “Research how to implement that feature” leaves the implementation unclaimed unless the person explicitly delegates a research result for that task. When that distinction matters, clarify the deliverable before touching the task.

## Which design earns its cost?

| Option | Advantage | Deciding drawback |
| --- | --- | --- |
| Document `#bob` and wrap `bind` | Smallest change for a personal breadcrumb. | Different review semantics and no dispatch card. Too weak for the stated goal. |
| Add a tag or synthesize a tagged observation | Reuses ordinary intake. | Asks the scheduler for another worker. Removing the tag or racing to consume it does not safely cancel the request. |
| Give manual notes their own action, progress and evidence pipeline | Keeps arbitrary names and requires no new tracking bead. | Duplicates the machinery for guarded returns, plan ancestry, redo and visibility, including changes to three UI filters. |
| **Let the bridge manage a generation whose executor already exists** | Reuses note, bead, review and UI contracts. Keeps the running agent’s identity. | Requires durable execution identity, a no-launch rule enforced through recovery, and a verified handoff to descendants. |

If starting from a task before any worker exists, use the ordinary delegation path. It already solves all of the identity problems at a cheaper point. Reserve the new operation for an agent that is already running. Do not change the meaning of existing manual `#bob` launches during this work.

## Proposed implementation

### 1. Put the policy in the command and the invitation in the skill

Ship `src/bob_sase/skills/bob_task_bead.md` with `name: bob_task_bead`, `skill: true` and a short description that tells agents **when to use it and when to abstain**. The existing [plugin registration](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/pyproject.toml#L47-L71) already exposes `bob_sase`. [SASE discovers sibling skills](https://github.com/sase-org/sase/blob/93822a2202361c59ccf24a0762bb73712d297854/src/sase/macro/loader_skills.py#L230-L248) and [gives canonical local sources precedence](https://github.com/sase-org/sase/blob/93822a2202361c59ccf24a0762bb73712d297854/src/sase/macro/loader.py#L266-L283). The research plugin’s `skills/mermaid_diagrams.md` is a working precedent. The personal `bob_query` and `bob_ref` templates live under `home/sase/skills/` in chezmoi. Use that path only for a personal override. Avoid two sources with the same name and never hand-edit generated provider copies.

I would start the skill with this instruction.

> Use when the user assigns this agent a specific, anchored Bob task to deliver. Run the claim before work or a plan handoff. Skip background references, already-managed requests, helpers, non-lead swarm members, and inherited phase work. If the bridge refuses, report its reason. Never add a tag, run a second worker, or edit the vault to force a claim.

Use the generated skill-use audit. Avoid putting the locator or task text in the audit reason. For trusted task-selection launchers, include an explicit instruction to invoke the skill. Do not rely on every provider choosing a skill from prose alone.

These commands are **proposed**. The current `preview` command is read-only and cannot confirm claim authority.

```sh
sase bob claim --task 'demo:parser' --mode direct --dry-run -f json
sase bob claim --task 'demo:parser' --mode direct -f json
```

Default to dry-run when intent is uncertain. The mutating call must repeat every check. Resolve the agent, project, session, original run, host and clan from host records using [launch facts](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/launch.py#L49-L84) as lookup inputs. Accept no caller-selected owner or arbitrary bead ID. Require agreement with the exact running host record. Apply [the research lead rule](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/fanout.py#L69-L95) and additionally skip native helpers and phase workers. Helpers can inherit the root environment, so environment values alone cannot prove root status. Use provider guards where available and document the residual limit (`decisions:helpers-return-roots-declare`).

Return a versioned result with `attached`, `already_attached`, `skipped`, `conflict`, `refused` or `pending_repair`, a stable reason code, and only the identifiers and delivery obligations needed by the caller. Only the first two indicate ownership. Do not echo task content. A retry after uncertain acknowledgement should query the same association.

### 2. Give the writer one decision point

The writer should coordinate through the existing [ledger lock and reservation rules](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/ledger/store.py#L396-L502). Retain the task anchor and generation, full request ID, publication key `bob:req:<digest12>`, project key, mode and policy snapshot. Store the actual worker identity separately from the bead. Add an execution source such as `launch` or `attach`, original session/run identity, writer-observed host, and the returned note stem. Existing rows default to `launch`. The short digest is a lookup key, never authority.

1. **Qualify.** Resolve one anchored task through `BobClient.request_for_task`. Use [task refusals and routing](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/scan.py#L265-L391), mode capability checks, project equality by key, source restrictions and [all required output stores](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/visibility.py#L47-L58). Require enforcement, writer capability, an enabled and healthy bridge, caps and no intake trip. A failed writer check must precede publishing a bead. Add a read-only Bob writer capability check if needed, retaining the pin on every actual write. Never probe by mutating.
2. **Check both directions.** Under the writer lock, consult the current generation and the session’s existing association, then resolve linked notes and compare the full identities. Same owner plus same request returns the prior result. Conflicts, unexplained prior links, multiple candidates, tagged work already in flight and ambiguous moves stop here. Reject unanchored input initially. A fresh digest protects against a race after a read. It says nothing about who is entitled to replace the owner already observed.
3. **Reserve before side effects.** In one ledger transaction, enforce uniqueness for the active anchor and owning session, persist the execution source and recovery identity, and count a new generation once against the admission budget. No launch-cap debit for an attach. Reuse [draft and adoption checks](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/draft.py#L414-L496) for one bridge-owned `bob` tracking bead. Use a deliberately minimal public description, retaining [the existing snapshot filter](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/draft.py#L185-L203) as an upper bound. Never expose note paths, notes, private links, images, raw feedback or unfiltered errors.
4. **Attach without scheduling.** Have the host validate and record the already-running session against the new bead before exposing it for work. Keep it out of all normal worker selection, including direct `bead work`, claim recovery, gate repair, approved grants, stranded-work recovery and triage fallback. Persist this distinction on the bead or in host-visible ownership state from creation. A check only in the plugin’s successful path leaves a crash window. Refuse a different pre-existing assignment. Do not change goal ownership, existing finalizer obligations or earlier commit attribution.
5. **Write the note through Bob.** Re-read ownership, route and task under the same policy. Call the existing `BobClient.claim` with explicit mode, current full digest, request ID, bead, project, size and visibility. The note keeps `origin: dispatch` because the bridge now truly manages the generation. Retain the bead as the note identity and show the actual worker separately, for example in a sparse worker field rendered by the card. Guard against suffixed stem collisions. Reactions and harvest currently address notes by bead ID, so either require that exact stem before writing or use the verified returned stem throughout. A conditional no-replace option under Bob’s vault lock would strengthen the contract.
6. **Recover by observation.** Keep a distinct attaching state until worker proof, matching task link and note are recorded. Then move directly to harvest as attached, without traversing the launch machinery. Never leave an attach row in an ordinary launchable `claimed` state between ticks. On interrupted writes, adopt the uniquely matching draft, inspect Bob’s request and link, and finish only missing steps. On conflict, hold for repair with zero dispatch authority. Never time out into another worker. A stable refusal before reservation creates no bead. After publication, cancel only an unowned draft whose identity is proven. Preserve the evidence of a failed association.

This requires an explicit branch in both [draft revalidation](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/draft.py#L578-L628), which expects the family tag, and [the ledger state machine](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/ledger/states.py#L66-L100). Do not weaken tag checks for ordinary dispatch. A row returning from explicit human Redo is a new generation using standard launch authorization. It must never inherit an old session’s right to work.

### 3. Make delivery match the mode

| Mode | Required owner and evidence |
| --- | --- |
| Direct | Observe the exact attached session through [host completion](https://github.com/sase-org/sase/blob/93822a2202361c59ccf24a0762bb73712d297854/src/sase/agent/host_completion.py#L76-L191). A structured return belongs to this generation. Show the agent’s summary, verification and refs separately from the host’s outcome, commits and artifacts. |
| Plan | Attach before proposing. Carry the sponsor explicitly through the approved tale or child epic. A pending gate means Needs you. Track direct phases, then the actual land agent. A proposal, an approved plan, or a finished planner alone cannot prove implementation. The land agent records the sponsor’s return before delegated close. Verify [plan harvest](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/harvest.py#L655-L877) and [Rust’s parent close checks](https://github.com/sase-org/sase-core/blob/941b4303bfc8be9024dc718bb85fd62d9da17192/crates/sase_core/src/bead/mutation/close_remove.rs#L643-L722). |
| Research | Only the actual `.final` lead owns the association. Keep the real clan name. When a linker publishes, it supplies the canonical result. Require a publisher-owned explicit `file:explicit:…` snapshot of `research:YYYYMM/name/name.md` cited by the return. Include the readable research label too. Component drafts, `__final.md`, unregistered paths and another agent’s snapshot cannot establish delivery. See [publisher verification](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/enforcement.py#L257-L390). |

For direct and plan claims, replace assumptions that the worker name equals the bead ID in liveness, completion, drop and recovery. A name-only lookup is vulnerable to a newer run of the same name. Bind events to the original run and validate later turns as actual successors. [Rust’s verdict](https://github.com/sase-org/sase-core/blob/941b4303bfc8be9024dc718bb85fd62d9da17192/crates/sase_core/src/agent_scan/host_completion.rs#L63-L188) follows the latest turn. A stale lookup means Checking. Do not convert a completed intermediate turn or an agent’s assertion into Review. A failed finalizer means Failed. For research, use the captured publisher topology even if the linker has yet to start.

The bridge should return the explicit sponsor ID and the validated return instructions to the owner. Use `sase bead return` or its host API with outcome, short summary, verification and evidence or a specific no-evidence reason. Have the host verify contributor and run authority before it consumes or closes anything. [The current adapter](https://github.com/bobs-org/sase-bob/blob/05c504844ac90e343191c2fb39a4596862e200b0/src/bob_sase/sase_api.py#L176-L194) drops `recorded_by` and `run` from [the stored return](https://github.com/sase-org/sase-core/blob/941b4303bfc8be9024dc718bb85fd62d9da17192/crates/sase_core/src/bead/wire.rs#L143-L171). Preserve those fields or verify at the host boundary. When the sponsor was absent from the original finalizer context, let the bridge close it once on verified settlement with a valid return, then re-read the close before publishing Review. Hold missing facts for repair and fail a settled run with no required return. Bind a successor to the sponsor through supported host machinery. Do not ask a skill to rewrite that context.

Only a settled, successful delivery with the required return and done close earns Review. Preserve explicit declines and thin reviews, with the stricter research requirement. The human still decides Accept, Request changes or Drop. A canceled or completed Bob task stays closed. Suppress actions on superseded generations and never cancel an unrelated running session.

### A defect worth fixing before reusing the examples

I rendered both [research delivery instructions](https://github.com/sase-org/sase/blob/93822a2202361c59ccf24a0762bb73712d297854/src/sase/bead/work_research.py#L382-L450), extracted the `sase bead return` argument lists with `shlex.split`, and passed them to the real [return parser](https://github.com/sase-org/sase/blob/93822a2202361c59ccf24a0762bb73712d297854/src/sase/main/parser_bead_lifecycle_state.py#L281-L326) in isolation. Both exited 2 on the second reference. The parser takes one argument per `-e`. Repeating the flag parsed two values in each case. The corrected command repeats the flag.

```sh
sase bead return "$sponsor" -o done -s "$summary" -v "$verification" \
  -e "$explicit_ref" -e "$research_label"
```

I recorded the reproduction on the owning epic `sase-1yx.8.1`. The [generic research macro](https://github.com/sase-org/sase-research-artifacts/blob/b9aecfc0f998a765005288385bf9bcb768efc0fb/src/sase_research_artifacts/xprompts/research_swarm.md#L305-L318) also conditions lead registration on a linker or planning step. Ordinary bead work injects extra instructions. A late claim needs equivalent delivery instructions even on a plain swarm. Test the rendered command through the parser instead of checking for a substring.

## Rollout and proof

**Start where the evidence is local.** On the configured writer, enable a small direct-mode pilot for explicitly selected, untagged tasks in an opted-in project. Require a running root with no conflicting assignment. Run the selector in preview first. Keep the ordinary tag path and manual repair untouched. On another host, return a visible unsupported result if the writer cannot verify the run. A writer-only pilot will not yet solve an Apollo-originated request when the writer is Athena.

For cross-host use, submit the explicit intent to the writer over an authenticated host channel. Have the originating host provide verifiable session, finalizer and artifact observations keyed to the writer’s request and generation. The writer alone admits, updates Bob and resolves duplicate deliveries. Reject stale or mismatched observations. During outages show pending or Checking and retry with the same key. Vault sync, an agent-authored JSON file and a public agent page are insufficient as proofs. Do not rebuild the retired agent import path (`decisions:agents-sync-publish-only`). Treat cross-host support as a separate delivery criterion if it is the common workflow.

**Split responsibility by repository.** Put orchestration, routing, private ledger migrations and CLI in `sase-bob`. Keep Bob’s vault transaction and writer pin in `bob-cli`. Extend the existing Obsidian card only where it needs to show the actual worker. Put shared assignment, launch exclusion and completion invariants in `sase-core`, expose them through `sase_core_rs` and update SASE’s CI pin when introducing a binding. SASE supplies the host integration, handoffs and launch metadata. This follows `decisions:plugin-commands`, `decisions:rust-core-required`, `decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion` and `decisions:goals-host-binds`.

**I would gate the release on five checks.**

1. **No mutation on refusal.** Unknown or duplicate locator, blocked or closed task, special task, mismatched project or run, helper, phase, non-lead, disabled mode, non-writer, unknown store and private-source/public-destination cases. Use synthetic sentinel strings and check every publication surface, including diagnostics.
2. **Exactly one pickup.** Race two agents and tagged intake. Replay after a lost response, after draft publication, between Bob’s note and line writes, and after a task move. Assert one generation, one budget debit, one bead, one note, one Work Log row and zero new launches, including after restart and timeout. Preserve existing human notes.
3. **Truthful review.** Exercise finalizer failure after a plausible return, missing return, explicit no-evidence reason, name reuse, staged gate, successor, canceled task, drop during work, and stale redo. Compare the resulting fields and card actions with a tagged fixture through `bob agents show -f json` and the actual chip/card/dashboard models.
4. **Mode-specific proof.** Extend `sase-bob/tests/e2e/test_real_sase_plans.py`, `test_real_sase_research.py` and `test_real_sase_privacy.py`. Exercise accepted and rejected plans, a multi-phase epic, lead-only and linker publication, wrong publisher and missing registration. Show one delegation throughout. Require a delayed cross-host proof before enabling remote claims.
5. **Deployment.** Check wheel discovery, provider rendering and shadowing with `sase skill init --diff`. Deploy from the landed source. Disable new attachments independently if necessary and keep reconciling existing generations.

### Evidence and limits

I inspected local source at SASE `93822a2202`, sase-core `941b4303bf`, sase-bob `05c504844a`, bob-cli `e4fcad51d3`, bob-plugins `0ff2cc93d5` and sase-research-artifacts `b9aecfc0f9`. Source links above are pinned to those revisions. The installed SASE host and core reported different builds from the inspected checkouts. The Bob CLI probes and return parser checks were real. I did not exercise a live writer, a production launch, the running Obsidian UI or a cross-host delivery. The proposed claim command and no-launch protections require implementation.

## Recommended solution

**Proceed with the skill and make `sase bob claim` the only new write path it teaches.** First prove a direct claim can give an existing worker a proper dispatch-managed card without ever making that work schedulable a second time. Then add plan sponsorship, canonical research publication and remote verification behind the same contract. Keep ordinary delegation for work that has yet to launch. If the budget only covers a Markdown wrapper, document the current manual bind as a link-repair tool and postpone automatic claiming. The decisive test is one truthful review for the work the user actually assigned.
