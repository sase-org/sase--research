# Canceling a task should stop its agents

Research for bead `sase-249`. Independent report from researcher `grk`. The recommendation is to build the feature, narrowed to the cancel checkbox, on the dispatch tick that already owns this loop.

Bryan already has the gesture. He marks an Obsidian task `[-]`. That lane is `cancelled`. Today, if an agent has started, the checkbox sticks, the status chip disappears, and the agent keeps working. The bead stays open. This report says that combination is the bug, and that the fix is a stop order on the owning machine: kill the workers with the existing user-kill path, then close the bead `canceled`, then show Dropped.

## Verdict

Build it in `sase-bob`'s harvest. Do not build a new kill primitive, a new Obsidian control, or a plugin change.

The reliable shape is one idempotent stop machine on the dispatch tick:

1. See lane `cancelled` on this generation's task, read with `bob agents requests --task`.
2. Latch that fact on the ledger before signalling anyone.
3. Stop every worker that can still take a turn, through the same user-kill path as Agents-tab `x` and `sase agent kill`.
4. When no worker can start again, close the bead tree `canceled`, leaves first.
5. Move the card to Dropped with reason `task canceled`. No failure toast.

A task marked done (`[x]`, lane `done`) keeps today's rule: a live run finishes. Cancel and done are different sentences.

```mermaid
---
title: "What should closing the task do?"
accTitle: "How a closed Bob task treats its agent"
accDescr: "Before launch, done and cancelled both drop the request. After launch, only a cancelled lane stops workers and closes the bead. An unknown read waits."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 14
    wrappingWidth: 220
---
flowchart TD
  Q1{{"`**Has it launched?**`"}}
  Q2{{"`**Which lane?**`"}}
  Q3{{"`**Can a turn start?**`"}}
  EARLY["`**Drop now**<br/>Close bead canceled`"]
  FINISH["`**Leave it running**<br/>Done still finishes`"]
  STOP["`**User-kill workers**<br/>Same path as x`"]
  WAIT["`**Ask again next tick**<br/>Unknown does not latch`"]
  CLOSE["`**Close bead tree**<br/>Resolution canceled`"]
  DROP["`**Dropped**<br/>task canceled`"]
  Q1 -->|No| EARLY
  Q1 -->|Yes| Q2
  Q2 -->|done| FINISH
  Q2 -->|unknown| WAIT
  Q2 -->|cancelled| Q3
  Q3 -->|Yes| STOP
  Q3 -->|No| CLOSE
  STOP -->|uncertain, keep latch| WAIT
  CLOSE ==> DROP
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class Q1,Q2,Q3 decision
  class STOP,CLOSE focus
  class EARLY,FINISH,WAIT,DROP outcome
```

**How a closed task treats its agent.** Before launch, done and cancelled both drop the request and close the bead. After launch, only `cancelled` stops workers. Arrows into a box mean any one inbound path is enough. The heavy arrow is the success the card shows.

## What is wrong today

The dispatch contract already states the gap. `docs/dispatch.md` in sase-bob:

| What harvest sees | What it does |
| --- | --- |
| The Bob task closed before launch | Dropped, reason `task closed`. The launch gate is cancelled. The next gate stage closes the bead `canceled`. |
| The Bob task closed mid-run | Left to finish. The ledger stays as it was. |

`harvest.py` says the same thing in its module note: "Closed mid-run is left to finish." `_closed_before_launch` returns false once the request is `launched`, acknowledged, or has a live or finished agent. The test that pins the gap is `test_a_closed_task_mid_run_is_left_to_finish`.

Two further rules make cancel feel like a lie:

- A closed task line (`[x]` or `[-]`) shows no agent chip (`docs/agents.md` in bob-cli). The moment Bryan cancels, Obsidian stops telling him the agent is alive.
- Card Drop of a live worker "runs to completion and is never killed" (`reactions.py`). That is a different gesture, and this change should leave it alone.

Pre-launch cancel already does the bead half. `LaunchDesk._follow_through` closes a dropped request's bead with resolution `canceled`. A `done` close of a Bob bead requires a return (`close_requires_return`); a `canceled` close is exempt (`docs/reference/work-units/beads.md`). The missing half is the live worker, and every turn that worker can still cause.

`decisions:live-bead-not-snapshot` does not fill this gap. A running agent must read a bead change, including a cancel, before it can finish. A change that arrives after finishing starts still lands. The decision rejected restarting the agent on every edit, because that throws away good work. Cancel is not an edit. It is Bryan taking the task out of the open set. The stop should be user-kill, which that decision does not describe, and the read-before-finish rule should stay for notes and title changes.

