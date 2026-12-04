# Diagram proposals: The Wait Directive

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/the_wait_directive_record/the_wait_directive_record__final.md
producer: research.7k.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 1 of 1 Mermaid diagrams; Puppeteer no-sandbox; negative parser check passed"
```

## parked-launch-admission

```yaml
anchor: |-
  a named wait unblocks only when the newest matching run's
question: |-
  What must happen before a parked follower starts, and what can keep it blocked?
illustrates: |-
  A named wait requires the newest matching run's recorded completed outcome before time and capacity admission, workspace preparation, and the model turn, while an unresolvable dependency keeps the follower blocked and raises a notice.
caption: Only recorded completion satisfies a named wait; time and capacity gates precede workspace preparation and the follower's model turn.
review: "589.734x1068 px, fit 83.6%; reader question, labels, arrows, conditional notice, source trace and unique anchor passed; 1 visual revision, 2 look rounds; batch passed 1 of 1"
```

```mermaid
---
title: "What releases a parked launch?"
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TD
  RUN["`**Named dependency**<br/>Newest matching run`"]
  DONE{{"`**Outcome is completed?**`"}}
  WAIT["`**Stay blocked**<br/>No model, workspace, runner slot`"]
  NOTICE["`**Red notice**<br/>Wait cannot self-resolve`"]
  TIME["`**Time floor**<br/>After dependency success`"]
  CAPACITY["`**Runner capacity**<br/>After time floor`"]
  PREP["`**Workspace prep**<br/>After admission`"]
  MODEL["`**Follower model turn**<br/>Wait directive removed`"]
  RUN -->|Check outcome| DONE
  DONE -->|Yes| TIME
  DONE -->|No| WAIT
  WAIT -.->|If unable to self-resolve| NOTICE
  TIME -->|Then| CAPACITY
  CAPACITY -->|Admitted| PREP
  PREP -->|Then| MODEL
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class RUN,DONE,WAIT,TIME,CAPACITY focus
  class PREP,MODEL outcome
  class NOTICE risk
```
