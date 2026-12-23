# Cancel the task, stop its work

**sase-249 · Independent design research · cdx · 23 December 2026**

**Build this.** Canceling a delegated task should also stop the machine spending time on it. If the work finished first, Bryan should see that result. Today the task can look settled in Obsidian while a whole research team continues working.

Give **Cancel task** one precise effect. When the machine that took the request verifies that its task is Cancelled, SASE blocks new starts for that request, closes the matching bead as `canceled`, and stops the work it can prove belongs to it. Show **Stopped** only after checking. A saved report, a committed change and time already spent remain history.

The hard part is identifying the work. A bead can have just one assignee while seven agents work on it. A single worker name can refer to two different runs. The most dangerous shortcut would be to turn a bead's assignee into a kill command.

## What Bryan should see

Keep the existing Task Card and its optional reason. Put a single consequence line before confirmation. Use a count only when the preview knows the count. Count delegated tasks in a project preview, since counting linked notes as live processes would be misleading.

```text
Cancel task
  Update the migration guide
  This also stops the delegated work on athena after sync.

  Reason  (optional)
                              ↵ Cancel task    Esc Keep open
```

| Moment | What to show |
| --- | --- |
| Local write only | **Task canceled · Waiting for athena** |
| Owner accepted, several agents | **◌ Stopping · 2 of 4 stopped** |
| A protected step is finishing | **◌ Stopping · Finishing a commit** |
| Nothing had launched | **⊘ Canceled before start** |
| Verified stop | **⊘ Stopped · Task canceled** |
| A result won the race | **✓ Finished before cancellation · View result** |
| Uncertain ownership or missing proof | **⚠ Stop unconfirmed · Check athena** |

Reuse the quiet neutral tone for cancellation, amber for a problem, and the existing green only for a real completed result. Keep the words visible without color, avoid animation, announce changes once, and give the pending status the same click, Enter and Space behavior as the Agent Card. For many tasks, show one summary with expandable exceptions. If routing is unknown, omit the host. For projects, the consequence line can read **Also stops work on 3 delegated tasks. Reopening won’t restart agents.**

There is a visibility trap. Closed rows lose their chips and leave the Agent Walk. Use a **temporary** status beside the existing agent link on a canceled row while a matching dispatch is unresolved. A local hint can say “Waiting for sync” before the host has seen the change. Keep the link and the ordinary quiet closed row after settlement. Show the durable outcome, last check, machine, stopped count, skipped work and links to retained results in the Agent Card and Agents Dash. Suppress spent gate buttons and conflicting actions even on a card already open. The host also rejects a stale answer after cancellation. Retain a single actionable SASE notification for an unresolved stop, including when the note has gone away. Let **Retry check** refresh the evidence for the same operation without bypassing any identity check. No new inbox or permanent counter.

These changes fit `bob-navigation-hotkeys/src/190-summary-modals.js:148–200` and `310-task-card-previews.js:699–714`, plus `bob-ledger-tools/src/142m-agent-chips.js:157–160,199–230`, `142n-agent-card-model.js:44–53,286` and `271l-plugin-agent-card.js` under `bob-plugins/plugins/`. Keep the Agent Walk scoped to open tasks per Bob `decisions:agent-walk-counts-waiting-tasks`.

## What I verified

I traced the checked-out code at `sase 650e4e4a98eb`, its pinned `sase-core a6d7a3061615`, `sase-bob 654edd4e733f`, `bob-cli e5b7ee521ebd` and `bob-plugins fbde9f18bc6e`. Below, bridge paths start at `sase-bob/src/bob_sase/`, Bob paths at `bob-cli/src/native/agents/`, host paths at `sase/src/sase/` and core paths at `sase-core/crates/sase_core/src/`.

**I reproduced the gap.** In the bridge's `tests/test_harvest.py` harness I created a fresh fake dispatch for each cell, changed the fake task to closed, supplied the exact lane and checkbox in the fake response and ran one harvest. I counted targeted task reads after setting up each case.

