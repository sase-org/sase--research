# Canceling a Bob task should stop its agents

Lead report for `sase-249` · 2026-12-23 · merges the `cdx`, `cld`, `grk` and `gem` reports with new checks

## Verdict

**Build it, as one rule in SASE that Bob feeds:**

> When a person cancels a bead, every agent launched for that bead stops, and nothing new starts for it.

Your chain (task → bead → agents) is the right one. The bridge between Bob and SASE should only turn a canceled task into a canceled bead. SASE should do the stopping, so canceling a bead from the terminal or the Agents app works the same way.

Three things decide whether this is reliable:

1. **SASE can't find a bead's agents today.** This research swarm has 8 agents, and only the planner records `sase-249`. Stopping "the bead's agent" would have ended one waiting agent and left the rest working.
2. **A canceled checkbox isn't always a decision.** The status keys pass through `[-]` on the way to other states.
3. **Stopping isn't enough.** Monitors, handoffs and automatic restarts can start the next turn seconds later.

Expect it to matter rarely. `cld` checked all 65 Bob requests so far and found no confirmed cancel during a run, though 20 could not be looked up. The reason to build it is the cost of each miss: up to 8 agents spending tokens and committing work you rejected. Keep the build small to match.

## What you would see

*These are mockups.*

**When you cancel in Obsidian,** the Task Card's cancel step gains one line. That step already asks for Enter or Esc, so it needs no new dialog.

```text
Cancel task
  Also stops 🤖 sase-249 · running 12m

  Reason (optional)
                        ↵ Cancel task    esc Keep open
```

**While agents are stopping,** the canceled line shows `◌ stopping`. Closed lines show no chip today, which is why a canceled task looks settled while its agents run on. The chip appears as soon as you cancel and goes away when the stop is confirmed. If it stays, something is stuck.

**When it is finished,** the Agent Card reads `⊘ Dropped · task canceled`. If a commit landed first, it reads `⊘ Dropped · 1 commit landed`.

**In a terminal:**

```text
$ sase bead close sase-249 -R canceled -r "Not needed"
✓ Closed   sase-249 — Canceling an Obsidian task…
  Stopped 7 agents. sase-249--code was already finishing, so it was left to finish.
```

**You get a notification only if something needs you:** an agent that would not stop, or work that could not be saved.

**If you change your mind,** reopen the task. If the cancel hasn't taken effect yet, nothing stops. After that, reopening does not restart anything. To run it again, add `#agent` and keep the 🤖 link.

## Changes to your requirements

| You asked for | I recommend | Why |
| --- | --- | --- |
| Canceling the task cancels the bead | Yes, once the task is still canceled after a later vault sync | One passing `[-]` could otherwise stop a whole swarm |
| Canceling the bead kills its agents | Only when **a person** cancels it, in SASE or through Bob | 405 of this project's 486 bead cancels were made by agents (`cld`). Agent cleanup must not stop other agents |
| Kill | Stop, but let an agent that is already finishing finish | Interrupting a commit can leave repositories half updated |
| The corresponding agents | Everything launched for the bead: swarm members, later turns, monitors, open gates, waiting agents and child-epic agents | Anything left over would carry on or start the next turn |
| *Added* | Save unfinished work before releasing the workspace | A mistaken cancel should cost time, not work |
| *Added* | Block every automatic start for a canceled bead | Otherwise the work comes back |
| *Added* | Cancel the task's child epic too | SASE refuses to close a bead with open children. 47 of the 65 requests were plan requests, the kind that can create one |

**These stay as they are:** marking a task done (`[x]`) lets its agent finish. Removing `#agent` during a run does nothing. A task that has moved or can't be found is never treated as canceled. Canceling a bead in SASE never changes the Obsidian task.

## How it works

