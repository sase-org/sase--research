# Diagram proposals: Typical runtime vanishes when the agent header expands

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/tool_runs_expanded_header_parity/tool_runs_expanded_header_parity__final.md
producer: research.9b.image
check: "mmdc 12.0.0 with Puppeteer --no-sandbox and the PDF-mirroring config rendered 1 of 1 Mermaid diagrams"
```

## shared-header-paths

```yaml
anchor: |-
  Patching only the string leaves two formatters to drift again; the waiting bug shows
question: |-
  How does sharing the rendering path prevent the two header views from drifting?
illustrates: |-
  Sharing the overlay + summary.live merge and state-body formatter makes both live header views use the same content, with the expanded entry appending the short run ID and handoff suffix.
caption: The proposed shared live merge and state formatter preserve collapsed content while expanded entries append the run identifier (ID) and handoff.
review: "597.062x872 px, fit 100.0%; reader question, labels, arrows, source trace and visual checks passed; 1 revision; 2 look rounds; batch check and negative parser control passed"
```

```mermaid
---
title: "How does sharing the header renderer prevent drift?"
accTitle: "Current and proposed live header rendering paths"
accDescr: "Today separate collapsed and expanded formatters consume different live sources. The proposal shares both the live merge and state formatter, retaining chip content and appending run identity in the expanded view."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 20
    wrappingWidth: 260
---
flowchart TB
  subgraph TODAY["Today · separate live paths"]
    direction TB
    TE["`**Expanded formatter**<br/>Glance overlay only`"]
    TC["`**Collapsed formatter**<br/>Merges both live sources`"]
    TEOUT["`**Expanded entry**<br/>Progress · ID · handoff`"]
    TCOUT["`**Collapsed chip**<br/>Stage · elapsed · typical`"]
    TE -->|renders| TEOUT
    TC -->|renders| TCOUT
  end
  subgraph PROPOSAL["Proposed · shared live path"]
    direction TB
    MERGE["`**Shared live merge**<br/>Overlay + summary.live`"]
    FORMAT["`**Shared state formatter**<br/>One body for both views`"]
    PCOUT["`**Collapsed chip**<br/>Preserve existing content`"]
    PEOUT["`**Expanded entry**<br/>Same body + ID + handoff`"]
    MERGE -.->|feeds| FORMAT
    FORMAT -.->|renders| PCOUT
    FORMAT -.->|renders| PEOUT
  end
  TODAY ~~~ PROPOSAL
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class TC,TCOUT focus
  class TE,TEOUT risk
  class MERGE,FORMAT,PCOUT,PEOUT outcome
  class MERGE,FORMAT,PCOUT,PEOUT proposed
  style TODAY fill:none,stroke:#3B78C2
  style PROPOSAL fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```
