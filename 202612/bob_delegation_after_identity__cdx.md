# Bob delegation after identity

**Decision brief for the +sase planner · 15 December 2026 · cdx**

**Build it.** A task should answer three questions at a glance. Who took it? Do they need me? Where is the result? The risk is that a checked-looking badge hides a failed handoff or a retried tag starts two workers. Both are avoidable.

There are **four product successors** to the completed identity epic. Give each one an `xlarge` phase in a single `+sase` epic. Keep the first release useful with human launch approval. Introduce unattended work once the host can prove what it launched and how it ended. Make the fourth phase deliver a smaller, useful cross-device experience even if remote write actions never earn approval.

## First, retire the old launch path

**Observation, 14:36 EST on athena.** `sase-1n1-beads1-watch.service` was enabled and running, with Bash and a 300-second sleep. Its job is to watch dev's publication work, retry certain already-approved gates, detect stalls and launch the rename. The rename plan still orders a **second planner in +dev** after verification (“hop 3”). Stopping the service alone cannot retract an already launched handoff. This investigation changed no service, gate, agent or live vault.

| Existing work | Evidence | Disposition |
|---|---|---|
| Identity, `beads-2` | Parent and all ten children closed. The land note documents fixtures and fixes. | Keep it. Recheck deployment and pilot separately. |
| Publication, `beads-1` | `1.1` closed. `1.2` and `1.3` in progress. The gate list showed a confirmed purge for `1.2`. | Leave the approved dev operation with its existing owners. Approval alone does not prove successful execution. |
| Lineage rename, `sase-1ys` | Snoozed until 22:27 EST at inspection. Approved v2 includes open unclaimed tasks and a gated migration. | Retain the rename, supersede its planning handoff, reconcile the snooze and any queued rerun. |
| Delegation roadmap | New project direction supersedes the old `+dev` launch target. | One parent in `+sase`. Runtime requests still go to the project selected for that task. |

**Cutover procedure for one owner before enabling a new launch path**

1. Record current unit identity, enablement, children, last successful check and any in-flight gate, monitor, fallback agent or rename attempt. Check `1n1.f1`, the dev gate turns and `sase-1ys` again. Record on the tracking bead that the next planner is already accounted for in `+sase`. If a rename is underway, attach to that work and suppress its old hop 3.
2. While the unit is still identifiable, use its documented stop marker `~/sase-watch/beads1-v2-handoff/STOP` and disable boot activation with `systemctl --user disable sase-1n1-beads1-watch.service`. Let any active gate finish. Once idle, allow a polling interval for graceful exit. If necessary stop only the verified, idle unit. Check the unit is inactive and disabled or absent, with no child or queued handoff. An absent unit may mean it succeeded and removed itself, so check launch history too.
3. Preserve a private log and recovery copy. Remove only the confirmed temporary unit, its enablement links and watcher files after reconciliation, reload the user manager and verify again. Leave other services and dev work alone. Give gate failures and lack of progress an owner in the visible SASE workflow. Surface a failed gate with its reason and current action, and use a six-hour no-progress advisory. Retire unattended replay of destructive approvals. A wait handles neither retries nor alerts.
4. For the rename alone, use **one visible +sase waiter** with `%wait(bead=beads-1)` if still needed. I exercised `closed_bead_ids_for_waits` from SASE against the real stores. It resolved dev as owner, returned false for `beads-1`, true for `beads-1.1` and `beads-2`. This tests resolution only. Confirm the WAITING row, its project and its release in the live workflow. A waiting **dev** agent was the original preflight conflict. An unresolved foreign ID stays parked.
5. On release, verify a successful resolution, idle dev agents, current migration set, clean pushed clones and the full v2 dry run, approval, backups and verification. Keep the approved `open_tasks=rename` choice. Never use a prefix-only repair. If a different owner finished first, verify both prefixes and consume that result. Close the existing tracking work only after verification. **No old planner launch.**

The publication and rename can proceed beside fixture development. Block **dev intake** until both are reconciled and visibility is explicitly decided. A planner, child epic or test project in SASE need not wait for a dev ID. This departs from the original all-or-nothing readiness gate.