```mermaid
---
title: "How does one cancel reach every agent?"
accTitle: "From a canceled task to stopped agents"
accDescr: "A canceled Obsidian task that is still canceled after a sync closes its bead. A bead canceled by a person stops its agents at once on the same machine, through a repeating check on every machine, and by refusing new turns."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 22
    wrappingWidth: 230
---
flowchart TD
  OBS["`**Obsidian**<br/>Task set to canceled`"]
  Q{{"`**Still canceled<br/>after a sync?**`"}}
  NONE["`**Nothing happens**<br/>Agents keep working`"]
  CLI["`**SASE**<br/>You cancel the bead`"]
  BEAD["`**Bead canceled by a person**<br/>Child epic included`"]
  STOP["`**Stop running agents**<br/>Save unfinished work`"]
  BLOCK["`**Refuse new turns**<br/>Waits, follow-ups, restarts`"]
  DONE["`**Agent note: Dropped**<br/>Task canceled`"]
  OBS --> Q
  Q -->|No| NONE
  Q ==>|Yes| BEAD
  CLI --> BEAD
  BEAD ==>|"at once here, then a<br/>10 s check everywhere"| STOP
  BEAD -->|"before any start"| BLOCK
  STOP ==>|"all stops confirmed"| DONE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class OBS,CLI,BEAD focus
  class Q decision
  class STOP,BLOCK,DONE,NONE outcome
```

*Proposed design. Either kind of cancel ends in one canceled bead. That bead stops running agents and blocks new ones, and the agent note says Dropped only once every stop is confirmed.*

### The canceled bead is the only stop order

Close the bead first, then stop the agents. The closed bead is saved, syncs to other machines and survives a crash, so any later check can finish the job. It needs no second record of what to stop.

One question is asked everywhere: **was this agent launched for a bead that a person has canceled since the launch?** `sase-core` answers it from plain facts, because every client needs the same answer (`decisions:rust-core-required`).

- **"A person"** means the bead event's origin is `human` or `bridge`.
- **"Since the launch"** compares event IDs, not clocks. Record the bead's latest close event at launch. A deliberate launch on an already canceled bead is then left alone.
- **A reopened bead** is not canceled, so remaining stops are called off.

### Finding the agents

Add one field, such as `launch_bead_id`, to every agent launched for a bead, and pass it on to later turns. Keep it separate from `bead_id`, which means "assigned to this bead" and drives claims and reminders.

For swarms already running when this ships, match on `agent_clan` plus `agent_clan_generation`. All 8 members of this swarm share both. Child-epic agents already record their own phase beads, which the forced close also cancels.

Leave alone agents you have hijacked, and separate agents that a stopped agent launched for other work. Name them in the reply.

### Stopping them

| The agent is… | Do this |
| --- | --- |
| Waiting or queued | Cancel the launch |
| Waiting on a gate | Cancel the gate. If your answer is already being carried out, let that finish and start nothing after it |
| Waiting on a monitor | Stop the monitor and skip its follow-up |
| Launching an epic | Let the launch complete, then stop the epic's agents |
| Working | Save its changes, stop it, confirm it is dead, release the workspace |
| Finishing | Let it finish and start nothing after it |

Look again after each pass until nothing is left. If saving fails, still stop the agent, but keep its workspace and notify. Never report "stopped" for a process that is still alive.

Reuse what exists: the kill path that confirms death, plus hijack's finishing check and snapshot step. The plain kill path has no finishing check. It also finds monitors by name, so pass it the exact run rather than a name that may have been reused.

The close command runs this at once for agents on the same machine. A small job in the existing 10-second `waits` routine repeats it on every machine, which covers crashes, races and agents running elsewhere.

### Blocking new starts

Ask the same question before each automatic start:

- **Waits.** Any close releases agents waiting on that bead, even a cancel. In December, 223 of 595 phase runs waited this way, so canceling an epic without this check would wake its waiting agents.
- **Launches and follow-ups.** Hijack already guards agent spawns, follow-up launches and staged handoffs. Add the check at those same places.
- **Recovery.** Auto-restart, stalled-agent recovery and epic restart each need it. Auto-restart has no bead check today.
- **The extra "read this change" turn.** Skip it when the change is a person's cancel.