## Is this a good idea?

Yes. The checkbox is the control he already trusts. Leaving the agent running after `[-]` spends tokens, can still commit, and can still raise a question gate titled as if the work were wanted. The chip hiding makes that worse, because the task looks idle.

The idea gets bad if "kill" is implemented as a new signal, as a hijack, or as "close the bead and hope the model notices."

| Approach | Why it loses |
| --- | --- |
| Close the bead and let the live-bead reminder stop the model | The turn that has started finishing still commits. A successor can attach to a bead that was already closed when the launch was submitted (`sase_beads` memory: `CLOSED-BEAD LAUNCH`). Slow, and it does not match "kill". |
| Hijack the session | Hijack keeps the workspace and asks Bryan to continue, start over, or dismiss (`glossary:agent-hijack`). He already answered. |
| SIGTERM from sase-bob, without the user-kill marker | Epic rearm, strand recovery, and the bead-change recovery turn all look for `has_user_kill_intent`. A raw signal is how a canceled agent comes back. |
| An Obsidian plugin or the Mac app calls kill | The machine that owns the request is the only writer (`decisions:machine-owns-agent-request`). Mac Capture does not own agent processes (`decisions:mac-capture-is-a-thin-client`). |
| Treat `[x]` and `[-]` as the same stop | Done means the result is wanted. Cancel means it is not. |

User-kill is already the product's definition of stop. `request_user_kill` records intent, sends SIGTERM, and a durable `sase agent persist-cleanup` proc escalates to SIGKILL and verifies the process set is gone. Agents-tab `x` hides the row at once and uses that proc. Epic rearm, escalation recovery, and bead-change recovery already refuse to continue when the marker is present (`bead_change_recovery.py` raises rather than commit half-done edits). Reusing that path is what makes the feature reliable. Inventing a softer one is what makes it drift.

## Adjustments to the request

These are changes to the wording in the Bob task. Each one is deliberate.

1. **Only lane `cancelled` kills a live run.** Lane `done` stays "left to finish." The task says "canceling." The code today folds both into `CLOSED_LANES`. The new branch must not.
2. **Card Drop stays "never killed" in this change.** Drop after review discards a finished card. Drop during a run is a real hole, and it should later call this same stop. Mixing it in now blurs two gestures Bryan can already tell apart.
3. **Reopening the task does not start the agent again.** Intake hands an anchored line to the current generation when that generation exists (`ledger.store.reserve`). A dropped generation stays current, so the tag does not mint a new run. The chip on the reopened line can show `⊘ dropped`. Redo, which he asks for, is how a new generation starts. Project reopen restores untouched rows (`decisions:project-cancel-takes-its-work`); those rows come back open and still do not auto-launch.
4. **No new agent-note state, and no plugin edit, in this change.** A `stopping` chip would be a bob-cli contract break and a bob-plugins change, for a window of one tick on a line whose chip is already hidden by the closed-line rule. The checkbox is the feedback. The card says Dropped when the stop is real.
5. **A canceled epic caused by this stop is Dropped, not Failed.** Harvest currently maps a canceled or superseded child epic to `Failed · epic canceled` and can notify. Bryan's own cancel must not arrive as a red failure.
6. **A commit that already left the process may remain.** Say so on the card as `landed after cancel`, still Dropped, still quiet. Do not auto-revert. Do not show Review.
7. **A missing task is not a cancel.** `task_not_found`, a moved task, or an unreadable vault writes nothing and kills nothing. Nightly `bob task archive` runs after the day's ticks, so a cancel sitting in the project note is seen before archive. If a locator disappears in the same tick, fail closed.
8. **The vault is not edited.** No checkbox rewrite, no Cancel Log line from the bridge. Bryan's gesture already wrote the log (`decisions:task-log-entries-are-stamped-at-write` covers Cancel Log entries). The bridge only updates the agent note through `bob agents update`.

Pre-launch behavior stays, with one honesty tweak worth doing in the same change: a drop caused by lane `cancelled` uses reason `task canceled`, and a drop caused by lane `done` uses reason `task done`. Both still close the unlaunched bead `canceled`. The bead never ran. The card should use his word.

## Recommended design

### Who acts

