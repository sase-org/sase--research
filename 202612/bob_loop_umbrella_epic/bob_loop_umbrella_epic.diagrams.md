# Diagram proposals: One +sase umbrella epic for the remaining Bob → SASE loop: consolidated recommendation

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/bob_loop_umbrella_epic/bob_loop_umbrella_epic__final.md
producer: research.60.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## launch-authority

```yaml
anchor: |-
  only after pending approvals drain. No dual authority ever exists
question: |-
  Who can launch a request unattended, and when does that change?
illustrates: |-
  The proposed handoff keeps each dispatch launch behind a human gate until pending approvals clear, then gives only sase-core authority to launch unattended.
caption: Enforcement can hand off launches to sase-core only after human gates drain, and the kill switch still allows result collection.
review: "659.789×914 px, fit 97.7%. Human gates and the kill switch branches are legible. Question and visual checks passed. 0 revisions."
```

```mermaid
---
title: "Who may launch unattended under the proposal?"
accTitle: "Proposed handoff from human gates to SASE Core"
accDescr: "Dispatch needs a person for each launch. Enforcement waits for outstanding approvals to clear. Only sase-core can then launch unattended. The kill switch stops intake while result collection continues."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 24
    wrappingWidth: 245
---
flowchart TD
  D["`**Dispatch**<br/>Human gate for each launch`"]
  Q{{"`**Any approvals pending?**`"}}
  W["`**Wait**<br/>Keep human launch gates`"]
  C["`**sase-core**<br/>Sole unattended launcher`"]
  K{{"`**Kill switch on?**`"}}
  S["`**Stop intake**<br/>Keep collecting results`"]
  A["`**Check eligibility**<br/>Human approval, closed<br/>dependencies and limits`"]
  D -.->|"At enforcement"| Q
  Q -.->|Yes| W
  Q -.->|No| C
  C -.->|"Each triage tick"| K
  K -.->|Yes| S
  K -.->|No| A
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class D,W,S focus
  class Q,K decision
  class C,A outcome
  class D,Q,W,C,K,S,A proposed
```

## rename-handoff

```yaml
anchor: |-
  archived, and *superseded* — including the self-replicating prompt payloads.
question: |-
  Why retire the rename instructions along with the watcher?
illustrates: |-
  The current prompt can order a new watcher or start a duplicate planner, while the proposed rename phase waits for beads-1 internally and skips hop 3.
caption: Superseding the old prompts removes the instruction to reinstall the watcher and lets the rename proceed without a duplicate planner.
review: "642.078×649 px, fit 100.0%. Current and proposed paths are distinct and the reinstall loop clears the border. Question and visual checks passed. 1 revision."
```

```mermaid
---
title: "Why retire the rename instructions with the watcher?"
accTitle: "Current rename relay and proposed replacement"
accDescr: "When beads-1 closes, the watcher's rename prompt can pass work to a duplicate planner or instruct an executor to reinstall a watcher on a persistent precondition failure. The proposed rename phase uses a monitor and skips the planner."
config:
  flowchart:
    nodeSpacing: 24
    rankSpacing: 30
    wrappingWidth: 235
---
flowchart TD
  subgraph NEW["Proposed +sase workflow"]
    direction TB
    P["`**Prep**<br/>Retire watcher and<br/>supersede prompts`"]
    M["`**Monitor**<br/>Waits inside rename phase`"]
    N["`**Rename**<br/>One push gate, no hop 3`"]
    P -.->|"Enables rename phase"| M
    M -.->|"beads-1 closes"| N
  end
  subgraph OLD["Current relay"]
    direction TB
    W["`**Watcher**<br/>Waits for beads-1 to close`"]
    R["`**Rename**<br/>Runs the handoff prompt`"]
    H["`**Hop 3**<br/>Duplicate planner in +dev`"]
    W -->|"beads-1<br/>closes"| R
    R -->|"Hands off planning"| H
    R -.->|"Prompt says<br/>to reinstall if<br/>a prerequisite<br/>stays unmet"| W
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class W,R focus
  class H risk
  class P,M,N outcome
  class P,M,N proposed
  style OLD fill:none,stroke:#3B78C2
  style NEW fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

## review-evidence

```yaml
anchor: |-
  is not shown ("Checking result · last observed …" instead of an optimistic badge)
question: |-
  When can the proposed agent card show Review?
illustrates: |-
  The proposed card distinguishes missing return evidence, pending host confirmation and finalizer failure from a completed result that Bryan can review.
caption: Missing evidence blocks closure, a failed finalizer shows Failed, and only host-confirmed completion earns the Review badge.
review: "634.39×698 px, fit 100.0%. Refusal, pending, failure and review branches are legible. Question and visual checks passed. 0 revisions."
```

```mermaid
---
title: "When can the proposed card show Review?"
accTitle: "Return evidence and host confirmation"
accDescr: "Missing evidence blocks closure. While confirmation is pending the card says Checking result. A failed finalizer means Failed. Only confirmed completion earns Review."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 18
    wrappingWidth: 245
---
flowchart TD
  E["`**Return evidence**<br/>Check before accepting<br/>closure and again at close`"]
  V{{"`**Evidence valid?**`"}}
  X["`**Refuse closure**<br/>Evidence required`"]
  H{{"`**Host outcome?**`"}}
  T["`**Checking result**<br/>Last observed time`"]
  F["`**Failed**<br/>No review badge`"]
  R["`**Review**<br/>Bryan can accept,<br/>redo or drop`"]
  E -.-> V
  V -.->|"No"| X
  V -.->|"Yes"| H
  H -.->|"Still pending"| T
  H -.->|"Finalizer fails"| F
  H -.->|"Completion confirmed"| R
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class E,V,H,T decision
  class X,F risk
  class R outcome
  class E,V,X,H,T,F,R proposed
```
