# Canceling a Bob task should stop its agents

Researcher: cld · Bead: sase-249 · 2026-12-23

## Short answer

**Build it, but as one rule in SASE instead of a kill command in the Bob bridge:**

> When a person cancels a bead, every agent working for that bead stops, on whichever machine it runs.

The bridge then has one job: turn a settled `[-]` into a canceled bead. The CLI and TUI get the same behavior for free.

Four things would break a direct "see `[-]`, kill the agent" version:

1. **SASE can't list a bead's agents today.** Of the 8 agents in the swarm working on sase-249, only the planner records the bead. A lookup by bead would have stopped one waiting agent and left four running.
2. **`[-]` is often a step, not a decision.** Obsidian's status keys pass through Cancelled on the way to other states.
3. **A plain kill can interrupt a commit.** `sase agent kill` doesn't check whether the agent is finishing.
4. **The bridge can't cancel a bead that has an open child epic.** SASE refuses that close, and 47 of the 65 requests so far were plan requests, the kind that can create one.

## What you would see

*Mockups, not current output.*

**In Obsidian.** Cancel the task as you do today. The cancel stage of the Task Card gains one line when an agent is active:

```text
Also stops 🤖 sase-249 · running 12m
```

The Agent Card then reads `Stopping · task canceled`, and finally `⊘ Dropped · task canceled`. A closed task shows no agent chip, so the card is the place to look.

**In SASE.** You get one notification per canceled bead, not one per agent:

```text
⊘ sase-249 canceled · stopped 8 agents (4 running, 4 waiting)
  Unfinished work from 2 agents was saved.
```

**In a terminal.** The close command does the work and reports it:

```text
$ sase bead close sase-249 -R canceled -r "Not needed"
✓ Closed          sase-249 — Canceling an Obsidian task…
  Stopped 7 agents. sase-249--code was already finishing, so it was left to finish.
```

**If you change your mind:**

- **Within about a minute:** reopen the task. Nothing was stopped.
- **Later:** reopen it and add `#agent` again, keeping the 🤖 link. That already starts a new generation. Reopening alone never restarts an agent.

## What happens today

| Step | Today |
| --- | --- |
| Cancel before the agent launches | Works. The request is dropped and its bead closes as canceled |
| Cancel while the agent runs | Nothing. The bridge documents this as "left to finish" |
| Cancel the bead in the CLI or TUI | The bead closes and the agent keeps running. It sees `BEAD CANCELED` after its next `sase` command |
| Canceled bead, all agents stopped | Mostly works: for direct requests, and plan requests with no child epic, the note becomes `Dropped · bead canceled` |

So both ends exist. The missing middle is `[-]` → canceled bead → stopped agents.

The current reminder is not a substitute. It depends on the agent running a `sase` command and choosing to stop, and by default an agent that ignores it is only logged.

## Is this a good idea?

**Yes.** A canceled task is the clearest "stop" you can give. Today the agents keep spending tokens and can still commit work you rejected.

**But it will be rare, so keep it small.** I looked up all 65 requests in athena's dispatch ledger:

- One belongs to a task that is now canceled (sase-22i), and its agent had already finished.
- 20 could not be looked up because the task has moved or been archived.
- I found no confirmed cancel during a run.

The case for building it is the cost of each miss, which is now up to 8 agents, not how often it happens.

### Approaches I would not take

| Approach | Why not |
| --- | --- |
| The bridge kills agents itself | Covers only Bob tasks on one machine, and CLI and TUI cancels would still leave agents running |
| Kill from the close command only | A crash, or a cancel synced from another machine, would be missed for good |
| Rely on the `BEAD CANCELED` reminder | The agent decides whether and when to stop |
| Hijack each agent | Right for a stalled agent. It holds the workspace and asks you to recover each one |
| Ask "Stop these agents?" every time | You already answered by canceling |

## Changes to your requirements

