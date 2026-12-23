# Diagram proposals: Better `#grill`: reviewer notes and a chain of reviewer models

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/grill_reviewer_notes_and_model_chain/grill_reviewer_notes_and_model_chain__final.md
producer: research.sase-23m.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 2 of 2 Mermaid diagrams"
```

## review-loop

```yaml
anchor: |-
  Then run one real plan with `#grill` and one with two models.
question: |-
  Who records what, and when does review stop?
illustrates: |-
  Both a list of changes and an empty list lead to the same decision about whether to hand off or propose the plan.
caption: "Under the proposal, every reviewer sets `grill_notes` even if nothing changed, and only the last reviewer proposes the plan."
review: "563.21×962 px, fit 92.8%. Both note paths and the return to the next reviewer are clear. Question and visual checks passed after 1 revision."
```

```mermaid
---
title: "How would the proposed #grill review loop work?"
accTitle: "The proposed review loop"
accDescr: "Each reviewer records edits or an empty list. Either result leads to the same choice. Hand off if a reviewer remains, otherwise propose the plan."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 30
    wrappingWidth: 260
---
flowchart TD
  PLAN["`**Planner**<br/>Hands validated plan<br/>to first reviewer`"]
  REVIEW["`**Reviewer**<br/>Only high-confidence edits`"]
  EDIT{{"`**Made edits?**`"}}
  NOTES["`**grill_notes**<br/>List changes and reasons`"]
  EMPTY["`**grill_notes**<br/>Set [] for no changes`"]
  LAST{{"`**Last reviewer?**`"}}
  NEXT["`**Hand off to next reviewer**<br/>Pass the same instructions`"]
  PROPOSE["`**Last reviewer**<br/>Proposes the plan`"]
  PLAN -.->|"Astra by default"| REVIEW
  REVIEW -.-> EDIT
  EDIT -.->|Yes| NOTES
  EDIT -.->|No| EMPTY
  NOTES -.-> LAST
  EMPTY -.-> LAST
  LAST -.->|"No"| NEXT
  NEXT -.-> REVIEW
  LAST -.->|Yes| PROPOSE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class PLAN,REVIEW,NOTES,EMPTY,NEXT focus
  class EDIT,LAST decision
  class PROPOSE outcome
  class PLAN,REVIEW,NOTES,EMPTY,NEXT,EDIT,LAST,PROPOSE proposed
```

## feedback-name-collision

```yaml
anchor: |-
  next prompt from the original one, which still contains the `#grill` text.
question: |-
  Why can one reviewer still cause a name collision after feedback?
illustrates: |-
  Plan feedback can prompt another handoff with the same name, which SASE checks for reuse only after the turn ends.
caption: "A repeated name can pass staging and fail at adoption, so the proposal leaves the name to SASE."
review: "462.859×830 px, fit 100.0%. The timing of the failure and the proposed bypass are clear. Question and visual checks passed after 1 revision."
```

```mermaid
---
title: "How can feedback break a one-reviewer handoff?"
accTitle: "A possible name collision after plan feedback"
accDescr: "If a replanner reuses review, staging can succeed and adoption can fail after the turn ends. The proposed handoff leaves the name to SASE."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 32
    wrappingWidth: 260
---
flowchart TD
  FIRST["`**First review**<br/>Named “review”`"]
  AGAIN["`**Rebuilt prompt**<br/>Still contains #grill`"]
  REPLAN["`**Replanner**<br/>Asked to hand off again`"]
  STAGE["`**Staging succeeds**<br/>Checks characters<br/>and reserved words`"]
  FAIL["`**Adoption fails**<br/>“review” is already taken`"]
  FREE["`**SASE**<br/>Picks a free name`"]
  FIRST -.->|"On plan feedback"| AGAIN
  AGAIN --> REPLAN
  REPLAN -.->|"May reuse<br/>--name review"| STAGE
  STAGE -.->|"After the turn ends"| FAIL
  REPLAN -.->|"Proposed fix<br/>Omit --name"| FREE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class FIRST,AGAIN,REPLAN,STAGE focus
  class FAIL risk
  class FREE outcome
  class FREE proposed
```
