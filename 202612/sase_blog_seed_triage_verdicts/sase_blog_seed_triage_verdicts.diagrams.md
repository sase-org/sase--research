# Diagram proposals: Triage the last two SASE blog seeds: both fold, one claim needs its quote fixed

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/sase_blog_seed_triage_verdicts/sase_blog_seed_triage_verdicts__final.md
producer: research.9a.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 1 of 1 Mermaid diagrams; Puppeteer no-sandbox retry selected; malformed-input rejection passed"
```

## quote-correction-and-verification

```yaml
anchor: |-
  lead's own check settles it in favor of fixing:
question: |-
  Why fix Bach's quote now and still verify it on publication?
illustrates: |-
  Keep-capture drift and four unanimous Burkeman transcriptions favor fixing We to You, while Bach wording variants and uncertain location keep the verify-on-publish instruction.
caption: Correct “We” to “You” now; verify wording and location against Burkeman’s Audible edition before publication.
review: "558 x 904.672 px, fit 98.7%; question, source-trace and PNG visual checks passed; 1 revision; unique body anchor confirmed"
```

```mermaid
---
title: "Why fix Bach's quote and still verify it?"
accTitle: "Quote correction evidence and remaining uncertainty"
accDescr: "Capture drift and four Burkeman transcriptions support the proposed We-to-You correction. Variant Bach wording and uncertain Burkeman location support checking the Audible edition before publication. All incoming evidence contributes to its recommendation."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 190
---
flowchart TD
  subgraph FIXNOW["Proposed correction now — both reasons support it"]
    KEEP["`**Google Keep capture**<br/>Unsourced wording drift`"]
    READERS["`**Four Burkeman transcriptions**<br/>All use You`"]
    FIX["`**Proposed claim fix**<br/>We becomes You`"]
    KEEP -.->|"supports correction"| FIX
    READERS -.->|"supports wording"| FIX
  end
  subgraph CHECKLATER["Publication check — both uncertainties remain"]
    BACH["`**Bach secondary sources**<br/>We and You variants`"]
    PLACE["`**Burkeman location**<br/>Introduction or chapter 1?`"]
    VERIFY["`**Verify on publish**<br/>Check the Audible edition`"]
    BACH -.->|"check wording"| VERIFY
    PLACE -.->|"check location"| VERIFY
  end
  FIXNOW ~~~ CHECKLATER
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class KEEP,READERS focus
  class BACH,PLACE decision
  class FIX,VERIFY outcome
  class FIX,VERIFY proposed
  style FIXNOW fill:none,stroke:#3B78C2
  style CHECKLATER fill:none,stroke:#C77C02
```