## Where I would change the proposal

| Choice | Trade-off |
|---|---|
| Keep manual binding as the whole product | It is already useful and cheap. It leaves routine pickup and recovery to Bryan, the exact gap the watcher exposed. |
| Enable the bridge's auto-launch immediately, then migrate it into core | Fastest path to an unattended demo. It creates two admission implementations and puts ambiguous retries and premature review into the first live pilot. |
| **Pilot with approval, then turn on host-owned admission** | Costs one extra decision per pilot request. It gives the team real failure data while only one implementation ever gets unattended authority. |

Keep the four outcomes, change the order of risk. Plan in SASE now, gate only affected destinations on dev cleanup, separate stable identity from text, and require proof before displaying review from day one. Defer in-card remote answers and goal controls if their prerequisites are missing.

## What changed since the roadmap

I used the installed Bob binary on athena (`0.9.1+34.g36c7ed8`) with isolated home, vault, state and locks. I also exercised the checked-out plugin's pure classifier on synthetic inputs. No live task text was needed.

| Probe | Observed result | Design consequence |
|---|---|---|
| Re-record `sase-bob/tools/record_bob_fixtures.py` into a temporary output directory | All **16** generated JSON results matched the checked-in fixtures. Two hand-derived variants are outside the recorder. | The guessed-fixture problem is already addressed. Probe capabilities on each deployment and refresh fixtures on wire changes. |
| Query a completed task with `requests -t` | Returned `lane=done`, though bulk scanning omitted it. | Reconcile via targeted lookups plus the inventory of bindings. No new closed-lane verb needed. |
| Bind once, repeat the old `--expect`, then repeat with the same run and no stale digest | First bind changed the digest. Old expectation exited 3. Same-run replay reported unchanged. | On lost acknowledgement, resolve the existing claim before retrying. Never drop the guard to force a new write. |
| Try `update -s claimed`, then bind the same agent with a new run | Reserved state exited 2. Rebinding produced **two notes and two pickups**, including a `-2` note. | Add a dispatch-specific claim and adoption path. Manual behavior stays compatible. |
| Classify an unknown store on `public_ok`, or a private fixture with an existing link or missing mode | Each could pass the current preview. Bulk input normally excludes untagged tasks. | A dry-run “launchable” result is insufficient authorization for a write or a retry. |

### A reproducible identity collision

Put two identical `- [ ] #task Twin #agent` lines in one fixture note. Scan, bind the first using its returned locator and digest, then scan again.

```text
                      locator                 digest
before   task A       demo.md@16edd9e5        a848ec9e6805
         task B       demo.md@16edd9e5~2      a848ec9e6805
after    task B       demo.md@16edd9e5        a848ec9e6805
```

The old second locator failed with `task_not_found`. The old first locator now selected **B**. Even path plus locator plus digest can point at a different task after a successful write. A crash followed by a retry makes this consequential.

**Change the identity requirement.** Use the block digest for edit detection only. Have Bob anchor unanchored requests under lock with a unique block ID, guarded by the note revision and occurrence. Re-read and settle the anchored block before drafting anything. If the revision changed, rescan. Persist a random request ID per explicit delegation generation and preserve its mapping in both the private intake record and Bob's claimed note. Use `bob:req:<digest12>` as an external lookup key derived from that ID, verify the full opaque ID on every reuse, and hold collisions. Never infer a new generation from a changed digest, restored tag, path change or missing acknowledgement. This follows the [AWS guidance on unique caller intent](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/).

## Four phases for the planner

The following example passed `sase plan validate` with zero warnings in a disposable document. It is a dependency sketch. Let each `xlarge` worker plan its own child epic in `+sase`, after seeing its predecessor's evidence. Use the assigned phase as parent. SASE refuses cross-project parents. Use the actual generated IDs, quote titles containing tags and avoid a second chain of top-level plans. Product defaults such as `medium` for a direct task are independent of this roadmap's phase sizes.

