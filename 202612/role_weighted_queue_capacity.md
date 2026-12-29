# Should coders weigh 4 and planners weigh 1?

> **Research query:** Would it be a good idea to 4× each machine's capacity and give coder, phase, and lander
> agents `%q(weight=4)`? If so, what are the blockers and open questions?
>
> Follows [Can `%queue` cover a whole agent session?](session_wide_queue_capacity.md)

## Answer

**Yes, do it.** Measured use supports your guess: researchers cost about the same as planners, and coders and
phase agents cost roughly 3–4 times as much. Coder limits stay where they are, and light agents stop using
coder-sized slots.

| Machine | Capacity | Coders at once | Planners at once |
| --- | :---: | :---: | :---: |
| mac | 1 → 4 | 1 → 1 | 1 → **4** |
| apollo | 5 → 20 | 5 → 5 | 5 → **20** |
| athena | 8 → 32 | 8 → 8 | 8 → **32** |

**It needs a small build first.** Nothing today can give every coder a weight of 4, and changing the unit
quietly changes the meaning of numbers you have already written down.

**You don't need the earlier suggestions first.** Making capacity carry across a session is separate work. The
two only meet in blocker 2.

## Is 4 the right number?

![Measured CPU and memory by agent role](role_weighted_queue_capacity_measured.png)

*CPU alone suggests a weight of about 3. Memory, the tighter limit on your machines, suggests 4 or more.*

**Use 4.** It rounds in the safe direction. Landers are the weak spot: 11 sessions put them anywhere from 0.6× to
3.5× a planner, so 4 is a cautious guess there.

## Blockers

| # | Blocker | Fix |
| :---: | --- | --- |
| 1 | **Coders have no place to get a 4.** SASE writes the coder's prompt, and the coder inherits the planner's weight. The phase and lander prompts ship to every SASE user, whose default limit of 10 would then fit only 2. | Add a per-role weight setting that defaults to 1, and set yours to 4. |
| 2 | **A budget below the weight never starts.** A coder with weight 4 and capacity 1 waits forever, even on an empty machine. | Raise the budget to fit the weight everywhere. Epics already do this. |
| 3 | **Apollo ignores its config file.** The file says 10, but a limit of 5 saved in the TUI on September 5 never expires and wins. | Clear it when you switch: `Ctrl+R`, then `x`. |
| 4 | **Plain numbers shrink to a quarter.** `%q:6` on athena would wait until only 5 of 32 units are in use, about one coder. | Multiply them by 4 (list below). |
| 5 | **Raising the limit releases the queue.** Agents already queued keep weight 1. Athena had 10 waiting when I looked, and those without their own `%q:N` would all start at once. | Let each queue drain before switching. |

Blocker 2 affects two pieces of work:

- [`sase-27x`](https://github.com/sase-org/sase--beads/blob/main/pages/sase-27x/README.md) (capacity for tales, in
  progress) raises the budget for a typed or inherited weight. It must also count the new role weight.
- [`sase-11g`](https://github.com/sase-org/sase--beads/blob/main/pages/sase-11g/README.md) (carry capacity across a
  session) would hand a planner's `%q:1` to a coder that weighs 4.

### Numbers to change on the same day

| Where | Now | Change to |
| --- | --- | --- |
| `#research_swarm` macro | `1.5x, w=0.25` | `w=1`, or no `%q` at all |
| `repr` snippet | `1.5x, w=0.3` | `1.5x` (see question 3) |
| Two scheduled jobs in `sase_athena.yml` (lines 62, 101) | `wait_runners: 5` | `20` |
| About 20 open Bob prompts | `%q:3` to `%q:7` | 4× the number |

A leftover `w=0.25` would count a researcher as 1/16 of a coder.

## Recommended design

Put the 4 in a setting, not in prompt text:

```yaml
queue:
  role_weights: { coder: 4, epic_phase: 4, epic_land: 4 }   # everything else weighs 1
```

