# Diagram proposals: Finishing the SASE blog post: from a full album to a v1 draft

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1__final.md
producer: research.7m.image
check: "mmdc 12.0.0 with the PDF-mirroring config and Puppeteer --no-sandbox rendered 1 of 1 Mermaid diagrams"
```

## dated-tour-fallback

```yaml
anchor: |-
  future-work list, conclusion, anchor-tier tour only) and move the rest to `later`.
question: |-
  When does the tour fallback activate, and what happens to unfinished material?
illustrates: |-
  The third-milestone fallback waits until its date, then keeps the core cut and moves the rest to `later` if tour sections remain open.
caption: At the proposed third milestone, unfinished tour sections trigger a core cut and deferral; either draft proceeds to rewrite and checks.
review: "565.391×812 px, fit 100.0%; question, source-trace, labels, arrowheads, crossings, reading direction, and visual checks passed; 1 revision over 2 look rounds"
```

```mermaid
---
title: "Proposed SASE essay: when should the tour be cut?"
accTitle: "The proposed third-milestone fallback"
accDescr: "Continue section drafting before the proposed third milestone, around December 19. At that checkpoint, unfinished tour sections trigger a core cut and deferral of the rest. Either draft proceeds to rewrite and checks around December 26."
config:
  flowchart:
    rankSpacing: 30
    nodeSpacing: 24
    wrappingWidth: 230
---
flowchart TD
  DRAFT["`**Before the third milestone**<br/>Continue section drafting`"]
  CHECK{{"`**Tour still unfinished?**`"}}
  FULL["`**Keep planned scope**<br/>Tour sections are complete`"]
  CORE["`**Core cut; defer the rest**<br/>Narrative, future work, anchor-tier tour`"]
  REWRITE["`**Either draft: rewrite + checks**<br/>~Dec 26 proposed`"]
  DRAFT -.->|"Only at the third milestone<br/>~Dec 19 proposed"| CHECK
  CHECK -.->|"No"| FULL
  CHECK -.->|"Yes"| CORE
  FULL -.->|"Then"| REWRITE
  CORE -.->|"Then"| REWRITE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class DRAFT focus
  class CHECK decision
  class FULL,CORE,REWRITE outcome
  class DRAFT,CHECK,FULL,CORE,REWRITE proposed
```
