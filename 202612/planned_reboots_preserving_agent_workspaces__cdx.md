# Reboot the machine and keep the work

**Design research for sase-252 · cdx · 26 December 2026**

A planned reboot is worth building. On a busy host the hard part for the operator is
remembering which sessions were working, which were waiting on people, and what had
already changed on disk. SASE can carry that responsibility across a boot. A blanket
kill and relaunch would make the most valuable sessions the most dangerous to restart.

**The promise I would put in the confirmation dialog** is “SASE will save these
workspaces and start a new turn in each after boot. Anything it can't verify stays
paused for you.” A new turn can cost tokens, forget unsaved reasoning and repeat an
external effect. No process, terminal or in-flight command survives by virtue of this
feature. Show those limits before asking for consent.

## Changes I would make to the requirement

| Proposed change | Why |
| --- | --- |
| Protect one local SASE installation across **all** its projects, for a human-requested full reboot. Ship Linux with systemd and logind first. | Power affects the whole host. Filtering the Agents tab, choosing a project or viewing a remote tab must never narrow the inventory. No remote power API, arbitrary shutdown hook, outage auto-replay or fleet rollout. |
| Continue eligible active provider turns in their held workspaces. Keep the original turn and its evidence. | SASE runs one provider turn at a time. A named restart wipes artifacts and replays the task. A successor can inherit the changes, obligations and session history. |
| Treat a missing recovery path as a visible blocker **before stopping anyone**. | A reboot will also destroy waiters and non-agent processes. A skipped row is a loss if it has live work and nobody owns recovery. A partial stop after an unexpected failure still needs an exit. |
| Authorize one automatic continuation attempt per saved turn. Give each a verified result or a reason and action. | Exactly-once external work is impossible to infer from a process exit. A bounded attempt with retained evidence is useful even when a provider is unavailable. |

These are product choices, especially the platform limit and the conservative treatment
of unsupported work. If most real previews are blocked by queued swarm members, extend
durable waiting before broad rollout. A button that is almost always disabled would
fail this brief.

## What SASE already does

I traced SASE at `dd52ad9cb39a` and sase-core at `b66ae6a73057`. The Rust
`agent_hijack` subtree and `bead/epic_rearm.rs` match SASE's CI pin `1bafb050f0fc`
for these paths. Short Python paths start at `src/sase/` and short Rust paths at
`crates/sase_core/src/`. The reboot commands and states below are proposals.

| Candidate | What exists | Decision |
| --- | --- | --- |
| `sase agent restart` or provider drain | Immediate stop, wipe and relaunch. Drain calls that operation sequentially. See `docs/reference/cli/agent.md` and `src/sase/agent/_drain_execute.py`. | Avoid. The replacement starts immediately, old evidence is deleted and a prompt can have side effects. |
| Broaden `agent_auto_restart` | The update healer already has a ledger, adoption after crashes, a storm limit and grouped notices. It deliberately excludes manual stops and declines automatic relaunch from `provider_running` onward. See `docs/reference/agent-auto-restart.md`. | Borrow those patterns. Keep update recovery's safety boundary. Its “boot” code digest cannot establish an OS reboot. |
| Serialize provider sessions or issue a system shutdown and react to SIGTERM | Adapters vary. Detached scopes, monitors and one-off commands have separate owners. The host stops supervised children on exit. See `detach_scope.py` and `service/host_lifecycle.py`. | Avoid. An OS shutdown callback is too late for a multi-repository capture. Service restarts also deliver SIGTERM. |
| Agent Hijack followed by Continue | Stop intent before signal, pinned claim, verified process tree, held workspace, typed admission, narrower or equal permissions, successor acknowledgement and settlement. See `docs/reference/agents/agent-sessions.md`, “Hijack recovery”. | Reuse per turn. Add explicit reboot ownership, stricter verification, an admission barrier and a boot coordinator. |

The governing decisions are `decisions:single-turn-agents`,
`decisions:adapters-normalize-harnesses`, `decisions:host-owned-completion`,
`decisions:handoffs-end-through-host-completion`, `decisions:goals-host-binds`,
`decisions:canceled-bead-stops-agents` and `decisions:rust-core-required`.
In particular, a staged handoff belongs to the host after finalization. Stopping a
provider never authorizes SASE to forge completion or execute a suppressed payload.

### Evidence from read-only probes