| Fixture at harvest | `done` / `[x]` | `cancelled` / `[-]` | Reads per case |
| --- | --- | --- | ---: |
| Claimed, unlaunched | Dropped · task closed | Dropped · task closed | 1 |
| Submitted, unacknowledged, no worker proof | Held · launch unproven | Held · launch unproven | 0 |
| Acknowledged, live | Running | Running | 0 |
| Acknowledged, live, sponsor already canceled | Running | Running | 0 |

The fixture's plain `closed=True` emits `done` (`tests/fakes/fake_vault.py:309`), so the existing mid-run test alone would miss a regression specific to Cancelled. I also ran **36 passing bridge tests** selected for closed tasks, canceled sponsors, Drop and launch uncertainty in `test_harvest.py`, `test_reactions.py` and `test_grant_harvest.py`, plus **21 passing host tests** in `test_agent_user_kill.py`, `test_kill_named_agent_gate.py`, `test_kill_named_agent_monitor.py` and `test_expire_blocked_waiters.py`. These verify current behavior and reusable pieces. The proposed integration has yet to be built or exercised across machines. No live task, vault or agent was used as a test target.

### Why a small change to harvest would fail

1. **The normal scan cannot see cancellations.** Bob `requests.rs:391–445,861–867,926–980` maps the canonical symbol and configured Cancelled statuses to `cancelled`. List mode only includes live tagged requests. Claim consumes the tag. A targeted lookup can find a closed untagged task in a live note. Each such lookup inventories live notes and builds a full record. The inventory excludes archives (`requests.rs:687–701`). Moves and archives can change both residence and ID and repoint the agent note (`bob-cli/docs/agents.md:386–393`).
2. **The bridge skips exactly the work we want to stop.** `tick.py:247–258,406–439` runs gates, reactions, then harvest even with intake disabled. `harvest.py:294–403,2489–2496` resolves uncertain launches first and bypasses the closed check for launched, acknowledged or live work. `_stopped_cancellation` at 2841 checks for an *already stopped* canceled sponsor under narrow conditions. A child can veto that cleanup. `reactions.py:234–294` deliberately leaves submitted or live work alone on card Drop and can terminalize with `bead_settled=left_open`.
3. **An observation can be too weak to authorize a stop.** `ledger/rows.py:205–280` records a UUID, generation, destination, anchor and bead. Intake rows lack `worker_run`. `harvest.py:3206–3216` accepts that absence for display and can fall back to a matching bead. Host `agent/host_completion.py:220–268` even accepts a clan name prefix while collecting report status. Neither test establishes exclusive ownership.
4. **A swarm has precisely one bead owner.** Host `bead/work_sase_swarm.py:434–466` enforces it. The planner owns a planning swarm, otherwise the lead usually does (`swarm_owner.py`). The lead, linker, researchers and parked planner may all be separate runs. In an epic, phases bind their own beads and the land agent binds the epic (`bead/work_prompt.py:128–134`). Killing only the owner misses both structures. `agent/clan_membership.py:21–34` explicitly says an empty roster means unknown.

## Requirements I would change

| Case | Proposed rule and reason |
| --- | --- |
| What triggers a stop | Treat Bob's **current resolved Cancelled lane** as the command for an active dispatch. That includes raw Markdown, a project cascade, and a merge's canceled **source**. A cancellation log is optional. The merge target has its own identity and stays untouched. Teach this consequence in merge and bulk previews as well. |
| Done, deleted, moved, untagged, archived, blocked | Preserve prelaunch closure handling for Done and let a live worker finish on Done. Absence, a generic `task_closed` error, removed links or tags, a changed route, or an archive path alone never authorize a signal. A moved or archived row can qualify through positive, updated identity and lane evidence. |
| Which assignments | Cover intake and completed `sase bob claim` attachments, including macro and skill claims with `origin=dispatch`. A manual `origin=bind` note only reports activity. An unfinished attachment needs recovery before it can authorize a stop. Never infer ownership from a citation, title, dependency, shared goal, name prefix or PID. |
| Drop and past runs | Keep Agent Card **Drop** as its own action. It is unavailable while Running and may abandon a result or pending request without canceling the task. Drop alone never orders a live kill. Track any still-owned execution until settled even if the card was dropped first. Preserve completed, accepted and superseded history. |
| Bead scope | Give SASE a distinct **cancel work** operation that records a normal canceled close and its execution scope. Use it for Bob. Ordinary bead edits, plain closes and historical canceled rows retain today's behavior. A future explicit SASE action can invoke the same operation. Do not turn every canceled close across all projects into a process command. |
| Undo and delay | A cancel undone before the owner verifies it has no effect on execution. After acceptance the stop is irrevocable for that generation. Reopen restores the task. A fresh explicit assignment creates new work. The owner can miss a transient offline cancel/reopen pair by design. |
| Already finishing | The first valid terminal bead transition wins. Keep existing Done, Superseded and their results. For an already canceled sponsor, attach a stop only with fresh Bob authorization and matching current execution evidence. No retroactive sweep, forced rollback, synthesized return, or promise to undo an external effect already in flight. |

