# Diagram proposals: Talking to a running agent through its bead

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/talking_to_running_agents_through_beads/talking_to_running_agents_through_beads__final.md
producer: research.sase-23i.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## prepared-completion

```yaml
anchor: |-
  refresh once when finishing starts and check against that version.
question: |-
  Can a monitor close a bead before the agent sees an edit?
illustrates: |-
  A monitor can commit and close on its own today, while the proposed check would block prepared completion for unread changes present when finishing starts.
caption: The proposed check would block automatic completion for unread changes at the cutoff. Later edits would be marked Too late.
review: "765.188×659 px, fit 85.3%, question and visual checks passed, both completion paths and cutoff branches clear, 2 revisions"
```

```mermaid
---
title: "Can a monitor close a bead with an unseen edit?"
accTitle: "Prepared completion today and under the proposal"
accDescr: "A monitor can commit and close on its own today. The proposal checks the bead when finishing starts. An unread change at that point blocks completion."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 10
    padding: 10
    wrappingWidth: 250
---
flowchart TD
  subgraph NEW["Proposed"]
    C["`**Prepared completion**<br/>Monitor can finish`"]
    D["`**Refresh the bead**<br/>Set the cutoff`"]
    Q{{"`**Unread changes at cutoff?**`"}}
    E["`**Blocked**<br/>Agent must read`"]
    F["`**May proceed**<br/>Commit and close`"]
    C -.->|"as finishing starts"| D
    D -.-> Q
    Q -.->|Yes| E
    Q -.->|No| F
  end
  subgraph TODAY["Today"]
    A["`**Prepared completion**<br/>Monitor can finish`"]
    B["`**Commit and close**<br/>Edit can go unseen`"]
    A -->|"without an agent"| B
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class A,C,D,F focus
  class B,E risk
  class Q decision
  class C,D,Q,E,F proposed
  style TODAY fill:none,stroke:#3B78C2
  style NEW fill:none,stroke:#3B78C2,stroke-dasharray:5 3
```

## interrupt-follow-up

```yaml
anchor: |-
  confirms the exact monitor before signaling and waits for it to exit.
question: |-
  When can an interrupt safely start a follow-up if the monitor is running or just finished?
illustrates: |-
  The proposal keeps the normal follow-up if the monitor has finished and requires a confirmed stop before starting one recorded or default follow-up otherwise.
caption: The proposed interrupt requires confirmed exit after either stop attempt. If the monitor already finished, its normal follow-up carries the reminder.
review: "696.46×1048 px, fit 85.2%, question and visual checks passed, both stop paths, uncertain exit and default follow-up clear, 1 revision"
```

```mermaid
---
title: "When would an interrupt start a follow-up?"
accTitle: "Proposed handling of an interrupt on an eligible running or finishing monitor"
accDescr: "If the monitor already finished, its normal follow-up carries the reminder. Otherwise the host must verify the monitor and confirm it stopped before starting one recorded or default follow-up."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 14
    wrappingWidth: 250
    padding: 12
---
flowchart TD
  DONE{{"`**Monitor already finished?**`"}}
  NORMAL["`**Normal follow-up**<br/>Carry the reminder`"]
  STOP["`**Verify the monitor**<br/>Ask it to exit`"]
  FORCE["`**Send kill signal**<br/>Force the stop`"]
  EXIT{{"`**Exit confirmed?**`"}}
  HOLD["`**Report uncertainty**<br/>No second agent`"]
  NEXT{{"`**Follow-up recorded?**`"}}
  SAVED["`**Recorded follow-up**<br/>Lead with the change`"]
  DEFAULT["`**Default follow-up**<br/>Read, then continue`"]
  DONE -.->|Yes| NORMAL
  DONE -.->|No| STOP
  STOP -.->|"still running<br/>after 5 seconds"| FORCE
  FORCE -.-> EXIT
  STOP -.->|"exits sooner"| EXIT
  EXIT -.->|No| HOLD
  EXIT -.->|Yes| NEXT
  NEXT -.->|Yes| SAVED
  NEXT -.->|No| DEFAULT
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class DONE,EXIT,NEXT decision
  class NORMAL,STOP,FORCE,SAVED,DEFAULT focus
  class HOLD risk
  class DONE,EXIT,NEXT,NORMAL,STOP,FORCE,SAVED,DEFAULT,HOLD proposed
```

## refresh-before-read

```yaml
anchor: |-
  If the signal names an event the local clone lacks, `sase bead read` must refresh first.
question: |-
  How would an agent read a change that its local bead copy lacks?
illustrates: |-
  The proposed reminder can use a signal alone, but a full read with a reason must refresh a stale copy before displaying and recording the change.
caption: When the local copy lacks the signaled edit, the proposed read refreshes it first and records the read only after printing.
review: "703.5×580 px, fit 92.8%, question and visual checks passed, conditional refresh and print-before-record order clear, 2 revisions"
```

```mermaid
---
title: "How would an agent read an edit missing locally?"
accTitle: "Proposed read of a bead after a local change signal"
accDescr: "A command compares a signal with the session record. A full read with a reason refreshes a stale copy first, then prints changes before the session records the read."
config:
  sequence:
    actorMargin: 16
    width: 112
    height: 46
    messageMargin: 26
    mirrorActors: false
---
sequenceDiagram
  autonumber
  participant A as Agent
  participant C as sase
  participant S as Session record
  participant B as Local copy
  A-->>C: Run a command
  C-->>S: Compare signal<br/>with record
  C-->>A: Name the changes<br/>in a reminder
  A-->>C: Request a full read<br/>with a reason
  opt Local copy lacks the signaled event
    C-->>B: Refresh before reading
  end
  C-->>A: Print the bead<br/>with changes first
  C-->>S: Record the read
```
