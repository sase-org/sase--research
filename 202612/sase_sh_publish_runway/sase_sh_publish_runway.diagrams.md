# Diagram proposals: Prepping sase.sh so publishing the SASE essay is mechanical

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/sase_sh_publish_runway/sase_sh_publish_runway__final.md
producer: research.7q.image
check: "mmdc 12.0.0 with --no-sandbox and the PDF-mirroring config rendered 1 of 1 Mermaid diagrams"
```

## temporary-preview-storage

```yaml
anchor: |-
  Never write a draft into the repo
question: |-
  Why must a preview stay outside the repository?
illustrates: |-
  Temporary previews stay outside the public repository because host finalizers commit workspace contents and every push to master deploys.
caption: Temporary previews avoid the repository path where host finalizers commit drafts and a push to master deploys them.
review: "679.812×553 px, fit 96.0%; question and visual checks passed; 0 revisions; batch count and unique anchor verified"
```

```mermaid
---
title: "Why must a preview stay outside the repository?"
accTitle: "Proposed preview storage versus repository exposure"
accDescr: "A temporary preview is served on the tailnet for phone reading. A draft in the repository can be committed by host finalizers; any push to master deploys it."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 22
    wrappingWidth: 180
---
flowchart TB
  subgraph PREVIEW["Proposed preview: temporary storage"]
    direction TB
    TEMP["`**Preview output**<br/>Temporary directory`"]
    PHONE["`**Tailnet preview**<br/>Read on your phone`"]
    TEMP -.->|"serve on tailnet"| PHONE
  end
  subgraph RISK["Forbidden preview: repository storage"]
    direction TB
    DRAFT["`**Draft output**<br/>Agent workspace repository`"]
    COMMIT["`**Host finalizers**<br/>Commit workspace contents`"]
    LIVE["`**Live site**<br/>Draft deploys`"]
    DRAFT -->|"finalizers include it"| COMMIT
    COMMIT -->|"if pushed to master"| LIVE
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class TEMP,PHONE focus
  class TEMP,PHONE proposed
  class DRAFT,COMMIT,LIVE risk
  style PREVIEW fill:none,stroke:#3B78C2
  style RISK fill:none,stroke:#C0392B
```
