# Diagram proposals: A plan companion for research swarms

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/research_swarm_plan_companion/research_swarm_plan_companion__final.md
producer: research.7s.image
check: "mmdc 12.0.0 with --no-sandbox and the PDF-mirroring config rendered 2 of 2 Mermaid diagrams"
```

## invocation-timing

```yaml
anchor: |-
  by a standalone `#research/plan` (with an explicit `@research:` ref)
question: |-
  Why offer both plan=true and standalone #research/plan?
illustrates: |-
  The standalone #research/plan serves after-the-fact custom requests that a launch-time flag cannot express, while automatic swarms reuse the same companion macro.
caption: "Either route invokes #research/plan: automate known requests at launch, or express outcome-dependent custom scope afterward."
review: "504.328x740 px, fit 100.0%; question, labels, arrows, source trace and visual checks passed; 1 revision to clarify custom scope"
```

```mermaid
---
title: "Proposed: which planning entry point fits the request?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 20
    wrappingWidth: 220
---
flowchart TD
  Q{{"`**Custom scope needs findings?**`"}}
  AUTO["`**Swarm flag**<br/>plan=true at launch`"]
  FIND["`**Research findings**<br/>Choose custom scope`"]
  SOLO["`**Standalone invocation**<br/>Explicit research reference`"]
  MACRO["`**#research/plan**<br/>Reusable planning instructions`"]
  Q -.->|"No: request known"| AUTO
  Q -.->|"Yes: decide afterward"| FIND
  FIND -.->|"express custom request"| SOLO
  AUTO -.->|"invoke automatically"| MACRO
  SOLO -.->|"invoke explicitly"| MACRO
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class Q decision
  class AUTO,FIND,SOLO focus
  class MACRO outcome
  class Q,AUTO,FIND,SOLO,MACRO proposed
```

## queue-inheritance

```yaml
anchor: |-
  `_plan_queue` local that honors the swarm's `runners`/`priority` but omits `w=0.25`.
question: |-
  How could research queue weight affect the later coding session?
illustrates: |-
  A separate _plan_queue avoids the shared quarter-weight admission whose inherited metadata risks under-counting the coder session; the coder weight remains a live-validation target.
caption: "A separate planner queue avoids quarter-weight inheritance; gate and re-exec preservation are verified, while the coding-session weight still needs live validation."
review: "689.234x505 px, fit 94.7%; question, labels, arrows, conditional claims, source trace and visual checks passed; 0 revisions"
```

```mermaid
---
title: "Proposed planner: why use a separate queue?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 24
    wrappingWidth: 220
---
flowchart TB
  subgraph SHARED["If the planner reused the research queue"]
    direction TB
    S1["`**Planner admission**<br/>Shared queue: weight 0.25`"]
    S2["`**Plan gate / re-exec**<br/>Weight 0.25 preserved`"]
    S3["`**Coding session**<br/>Risk: weight 0.25`"]
    S1 -.->|"metadata inheritance"| S2
    S2 -.->|"downstream risk"| S3
  end
  subgraph OWN["Proposed: separate planner queue"]
    direction TB
    P1["`**Planner admission**<br/>Own queue: default weight`"]
    P2["`**Plan gate / re-exec**<br/>Default weight preserved`"]
    P3["`**Coding session**<br/>Validate weight 1.0`"]
    P1 -.->|"metadata inheritance"| P2
    P2 -.->|"expected inheritance"| P3
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class S1,S2,S3 risk
  class P1,P2 focus
  class P3 outcome
  class S1,S2,S3,P1,P2,P3 proposed
  style SHARED fill:none,stroke:#C0392B
  style OWN fill:none,stroke:#3B78C2
```