If the bead store can't be read, allow the start. The 10-second job will catch it.

### The Bob bridge

1. **Read the task's state each minute** for every unfinished request. Use the agent note's `task:` link, which Bob updates when a task moves. A lookup took about 60 ms, so no new `bob-cli` command is needed.
2. **Wait for the cancel to settle:** the task is still `[-]` after a vault sync that finished at least 60 seconds after the first sighting. Don't launch anything while waiting. Use this rule before launch too, where a single `[-]` drops the request today.
3. **Close the bead and its child epic** with the existing forced close, marked `bridge`. Scheduler jobs hand down the origin `host`, and the bridge never overrides it, so without this fix the cancel would not count as a person's.
4. **Use a fixed reason,** "task canceled in Bob". Never copy your Cancel Log text, because this project's bead store is public.
5. **Mark the note Dropped only when SASE confirms that nothing is left.** Until then the request stays open, so a crash resumes here.
6. **Fix three outcomes** that would show a red Failed card after a cancel: a killed agent, a canceled research swarm and a canceled child epic.

### How long it takes

| Where you cancel | Agents stop in |
| --- | --- |
| Terminal or Agents app, same machine | Seconds |
| Terminal or Agents app, agent on another machine | After its next bead sync |
| Obsidian on the Mac | Usually 4 to 5 minutes, about 8 at worst |

The Obsidian figures are my estimate from the timers: the Mac pushes every minute, athena pulls at least every 2 minutes, and the bridge runs every minute. For something urgent, cancel the bead in SASE. If the wait bothers you in practice, add a **Stop now** button to the Agent Card before shortening the settle rule.

## Where the reports disagreed

| Question | Decision | Why |
| --- | --- | --- |
| Who stops the agents? `grk`: the bridge. `cdx`: a separate "cancel work" command. `cld`, `gem`: the canceled bead | The canceled bead, for a person's cancel only | It covers every way to cancel. The person-only limit answers `cdx`'s worry about routine closes |
| Stop first or close first? `grk`: stop first | Close first | A crash between the two then repairs itself. The note stays unfinished until the stop is real |
| Can a `[cancelled::]` date prove intent? `gem`: yes, so act at once | No | The status keys write that date on every pass through `[-]` |
| Is a 60-second wait enough? `cld`: yes | No, a sync must finish in between | athena can go 2 minutes between pulls, so two sightings can be the same stale copy |
| Does stopping researchers wake the lead? `gem`: yes | No | A killed agent counts as failed, which doesn't satisfy a wait. The real risk is agents waiting on beads |
| Can the member list in each agent's metadata identify a swarm? `grk`: yes, when present | No | It is empty for all 8 members here |
| Is a separate record of each stop needed? `cdx`: yes | No | The canceled bead already does that job |
| How should Obsidian show it? A new dialog, a new state, or nothing | One line in the existing step, plus the `◌ stopping` chip | The plugin can work the chip out from the canceled line and the unfinished note, so Bob's note format doesn't change |

## Open questions, with defaults

1. **Should merging a task into another stop its agent?** Merging also marks the source `[-]`. *Default: yes, and say so in the merge preview.* Otherwise two agents could do the same work.
2. **Should canceling a project stop agents on all its tasks?** *Default: yes.* Bob already cancels each open task. Show the count before you confirm.
3. **Can you cancel a bead and keep its agents?** *Default: yes,* with `--keep-agents` on `sase bead close`, plus one setting that turns the whole rule off.
4. **Should closing a bead as `superseded` stop agents?** *Default: no.*
5. **Should Drop work on a running agent,** to stop the run but keep the task open? *Default: not in this build.* It is a good follow-up and would reuse all of this.
6. **Does this need a decision record?** *Default: yes.* `decisions:live-bead-not-snapshot` has an agent read a cancel before finishing. This rule replaces that for a person's cancel only. It also reverses `sase-23l`'s choice to leave a canceled bead's monitor running.
7. **Should it act on beads canceled before it ships?** *Default: no.* Only later cancels count.

