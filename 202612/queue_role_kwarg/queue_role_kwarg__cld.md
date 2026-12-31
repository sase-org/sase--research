# A `role=` kwarg for `%queue`

> **Research query:** What is the best way to add `role=<role>` to `%queue`, so that Bryan can target only the worker
> turns of a session, or of the epic it creates? Is this a good idea?
>
> Builds on [Better agent roles](../worker_role_requests/worker_role_requests__final.md) and
> [Can `%queue` cover a whole agent session?](../session_wide_queue_capacity.md)

## Answer

**Yes, build it, and keep it small.** Treat `%q(20, role=worker)` as a one-session version of your `roles:` settings:
"in this session, and in the epic it creates, workers get a limit of 20."

```text
%q(20, role=worker) #plan Fix the claim race
```

| Turn | What the line does |
| --- | --- |
| The planner | Nothing |
| The planner, after it asks for `worker` | **Nothing. You were right.** |
| The coder, and its later turns | Limit of 20 |
| Epic phases that build directly, and the lander | Limit of 20 |
| A large phase | Nothing while it plans, then a limit of 20 for its coder |

**The rule that keeps this from being a hack:** a role line matches the role a turn was *given*, never a role it
*borrowed*. A planner that gets 4 units is still a planner. Your plan already treats the request as a loan that ends with
the turn, so no special case is needed.

## Is it worth building?

Yes, but the benefit is modest. For most plans it saves you a step at approval. Only coders inside an epic have no other
way to get a limit up front. These are athena's numbers for December 17–31.

| Finding | Count |
| --- | --- |
| Sessions that typed a limit up front, then ran a coder with no limit | 19 of 27 |
| Coder sessions whose plan you approved by hand | 138 of 193 |
| Coder sessions inside an epic, which no typed limit reaches | 55 of 193 |
| Coder sessions since December 29 that had a typed limit | 13 of 41 |
| Epics whose workers had a typed limit | 2 of 112 |
| Epics planned by a swarm's `.plan` agent | 47 of 112 |

- **For your own plans, it is a convenience.** The approval panel can already set a coder's limit. The line lets you decide
  at launch, when you know how urgent the task is, instead of remembering later.
- **Inside epics, it fills a gap.** Large phases and landers start their own coders without asking you, and those coders
  ignore the epic's limit. But you have rarely set a limit on an epic, so the gap has not hurt much yet.
- **`0.75x` will probably raise demand.** Once it is live, each urgent or low-priority task needs a way to be an
  exception.
- **You can wait.** Nothing breaks without this. If other work is more urgent, use the panel until `0.75x` has run for a
  week or two.

## Changes I would make to your requirements

| # | You asked for | I would build | Why |
| :---: | --- | --- | --- |
| 1 | Target the session "and/or" its epic | One line covers both | An approved plan becomes a coder or an epic, so there is nothing to choose. |
| 2 | Capacity for workers | Capacity, priority, and weight, for any role | It is the same code, and refusing `p=` or `w=` would be surprising. |
| 3 | Nothing about swarms | **A role line before a swarm reaches every member** | Today, text before `#research_swarm` reaches only the first researcher. Your line would never reach the planner. |
| 4 | Nothing about approval | **A value you type when approving wins** | It is the later, more specific choice. The panel shows the line's value as its default. |
| 5 | Nothing about coders inside an epic | A limit typed for an epic also reaches the coders that its large phases and lander start | Today those coders ignore it. |

Change 3 matters most. I ran `%q:7` in front of `#research_swarm(plan=true)`, and only the codex researcher got it.
Sending a role line to everyone is safe, because researchers never match `worker`.

## How it behaves

**Each value is looked up on its own. The first match wins:**

1. Your edit in the TUI (`w`), or the approval panel
2. A plain `%queue` in that turn's own prompt
3. **The session's role line (new)**
4. `roles:` in your config, then the project's
5. The default