The project cascade deliberately restores untouched rows on reopen (Bob `decisions:project-cancel-takes-its-work`). A merge leaves the agent link on the canceled source (`bob-cli/docs/task-merge.md:68–71`). A saved checkbox does not prove who edited it. This design trusts the same resolved task state across these paths. If Bryan wants only a specific human gesture to authorize stopping, that is a different product requiring an authenticated action and coverage for offline edits. Never infer authorship from cancellation prose.

## A design that survives a crash

### 1. Bob supplies facts, including whether this host owns the claim

For an initial read-only experiment use `BobClient.request_for_task` (`bob_client.py:344`) against a known live-note locator. For production I would add **one small, batched, read-only lookup** in bob-cli. Request just the active dispatch identities from this host's ledger. Return one result per requested identity with the note's request and bead, effective owner and ownership verdict, supersession status, resolved task identity, backlink match, canonical lane, revision and any ambiguity code. Omit titles, reasons, mail and snapshots. Use Bob's own resolver and projected note queue, group by note, and handle archived targets by validated archive pairing. Report conflicts, damaged notes, unknown or duplicated links, unresolved queue changes and unresolvable rows as uncertain. Recheck only the positives against fresh bytes immediately before acceptance. A read error delays that request and cannot stop another one.

This is worth a small Bob API change. `bind.rs:395–434` stamps `dispatch_host`, `ownership.rs:210–222` implements the owner rule, and `cli.rs:1084` uses it for updates. The list and show JSON at `cli.rs:702–734,866–909` omit that field. The run's `host` and the task's current `machine.owned` mean different things. The claim owner stays authoritative after a route edit. Apply the existing default for legacy notes, and require a matching local ledger and execution as well. A fallback default cannot confer control of a foreign run. Follow Bob `decisions:machine-owns-agent-request`, `decisions:servers-queue-note-writes` and `decisions:sync-merges-task-blocks`.

### 2. Record one intent before any irreversible effect

Run a cancellation pass before ordinary launch decisions on every bridge tick, including when intake is paused or tripped. Check cancellations again at individual and batch answer time. Reuse the existing prelaunch checks for unclaimed drafts, including recovery when a draft was written before the ledger learned its ID. Already accepted operations must be resumed even when Bob is unreachable. A confirmed cancellation must outrank the generic “unproven”, plan failure, missing return, and research publication branches. Keep the normal processing of unrelated requests independent.

Under the bridge writer lock, compare the current request and generation, note's `origin/request/bead/next`, bidirectional task link, destination, and `digest_ok`. Inside the owning bead store recheck full ID, type `bob`, `external_ref=bob:req:<digest12>`, `request_digest` and `generation`. The abbreviated digest is a lookup aid (`draft.py:1349–1364`). Before the initial bind, a still-unlaunched draft with no note uses the existing guarded draft identity and close path only. That exception confers no process authority. Never equate the post-cancel content digest with the original brief, since the checkbox itself changed. Use the updated note locator for a moved task without rewriting the old ledger key or trusting a reused block ID.