```yaml
---
tier: epic
title: "Delegate Bob tasks from the task line"
goal: "Every accepted delegation has one traceable owner and an honest, reviewable result."
phases:
  - id: dispatch
    title: "Make #agent safe to try in one project"
    description: "See Dispatch for the handover, stable identity, a gated pilot and crash recovery."
    size: xlarge
    depends_on: []
  - id: review
    title: "Enforce launch and return rules and ship the Agent Card"
    description: "See Review for durable launch admission, proof of completion and human decisions."
    size: xlarge
    depends_on: [dispatch]
  - id: modes
    title: "Delegate plans and research and review them together"
    description: "See Modes for plan and research lifecycles, routing, Delegate and the review queue."
    size: xlarge
    depends_on: [review]
  - id: finish
    title: "Make decisions easy to find and safe across devices"
    description: "See Finish for mobile handoff, status counts and optional goal integration."
    size: xlarge
    depends_on: [modes]
---
```

### Dispatch

**Goal** — Typing `#agent` or capturing with `%a` yields one linked, named owner or an intelligible reason for waiting. Start with a fixture project, then one opted-in private coding destination. These are implementation recommendations, including the proposed config keys. The previous rollout note recorded installs on three hosts and an interrupted Mac verification. My local check establishes athena only.

1. **Observe.** Add a default-off console script using the `sase.jobs` SDK under `axe.routines` via `sase-bob`, enabled in athena's chezmoi config only. Lock each pass. Pin automated claim, refusal and reconciliation writes using `agents.writer` in Bob. Keep manual `#bob` working on other hosts. Reconcile accepted work first. Baseline existing tags on enable so no backlog fires. For new requests require two unchanged observations at least 60 seconds apart, including capture. Check sync health and quarantine conflicts.
2. **Qualify.** Require exactly one allowed tag, an eligible open lane, no conflicting active binding and a unique enabled destination. Refuse Blocked, mail-derived, recurring and project-root tasks. Reserve plan and research tags until Modes. Reuse the nearest-note routing order of override, `sase_project`, stem, aliases. Reject ambiguous peers or a broken explicit route. Persist destination identity, show the display name, and revalidate before writing or starting.
3. **Control exposure before the first durable copy.** Require a separate empty-by-default `dispatch_ok` allowlist. For public destinations also require `public_ok` and an explicit review of the permitted snapshot. Hold unknown or stale visibility even for an allowlisted name. Today's resolver caches for a day. Check agents, plans, research, attachments, prompts and logs as well as beads. Never put rejected text into a public draft, gate or diagnostic. Send only necessary title and selected requirements as inert data. Exclude child tasks, personal notes, image paths and mail by default. A private source must never silently fall back to a public project. Later visibility changes cannot recall existing public forks. [GitHub visibility rules](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility).
4. **Reserve.** Persist the generation, destination, fingerprint and budget reservation together in an athena-local transaction before external effects. Create or find one `open` typed task through the trusted bridge API. Register `bob` through `sase_task_types` with `agent_creatable: false`, `triage.min_plus_ones: 0` and default size `medium`. Store the minimal approved snapshot and return instructions in fields the task worker actually reads. A body template is display-time formatting. Check publication and resolve any ID relocation by external reference before binding.
5. **Claim.** Extend guarded `bob agents bind` for dispatch. Check intent, digest, lane, link and writer together. Consume the tag, raise Ready or Next to In Progress, create the claimed note with a nonempty provisional run key and stamp one Work Log pickup. An exact claim retry should return its prior result. Adopt the host run on that note once by matching the request ID and generation. Reject a different simultaneous owner. Bob alone writes the vault, including a replaceable `⚠ AGENT` explanation for refusal. Clear it after correction. Exclude that managed row from intent, while still checking the current full block digest.
6. **Pilot with approval.** Only after a confirmed claim, expose one SASE launch decision. Revalidate the exact generation, route, visibility, caps and open task at the point of execution. Bind the decision to those facts and expire it on drift. Use one guarded gate action calling `submit_task_launch_for_project` from `open`. Moving the same draft to `ready` could also invite TaskTriage. A transfer to manual triage must first revoke the bridge's launch authority. Avoid sending task text as executable prompt directives or launch feedback.
7. **Observe the result.** Correlate project, request, canonical bead, execution attempt and host session. Keep the launch handle. Uncertain submission stays held during reconciliation. When the task is closed by Bryan, suppress pending launches and future prompts, preserve history and reconcile in-flight work without reopening the task. Unlinking never demotes a lane. A remote offline edit becomes actionable only after sync. A stalled host needs a separate scheduler health check and a notification linked to the request.

