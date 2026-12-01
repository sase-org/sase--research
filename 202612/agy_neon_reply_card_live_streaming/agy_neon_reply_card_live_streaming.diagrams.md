# Diagram proposals: Reply-Card Live Streaming for Gemini Neon: Consolidated Root Cause and Fix

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/agy_neon_reply_card_live_streaming/agy_neon_reply_card_live_streaming__final.md
producer: research.74.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 1 of 1 Mermaid diagrams; Puppeteer --no-sandbox"
```

## thinking-tail-routing

```yaml
anchor: |-
  Deduplicate by `step_index`; skip steps whose `content` is non-empty
question: |-
  Which thinking records are displayed, skipped, or disable the proposed tail?
illustrates: |-
  The proposed transcript tail deduplicates by `step_index`, skips steps with non-empty `content`, and disables itself on input failures while leaving Phase 1 output intact.
caption: The proposed tail skips duplicate or visible-text steps; collector failure preserves stream-json output, and thoughts never enter the returned answer.
review: "725.703x837 px, fit 90.0%; question, source tracing, arrow and label checks passed; 0 revisions, 1 visual look"
```

```mermaid
---
title: "Which thoughts reach the Reply card?"
accTitle: "Proposed thinking-tail filtering and failure isolation"
accDescr: "The proposed tail disables itself on missing, malformed or changed input, skips duplicate and visible-text steps, and keeps other thoughts for display only."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TD
  subgraph TAIL["Proposed transcript tail"]
    INPUT["`**Thinking tail**<br/>Reads planner thoughts`"]
    VALID{{"`**Input usable?**`"}}
    SEEN{{"`**Duplicate or visible text?**`"}}
    OFF["`**Tail disabled**<br/>At most one diagnostic<br/>Phase 1 intact`"]
    SKIP["`**Skip thought**<br/>Avoid duplicate display`"]
    KEEP["`**Display-only thought**<br/>Capped reply chunk + raw record`"]
    INPUT -.->|"check input"| VALID
    VALID -.->|"missing, malformed<br/>or schema drift"| OFF
    VALID -.->|"usable"| SEEN
    SEEN -.->|"yes"| SKIP
    SEEN -.->|"no"| KEEP
  end
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class INPUT,OFF,SKIP muted
  class VALID,SEEN decision
  class KEEP outcome
  class INPUT,VALID,SEEN,OFF,SKIP,KEEP proposed
  style TAIL fill:none,stroke:#6B7280
```
