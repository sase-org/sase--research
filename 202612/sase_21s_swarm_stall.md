# Is the `sase-21s` epic swarm stalled?

_21 December 2026 · 07:41 EST_

**Yes. It is stuck for good, not just running slowly.** Six of the swarm's nine agents
(`.4`–`.8` and `land`) are parked in WAITING. No agent is doing work, and the epic has
had no activity since 20:31 EST yesterday. Phases `.4` and `.7` should have started
about 13 hours ago, when their last dependency bead, `sase-21s.3`, closed as done.
**Nothing will release them on its own.** You need to release them by hand (see
[Unblock it](#unblock-it)). The underlying bug is now filed as **`sase-21w`**.

| Phase           | Bead        | Agent                  | Waiting on                    |
| --------------- | ----------- | ---------------------- | ----------------------------- |
| .1 supersede    | ✓ closed    | ✓ done                 | —                             |
| .2 core key     | ✓ closed    | ✓ session succeeded    | —                             |
| .3 floor        | ✓ closed    | ✗ **session FAILED**   | —                             |
| .4 mirror       | in progress | ⏳ WAITING (pid alive) | .2 ✓, **.3 ✗**                |
| .7 Apollo floor | in progress | ⏳ WAITING (pid alive) | **.3 ✗**                      |
| .5, .6          | in progress | ⏳ WAITING             | .4                            |
| .8 measure      | in progress | ⏳ WAITING             | .5, .6, .7                    |
| land            | in progress | ⏳ WAITING             | all eight, **including .3 ✗** |

```mermaid
---
title: "Where is the sase-21s swarm stuck?"
accTitle: "sase-21s phase dependency graph with live status"
accDescr: "Phases 1 and 2 succeeded. Phase 3's bead is closed but its agent session reads FAILED, which blocks phases 4 and 7 and the land agent; phases 5, 6 and 8 queue behind them."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TD
  P1["`**.1 Settle stale beads**<br/>done 16:22`"]
  P2["`**.2 Core mirror key**<br/>done 17:26`"]
  P3["`**.3 Free-space floor**<br/>bead CLOSED · session FAILED`"]
  P4["`**.4 Bare mirror cache**<br/>WAITING · deps closed 13h+ ago`"]
  P7["`**.7 Apollo floor**<br/>WAITING · dep closed 13h+ ago`"]
  P5["`**.5 Research sidecar**<br/>WAITING on .4`"]
  P6["`**.6 Eviction + default-on**<br/>WAITING on .4`"]
  P8["`**.8 Apollo fan-out**<br/>WAITING on .5 .6 .7`"]
  LAND["`**land**<br/>WAITING on all eight, incl. .3`"]
  P1 --> P3
  P2 --> P4
  P3 --x|"FAILED: never releases"| P4
  P3 --x|"FAILED: never releases"| P7
  P4 --> P5
  P4 --> P6
  P5 --> P8
  P6 --> P8
  P7 --> P8
  P8 --> LAND
  P3 --x|"FAILED"| LAND
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class P1,P2 outcome
  class P3 risk
  class P4,P7,P5,P6,P8,LAND muted
```

_An arrow A → B means B waits for A's agent session to succeed. When several arrows
point at one phase, all of them must succeed. Everything waits, directly or indirectly,
on `.3`'s FAILED session, so nothing below it can move._

## Why it stalled

Each waiter's prompt uses `%w(sase-21s.N, for_epic=false)`. That directive waits on the
phase's **agent session**, not its bead. The `sase-21s.3` bead closed as done, but its
session still settles as **FAILED**:

```mermaid
---
title: "Why does a closed bead read as a failed session?"
accTitle: "How sase-21s.3 ended with a FAILED session"
accDescr: "The phase turn closed its bead, but adopting its staged CI monitor crashed on an import error, so the turn was recorded failed. The re-adopted monitor succeeded but recorded no follow-up agent, so the wait resolver still treats the failed turn as the session verdict."
config:
  sequence:
    actorMargin: 40
    width: 130
    messageMargin: 28
---
sequenceDiagram
  autonumber
  participant T as .3--1 turn
  participant H as SASE host
  participant M as CI monitor
  participant R as Wait resolver
  T->>T: Land 5f802599ca,<br/>close bead (18:29)
  T->>H: Stage CI monitor
  H--xT: Adopt crashes:<br/>ImportError (18:33)
  Note over T: outcome = failed
  H->>M: Owner readopt<br/>(--mon-0)
  M->>M: Master Gate green,<br/>exit 0 (20:23)
  M-->>R: done.json: no<br/>follow-up agent
  Note over R: Supersede rule unmet,<br/>.3--1 stays the verdict:<br/>session FAILED
  R--xR: .4, .7, land<br/>never release
```

_The work itself landed and CI is green. A bookkeeping gap leaves the session's verdict
stuck at "failed"._

1. **A one-off crash marked the turn failed.** When the host tried to adopt the CI
   monitor that `.3--1` had staged, it hit
   `ImportError: cannot import name 'discard_staged_handoff_locked'`. The runner had
   loaded the old `staged_handoff` module before commit `cbe2a4343f` landed in the host
   checkout. In other words, the code changed underneath a running process, and
   `done.json` flags this with `skew_suspect: true`. The symbol exists on master now.
2. **The readopt recovered the monitor but not the verdict.** The owner-approved
   `sase agent readopt` ran the held monitor as `sase-21s.3--mon-0`, and it finished
   green (Master Gate 50695300993). Its `done.json`, however, has no
   `monitor_followup_agent` or `monitor_followup_outcome`. Normal monitors such as
   `sase-21s.3--mon` and `sase-21s.2--mon` record `launched` in that field.
3. **The resolver needs that field.** The function
   `_is_superseded_failed_handoff_turn_member` drops a failed turn only when a monitor
   parented to that turn _launched_ a follow-up agent and that agent is still in the
   session. No such agent exists here, so `sase agent wait sase-21s.3` reports
   `settled: failed` and keeps doing so. Bead `.3` notes #9 and #11 (written by agent
   `tailnet-3a.5.3`) reached the same diagnosis at 20:31 EST and deliberately left the
   swarm alone.

## Timeline (20 Dec, EST)

| Time         | Event                                                                         |
| ------------ | ----------------------------------------------------------------------------- |
| 16:20        | Swarm launched: 9 agents, all phase beads set to in progress                  |
| 16:22        | `.1` done                                                                     |
| 17:26        | `.2` session succeeded, bead closed                                           |
| 18:29        | `.3--1` closes bead `.3` as done (commit 5f802599ca)                          |
| **18:33**    | **Monitor adoption ImportError; `.3--1` outcome = failed**                    |
| ~19:00       | `tailnet-3a.5.3` spots the blocker (note #9)                                  |
| 20:23        | Readopted `--mon-0` reports Master Gate green; session still FAILED           |
| 20:31        | Last epic activity (note #11)                                                 |
| 07:41 (21st) | Still stalled: `.4` and `.7` WAITING ~13 h after their last dependency closed |

## Unblock it

| Step                     | How                                                                             | Why it is safe                                                                                                                         |
| ------------------------ | ------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Release `.4` and `.7` | ACE Agents tab → select the row → `w` (edit wait) → `Ctrl+R` **Run now**        | Every dependency they have is truly done: `.2` succeeded, `.3` is closed with green CI. `.5`, `.6` and `.8` then cascade on their own. |
| 2. Fix `land`'s wait     | Same modal, but **edit the list** to drop `sase-21s.3` and keep the other seven | Do **not** press Run now on `land`: it would start landing before `.4`–`.8` finish.                                                    |
| 3. Fix the root cause    | Triage **`sase-21w`** (bug, large, ready)                                       | It covers this whole class of stall, so the next readopt doesn't trap another swarm.                                                   |

Don't hand-edit `.3--1`'s `done.json` to flip its outcome. It is the runner's record of
the run, and faking a success would hide the bug that `sase-21w` tracks. The manual
release above is the supported way to override a wait.

**Watch items once it moves:**

- `.7` may hit a binding gap. Note #2 on `.3` (17:36 EST) found that the _published_
  `sase-core-rs==0.44.2` lacked `decide_clone_admission`. Check the install channel on
  Apollo before you enable its free-space floor.
- After release, the agents may sit in QUEUED for a while, because 6 runner slots were
  in use when I checked. That is normal admission, not a second stall.

## Evidence

- `sase agent list -a -j` at 07:25 and 07:41 EST: all six waiters WAITING with their
  processes alive (`run_agent_lean_wait.py`, running for 15 h). `.4` waits on `[.2, .3]`
  and `.7` on `[.3]`.
- `sase agent wait sase-21s.2 -j` → `settled: succeeded`.
  `sase agent wait sase-21s.3 -j` → `settled: failed`, with member `sase-21s.3--1`
  `outcome: failed`.
- `.3--1` `done.json` (artifacts `20261220171046`): it contains the ImportError
  traceback, `skew_suspect: true` and `recovery.state: declined`.
- `--mon-0` `done.json` (artifacts `20261220183134`): `outcome: monitored`,
  `monitor_exit_code: 0`, and no `monitor_followup_*` keys.
- Rule source: `src/sase/core/wait_dependency_resolution/_index_entities.py`
  (`_is_superseded_failed_handoff_turn_member`), with
  `SUCCESSFUL_TURN_FOLLOWUP_OUTCOMES = {launched, launched-degraded}` in `_types.py`.
- Filed `sase-21w`, linked to `sase-1sh` (an earlier version of this failure),
  `sase-1v3` (porting the session rollup to sase-core) and `sase-21s.3`.
