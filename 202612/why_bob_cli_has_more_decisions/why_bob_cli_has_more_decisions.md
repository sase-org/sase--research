# Why does bob-cli have 3.6× as many decision records as sase?

> **Research query:** Why does the bob-cli project have so many more `decisions` memory
> strands than this project (sase)?

_Checked 2026-12-09 against sase `4cb2ec9d0c`, bob-cli `e2cfb1cb`, and both plans
sidecars (sase `2939e92d3`, bob-cli `3c0335b2`). Follows
`research:202612/decisions_strand_edits_sase_vs_bob_cli/decisions_strand_edits_sase_vs_bob_cli.md`._

## Short answer

The gap doesn't come from different rules, an older web, or more planning. It comes from
how often each project's plans write memory, and from how often Bob's rules change.

| Ruled out                | Evidence                                                                                                                                   |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Different rules          | Both projects use the same global `/sase_plan` and `/sase_memory_write` skills, the same "design decision → decision record" docs route, and the same immutability sentence. |
| An older web             | bob-cli's web is **5 weeks younger** (launched Sep 30; sase's launched Aug 24).                                                             |
| More planning            | After launch, both wrote about 1,500 plans: sase ≥1,478 (Sep–Dec), bob-cli 1,559 (Oct–Dec).                                                |
| Records split elsewhere  | `sase-core`, `sase-github`, `sase-telegram`, and `sase-nvim` have no decisions webs of their own. Neither web has ever deleted a record. |

What does differ:

1. **bob-cli plans write memory about 3× as often.** Both projects' plans offer Bryan
   design choices at the same rate (29% vs 30%). But bob-cli plans offer 46 memory edits
   per 100 plans to sase's 14, and that becomes **7.1 new records per 100 plans versus
   1.2**.
2. **Bob's rules keep changing, and each change needs a new record.** Both webs forbid
   editing an accepted record, so a changed rule needs a successor record. **64 of
   bob-cli's 116 records supersede an older one** (in whole or part). In sase, 9 of 32 do.
3. **Bryan's planning moved to bob-cli.** sase plans fell from 953 in August to 209 in
   November, while bob-cli rose to 733. Since Oct 1, sase has added **8** records and
   bob-cli **111**.

## The gap opened in October

![Cumulative decision records in each web, and plans written per month](records_and_plans_timeline.png)

_Figure 1. sase's web grew during its busiest planning months and then flattened.
bob-cli's grew steadily once its planning ramped up. Even in August–September, when sase
wrote far more plans than bob-cli ever has, sase added only 24 records._

| Per month                 |  Aug |  Sep |  Oct |  Nov | Dec 1–9 |
| ------------------------- | ---: | ---: | ---: | ---: | ------: |
| sase plans                |  953 |  807 |  431 |  209 |      31 |
| sase records added        |    9 |   15 |    6 |    2 |       0 |
| bob-cli plans             |  109 |  112 |  668 |  733 |     158 |
| bob-cli records added     |    0 |    5 |   41 |   43 |      27 |

## Where the gap opens: memory writes per plan

![Per-100-plan rates for design choices, memory edits, decisions-web edits, and new records](per_100_plans.png)

_Figure 2. Both projects' plans present design choices equally often. The gap opens at
the next step: bob-cli plans are far more likely to also update memory, the decisions
web included._

Two more numbers show the same pattern:

- **Offers to mint a new record.** For the plans with machine-readable decision files,
  bob-cli plans offered a new record **99 times**, and Bryan accepted 45. sase plans
  offered one **6 times**, and Bryan accepted 2. He accepts at a similar rate in both
  projects, so the difference is in how often plans make the offer.
- **Plans are where records come from.** In bob-cli, 77 of 116 records trace to an
  accepted plan memory decision that names them. In sase, 10 of 32 do; most of sase's
  records predate plan memory decisions and were written during plan or epic work.

## Why bob-cli plans keep minting records

