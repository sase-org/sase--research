# Diagram proposals: Thirteen `is_relative_to` helpers: verification and consolidation plan

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/thirteen_is_relative_to_helpers/thirteen_is_relative_to_helpers__final.md
producer: research.6p.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 1 of 1 Mermaid diagrams"
```

## resolving-containment-errors

```yaml
anchor: |-
  This matches the sase-core `AGENTS.md` convention "canonicalize both sides of a path
question: |-
  How would is_under handle path resolution and failure?
illustrates: |-
  The proposed is_under expands and resolves both operands before containment, with either resolution's OSError returning False and equality counting as contained.
caption: "The proposed is_under resolves both operands, returns False on OSError, and includes equality in containment."
review: "527.941x760 px, fit 100%; question, source, unique-anchor, and visual checks passed; 0 revisions; dashed arrows show proposed evaluation flow; any incoming False branch returns False"
```

```mermaid
---
title: "Proposed is_under: resolution and failure paths"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 22
    wrappingWidth: 260
---
flowchart TD
  PATH["`**Resolve path**<br/>expanduser; resolve(strict=False)`"]
  ROOT["`**Resolve root**<br/>expanduser; resolve(strict=False)`"]
  CONTAINS{{"`**Equal or descendant?**`"}}
  YES["`**True**<br/>Contained after resolution`"]
  NO["`**False**<br/>Error or outside root`"]
  PATH -.->|Success| ROOT
  PATH -.->|OSError| NO
  ROOT -.->|"Success: both resolved"| CONTAINS
  ROOT -.->|OSError| NO
  CONTAINS -.->|Yes| YES
  CONTAINS -.->|No| NO
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class PATH,ROOT focus
  class CONTAINS decision
  class YES,NO outcome
  class PATH,ROOT,CONTAINS,YES,NO proposed
```