**Change from the old roadmap.** Avoid implementing two autonomous launchers in succession. The bridge can offer a useful approved pilot before generic enforcement. If the pilot cannot establish the final host outcome, show “Checking result” with last observation time and an open-run action. No optimistic review badge. Allow the smallest necessary SASE change here if correlation cannot otherwise be established. Keep the full policy in Review.

### Review

**Goal** — One human-authorized task can launch unattended and only verified work can reach review.

- Give the host sole responsibility for admission through the existing task path. In `sase-core` add typed, per-request approved-launch provenance, expiry, generation, dependency and quota checks, and an idempotent reservation keyed by project and request. A task type, user-editable note or model-authored field cannot grant authority. Default other tasks to existing manual behavior. Python owns the scheduler, plugin calls and process submission. Expose the Rust contract via PyO3 and ratchet `sase-core-revision.txt` before adopting it.
- Keep **12 per New York day, at most 5 per tick, pause at 8 unreviewed returns** as ceilings. More than five new requests should produce one batch decision before any launch. Recheck limits on release. Count a request once across retries and restarts. Persist unknown submissions as reserved until resolved. A day boundary must not resurrect duplicates. After two confirmed launch failures or 24 hours held, surface one reasoned decision. Never bypass a privacy failure. Disable new submissions independently of result collection.
- Add a typed return role and opt-in close requirement. Validate the structured outcome, summary, verification and evidence references or an explicit reason evidence is absent **before accepting a successful close**. Include the no-code, staged handoff, delegated land and recovery paths. Keep cancellation with a reason possible. The existing `bob-return` block remains a compatibility input. An absent or malformed mandatory return cannot use the manual parser's `review_thin` fallback.
- Publish review only for the matching generation after required host finalizers succeed and no further work or gate is pending. A valid thin return labels what is missing. A partial outcome stays visibly partial. Rejections, failures and uncertainty have distinct states. A delayed prior generation may add history only. Keep the original `#bob` path available. Switch pilot cases to host admission only after draining pending approvals and checking one authority per request.

**Why this belongs in SASE.** Active launch reuse in `task_launch.py` checks a running submit process by task ID. The worker path also protects live assignments, but admits recoverable in-progress tasks, can renumber at publication and uses forced name reuse. A finished submit process or a reused agent name cannot prove an earlier request never ran. Store the decision before spawning and reconcile ambiguous outcomes. If no proof survives, show a recovery action instead of launching again. This applies the [transactional outbox pattern](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) locally. Git, Bob and SASE do not share an atomic transaction.

### Modes

**Goal** — Delegate the work Bryan actually assigns. The earlier loop study counted research on **10 of 17** in-progress tasks. That small historical sample justifies prototyping the research result card in Dispatch and delivering research first within this phase.

- **Research.** Bind one accountable swarm lead and one canonical report. Carry the immutable artifact identity alongside the navigable report link. Pass it once into the existing research-highlights / `#ref` path. Contributor reports stay behind the lead. Missing registration or failed synthesis never earns a complete result. Distinguish one delegated request from the number and cost of its workers.
- **Plan.** Bind the planner, point to the actual review gate, follow the approved implementation or child epic through land, and require final evidence before completing the parent task. Rejection or revision remains visible. Rust's `close_one_and_delegated_parent` only rolls up a **phase**. Add an explicit opted-in host completion step for the sponsoring task. Do not change the behavior of unrelated parent tasks or confuse a canceled child with delivery.
- **Delegate and review queue.** Offer Do, Plan, Research with destination, audience and a concise preview before submitting through the same request path. Show Needs you, Ready to review, Held and Running in that order. Group by delegation, never by turn or swarm member. Integrate with the existing review walk. Add one private area at a time only after testing every output destination. Keep private areas off by default.

