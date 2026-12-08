# Diagram proposals: Which bob-cli epic should anchor the new `how_i_use_sase` record?

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/how_i_use_sase_epic_pick/how_i_use_sase_epic_pick__final.md
producer: research.8m.image
check: "mmdc 12.0.0 with the PDF-mirroring config and Puppeteer --no-sandbox rendered 1 of 1 Mermaid diagrams; malformed input correctly exited nonzero"
```

## project-cancel-before-after

```yaml
anchor: |-
  tasks closed with one reversible gesture and a shared Cancel-Log stamp
question: |-
  What changed for tasks when their project was canceled?
illustrates: |-
  Before the fix, canceling a project's `^prj` resurrected dead tasks as Ticklers and stranded the rest; after the fix, all 35 tasks closed with a shared Cancel-Log stamp.
caption: "Bob's fixed project cancellation closed 35 tasks with a shared Cancel-Log stamp, replacing the documented resurrection and stranding failures."
review: "787.547x397 px, fit 82.9%; question, source trace, arrowheads, labels, reading order and visual checks passed; 1 revision, 2 visual reviews"
```

```mermaid
---
title: "What changed when a project was canceled?"
accTitle: "Project cancellation before and after the fix"
accDescr: "Before the fix, canceling a project resurrected dead tasks as Ticklers and stranded the rest. After the fix, Bryan canceled a project and all 35 tasks closed with a shared Cancel-Log stamp."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 16
    wrappingWidth: 170
---
flowchart TB
  subgraph AFTER["After the fix: live use"]
    direction TB
    NEW["`**Cancel project**<br/>Bryan, 21:16 EST`"]
    CLOSED["`**35 tasks closed**<br/>Shared Cancel-Log stamp`"]
    NEW -->|closed together| CLOSED
  end
  subgraph BEFORE["Before the fix"]
    direction TB
    OLD["`**Cancel project**`"]
    DEAD["`**Dead tasks**<br/>Resurrected as Ticklers`"]
    REST["`**Remaining tasks**<br/>Stranded`"]
    OLD -->|caused| DEAD
    OLD -->|left| REST
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class OLD,NEW focus
  class DEAD,REST risk
  class CLOSED outcome
  style BEFORE fill:none,stroke:#C0392B
  style AFTER fill:none,stroke:#2E7D4F
```