I called the checkout's Python facades against installed `sase-core-rs 0.47.1` with
synthetic dictionaries. The checkout's editable environment lacked an importable
native extension, so I used the installed CLI's interpreter with `src` first. I made
no live agent, service, power or permission changes. These probes cover reducers and adapters only.

For `agent_hijack_decide` schema 2 I started with a local `RUNNING` LLM in
`provider_running`, a live synthetic PID, numbered claim, capability and attachable
successor. I changed one category of facts per case.

| Case | Observed decision | Consequence |
| --- | --- | --- |
| Active LLM | `immediate / llm` | Candidate after stricter checks |
| Executing finalizer or staged pipe | `latched / finalizing` or `latched / staged_pending`, both eligible | Wait. A latch may suppress adoption. |
| Running monitor | `immediate / monitor`, eligible | Separate command semantics |
| Executing gate / pending gate | `refused / gate_executing` and `redirect / gate_pending` | Wait for execution. Leave the pending decision alone. |
| Live numbered waiter / dead numbered waiter | `immediate / llm` and `immediate / processless` | Even the adapter alone cannot identify an active provider |
| Claimless waiter / prior hold / remote | `nothing_to_keep`, `active_hijack`, `remote_row` redirects | No new stop or recovery ownership |
| Home mode / bulk | `home_mode` and `bulk_mark` refusals | Enumerate supported occupants individually |

The raw executing-gate decision differs from the latch description in the session
guide. Either result precludes immediate interruption. Test both at the integration
boundary. See `crates/sase_core/src/agent_hijack/eligibility.rs` and
`src/sase/agent/hijack/facts.py`.

A second probe applied `begin_stop`, `confirmed_stop` and `begin_resolution` to a
synthetic requested record. Revisions 1–3 were `stopping → held → resolving`.
Repeating `begin_resolution` was rejected. `hijack_recovery_confirm` returned
`settle / proven` with matching facts. Removing the bound acknowledgement, changing
workspace, leaving admission in flight, changing launch identity or mismatching
inheritance each returned `retain` with its own reason. Keep this distinction in both
interfaces. A successful recovery command can mean queued. See Rust
`agent_hijack/{ledger,execution,reconcile}.rs` and Python
`agent/hijack/{recover,_recover_confirm_flow}.py`.

## What the operator sees

Use **Admin Center → Machines → local row → Reboot…**. The current route is `#`
then `3`. Add pane-local `b` for the preview. `r` and `R` already mean Repair and
Rename. Use the selected row's `kind == "here"`, never an alias string. A remote row
gets no reboot action or fallback to the local host. Keep Enter for Show Agents.
This follows `docs/reference/tui/admin-center.md` and the worker pattern in
`src/sase/ace/tui/modals/machines_pane.py`.

```text
  Reboot athena                                      LOCAL MACHINE
  All users will disconnect. Save work outside SASE before continuing.

  2 to continue       1 will stay pending        1 blocking reboot
  ───────────────────────────────────────────────────────────────────
  !  publish       Running a command        Wait for it to finish   ↵
  ↻  compiler      sase      Workspace 7    Continue here after boot
  ↻  index         docs      Workspace 4    Continue here after boot
  ·  review        Approval pending         Your decision stays open

  Service enabled · Starts at boot · Provider access checked
  Reboot unavailable until publish finishes.

  [ View blocker ]       [ Refresh ]                       [ Back ]
```

Lead with the machine and consequence. Keep the first blocker focused, put fixes next
to it and preserve selection by immutable turn ID on refresh. Use the theme's warning
color for blockers, subdued text for unaffected rows and one accent for progress.
Reserve red for the final destructive action or an error. Pair every glyph with words.
On narrow terminals stack the reason under the name. Scroll the list, keep the totals
and action visible, and use names from the project display snapshot
(`decisions:project-labels-never-keys`). Omit prompts, secrets and raw tool output.

When ready, replace the blocker line with the new-turn cost and recovery conditions.
**Review reboot** opens a short confirmation. Type the displayed OS hostname to enable
**Save 2 & reboot athena**. Show both names if the configured label differs. Default to
Back. Freeze the reviewed membership, host and proposed actions by digest. A new agent,
different occupant or changed risk sends the user back to a highlighted diff.
A clean finish may only shrink the set and must be reported. Refresh never auto-confirms.