**Bob has many small rules that users touch, and each one fits a decision record.** Its
records cover six product areas: capture and the Pomodoro clock (30), albums, cards, and
vault structure (21), the review walk (20), calendar sync (18), tasks and projects (16),
and references (7). Typical examples are `q-and-ctrl-bracket-mirror-esc`,
`capture-percent-o-writes-off`, and `ctrl-enter-leaves-pre`. Each has real rejected
alternatives, which is the shape a record asks for. sase's 32 records instead cover
platform architecture: the agent turn lifecycle, the memory system, and verification
tooling. The descriptors frame the webs differently too. sase's says _"Architectural
decision records."_ bob-cli's says _"architecture and **policy** decisions"_ and lists
eight governed product domains. That wording admits user-experience rules.

**The loop compounds.** Planners read the roster before planning, and bob-cli plans cite
a decision record 39% of the time (sase: 16%). A rule that changes later produces a
successor record rather than an edit:

```mermaid
---
title: "Why does bob-cli's record count compound?"
accTitle: "The bob-cli decision-record loop"
accDescr: "A plan that changes a Bob behavior rule offers a decision_record toggle; an accepted toggle mints an immutable record; when the rule changes again a successor record is written; both grow the roster, which planners then cite."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TD
  PLAN["`**Plan changes a Bob rule**<br/>a key, a capture syntax, a sync`"]
  REC["`**New record minted**<br/>immutable once accepted`"]
  SUCC["`**Successor record written**<br/>64 of 116 supersede another`"]
  ROSTER["`**Roster grows**<br/>116 records today`"]
  PLAN ==>|"offers a decision_record toggle<br/>(Bryan accepts ~half)"| REC
  REC -->|"rule changes again"| SUCC
  REC -->|"adds to"| ROSTER
  SUCC -->|"adds to"| ROSTER
  ROSTER -.->|"likely: planners cite<br/>it and copy its grain"| PLAN
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  class PLAN focus
  class REC,ROSTER outcome
  class SUCC decision
```

_Figure 3. Every accepted offer adds a record, and every later change to that rule adds
another. The dashed edge is an inference: the roster's fine-grained precedent likely
makes planners more willing to offer records of the same size._

| Supersession | sase | bob-cli |
| --- | ---: | ---: |
| Records today | 32 | 116 |
| Superseded in whole or part | 9 | 43 |
| Supersede another record | 9 | 64 |

## What it means

- **Neither count is wrong.** Both webs follow the same rule. bob-cli's is larger because
  Bob is a product made of many user-visible contracts that are still changing.
- **bob-cli is the one paying the cost.** Its roster already forced
  `decisions:rosters-load-on-demand`: at 25.6 KB, it took 69% of bob-cli's agent bundle.
  It grew by about 40 records a month in October and November, and 43 of its records are now superseded in
  whole or part.
- **If you want the projects closer together,** the lever is the plan step, not
  configuration. A sase planner could offer a `decision_record` toggle whenever a plan
  settles a design choice (29% of sase plans include one). Or bob-cli could raise its bar
  so that keymap-level rules live in reference docs. Its descriptor already says _"a
  record is not … a keymap."_

## Method

- **Records:** `git log --diff-filter=A -- sase/memory/decisions` in each repo. Neither
  repo has ever deleted a record.
- **Plans:** `tier:` plan files in each plans sidecar's `<YYYYMM>/` folder. I used the
  folder month instead of the git add date because sase commit `4a7b546c5` (Sep 9)
  backfilled about 380 older plans at once.
- **Per-plan rates (Figure 2):** the 202610–202612 folders, which hold 671 sase and 1,559
  bob-cli plans. "Design choice" means a `decisions:` entry with `choices` and no
  `memory`. "Memory edits" counts selectors in memory decisions. "New records added"
  counts every route, not only plans.
- **New-record offers:** a memory selector whose `.plan-decisions.json` reports
  `exists: false`. Only 178 sase and 531 bob-cli plans have that file, so 6 and 99 are
  lower bounds.
- **Areas:** grouped by record slug keyword, so the counts are approximate.
- **Supersession:** `metadata.superseded_by` targets in each record's frontmatter.
- **Figures:** `records_and_plans_timeline.py` (data in `records_and_plans_timeline.json`),
  `per_100_plans.py`, and `record_loop.mmd`, which was rendered with mermaid-cli 11.4.2.
