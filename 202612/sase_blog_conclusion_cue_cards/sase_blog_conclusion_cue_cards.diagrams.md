# Diagram proposals: Conclusion cue cards: one visible bullet per close record, and how to write the section

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/sase_blog_conclusion_cue_cards/sase_blog_conclusion_cue_cards__final.md
producer: research.8v.image
check: "mmdc 12.0.0 with --no-sandbox and the PDF-mirroring config rendered 1 of 1 Mermaid diagrams; malformed-input control exited nonzero"
```

## claim-and-cue-card

```yaml
anchor: |-
  PROPOSED CLAIM must embed the operative spoken wording and the reader instruction
question: |-
  Why can the track retain a stale claim while the author drafts from new guidance?
illustrates: |-
  The track can show both an unchanged claim and operative spoken wording; the cue card guides dictation while claim rewrites wait for dictation or a later explicit pass.
caption: "The cleanup leaves claim fields untouched; the cue card guides dictation, and claim rewrites wait for dictation or a later explicit pass."
review: "558x881.906 px, fit 100.0%; question, source-trace, and PNG visual checks passed; 1 visual revision; batch passed on round 1"
```

```mermaid
---
title: "Proposed cleanup: why does the old claim remain?"
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 16
    wrappingWidth: 190
---
flowchart TB
  subgraph RECORD["Source record: proposed cleanup"]
    CLAIM["`**Claim field**<br/>Preserved during cleanup`"]
    CARD["`**New cue card**<br/>Operative spoken wording`"]
  end
  subgraph TRACK["Generated section track"]
    QUOTE["`**Quoted claim**<br/>May remain stale`"]
    GUIDE["`**Visible cue card**<br/>Guides the author's words`"]
  end
  AUTHOR["`**Author dictates**<br/>Claim may change then or later`"]
  CLAIM -->|"appears as"| QUOTE
  CARD -.->|"would appear as"| GUIDE
  GUIDE -.->|"would guide"| AUTHOR
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class CLAIM,QUOTE muted
  class CARD,GUIDE focus
  class AUTHOR outcome
  class CARD,GUIDE,AUTHOR proposed
  style RECORD fill:none,stroke:#6B7280
  style TRACK fill:none,stroke:#3B78C2
```
