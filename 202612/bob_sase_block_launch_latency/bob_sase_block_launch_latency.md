# Why Bob tasks with `sase` blocks take so long to launch an agent

_Prepared 2026-12-22 · Measured on athena, Dec 19 to 22 · sase `6e961e4357`, sase-bob `83255e9`_

## Short answer

**The task spends most of its time waiting on polling timers, not launching.** From saved
tag to the agent's first model call takes about **10 minutes** when a runner slot is free
and about **23 minutes** when all slots are taken.

- **Two polls run back to back.** The Bob tick needs two passes to accept a tag (3.7 min).
  Then a separate job that runs every 5 minutes has to pick up the launch (3.6 min).
- **Runner slots fill up.** 12 of 34 launches also queued for a slot, for 3 to 31 minutes.
- **The `sase` block is not the cause.** Claiming a task takes about 22 s with a block and
  14 s without one, and the path after that is the same. The one exception is a block containing
  `$(...)`, which waits for you to confirm it. None of the measured launches had one.

![Typical wait by stage, with a free runner slot and with all slots taken](typical_wait.png)

_Bars add up stage medians, so they differ slightly from the median totals above._

## What happens after you save the tag

```mermaid
---
title: "Where does a tagged Bob task wait before its agent starts?"
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 30
    wrappingWidth: 300
---
flowchart TD
  TAG["`**You save the #agent tag**<br/>with its sase block`"]
  T1["`**Bob tick 1**<br/>first sighting`"]
  T2["`**Bob tick 2**<br/>claims task, grants launch`"]
  TT["`**TaskTriage job**<br/>admits the grant`"]
  BW["`**sase bead work**<br/>launches the agent`"]
  SLOT["`**Runner slot**<br/>limit 8 on this host`"]
  RUN["`**Agent's first model call**`"]
  TAG -->|"next tick"| T1
  T1 -->|"tag must stay unchanged 60 s,<br/>then the next tick"| T2
  T2 -->|"up to 5 min:<br/>job polls every 300 s"| TT
  TT -->|"seconds"| BW
  BW -->|"1 to 2 min;<br/>more if name registry is stale"| SLOT
  SLOT -->|"seconds if free,<br/>3 to 31 min if full"| RUN
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class TAG,BW muted
  class T1,T2,TT,SLOT risk
  class RUN outcome
```

_Red boxes are where the task sits waiting for a timer or a queue._

## The four causes, largest first

| # | Cause | Typical cost | Worst seen |
| - | ----- | ------------ | ---------- |
| 1 | **Runner slots are full.** This host is capped at 8 by an override; the shipped default is 10. | 0, or 10.6 min when full | 31 min |
| 2 | **TaskTriage polls every 5 minutes.** Bob records a launch grant, but nothing tells TaskTriage to look. | 4.0 min | 23 min |
| 3 | **The Bob tick is slow and needs two passes.** A tag must stay unchanged for 60 s across two ticks. | 4.2 min | 7.9 min |
| 4 | **`sase bead work` is slow to launch.** It often rebuilds the agent-name registry first. | 1.3 min | 13 min |

_Costs are medians over all 34 launches (27 for cause 3), so they run slightly higher than the
free-slot figures above. The 10.6 minutes is the median of the 12 launches that queued._

![Every measured launch, split by stage](every_launch.png)

### Cause 2 has a bad tail

When TaskTriage misses a pass, the task waits for another full cycle. The three longest waits:

- **23 min and 8 min (Dec 19):** TaskTriage hit its 120 s timeout. That happened 30 times that
  day. It has not happened since Dec 20, after `faf20ae2fa` landed.
- **12 min, two launches (Dec 21):** a SASE update paused and restarted the scheduler.

### Cause 3 gets worse as you launch more

The same tick that looks for new tags also follows up on every Bob task already in flight. That
follow-up runs last and holds up the next tick, so each running task delays the next one.

![Tick spacing grows with the number of Bob requests in flight](tick_gap.png)

I sampled one live tick for about 28 seconds. All of that time was follow-up work: 46% was
searching the agent index once per task, and about 25% was refreshing bead stores from git.

### Cause 4 is a stale name registry

Of the 12 launches that still have logs, 5 had a step longer than 30 s. In 4 of those, SASE was
rebuilding its 54 MB agent-name registry because it looked stale (36 to 140 s each). This is
already tracked as `sase-wy`.

## What to change

| Order | Change | Expected effect with a free slot |
| ----- | ------ | -------------------------------- |
| **1** | **Run launch admission as soon as a grant is recorded.** Keep the 5-minute poll as a backstop. | 3.6 min → under 1 min |
| **2** | **Make the tick's follow-up cheap:** one agent-index search per tick, not one per task, plus a time limit. | 3.7 min → about 2 min |
| **3** | **Give Bob launches queue priority, or raise the cap from 8.** Check memory first: 49 of 62 GB was in use when I looked. | None; cuts the 3 to 31 min queue |
| **4** | **Stop rebuilding the name registry during a launch** when only unrelated agents changed. | Saves 1 to 2 min on affected launches |

Changes 1 and 2 together should bring the usual 10 minutes down to **about 5 or 6**. These are
estimates from the timings above; I have not built or tested any of them.

**Stopgap without code:** set the scheduler's `checks` routine to `interval: 60` and give its
other jobs `run_every: "5m"`. That should cut the TaskTriage wait to about a minute. It is
untested, and a TaskTriage pass itself took 5 to 62 s today.

## How I measured this

- **Sample:** all 34 Bob launches that went through automatic approval, 28 with a `sase` block
  and 6 without. Tasks claimed by hand are excluded.
- **Sources:** Bob's dispatch ledger, SASE's approved-launch journal, agent run records,
  scheduler logs, and vault git history for the time each tag was saved.
- **Tag times cover 27 launches.** I left out 5 whose tag was first refused, 1 tagged while
  dispatch was paused, and 1 with no usable tag time.
- **Not counted:** the delay before your device syncs the tag into git. On athena the sync loop
  runs at least every 20 s or so.
- **Research swarms** count from the first researcher's start, not the final writer's.

### Where the code is

| Stage | Location |
| ----- | -------- |
| Two-sighting rule | `sase-bob` `src/bob_sase/intake.py:455` |
| Tick stage order, follow-up last | `sase-bob` `src/bob_sase/tick.py:255` |
| 5-minute TaskTriage lane | `sase` `src/sase/default_config.yml:1663` |
| Admission at the end of a TaskTriage pass | `sase` `src/sase/scripts/_bead_task_triage_admission.py` |
| Registry rebuild when stale | `sase` `src/sase/agent/names/_registry.py:199` |