| You asked for | I recommend | Why |
| --- | --- | --- |
| Canceling a task cancels the bead | Same, after `[-]` has held for 60 seconds | The status keys cycle Ready → In Progress → Next → Done → **Cancelled** → Ready. Going from Done back to Ready passes through it |
| Canceling a bead kills its agents | Only when **a person** cancels it, directly or through Bob | 405 of the 486 cancel events in this project carry an agent's name, not yours. A lander tidying up must not kill other agents |
| Kill | Stop, unless the agent is already finishing | Interrupting a commit can leave repositories half updated |
| The corresponding agents | Everything launched for that bead: swarm members, later turns, monitors, open gates, waiting agents and child-epic agents | Anything left would carry on or start the next turn |
| *(added)* | Save unfinished work before releasing the workspace | A mistaken cancel should cost time, not work |
| *(added)* | Block automatic follow-up turns for the canceled bead | Otherwise a monitor or handoff could start a new agent seconds later |
| *(added)* | Cancel the task's child epic too | The bead can't close otherwise |

**Unchanged on purpose:**

- `[x]` during a run still lets the agent finish. Done can mean "I did part of it myself."
- Removing `#agent` during a run still does nothing.
- Closing a bead as `superseded` doesn't stop agents. People have done that only 3 times.
- A missing task is never treated as canceled. Tasks move and get archived.

## Design

### Reconcile the state, don't react to the event

A small scheduler job on each machine checks one condition: **is a live agent here working for a bead that a person canceled?** If so, it stops that agent. The close command runs the same check immediately, so the job is only a safety net.

This handles crashes, restarts, sync delays and other machines without special cases. Each machine stops only its own agents, once the canceled bead syncs to it.

### Who gets stopped

**Record the bead at launch.** Add one field, such as `launch_bead_id`, to every agent started for a bead, including swarm members and later turns. It must be separate from `bead_id`, which means "assigned to this bead" and drives claims and reminders.

In December, the six research swarms named after a bead had 58 agents. Only 12 of them recorded one. For swarms already running when this ships, fall back to the clan: a member with no bead belongs to the bead its clan was launched for.

**Leave alone:**

- Agents launched *after* the cancel. SASE allows a deliberate launch on a closed bead.
- Agents belonging to a different bead that is still open.
- Separate agents that a stopped agent launched for other work. The notification names them.

### How each agent is stopped

| It is… | Do this |
| --- | --- |
| Waiting or queued | Cancel the launch |
| Waiting on your answer or approval | Cancel the gate |
| Waiting on a monitor | Stop the monitor and skip its follow-up |
| Working | Save its changes, stop it, confirm it is dead, release the workspace |
| Finishing | Let it finish, then start nothing after it |
| Launching an epic | Let the launch complete, then stop the epic's agents |

Reuse the existing parts: the kill path that confirms the process is dead, the hijack code that recognizes a finishing agent, and its snapshot step.

**When something fails, say so and retry.** An agent counts as stopped only when its process is confirmed dead. If its changes can't be saved, still stop it, but keep the workspace and name it in the notification.

A finishing agent may still land a commit. Report that commit, and don't revert it.

### No restarts

Before any **automatic** next turn starts, check for a person's cancel. That covers monitor follow-ups, staged handoffs, auto-restart and strand recovery. Today a launch on a closed bead gets a warning and runs anyway, and I found no bead check in the monitor follow-up or auto-restart code.

### In the bridge

1. **Settle.** Require two sightings of `[-]` at least 60 seconds apart, the rule `#agent` already uses. Apply it before launch too, where one passing `[-]` drops the request today.
2. **Mark the cancel as yours.** Scheduler jobs stamp bead changes `host`, which means "SASE bookkeeping" and never notifies agents. The bridge must stamp `bridge`, SASE's existing label for a person's change from another app.
3. **Cancel the child epic with it,** using the existing forced close.
4. **Use a fixed reason,** "task canceled in Bob". Never copy your Cancel Log text, because this project's bead store is public.
5. **End the note as `Dropped · task canceled` for every kind of request.** Research requests have no such step, and a plan request whose child epic was canceled currently ends as `Failed · epic canceled`.

### How long it takes

| Where you cancel | Agents stop in |
| --- | --- |
| CLI or TUI, same machine | Seconds |
| CLI or TUI, agent on another machine | After its next bead sync |
| Obsidian on the Mac | About 2 to 6 minutes |

