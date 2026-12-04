# Diagram proposals: SASE Blog Zettel album, round 2: the records still worth adding

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/sase_blog_zettel_album_round2/sase_blog_zettel_album_round2__final.md
producer: research.7i.image
check: "mmdc 12.0.0 with --no-sandbox and the PDF-mirroring config rendered 1 of 1 Mermaid diagrams"
```

## monitor-completion

```yaml
anchor: |-
  a monitor is a named proc that
question: |-
  How does a monitor outlive its launching turn, and when is another model turn unnecessary?
illustrates: |-
  A monitor keeps the workspace claim after its launching turn ends, then wakes one follow-up when the command settles, while prepared completion after a green test can let the host commit without a follow-up LLM turn.
caption: Monitors outlive their launching turn; prepared completion after a green test can let the host commit without a follow-up model turn.
review: "484.609x466 px, fit 100.0%; reader question, source trace, labels, arrows, and visual checks passed; 2 visual revisions; broken-diagram nonzero-exit check passed"
```

```mermaid
---
title: "How does waiting outlive an agent turn?"
config:
  layout: dagre
  flowchart:
    rankSpacing: 32
    nodeSpacing: 18
    wrappingWidth: 240
---
flowchart TD
  TURN["`**Launching turn**<br/>Starts the monitor`"]
  MON["`**Monitor outlives turn**<br/>Keeps workspace claim<br/>No model tokens while waiting`"]
  NEXT["`**Exactly one follow-up**<br/>Another model turn`"]
  HOST["`**Host can commit**<br/>No follow-up model turn`"]
  TURN -->|launches| MON
  MON -->|ordinary command settles| NEXT
  MON -.->|prepared completion: green test| HOST
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class TURN,MON focus
  class NEXT,HOST outcome
```