Add a new migration in `ledger/schema.py` for a per-request cancellation record, with a unique operation ID, phase, observation revision, pending effects, retry time and last error code. Once that record is committed after the fresh check, reopening can no longer withdraw the stop. Reuse its ID across lost replies. Suppress normal gate repair, grant, requeue, redo and harvest writes while pending. Store no free text from the task. The bridge owns delivery and note repair. **SASE owns one durable execution record** keyed by the operation and the host's immutable work identity. The host must be able to finish stopping after a bridge crash. A single local host job can drain outstanding operations on startup and periodically. Index unresolved work separately, including `left_open` card drops, so each poll handles active assignments and incomplete effects without replaying history. No network call, process wait or signal belongs inside a database transaction.

### 3. Fence launches and close the exact tree

At dispatch launch, persist a host-owned work ID tied to project/store, bead incarnation, request generation and launch attempt. Record actual run artifacts and the exact cohort launched together. Pass that ID through host launch metadata (`axe/run_agent_directive_metadata_build.py:33–62`, core `agent_scan/wire.rs:518–575`), gate and monitor continuations, retries, delegated plan launches and epic members. When a running worker claims a task, bind its exact existing run or verified original swarm roster at attach time. Never copy ownership through an arbitrary environment, nested prompt, or wait edge. Existing rows may be adopted only with equivalent proof. Report legacy uncertainty explicitly.

The host can recover from any of these proposed steps.

```text
Verified request → Block new starts → Attempt guarded close
                                         ├─ Other outcome won → Keep result
                                         ├─ Uncertain → Recheck and explain
                                         └─ Canceled → Stop owned work
                                                         ├─ Verified → Stopped
                                                         └─ Pending  → Retry
```

- **Fence first.** Serialize registration of new owned work with admission of the stop. Pause new starts for this identity while validating the bead. An already accepted spawn must be recorded as outstanding before the lock is released. Recheck inside submit, spawn callback and before the provider starts. Apply the same check when a parked waiter wakes. Core `bead/read.rs:441–450` treats *every* closed resolution as satisfying a bead wait, so closing first can wake work. Keep ordinary unrelated dependents' wait semantics.
- **Validate and close.** Reuse the machine-owned mutation and publication path in `sase_api.py:953–976,1095–1110`. In one guarded core mutation, compare expected sponsor incarnation and the exact set of unfinished descendants against verified delegated plan, epic and phase ownership. If every unfinished descendant belongs, apply the existing reasoned forced-cancel semantics for precisely that set, preserving already closed children. For a leaf use normal close. Give the public store a fixed reason such as “Canceled from Bob”. Never copy the private cancellation reason. Return the actual closed IDs and event IDs. Core `bead/mutation/close_remove.rs:286–349,402–431,483–531,629–690` already handles descendants and gates the return requirement on Done.
- **Do not guess through a conflict.** Blind `--force` can sweep more work than was inspected. If an unrelated or unprovable child blocks the close, keep starts suspended for the verified request, show a blocker naming the affected IDs privately, and require resolution. Never label the parent canceled or kill an unknown child. If a different terminal close won, retire the provisional stop and preserve that result. On store outage retry without signaling. On crash after commit, recover via stable operation-to-close-event linkage and re-read the effective state, including after publication merges. Persist publication retries separately. A local committed close can secure local work during an outage, while cross-machine confirmation remains pending.
- **Bind the effect to this cancellation.** Record the operation ID atomically with the close or in durable mutation evidence that can be replayed unambiguously. Never parse the reason. Keep private run paths and Bob UUIDs local. Core `bead/wire.rs:902–926` reserves close provenance for the closing agent, so do not impersonate it. Reopening or a new generation must never redirect old retries to new work.

### 4. Stop the work and prove it stayed stopped