| You write | Result |
| --- | --- |
| `%q:10 %q(20, role=worker)` | 10 for this launch, 20 for its workers |
| `%q(1.5x, role=worker)` | May go above the machine limit, like any typed limit |
| `%q(p=5, w=2, role=worker)` | Workers start sooner and hold 2 units; the limit still comes from `roles:` |
| `%q(20, role=worker) %q(p=5, role=worker)` | The two combine |
| `%q(20, role=worker) %q(30, role=worker)` | Refused: the same value is set twice |
| `%q(role=worker)` | Refused: nothing to set |
| `%q(20, role=wroker)` | Refused, with the project's valid roles listed |
| A role line on a `%proc` | Refused: a proc has no role |

**One trap to explain in the docs:** an agent you launch without a plan has the role `default`, not `worker`. So
`%q(20, role=worker) fix the typo` does nothing unless that session later gets a coder. Use a plain `%q:20` there.

### Role requests

| | Its own role | Role line applies? | Limit used |
| --- | --- | :---: | --- |
| Planner asks for `worker`, granted at once | planner | No | Whole machine |
| Planner asks, and its next turn waits in line | planner | No | Whole machine |
| Its plan is approved and the coder starts | worker | Yes | 20 |

The line's weight is ignored too: a request always asks for the weight in `roles:`. A `role=planner` line still applies
to a planner's normal turns, but not to the borrowed one.

## What you see

No new badge, status, or notification. A waiting coder shows `c20`, exactly as a typed limit does today.

```text
Planner     Queue: holds 1 of the machine's 32 units
                   worker turns: own limit 20

Coder       Queue: #2 of 5 · 4m in queue
                   waiting for 3 units to free up (needs 4, 19 in use, own limit 20)
                   limit set by this session's worker line

Approval    Capacity:  Default · 20 (worker line)
panel       Weight:    Default · 4 (worker)
```

- **The planner's second line matters most.** It confirms, before any worker exists, that the setting was understood.
- **The editor completes `role=`** with the project's roles and their descriptions.

## Other approaches I considered

| Option | Verdict | Why |
| --- | :---: | --- |
| **A role line saved with the session** | ✅ | One lookup rule, and it survives gates, monitors, and restarts |
| Make every plain `%q` last for the whole session | ❌ | A planner's `%q:1` would make its coder wait for an empty machine. You cancelled this idea before. |
| `scope=session` or `scope=epic` | ❌ | It says how long, not who. The planner would still be included. |
| `%role:worker(capacity=20)` | ❌ | `%role` says what *this* prompt is. This would make it also mean "someone later". |
| Only use the approval panel | ❌ | It can't reach coders inside an epic, and you have to remember it at approval. This is the fallback if you don't build. |
| Paste the line into each follow-up prompt | ❌ | Every launch path must remember to. That is how limits get lost today. |

## What the build must get right

| # | Risk | Fix | Checked |
| :---: | --- | --- | :---: |
| 1 | **Merging the line into `roles:` would cap it.** At 32 of 32 units, a typed `1.5x` starts, but the same value as a role setting is blocked. | Treat the line as typed, not as a role setting. | Tested |
| 2 | **A `role=default` line would leak** to every role that has no limit of its own. | Match role names exactly. | Tested |
| 3 | **Editing the queue deletes other `%queue` lines.** Changing `%q:10` to 3 also removed a separate `%q(p=5)`. | Rewrite only plain lines, and keep role lines. | Tested |
| 4 | **A borrowed role could be mistaken for a real one.** If the granted turn is saved as `worker`, the coder after it looks like "same role" and skips the queue and the line. | Match on the role the turn goes back to. | Read |
| 5 | **Coders read capacity only from their own prompt.** | Look up the saved line before the `roles:` default. | Read |
| 6 | **The saved line can be dropped between turns.** Each path copies its own list of fields. | Copy it in every path, with one test per path. | Read |

