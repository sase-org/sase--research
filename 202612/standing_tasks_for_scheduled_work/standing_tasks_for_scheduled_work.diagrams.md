# Diagram proposals: Standing tasks: a home for every scheduled agent

Each proposal restates the lead report. The swarm linker decides which figures to place.

```yaml
source: research:202612/standing_tasks_for_scheduled_work/standing_tasks_for_scheduled_work__final.md
producer: sase-26h.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## project-controls

```yaml
anchor: |-
  The key is stored on the bead, and each project has its own standing task.
question: |-
  How would one docs job serve three projects?
illustrates: |-
  The proposed docs job would look up its key in each project, where a standing task could be waiting, up to date or missing.
caption: In this proposed example, sase waits for capacity, fleet is up to date, and actstat lacks the standing task needed to launch agents.
review: "796.266×646 px, fit 82.0%, question and visual checks passed (project states and key matches are clear, arrows clear all headers), 1 revision"
```

```mermaid
---
title: "How would one docs job serve three projects?"
accTitle: "Proposed project controls for the docs job"
accDescr: "In this mock-up, the same job key finds distinct standing tasks in sase and fleet. The first is waiting and the second is up to date. In actstat there is no standing task, so no agents start."
config:
  flowchart:
    rankSpacing: 36
    nodeSpacing: 14
    wrappingWidth: 260
---
flowchart TB
  subgraph CONFIG["Job configuration"]
    JOB["`**Docs job**<br/>Check, schedule and prompts`"]
  end
  subgraph SA["sase project"]
    S["`**Standing task**<br/>Docs match<br/>the code`"]
    W["`**Waiting 7 hours**<br/>Machine is full`"]
  end
  subgraph FL["fleet project"]
    F["`**Standing task**<br/>Docs match<br/>the code`"]
    T["`**Up to date**<br/>Checked 40 min ago`"]
  end
  subgraph AC["actstat project"]
    A["`**No standing task**<br/>for this job`"]
    N["`**No launch**<br/>for this project`"]
  end
  JOB -.->|"Key matches"| SA
  JOB -.->|"Key matches"| FL
  JOB -.->|"No match"| AC
  S -.->|"Status"| W
  F -.->|"Status"| T
  A -.->|"Result"| N
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class JOB,S,F focus
  class W,A,N muted
  class T outcome
  class JOB,S,F,W,T,A,N proposed
  style CONFIG fill:none,stroke:#3B78C2
  style SA fill:none,stroke:#3B78C2
  style FL fill:none,stroke:#3B78C2
  style AC fill:none,stroke:#6B7280
```

## approval-recheck

```yaml
anchor: |-
  A request doesn't block scheduled runs.
question: |-
  Why might an approved request need no work?
illustrates: |-
  The proposed start command lets a person start a run directly while an agent requests approval through triage, leaving scheduled runs free to proceed.
caption: Under the proposal, SASE would recheck on approval and close the request if the statement was already true.
review: "684×853 px, fit 95.4%, question and visual checks passed (direct and requested starts are distinct, the condition follows approval), 1 revision"
```

```mermaid
---
title: "Why might an approved request need no work?"
accTitle: "Proposed handling of a standing task start request"
accDescr: "A person starts a run directly. An agent requests a run through triage. Scheduled runs can continue while the request waits. On approval SASE checks again and closes the request if the statement is already true."
---
sequenceDiagram
  autonumber
  participant A as Agent
  participant S as SASE
  participant Y as You
  alt You call start
    Y-->>S: Start the run now
  else An agent calls start
    A-->>S: Request a run
    S-->>S: Mark the run ready
    S-->>Y: Ask for approval<br/>through triage
    Note over A,S: The agent keeps working.<br/>Scheduled runs can proceed.
    Y-->>S: Approve the request
    S-->>S: Recheck the statement
    S-->>S: If already true,<br/>close the request
  end
```

## shared-docs-run

```yaml
anchor: |-
  It asked how cancelling a run could stop its agents without the first commit closing the run early.
question: |-
  How would two docs agents share one run?
illustrates: |-
  Linking both docs agents to one run at launch would let cancellation stop them while keeping the run open across commits.
caption: SASE would check the result after both agents finish and then close their shared run.
review: "699×713 px, fit 93.4%, question and visual checks passed (the shared ID and final check are clear, both notes fit), 1 revision"
```

```mermaid
---
title: "How would two docs agents share one run?"
accTitle: "Proposed links between a docs run and its agents"
accDescr: "SASE would link both agents to a single run at launch without assigning it to them. Cancellation can stop its agents. A commit cannot close the run. SASE rechecks after polish ends."
---
sequenceDiagram
  autonumber
  participant S as SASE
  participant U as Update agent
  participant P as Polish agent
  S-->>S: Record one docs run
  Note over U,P: Neither agent is<br/>assigned the run.
  S-->>U: Start with the run’s<br/>bead ID
  Note over S,P: Cancelling the run can stop its agents.<br/>The first commit leaves the run open.
  U-->>S: Update ends
  S-->>P: Start with the same bead ID
  P-->>S: Polish ends
  S-->>S: Check the item again<br/>and close the run
```