```text
  athena  ·  Saving work                              1 of 2 verified
  ✓ compiler    2 repositories saved
  … index       Waiting for its process tree to exit              5s
  [ Cancel reboot ]                   Saved work will remain paused.
```

After the request, show “Reboot requested. This connection may close.” Remove the cancel action
once the request is committed. On reconnect display one persistent summary in Machines plus one
deduplicated notification. The Agents tab can overlay **Paused for reboot** on an
owned hold and link to the successor after confirmation. Do not create a new bucket.
One example of a partial outcome is “athena restarted · 1 continued · 1 needs you”.
Selecting the latter might show “index · Workspace 4 saved · Sign in to the provider”
with **Check again** and **Open recovery**. Successful rows link to the new member.
Session waits follow the existing recovery edge. Exact-turn history stays inspectable.

### Matching command line

| Proposed command | Contract |
| --- | --- |
| `sase reboot` | Read-only impact preview, or current operation if one is active. No hidden countdown. |
| `sase reboot start` | Repeat the live preview, require a controlling terminal, explicit hostname and the OS authorization flow. Same report and blockers as the TUI. |
| `sase reboot status [ID]` | Read the latest or specified operation, including each saved turn, outcome, successor and next action. |
| `sase reboot cancel ID` | Withdraw a preparation before the power boundary. Finish any stop in flight. Never signal a new target after cancellation wins. |
| `sase reboot resume ID` | Interactive preview and confirmation to continue still-owned safe holds after a canceled or refused reboot, or a missed boot window. No power action. For an individual held turn, `sase agent recover NAME` already opens the menu. |

Expose `-j/--json` on preview and status with `schema_version`, machine, boot check,
snapshot time, operation ID, phase, counts and per-turn reason codes/actions. Read
success is distinct from `can_start`. For mutations, exit 2 for an unchanged refusal,
1 for failure or partial effects, 0 for the named action accepted. A disconnect may
prevent any exit code. Persist the ID before the first stop. Never claim the host
restarted based on the old CLI's exit. Keep commands sorted in help. No unattended
`--yes`, force, remote selector or configurable reboot command in the first release.

Keep the power request in the foreground human session. Workers may collect facts,
save work and reconcile results. They cannot request power later. Use Textual workers
for all scans and I/O, discard stale generations, suspend the TUI for any terminal
authentication, and keep preview lazy. Update `MachinesPaneKeymaps`, keymap metadata,
`src/sase/default_config.yml`, pane hints, `?` and reference docs together.

## Determine the complete impact first

Build a fresh inventory across projects. Cross-check the artifact index with active
claims, occupied workspaces, launch requests, process identities, gates, monitors,
procs and active hijack records. Include hidden and detached work. A stale index or
unexplained live writer blocks. `agent/running_listing.py:list_running_agents` filters
rows and merges hijacks. Its output is a projection. Resolve a session to its actual
occupant, deduplicate that generation and account for **other** waiters separately.
Count local clan members independently. A dispatch running here belongs here even if
requested elsewhere. Never signal remote work.

| Observed local work | Policy for the first release |
| --- | --- |
| Live, same-boot, hijack-capable LLM with an exclusive numbered workspace, known `provider_running` phase and safe continuation | Save and continue. Require `immediate / llm`, a concrete target and transferable context. A standalone turn may be promoted into a session by existing recovery. |
| Starting, retrying, finalizing, adopting a handoff, executing a gate or finishing a monitor | Let the owner settle. Refresh before any stops. After a bounded wait show a blocker. Never auto-force, apply a latch that swallows a follow-up, or treat a replacement as the approved occupant. |
| Pending durable human decision, manually hijacked or stopped, already done, remote-owned | Preserve its existing disposition. No auto-answer, restart or adoption of someone else's hold. An in-progress manual resolution must finish first. |
| Pending phase or land waiter of an open epic | Let `epic_rearm` own **only** proven covered cases. Check enabled job, cutoff, slot, identity, other live owners and post-boot eligibility. Show “Scheduler will reassess”. If coverage is uncertain, block. Never hijack these waiters. |
| Other live dependency, timer or capacity waiter, unproven queued launch | Keep a proven durable, undispatched request with its existing owner. Block process-backed waits without such recovery. A later extension should persist dependency identities, original absolute deadline, admission and ordering, then re-evaluate once. |
| Live monitor, named command, one-off proc, ToolRun, deploy or ambiguous side effect | Wait for settlement or have the user resolve it through its own controls. No command replay. For an interrupted monitor preserve existing known-result, elapsed simple-sleep and `lost` rules. Normal managed daemons follow service policy. |
| Home mode, unowned or shared workspace, unsupported workflow, unknown process identity or unsafe storage | Block with a specific way to inspect or finish the work. No silent exclusion. |

