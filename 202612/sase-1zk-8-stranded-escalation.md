# Will `sase-1zk.8` escalate to `@xlarge`?

**No. SASE is checking the planner’s model.** The code turn ran on `@medium`, but
SASE treats the planner as the last turn and ranks it at `@xlarge`. That blocks
both automatic recovery and the manual **Escalate** action. Waiting longer won’t
change the decision while these records and settings stay the same.

## How the planner won the tie

| Dec 16, 2026 · EST | What happened |
| --- | --- |
| 18:06 → 18:12 | The Codex planner started first. The Muse coder took over after plan approval. |
| 18:48 → 18:50 | The coder chose `keep` for [phase 8](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1zk/sase-1zk.8.md). SASE committed [the atomic writer changes](https://github.com/sase-org/sase/commit/e70e3e933547e4eecaf2ec50ba43072dc8e1e37a). |
| 18:52:03.688101 | SASE [copied the coder’s finish time](https://github.com/sase-org/sase/blob/e70e3e933547e4eecaf2ec50ba43072dc8e1e37a/src/sase/axe/run_agent_exec_finalize.py#L211-L227) to the plan record. Both now show the exact same time. |
| 19:06 | Recovery was enabled. The two-minute grace period had passed. No successor was queued or running, and phase 9 was waiting on phase 8. |

The [tie-breaker](https://github.com/sase-org/sase-core/blob/45f8d41f349968c5659db114627906a1f5cfd12e/crates/sase_core/src/stranded_work/classify.rs#L97-L109)
takes the alphabetically later name, so `--plan` beats `--code`. The planner
requested `@large`, but its actual model and effort, `codex/gpt-6.3-astra@xhigh`,
also [match the requirements](https://github.com/sase-org/sase-core/blob/45f8d41f349968c5659db114627906a1f5cfd12e/crates/sase_core/src/capability_rung/rank.rs#L163-L259)
for `@xlarge`. The [eligibility check](https://github.com/sase-org/sase-core/blob/45f8d41f349968c5659db114627906a1f5cfd12e/crates/sase_core/src/escalation_incident/eligibility.rs#L155-L168)
returned `at_or_above_floor`.

```mermaid
---
title: "Why does SASE skip recovery for phase 8?"
accDescr: "A tie selects the planner at xlarge. In a replay with the plan timestamp one millisecond earlier, the coder at medium qualifies for recovery."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 38
    wrappingWidth: 260
---
flowchart TD
  Q{{"`**Which turn counts as last?**`"}}
  P["`**Plan wins by name**<br/>Codex · ranked @xlarge`"]
  C["`**Code finishes last**<br/>Muse · ranked @medium`"]
  S["`**Recovery skipped**<br/>Already at @xlarge`"]
  E["`**Recovery eligible**<br/>Below @xlarge`"]
  Q ==>|"Actual · tied times"| P
  Q -.->|"Replay · 1 ms gap"| C
  P --> S
  C -.-> E
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class Q,P,C focus
  class S risk
  class E outcome
  class C,E proposed
```

*Moving only the planner’s finish time back 1 ms in memory revealed the coder’s
`keep` decision and changed the result from `unclosed` and skipped to `kept` and
eligible for `@xlarge`. The replay launched nothing.*

## What would unblock phase 9?

Resume verification of the existing commit. SASE stopped check
`6d7cbdaa90fa42c35b1db8b3a3933370` during scoped tests, so confirm the result
before closing phase 8. To prevent a repeat, use the actual final turn for both
the [bead action](https://github.com/sase-org/sase/blob/e70e3e933547e4eecaf2ec50ba43072dc8e1e37a/src/sase/bead/_stranded_facts_beads.py#L143-L164)
and the model when the session root copies its finish time.

<details>
<summary>Evidence from athena</summary>

[Completed session](https://github.com/sase-org/sase--agents/blob/main/sessions/bbugyi200.athena.sase-1zk.8.md)
records under `~/.sase/projects/gh_sase-org__sase/artifacts/ace-run/202612/16/`
include `agent_meta.json` and `done.json` for plan `20261216103838` and code
`20261216181203`, plus the coder’s `final_submission.json`.

The 19:06 EST snapshot used `sase agent list -j`, `sase axe job list -j`,
`sase tool show` and the installed eligibility functions with the live policy.
`~/.sase/escalation_incidents/ledger.json` contained no incident for this phase.

</details>
