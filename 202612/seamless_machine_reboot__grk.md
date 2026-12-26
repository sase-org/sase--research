# Seamless machine reboot from the SASE TUI and CLI

**Question.** What is the right way to reboot a machine from sase, so running work is stopped cleanly and the safe part of it is running again after the boot?

**Answer.** Build a local reboot ritual that previews, confirms the hostname, and drains. Do not kill agents through `sase agent kill`, and do not bring them back with `sase agent restart`. Epic waiters already resume through `epic_rearm` when a reboot kills them without a user-kill marker. Pre-model agents can be relaunched once from the stored prompt. A turn that is already finishing should be allowed to commit. A turn inside the model should be released and reported, not started over.

The one-line requirement is the right instinct and the wrong mechanism. Implemented as "kill every agent, reboot, restart every agent," it would disable the recovery sase already has.

## What this task is

Bob task `sase.md#^reboots` (bead `sase-252`) asks for seamless reboots from the TUI and the command line, with one requirement: properly kill agents that are running, then restart them when the machine finishes rebooting.

"The machine" means the operating system, not the TUI process. The existing `Q` menu already quits or restarts the TUI and can restart the service host, and it promises that durable procs, monitors, and service procs keep running (`docs/reference/tui/global-controls.md`). An OS reboot breaks that promise. It should not be a fourth item on that menu.

This report is a design recommendation for the planner. It does not implement the command.

## What already survives a reboot

sase already treats an unexpected reboot as a recovery problem. The pieces do not compose into a front door, and they disagree about what "restart" means.

| Work | What a reboot does today | Source |
| --- | --- | --- |
| Epic phase and land waiters | Killed with the old boot. `epic_rearm` relaunches them once per epic per boot with `sase bead work <epic> --yes-to-all`, under their original names. A user kill, a stop, a same-boot death, a closed epic, or a remote record is not relaunched. | `src/sase/scripts/sase_chop_epic_rearm.py`, `docs/reference/automation/scheduler-default-routines.md` |
| Update-skew failures | `agent_auto_restart` relaunches a row that died before the model turn, once per lineage. Kills, cancels, and anything after the model starts are declined on purpose. | `docs/reference/agent-auto-restart.md` |
| Named restart | `sase agent restart` stops the agent, deletes the previous run's artifacts, keeps the transcript, and relaunches the stored prompt from the beginning. | `docs/reference/cli/agent.md` |
| Hijack | Stops a local turn and keeps the workspace. A turn that is already finalizing is latched until the finalizer commits. Continue is a separate, human-chosen successor. | `docs/reference/agents/agent-sessions.md` |
| SIGTERM | The runner releases its workspace claim. A hijack marker, a staged handoff, a transferred monitor claim, or a stop-hold keeps the claim. The signal handler does not commit. | `src/sase/axe/run_agent_runner_signals.py` |
| User kill | `sase agent kill` writes a user-kill intent marker, then signals. `epic_rearm` treats that marker as intent and will not relaunch the waiter. | `src/sase/agent/running.py`, `src/sase/agent/_user_kill_intent.py`, `src/sase/scripts/_epic_rearm_scan.py` |
| Monitors | A saved outcome stands. An exact `sleep` whose deadline has passed can complete. Anything else becomes `lost`, with one notice and no follow-up. | `docs/reference/automation/monitor-operations.md` |
| Tool runs | A reboot settles the run as `lost`. It is never rerun, and no success is invented. | `docs/reference/automation/tools.md` |
| Service host | The user unit is `WantedBy=default.target` with `Restart=on-failure`. It returns on boot when the unit is enabled and user linger is on. Linger off means the host stops at logout and does not return until the next login. A login-session SSH agent also dies across the reboot. | `src/sase/service/platform_units.py`, `docs/reference/agents/service-host.md` |

Two facts decide the design.

First, `epic_rearm` only relaunches a waiter whose recorded boot id differs from the new boot and who has no user-kill marker. Signalling that waiter through `sase agent kill` before the reboot writes the marker, and the waiter stays dead. Signalling it and letting `epic_rearm` observe the death on the same boot classifies a same-boot crash, which is also never relaunched.

Second, a SASE agent is one provider turn (`decisions:single-turn-agents`). Continuation is a new process after host completion (`decisions:handoffs-end-through-host-completion`, `decisions:host-owned-completion`). There is no suspend of an in-flight model call. "Restart the agent" cannot mean "resume the same turn."