## Recommended solution

Ship one epic, in this order:

| Phase | Delivers | Repos | Size |
| --- | --- | --- | --- |
| 1. Know | Every agent records the bead it was launched for, and core decides which agents a cancel stops | `sase-core`, `sase` | medium |
| 2. Stop | A person's cancel stops agents, saves work, blocks new starts and reports the result. The 10-second job covers crashes and other machines | `sase` | large |
| 3. Bob | A settled `[-]` cancels the bead and any child epic, and the note ends as Dropped | `sase-bob` | medium |
| 4. Show | The Task Card line, the `◌ stopping` chip and the merge and project previews | `bob-plugins` | small |

Phase 2 is useful on its own. Phase 3 must not ship before it, or Bob would call work canceled while agents keep running.

**It is done when tests show that:**

- Canceling a research swarm's task stops every member, not just the planner.
- Canceling a task with a child epic stops its phase and landing agents, and none of the waiting ones wake.
- Passing through `[-]` stops nothing, even when a sync catches it.
- An agent canceling a bead stops nobody.
- A finishing agent completes its commit, and nothing starts after it.
- No monitor, handoff, restart or recovery starts a turn for the canceled bead.
- A crash between closing the bead and stopping the agents fixes itself.
- An agent on apollo stops after a cancel on athena.
- A deliberate launch after the cancel, a hijacked agent and an unrelated agent with a similar name are left alone.
- A process that survives is reported as still running.
- Marking a task done during a run stops nothing.

## Evidence and limits

**Checked in code** at `sase` `970bf588c2`, `sase-bob` `654edd4`, and the current `sase-core`, `bob-cli` and `bob-plugins` checkouts:

| Finding | Source |
| --- | --- |
| A cancel during a run is ignored | `sase-bob` `harvest.py:2489`, `_closed_before_launch` |
| The bridge's close sets no origin and can't force | `sase-bob` `sase_api.py:953`, `close_in_store` |
| Scheduler jobs hand down the origin `host` | `sase` `axe/chop_runner_script.py:359` |
| Only one swarm member may bind the bead | `sase` `bead/work_sase_swarm.py:434–466` |
| Any close releases bead waits | `sase-core` `bead/read.rs`, `closed_ids` |
| A killed agent doesn't satisfy a wait | `sase` `core/dismissed_agent_completion.py:33–38` |
| A launch on a closed bead gets a notice and runs | `sase` `axe/run_agent_runner_launch.py:293–301` |
| Existing guards for new turns | `sase` `agent/launch_spawn.py:592–603`, `turns/followup_launch.py:429`, `agent/hijack/runner_boundaries.py` |
| Hijack lets a finishing agent finish | `sase` `docs/reference/agents/agent-sessions.md:288` |
| Killed or canceled work shows as Failed | `sase-bob` `harvest.py:1190` and `:2841`; `_map_research` has no cancel case |
| The status keys stamp `[cancelled::]` | `bob-plugins` `task-status-cycler/src/050-picker-and-links.js:587` |
| The cancel step already confirms | `bob-plugins` `bob-navigation-hotkeys/src/190-summary-modals.js:175` |
| Closed lines show no chip | `bob-plugins` `bob-ledger-tools/src/142m-agent-chips.js:157` |

**Measured on athena today:** the 8 members of this swarm, the 595 December phase runs, the 65 requests in the dispatch ledger (47 plan, 11 direct, 7 research) and the lookup time (two runs).

**Not verified:**

- Nothing was prototyped, and no agent was stopped.
- I did not recheck `cld`'s cancel counts or its lookup of canceled tasks.
- I confirmed the main places that start a new turn, not every one. The planner should list them all before Phase 2.
- I did not test how the bridge would read the last vault sync time. `bob vault-sync status` prints it, but the bridge does not use it yet.
- Every timing for a cancel made in Obsidian is an estimate.
