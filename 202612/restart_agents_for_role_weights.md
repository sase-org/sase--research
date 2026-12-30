# Which agents need a restart to get the new weights?

> **Research query:** How do I restart all of the agents running on apollo and athena so they get the proper
> weights (4 for coders and phase workers) and my machines don't crash from going over capacity?
>
> Follows [Should coders weigh 4 and planners weigh 1?](role_weighted_queue_capacity.md)

## Answer

**None of them, as of 09:17 EST on December 30.** Both servers run the new version with the new limits, and every
running or queued coder, phase, and lander holds 4 units. Don't restart everything: a restart throws away work in
progress, and two of the three ways to do it can put an agent *back* to 1.

| Server | In use | Running or queued at the wrong weight |
| --- | :---: | :---: |
| athena | 25 of 32 | 0 |
| apollo | 17 of 20 | 0 |

The last wrong one on apollo was `bob-cli-1au.1.1`, queued at 1 since last night. The
`sase bead work 1au.1 -c 12 -Y` run in your tmux session there fixed it: all three of that epic's agents came back
at 4.

![Capacity held on athena and apollo at 09:00](restart_agents_for_role_weights_capacity.png)

*At 09:00, apollo held two new phases in the queue. At the old weights it would have had room for 13 more agents.*

## Which agents to touch

```mermaid
---
title: "Does this agent need a restart to get the right weight?"
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 24
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Shows 4 already?**`"}}
  Q2{{"`**Coder, phase, or lander?**`"}}
  Q3{{"`**What is its status?**`"}}
  OK["`**Leave it**<br/>Weight is right`"]
  LIGHT["`**Leave it**<br/>1 is its correct weight`"]
  WAKE["`**Leave it**<br/>Takes 4 when it wakes`"]
  FIX["`**Relaunch its epic**<br/>No work is lost`"]
  RUN["`**Let it finish**<br/>Restart discards its work`"]
  Q1 -->|Yes| OK
  Q1 -->|No| Q2
  Q2 -->|No| LIGHT
  Q2 -->|Yes| Q3
  Q3 -->|WAITING| WAKE
  Q3 -->|QUEUED| FIX
  Q3 -->|RUNNING| RUN
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:2.5px,color:#0F2E52
  class Q1,Q2,Q3 decision
  class OK,LIGHT,WAKE,RUN outcome
  class FIX focus
```

*Only a queued agent is worth relaunching: it keeps the weight it queued with, and it has no work to lose.*

**Six waiting agents on apollo still show 1. That is fine.** They are `bob-cli-1aq.1.4`, `1aq.1.land`, `1ax.1.6`,
`1ax.1.7`, `1ax.1.9`, and `1ax.1.land`. A phase or lander launched by `sase bead work` reads the setting again when
it asks for capacity. `bob-cli-1aq.1.2` and `1aq.1.3` launched in the same batch as `1aq.1.4`, and both started at 4.

## If you do need to relaunch one

| How | Phase or lander from before the switch | Launched after it |
| --- | :---: | :---: |
| **`sase bead work <epic> -Y`** | **4** | **4** |
| `sase agent restart <name>` | 1 | 4 |
| `,x` (kill and edit) in the TUI | 1, unless you type `%q(w=4)` | 1, unless you type `%q(w=4)` |

- **Use `sase bead work`, on the server that runs the epic.** It replaces waiting and queued agents and leaves
  running ones alone.
- **Give any `-c` budget in the new units.** `-c 12` now means three coders. The old `-c 3` is raised to 4, so the
  agent would wait for an empty machine.
- **The two rows that give 1 are a gap in SASE.** Those paths don't pass the agent's role on. I reported it on
  `sase-286.1`, the epic that added the weights, and its lander has put the fix in its remaining work.

## Check it yourself

This lists everything below 4 that is not just waiting. Planners, reviewers, and sleeping monitors belong here.
Coders (`…--code`), landers (`….land`), and epic phases (like `bob-cli-1ax.1.7`) do not.

```bash
for h in athena apollo; do
  echo "== $h"
  ssh $h 'bash -lc "sase agent list -j"' |
    jq -r '.[] | select(.queue_weight < 4 and .status != "WAITING") | "\(.queue_weight)  \(.status)  \(.name)"'
done
```

## What is still off

- **`sase-26h.1.11` on athena** is asleep until about 15:25 EST. It started before the switch, so it wakes at 1, not
  4. That is 3 units on a 32-unit machine, so leave it.
- **Large phases** weigh 4 for now. You asked for 1, and the same lander is making that change.
- **`toobig` and `refresh_docs` agents** run at 1 although they change files. `sase-294` is already changing that.

**If apollo still struggles, lower its limit instead of restarting agents.** Its 20 units allow five coders on 16
cores with no swap. Press `Ctrl+R` in Launch Control and set 16 for four coders. Running agents keep going, and new
ones wait.

## How I checked

- Read `sase agent load`, `sase agent list`, and the saved agent records on both servers from 08:55 to 09:17 EST. I
  restarted nothing.
- For `sase agent restart`, I ran SASE's own weight code on four waiting or queued agents' saved records. All four
  came out at 1. I did not do a real restart.
- For `,x`, I read the code. It matches four agents relaunched by hand this morning, which weigh 4 only because their
  prompts contain a typed weight.
