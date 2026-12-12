# Diagram proposals: Escalation floors: below-floor questions, plans, and stranded work go to a stronger model before Bryan

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/escalation_floors/escalation_floors__final.md
producer: research.6f.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 2 of 2 Mermaid diagrams"
```

## staged-conversion

```yaml
anchor: |-
  before gate side effects: ask the policy. Below floor with an available target
question: |-
  How does a below-floor request become one successor without publishing its human gate?
illustrates: |-
  Stage-time conversion replaces the validated question or plan gate record with one pipe-kind record, and host adoption after `/sase_final` lets the successor take over before any later gate.
caption: Below-floor requests with an available target reserve a successor; adoption follows finalization, and only that successor can later stage the human gate.
review: "735x740 px, fit 88.8%; question, source trace and visual checks passed; 1 visual revision, 1 syntax repair"
```

```mermaid
---
title: "Proposed: when is a gate replaced by a successor?"
config:
  sequence:
    actorMargin: 25
    width: 120
    height: 48
    diagramMarginX: 10
    messageMargin: 24
    mirrorActors: false
---
sequenceDiagram
  autonumber
  participant ROOT as Below-floor<br/>root
  participant CLI as Question / plan<br/>CLI
  participant HOST as Host
  participant SUCC as Floor<br/>successor
  ROOT->>CLI: Submit questions<br/>or plan
  Note over CLI: Validate, then ask<br/>floor policy
  Note over CLI: Replace gate with pipe<br/>reuse one reservation
  CLI-->>ROOT: Staged escalation<br/>no human gate
  ROOT->>HOST: Finish with /sase_final
  HOST-->>SUCC: Adopt successor<br/>carry payload + lineage
  Note over SUCC: Take over work<br/>respect consent
  opt Human boundary still needed
    SUCC->>CLI: Re-ask or re-propose<br/>at the floor
    Note over CLI: Normal gate path
  end
```

## recovery-alert-lifecycle

```yaml
anchor: |-
  `wait_checks` learns to hold its stranded alert while a
question: |-
  When may stranded recovery hold the alert, and when must it restore it?
illustrates: |-
  A ledgered attempt holds the stranded alert while reserved or active, and either launch failure or disappearance or stranding again restores human visibility without another automatic attempt in that episode.
caption: A ledgered recovery holds the stranded alert; launch failure, disappearance, or another strand restores human visibility without a second automatic attempt.
review: "508.875x718 px, fit 100.0%; question, source trace and visual checks passed; 0 visual revisions"
```

```mermaid
---
title: "Proposed: when does a stranded alert return?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 220
---
flowchart TD
  ELIG["`**Eligible strand**<br/>New kept/unclosed episode`"]
  RESERVED["`**Recovery reserved**<br/>Stranded alert held`"]
  ACTIVE["`**Recovery active**<br/>Stranded alert held`"]
  HUMAN["`**Stranded alert visible**<br/>No second automatic attempt`"]
  DONE["`**Episode finished**<br/>Work complete`"]
  ELIG -.->|"reserve once in ledger"| RESERVED
  RESERVED -.->|"launch succeeds"| ACTIVE
  RESERVED -.->|"launch fails"| HUMAN
  ACTIVE -.->|"disappears or strands again"| HUMAN
  ACTIVE -.->|"finishes episode"| DONE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class ELIG,RESERVED,ACTIVE focus
  class HUMAN risk
  class DONE outcome
  class ELIG,RESERVED,ACTIVE,HUMAN,DONE proposed
```
