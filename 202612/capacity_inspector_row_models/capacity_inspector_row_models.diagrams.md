# Diagram proposals: Capacity inspector: show each row's model

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/capacity_inspector_row_models/capacity_inspector_row_models__final.md
producer: research.79.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 1 of 1 Mermaid diagrams; Puppeteer --no-sandbox"
```

## recorded-effort-visibility

```yaml
anchor: |-
  show the recorded effort", so nothing regresses.
question: |-
  When does a recorded effort suffix appear on a proposed language-model row?
illustrates: |-
  The proposed model token drops effort for all rows at narrow widths and otherwise uses the provider's honoured levels, while a missing capability hook preserves recorded effort.
caption: Proposed language-model rows hide effort at narrow widths; otherwise, supported levels or missing capability hooks permit the recorded suffix.
review: "752.945x760 px, fit 86.7%; question answered from PNG; labels, arrowheads, crossings, direction, and source trace checked; 0 revisions"
```

```mermaid
---
title: "Proposed LLM rows: show recorded effort?"
accTitle: "Proposed effort suffix rules for language-model rows"
accDescr: "For a language-model row with recorded effort, narrow layouts omit the suffix on every row. Otherwise a missing capability hook preserves the recorded effort; a present hook shows only honoured levels. Either qualifying branch reaches the show outcome."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 240
---
flowchart TD
  NARROW{{"`**Narrow layout?**`"}}
  ALLHIDE["`**Model only**<br/>Hide effort on all rows`"]
  KNOWN{{"`**Capability hook present?**`"}}
  HONOURED{{"`**Recorded level honoured?**`"}}
  SHOW["`**Show recorded effort**<br/>Append @effort`"]
  HIDE["`**Model only**<br/>Unsupported effort stays hidden`"]
  NARROW -.->|Yes| ALLHIDE
  NARROW -.->|No| KNOWN
  KNOWN -.->|"No: unknown capability"| SHOW
  KNOWN -.->|Yes| HONOURED
  HONOURED -.->|Yes| SHOW
  HONOURED -.->|No| HIDE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class NARROW,KNOWN,HONOURED decision
  class SHOW outcome
  class ALLHIDE,HIDE muted
```
