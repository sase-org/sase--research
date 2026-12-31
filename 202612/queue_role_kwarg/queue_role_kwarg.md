# A `role=` kwarg for `%queue`

> **Research query:** What is the best way to add a `role=<role>` kwarg to the `%queue` directive, so that it can target
> only the worker role for a session and/or the epic that session creates, without affecting a planner that requests the
> worker role for more capacity? Is this a good idea, or would a different approach be better? The design should be
> intuitive, reliable, and beautiful, and any adjustments to the requirements should be clearly called out.

![Infographic titled Queue limits by role, showing the line %q(0.5x, role=worker) #plan. A planner keeps the 32-unit machine limit even while borrowing worker capacity, and an assigned worker queues at 16 units. The rule reaches workers in the session, its epic, and nested epics. 85% of worker starts were inside epics, and 19 of 26 coders that followed a limited planner had no limit. Build after %role and role requests land.](queue_role_kwarg_infographic.png)

## Bottom line

**[Build it](#recommended-solution), once `%role` (`sase-29t.1.2`) and role requests (`sase-29t.1.3`) land.** Read the line
as "when this work needs a worker, use these queue settings."

**You were right about planners.** A planner that asks for `worker`
[should not be affected](#changes-i-would-make-to-your-requirements). This needs no special case if the line follows one
rule: **it matches the role a turn was given, never a role it borrowed.** A planner holding 4 units is still a planner.

![Map of a planning session and its epic. The planner and its borrowed worker turn keep the machine's limit of 32. The coder, small phases, lander, and a large phase's coder get the line's limit of 16.](queue_role_kwarg__final-reach.png)

*Every worker follows the line. Planning and borrowing never do. The example is a 32-unit machine where workers weigh 4.*

Builds on [Better agent roles](../worker_role_requests/worker_role_requests__final.md) and
[Can `%queue` cover a whole agent session?](../session_wide_queue_capacity.md)

## Whether it is a good idea

**Yes, mostly because of epics.** These are worker starts on athena, December 17–31:

| Worker | Starts | What can set its limit today |
| --- | ---: | --- |
| Phases that build directly | 575 | The epic's limit, which also slows phases that plan |
| Landers | 111 | The same |
| Coders started inside an epic | 55 | **Nothing** |
| Coders from your own plans | 132 | The approval panel |

- **85% of worker starts are inside epics.** A version that covered only the session would miss most of them.
- **The line you type now limits the wrong turn.** `%q:6 #plan` makes the *planner* wait, then its coder runs with no
  limit. Of 26 sessions where a limited planner led to a coder, 19 of the coders had none. You would now type
  `%q(6, role=worker) #plan`.
- **Making every limit last all session would be worse.** 43 epics came from planners with a `1.5x` limit. Passing it on
  would have let 315 of 686 phases and landers go past the machine's limit.

**It isn't urgent.** You approved all 132 of your own plans by hand, so the panel already covers those. You have also
rarely limited an epic's workers. Expect more use once `0.75x` is live and some tasks need an exception.

## Changes I would make to your requirements

| # | You asked for | I would build | Why |
| :---: | --- | --- | --- |
| 1 | The session "and/or" its epic | One line covers both, with no `scope=` | An approved plan becomes a coder or an epic, so there is nothing to choose. |
| 2 | The epic that the session creates | **Epics created inside that epic too** | 29 of 107 epics were created by another epic's phase or lander. Stopping early would silently drop your limit. |
| 3 | Requests keep their capacity | Requests ignore the **whole line**, including its weight and priority | You called 1 → 4 a "capacity upgrade", which SASE calls weight. Both should stay out of it. |
| 4 | A kwarg for workers | It works for any role, and for capacity, priority, and weight | It is the same code, and refusing `p=` would be surprising. |
| 5 | Nothing about swarms | **A role line before a swarm reaches every member** | Today it reaches only the first researcher, never the planner. |
| 6 | Nothing about approval | A value typed when approving wins, **and for an epic it also reaches coders started inside it** | It is your later choice. Today those coders ignore the epic's limit. |

## How it behaves

### Which value wins

Capacity, priority, and weight are each looked up separately. The first match wins:

1. Your edit of a queued agent (`w`), or the approval panel
2. A plain `%queue` in that turn's own prompt
3. **The role line (new)**
4. `roles:` in your config, then the project's
5. The default

One existing rule stays: a turn with the same role as the turn before it keeps that turn's weight.

### What each line does

| You write | Result |
| --- | --- |
| `%q:10 %q(20, role=worker)` | 10 for this launch, 20 for its workers |
| `%q(0.5x, p=20, role=worker)` | Workers wait for half the machine and let others go first |
| `%q(1.5x, role=worker)` | Workers may go past the machine's limit, like any typed limit |
| `%q(20, role=worker) %q(p=5, role=worker)` | The two combine |
| `%q(20, role=worker) %q(30, role=worker)` | Refused: the same value is set twice |
| `%q(role=worker)` | Refused: nothing to set. Points to `%role:worker`. |
| `%q(20, role=wroker)` | Refused, with the project's roles listed |
| A role line on a `%proc` | Refused: a proc has no role |

### Two limits to document

- **An agent launched without a plan is `default`, not `worker`.** `%q(20, role=worker) fix the typo` does nothing unless
  that session later gets a coder. Use `%q:20` there.
- **Where workers weigh 1, an auto-approved coder keeps its planner's slot and never queues.** A limit can't affect it. The
  configured `0.75x` already works this way.

## What you see

![Mock of four views: a planner with a saved worker limit, the same planner borrowing worker at the machine limit, a queued coder using the limit of 16, and the approval panel's defaults](queue_role_kwarg__final-mock.png)

*The planner's extra line confirms the setting before any worker exists. This is a mock, not a screenshot.*

- **No new badge, status, or notification.** Agents without a role line look exactly as they do today.
- **Hide the `worker turns:` line while a planner is borrowing,** so "worker" never means two things in one panel.
- **The editor completes `role=`** with the project's roles.

## Questions for you

| # | Question | My default |
| :---: | --- | --- |
| 1 | You turn athena down to 2 to pause workers. Should a worker with a typed `0.5x` still start when the machine is idle? Today it does, but one with the configured `0.75x` doesn't. | Leave it, so typed limits all work the same way. If it bothers you, fix `1x` and below for every `%queue` line, not just role lines. |
| 2 | Should a limit typed in the approval panel for an epic also reach coders started inside it ([change 6](#changes-i-would-make-to-your-requirements))? | Yes |

## Where the four reports disagreed

[All four](#what-i-checked) said to build it and to keep requests separate.

| Question | Options | My choice |
| --- | --- | --- |
| Add `scope=session\|epic\|both`? | Yes (cdx), no (cld, grk, gem) | **No.** Add it later if you ever need two different numbers. |
| Do nested epics follow the line? | Yes (cld, gem), no (cdx, grk) | **Yes.** They are 27% of epics. |
| Does a request use the line's weight? | Yes (gem), no (cdx, cld, grk) | **No.** It goes against your note. |
| How does the line reach an epic? | Saved on the epic's bead (cdx), as a plain limit on each worker (grk), as the same line in every prompt (cld, gem) | **The same line in every prompt.** Each turn checks its own role, and restarts keep it. No bead change is needed. |
| Must a coder queue again if its weight didn't change? | Yes (gem), no (cdx) | **No.** Role settings don't do this either. Change both together or neither. |
| May `0.5x` start a worker on a machine turned down below 4? | No (gem), yes, like any typed limit (cdx, cld, grk) | **Yes for now.** See [question 1](#questions-for-you). |

## What the build must get right

| # | Risk | Fix | [Checked](#what-i-checked) |
| :---: | --- | --- | :---: |
| 1 | **A borrowed turn saved as `worker` breaks the next coder.** The coder looks like "same role", so it skips the queue and the line. | `sase-29t.1.3` must keep `agent_role` as `planner` and restore its weight. **It is being built now, so check this first.** | Tested |
| 2 | **Text before a swarm reaches only its first member,** in prompts and in Bob tasks. | Copy role lines, and only role lines, to every member. | Tested |
| 3 | **Editing a queued agent deletes its other `%queue` lines.** Setting `%q:10 %q(p=5)` to 3 also removed `p=5`. | Rewrite plain lines and keep role lines. | Tested |
| 4 | **Clearing a limit with `w` doesn't last.** The next check brings it back. | Fix `sase-25u` in the same epic. | Tested |
| 5 | **Merging the line into `roles:` would cap it** at the machine's limit, so `1.5x` would stop working. | Keep it as its own step in the lookup. | From cld |
| 6 | **A `role=default` line would leak** to roles with no limit of their own. | Match role names exactly. | From cld |
| 7 | **Coders read capacity only from their own prompt,** and each kind of turn copies its own list of saved fields. | Look up the saved line there, and test each path. | Read |
| 8 | **An older `sase-core` drops the new field silently** when it rebuilds a prompt. | Move the core pin first, and refuse the launch if core lacks support. | From cdx |

## Recommended solution

**One epic, two phases, after `sase-29t.1.2` and `sase-29t.1.3` land.**

### Phase 1: the line works in a session

- **Parse it in `sase-core`** (`queue_directive.rs`). Return the plain values plus one set per role. Reuse `%role`'s name
  check. Update the typed launch records, the formatter, and the editor's keyword list.
- **Add the lookup step in `sase-core`** (`runner_capacity/role_weight.rs`). It returns each value and where it came from.
  Skip the step for a turn that has a `role_grant`.
- **Save it** in `agent_meta.json`, and copy it to every later turn, monitor, gate, restart, retry, and hijack:

  ```json
  "queue_roles": { "worker": { "queue_capacity_multiplier": 0.5 } }
  ```

- **Use it** where turns ask for units: `run_agent_wait_slots.py` and `run_agent_successor_admission.py`.
- **Send it to every swarm member:** `macro_swarm.py` and `work_sase_swarm.py`.
- **Show it** in the `Queue:` field for planners and workers. Fix [risks 3 and 4](#what-the-build-must-get-right).

### Phase 2: the line reaches epics

- **Write the line into every phase and lander prompt** (`work_prompt.py`). That also carries it to later coders and nested
  epics.
- **Add `-q/--queue` to `sase bead work`,** as in `-q '0.5x, role=worker'`, so the saved launch command and the printed
  resume command keep it. `-q` is free.
- **Approval panel:** show the line's values as defaults. For an epic, write a typed value both as a plain line and as a
  worker line.
- **Docs:** `directive-launch.md`, `runner-slots.md`, `bead-work.md`, and the `%queue` row in the macros memory note, which
  needs your approval.

### Tests that should block release

1. A planner with `%q(0.5x, p=20, w=2, role=worker)` asks for `worker`. It gets 4 units, the whole-machine limit, and
   normal priority, both at once and after waiting.
2. That planner's coder then queues again and uses `0.5x`, priority 20, and weight 2.
3. In an epic, small phases and the lander use the line. A large phase uses it only once it codes. A nested epic uses it
   too.
4. The line survives a question, a monitor, a restart, and a `w` edit.
5. A role line before `#research_swarm(plan=true)`, and one in a Bob task, both reach the planner's coder.

### Left out on purpose

- **Carrying plain limits to later turns** (`sase-11g`). If you fix that, stop at a change of role, or the
  [`1.5x` problem above](#whether-it-is-a-good-idea) comes back.
- **An `r=` alias, several roles in one line, and priority in `roles:`.** None is needed yet.

**If you don't build it,** keep using the approval panel. It misses only the 55 coders started inside epics.

## What I checked

Code is `sase` at `2dfe2721c2` and `sase-core` at `c8457d30`. I changed no SASE code or settings.

- **"Tested"** means I ran SASE's real functions on made-up input, using the installed build. **"Read"** means I only read
  the code. **"From"** names the report that tested it.
- **Counts** come from 3,524 saved turns on athena, leaving out this swarm. Landers and epic coders were matched by agent
  name and saved bead ID. The cld report counted separately and got similar numbers.
- **`request_limit`:** the approved plan still prints the option you rejected. Your recorded choice on `sase-29t.1` is the
  whole machine, and this report uses that.
- **Not checked:** apollo, hypnos, a live run, or the unfinished `sase-29t.1.3` code. `role=` isn't built, so its behavior
  here is a design.
- **Source reports:** [cdx](queue_role_kwarg__cdx.md) has the most on crash safety,
  [gem](queue_role_kwarg__gem.md) has the fullest file list, and [cld](queue_role_kwarg__cld.md) and
  [grk](queue_role_kwarg__grk.md) are the shortest. After moving cld, I updated its two relative links.