```mermaid
---
title: "Proposed: how does a turn get its weight?"
accTitle: "Proposed weight resolution"
accDescr: "In order: a weight set in the approval panel, a weight in the prompt, the role weight when a session first becomes a coder, phase agent or lander, the previous turn's weight, and finally 1. The panel field and the role weight are new."
config:
  layout: dagre
  flowchart:
    rankSpacing: 34
    nodeSpacing: 16
    padding: 8
    wrappingWidth: 240
---
flowchart TD
  P{{"`**Set in approval panel?**`"}}
  Q{{"`**Set in the prompt?**`"}}
  R{{"`**First heavy-role turn?**`"}}
  V{{"`**Has a previous turn?**`"}}
  D["`**Weight 1**<br/>everything else`"]
  P1["`**Use your number**<br/>new weight field`"]
  Q1["`**Use the prompt**<br/>%q(weight=2)`"]
  R1["`**Use the role weight**<br/>coder, phase, lander: 4`"]
  V1["`**Inherit it**<br/>same as today`"]
  P -.->|"Yes (new)"| P1
  P -->|No| Q
  Q -->|Yes| Q1
  Q -->|No| R
  R -.->|"Yes (new)"| R1
  R -->|No| V
  V -->|Yes| V1
  V -->|No| D
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class P,Q,R,V decision
  class P1,R1 outcome
  class P1,R1 proposed
  class Q1,V1,D muted
```

*Only two steps are new: your number in the approval panel, and a role weight when a session first becomes a coder,
phase agent, or lander.*

- **Your override fits here.** Add a Weight row next to the Capacity row that `sase-27x` is adding. For an epic, one
  number should cover its phases and its lander.
- **Later turns still inherit.** If you set a coder to 2, its follow-up turns stay at 2.
- **It follows an existing pattern.** `autonomy.roles` already sets a default per role for epic phase and land
  agents, and project config can override it.
- **Give each new coder its own slot claim.** Otherwise a coder that starts before its approval gate has closed is
  rejected for asking for a different weight. That never happened in 119 real coder launches, so this is a
  safeguard.

## Rollout

1. Let `sase-27x` land.
2. Ship role weights, the Weight row, and the budget rule with every weight at 1. Nothing changes yet.
3. Let the queues drain.
4. In one step, change the limits, role weights, and numbers above, and clear apollo's saved limit.
5. Run `sase agent load` and check that a coder shows 4 units.

## Questions for you

| # | Question | My default |
| :---: | --- | --- |
| 1 | Is 4 light agents at once safe on the Mac? It has 8 GB, and light agents typically peaked at 3.5–4.2 GB on athena. | Try it. The limit can't go below 4, or no coder starts. If it swaps, launch planners there with `%q(w=2)`. |
| 2 | Should a phase agent that plans first weigh 1 until it codes? | No, 4 throughout. It is simpler and errs safe. |
| 3 | Can `1.5x` go away everywhere? | Yes on athena and apollo. Keep it for research on the Mac, where one coder now fills the machine. |

For question 3, a Mac-sized replay without `1.5x` made researchers wait 13 minutes on average instead of 0.

## Worries that did not hold up

- **Light agents starving coders.** The queue does let a small agent pass a waiting coder. But replaying two weeks of
  real launches, average waits for heavy agents *fell*, and the longest wait did not grow.

  | Average wait, heavy agents | Today | Proposed |
  | --- | :---: | :---: |
  | athena | 3.8 min | 2.6 min |
  | apollo | 2.4 min | 2.1 min |
  | athena, launches 1.5× as frequent | 83 min | 54 min |

- **Coders that skip planning.** Agents without a role keep weight 1, and only 9 of 102 such sessions did heavy work.

## What I checked

Code is `sase` at `de3d81d167` and `sase-core` at `542a5e41`. No SASE code or settings were changed.

- **CPU:** system logs joined to agent records on apollo, December 16–29: 56 planner, 168 research, 41 coder, 53
  phase, and 11 lander sessions. About 60% of logged agent runs could be matched.
- **Memory:** athena only, December 28–29: 13 planner, 6 research, 11 coder, and 18 phase sessions. The peaks include
  file cache, so read them as upper bounds.
- **Conflicting evidence:** athena's CPU sample does not confirm the ratio. Its 13 planners averaged more CPU than
  its 11 coders, with wide error on both.
- **Likely undercount:** long commands that coders ran outside `sase tool` are missing, so coders may cost more than
  shown.
- **Queue rules:** the never-starts and rejected-weight cases came from SASE's real admission code with made-up
  agents. The replay used a simulator that matched that code on 400 random queues.
- **Not measured:** real usage on the Mac. Its replay used a random 6% of athena's launches.
