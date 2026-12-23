# Diagram proposals: Letting agents work Bob's Gmail Tasks

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/bob_gmail_tasks_for_agents/bob_gmail_tasks_for_agents__final.md
producer: research.sase-241.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 4 of 4 Mermaid diagrams"
```

## gmail-claim-checks

```yaml
anchor: |-
  Hide mail details when a claim is refused.
question: |-
  When would sase-bob refuse a Gmail Task claim, and what would the fallback prompt reveal?
illustrates: |-
  The proposal requires both `--mail` support and private output repos, and sase-bob would hide mail details in the `#bob` fallback prompt after either refusal.
caption: "After either refusal, `#bob` would still launch, but its fallback prompt would omit the mail link’s label and path."
review: "701.312×516 px, fit 93.1%. Question and visual checks passed. Both refusal paths and the shared fallback are clear. 1 revision."
```

```mermaid
---
title: "When would sase-bob refuse a Gmail Task claim?"
accTitle: "Proposed Gmail Task claim checks"
accDescr: "Both checks must pass. Either failure refuses the claim. A fallback prompt launched by #bob would hide the mail label and path."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 24
    wrappingWidth: 245
---
flowchart TD
  VERSION{{"`**Does Bob support --mail?**`"}}
  PRIVACY{{"`**All output repos private?**`"}}
  OLD["`**Refuse claim**<br/>Keep the old refusal`"]
  PASS["`**Mail checks pass**<br/>Both answers are yes`"]
  BLOCK["`**Refuse claim**<br/>Private repos required`"]
  FALLBACK["`**#bob still launches**<br/>Hide link label and path`"]
  VERSION -.->|No| OLD
  VERSION -.->|Yes| PASS
  PRIVACY -.->|Yes| PASS
  PRIVACY -.->|"Public or unknown"| BLOCK
  OLD -.->|"If using #bob"| FALLBACK
  BLOCK -.->|"If using #bob"| FALLBACK
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class VERSION,PRIVACY decision
  class OLD,BLOCK risk
  class PASS,FALLBACK outcome
  class VERSION,PRIVACY,OLD,BLOCK,PASS,FALLBACK proposed
```

## on-demand-mail

```yaml
anchor: |-
  Find the task through the agent note
question: |-
  How would a worker read the email when the task record hides the link?
illustrates: |-
  The proposed `sase bob mail` command would follow the agent note to the task and return saved email marked as untrusted with its last update time.
caption: "The worker would get the saved email and its timestamp on demand while the task record keeps the mail link hidden."
review: "740×527 px, fit 88.2%. Question and visual checks passed. The numbered exchange distinguishes the task record from the returned email. 0 revisions."
```

```mermaid
---
title: "How would a worker read mail on demand?"
accTitle: "Proposed retrieval of saved email"
accDescr: "The task record hides the mail link. The worker uses sase-bob to fetch saved mail from Bob. The worker receives untrusted text with its update time."
config:
  sequence:
    actorMargin: 50
    messageMargin: 30
    width: 140
    mirrorActors: false
---
sequenceDiagram
  autonumber
  participant W as Worker
  participant S as sase-bob
  participant B as bob-cli
  S-->>W: Task record with<br/>mail link hidden
  W-->>S: Run sase bob mail<br/>for this task record
  S-->>S: Find the task via<br/>the agent note
  S-->>B: Request linked notes<br/>with --mail
  B-->>S: Saved email and<br/>last update time
  S-->>W: Email marked untrusted<br/>with update time
```

## gmail-subtask

```yaml
anchor: |-
  The engine it calls also closes open tasks embedded under it
question: |-
  How would Accept handle a Gmail Task differently from an ordinary task with a Gmail subtask?
illustrates: |-
  Code inspection suggests Accept can silently close a Gmail subtask, while the proposal would refuse that parent closure and allow direct acceptance of the Gmail run.
caption: "Accept would leave a Gmail Task open and refuse to close an ordinary parent if that would close its Gmail subtask."
review: "863.328×443 px, fit 75.6%. Question and visual checks passed. The two cases align across panels and the code-only finding stays conditional. 1 revision."
```

```mermaid
---
title: "What if Accept finds an open Gmail Task?"
accTitle: "Accepting a Gmail Task versus accepting its parent"
accDescr: "Today Accept refuses a Gmail Task but may close one under an ordinary task. The proposal accepts a direct run without closing the task and refuses a parent that would close a Gmail subtask."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 10
    padding: 8
    wrappingWidth: 260
---
flowchart TD
  subgraph NEXT["Proposed"]
    direction TB
    PQ{{"`**Which task has mail?**`"}}
    PD["`**Accept run**<br/>Keep task open`"]
    PC["`**Refuse**<br/>Name subtask`"]
    PQ -.->|"Bound task"| PD
    PQ -.->|"Under a closing<br/>ordinary task"| PC
  end
  subgraph NOW["Today · from code inspection"]
    direction TB
    NQ{{"`**Which task has mail?**`"}}
    ND["`**Refuse**<br/>Cannot accept`"]
    NC["`**May close**<br/>Without asking`"]
    NQ -->|"Bound task"| ND
    NQ -->|"Under a closing<br/>ordinary task"| NC
  end
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class NQ,PQ decision
  class ND,NC risk
  class PD,PC outcome
  class PQ,PD,PC proposed
  style NOW fill:none,stroke:#C0392B
  style NEXT fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

## request-tag

```yaml
anchor: |-
  when the run is claimed, and intake lists only tagged lines
question: |-
  Why would an accepted Gmail Task stay open without starting another run?
illustrates: |-
  Binding removes `#agent` at claim, so the proposed Accept could leave the task line unchanged and intake would see it again only if Bryan restored the tag.
caption: "Binding removes `#agent` before review, so the open task would stay idle until Bryan adds the tag again."
review: "424×590 px, fit 100.0%. Question and visual checks passed. The return arrow shows who restores the request tag. 1 revision."
```

```mermaid
---
title: "Why would an open Gmail Task stay idle?"
accTitle: "How the request tag controls new runs"
accDescr: "Intake lists tagged lines. Binding removes the request tag when the run is claimed. Accept would leave the line unchanged. Bryan can request another run by adding the tag again."
---
stateDiagram-v2
  state "Tagged task<br/>Intake sees #agent" as Tagged
  state "Claimed run<br/>No #agent" as Bound
  state "Accepted run<br/>Task open without<br/>#agent" as Accepted
  Tagged --> Bound : Binding removes #agent at claim
  Bound --> Accepted : Proposed Accept leaves the line unchanged
  Accepted --> Tagged : Bryan adds #agent again
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class Tagged,Bound focus
  class Accepted outcome
  class Accepted proposed
```
