# Diagram proposals: A quarter-weight planner behind a coder weight boundary, and the linker's wait on `.final`

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/research_swarm_planner_weight_and_linker_wait/research_swarm_planner_weight_and_linker_wait__final.md
producer: research.69.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 1 of 1 Mermaid diagrams"
```

## direct-wait-report-delivery

```yaml
anchor: |-
  one `wait.artifacts` record with `wait_name = research.<id>.final` and the
question: |-
  Why can't the image wait supply the lead report?
illustrates: |-
  On an image-companion run, the linker's direct .final wait supplies the exact wait.artifacts research record required by step 1, while waiting only on .image leaves companion artifacts and fails closed.
caption: Keeping the direct lead wait supplies the required report; removing it leaves only companion artifacts and stops the linker.
review: "543.555x764 px, fit 100%; question, source-trace, and visual checks passed; 0 revisions; unique body anchor verified"
```

```mermaid
---
title: "Why can't the image wait supply the lead report?"
accTitle: "Direct waits determine report availability"
accDescr: "With an image companion, keeping the linker's direct final wait supplies the required lead report. Removing that wait leaves companion artifacts only and the linker stops with missing input."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 30
    wrappingWidth: 220
---
flowchart TD
  WAIT{{"`**Keep linker's .final wait?**`"}}
  LEAD["`**Lead report available**<br/>.final is a direct producer`"]
  IMAGE["`**Companion artifacts only**<br/>.image is the direct producer`"]
  MATCH["`**Required record found**<br/>Exact .final research label`"]
  MISSING["`**Lead report absent**<br/>No transitive artifacts`"]
  PASS["`**Input check passes**<br/>Linker can proceed`"]
  STOP["`**Linker stops**<br/>Missing input`"]
  WAIT -->|"Yes: recommended"| LEAD
  WAIT -.->|"No: rejected removal"| IMAGE
  LEAD -->|"supplies"| MATCH
  IMAGE -->|"leaves"| MISSING
  MATCH -->|"satisfies requirement"| PASS
  MISSING -->|"fails requirement"| STOP
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class WAIT decision
  class LEAD,MATCH,PASS outcome
  class IMAGE,MISSING,STOP risk
```