## Critique

The feature is worth building. Bryan reboots athena and apollo on purpose, and today the safe path is to reboot from outside sase and hope `epic_rearm` notices. There is no preview, no permission check, no drain for a turn that is about to commit, and no single "the machine is back" story. A raw `systemctl reboot` can also SIGKILL a runner before it records an outcome, because the service unit uses `KillMode=mixed`.

The requirement as written would make that worse.

- **Kill-then-restart fights the recovery that already works.** `sase agent kill` is how a person stops an agent. User intent wins: auto-restart declines kills, and `epic_rearm` skips them. A reboot command that loops `sase agent kill` and then `sase agent restart` would cancel the epic resume path and wipe in-progress artifacts.
- **Restarting from the stored prompt duplicates work.** `sase agent restart` is the right tool when a person wants a clean run of the original prompt. It is the wrong tool for a turn that already edited files or committed part of a task. The transcript survives the wipe; the model's place in the task does not.
- **Mid-turn auto-continue is an unattended paid action.** Hijack Continue launches a successor in the held workspace. Doing that for every interrupted agent after boot spends model budget and can repeat side effects the lost turn already performed. Auto-restart already refuses this class, and tool runs already refuse a rerun after reboot. The reboot path should follow those decisions.
- **The `Q` menu is the wrong home.** People use it to leave the TUI without stopping the fleet. Putting an OS reboot beside "restart the TUI" makes a familiar key dangerous.
- **A remote reboot is a different product.** `sase machine agent stop` is a journaled operation on the owning host. Rebooting apollo from athena's TUI needs that same shape: the target classifies its own agents, the viewer only confirms. v1 that reboots whichever machine the TUI happens to be on, while a remote row is selected, will reboot the wrong computer.

I would not build a new agent supervisor that snapshots process memory. No provider sase uses offers a real suspend, and `decisions:single-turn-agents` stays closed until one exists.

## Requirement adjustments

These replace the single checkbox. They are changes to the request, not elaborations of it.

1. **Replace "kill, then restart every agent" with a classification.** Resume epic waiters by leaving them for `epic_rearm`. Relaunch a pre-model agent once from its stored prompt. Let a finishing turn commit. Release a mid-model turn and report it. Do not relaunch it.
2. **Do not write user-kill intent.** A reboot stop is a new termination mode. It may SIGTERM. It must not call `kill_named_agent`.
3. **Do not signal epic waiters before the reboot.** Let the reboot take them, so their death stays attached to the old boot id. `epic_rearm` then does the restart the requirement wants, without a new waiter launcher.
4. **Do not rerun monitors or tool runs.** Keep today's rule: a known outcome stands, an exact finished sleep may complete, and everything else is `lost` with a notice.
5. **v1 is the local Linux machine.** macOS and enrolled remote machines are follow-ups. The Mac's agent starts at login, and the lid is often closed, so unattended resume is not the same product.
6. **Preview is the default.** Applying the reboot requires the machine name. An agent, a monitor, and any other `SASE_AGENT` / `SASE_AGENT_NAME` / `SASE_MONITOR_ID` process cannot apply it.
7. **Permission is checked before anything is signalled.** If logind `CanReboot` is not `yes`, sase stops with the exact command and changes nothing.
8. **One notice after boot, not one per agent.** `epic_rearm` already posts its own notices. The reboot notice names only what the person still has to look at.

Gates, questions, and plan approvals stay on disk. The reboot must not cancel them.

## Recommended solution

### The contract

A shared reducer owns the classification, in `sase-core`, with a Python facade in the same style as `epic_rearm_evaluate` (`decisions:rust-core-required`). The TUI and the CLI both display that plan and neither re-decides it. Suggested actions:

| Action | Who | What v1 does |
| --- | --- | --- |
| `leave_for_rearm` | Pending epic phase or land waiter | Do not signal. Do not write user-kill. `epic_rearm` relaunches after the boot id changes. |
| `relaunch_once` | Dead or still-starting row whose model turn never began, and which is not an epic waiter | After boot, one relaunch of the stored prompt, through a reboot journal. This does not spend the auto-restart lineage. |
| `wait_for_commit` | Turn in `provider_done`, `finalizing`, `handoff`, or finalizer `declaring` / `executing` | Wait inside the drain budget, the way a hijack latch waits. If it finishes, nothing is resumed. |
| `release_and_notice` | Turn inside the model when the budget expires | SIGTERM without user-kill, so the claim releases. Record the workspace. Do not relaunch. |
| `leave_durable` | Gate, question, or plan bundle | Leave the bundle. It is waiting for a person either way. |
| `do_not_rerun` | Monitor or tool run | Give a short settle window so a finished command can record its outcome. Never start it again. |

