# Diagram proposals: Usage Statistics View & `sase stats usage`: Consolidated Design & Architecture

These proposals let the swarm linker choose which figures to publish. Each figure
restates only what the source report says.

```yaml
source: research:202612/usage_stats_view/usage_stats_view__final.md
producer: research.76.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## reset-and-pace

```yaml
anchor: |-
  Burning a full weekly window, resetting, and burning
question: |-
  What counts toward cumulative usage after a reset, and when can SASE estimate pace again?
illustrates: |-
  The proposed calculations count usage across reset cycles but use only the active cycle to estimate pace.
caption: Usage accumulates across resets, while a new pace estimate requires at least 30 minutes and two samples in the active cycle.
review: "654.935×764 px, fit 99.7%. Question and visual checks passed. Both calculations and the sample thresholds are legible. 0 revisions."
```

```mermaid
---
title: "What carries across a reset in the proposed Usage view?"
accTitle: "Cumulative usage and current pace across a reset"
accDescr: "For one window, cumulative usage spans cycles. Pace uses only the active cycle and needs at least 30 minutes and two samples."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 224
---
flowchart TD
  W["`**One allowance window**<br/>Range spans a reset`"]
  B["`**Cumulative usage**<br/>Sum positive changes<br/>within each cycle`"]
  R["`**After each reset**<br/>Include initial usage`"]
  T["`**Example**<br/>100 + 42 = 142<br/>percentage points`"]
  A["`**Current pace**<br/>Use only the active cycle`"]
  Q{{"`**At least 30 minutes**<br/>**and two samples?**`"}}
  P["`**Assess pace**<br/>Use cycle duration`"]
  I["`**Insufficient data**<br/>No pace estimate`"]
  W -.->|"across cycles"| B
  B -.->|"also count"| R
  R -.->|"full cycle then 42%"| T
  W -.->|"since reset"| A
  A -.->|"check evidence"| Q
  Q -.->|"Yes"| P
  Q -.->|"No"| I
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class W,B,R,A focus
  class Q,I decision
  class T,P outcome
  class B,R,T,A,Q,P,I proposed
```

## missing-history

```yaml
anchor: |-
  readers never create, migrate, or prune the store.
question: |-
  How would sase stats usage handle a missing history database versus a failed read?
illustrates: |-
  The proposed command returns a valid report from either the live snapshot alone or a successful history read, and reports store read failures separately.
caption: An absent database or partial coverage yields exit 0, while a store read failure yields exit 1 and a diagnostic on standard error.
review: "688.382×764 px, fit 94.8%. Question and visual checks passed. The two success paths and failure branch are distinct. 0 revisions."
```

```mermaid
---
title: "How would sase stats usage handle missing history?"
accTitle: "Proposed command outcomes for absent or unreadable history"
accDescr: "Missing history yields a live snapshot. Both that and partial coverage are valid. A store read failure sends an error to standard error and exits with code one."
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 20
    wrappingWidth: 205
---
flowchart TD
  DB{{"`**History database present?**`"}}
  NOW["`**Live snapshot only**<br/>Show current allowances`"]
  OPEN["`**Open read-only**<br/>Reject unknown newer schemas`"]
  DATA["`**Snapshot and history**<br/>Partial coverage is valid`"]
  OK["`**Exit 0**<br/>Return the report`"]
  ERR["`**Exit 1**<br/>Send diagnostic to<br/>standard error`"]
  DB -.->|"No"| NOW
  DB -.->|"Yes"| OPEN
  OPEN -.->|"Read succeeds"| DATA
  OPEN -.->|"Store read fails"| ERR
  NOW -.->|"No history yet"| OK
  DATA -.->|"Full or partial"| OK
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class DB,OPEN decision
  class NOW,DATA,OK outcome
  class ERR risk
  class DB,OPEN,NOW,DATA,OK,ERR proposed
```

## window-focus

```yaml
anchor: |-
  drills into the selected provider (defaulting focused window to the window with the lowest in-range
question: |-
  Which window opens first, what changes with j or k, and how do I get back?
illustrates: |-
  The proposed drilldown shows the chart and cycle ledger for either the window with the lowest remaining percentage in range or the headline window on ties.
caption: Enter opens the lowest window, ties favor the headline window, and Backspace restores the selected provider and scroll position.
review: "584.252×938 px, fit 95.2%. Question and visual checks passed. 1 revision moved the decision clear of the heading and shortened the navigation loop."
```

```mermaid
---
title: "Which window would Usage open first?"
accTitle: "Proposed provider selection and return to overview"
accDescr: "Enter opens the window with the lowest remaining percentage in range. Ties use the headline window. Moving between windows updates the chart and ledger. Backspace restores the provider selection and scroll position."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 14
    wrappingWidth: 218
---
flowchart TD
  subgraph OVER["Proposed overview"]
    PROVIDER["`**Select a provider**<br/>j or k changes provider`"]
    RETURN["`**Restore overview**<br/>Keep selection and<br/>scroll position`"]
  end
  TIE{{"`**Tie for lowest % left**<br/>**in range?**`"}}
  subgraph DETAIL["Provider detail"]
    LOW["`**Focus the window**<br/>Least left in range`"]
    HEAD["`**Focus the headline**<br/>Default on ties`"]
    VIEW["`**Chart and cycle ledger**<br/>j or k switches windows<br/>in memory`"]
    LOW -.->|"Show"| VIEW
    HEAD -.->|"Show"| VIEW
  end
  PROVIDER -.->|"Enter"| TIE
  TIE -.->|"No"| LOW
  TIE -.->|"Yes"| HEAD
  VIEW -.->|"Backspace"| RETURN
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class PROVIDER,RETURN focus
  class TIE decision
  class LOW,HEAD,VIEW outcome
  class PROVIDER,RETURN,TIE,LOW,HEAD,VIEW proposed
  style OVER fill:none,stroke:#3B78C2
  style DETAIL fill:none,stroke:#2E7D4F
```
