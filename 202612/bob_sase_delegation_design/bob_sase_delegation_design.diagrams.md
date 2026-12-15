# Diagram proposals: Bob ↔ SASE delegation: consolidated design research

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/bob_sase_delegation_design/bob_sase_delegation_design__final.md
producer: research.9c.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams; Puppeteer --no-sandbox"
```

## publication-gates

```yaml
anchor: |-
  separate the agent's claim from host-attested facts.
question: |-
  When may an agent claim become a reviewable return?
illustrates: |-
  The proposed close contract, host completion, and delivery checks separate a returned result from failed validation, needs attention, and publication pending.
caption: "Valid evidence and successful host completion permit publication; an offline vault triggers delivery retries, never another agent run."
review: "770.511x780 px, fit 84.7%; question, source, labels, arrows, crossings, and visual checks passed; 0 revisions"
```

```mermaid
---
title: "Proposed: when is a return reviewable?"
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TD
  PROOF{{"`**Close contract valid?**`"}}
  INVALID["`**Validation failed**<br/>No success label`"]
  HOST{{"`**Host completion outcome?**`"}}
  FAILED["`**Needs attention**<br/>Host completion failed`"]
  WRITE{{"`**Vault write succeeds?**`"}}
  PENDING["`**Publication pending**<br/>Evidence stays in SASE`"]
  RETURNED["`**Returned**<br/>Ready for human review`"]
  PROOF -.->|No| INVALID
  PROOF -.->|Yes| HOST
  HOST -.->|Failed| FAILED
  HOST -.->|Succeeded| WRITE
  WRITE -.->|No| PENDING
  WRITE -.->|Yes| RETURNED
  PENDING -.->|Retry delivery only| WRITE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class PROOF,HOST,WRITE decision
  class INVALID,FAILED,PENDING risk
  class RETURNED outcome
  class PROOF,HOST,WRITE,INVALID,FAILED,PENDING,RETURNED proposed
```

## write-isolation

```yaml
anchor: |-
  all status churn lands in a file only the pinned writer touches.
question: |-
  How does the run-note design reduce writes to the task note?
illustrates: |-
  The proposed wire and run note move all status churn into the pinned-writer file while limiting task-note writes to pickup and return.
caption: "The proposed run note receives status churn; the task note is touched at most twice per delegation."
review: "804.258x385 px, fit 81.2%; question, source, labels, arrows, crossings, and visual checks passed; 0 revisions"
```

```mermaid
---
title: "Proposed: where do status writes land?"
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 18
    wrappingWidth: 180
---
flowchart TB
  subgraph REJECTED["Rejected: drawer or inline fields"]
    STATUS_A["`**Status transitions**<br/>Every change`"]
    TASK_A["`**Task note**<br/>Repeated status rewrites`"]
    STATUS_A -->|Rewrite| TASK_A
  end
  subgraph PROPOSED["Proposed: wire plus run note"]
    STATUS_B["`**Status transitions**<br/>Pinned writer`"]
    RUN_B["`**Run note**<br/>All status churn`"]
    EVENTS_B["`**Pickup and return**<br/>Task-note writes`"]
    TASK_B["`**Task note**<br/>At most two touches`"]
    STATUS_B -.->|Update| RUN_B
    EVENTS_B -.->|Insert wire; return| TASK_B
  end
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class STATUS_A,TASK_A risk
  class STATUS_B,EVENTS_B focus
  class RUN_B,TASK_B outcome
  class STATUS_B,EVENTS_B,RUN_B,TASK_B proposed
  style REJECTED fill:none,stroke:#C0392B
  style PROPOSED fill:none,stroke:#3B78C2,stroke-dasharray:5 3
```

## project-routing

```yaml
anchor: |-
  Routing: walk the residence note's `parent` chain; first note whose stem matches an
question: |-
  How is the destination project selected, and when is routing refused?
illustrates: |-
  The proposed routing rule gives a config map precedence over the first matching parent-chain note and refuses with a chip when neither supplies a route.
caption: "A config override wins; otherwise use the first matching parent-chain note, or refuse visibly. Route selection alone does not authorize launch."
review: "646.301x738 px, fit 100.0%; question, source, labels, arrows, crossings, and visual checks passed; 0 revisions"
```

```mermaid
---
title: "Proposed: which project gets this task?"
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 20
    wrappingWidth: 220
---
flowchart TD
  OVERRIDE{{"`**Config map overrides?**`"}}
  CONFIG["`**Configured project**<br/>Override wins`"]
  WALK["`**Walk note parent chain**<br/>Check enabled stem/alias or sase_project`"]
  MATCH{{"`**Matching route found?**`"}}
  FIRST["`**First matching project**<br/>Route selected`"]
  REFUSE["`**Refuse visibly**<br/>Chip explains; never guess`"]
  OVERRIDE -.->|Yes| CONFIG
  OVERRIDE -.->|No| WALK
  WALK -.->|Resolve first match| MATCH
  MATCH -.->|Yes| FIRST
  MATCH -.->|No| REFUSE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class OVERRIDE,MATCH decision
  class WALK,REFUSE focus
  class CONFIG,FIRST outcome
  class OVERRIDE,MATCH,WALK,REFUSE,CONFIG,FIRST proposed
```
