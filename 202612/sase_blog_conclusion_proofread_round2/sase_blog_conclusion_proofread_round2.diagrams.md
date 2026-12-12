# Diagram proposals: SASE blog Conclusion, second proofread

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/sase_blog_conclusion_proofread_round2/sase_blog_conclusion_proofread_round2__final.md
producer: research.94.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 1 of 1 Mermaid diagrams; Puppeteer --no-sandbox; broken-source check exited nonzero"
```

## section-split-support

```yaml
anchor: |-
  Move footnote definitions and zettel links
question: |-
  If the author chooses a split, which supporting notes belong with each section?
illustrates: |-
  Either section_split branch moves footnote definitions and zettel links with their sections, keeping factory-argument support in section 6 and closing support in section 7.
caption: Under either split option, footnotes and linked notes stay with their section; SWEs means software engineers.
review: "687.672x577 px, fit 94.9%; question, source-trace and visual checks passed; 1 revision; no visible arrows or crossings; conditional self footnote retained"
```

```mermaid
---
title: "Proposed split: which notes belong together?"
accTitle: "Supporting material under either proposed section split"
accDescr: "Section 6 keeps the factory argument's footnotes and three zettel links. Section 7 keeps the Jackson footnote and two concluding zettel links. The self footnote is kept only if its decision retains it."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 18
    wrappingWidth: 220
---
flowchart TB
  subgraph S7["Section 7 · Conclusion (proposed)"]
    direction TB
    F7["`**Footnote definition**<br/>jackson`"]
    Z71["`**Tree Shaker Not a Jelly Maker**<br/>Note link`"]
    Z72["`**Out of Tokens**<br/>Note link`"]
    F7 ~~~ Z71 ~~~ Z72
  end
  subgraph S6["Section 6 · factory argument (proposed)"]
    direction TB
    F6["`**Footnote definitions**<br/>gill · scale · self (if kept)`"]
    Z61["`**SWEs Only Build Factories Now**<br/>Note link`"]
    Z62["`**Monorepo Tools are Trending**<br/>Note link`"]
    Z63["`**Recursive SASE Improvement**<br/>Note link`"]
    F6 ~~~ Z61 ~~~ Z62 ~~~ Z63
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class F6,Z61,Z62,Z63 focus
  class F7,Z71,Z72 outcome
  class F6,Z61,Z62,Z63 proposed
  class F7,Z71,Z72 proposed
  style S6 fill:none,stroke:#3B78C2,stroke-dasharray:5 3
  style S7 fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```