| Target | Required behavior |
| --- | --- |
| Launch gate and grant | Remove only this batch member. Cancel a shared gate only once empty. Reuse `reactions.py:345–435` and `launch_gate.py:1345–1407` for grant checks. Revoke an owned unreserved grant. For an answered gate, a reservation or an unknown submission, retain the exact proc and generation evidence until reconciled. |
| Direct, queued and waiting runs | Revalidate project, artifacts directory, immutable run identity, work membership and live process identity immediately before acting. Stop parked members too. Reclassify a waiter that started during inspection. Remove only its own stale markers and notifications. |
| Research and plans | Include only the recorded dispatch roster in the exact clan generation, then its owned session turns and proven delegated children. Fence all waves before stopping any. Count an agent once across mirrored session rows. No other member of the same tribe, similar name or subsequently joined clan is implied. |
| Monitors and gates | Use `monitor/exact_stop.py:40–102` with monitor ID, artifacts generation and supervisor identity. Cancel an unanswered gate through its own record. Respect live decision ownership and protected processes. Let an already committing decision reach a safe boundary and block its follow-up. Never signal the creator via a shared gate PID. |
| Finalizing, recovery and remote work | Protect an in-flight repository mutation, preserve its actual result, and block new handoffs, retries, escalations and restart. Respect existing hijack custody. Never signal a remote PID. Send only to a proven owning host through supported host control, otherwise report pending with the owner and last observation. |

**Two implementation hazards deserve specific tests.**

First, an approved launch can be between reservation and proof. Core `bead/approved_launch.rs:411–466` can retire a closed bead with `BeadNotOpen`. Host `scripts/_bead_task_triage_admission.py:364–411` can then release an unproven reservation. Capture the outstanding submission identity before closing. Treat journal retirement as admission bookkeeping only. Guard both the reuse path and `before_submit` in `bead/task_launch.py:125–173` because reuse bypasses the callback. Cover the submitting race in `_apply_admit` at 450–527. A task proc exiting successfully cannot prove its workers have ended. A deliberate later launch against a closed bead is possible under core `bead/mutation/claims.rs:204–277`. It must have an independent identity.

Second, `agent/running.py:96–125,442–465` takes an already located agent but still looks up monitors **by name** before checking whether that agent is done. Factor out an exact-target variant. Require `live_verified_agent_pid` (`agent/_user_kill_intent.py:243–255`) for automatic signals and persist the intent successfully before the first signal. The current marker writer can return `None` on I/O failure. Reuse the verified termination engine (`agent/user_kill.py`, `agent/_user_kill_request.py:213–273`) with its existing grace, escalation and survivor checks. An immediate signal, a name miss, an identity mismatch or an incomplete scan is insufficient proof. Keep custody over any unsafe workspace until verified. The SIGTERM handler can release it early (`axe/run_agent_runner_signals.py:48–86`), so also guard workspace reuse. Preserve dirty state for recovery and report it, without promising an automatic commit or rollback.

Use the admission points demonstrated by `agent/launch_spawn.py:590–609` and `agent/hijack/runner_boundaries.py`. Cancellation must also cover in-process delivery and adoption replay under `axe/run_agent_exec_staged_dispatch.py:149–209`. Borrow those checks without creating a hijack or a resumable held workspace. Re-scan owned targets from revalidated host records after each pass. Require a complete inventory, no registered in-flight submission, no remaining live or parked member, no actionable gate or follow-up, and no survivors before attesting quiescence. An unreadable member should not prevent stopping independently proven siblings. Retry only unresolved effects.

### 5. Tell the truth once

Use the bridge writer lock for short state transitions and a compare-and-set on the same request. Run the slow stop outside that lock. Once SASE acknowledges the request, send a pending status to the Agent Note through Bob's dispatch update. I would use note-only `held` with a short reason and a sparse, typed `cancel_status` field for pending, blocked or stopped. Do not transition the ledger to its launch-time `HELD` state. Older renderers still have a readable reason. Clear the actionable gate ID, suppress Drop on pending stops, and never refresh `observed_at` merely to look current. After verification write `dropped` with a concise reason and render **Stopped** from the typed outcome. Record `bead_settled=closed` before the ledger moves to `DROPPED`. If a previous card Drop already marked the note or row as dropped, keep that terminal state and update only the cancellation details. A missing note after acceptance must not block the physical stop or be recreated implicitly.