### Finish

**Goal** — A decision is easy to find even when the initiating session is dismissed. Ship keyboard access, accessible counts that open filtered queues, last-confirmed timestamps, deep links and readable Markdown offline. Test each on a narrow screen. Include a real zero-state with no attention badge.

The old “delight” work is optional in scope. `phases[].when` is rejected by the plan format. Keep this phase unconditional and make two extensions contingent on evidence inside it.

- For interactive answers, reuse the authenticated SASE gateway and the original gate ID, version and options. Open the trusted surface by default. Only offer inline responses once stale, already answered, disconnected, unauthorized and double-tap cases are safe. Keep credentials outside synced notes. Mobile Obsidian lacks Node and Electron APIs, so local shell actions need a fallback. [Obsidian mobile development](https://docs.obsidian.md/Plugins/Getting%20started/Mobile%20development).
- Show an existing goal when the host supplies it. SASE has a goal ledger and an accepted host-binding rule, but the checked source still describes binding as follow-on work. A citation does not bind. Verify the actual spawn path first. Never create a parallel goal binder or auto-settle a goal.

## What it should feel like

Keep the original task legible. Use a single quiet link and a short state in the existing typeface. A click or keyboard action on the state opens one card. Read the answer before the incident history. Here is a synthetic example of the same task through three moments.

```text
[ ] Restore keyboard focus after search       #agent
[/] Restore keyboard focus after search       demo-42   ◌ Queued
[/] Restore keyboard focus after search       demo-42   ✓ Review · 2

┌─────────────────────────────────────────────────────────┐
│ Review · 2 items                       demo-42 · 4m ago │
│ Restore keyboard focus after search                     │
│                                                         │
│ Esc now returns focus to the row you started on.        │
│                                                         │
│ Check it   Open search, move down, press Esc.           │
│ Evidence   Focus test passed      View change ↗         │
│                                                         │
│ [Accept & close]    [Request changes]    [Open run ↗]   │
│                                                         │
│ ▸ History                 Private · demo · via athena   │
└─────────────────────────────────────────────────────────┘
```

- When blocked, replace the success row with **Held · destination unknown** and **Check route**. For a pending gate show **Plan needs you** and **Review plan**. For a finalizer failure show **Couldn’t save changes** and **Open recovery**. If stale, show the last observation and disable actions whose preconditions cannot be verified. Never mark an unobserved worker as running.
- Opening the card cannot close anything. Focus the heading, restore keyboard focus on exit and expose named, comfortably sized controls. Render words and shapes alongside color, use theme tokens, respect forced colors and avoid motion. At narrow widths stack the actions. [W3C color guidance](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) and [target size guidance](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).
- **Accept & close** is Bryan's explicit Bob action, guarded by the current task and generation. **Request changes** captures feedback, creates a new generation with a new bead, preserves the prior note and links back to it. Double clicks coalesce. For a terminal result a restored tag alone asks for confirmation. No arbitrary agent-authored link becomes an executable action.
- The existing `bob-ledger-tools` chip uses the metadata cache. Keep rendering read-only, hide the chip on settled tasks and preserve the Markdown link with plugins disabled. Have explicit actions call guarded Bob commands or open a trusted SASE gate. Avoid a new checkbox lane, parallel inbox, periodic subprocess per chip or modal on hover.

## Proof before rollout

| Interrupt or vary this boundary | Required behavior |
|---|---|
| Two writers, repeated ticks, twins, edited child, stale parent route, undo or sync conflict | One authorized writer. Zero cross-task claims. Re-read after mutation. Ambiguity stops processing. |
| Crash after draft, between Bob's two file writes, or after claim before acknowledgement | Recover the same draft by ID. Verify both note and link. Repair an exact orphan through Bob or hold. One pickup, no extra note. |
| Lost launch acknowledgement, completed submit process, restart at midnight, publication renumbering | One charged request and one logical execution, with no automatic rerun after completion. Resolve the canonical ID and run before retry. An unprovable launch remains visible and held. |
| Gate, monitor, recovery, invalid return, rejected finalizer, old reply after redo | Zero false reviews. Only the current generation can advance. No automatic Bob settlement. |
| Visibility change, stale cache, public agent archive or log, forged directive in a task | Reject before disclosure. Check every output with unique synthetic sentinel strings. No injected workflow or extra launch. |
| Offline device, deleted link, archived or closed owner, lost local state | Follow the current Bob residence and linked note. If identity or budget cannot be rebuilt, pause intake and report the gap. Never replay the vault. |

Run the relevant repositories' guarded checks, compatibility fixtures and a crash test at every boundary. Check real device versions and chip deployment, including the prior Mac install interruption. Rehearse identity with about five consented classifications, a manual TUI bind and one research swarm after sync. Use a gate for any live pilot or global install. Keep new intake off on failures while harvesting and repairing accepted work. Publish last healthy tick, oldest pending item, counts by reason, and an actionable failure alert independent of the worker that failed.

Measure tag-to-link time from the first synced observation separately from device sync. Aim for roughly two minutes under normal 60-second polling. At about 30 delegations, compare first-return acceptance, review minutes, redo rate and evidence quality by mode. If fewer than about 40% are accepted first time, fix the handoff before raising throughput. A duplicate launch, false review, unintended settlement or privacy incident stops expansion immediately.

## Evidence for the next planner

- **Dev context** — audited `research:202612/dev2_successor_epics/dev2_successor_epics.md` (canonical publication `8685d64`), `research:202612/bob_sase_agent_loop/bob_sase_agent_loop__final.md`, `plan:202612/bob_sase_agent_identity.md`, `plan:202612/make_dev_repos_public.md`, `plan:202612/dev_beads_lineage_rename_v2.md` and dev beads `beads-1`, `beads-2`, `beads-2.10`. These document references belong to dev's sidecars.
- **Watcher** — `1n1.f1.f0.f0` transcript `gh_bbugyi200__dev-ace_run-1n1_f1_f0_f0-261215_130219`, its report `file:explicit:8a86eb8345e64abc83ccc7e1`, SASE tracking bead `sase-1ys` notes 5–6, user unit inspection, gate and monitor queries. Rechecked at 14:39 EST. An end-to-end wait remains untested. I performed no live deployment or migration.
- **Bob** — `bobs-org/bob-cli@93f8d2b0` in `docs/agents.md` and `src/native/agents/bind.rs`, plus Bob's `decisions:task-lanes-are-sticky` and `decisions:review-attention-follows-the-walk`. `bobs-org/bob-plugins@dc823b07` in `docs/agent-chips.md`. The renamed plugin is `bobs-org/sase-bob@bf9585d`. Its Python package and config key remain `bob_sase`. See `scan.py`, `visibility.py`, `returns.py`, `run_end.py` and `tests/fixtures/bob/README.md`.
- **Host** — `sase@8bfc0c863` in `src/sase/bead/{wait_status,task_launch,cli_work_task,work_prompt,cli_work_from_plan_project}.py`, `src/sase/finalizers/`, `docs/reference/work-units/plan-format.md` and `src/sase/artifact_providers/builtin_entry_goal.py`. `sase-core@1b653ffc` in `crates/sase_core/src/{task_type/spec,bead/mutation/close_remove,bead/events/reduction}.rs` and `crates/sase_gateway/src/routes/router.rs`.
- **SASE decisions** — `decisions:rust-core-required`, `decisions:plugin-commands`, `decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion`, `decisions:agents-sync-publish-only`, `decisions:project-labels-never-keys`, `decisions:global-install-is-human-only`, `decisions:check-full-is-explicit`, `decisions:goals-host-binds` and `decisions:goal-ledger`.

## Recommended solution

Retire the custom watcher under one owner, keep the approved dev migration separate and run **Dispatch → Review → Modes → Finish** as four serial `xlarge` phases in `+sase`. Keep manual binding available throughout. The decisive changes are to anchor identity before claiming, verify privacy before copying, preserve a visible recovery path and make SASE the only unattended launcher. Ship the task line and review card first. Expand when Bryan can trust both the result and the reason a request is still waiting.
