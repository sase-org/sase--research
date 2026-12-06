# Diagram proposals: Anchor and Fold: what each verdict makes you do, and why it finishes the post

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/sase_blog_anchor_fold_playbook/sase_blog_anchor_fold_playbook__final.md
producer: research.83.image
check: "mmdc 12.0.0 with --no-sandbox and the PDF-mirroring config rendered 1 of 1 Mermaid diagrams; malformed-source negative check exited 1"
```

## optional-schema-setup

```yaml
anchor: |-
  If even that would become another planning sitting,
question: |-
  Can writing proceed if the rename becomes another planning sitting?
illustrates: |-
  The schema edit only buys visibility; if it would become another planning sitting, Highlights letters let surviving cards jump from seed to placed as sections land.
caption: "A quick rename adds visible roles and tallies; if setup becomes another sitting, use Highlights marks and place cards as sections land."
review: "662.359x740 px, fit 98.6%; reader question, labels, arrows, routing and source checks passed; 0 revisions"
```

```mermaid
---
title: "Can the proposed workflow skip the rename?"
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 18
    wrappingWidth: 190
---
flowchart TD
  SETUP{{"`**Setup becoming another sitting?**`"}}
  RENAME["`**Rename + sync**<br/>Keys, labels, descriptions`"]
  ALBUM["`**Album triage**<br/>Anchor/Fold/Later/Cut`"]
  COVERED["`**Covered prose**<br/>Anchor/Fold → Placed`"]
  MARKS["`**Highlights triage**<br/>Anchor/Fold/Later/Cut`"]
  PARK["`**Album parking**<br/>Later/Cut same day`"]
  DIRECT["`**Covered prose**<br/>Seed → Placed`"]

  SETUP -->|"No: five-minute cap"| RENAME
  SETUP -.->|"Yes: skip rename"| MARKS
  RENAME -->|"then triage"| ALBUM
  ALBUM -->|"as sections land"| COVERED
  MARKS -->|"set parking statuses"| PARK
  MARKS -->|"as sections land"| DIRECT

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class SETUP decision
  class RENAME,ALBUM,MARKS focus
  class COVERED,PARK,DIRECT outcome
```
