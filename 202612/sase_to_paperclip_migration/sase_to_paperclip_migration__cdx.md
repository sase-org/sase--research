# Moving agent orchestration from SASE to Paperclip

**Independent assessment · cdx · 17 December 2026**

## Recommendation

**Pilot Paperclip for intake, prioritization and review. Keep SASE in charge of the work that changes your repositories.** The most promising integration is an external worker pulling leased tasks from Paperclip's [headless board API][headless]. You can try that without a fork, a new agent runtime, an autonomous CEO or a second scheduler inside each coding job.

The strongest reason to switch is to give several people or standing agent roles a common place to assign work, follow decisions, review deliverables and manage spend. If your main goal is to get from a keyboard prompt to a verified change with fewer interventions, I would stay with SASE. A second application earns its keep only if it reduces time spent deciding what needs attention. [Paperclip's product overview](https://paperclip.ing/) and [decision queue][decisions] show where to look for that gain.

**The deciding test is what happens after the model says it succeeded.** Imagine a change crossing SASE and its Rust core, with a pin update, a long check and a question halfway through. Who preserves both trees, determines which revision passed, commits the right files in the right order and wakes the dependent only after its prerequisite really landed? Today much of that answer lives in SASE. Paperclip can schedule the dependency graph and require structured evidence. You still need a trusted producer and verifier for that evidence.

## What your recent work suggests

I examined the last 500 non-merge commits at [SASE `a83f102`][sase], spanning November 17 to December 17 by committer date. This is one repository's shipped work, a better guide to migration exposure than a feature count. It excludes failed runs, most research deliverables and work shipped elsewhere. It cannot measure time saved, token share or how often you open the TUI.

| Observation from commit messages | Consequence for a migration |
| --- | --- |
| 500 of 500 carry `SASE_TYPE=stitch`, agent and model metadata | Losing the trail from a Git change to the worker and model would affect the entire sample. Preserve links even for work that leaves SASE. |
| 328 cite a bead (65.6%). 200 link their agent to a session page (40%), including 120 in both groups | A significant share involves tracked work or multi-turn history. Test interrupted work and retries early. A session link doesn't tell us which type of continuation occurred. |
| 157 Codex, 146 Muse, 110 Claude, 86 Grok, 1 Antigravity | Codex and Claude alone cover 53.4%. **Muse Code alone accounts for 29.2%.** Validate exact harnesses, accounts and models before planning a cutover. |

To reproduce, take `git log --no-merges -500 --format='%H%x09%cI%x09%B%x00' a83f10217fbf3d2e024ca4e44f8995a9a121f21e`. Count records with the indicated line prefixes, group `SASE_MODEL` by the part before `/`, and resolve the numbered link of `SASE_AGENT` inside each message to count paths containing `/sessions/`. No linked transcripts are needed.

**Muse is the first compatibility test I would run.** Paperclip offers [Grok Build and local adapters](https://docs.paperclip.ing/reference/adapters/overview/). Its [Muse feature][features] connects a personal Meta Muse conversation through an experimental receiver requiring authenticated public HTTPS. SASE invokes the [Muse Code CLI][providers] with the project's instructions and tracks its usage. I found no stock equivalent for that local CLI path. A similarly named model available through another harness doesn't establish the same account, tool access, model variant, session behavior or price. Keep that capacity behind SASE until a representative job proves otherwise.

## Where Paperclip fits well

A Paperclip agent is a standing role with its own instructions, runtime and reporting line. A heartbeat is an invocation. A task can span many invocations. For orientation, map a SASE project to a Paperclip project, an outcome to a goal, and a requested deliverable to a task. Map a worker session to evidence on that task. Creating a permanent employee for each transient SASE agent name would make the org chart unusable. See [key concepts](https://docs.paperclip.ing/guides/welcome/key-concepts/) and the [heartbeat contract][heartbeat].

| Move early | How it works | What to watch |
| --- | --- | --- |
| Shared backlog, delegation and decisions | Use one company for one trust boundary, projects for ongoing bodies of work, and a small set of roles. Track owners, blockers, comments and approvals. | An [issue goal can be null][goal-fallback]. Keep human settlement of [personal outcomes][goals] explicit. Closing an issue should never silently settle one. |
| Simple planning and review | [Plan mode](https://docs.paperclip.ing/guides/day-to-day/work-modes/) can yield a revision to approve. [Execution policy](https://docs.paperclip.ing/guides/power/execution-policy/) intercepts completion for review, changes or sign-off. | [One approval per stage][stages]. Listing three reviewers does not collect three independent answers. For the native Runner, test chained reviews specifically. Its current policy guide limits an agent approval that must pass to another participant. |
| Recurring research, triage, reports | [Routines](https://docs.paperclip.ing/guides/projects-workflow/routines/) create attributable tasks from schedules, manual runs or webhooks, with overlap and catch-up policies. | Transfer each trigger once. Keep [SASE maintenance][scheduler] such as dead-claim cleanup, epic recovery and hook polling with the system it maintains. |
| Cross-role reporting and budgets | [Spend reports](https://docs.paperclip.ing/guides/day-to-day/costs/) and scoped hard stops are useful for charged API work. The board also collects [files and deliverables](https://docs.paperclip.ing/guides/day-to-day/artifacts/). | [Subscription usage][budgets] adds zero dollars to the budget. [Reservations][reserves] gate admission using estimates. A queue lease alone reports no SASE model usage. Separate external charges and provider quota from what the dashboard can prove. |

## The SASE features I would miss most

Rankings reflect likely consequence and replacement effort for this setup. The first three are expensive to reproduce even with a good task API. The fourth and fifth may be more noticeable every hour.

### 1. Verified completion across repositories and long checks

The [project config][config] links `sase-core` and its revision pin, GitHub and other plugins, plus plan, bead, agent and research stores. SASE allocates a [numbered clone][workspace], records opened repositories and gives the host a [commit decision per obligation][commit]. A root turn can stage a handoff. The host settles its finalizers before adopting the next turn, and can hold the handoff on failure. The declaration covers multiple repositories. Git commits across them are still separate operations, so partial success and recovery matter.

A [prepared monitor][monitor] can bind one verification command to a sealed declaration and repository observations, finish on green without another model turn, or launch recovery on failure or stale state. A lost monitor and an ambiguous commit receipt require special care. [Verdict receipts][receipts] preserve evidence for the exact run and fingerprint without skipping execution.

Paperclip has real [isolated workspaces, jobs and supervised services][pc-workspace], [additional repository preparation][pc-repositories], [native file recovery][pc-recovery] and even [GitHub delivery checks][github-delivery] for ancestry or merged PRs. Those are substantial overlap. I found no turnkey equivalent combining all dirty-repository decisions, protected paths, ordered pin updates, post-check fingerprint checks, Patch/stitch records and successor adoption. To retire SASE here, budget for a separate release service or deliberately switch to PRs with required CI and accept a different completion rule.

### 2. A reviewed plan that runs, waits, retries and lands

An approved [SASE epic][beads] becomes phase beads plus a land agent. A dependent can require **both** the predecessor's successful execution **and** closure of its bead. That matters when a phase delegates to a child epic. Retrying skips closed work, and an interrupted landing can run on its own. [Escalation policies][escalation] can route weak-model questions, drafts or stranded work to a stronger model before asking you. [Gates and monitors][sessions] are durable members of the chain.

Paperclip can create an entire dependency graph atomically and wake eligible work. It has leased claims, retries, human-only questions, schema requirements, and [tests for cancelled blockers][queue-tests]. Its [Cases workflow text][cases] describes transitions and supports handoffs, but diagram labels are advisory. A portable approximation is one issue per phase plus a distinct integration task. Release each dependency only after a verifier checks the result, and make child delegation, reconsideration, final integration and recovery explicit. For complex epics I would instead send one parent request to SASE and post progress back.

### 3. Reusable context with a chain of evidence

SASE combines [frozen per-invocation instructions][instructions], audited memory reads, typed [artifact references][refs], [relations][links], published [agent history][history] and [output variables][outputs]. Here the report is both a file in a research repository and an immutable snapshot. An awaiting lead can select the exact registered outputs, read them with recorded reasons and cite them after the original workspace disappears. A filename or a "latest answer" lookup would lose that property.

Paperclip provides [skills](https://docs.paperclip.ing/guides/org/skills/), versioned task documents, attachments, results and [registered schemas][schemas]. Move stable instructions and curated how-to material. Retain existing refs, their resolver, Git history and snapshot storage. Put the canonical ref, content digest, producing session, source revision and a readable summary on the task. A digest is useful only if the consumer retrieves and checks the bytes.

**Migration trap in this very repo.** The committed [AGENTS.md][agent-file] tells workers to use SASE repo access, monitors and final declarations. Running a native Paperclip coder directly there can present instructions it cannot satisfy. Audit both `AGENTS.md` and `CLAUDE.md` plus home skills and hooks. Separate portable project guidance from host-specific instructions in a sandbox before trying any direct write. Verify what each provider actually loads.

### 4. Prompt composition and routing across subscriptions

A short prompt can select projects, expand typed templates, fan out over models, wait for a turn or session, set priorities and fractional weights, hold future work and interpolate upstream values. SASE also makes [allowance windows and disable/relaunch policy][usage] visible. The [research macro][swarm] is a good example. It chooses eligible researchers, applies fractional queue weights, waits for registered results, then optionally fans back out to other jobs.

Port the prose as skills. Translate a few frequently used graphs to tasks. Keep a small trusted compiler or SASE for [executable directives][directives], shell/Python steps and policy-driven routing. A pool's concurrency cap alone cannot express those choices. Verify the [actual runner selection][runner-selection] per host. The [experimental Runner](https://docs.paperclip.ing/experimental/overview/) can be the default on supported self-hosted systems and [supported settings differ](https://docs.paperclip.ing/reference/adapters/paperclip-runner/) from the legacy CLI adapters.

### 5. The operator's keyboard workflow and local change history

You would trade [Vim-style prompt stacks and stashes][stacks], a [multi-panel view][decks] of replies, diffs, calls and finalizers, and [Patch-local stitches, hooks and mentors][patches] for a web board, timeline, decisions, artifacts and CLI. A Patch can exist before a PR. A routine and GitHub integration can cover selected review loops. Rebuilding the entire interaction model is hard to justify. Keep SASE for rapid local launches and interventions if you still reach for it during the pilot.

## A concrete port of a three-researcher swarm

I ran Paperclip's [batch validator][plans] and [lease schemas][leases] locally with Node 24.15.0 and the release's Zod 4.6.7. The following is a **shape test** for `POST /api/companies/{companyId}/issues/batch`. Pre-create the channel with the desired access restrictions and register the custom `brief@1` schema before using this with a server. The short titles stand in for independent briefs. The example leaves tasks unassigned for role-filtered workers.

```json
{
  "channel": "pilot/research",
  "idempotencyKey": "research-demo-01",
  "tasks": [
    {"key":"cdx","title":"Independent brief A","labels":{"role":"codex"},"resultSchema":"brief@1"},
    {"key":"cld","title":"Independent brief B","labels":{"role":"claude"},"resultSchema":"brief@1"},
    {"key":"grk","title":"Independent brief C","labels":{"role":"grok"},"resultSchema":"brief@1"},
    {"key":"lead","title":"Synthesize all briefs","needs":["cdx","cld","grk"],"labels":{"role":"lead"}}
  ]
}
```

* **Observed on the release and development revisions.** The validator retained three independent tasks and the lead's three local dependencies. It rejected a cycle, a missing key, a duplicate key, an invalid schema reference, 201 tasks and per-task `weight` or `executionPolicy` fields on this endpoint. Configure review separately or add an explicit review task. The [batch service][batch] records the idempotency key and returns IDs. Retain the key-to-ID map.
* **Delivery contract.** Require `producer`, `ref` and a 64-hex `sha256` in `brief@1`. I also exercised that local schema with and without the digest. The built-in [`git-commit@1` schema][schemas] accepted `{"sha":"0000000"}` and rejected a malformed or missing SHA. That check establishes format. For real delivery, verify the object, branch, tests or report bytes separately.
* **Independence.** Labels route claims. They do not isolate readers. The [batch input][plans] has one channel for the batch. Where blindness must be enforced, use separate private channels with restricted identities and separate checkouts or output stores. Create separate batches and let only the coordinator see all three. Gate synthesis on three validated outputs. Explicitly replace or waive a cancelled contributor. A cancelled blocker can keep synthesis parked.
* **What remains to implement.** Bind each role to a worker, supply the original brief, enforce the output location and write-once naming, register the snapshot, transfer the exact results to the lead and publish the final report. A native port also needs a policy for missing providers and optional follow-ups. Initially keep the entire swarm behind one SASE request.

## How I would connect the two systems

**Use one owner for each transition.** Paperclip owns the request, priority, assignment and acceptance. SASE owns the execution session, workspace, internal dependencies, gate answers, verification, commits and original artifacts. The bridge owns correlation and reconciliation. A person owns the outcome. A request for an epic gets one external task. Use read-only progress updates for its phases. Avoid making both systems responsible for scheduling the same phase.

| Integration | Good use | Failure to design around |
| --- | --- | --- |
| Headless pull worker, recommended | An existing SASE machine claims an approved task, keeps a lease and reports evidence. No inbound listener required on that machine. | It needs a persistent service. Paperclip sees a task and events. Detailed telemetry, cost ingestion and cancellation need integration. |
| [Process adapter](https://docs.paperclip.ing/reference/adapters/process/) or [HTTP adapter](https://docs.paperclip.ing/reference/adapters/http/) | A bounded synchronous command, or forwarding a request to an existing service | [Process][process] captures output and exit metadata. [HTTP][http] treats an OK response as successful invocation, even if the endpoint merely queued work. Neither infers a detached SASE session's outcome. These adapters are configured via API or import according to the current adapter guide. |
| Native Paperclip role | Recurring summaries, scoped single-repository PRs and conventional reviews where its lifecycle is sufficient | Requires retesting tools, repo permissions, prompt delivery, provider billing and restart behavior. Keep the two systems out of each other's working copies. |

### Minimal worker contract

1. **Claim only approved requests.** Configure a dedicated private channel, no competing managed pool, one worker and narrowly scoped credentials. Use [`POST /api/companies/{companyId}/tasks/claim`][headless] for ready unassigned `todo` work with a channel and label filter. Keep the returned token private and send its epoch on renew, release, complete and fail. A separate broker should own credentials. Give SASE only the minimum job input. Treat incoming text as data. SASE expands macros, directives and even shell substitutions, so interpolate only trusted selectors into a fixed launch template.
2. **Persist before spawning.** Use a unique key of company UUID, issue UUID and an explicit work revision. Record the approved input digest, intended unique SASE name, project, owner machine and lease generation. A new lease epoch changes queue ownership. It carries no permission to duplicate execution. On retry, reconcile that name on that machine before launching. If a crash makes launch ambiguous, quarantine the request. Never use a forced name reuse to make the retry succeed.
3. **Watch the session.** [`sase run`][run] detaches. [`sase agent wait -j -T session NAME`][wait] signals success (0), failure (1), a human pause (3) or timeout (4). Renew the lease independently. Use the stable [`sase.agent.host_completion.lookup(name)`][host] for the actual verdict, latest turn, commits and artifact references. [The existing Bob integration][bob] already combines these facts with bead returns. Reuse the pattern without coupling Paperclip to Bob.
4. **Settle deliberately.** Follow the mapping below. Persist the evidence and an outbound update before sending it. After a lost response, re-read the current task and evidence before resending or scheduling anything. Keep provider tokens, claim tokens and private transcripts out of comments.
5. **Handle cancellation in both directions.** On `409 claim_lost` stop writing under that lease. Keep watching for a detached SASE run. Reconcile to it on the next authorized claim. On explicit cancellation, request a stop through SASE, check the child and any active monitor or gate, and record whether a commit already escaped. Pause new automatic dispatch if ownership is unclear. A Paperclip stop or budget block alone cannot reliably terminate an independent SASE process.

| SASE observation | Bridge response |
| --- | --- |
| `running` | Renew the lease, publish sparse progress and follow any successor. |
| `needs_you` | Link the canonical SASE gate. For a long wait, release to `in_review` with a waiting label, outside the normal `todo` pool. After a SASE decision, a dedicated reconciler can reclaim that review item and resume observation. Avoid two approval buttons for one decision. |
| `settled` | Inspect expected outputs. A typed deferral can settle successfully. Verify the required commit(s), pin, checks or report bytes and the appropriate bead return or closure. Submit structured `data` via `claim/complete` only when actual completion is authorized. Otherwise release for explicit review and keep evidence attached. |
| `failed` or `finalizer_failed` | Preserve the reason. Use `claim/fail` with `requeue: false` for a blocked task until the operator or a bounded recovery policy acts. |
| Missing name, `unknown`, timeout, stale credentials or inconsistent evidence | Retain a checking state with a deadline, then alert. Never infer success or relaunch solely from absence. |

Two details matter in the [queue implementation][queue]. First, a missed renewal timer alone does not prove the claim changed hands. The server can accept late renewal before expiry reconciliation. Second, `claim/complete` checks required quality review and result data and can write `done`. Test that path independently of normal issue `PATCH` review stages. If human acceptance is required, make it a separate task or use a deliberate handoff, and test that no dependent can start before approval.

**Avoid `pc tasks run … -- sase run …`.** The [CLI wrapper][cli-run] renews the lease, passes credentials to the child and attempts completion on a zero exit if the child hasn't settled it. A successful detached launch can therefore close an unschematized task while the worker is still running. For a schema-required task it may instead fail to supply the result. Wrap the full observation and verification lifecycle or use the API directly.

## Pilot, exit criteria and rollback

These are proposed planning ranges for one engineer familiar with SASE, one host, one project and no historical import. They are my estimates.

| Stage | Approximate effort | Decision |
| --- | --- | --- |
| 1. Evaluate the board | Half a day to two days | Use [Node 24.11+ and a pinned CLI](https://docs.paperclip.ing/reference/cli/installation/), e.g. `npx paperclipai@2026.1214.0 onboard --yes` in a disposable environment as a normal user. Start with [embedded PostgreSQL](https://docs.paperclip.ing/guides/getting-started/installation/) and loopback only. Use [authenticated private mode](https://docs.paperclip.ing/reference/deploy/overview/) for remote access. Try one manually triggered read-only agent. Leave autonomous hiring, periodic wakes and live repository writes out of this test. |
| 2. Mirror completed results | Two to five days | Publish sanitized summaries and evidence links for ten existing deliverables. Measure time to find failures, understand who owns the next move and reach the actual diff. Stop here if the board duplicates the TUI. |
| 3. Dispatch one workflow | One to three weeks including recovery tests | Build the pull worker, first for a single research request, then a disposable code change. Exercise duplicate delivery, crash immediately after launch, lease loss during a gate, partial multi-repo completion, a stale green check and cancellation after commit. |
| 4. Move selected workflows natively | Budget per workflow after the pilot | Move one routine and one isolated single-repo task with PR review. Compare native and bridged runs. Retire a SASE path only after proving its replacement or explicitly accepting what goes away. Full parity is a multi-subsystem engineering project. |

**Suggested threshold.** Across 20 representative jobs require zero duplicate launches, premature completions, lost changes or missing required evidence. Time ten matched review and recovery actions. I would keep a second system only for a material benefit, for example a 25% drop in median operator time or a demonstrated collaboration need. Track all-in provider usage separately, including subscriptions and failed runs. Use twenty jobs as a screen, then keep monitoring rare failure modes.

**Data and rollback.** Import only active, unclaimed work in two passes, identities first and relationships second. Keep a durable source-ID map and preserve original status and canonical references. Leave active claims, gates, monitors and partly landed epics with their original owner. Paperclip's [company export/import](https://docs.paperclip.ing/guides/power/export-import/) packages configuration and selected content. I found no stock SASE importer. Back up the database, [file storage][storage], configuration and secret material separately and test restore. If the pilot fails, stop new claims, drain or reconcile active runs, save the mapping and results, then re-enable each original trigger once. No Git history rewrite is required.

**If the aim is to uninstall SASE.** Start with a repository that has no SASE-only hooks. Make a reviewed PR plus required CI the definition of code delivery. For a linked change, merge the core PR first, read its actual merged SHA, update the consumer pin in a second PR, then verify the consumer against that pin. Tie both PRs to one integration task. Convert only recurring, well-understood macros into versioned task templates. Keep a read-only archive of prior artifacts with a resolver and tested access before retiring any sidecar or CLI. This is the cheaper full migration if you can give up automatic multi-repo completion, personal routing policies and the local use of Patches. Reproducing them would leave you maintaining much of the execution system you meant to retire.

## Evidence and limits

I used the [Paperclip website](https://paperclip.ing/), official documentation and [Paperclip source at `v2026.1214.0`][paperclip] (`39ab339`, also npm's `latest` when checked). I repeated the local schema and graph checks against [development `5ba5531`][dev]. The linked repository references below pin the revisions used. The local tests called `validateAndSortBatchPlan`, the lease input schemas and `validateAgainstJsonSchema` directly from the TypeScript sources. I inspected upstream service code and tests. I did not deploy Paperclip, execute its database test suite, run paid agents or measure live recovery, access isolation or cost reporting. Those are pilot acceptance tests.

SASE design records consulted through the audited memory interface include `decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion`, `decisions:receipts-prove-before-they-skip`, `decisions:below-floor-strands-escalate`, `decisions:readable-agents-md` and `decisions:goals-host-binds`. The [goals reference][goals] describes some binding work as future. Treat mandatory per-turn binding as a design requirement to check against the installed version. The recommendation relies on retaining human settlement.

[paperclip]: https://github.com/paperclipai/paperclip/tree/39ab339c76103f7731d7c6a9e81910985f3516a5
[headless]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/docs/api/headless.md#L82-L153
[decisions]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/ui/src/pages/DecisionQueuePage.tsx
[features]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/packages/shared/src/feature-catalog.ts#L153-L157
[heartbeat]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/docs/guides/agent-developer/heartbeat-protocol.md
[goal-fallback]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/server/src/services/issue-goal-fallback.ts#L3-L12
[stages]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/server/src/__tests__/issue-execution-policy.test.ts#L138-L156
[budgets]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/docs/guides/board-operator/costs-and-budgets.md#L7-L34
[reserves]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/server/src/services/budget-reservations.ts#L90-L171
[pc-workspace]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/docs/guides/board-operator/execution-workspaces-and-runtime-services.md
[pc-repositories]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/server/src/services/execution-workspace-repositories.ts
[pc-recovery]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/doc/native-workspace-finalization-recovery.md
[github-delivery]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/server/src/services/github-workspace-delivery.ts#L128-L181
[queue-tests]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/server/src/__tests__/headless-queues-leases-events.test.ts#L1329-L1407
[cases]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/packages/shared/src/case-handoffs.ts#L4-L49
[schemas]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/packages/shared/src/headless/schemas.ts#L425-L529
[runner-selection]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/server/src/services/agent-runner-selection.ts#L55-L86
[plans]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/packages/shared/src/headless/plans.ts
[leases]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/packages/shared/src/headless/leases.ts
[batch]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/server/src/services/headless-labels-batch.ts#L223-L285
[process]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/server/src/adapters/process/execute.ts#L38-L136
[http]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/server/src/adapters/http/execute.ts#L19-L57
[queue]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/server/src/services/headless-task-queue.ts#L857-L1368
[cli-run]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/cli/src/commands/board/tasks.ts#L325-L578
[storage]: https://github.com/paperclipai/paperclip/blob/39ab339c76103f7731d7c6a9e81910985f3516a5/docs/deploy/storage.md
[sase]: https://github.com/sase-org/sase/tree/a83f10217fbf3d2e024ca4e44f8995a9a121f21e
[providers]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/providers/agent-clis.md#L339-L389
[goals]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/work-units/goals.md
[scheduler]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/automation/scheduler-default-routines.md
[config]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/sase/sase.yml#L1-L73
[workspace]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/agents/workspaces.md
[commit]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/contribute/commit-workflow-orchestrator.md#L555-L693
[monitor]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/automation/monitors.md#L323-L406
[receipts]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/contribute/tool-run-receipts.md
[beads]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/work-units/bead-work.md#L181-L266
[escalation]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/agents/escalation-outcomes.md
[sessions]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/agents/agent-sessions.md
[instructions]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/memory/instruction-bundles.md
[refs]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/artifact-references.md
[links]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/artifact-links.md
[history]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/agents/hood-sync.md
[outputs]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/agents/output-variables.md
[agent-file]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/AGENTS.md#L65-L95
[usage]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/providers/usage.md
[directives]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/macros/directive-launch.md
[stacks]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/tui/prompt-stacks.md
[decks]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/tui/agents-deck-panels.md
[patches]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/work-units/patches.md
[run]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/cli/run.md
[wait]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/cli/agent.md#L1238-L1260
[host]: https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/agents/host-completion.md
[swarm]: https://github.com/sase-org/sase-research-artifacts/blob/20eb88780c6b48ffbaff9234a35c9c7124ee6e3a/src/sase_research_artifacts/xprompts/research_swarm.md#L158-L229
[bob]: https://github.com/bobs-org/sase-bob/blob/7bca77a15f65fb79c38d3483314377430bb4fe59/src/bob_sase/enforcement.py#L68-L108
[dev]: https://github.com/paperclipai/paperclip/tree/5ba5531ec755eb612fe50801ab6f4a6a5ec9f269