The weight and limit lookup itself needs no new rule. With the line laid over `roles:`, today's resolver left the planner
alone, gave the coder a limit of 20, and kept 20 for the coder's next turn.

## Recommended solution

**One small epic, started after `sase-29t.1.2` (`%role`) and `sase-29t.1.3` (role requests) land.** It needs the first
one's role-name check and the second one's record of borrowed roles. `sase-29t.1.3` is in progress now, so check how it
saves a borrowed role before planning risk 4.

### Phase 1: the line works in a session

- **Parse it in `sase-core`** (`queue_directive.rs`). Return the plain values plus a `roles` map. Allow each value once
  per role. Update the formatter and the editor's keyword list (`editor/directive/metadata.rs`).
- **Save it** as `queue_roles` in `agent_meta.json`:

  ```json
  "queue_roles": { "worker": { "queue_capacity": 20 } }
  ```

- **Copy it to every later turn:** same-process turns (`run_agent_helpers_artifacts.py`), new-process turns
  (`run_agent_directive_metadata_build.py`), restarts (`run_agent_directive_metadata_preserved.py`), monitors and gates
  (`monitor/member.py`, `gate_turn/member.py`), and relaunches of a coder.
- **Apply it** where a turn asks for units: `run_agent_wait_slots.py` and `run_agent_successor_admission.py`.
- **Keep it** in the prompt rewriters (`_directive_edit_wait.py`), and count it as a queue setting in
  `hijack/recover_target.py`.
- **Send it to every swarm member** (`macro_swarm.py`), as project tags already are.

### Phase 2: the line reaches the epic, and you can see it

- **Write the line into each phase and lander prompt.** One line works for all of them, because each turn checks its own
  role. That also carries it to a large phase's coder and to any child epic.
- **Add `-q/--queue` to `sase bead work`,** such as `--queue '20, role=worker'`, so that the saved launch command and the
  printed resume command keep it.
- **For an epic, a value typed in the panel replaces the line's value** and is written both as a plain line and as a
  worker line.
- **Show it** in the `Queue:` field and the approval panel. Add it to the `%queue` docs and the macros memory note.

### Tests that should block release

1. A planner with a worker line asks for `worker`. It gets the whole-machine limit, both at once and after waiting.
2. After that request, its plan is approved. The coder queues again and uses 20.
3. The plan becomes an epic. Direct phases and the lander use 20, and a large phase uses it only once it codes.
4. The line survives a question, a monitor, a restart, and a `w` edit.
5. `%q(20, role=worker) #research_swarm(plan=true)` reaches the planner's coder.

### Left out on purpose

- **Carrying a plain `%q` to later turns.** That is `sase-11g`. If you fix it, use the same idea: keep the value while the
  role stays the same, and drop it when the role changes.
- **Priority in `roles:`.** No turn in these two weeks set a priority at all.
- **Several roles in one line.** Write two lines.

## Questions for you

| # | Question | My default |
| :---: | --- | --- |
| 1 | May a worker line go above the machine limit, as `%q:40` can? | Yes. You typed it, and `1.5x` is your most common limit. |
| 2 | Should a child epic inherit the line too? | Yes. It is the same work. |

## What I checked

Code is `sase` at `57add0caa5` and `sase-core` at `c8457d30`. I changed no SASE code or settings.

- **"Tested"** means I ran SASE's real functions on made-up input. The lookup and limit checks used the installed build
  (0.20.0), because this checkout's compiled core predates roles. **"Read"** means I only read the code.
- **Counts** come from 3,514 saved turns on athena. They leave out this swarm's own agents. The coder limit in the
  approval panel is only days old, so two-week totals understate how much you would use it.
- **Coders inside an epic** were identified by agent name and saved epic ID.
- **Not checked:** apollo, hypnos, and a live run. `role=` is not built, so its behavior here is a design. I had no access
  to the unfinished `sase-29t.1.3` code.
