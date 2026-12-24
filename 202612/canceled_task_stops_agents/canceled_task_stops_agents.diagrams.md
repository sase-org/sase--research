# Diagram proposals: Canceling a Bob task should stop its agents

These proposals are for the swarm linker. Each diagram restates only what the source report says.

```yaml
source: research:202612/canceled_task_stops_agents/canceled_task_stops_agents__final.md
producer: research.sase-249.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## released-waits

```yaml
anchor: |-
  Any close releases agents waiting on that bead, even a cancel.
question: |-
  Can a waiting agent start after cancellation?
illustrates: |-
  A bead close releases waiting agents, so SASE would check for a new cancellation by a person before each start and recheck after a failed read.
caption: If SASE cannot read the bead, it would allow the start and check again on its 10-second cycle.
review: "603.468×748 px, fit 100.0%. Question and visual checks passed after 2 revisions."
```

```mermaid
---
title: "Can a waiting agent start after cancellation?"
accDescr: "Under the proposal, SASE checks the bead the agent was launched for. Only a new cancellation by a person blocks the start. A failed read allows the start pending the repeating check."
config:
  layout: dagre
  flowchart:
    rankSpacing: 22
    nodeSpacing: 20
    wrappingWidth: 235
---
flowchart TD
  WAIT["`**Bead closes**<br/>The wait is released`"]
  READ{{"`**Bead store readable?**`"}}
  WHO{{"`**Still canceled<br/>by a person?**`"}}
  NEW{{"`**New close event<br/>since launch?**`"}}
  RETRY["`**Allow the start**<br/>10-second job rechecks`"]
  PASS["`**Either case**<br/>This rule allows launch`"]
  BLOCK["`**Block the start**<br/>Cancel the launch`"]
  WAIT -.->|"proposed check of<br/>the launch bead"| READ
  READ -.->|"No · read failed"| RETRY
  READ -.->|Yes| WHO
  WHO -.->|"No, including reopened"| PASS
  WHO -.->|Yes| NEW
  NEW -.->|"No · same ID"| PASS
  NEW -.->|Yes| BLOCK
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class WAIT,RETRY,PASS focus
  class READ,WHO,NEW decision
  class BLOCK outcome
  class READ,WHO,NEW,RETRY,PASS,BLOCK proposed
```

## swarm-members

```yaml
anchor: |-
  to every agent launched for a bead, and pass it on to later turns.
question: |-
  Which agents can SASE find by bead?
illustrates: |-
  The proposed launch bead ID would identify all eight members of this swarm and their later turns while the assignment still identifies only the planner.
caption: Recording the launch bead would let SASE find the planner, the other seven agents and their later turns.
review: "785.828×646 px, fit 83.1%. Question and visual checks passed after 2 revisions."
```

```mermaid
---
title: "Which agents can SASE find by bead?"
accDescr: "Only the planner in this eight-agent swarm records the assignment. The proposal keeps that assignment and gives all eight members and later turns a separate launch bead ID."
config:
  layout: dagre
  flowchart:
    rankSpacing: 42
    nodeSpacing: 12
    wrappingWidth: 220
---
flowchart TB
  subgraph PLAN["Proposed · launch tracking"]
    direction TB
    B["`**Research swarm**<br/>8 agents`"]
    Q["`**Planner**<br/>Assigned`"]
    T["`**Other seven**<br/>Unassigned`"]
    ID["`**All eight record**<br/>Launch bead sase-249`"]
    L["`**Later turns**<br/>Inherit the launch bead ID`"]
    B -.-> T
    B -.-> Q
    Q -.-> ID
    T -.-> ID
    ID -.->|"passes to"| L
  end
  subgraph TODAY["Today · assignment"]
    direction TB
    A["`**Research swarm**<br/>8 agents`"]
    P["`**Planner**<br/>Assigned`"]
    O["`**Other seven**<br/>Unassigned`"]
    ONE["`**Assigned bead**<br/>sase-249`"]
    A --> P
    A --> O
    P -->|"records"| ONE
  end
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class A,P,O,ONE muted
  class B,Q,T focus
  class ID,L outcome
  class B,Q,T,ID,L proposed
  style TODAY fill:none,stroke:#6B7280
  style PLAN fill:none,stroke:#3B78C2,stroke-dasharray:5 3
```

## workspace-release

```yaml
anchor: |-
  If saving fails, still stop the agent, but keep its workspace and notify.
question: |-
  When can SASE release the workspace?
illustrates: |-
  SASE would keep the workspace after a failed save and keep checking any agent that survives a stop attempt.
caption: SASE would release a working agent’s workspace only after saving changes and confirming that the process has stopped.
review: "629.142×826 px, fit 100.0%. Question and visual checks passed with 0 revisions."
```

```mermaid
---
title: "When can SASE release the workspace?"
accDescr: "Under the proposal a working agent is stopped even if saving fails. A process still running is reported and rechecked. A failed save keeps the workspace for recovery."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 18
    wrappingWidth: 230
---
flowchart TD
  SAVE["`**Working agent**<br/>Try to save changes`"]
  STOP["`**Stop the agent**<br/>Even if saving failed`"]
  DEAD{{"`**Exit confirmed?**`"}}
  LIVE["`**Still running**<br/>Notify and check again`"]
  SAVED{{"`**Did saving succeed?**`"}}
  HOLD["`**Save failed**<br/>Keep workspace and notify`"]
  FREE["`**Safe to release**<br/>Free the workspace`"]
  SAVE -.->|"proposed stop"| STOP
  STOP -.-> DEAD
  DEAD -.->|"No · still alive"| LIVE
  DEAD -.->|Yes| SAVED
  SAVED -.->|No| HOLD
  SAVED -.->|Yes| FREE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class SAVE,STOP,DEAD,SAVED decision
  class LIVE,HOLD risk
  class FREE outcome
  class SAVE,STOP,DEAD,LIVE,SAVED,HOLD,FREE proposed
```
