# Diagram proposals: Why SASE is still NOT ready

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/sase_blog_why_not_ready/sase_blog_why_not_ready__final.md
producer: research.95.image
check: "mmdc 12.0.0 with the PDF-mirroring config and Puppeteer --no-sandbox rendered 1 of 1 Mermaid diagrams"
```

## file-policy-feature-growth

```yaml
anchor: |-
  of course a year-old solo tool is messy; the failure is the missing *feature*
question: |-
  Why did file-size limits leave feature growth uncontrolled?
illustrates: |-
  The file-size policy capped files from day two, while both breadth-first exploration and the missing policy for saying no to a feature explain why the surface grew faster than routines could cut it.
caption: File-size limits constrained files; both breadth-first exploration and the missing feature policy allowed the surface to outgrow routine cuts.
review: "815.094x469 px, fit 80.1%; question, visual, source-trace and unique-anchor checks passed; 0 revisions; batch rendered 1 of 1 and a deliberately broken diagram exited nonzero"
```

```mermaid
---
title: "Why did file-size limits leave feature growth uncontrolled?"
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 20
    wrappingWidth: 180
---
flowchart TB
  subgraph FILES["File-level control existed"]
    direction TB
    LIMIT["`**File-size policy**<br/>Existed from day two`"]
    CAP["`**File size**<br/>Capped by policy`"]
    LIMIT -->|constrains| CAP
  end
  subgraph FEATURES["Feature-level control was missing"]
    direction TB
    BREADTH["`**Breadth-first exploration**<br/>Agents grow whole subsystems`"]
    MISSING["`**No feature policy**<br/>No rule for saying no`"]
    SURFACE["`**Feature surface**<br/>Outgrew routine cuts`"]
    BREADTH -->|grows| SURFACE
    MISSING -.->|leaves growth unconstrained| SURFACE
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class LIMIT,BREADTH focus
  class CAP outcome
  class MISSING,SURFACE risk
  style FILES fill:none,stroke:#3B78C2
  style FEATURES fill:none,stroke:#C0392B
```
