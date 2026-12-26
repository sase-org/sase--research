# Diagram proposals: Seamless reboots for SASE

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/seamless_reboots/seamless_reboots__final.md
producer: research.sase-252.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## waiting-record

```yaml
anchor: |-
  When a waiting agent gets a normal stop signal, it deletes that file on its way out.
question: |-
  Why does a normal shutdown hide waiting agents, and how would SASE recognize a deliberate stop?
illustrates: |-
  Checking for a recorded stop request would let SASE distinguish an ordinary shutdown from a deliberate stop.
caption: If nobody requested a stop, keeping the waiting record would let SASE find the agent after reboot.
review: "748.359×659 px, fit 87.2%; question and visual checks passed; 1 revision"
```

```mermaid
---
title: "Why do waiting agents disappear on shutdown?"
accTitle: "Waiting records during shutdown, today and under the proposal"
accDescr: "Today a waiting agent deletes its record on shutdown. The proposal keeps the record unless someone requested a stop. On startup the earlier boot's record identifies a lost agent."
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 12
    wrappingWidth: 235
---
flowchart TD
  subgraph FIX["Proposed"]
    D["`**Waiting agent**<br/>Gets a stop signal`"]
    Q{{"`**Stop request recorded?**`"}}
    STAY["`**Stop requested**<br/>Stays stopped`"]
    KEEP["`**On exit**<br/>Keeps waiting.json`"]
    BACK["`**At startup**<br/>Recovery finds it`"]
    D -.-> Q
    Q -.->|"Yes"| STAY
    Q -.->|"No"| KEEP
    KEEP -.->|"Earlier boot record"| BACK
  end
  subgraph NOW["Today"]
    A["`**Waiting agent**<br/>Gets a stop signal`"]
    B["`**On exit**<br/>Deletes waiting.json`"]
    C["`**At startup**<br/>Recovery misses it`"]
    A -->|"Normal shutdown"| B
    B -->|"No record remains"| C
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class A,D,Q,STAY focus
  class B,C risk
  class KEEP,BACK outcome
  class D,Q,STAY,KEEP,BACK proposed
  style NOW fill:none,stroke:#C0392B
  style FIX fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

## reboot-permission

```yaml
anchor: |-
  Start the privileged step before pausing anything, and have it wait for a "go" from SASE.
question: |-
  What keeps a planned reboot from going ahead if you cancel or SASE exits?
illustrates: |-
  The proposed privileged step waits for a separate go signal from SASE, so it exits without rebooting if you cancel or SASE dies before that signal.
caption: Under the proposal, the privileged step waits for a separate signal from SASE after authentication, so you can still cancel.
review: "769.5×916 px, fit 84.8%; question and visual checks passed; 1 revision"
```

```mermaid
---
title: "When can the proposed reboot proceed?"
accTitle: "Password and go signal for a proposed SASE reboot"
accDescr: "The privileged step waits for SASE even after password entry. It exits without rebooting on cancellation or if SASE dies. Cancellation and a failed reboot both resume agents."
config:
  sequence:
    mirrorActors: false
    actorMargin: 55
    messageMargin: 20
    noteMargin: 10
---
sequenceDiagram
  autonumber
  participant U as You
  participant S as SASE
  participant P as Privileged step
  U-->>S: Confirm preview
  S-->>P: Start privileged step
  U-->>P: Enter password
  Note over P: Wait for go signal
  Note over U,P: SASE waits for commits and asks after 3 minutes.<br/>It pauses working agents and checks their snapshots.<br/>Esc cancels until the reboot step.
  alt You cancel before the signal
    U-->>S: Press Esc
    Note over S: Resume agents
    Note over P: Exit without rebooting
  else SASE dies before the signal
    Note over P: Exit without rebooting
  else Ready to reboot
    S-->>P: Go
    Note over P: Attempt reboot
    opt Reboot fails
      Note over S: Resume agents in place
    end
  end
```

## epic-relaunch

```yaml
anchor: |-
  Suppose one phase is paused and its later phases are waiting.
question: |-
  How could restoring waiting phases start a paused phase twice, and when should the epic relaunch?
illustrates: |-
  The recovery job relaunches the whole epic for waiting phases, which could duplicate a paused phase unless the job waits for it to continue.
caption: The proposed safeguard delays relaunching the whole epic until its paused phases continue.
review: "643.906×553 px, fit 100.0%; question and visual checks passed; 1 revision"
```

```mermaid
---
title: "How could an epic start a phase twice?"
accTitle: "Risk of duplicate phases during epic recovery"
accDescr: "With a paused phase and later phases waiting, relaunching the whole epic could start the paused phase twice. The proposed hold delays relaunch until paused phases continue."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 20
    wrappingWidth: 255
---
flowchart TD
  subgraph HOLD["Proposed safeguard"]
    D["`**One phase paused**<br/>Later phases waiting`"]
    E["`**Recovery job**<br/>Holds the epic relaunch`"]
    F["`**Recovery job**<br/>Relaunches the whole epic`"]
    D -.->|"While a phase<br/>is paused"| E
    E -.->|"Once paused<br/>phases continue"| F
  end
  subgraph RISK["Possible failure"]
    A["`**One phase paused**<br/>Later phases waiting`"]
    B["`**Recovery job**<br/>Relaunches the whole epic`"]
    C["`**Duplicate risk**<br/>Phase could start twice`"]
    A -->|"To restore<br/>waiting phases"| B
    B -.->|"If the job misses<br/>the paused phase"| C
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class A,B,D focus
  class C risk
  class E,F outcome
  class D,E,F proposed
  style RISK fill:none,stroke:#C0392B
  style HOLD fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```
