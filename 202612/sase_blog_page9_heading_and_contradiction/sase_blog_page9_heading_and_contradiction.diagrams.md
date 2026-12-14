# Diagram proposals: Page 9 of the not-ready report: the master-factory heading and the quality contradiction

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/sase_blog_page9_heading_and_contradiction/sase_blog_page9_heading_and_contradiction__final.md
producer: research.6n.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 1 of 1 Mermaid diagrams"
```

## heading-publication

```yaml
anchor: |-
  is now a publish blocker for the heading; leave a dependency note on that task.
question: |-
  Which section-four heading can publish when the intro definition lands, remains pending, or is cut?
illustrates: |-
  The intro definition is a publish blocker for the master-factory heading, with a plain fallback if it is cut; either selected heading keeps the contents heading and album label aligned and the opener's warning intact.
caption: The master-factory heading waits for the intro definition; if that definition is cut, use the plain fallback and keep labels aligned.
review: "760.438x884 px, fit 85.8%; question, source-trace, labels, arrowheads, crossings, reading direction, and PNG visual checks passed; 0 revisions"
```

```mermaid
---
title: "Proposed: which section-four heading can publish?"
accTitle: "The intro definition controls the proposed heading"
accDescr: "If the master-factory definition has landed in the intro, use the proposed master-factory heading. If it is pending, hold the new heading. If it is cut, use the plain not-ready fallback. Keep the contents heading and album label aligned and preserve the opener's warning."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 14
    wrappingWidth: 190
---
flowchart TD
  DEF{{"`**Intro definition status?**<br/>Master factory`"}}
  MASTER["`**Use proposed heading**<br/>Why SASE falls short<br/>of the master factory`"]
  HOLD["`**Hold new heading**<br/>Definition must land first`"]
  PLAIN["`**Use fallback heading**<br/>Why SASE still<br/>isn't ready`"]
  PAIR["`**Change both together**<br/>Contents heading + album label`"]
  WARN["`**Keep opener warning**<br/>SASE isn't ready;<br/>full alpha warning`"]
  DEF -.->|Landed| MASTER
  DEF -.->|Pending| HOLD
  DEF -.->|Cut| PLAIN
  MASTER -.->|If selected| PAIR
  PLAIN -.->|If selected| PAIR
  PAIR -.->|Preserve in either case| WARN
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class DEF,HOLD decision
  class MASTER,PLAIN focus
  class PAIR,WARN outcome
  class MASTER,HOLD,PLAIN,PAIR,WARN proposed
```
