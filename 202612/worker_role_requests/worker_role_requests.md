# Better agent roles: ask to become a worker

> **Research query:** What is the best way to implement better agent roles, so that planners and researchers can request
> the `worker` role before heavy commands and each project can configure the default capacity and weight of each role, in
> a way that is intuitive, reliable, and beautiful? Is this plan a good idea, or would you take a different approach?
> Call out any justified adjustments to the requirements, and end with a recommended solution.

![Infographic titled "Worker roles on demand": a light agent holds 1 unit and a worker holds 4. If the machine can fit a 4-unit worker, the same turn keeps going; if not, the turn ends, releases 1 unit, and the next turn starts automatically when 4 fit. In a two-week replay on athena, new workers waited 4 minutes on average with the full machine, 14 at 0.875x, and 53 at 0.75x.](worker_role_requests_infographic.png)

## Bottom line

**Yes, build it. Do the [role settings](#role-settings) first, then [the request](#the-worker-request).**

- **The settings matter every day.** Workers ran in 976 athena sessions in the last two weeks, and 98% of those were in
  the three projects you named.
- **The request will be rare, so keep it small.** Of 597 planner and researcher sessions, [at most 41](#what-i-checked)
  ran a build or test command, and 6 ran one lasting a minute or more.
- **`0.75x` costs more than it looks.** Replaying those two weeks, workers waited 53 minutes on average instead of 4.
  Light agents barely waited either way. See [what the worker limit does](#what-the-worker-limit-does).

In SASE's terms, 1 → 4 is a change of **weight** (units held). **Capacity** is the limit an agent must fit under to
start.

The [recommended solution](#recommended-solution) is one epic in four phases. I also have
[three questions for you](#questions-for-you).

## Changes I would make to your requirements

| # | You asked for | I would build | Why |
| :-: | ------------ | ---------------- | -------------------- |
| 1 | The request waits for the requested capacity | It checks the **whole machine**, not the worker's `0.75x` | `0.75x` keeps room free for light agents, and a planner is one. Under `0.75x`, only [53% of requests](#where-the-four-reports-disagreed) would fit at once. |
| 2 | An upgrade, with no end stated | It **ends with the turn**, or with a monitor that turn starts | Otherwise a planner holds 4 units for the rest of its session. |
| 3 | A `worker` role | `worker` **replaces** `coder`, `epic_phase`, and `epic_land` in the queue settings | You set all three to 4. One name means one line per file. |
| 4 | Planners and researchers are told to ask | **Every agent that isn't a worker** is told | Agents you launch without a plan also weigh 1, and some run full checks. |
| 5 | User config overrides project config | Yes, but **only for `roles`** | Everywhere else in SASE, the project's file wins over yours. |

## Role settings

```yaml
# sase/sase.yml in the sase, bob-cli, and dev projects
roles:
  worker: { weight: 4 }

# your ~/.config/sase/sase.yml
roles:
  worker: { capacity: 0.75x }
```

| Built-in role | Who has it | Ships with |
| ----------- | -------------------- | ------------ |
| `worker` | Coders, phases that build directly, landers, `toobig_split`, `refresh_docs` | weight 1, whole machine |
| `planner`, `researcher` | Prompts that say so, such as `#plan` and `#research` | same as `default` |
| `default` | Everything else | weight 1, whole machine |

### How a value is chosen

- **Each value is looked up separately:** approval panel or prompt, then your config, then the project's, then the
  built-in role, then `default`.
- **A limit typed in a prompt still wins.** Five of the six agents queued on athena tonight carried their own
  `capacity=20`, so remove those once `0.75x` is live.
- **A prompt names its role with `%role:<name>`.** One research swarm can then mix researchers and a planner. An
  unknown name stops the launch.
- **`sase role list`** shows every role's values and which file each came from.

### What the worker limit does

This is the effect of `0.75x` and its alternatives:

| Worker limit on athena | Workers at once | Average worker wait | Slowest 10% of workers | Average light-agent wait |
| ------------- | :-----------: | :-----------: | :-----------: | :-----------: |
| None (32 units, today's setting) | 8 | 4 min | 11 min or more | 1.5 min |
| `0.875x` (28) | 7 | 14 min | 48 min or more | 0 |
| `0.8x` (25.6) | 6 | 45 min | 2.3 h or more | 0 |
| **`0.75x` (24)** | 6 | **53 min** | 2.6 h or more | 0 |

The same pattern held in each week on its own. Trust the ranking more than the
[exact minutes](#what-i-checked). Light agents count toward the limit too: with 5 of them running, athena starts workers
only up to 4.

On the other machines, `0.75x` allows 3 workers at once on apollo (5 today) and 1 on hypnos (no change).

### Custom roles

**Custom roles need no new code:** add `reviewer: { weight: 2 }` and put `%role:reviewer` in a macro. Later settings
become new keys. A role should never start agents or pick models, because you removed two features that did.

## The worker request

```bash
sase role request worker 'Run cargo test to confirm the claim race, then finish the plan'
```

That sentence is the reason you see, and the next turn's instructions if one is needed.

**The instruction is one line:** ask right before a build, test suite, or other long CPU-heavy command, and not for
reading or searching.

```mermaid
---
title: "What happens when a planner asks for worker?"
accTitle: "Worker role request"
accDescr: "A light agent holding 1 unit asks for the worker role. If 4 units fit the whole machine, the same turn keeps going and holds 4. If not, the turn ends and gives back its unit, and the next turn waits in the queue and starts as a worker. Either way the agent is back to 1 unit once the worker turn ends."
config:
  layout: dagre
  flowchart:
    rankSpacing: 30
    nodeSpacing: 30
    padding: 10
    wrappingWidth: 240
---
flowchart TD
  A["`**Planner holds 1**<br/>asks for worker`"]
  Q{{"`**Do 4 units fit now?**`"}}
  G["`**Same turn, holds 4**<br/>runs the heavy command`"]
  S["`**Turn ends, holds 0**<br/>next turn is staged`"]
  W["`**Next turn in queue**<br/>needs 4 units`"]
  R["`**Next turn, holds 4**<br/>keeps the conversation`"]
  B["`**Back to 1**<br/>when that turn ends`"]
  A --> Q
  Q ==>|"yes"| G
  Q -->|"no"| S
  S --> W
  W -->|"4 units free up"| R
  G --> B
  R --> B
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class A,S,W,B focus
  class Q decision
  class G,R outcome
```

*If the units are free, nothing restarts. If not, the agent gives its unit back and the next turn waits in line.*

| Reply | What the agent is told |
| ------ | ------------------------ |
| **Granted** | "You hold 4 units until this turn ends. Keep going." |
| **Staged** | "No room yet. Don't run the command. Finish your turn, and the next one starts by itself." |
| **Already enough** | "You already hold enough." Also the answer when the project's worker weighs 1. |
| **Refused** | The reason, such as "worker needs 4, machine limit is 2" |

- **Giving the unit back matters.** On hypnos, four researchers holding 1 each and waiting for 4 would wait forever. I
  confirmed that the queue admits one only after all four units are released.
- **The queue stays fair.** A queued agent that could start right now goes first, and holds still apply.
- **The command stages the next turn itself,** reusing `sase pipe`. The agent has no second step to forget.

## On the Agents tab

![Mock of four Agents tab states: a granted request, a turn finishing without room, a queued next turn, and an ordinary coder](worker_role_requests__final-agents_tab.png)

*`↑worker` says what the agent asked for, and the number says what it holds or needs. This is a mock, not a screenshot.*

- **One new mark.** Only a requested role gets `↑worker`. Ordinary coders look the same as today.
- **It works without colour,** because `▰1`, `▰4`, and `w4 (QUEUED)` already tell the states apart.
- **`Role:` holds the story and `Queue:` keeps the numbers.** Once the turn ends, the row mark goes away and the `Role:`
  line stays in that turn's details.
- **No new status, pop-up, or notification.** There is nothing for you to approve.
- **Fix one clash first.** `sase agent load` prints `worker` for every ordinary agent, planners included. It should show
  the real role.

## What the build must get right

The last column says [how each problem was checked](#what-i-checked).

| # | Problem today | Fix | Checked |
| :-: | ---------------------- | ------------------ | :----------: |
| 1 | **`0.75x` beats a lowered machine limit.** With athena turned down to 2, a weight-4 worker would still start on an idle machine. | A limit that comes from a role never goes above the machine's. | Tested |
| 2 | **`0.75x` would miss most coders.** A coder that follows a planner reads its capacity only from its prompt. | Look up the role's capacity there too. | Read |
| 3 | **A running agent can't grow.** Asking for 4 while holding 1 is blocked. | Add "grow" to `sase-core`, under the same lock as every other start. | Tested |
| 4 | **The TUI skips project config,** so the approval panel would show weight 1. | Look roles up by the plan's project everywhere. | Tested |
| 5 | **A failed save is silent.** An agent could be told "granted" with nothing recorded. | Confirm the save before replying. | Read |
| 6 | **Scheduled jobs skip project config too,** so `toobig_split` and `refresh_docs` would drop to 1. | Jobs write `%role:worker`, and the launch looks up the number. | From cld |
| 7 | **Your old global 4s would win everywhere** once user config beats project config. | Add the project settings first, then remove `role_weights`. | Read |

`queue.role_weights` is in no release tag, so it can be deleted instead of kept for old configs.

## Where the four reports disagreed

The names cdx, cld, grk, and gem refer to the [source reports](#what-i-checked).

| Question | Options | My choice |
| -------------- | ---------------- | ------------------------ |
| Which limit does a request use? | Worker limit (cdx, gem), worker-only share (grk), whole machine (cld) | **Whole machine.** 100% of replayed requests fit at once, against 53% and 60%. |
| What does `0.75x` count? | All units (cdx, cld, gem), only worker units (grk) | **All units,** as in `%queue`. Counting only workers cut the average wait from 53 to 42 min, too little to give `0.75x` two meanings. |
| How do coders and landers get worker settings? | Inheritance (gem, grk), one shared role (cld) | **One shared role.** Inheritance can come later if a real role needs it. |
| Should `sase tool run check` refuse non-workers? | Yes (gem, grk), later (cdx, cld) | **Later.** Planners and researchers rarely run heavy commands that way. |
| Add a command to give units back early? | Yes (cld, gem), no (grk) | **Later.** The grant already ends with the turn. |

## Questions for you

| # | Question | My default |
| :-: | ------------------ | ------------------ |
| 1 | May a request use the whole machine? | Yes |
| 2 | Do you still want [`0.75x`](#what-the-worker-limit-does)? | Start with it, as you asked. If workers queue while units sit free, change that one line to `0.875x`, which also allows 4 workers on apollo. |
| 3 | Should other projects keep weight 4? They drop to 1. `tailnet` is the main one, with 18 worker sessions in two weeks, 5 of them running long commands. | No, only your three |

## Recommended solution

One epic, four phases, in this order. The problem numbers come from
[what the build must get right](#what-the-build-must-get-right).

1. **Roles.** Add `roles`, `%role`, and `sase role list`, with your config winning. Move coders, direct phases, landers,
   and the two jobs to `worker`. Fix problems 1, 2, 4, and 6.
2. **The request.** Add "grow" to `sase-core`, then `sase role request`, the staged next turn, and the one-line
   instruction. Fix problems 3 and 5.
3. **The Agents tab.** Add `↑worker`, the `Role:` field, and the corrected `sase agent load` column.
4. **The switch.** Add the project settings, install on all three machines, swap your user setting, and check that a new
   coder holds 4 units on each.

**To stop early, do phases 1 and 4.** That delivers all of requirement 2, the [role settings](#role-settings).

**Tests that should block release:** two agents asking at once when only one fits, four researchers on a 4-unit machine,
a machine limit below the worker's weight, and a cancel while the next turn is queued.

## What I checked

Code is `sase` at `81e5411ce3` and `sase-core` at `3f08dc0f`. I changed no SASE code or settings.

- **Replay:** 1,484 athena sessions from December 17–30, with real start times and lengths, and workers at 4 units in
  your three projects. It ignores tool limits, holds, and priorities. It also doesn't delay later epic phases when an
  earlier one waits. Requests were sampled at the midpoint of 644 light-agent runs.
- **Heavy commands** were matched by name in tool logs. The 41 includes some false matches, such as searches for
  "pytest". The cld report counted separately and got a similar answer: 49 of about 500, with 4 over a minute.
- **"Tested"** means I ran SASE's real code on made-up agents or settings. **"Read"** means I only read the code.
- **Not measured:** apollo and hypnos. Their worker counts are arithmetic.
- **Source reports:** [cdx](worker_role_requests__cdx.md), [cld](worker_role_requests__cld.md),
  [grk](worker_role_requests__grk.md), and [gem](worker_role_requests__gem.md). The gem report has the most detail on
  individual TUI files, and cdx has the most on crash safety.
- **Earlier reports:** this one follows [Should the new "coder" role become generic?](../generic_agent_roles.md) and
  [Should coders weigh 4 and planners weigh 1?](../role_weighted_queue_capacity.md)