This matters because `axe/run_agent_lean_wait.py` parks a **process**, and hijack's
`_stop_orchestrator_transaction.py` cancels its wait marker. A Continue could bypass
the original condition. `scripts/_epic_rearm_scan.py` and Rust `bead/epic_rearm.rs`
exclude canceled waits and have narrower coverage than “all queued agents”. See also
`docs/reference/automation/{scheduler-default-routines,monitor-operations,tools}.md`.
Other OS users, other SASE homes and unsaved applications are outside this protection.
Surface the limitation even with zero agents. Block known conflicting hosts, other
users' active sessions, or conflicting shutdown operations.

## How to cross the boot safely

### 1. Prove a recovery path while everyone is still working

Check that the managed service for this exact UID, canonical `SASE_HOME` and machine
is active, persistently enabled, current and running compatible code. Require a
boot-capable user manager, durable home, state and workspace storage, healthy
snapshot space, and access to the needed repos and provider configuration from the
**service environment**. SSH sockets from the interactive login can disappear at boot.
Reuse the effective-environment diagnostics in `docs/reference/agents/service-host.md`.
Label unknown connectivity honestly. A known lost credential or missing activation
path gives a fix before disruption. Never enable lingering, store credentials or
install anything implicitly.

`service/platform_units.py` uses a systemd user unit under `default.target` on Linux.
[loginctl documents lingering](https://man7.org/linux/man-pages/man1/loginctl.1.html)
as the way to start the user manager at boot without a login. Check the actual
persistent enablement state, beyond the running PID. With a synthetic successful
`linked` response, `service/platform_managers.py:linux_unit_enabled` accepted it.
[systemctl's unit state table](https://www.man7.org/linux/man-pages/man1/systemctl.1.html)
distinguishes a link from enablement and normally returns nonzero for linked. The synthetic case illustrates the need for positive enablement
evidence. It does not establish a bug on a real system. For a login-only setup, show “Recovery would wait for login” and block the
unattended promise. The macOS LaunchAgent merits a separately tested login design.
`service/boot.py` reads `kern.bootsessionuuid` there, while `core/process_identity.py`
derives its token from `kern.boottime`. Never compare those as one ID.

For Linux, use an injected local system-bus adapter to
[logind's Manager](https://freedesktop.org/software/systemd/man/latest/org.freedesktop.login1.html).
Query `CanReboot`, active shutdown inhibitors, sessions, pending shutdown and
`PreparingForShutdown` before preparation and again at dispatch. Deny unknown,
unsupported, inhibited and forbidden states. Show delay inhibitors. Require a tested
interactive authentication path for `challenge`, otherwise refuse before stopping.
SSH users may lack an authentication agent. Use the
[polkit terminal helper](https://polkit.pages.freedesktop.org/polkit/pkttyagent.1.html)
bound to the actual D-Bus caller for that case, verify registration first
and leave secrets to the OS. A capability query never reserves permission.

Make one ordinary `RebootWithFlags` call with only
`SD_LOGIND_ROOT_CHECK_INHIBITORS` where supported. Require inhibitor-respecting
semantics on the target version. Exclude skip, soft reboot, force, shell interpolation,
privileged service helpers and policy changes. Refuse agent, monitor, automation and
gateway origins at the shared mutation entry. Environment guards help avoid mistakes.
They cannot authenticate a human against arbitrary code with the same UID. Keep OS
authorization independent. Do not count on
[shutdown signals and delay locks](https://wiki.freedesktop.org/Software/systemd/inhibit/)
to supply the time needed for preparation.

### 2. Freeze starts, then save exactly the reviewed turns

Use a bounded machine-local journal outside workspaces, for example
`$SASE_HOME/reboot/active.json` plus a limited history. One operation at a time.
Use a private directory and files, validated ownership, exclusive creation, versioned
records and compare-and-swap revisions. Track the stable local installation identity,
UID, home, old kernel boot ID, coordinator process token, approval digest, deadlines,
phase and per-row references. Store no executable command, raw transcript, arbitrary
environment or credential. Trust only locally resolved records. Corruption, an unsafe
path or a newer schema disables automatic action and surfaces repair instructions.

1. **Publish the admission barrier.** Serialize that publication with final claims
   under `runner_slots.lock`. Give every crossing launch a visible reservation until
   it is either registered or abandoned. Drain racing reservations and re-inventory
   before stopping. A launch winning first appears in the review. One losing to the
   barrier gets a retryable refusal or remains durably pending, without consuming
   approval or losing its wait. Avoid broad “pause scheduler” or `agent hold`. Holds
   fail open and expire with their owners (`decisions:hold-pull-fail-open`).
2. **Cover the gaps.** Check both branches in
   `agent/launch_admission_engine.py`, direct `agent/launch_spawn.py` and claim
   callback, retries, gate decision execution, staged adoption, dispatched arrivals,
   monitored/one-off work and the runner before provider entry. A slot-only check
   misses `try_claim_runner_slot_without_parking`, which can let a caller proceed
   unclaimed. Keep settlement, cancellation and status available. Defer new effects
   without marking a handoff delivered. Preserve lock orders in
   `core/runner_slots/_admission_lock.py` and `agent/hijack/locks.py`. Never hold a
   global lock through spawn, signals, Git, authorization or a provider wait.
3. **Record ownership before signaling.** For each row persist the intended hijack
   ID, target key, project, concrete member, artifact generation, workspace pair,
   claim owner and boot/start token. Add a strict operation-bound entry into
   `agent/hijack/_stop_orchestrator_flow.py`. Its public path can coalesce a
   pre-existing user hold, retry `stop_blocked` or request a latch. A successful
   return alone grants no reboot rights. Match the expected generation before those
   branches and again at mutation. Bind the owner in both records so crash repair
   can join them. Reject any other operation's slot. Use a structured origin on the
   hold, since the existing `source` parameter goes into the kill intent. A manual
   hijack must remain manual even after a coordinator crash.
4. **Win the race with completion safely.** `axe/runner_lifecycle_phase.py` calls
   disk phase writes best effort. Add a runner capability and a serialized choice
   at provider exit between accepting a stop and entering finalization/adoption.
   If finishing wins, let it finish and re-evaluate. If stop wins, prevent new
   finalizer, retry or follow-up effects. Never hold that lock while waiting for the
   runner. Older runners lacking the handshake can finish naturally.
5. **Stop and verify.** Use `live_verified_agent_pid` plus a nonempty matching boot
   and start token immediately before termination. In a probe,
   `process_identity_matches(99, None)` returned true by design. Also, the current
   stop transaction omits the ledger constructor's optional process token.
   Strengthen this path. Reuse intent, claim pin, protected-process exclusions,
   graceful TERM, bounded escalation and rediscovery in `agent/_user_kill_tree.py`
   and `agent/hijack/_stop_{claim,orchestrator_common}.py`. Survivors, ambiguous
   tool effects, or a disagreeing done marker block power. A real finish wins.
6. **Verify the saved work.** Require an owned `held` revision, matching hijacked
   marker and claim, readable prompt/context and full inheritance evidence. Verify
   primary and every opened linked, external and sidecar checkout. Require a
   verified rescue pack plus manifest for changes or positive evidence of a
   no-work tree. Record fingerprints for both. Check again before dispatch and
   after boot. Leave changed or missing workspaces untouched for review.

Two important gaps make a plain loop over hijack unsafe. First,
`agent/hijack/_stop_evidence.py` captures best effort. The release helper
`_release_snapshot.py` can return existing entries on an empty root list and tolerate
a failed metadata merge. A `RepoSnapshot.as_record()` round trip in my probe dropped
`manifest`. Extend `workspace_provider/{repo_snapshot,_snapshot_capture_source}.py`
to return strict inventory coverage and verifiable locators for this use. Second,
atomic visibility alone is insufficient. `notification_gates/durability.py:fsync_dir`
swallows failures, and `_snapshot_capture_payload.py:publish_manifest` uses replace
and readback. Require successful file and containing-directory sync for the critical
records and rescue payloads before power, including new directories. See
[fsync(2)](https://man7.org/linux/man-pages/man2/fsync.2.html). Snapshots protect
repository work, with no promise for ignored files, remote effects or unsaved memory.

### 3. Separate permission to continue from permission to reboot

The journal records consent to **continue** a sealed set on the next observed boot
within a disclosed window. It must never be an instruction for a daemon to reboot.
Only the foreground caller that wins the one-time transition into `requesting` can
call logind. Persist that transition before the call. This covers the gap where the
machine goes down before the caller can record success. No second caller, watchdog
or startup path may repeat the power request.

| Durable observation | Action |
| --- | --- |
| `preparing` or `saving`, cancellation, partial stop, disk error or coordinator lost | No power. Finish reconciling in-flight stops by their IDs, disarm and reopen admission. Show the saved subset and **Resume here**. No unattended same-boot launch. |
| All reviewed rows accounted for, final scan clean, snapshots verified | Atomically seal and enter `requesting`. Cancellation competes on the same revision. After this boundary withdraw the Cancel button. |
| Definite OS refusal or authentication canceled | Persist disarm before lifting the barrier. Offer **Resume here**. Preserve holds even if the terminal disappears. |
| Accepted or response lost, same boot | Report pending or uncertain. Check logind for a shutdown in progress. Never retry power or infer a reboot from elapsed time. If definitely idle after the request deadline, disarm. If uncertain, retain the holds and require explicit review. |
| Sealed `requesting` or `accepted`, matching host, new nonempty boot ID, fresh consent | Claim that destination boot once. Convert the global barrier to per-target reservations, then schedule recovery. |
| Boot changed before sealing, unknown ID, expired consent, inconsistent clock, moved home or second boot during recovery | Keep evidence. Reconcile existing launches only. Show **Needs review** and never begin another automatic attempt. |

For a starting policy, propose 90 seconds to settle busy boundaries, a separate
bounded save budget and 15 minutes from sealing to the first new-boot observation.
Measure and tune these values. Display the deadline before confirmation. Use monotonic
deadlines within a boot. The cross-boot window limits stale intent, it cannot prove
causality. A crash just after sealing followed by an unrelated quick reboot can still
qualify. State that explicitly in consent. A watchdog must invalidate a dead or
timed-out preparer's generation before removing the barrier. A resumed stale worker
must revalidate before any new effect. Do not reopen admission while an authorization request could still
complete. If shutdown cannot be ruled out, expose the
specific recovery check to the operator instead of expiring a correctness lock blindly.

### 4. Continue at service startup, independently of opening a TUI

In `service/host_lifecycle.py:run_host`, after loading the effective environment and
winning host ownership, inspect the active journal **before** orphan settlement and
the first desired-state reconciliation. Check
[Linux's kernel boot ID](https://docs.kernel.org/admin-guide/sysctl/kernel.html)
through `service.boot.current_boot_id()`. A service restart or TUI reconnect on the
same kernel never triggers recovery. Consume the boot transition once, persist the
per-target exclusions, then let normal daemons start. Make the common no-journal path
one cheap check. Keep the one-second heartbeat in `service/host_state.py` free of
network probes and long waits. Use a supervised, deduplicated recovery worker that
the host can reattach to or reconcile after a crash. No new boot unit or cron job.

For each target, use the following sequence.

1. Re-read the exact hold, origin, revision, generation, pinned claim, current
   workspace fingerprints and saved context. Do not signal or trust an old PID after
   boot. Check that no person recovered, dismissed, stopped or reassigned it. Respect
   hold expiry and preserve the manual recovery path. Inspect cancellation, parent
   cancellation, close and ownership using fresh bead data. `agent/bead_cancel.py`
   normally tolerates unreadable stores. For this automatic action, defer unknown
   evidence. Keep the ordinary launch checks too.
2. Check the service's actual provider and Git readiness. Back off for transient
   connectivity, for example 5, 15, 30 and then 60 seconds up to a 10-minute
   readiness budget. Offer recovery immediately on a hard refusal. Never silently
   switch model, increase autonomy or turn a gate into permission.
3. Claim one automatic attempt per operation and saved generation. Use
   `recover_hijacked_agent(action="continue", expected_hijack_id=…, expected_revision=…)`
   as in `ops/commands/_agent_persist_recover.py`. Persist the binding to the
   existing launch/admission identity at reservation time. After a crash read that
   record and adopt or reconcile it. A prior attempt with ambiguous dispatch may
   never mint a fresh launch. If a definite failure returns the hijack to `held`,
   require fresh human consent to try again.
4. Use normal typed admission, holds and capacity. Bound concurrent bootstraps, for
   example two initially. Rebuild context with the existing transcript budget and
   brief fallback. Say why the turn ended, identify unfinished commands as untrusted
   evidence, and ask the successor to verify effects before repeating them. An
   identifiable unconfirmed external action requires human review. A prompt warning
   cannot guarantee idempotence.
5. Report `Queued`, `Starting` and `Continued` separately. Confirm via
   `_recover_confirm_flow.py` and the Rust confirmation/reconciliation rules. Require
   the correct launch, process, model, lineage, workspace, goal, bead, repo inventory,
   baseline and permissions. An acknowledgement proves transfer, never task success.
   Keep pending acknowledgement under the original request. Report the successor's
   later failure separately. Never loop on it.

Use `ace/scheduler/stale_running_sweep.py` and `_stale_running_hijack.py` for
existing hold protection and repair. Specifically test the older PID retained in
`agent/hijack/custody.py:matching_active_record` against generation reuse. Coordinate
`bead_claim_checks`, `epic_liveness`, `epic_rearm`, escalation, update healing, gate
reclaim and cleanup by affected identity until ownership passes. Unrelated work
must proceed even when one provider is offline. End the operation once every row is confirmed,
explicitly skipped, or handed to manual recovery. Never leave an unresolved launch
eligible for a competing attempt. Rows needing attention keep ordinary
hijack protection and its expiry policy. Display the expiry in the recovery panel.

## Implementation boundaries and release evidence

Put shared decisions, state transitions, typed reason codes and compare-and-swap
contracts in a small `sase_core` domain, with PyO3 bindings and wire tests. Reuse
`agent_hijack` for the per-turn state machine. Advance `sase-core-revision.txt`
before relying on new bindings. Python supplies inventory, durable effects, OS and
service integration. CLI and Textual render one versioned result. Extend the
existing operations and recovery surfaces without adding a second scheduler, a
parallel prompt store or a generic privileged executor.

Start with preview and a simulated power adapter. Measure blocker frequency by
reason, time to save and time from service start to confirmed continuation. Keep
only aggregate timings and counts. Add a real power adapter last. Use these release tests to decide whether the feature is ready.

- Extend `tests/fakey/test_agent_hijack_canary.py` with two concurrent sessions, a
  staged file, untracked bytes, a linked checkout, a pending gate and a covered epic waiter.
  Change the injected boot ID, run host startup twice and verify the same workspace,
  byte-for-byte work, inherited obligations, one successor per eligible turn, no
  command replay, and correct waiter behavior. Repeat without changing the ID and
  expect zero automatic successors.
- Race confirmation with a new launch, a gate answer, a finalizer, a manual hijack,
  a canceled parent bead, PID reuse and two controllers. Inject missing index rows,
  surviving children, stale claims, failed fsync, absent pack and corrupt journal.
  Assert zero power calls for every precondition failure and no stolen hold.
- Kill the **simulated coordinator** at each durable transition, particularly after
  one stop, after sealing, after dispatch but before reply, and after child spawn
  before acknowledgement. Verify adoption or attention, no duplicate launch, no
  second power request, and an operator exit for every barrier.
- Exercise denied polkit, a late inhibitor, SSH disconnect, missing linger, lost
  credentials, same-boot host restart, slow network, second reboot and a stale
  snapshot. Check CLI JSON and TUI states against the same fixtures, including
  small terminals, keyboard focus, color disabled and changing inventory.
- Keep the real adapter unreachable from automated tests. Before enabling it, run
  a separately authorized disposable Linux VM exercise with actual systemd, a fake
  provider and no interactive login after boot. Verify recovery before opening the
  TUI. No live reboot was attempted for this research.

## Recommended solution

Build **Reboot this machine** as a local, preview-first operation backed by
SASE's existing verified stop and same-workspace Continue. Have the human session
request power once and the service host reconcile only the turns that operation
actually saved. Make a successful return easy to recognize and a partial one easy
to repair. Ship the Linux path when the no-login VM test passes and preview data
shows ordinary workloads are covered. If live waiters dominate the blockers, solve
their durable admission first. Keep prompt replay out of automatic recovery.