```mermaid
---
title: "What should a reboot do with each agent?"
accTitle: "Reboot agent classification"
accDescr: "A reboot leaves epic waiters for re-arm, relaunches only pre-model work, lets a finishing turn commit, and reports a mid-turn agent instead of restarting it."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 8
    wrappingWidth: 180
---
flowchart TD
  Q1{{"`**Model started?**`"}}
  Q2{{"`**Epic waiter?**`"}}
  Q3{{"`**Turn can finish?**`"}}
  WAIT["`**Leave it**<br/>re-arm resumes`"]
  EARLY["`**Relaunch once**<br/>stored prompt`"]
  DONE["`**Let it commit**<br/>turn ends`"]
  NOTICE["`**Notice only**<br/>no relaunch`"]
  Q1 -->|No| Q2
  Q2 -->|Yes| WAIT
  Q2 -->|No| EARLY
  Q1 -->|Yes| Q3
  Q3 -->|Yes| DONE
  Q3 -->|No| NOTICE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class Q1,Q2,Q3 decision
  class WAIT,EARLY,DONE outcome
  class NOTICE risk
```

A reboot resumes epic waiters through re-arm and relaunches only work that never reached the model. A turn that can still commit is allowed to finish. A turn inside the model is reported once and is not started over.

Rendered with mermaid-cli 12.0.0 at 762×538 px, fit 85.6%.

### The order

Nothing is signalled until reboot permission and the hostname check have passed. The order is the reliability property:

1. The person confirms the hostname of this machine.
2. sase asks logind `CanReboot`. Anything other than `yes` prints the command and exits. The drain has not started.
3. sase writes and fsyncs a reboot journal: boot id, classification, drain deadline. Then it arms a host-scoped admission hold so new launches park.
4. sase drains. Epic waiters are left untouched. Finishing turns get the rest of the budget. Mid-model turns are SIGTERM'd without user-kill only when the budget expires. Monitors get a few seconds to record a known outcome.
5. sase releases the hold, `sync`s, and runs `systemctl reboot`.
6. The new boot's service host starts. A once-per-boot chop reads the journal, submits the `relaunch_once` rows (a small cap per pass, as `epic_rearm` caps submissions), and posts one notice.
7. `epic_rearm` relaunches waiters on its own schedule. The reboot chop does not also launch them.

The hold has to be released before `systemctl reboot`. A hold whose armer is `cli:<machine>:<pid>` is pruned when that pid is gone, but pids are reused across boots. A journal keyed by boot id is the backstop: the new boot ignores a hold or a journal whose boot id is the current one only after the chop has consumed it, and it never treats an old pid as still arming. `sase agent hold run` is the right shape for the drain itself, because it releases on interruption, as long as the reboot command releases explicitly before the reboot call (`docs/reference/agents/agent-holds.md`).

Default drain budget: 90 seconds. The TUI can end the wait early. It cannot start the reboot before step 2.

### Command line

One command, not a group. Bare invocation previews and writes nothing, in the same spirit as `sase service init`. Applying is explicit.

```text
sase reboot
sase reboot --yes --machine athena
sase reboot --yes --machine athena --wait 90s
```

| Option | Short | Behavior |
| --- | --- | --- |
| `--yes` | `-y` | Apply. Refuses without `--machine`. |
| `--machine NAME` | `-M` | Must match this machine's configured name. Required to apply. |
| `--wait DURATION` | `-w` | Drain budget. Default `90s`. |
| `--json` | `-j` | One envelope. Preview and apply both use it. |
| `--help` | `-h` | State that the bare command changes nothing. |

Help lists options alphabetically and gives every long option a short alias (`cli_rules`). Exit 0 is a preview, or an apply that handed the machine to reboot. Exit 2 is a refusal: wrong host, agent environment, `CanReboot` not `yes`, linger unknown is a warning rather than a refusal. Exit 1 is a drain that started and then could not reboot; the journal says so, and the command releases the hold.