The Mac figure is an estimate: up to 1 minute to push, 2 to pull, 1 for the bridge to run, and 1 to 2 to settle. If that proves too slow, add a **Stop now** button to the Agent Card. I wouldn't shorten the settle time.

### Where the code goes

| Repo | Work |
| --- | --- |
| `sase-core` | Decide which agents to stop and how, from plain facts. The rule is shared by every client (`decisions:rust-core-required`) |
| `sase` | Record the bead at launch, stop agents, run the scheduler job, block follow-ups, print replies, notify |
| `sase-bob` | The five bridge changes above |
| `bob-plugins` | The Task Card line and the `Stopping` label |

`bob-cli` needs no change that I found. It already reports `cancelled` separately from `done`.

## Open questions, with defaults

1. **Should `[x]` during a run also stop the agent?** Default: no.
2. **Should there be a way to cancel a bead without stopping its agents?** Default: yes, one flag on `sase bead close`, plus one config switch to turn the behavior off.
3. **Should canceling a project stop agents on all its tasks?** Default: yes. Bob cancels each open task, so this follows without extra work.
4. **Should this get a decision record?** Default: yes. It narrows `decisions:live-bead-not-snapshot`, under which an agent reads a cancel before finishing. It also reverses the default in the [bead-messages research](talking_to_running_agents_through_beads/talking_to_running_agents_through_beads__final.md) that a cancel leaves the monitor running.

## Evidence and limits

**Checked:** `sase` `650e4e4a98`, `sase-core` `a6d7a306`, `sase-bob` `654edd4`, `bob-cli` `e5b7ee521`, `bob-plugins` `fbde9f18`.

| Finding | Source |
| --- | --- |
| Mid-run close is ignored | `sase-bob` `harvest.py`, `_closed_before_launch` |
| Bridge close has no forced option | `sase-bob` `sase_api.py`, `close_in_store` |
| Close refused with open descendants | `sase-core` `bead/mutation/close_remove.rs` |
| Jobs stamped `host` | `sase` `axe/chop_runner_script.py:359`, `bead/changes/origin.py` |
| Kill has no finishing check | `sase` `agent/running.py`, `kill_located_agent` |
| Hijack waits for finishing agents | `sase` docs, `reference/agents/agent-sessions.md` |
| Closed-bead launch still runs | `sase` `axe/run_agent_runner_launch.py:293` |
| Status key order | `bob-plugins` `task-status-cycler/src/010-core.js:6` |

**Not verified:**

- Nothing was prototyped, and I stopped no agents.
- The 2-minute vault pull on athena comes from one timer whose last run matches the last sync.
- Cancel counts are events in this project's bead store. They don't show how many of those beads had a live agent.
- I didn't trace every path that can start a next turn. The planner should list them all before building the block.

## Recommended solution

**Make "a bead canceled by a person has no running agents" a SASE rule, and let Bob feed it.** Ship it as one epic, in this order:

| Phase | Delivers | Size |
| --- | --- | --- |
| 1. Know | Every agent records the bead it was launched for, and core decides what to stop | medium |
| 2. Stop | CLI and TUI cancels stop agents, save work, block follow-ups and notify. The scheduler job covers crashes and other machines | large |
| 3. Bob | A settled `[-]` cancels the bead and any child epic, and the agent note ends as Dropped | medium |
| 4. Polish | The Task Card line and the `Stopping` label | small |

Phase 2 is useful on its own. Phase 3 must not ship before it, or Bob would report work as canceled while agents keep running.

It is done when tests show that:

- Canceling a research swarm's task stops all of its members, not just the planner.
- Cycling through `[-]` and back within a minute stops nothing and drops nothing.
- An agent canceling a bead stops nobody, including itself.
- A finishing agent completes its commit, and nothing starts after it.
- No monitor, handoff, auto-restart or strand recovery starts a new turn for the canceled bead.
- A scheduler crash between closing the bead and stopping the agents fixes itself on the next pass.
- An agent on apollo stops after a cancel on athena.
- A deliberate launch after the cancel is left alone.
- A process that survives the kill is reported as still running, never as stopped.
