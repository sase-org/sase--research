# Can `%queue` cover a whole agent session?

> **Research query:** Is there any way to specify that an entire agent session should use a particular
> capacity and/or weight configured via the `%queue` directive? If so, how? If not, how should it be designed?

## Answer

**Weight: yes, today. Capacity: no.** Put `%q(w=0.3)` in the first prompt and every later turn keeps that
weight. A capacity such as `%q(1.5x)` only decides when the first turn starts. If the session later has to
queue again, that turn uses the normal machine limit.

| `%queue` field | First turn | Later turns that queue again |
| --- | :---: | :---: |
| `weight` / `w` | ✅ applies | ✅ inherited |
| `capacity` (`9`, `1.5x`) | ✅ applies | ❌ dropped |
| `priority` / `p` | ✅ applies | ❌ dropped |

**Recommendation:** make capacity and priority inherit the way weight already does, with no new syntax.

## When losing it matters

A session keeps one slot while it runs, so most later turns never queue and lose nothing. The loss shows up
when the session gives its slot back.

```mermaid
---
title: "When does a session's capacity still count?"
accTitle: "Session capacity after the first turn"
accDescr: "Later turns keep the slot in the same process or while a monitor holds it. After a human gate, question, or zero-weight wait they queue again with weight but without capacity or priority."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 22
    wrappingWidth: 240
---
flowchart TD
  A["`**First turn queues**<br/>%q(1.5x, p=20, w=0.3)`"]
  B["`**Turn 1 runs**<br/>holds the session's slot`"]
  Q{{"`**Was the slot released?**`"}}
  K["`**Next turn starts at once**<br/>nothing to queue for`"]
  R["`**Next turn queues again**<br/>weight 0.3 kept`"]
  L["`**Capacity 1.5x and priority 20 lost**<br/>global limit applies`"]
  A -->|"all three fields apply"| B
  B --> Q
  Q -->|"No: pipe, %auto plan,<br/>normal monitor"| K
  Q -->|"Yes: human gate, question,<br/>-w 0 wait"| R
  R --> L
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class A,B,Q focus
  class K outcome
  class R,L risk
```

*The session's capacity is lost only when it releases its slot, which is what waiting on you does.*

I ran SASE's real admission code on three cases. Dropping capacity goes wrong in both directions:

| Case | Capacity kept | Capacity dropped (today) |
| --- | --- | --- |
| **Raised limit:** `%q(1.5x, w=0.3)`, limit 1, others using 0.9 | Starts | ⏳ Stuck in the queue |
| **Run alone:** `%q:1`, limit 10, others using 3 | Waits its turn | ⚠️ Starts beside other work |
| **Slot still held:** `w=0.3`, limit 1, others using 0.9 | Not run | Starts |

## What you can do today

- **Weight:** set `%q(w=…)` on the first prompt. Nothing else is needed.
- **Avoid the second queue:** use `%auto`, so an approved plan continues in the same slot.
- **Fix a stuck follow-up:** select the queued turn, press `w`, and set its capacity.
- **Start the next turn yourself:** put the capacity in that prompt, as in
  `%id(next, session=<parent>) %q(1.5x)`.

## Recommended design

Treat `%queue` as describing the session. Settle each field separately, in this order:

```mermaid
---
title: "Proposed: where does each queue field come from?"
accTitle: "Proposed queue field resolution"
accDescr: "For capacity, priority and weight separately: a live edit wins, then this turn's prompt, then the previous turn, then the default. Only the previous-turn step is new for capacity and priority."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 30
    wrappingWidth: 240
---
flowchart TD
  E{{"`**Edited while queued?**`"}}
  P{{"`**Set in this prompt?**`"}}
  V{{"`**Set on previous turn?**`"}}
  D["`**Default**<br/>global limit, p10, w1`"]
  E1["`**Use the edit**<br/>w key in the TUI`"]
  P1["`**Use the prompt**<br/>%q in this turn`"]
  V1["`**Inherit it**<br/>new for capacity and priority`"]
  E -->|Yes| E1
  E -->|No| P
  P -->|Yes| P1
  P -->|No| V
  V -.->|"Yes (proposed)"| V1
  V -->|No| D
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class E,P,V decision
  class V1 outcome
  class V1 proposed
  class E1,P1,D muted
```

*Only one step is new: capacity and priority fall back to the previous turn before the default.*

- **Copy the setting, not the number.** `1.5x` stays `1.5x`, so it still follows changes to the machine limit.
- **Treat `9` and `1.5x` as one field.** Setting either one replaces the other.
- **Use `%q:1x` to go back to normal.** It already parses and means "the current limit".
- **Carry edits forward.** A capacity changed with `w` should reach later turns too. Fix
  [`sase-25u`](https://github.com/sase-org/sase--beads/blob/main/pages/sase-25u/README.md) with this work:
  today, clearing a queued agent's capacity is undone at the next check.
- **Show where it came from.** Mark an inherited `c1.5x` badge as inherited, so a waiting turn explains itself.

**The one behavior to accept:** a `%q:1` session would wait for an empty machine again after each approval.
That matches "this session runs alone", but it can wait a long time on a busy machine. If that hurts, add
`scope=turn` then, not now.

### Options I rejected

| Option | Why not |
| --- | --- |
| `%queue(9, scope=session)` | Weight is already session-wide, so one directive would have two different defaults. |
| Add a `%queue` line to each follow-up prompt | Every launch path must remember to do it. Monitors do, but build the line from a record that lacks capacity. |
| Raise the machine limit | It affects every agent, not one session. |

`%auto` had the same problem. It moved from re-added prompt text to inheritance in
[`sase-1ip.5`](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1ip/sase-1ip.5.md), so this follows
an existing pattern.

## What to change

The gap is already tracked in
[`sase-11g`](https://github.com/sase-org/sase--beads/blob/main/pages/sase-11g/README.md), whose `%queue` half is
still open. I added this evidence there instead of filing a new bead.

| # | Change | Where |
| :---: | --- | --- |
| 1 | Add one inheritance rule for all queue fields | `sase-core`: `queue_directive.rs` |
| 2 | Copy the fields to the next turn's record | `run_agent_helpers_artifacts.py:319` |
| 3 | Do the same for turns that start a new process | `run_agent_directive_metadata_build.py:491`, `run_agent_directive_metadata_preserved.py:126` |
| 4 | Read capacity and priority from the record, not only the prompt | `run_agent_directives_extract.py:310-312` |
| 5 | Give the gate's own slot request the same values | `gate_turn/log.py:275` |
| 6 | Update the badge and the docs | TUI queue badge, `directive-launch.md`, `monitors.md` |

Step 4 is the root of it: weight is read from the turn's saved record, while capacity and priority are read only
from that turn's prompt.

**The docs already promise part of this.** `monitors.md:669-671` says monitor follow-ups carry "any recorded
priority or capacity". They never receive any, because the monitor's own record holds only the weight. Existing
tests miss it because they use hand-written records.

## What I checked

Code is `sase` at `6a93a0a226` and `sase-core` at `542a5e41`.

- **Real functions, throwaway home directory.** Starting from `%q(1.5x, p=20, w=0.3)`, a monitor follow-up gets
  `%queue(weight=0.3)`. With the missing fields copied in memory, it gets
  `%queue(capacity=1.5x, priority=20, weight=0.3)`.
- **Saved agent records on one Mac (257).** Five sessions set a capacity, and all 10 of their later turns lost it.
  Two of those started in a new process and so went through admission again. Weight survived in all 9 later model
  turns.
- **Not checked:** records on the other machines, or a full live session. The design is not built; only the
  monitor part of step 2 was tried, in memory.