Color is part of the preview. Three groups, using the status colors the Agents tab already uses:

- **Will resume** — epic waiters, the service host, pre-model relaunches.
- **Will finish or be reported** — turns inside the drain, mid-model turns that will become a notice.
- **Left as they are** — gates, questions, monitors, tool runs.

The preview also prints the linger line sase already knows how to compute (`loginctl show-user … -p Linger`) and the service-host SSH warning when the only Git credential is the login-session agent. A reboot that brings agents back and then fails every push is not seamless. The preview says that before the person confirms.

There is no `--continue` in v1. A person who wants a successor uses the existing hijack recovery on the named workspace.

### TUI

Discovery is the command palette action **Reboot this machine…**, and the same action on the local row of Admin Center **Machines**. No new default key. A key that only opens this modal can be added later in `src/sase/default_config.yml`; a key that reboots must not.

The modal is a card, not a toast.

- Title is `Reboot athena`, using the configured machine name. The first line says this reboots the computer and that the TUI will exit.
- The three groups above are the body, each row named, with a one-line reason taken from the reducer.
- Linger and SSH are a footer of facts, green when resume can proceed unattended, amber when it cannot.
- Focus starts on **Cancel**. Esc cancels. The apply control stays disabled until a field matches the hostname. There is no countdown that fires by itself.
- Confirming replaces the card with the drain. Each `wait_for_commit` row ticks to done or to released. **Abort** is available until `systemctl reboot` and must release the hold and mark the journal aborted. **Reboot now** skips the remaining budget and goes to the release step.
- Remote rows do not offer the action. The detail card says reboot-from-here is local only. Selecting apollo must not reboot athena.

The palette and the Machines card call the same modal. The `Q` menu stays a TUI menu.

After the next boot, one notification, sender `machine.reboot`, title `athena is back`. The body counts epic waiters handed to re-arm, names pre-model relaunches, and lists mid-model workspaces that were released. It does not repeat each `epic_rearm` notice. The jump target is the first released workspace, or the Machines tab when there is nothing to look at.

### What v1 deliberately omits

- Remote `sase machine reboot ALIAS`. Follow-up: a journaled fleet operation whose plan is computed on the target.
- macOS. Follow-up: drain, then the platform restart, with resume when the LaunchAgent loads at login. Do not pretend that is unattended.
- Automatic hijack Continue.
- A permanent config switch or a feature flag. The command is opt-in, and it should land only when preview, refusal, journal, and the after-boot notice exist together. A beta flag is appropriate only if an epic would otherwise expose a phase that can reboot before the notice exists (`sase_flags`). Remove that flag by making the finished path unconditional.
- Restoring the TUI's cursor, scroll, or open modal. Admin Center already persists a few machine-local resume targets. The TUI process is gone; the person opens it.

### Tests that lock the contract

- Reducer: each action in the table, including "epic waiter plus user-kill stays skipped" and "same-boot death is not `leave_for_rearm`."
- An intentional reboot journal does not create a user-kill marker, and a previous-boot waiter is still re-armed.
- `sase agent kill` behavior is unchanged.
- Agent and monitor environments exit 2 with nothing written.
- Hostname mismatch exits 2 with nothing written.
- `CanReboot` other than `yes` exits 2 before the hold exists.
- Abort releases the hold and marks the journal aborted.
- The after-boot chop consumes a journal once and will not relaunch a mid-model row.
- Bare `sase reboot` writes no journal, no hold, and no marker.

### Docs and decisions the implementation should touch

Reference page for `sase reboot`, a short guide, the Machines tab, and the CLI tree. The planner should cite `decisions:single-turn-agents`, `decisions:handoffs-end-through-host-completion`, `decisions:host-owned-completion`, `decisions:canceled-bead-stops-agents`, and `decisions:rust-core-required`. A new decision is warranted if this policy is accepted: an intentional reboot is a drain that preserves `epic_rearm`, not a user kill and not a stored-prompt restart. The condition that reopens it is a provider suspend that keeps the workspace claim and the model call.

## Verdict

Build the local Linux ritual above. It is the seamless version of a reboot: the person sees who will come back, in-flight commits get a bounded chance to land, epic work returns through the path that already exists, and everything that would be unsafe to repeat is named once when the machine is back.

Do not build kill-and-`sase agent restart`. That is a worse reboot than the one Bryan can already do with `systemctl`.
