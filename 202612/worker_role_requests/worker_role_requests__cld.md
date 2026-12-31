# Better agent roles: project settings, and asking to become a worker

> **Research query:** What is the best way to (1) let planners and researchers ask for the `worker` role when they
> need to run heavy commands, and (2) let each project set the capacity and weight of each role? Is this a good idea?
>
> Follows [Should the new "coder" role become generic?](../generic_agent_roles.md) and
> [Should coders weigh 4 and planners weigh 1?](../role_weighted_queue_capacity.md)

## Answer

**Yes, build both, but project settings first and the request as a thin layer on what exists.**

- **Project settings (requirement 2) matter every day.** About 900 worker sessions ran on athena in the last two
  weeks, and 98% of them were in the three projects you named.
- **The request (requirement 1) will be rare.** Of about 500 planner and researcher sessions, 49 ran any build or
  test command, and only 4 ran one known to take a minute or more. It is still worth having, because those few
  sessions hold 1 unit while doing coder-like work. It does not justify a new gate, status, or notification.
- **One part of the request needs to change.** If a request had to fit under the worker's own `0.75x` limit, it would
  have been granted at once only 32% of the time today. Against the whole machine, it is 92%.

## Changes I would make to your requirements

| # | You asked for | I would build | Why |
| :---: | --- | --- | --- |
| 1 | A `worker` role | `worker` **replaces** `coder`, `epic_phase`, and `epic_land` in the queue settings | You set all three to 4. They are three names for "does heavy work". |
| 2 | A request waits for the requested capacity | A **running** agent's request may use the whole machine. `0.75x` applies only to agents that start as workers | See the table below. The quarter that `0.75x` keeps free is a good place for these short jobs. |
| 3 | A capacity upgrade (no end stated) | It ends **with the turn** | Today a weight lasts for the whole session, so a planner would hold 4 units long after its test run. |
| 4 | Planners and researchers are told to ask | **Every agent in the light role** is told | Agents you launch without a plan weigh 1 too, and 4 of 75 ran a full `check`. |
| 5 | User config overrides project config | The same, but only for `roles` | Everywhere else in SASE, the project's file wins over yours. This is a deliberate exception: capacity belongs to the machine, not the repo. |

For change 2, I replayed athena's load from 09:30 to 22:10 today, asking once a minute "would 1 → 4 fit now?":

| Limit for the request | Fits at once | Median wait if not | Slowest 10% wait |
| --- | :---: | :---: | :---: |
| Whole machine (32) | **92%** | 6 min | 16 min or more |
| Worker limit (`0.75x`, 24) | 32% | 20 min | 1.9 h or more |

## Settings

A role is a name plus a few values. Any value left out falls through to the next file.

```yaml
# sase/sase.yml in the sase, bob-cli, and dev projects
roles:
  worker: { weight: 4 }

# your own ~/.config/sase/sase.yml
roles:
  worker: { capacity: 0.75x }
```

| Built-in role | Who has it | Ships with |
| --- | --- | --- |
| `default` | Planners, researchers, reviewers, large phases, everything else | weight 1, whole machine |
| `worker` | Coders, phases that build directly, landers, `toobig_split`, `refresh_docs` | weight 1, whole machine |

- **Order, for each value:** the prompt or approval panel, then your config, then the project's, then the built-in.
- **`sase role list`** shows each role's values and which file each one came from.
- **Room to grow:** roles are looked up by name, so `roles: { reviewer: { weight: 2 } }` plus `%role:reviewer` in a macro
  makes a custom role. More settings can be added later, such as the `autonomy.roles` values. A role should never
  start agents or pick models. You removed two features that did.

### What `0.75x` does on each machine

| Machine | Worker limit | Workers at once, now → then |
| --- | :---: | :---: |
| athena (32) | 24 | 8 → 6 |
| apollo (20) | 15 | 5 → **3** |
| hypnos (4) | 3, raised to 4 to fit one worker | 1 → 1 |

Light agents count toward the limit too. With 5 of them running, athena starts workers only up to 4.

## The request

```bash
sase role request worker 'Run cargo test to confirm the claim race, then finish the plan'
```

The one sentence is both the reason you see and the prompt for the next turn, if one is needed.

| Result | What the agent sees | What happens |
| --- | --- | --- |
| **Granted** | "You hold 4 units until this turn ends. Keep going." | Same turn, no restart |
| **Staged** | "No room yet. End your turn." | The unit is given back, and a `--worker` turn queues for 4 in the same workspace, with the conversation |
| **Nothing to do** | "You already hold enough." | Already a worker, or the project's worker weighs 1 |
| **Refused** | The reason | The role can never fit this machine, or a helper agent asked |