The dispatch tick on the machine that owns the request. The routine already runs every 60 seconds (`bob_dispatch.interval` in sase-bob's default config), on the owner selected by `sase @<machine>` or `agents.writer`. That is the same clock as claim, launch, and harvest. A checkbox Bryan sets in Obsidian reaches that machine through vault git sync, then the next tick. This will not be instant. It will be the same "about a minute, plus sync" he already lives with for `#agent`. A new file watcher, or a kill button in the plugin, would be a second authority. Skip it until this tick feels slow.

Manual binds are unpinned (`decisions:machine-owns-agent-request`). The tick already refreshes `origin: bind` notes on the host where it runs. The same lane check belongs on that refresh: if the bound task's lane is `cancelled`, user-kill that note's agent and close its Bob bead when it has one.

### The latch

Add one nullable ledger column, `stop_requested_at`, set on the request before any signal. Harvest's first branch for a non-terminal generation is: if the lane is `cancelled`, or the column is already set, run the stop machine and return. Do not fall through into `_map_note`. Falling through is how a tick would paint `running` again and refresh `observed_at` while the kill is in flight.

The column matters because the task can be archived or briefly unreadable after the first sighting. Once latched, later ticks finish the stop without needing the checkbox to still be visible. Clear the work by reaching `dropped`, not by clearing the column on a hiccup.

Unknown lane, `BobCommandError` other than a definite `cancelled` read, and an unavailable agent lookup do not latch and do not kill. That matches harvest's existing rule: an unreadable lookup writes nothing.

### Who the workers are

"The corresponding agents" means every process that can still spend a turn on this generation. One bead id is not enough. A research swarm's planner owns the bead while researchers, the lead, and the linker are other names. A plan's child epic has phase agents and `<epic-id>.land`. Harvest's issue tree currently omits assignees on purpose. The stop needs those names, and it still must not copy task titles into the ledger.

Enumerate, and kill only names this list produced:

- The generation's own worker: the bead id for a direct run, the research owner (`research.<slug>.plan` or `.final`) for a swarm.
- That worker's `agent_clan_members` from `agent_meta.json`, when the list is present.
- For a research clan, `lookup_clan`: lead, linker, planner, and researchers.
- For a child epic, each open descendant's assignee, read from the bead store, plus `<epic-id>.land` while that bead is open. Extend the structural issue read with assignee only. Assignees are agent names.

Do not kill by name prefix. Do not kill a second live agent merely because `live_count > 1` tripped. Do not kill agents of sibling tasks. Project cancel is already covered: `decisions:project-cancel-takes-its-work` writes `[-]` on each open resident task, and each of those tasks hits this same branch.

A name whose lookup is unavailable blocks the close. Retry next tick. Closing the bead while a worker might be alive is the failure this design exists to avoid.

### How a worker is stopped

Local name: `kill_located_agent` / `sase agent kill`, reason `task canceled`. That writes `.sase_user_kill_pending` before the signal.

Remote name, when host completion says the worker is on another machine: `sase machine agent stop`, one stable operation key stored on the request. Remote stop waits for a settled receipt and reuses the key when the response is lost (`docs/reference/integrations/remote-dispatch.md`). An uncertain receipt is not a success. Do not invent a second key next tick.

Pending launch gates and pending question or plan gates for this generation are cancelled through the existing gate cancel. An executing gate decision is left alone: user-kill already reports `gate_protected` and does not signal that pid. The follow-up must not start. Implementation has to confirm the user-kill marker on the session is enough to refuse that follow-up. If a probe shows the follow-up still launches, fix that in sase in the same change. Do not paper over it in the bridge by ignoring the gate.

The stop is finished only when no enumerated name is live, no pending monitor or gate follow-up remains, and grants for this generation are revoked. "The PID is gone" is not enough. A queued successor, a monitor, or epic rearm is still a turn. User-kill's marker is what those paths already honor. Record the marker even when the process has already exited, so a later rearm sees it.

Then close beads, leaves first, resolution `canceled`, reason `task canceled`. Phase beads, then the land bead, then the epic, then the sponsor. `close_in_store` already uses `canceled`. A parent close with an open child fails and must be retried, which is what "closing never cascades" requires. Do not `--force` a `done` sweep. Do not record a `done` return. The bridge does not launch anyone to write one.

After the tree is closed, transition the request to `dropped` with reason `task canceled` and write the note. `LaunchDesk._follow_through` will also try to close a dropped bead; an already-closed sponsor is a no-op. Set `bead_settled` only after the close succeeds.

If `done.json` shows commits for a turn that was already inside host completion when the signal landed, the note reason is `landed after cancel`. State stays `dropped`. No Review row, no `_notify_failed_card`. The commits stay in the repo. The workspace kill already deletes workflow artifacts and releases the claim, which is what `x` does. A push cut off by the six-second SIGKILL grace is the same residual as pressing `x`. Matching `x` is the right behavior. A special "gentle kill" for this one checkbox would be a second stop policy.

### What he sees

He sets `[-]`. The line stays canceled. The chip stays hidden, which is the closed-line rule and is acceptable once the agent actually dies on the next tick.

When he opens the agent card later, one line:

- `⊘ Dropped · task canceled` when nothing landed after the latch.
- `⊘ Dropped · landed after cancel` when a commit got out, with the commit count harvest already knows how to record.

The Agents tab row disappears the way a killed row already does. The desktop running count drops because harvest leaves the Running queue. `]a` does not gain a stop: Dropped is not `needs_you`, `failed`, or `review` (`decisions:agent-walk-counts-waiting-tasks`). No 🚨 notification. His cancel is not an incident.

If he reopens the checkbox, the task is open again and the chip can show dropped. Nothing launches until he asks, by redo or a fresh tag that supersedes the generation.

### Where the code lives

| Piece | Home |
| --- | --- |
| Lane check, latch, enumeration, order of close, card reasons | `sase-bob` harvest, plus the manual-bind refresh |
| Ledger column `stop_requested_at` | sase-bob ledger schema, next to the other request columns |
| The signal, the marker, recovery suppression | existing sase user-kill. Call it. Do not reimplement it. |
| Assignee on the structural issue tree | sase-bob's bead read, assignee only |
| Remote stop | existing `sase machine agent stop` |
| bob-cli, bob-plugins, the vault | unchanged |

`decisions:rust-core-required` does not pull this policy into sase-core. The kill primitive is already shared. The sentence "a canceled Bob task stops its workers" is Bob dispatch policy. The planner should write that as a new decision rather than editing `decisions:live-bead-not-snapshot`, which remains the rule for edits.

### Tests that define done

Replace the meaning of `test_a_closed_task_mid_run_is_left_to_finish`. Split it:

- Lane `cancelled` while launched and live: user-kill is requested once, the latch is set, the note is not rewritten to a fresh Running, and a failure notification is not posted.
- The next tick, with the worker confirmed dead: descendant beads close `canceled`, the sponsor closes `canceled`, the ledger is `dropped`, the note reason is `task canceled`.
- Lane `done` while launched and live: still left to finish. No kill, no close.
- Lookup unavailable, or lane unreadable: no latch, no kill, note unchanged.
- `task_not_found`: no kill.
- Kill or remote receipt uncertain: bead stays open, the same remote operation key is reused, the request is not `dropped`.
- A research clan: every member returned by `lookup_clan` is in the kill set, not only the planner.
- A child epic: phase assignees and `<epic>.land` are killed, closed `canceled` from the leaves up, and the card is Dropped rather than `Failed · epic canceled`.
- A pending gate is cancelled. An executing gate decision is not signalled.
- A user-kill marker is present so rearm and bead-change recovery do not start another turn.
- Reopening the task does not `reserve` a new generation.
- Pre-launch `cancelled` still drops, with reason `task canceled`. Pre-launch `done` still drops, with reason `task done`.

### How Bryan checks

Cancel a running `#agent` task with `[-]`. Within one dispatch tick after that note has synced to the owning machine, `sase agent list` no longer shows those workers, the bead is closed `canceled`, and the agent card reads Dropped · task canceled. Marking a different running task `[x]` still lets that agent finish.

## Decisions this follows

- `decisions:live-bead-not-snapshot` — edits are read before finish. This stop is a separate gesture and should become its own decision.
- `decisions:single-turn-agents`, `decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion` — a turn is one provider run and commits through finalizers. User-kill is the existing way a human ends that from outside. A turn already inside completion may still commit.
- `decisions:machine-owns-agent-request` — only the owning machine runs the stop. Manual binds are handled where they are refreshed.
- `decisions:servers-queue-note-writes` — this does not add a server write to the task line. The checkbox is Bryan's, and it syncs with the vault.
- `decisions:project-cancel-takes-its-work` — a project cancel becomes this feature one resident task at a time.
- `decisions:agent-walk-counts-waiting-tasks` — Dropped does not light `a`.
- `decisions:mac-capture-is-a-thin-client` — the Mac app does not gain a kill button.
- `decisions:rust-core-required` — policy stays in sase-bob; the signal stays the one sase already has.

## Recommendation

Ship the stop machine above. Bryan's `[-]` becomes a real stop: the owning dispatch tick latches it, user-kills every worker that can still take a turn, closes the bead tree `canceled`, and shows a quiet Dropped card. Done still finishes. Reopen does not relaunch. Nothing in the vault, the plugin, or the kill primitive needs a new shape.
