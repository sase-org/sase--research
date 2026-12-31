# Better agent roles: a worker you can ask for

> **Research query:** What is the best way to let a planner or researcher become a
> worker when it needs to run heavy commands, and to let each project set the
> capacity and weight of a role? Is the idea sound? What should change in the
> requirements?

Follows [Should the coder role become generic?](../generic_agent_roles.md) and the
role weights that [sase-286](https://github.com/sase-org/sase--beads/blob/main/pages/sase-286/README.md)
already shipped. Governed by
`decisions:single-turn-agents`,
`decisions:handoffs-end-through-host-completion`,
and `decisions:rust-core-required`.

## Answer

**Yes. Build a small role table and one request, and treat "capacity" as a
worker share of the machine.**

A role is a name that settings look up. This task needs two settings, `weight`
and `capacity`. `coder`, `epic_phase`, and `epic_land` keep their names and
point at `worker`, so the weight you set once is the weight a coder, a direct
phase, and a lander already claim. A planner or researcher stays at weight 1
until it asks.

The ask is one command, `sase role request worker`, run once, immediately
before the heavy work:

- When the worker's weight fits in the worker share and on the machine, the
  live claim grows in place and the same turn keeps going.
- When it does not fit, the claim stays as it is. The agent hands the turn
  off and ends. The next turn is a worker and waits in the queue until the
  share can hold it.

That is the whole feature. A prompt, a model, a tool list, and an autonomy
profile stay where they are. SASE already removed two role systems that
bundled those, and the previous research on this question said to stop before
building a third.

![What happens when a light agent asks to become a worker?](better_agent_roles__grk_request.png)

*The claim grows in place when the worker share and the machine both have room. Otherwise this turn ends and the next turn waits. Dashed boxes are the new behavior. Rendered with Mermaid CLI 12.0.0 at 561×478 px, fit 100%.*

## The idea is good

Planners and researchers are cheap until they compile, test, or run a project
tool. Coders, direct epic phases, and landers are expensive the whole time.
[sase-286](https://github.com/sase-org/sase--beads/blob/main/pages/sase-286/README.md)
already records that split: those three roles weigh 4, everyone else weighs 1,
and your machines run at 4× their old limits. On athena that limit is 32, from
the machine overlay, and the effective table is `coder`, `epic_phase`, and
`epic_land` at 4. The shipped default is still `null` for each, which means
weight 1. Your user file is what sets 4 today.

What is missing is a way for a light agent to pay the heavy price at the
moment it becomes heavy, and a way for you to say "workers, as a group, leave
a quarter of the machine for everyone else." Both fit the scheduler you have.
A SASE turn cannot wait, sleep, or poll for a slot
(`decisions:single-turn-agents`).
The only legal answers are "the slot is yours, keep working" and "stop; the
next turn will wait." Your note says exactly that.

I would not start a new turn when the share already has room. A new provider
turn costs a handoff, a fresh prompt, and the time the agent spends
re-reading its own work. The in-place resize is the case you will see whenever
the machine is healthy. The queue is the case you will see when it is not.

## What the queue is doing tonight

`sase agent load -j` at 2026-12-31T03:15:10Z, athena:

| | Units |
| --- | ---: |
| Machine limit | 32 |
| In use | 23 |
| Free on the machine | 9 |
| Claims at weight 4 | 16 (two in dev, two in sase) |
| Claims at weight 1 | 7 (one in dev, six in sase) |
| Queued, each asking for 4 | 6 |

Five of the six are admitted against an explicit budget of 20. Their shortfall
is 7, because 23 + 4 − 20 = 7. The sixth uses a budget of 16 and is short by
11. The blocker on each one is `free_capacity: 0` under that budget. The
machine still has 9 units free. The light claims are inside the 23, so they
count against a heavy agent's private budget.

I opened the first queued coder, `sase-29i--code`. Its prompt starts with
`%queue(capacity=20)`, its weight is 4, and `queue_weight_role` is `coder`.
The role weight is working. The private budget is a separate number, written
into the prompt.

A worker share of `0.75x` is 24 on this machine. It only helps if it counts
worker claims:

| Rule | Worker units in use | Does one more weight-4 agent fit? |
| --- | ---: | --- |
| Count every claim, cap 24 | 23 | No. 23 + 4 = 27, which is over 24. |
| Count worker claims, cap 24, and still respect the machine | 16 | Yes. 16 + 4 = 20, and 23 + 4 = 27, both inside their caps. |

The six agents already queued would still wait. Each of them asked for a
tighter explicit budget, and an explicit `%queue(capacity=...)` keeps winning
over a role default. The share changes the next launch that does not hardcode
a budget, and it changes a light agent that asks to become a worker.

Weight is a scheduler claim. It does not give the process four cores. CPU
placement stays on `agent_scope`, which is a different setting.

## What is already built

Turn weight is one Rust rule. The first match wins: the approval panel, then
`%q(w=...)` in this turn's prompt, then the role weight when the session
first takes `coder`, `epic_phase`, or `epic_land`, then the previous turn,
then 1. The turn that starts a role stores `queue_weight_role`. Later turns
keep that weight. A coder that already started at 1, with no role stored,
does not pick the role weight up later. Tests lock this table, and the schema
rejects any role name besides those three. `planner` is an invalid key today.

A weight change between two turns already takes a new claim. The docs say that
when the planner and the coder run in one process, the planner's claim is
released first and the coder waits until its own weight fits. That is the
right handoff for plan approval. It is the wrong mechanic for "keep working
if it fits," because releasing first can lose the slot, and because the coder
is queued even when the units were free.

The Agents tab already has the pieces a promotion should use. The header chip
is `⌂athena cap 23/32`, colored by free room. A non-default weight is a quiet
`wN` badge. An authored budget is `cN`, or `c0.75x=24` once a multiplier is
resolved. The deck's `Queue:` field is one sentence whose first number is the
shortfall. `QUEUED #n/m` is cornflower. The capacity inspector (`sase agent
load`, and `,l` on the tab) has Using capacity and Queued sections. None of
this needs a new tab, a toast, or a modal.

One naming collision does. In that inspector, an ordinary LLM row has kind
`worker` whenever it is not a monitor or a gate. The word is a fallback for
"no special kind." If the heavy role is also called `worker`, every researcher
on the machine will look like one.

Config merge is already deep, and later layers win on a scalar. The order is
shipped defaults, plugins, your user file, machine overlays, then the project
file. `queue` is in `~/.config/sase/sase.yml`. `max_running_agents` for athena
is in the athena overlay. The sase project file does not set `queue`. A user
value and a project value on different fields both survive. The same field is
won by the project.

## Adjustments to the requirements

These are changes I would make to the request as written. Each one is load-bearing.

1. **Capacity is a worker share, and it counts worker claims.** Reading it as
   a private `%queue` budget that counts every agent leaves the failure mode
   above in place: at 23 units in use, a cap of 24 still refuses the next
   weight-4 agent. The share of 24, counting the 16 units workers already
   hold, accepts that agent, and the machine cap of 32 still applies. Light
   agents may use unused worker room. Workers may not eat the last quarter
   when the share is full. No borrowing in this version. The quarter you set
   aside stays set aside.
2. **Ask at the moment of heavy work, one time.** An instruction that fires at
   the start of a research turn turns every researcher into a worker and
   spends the share on reading. The prompt should name the heavy work:
   `sase tool run`, a `just` recipe, a test suite, a compiler, a typechecker,
   or a package install. Search, `sase bead`, `sase memory`, git status, and
   short reads stay at weight 1.
3. **`worker` is the class the three heavy roles join.** `coder`,
   `epic_phase`, and `epic_land` keep their launch meaning and take the
   worker weight and share unless a project sets that one role aside. A
   fourth independent weight would split the number sase-286 just unified.
4. **Keep the shipped weight unset.** Pin `worker` weight 4 in the sase,
   bob-cli, and dev project files, as you asked. Put only `0.75x` in your
   user file, and remove the three global 4s from that file once those
   projects supply the weight. Shipping 4 as the packaged default would make
   a stock install with `max_running_agents: 10` run two coders at a time.
   After the move, a coder in any other project weighs 1 until that project
   sets a weight. That matches what you wrote. It is also the risk: a coder
   outside those three projects is just as heavy, and it will no longer
   reserve 4 units.
5. **Leave merge order alone.** "Overridden by user config" does not match
   how SASE merges files. Your concrete files do not need a change of
   precedence: the user file sets the share, the project files set the
   weight, and deep merge keeps both. If you later need one user value to
   beat a project value, add a single user key for that override. Do not
   flip the stack.
6. **Rename the inspector's fallback kind before the role ships.** `agent` is
   the honest word for "an LLM turn with no special kind." Do this in the
   same change as the role, or the tab will lie.
7. **The refused path is a handoff, and the command must not poll.** Exit 0
   means keep working. A distinct exit, 3, means hand off with `sase pipe`
   and end the turn. The text forbids retry, sleep, and the heavy command.
   The command itself does not stage the handoff. Staging it early would
   launch a second turn if the agent kept working and later got a grant.
   The session stores a pending role. The next turn consumes it, so a pipe
   that forgets to mention the role still queues as a worker. If the session
   ends with that pending mark and no next turn, the done row says so. Do
   not launch a ghost turn.
8. **Guard `sase tool run`. Leave other shells to the instruction.** A guarded
   recipe refuses, with the same words as exit 3, while the session holds
   less than the worker weight. Upgrading silently inside the tool would hide
   the moment the tab is supposed to show. Classifying every process will
   call `rg` heavy. That limit should stay visible in the prompt.
9. **No downgrade in this task.** After a grant, the session keeps the worker
   weight, which is the rule sase-286 already uses. A researcher who runs one
   test holds 4 until the session ends. That over-hold is the safe direction.
10. **Store `0.75x`, and treat `3/4` as a spelling.**
    [sase-29i](https://github.com/sase-org/sase--beads/blob/main/pages/sase-29i/README.md)
    is already teaching `%queue` to accept a fraction. Role config can accept
    `3/4` once that lands. This task should not wait for it, and it should
    not hardcode 20 or 24.

## Recommended design

### The role table

```yaml
queue:
  roles:
    worker:
      weight: 4
      capacity: 0.75x
    planner:
      weight: 1
    researcher:
      weight: 1
    coder:
      use: worker
    epic_phase:
      use: worker
    epic_land:
      use: worker
```

`capacity` is the share of the effective `max_running_agents`, including a
temporary override, resolved again on each admission the way `%q:0.75x` is
resolved today. `null` means "no share": the role uses the whole machine.
`use` copies weight and capacity from another role, and a later key on the
same role replaces one field. That is the extension point. A future setting
is a new key under the role. Autonomy, model, and prompt stay outside the
table until a second real consumer needs them.

Built-in names are `worker`, `planner`, `researcher`, `coder`, `epic_phase`,
and `epic_land`. `sase doctor` warns when a configured name is none of those
and no macro declares it. Unknown names do not gain a weight by silence.

Until your user file is edited, a configured `queue.role_weights.coder` of 4
still supplies the worker weight when `queue.roles.worker.weight` is unset.
Doctor names the move. The old keys keep working through that bridge so a
half-applied config does not drop every coder to 1.

Your files, after the bridge is in:

| File | Change |
| --- | --- |
| User `~/.config/sase/sase.yml` (chezmoi) | `queue.roles.worker.capacity: 0.75x`. Remove the three `role_weights` of 4. |
| `sase/sase.yml` in sase, bob-cli, and dev | `queue.roles.worker.weight: 4` |

The share then applies on every project. The weight 4 applies on those three.
A prompt's `%q(w=...)` and an approval panel's weight still beat the role at
turn start, as they do now. An explicit `%queue(capacity=N)` still beats the
share for that launch, which is why the six queued agents stay on their
current budgets until those prompts stop writing a fixed number.

Admission for a worker-class claim:

- worker units after the claim are within the share, and
- occupied units after the claim are within the machine limit.

A light claim only checks the machine limit. Resizing a live claim subtracts
its current units before adding the new ones, so a researcher moving from 1
to 4 is a delta of 3, not a second claim of 4.

The resize, the share math, and the role lookup belong in `sase-core`. The
TUI, the CLI, and any later gateway have to agree, and
`decisions:rust-core-required`
already draws that line. Python stamps the role and renders the tab.

### The request

`sase role request worker`

Granted, exit 0. The claim grows under the same admission lock that starts a
queued agent. The lock is what stops two researchers from both seeing the
same 3 free units. The current units stay held until the larger claim
commits. There is no moment at zero.

```text
granted
role: worker
holds: 4 (was 1)
worker share: 20/24
machine: 27/32
keep working
```

Already at or above the worker weight: the same exit, with `already covered`,
and no downgrade.

Refused, exit 3. The claim is unchanged. The session records
`queue_weight_role_pending=worker`.

```text
refused
role: worker
holds: 1
needs: 4
worker share: 22/24 (2 free)
machine: 30/32 (2 free)
Hand this turn off with sase pipe, then end the turn.
Do not retry, sleep, or run the heavy command.
The next turn queues as worker until 4 units fit the share.
```

The agent writes a short continuation into `sase pipe` and finishes through
the normal finalizer
(`decisions:handoffs-end-through-host-completion`).
The next turn sees the pending role, starts `worker`, and takes a new claim.
If the share is still short, that turn is `QUEUED` until it fits. A later
grant in the same turn clears the pending mark, so a slot that frees before
the handoff does not also launch a successor.

An unknown role, or a worker weight that is unset, is exit 2. It is a usage
error, not a queue.

`sase tool run` of a guarded recipe, while this session is a planner, a
researcher, or an unstamped light turn, and while its held weight is below a
configured worker weight, exits 3 with those same lines and does not start
the recipe.

### What the Agents tab shows

Use the chip, the `wN` badge, the `Queue:` sentence, and the inspector. Add
one token and one tick. A promotion that the eye can parse in a scan is the
design; a new panel would bury it.

**Header.** The chip stays `⌂athena cap 23/32` and keeps the free-room colors.
Its tooltip gains one line, `worker share 16/24 · 8 still open`. When agents
are queued because the share is short while the machine is not, that line is
what stops the chip from looking wrong. The queued count in the status strip
stays as it is.

**The row, at rest.** Weight 1 stays unmarked, as it is today. A session on
the worker weight shows the existing `w4`. The role word `worker` sits in the
`Queue:` field and in the inspector note, not as a second badge. The model
stays the thing the row is for.

**Granted on this turn.** The badge changes from unmarked to `w4` when the
claim commits. The `Queue:` field reads:

```text
holds 4 of the machine's 32 units · worker · grew from 1
```

The row stays `RUNNING`. It does not flash, reorder, or toast. The cap chip
moves by the delta on the next capacity report. That report is already the
rhythm of the tab.

**Refused, turn still open.** Status stays `RUNNING`. A cornflower
`wants worker` token sits where `held by` sits, because cornflower is already
the queue color and the agent has not stopped. The field reads:

```text
holds 1 · worker needs 4 · 2 free in the worker share · next turn will queue
```

**The next turn is waiting.** The session row uses the existing
`QUEUED #4/6`, the `w4` badge, and `c0.75x=24` when the share resolved to 24.
The field keeps today's shape, with the share as the budget that matters:

```text
#4 of 6 · 3m in queue
waiting for 2 units in the worker share (needs 4, workers hold 22 of 24)
```

The first number is still the one to watch. When the turn starts, the queue
sentence goes away and the running sentence is the granted one. A finished
wait does not leave a scar on the row.

**Ended with a pending request and no next turn.** The done row's field reads:

```text
ended holding 1 · worker was refused · no next turn
```

That is the failure you can act on. The scheduler does not invent a
successor.

**Inspector.** One gauge, with a tick at the share labeled `worker share`.
Holders still highlight their part of the whole machine. The note on a
resized claim says `worker · grew from 1` in place of `default weight`. The
fallback kind becomes `agent`. Monitors and gates keep the kind names they
have.

Remote rows keep today's rule: show the multiplier, not another machine's
resolved units, unless that machine's report includes them.

### The instruction

Put one short paragraph in the plan macro, in the research-swarm prompt, and
in the instruction bundle for a turn whose role is `planner` or `researcher`.
Hand-launched planners should see it too, which is why the bundle has to
carry it and not only the macro.

The paragraph says: before a heavy command, run `sase role request worker`
once. Exit 0 means run the command. Exit 3 means pipe a one-line continuation
and end the turn. Do not retry. Stamp `planner` on `#plan` and `researcher`
on the research launch so the tab has a before and an after. A turn with no
role can still request `worker`. The stamp is for the display and for the
tool-run guard, not a gate on the command.

## What I would not build

| Approach | Why it loses |
| --- | --- |
| A full role, with its own prompt, model, and tools | SASE removed two of these. Macros already carry that content. |
| Always hand off, even when the share has room | The common case pays for a new provider turn it does not need. |
| A private budget that counts every agent | Tonight's numbers: cap 24, 23 in use, the next worker still waits. |
| Detect every heavy shell command | Search and git look heavy to a classifier and are not. |
| User config wins over the project file | One merge rule, already shipped. Your two files set different fields. |
| Downgrade back to 1 after the test | Easy to get wrong, and the session-long weight is already the rule. |
| A new Agents sub-tab for promotions | The queue field and the cap chip are where this question is answered. |

## Build order

The planner can cut this into phases. The behavior lands in `sase-core`
before the tab depends on it.

1. **Names.** Rename the inspector fallback to `agent`. Accept the role table
   and the `use` bridge from `queue.role_weights`. No launch changes weight yet
   beyond today's three roles.
2. **Share.** Admit worker-class claims against the share plus the machine.
   Light claims stay on the machine limit. Render the tooltip line, the tick,
   and the `Queue:` sentence for a normal worker.
3. **Request.** In-place resize, exit 0 and exit 3, the pending role, and the
   successor that queues. Tool-run refusal for guarded recipes.
4. **Voices.** The paragraph in the plan and research prompts. Stamp `planner`
   and `researcher`. Your user file and the three project files.
5. **The refused and granted rows.** `wants worker`, `grew from 1`, and the
   done-row line for a request that never handed off.

## What I checked

Code and config are this workspace's sase tree, read on 2026-12-30. No sase
setting or source file was changed.

- Effective config from `sase config show` and `sase config layers`: user file
  holds `queue`, the athena overlay holds `max_running_agents: 32`, the sase
  project file does not set `queue`, and the merged role weights are 4, 4,
  and 4.
- Shipped defaults in `src/sase/default_config.yml` are `null`. The schema
  rejects any other role name. `tests/test_queue_role_weights.py` locks the
  precedence table, including "a coder that started at 1 does not take the
  role later."
- Live admission from `sase agent load -j` at 2026-12-31T03:15:10Z, plus the
  prompt and `agent_meta.json` of queued coder `sase-29i--code`.
- Agents-tab copy from `docs/reference/runner-slots.md`,
  `docs/reference/tui/agents-tab-grouping.md`, and the capacity-view kind
  fallback in `src/sase/core/runner_slots/_capacity_view_rows.py`.
- Prior reports `research:202612/generic_agent_roles.md` and the closed beads
  sase-286, sase-281, and sase-28c. sase-29i is in progress on fraction
  syntax for `%queue` and is not a dependency.
- The figure was rendered with `@mermaid-js/mermaid-cli` 12.0.0 and read back
  as an image. The question in the title is answered by the two branches.