- **It reuses `sase pipe`** for the staged case, including its limit of 8 hops, so little new machinery is needed.
- **`sase role release`** gives the units back early.
- **The instruction is short:** one line, added only for agents in the light role, plus a small skill. Workers never see it.

## On the Agents tab

![Mock of three Agents tab states: before the request, granted in the same turn, and queued as a next turn](agent_roles_and_worker_requests__cld_agents_tab_mock.png)

*The row says what changed (`1→4`) and why (`worker`), and the header gives the agent's own reason. This is a mock, not a
screenshot.*

- **Only a requested role gets the label.** Ordinary coders look the same as today, so the label always means "this agent
  asked for more".
- **No new status.** A waiting request is `QUEUED`, with the rank and reason you already know.
- **No notification.** There is nothing for you to approve.
- **Fix one clash first.** `sase agent load` already prints `worker` for every agent without a special kind, planners
  included. That column should show the real role.

## What could go wrong

I tested the first four on SASE's real code with made-up agents and settings.

| # | Problem today | What the build must do |
| :---: | --- | --- |
| 1 | **Scheduled jobs don't read project config.** Moving the 4 into project files would silently drop `toobig_split` and `refresh_docs` agents to 1. That is about 130 sessions in two weeks. | Jobs write `%role:worker`. The launched agent looks up the number in its own project. |
| 2 | **The TUI ignores project config too,** so the approval panel would show the wrong default weight. | Look roles up by the plan's project, through one shared function. |
| 3 | **A running agent can't change its weight.** Asking for 4 while holding 1 is rejected as a conflict. | Add "grow" to `sase-core`, decided under the same lock as every other start. |
| 4 | **Shrinking doesn't work within one process.** The next turn still counts as 4. | Lower the finished turn's weight when the next one begins. |
| 5 | **Some writes to an agent's record skip its lock,** so one could erase a grant. | Use the locked update that already exists. |
| 6 | **A gap during the upgrade.** With no worker weight set, athena would admit 32 coders. | Put the new settings in place before installing. Remove `role_weights` last. |

`queue.role_weights` landed after v0.20.0 and is in no release, so it can be deleted rather than deprecated.

## Other approaches

| Option | Verdict |
| --- | --- |
| **Settings only, no request** | A fair fallback. You would lose little capacity accuracy, given how rare heavy planner commands are. |
| **Charge the command, not the agent:** `sase tool run check` takes 4 units by itself | Can't be forgotten, but only 2 of about 500 planner and researcher sessions used `sase tool run`. A good later addition for agents you launch without a plan. |
| **Wait inside the turn for room** | Only about 1% more requests would succeed within 2 minutes. Not worth it. |
| **Keep the request under `0.75x`** | Simpler to explain, but most requests would cost a new turn. |

## Questions for you

| # | Question | My default |
| :---: | --- | --- |
| 1 | May a running agent's request use the whole machine? | Yes |
| 2 | Is 3 workers at once on apollo what you want? `0.8x` there gives 4. | `0.75x` everywhere, as you asked |
| 3 | Should `tailnet` also set the worker weight to 4? It had 16 worker sessions, and they would drop to 1. | Yes |

## Recommended solution

One epic, four phases, in this order:

1. **Roles.** Add `roles:`, `%role`, and `sase role list`. Look roles up by project, with your config winning. Move
   coders, phases, landers, and the two jobs to `worker`.
2. **The request.** Add grow and shrink to `sase-core`, then `sase role request` and `release`, the staged `--worker`
   turn, the skill, and the one-line instruction.
3. **The Agents tab.** Add the row label, the `Role:` field, and the fixed `sase agent load` column.
4. **The switch.** Write the new settings, install on all three machines, check that a coder shows 4 units on each, and
   then remove `role_weights`.

**If you want to stop early, stop after phase 1 and do phase 4.** That delivers all of requirement 2.

## What I checked

Code is `sase` at `fe07150ea6`. No SASE code or settings were changed.

- **Session counts:** athena only, December 16–30, sorted by name, macros, and saved role, so they are close, not exact.
- **Heavy commands are a lower bound.** About half of the shell commands have no recorded duration. Another 21 of the 49
  sessions ran a build or test whose length is unknown. No command with a known length reached 5 minutes.
- **The replay** covers one busy day, when many agents had their own limit of 20 and `0.75x` was not in force. Expect the
  gap between the two limits to hold, not the exact numbers.
- **Not measured:** apollo and hypnos. Their worker counts are arithmetic.
- **Read, not tested:** problems 5 and 6, and the reuse of `sase pipe`.
