# Diagram proposals: Mentors zettel: consolidated claim and section recommendation

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/mentors_zettel_record/mentors_zettel_record__final.md
producer: research.67.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 1 of 1 Mermaid diagrams"
```

## v2-approval-and-noise

```yaml
anchor: |-
  stays faithful to both generations: v2 noise taxed human triage and each accepted batch
question: |-
  How can v2 review noise create work if fixes require human approval?
illustrates: |-
  In v2, noise taxes human triage and each accepted batch re-triggers review, while rejected comments cause no edits.
caption: "SASE's v2 mentors require human approval, yet triage still costs time and accepted batches re-trigger review."
review: "559.227x716 px, fit 100.0%; question, source trace, and visual checks passed; 0 revisions; unique body anchor verified"
```

```mermaid
---
title: "Why can v2 review noise still create work?"
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 24
    wrappingWidth: 220
---
flowchart TD
  COMMENTS["`**Review comments**<br/>Mentors only review`"]
  TRIAGE{{"`**Human triage**<br/>Accept this comment?`"}}
  REJECTED["`**Rejected comment**<br/>No edit applied`"]
  APPLY["`**Apply accepted batch**<br/>One changes agent`"]
  COMMIT["`**Extra commit**<br/>Re-triggers review`"]
  COMMENTS -->|Inspect each comment| TRIAGE
  TRIAGE -->|No| REJECTED
  TRIAGE -->|Yes: add to batch| APPLY
  APPLY -->|Creates| COMMIT
  COMMIT -->|Fresh review| COMMENTS
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class COMMENTS,APPLY,COMMIT focus
  class TRIAGE decision
  class REJECTED muted
```