Keep pending intent distinct from human Drop. Have gate repair, reactions and harvest check the operation before their normal behavior, including when a note update succeeded and the bridge died before marking it delivered. Guard note updates against a stale request, supersession and a concurrently accepted return. Preserve prior evidence and clear obsolete progress. Unexpected failures remain visible, but an intentional stop must never generate “ended without a return”, auto-heal, or publish a late Review. See Bob `note.rs:821–907` and bridge `harvest.py:2511–2525,2603–2757`.

## Alternatives, costs and release criteria

The simplest prototype is a targeted read for each active row plus a named kill. It misses archives, scales with repeated inventories, leaves siblings and can stop a recycled name. An Obsidian-only callback is faster on one desktop but misses Git edits, project sync and offline changes. A global watcher of canceled beads loses the distinction between a deliberately attached later run and an earlier canceled one. A direct gateway wake-up could later reduce latency if measured. Keep the same owner verification and scheduled recovery path.

Two outside precedents reinforce this design. [Kubernetes finalizers](https://kubernetes.io/docs/concepts/overview/working-with-objects/finalizers/) distinguish acceptance from cleanup. Its [garbage collection documentation](https://kubernetes.io/docs/concepts/architecture/garbage-collection/) warns that cached ownership can omit concurrently created dependents. [GitHub Actions cancellation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-cancellation) separates controller decisions from runner-side escalation. SASE already has its own termination engine and timings.

**Costs and rollout.** This crosses Bob, the bridge, the host and Rust core. Put deterministic ownership, tree validation and transition rules in `sase_core`, expose tested PyO3 bindings, advance `sase-core-revision.txt` and keep Python responsible for I/O. Respect `decisions:rust-core-required`, `decisions:handoffs-end-through-host-completion` and `decisions:below-floor-strands-escalate`. Preserve `decisions:live-bead-not-snapshot` for ordinary changes. Document the narrow exception that an explicit accepted stop ends work without a read-and-retry turn. A generic cancellation rule would require revisiting that decision.

Start with fixture replay and a counts-only preview of verified, ambiguous and missed ownership. Introduce work identity and admission checks before enabling signals. Verify capability across the owning host, bridge and Bob. If a required capability is absent, expose **Stop unavailable** and keep the intent recoverable. Avoid any name-based fallback. During rollback disable new intake of stops first and finish or explicitly resolve accepted ones before downgrading the ledger. The default job runs every 60 seconds when enabled with a three-minute timeout (`default_config.yml:74–92`). Vault sync adds independent delay (`bob-cli/docs/vault-git-sync.md:764`). Aim to accept by the next healthy tick after the owner sees the change. Measure sync delay, acceptance-to-stop time and oldest unresolved operation separately. Never promise a one-minute end-to-end stop.

**Tests I would require before enabling this**

- Extend the fake to represent real lanes and symbols. Test Done, Cancelled, custom status, project cancel/restore, merge source, move plus reused old ID, archive, ambiguous link, conflict, missing note and wrong machine. Exercise intake off and tripped.
- Run a synthetic direct worker, an attached claim, a planning swarm with waiting members, an epic with a completed phase, a protected finalizer, a monitor and a gate. Seed an unrelated lookalike and a new generation. Verify zero signals outside the roster, one close per open owned bead and intact completed results.
- Interleave cancellation with batch approval, preparing, submitting, lost acknowledgement, spawn, gate answer, wait release, plan creation, normal Done, reopen and retry. Crash after each durable write and external effect. Replay twice. Check for no duplicate launch, close, notification or timeline entry, no orphan successor and no lost workspace.
- Force unreadable identity, reused PID, failed marker write, partial index, survivor, offline owner, publication failure and refused note write. Show **Stop unconfirmed** until proof, repair the note independently and verify keyboard and screen-reader behavior with the inline chip hidden. Use disposable projects and synthetic vaults.

## Recommended solution

Keep **Cancel task** as the one gesture. Let Bob verify the current canceled task, let the bridge deliver one durable request for its exact generation, and let SASE fence, close and stop only the work it owns. Ship the confirmation and recovery experience with the stop itself. The acceptance test is simple for Bryan. Cancel a task while its research workers are running and its planner is waiting. After sync, the card should show what stopped, the bead should say **Canceled**, no planner should start, and an unrelated run should still be working.
