# Diagram proposals: Ship sase 0.20.0 from a frozen commit, after one small repair

Proposals for the swarm linker. Each diagram restates only what the source report says.

```yaml
source: research:202612/sase_release_train_frozen_commit/sase_release_train_frozen_commit__final.md
producer: sase-264.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## rehearsal-commit

```yaml
anchor: |-
  newer PR head contains the repair and has a published core by then
question: |-
  Which commit should sase rehearse, and when should it change?
illustrates: |-
  The proposal selects a newer head only with the repair and a published core, then uses
  the rehearsal result to choose between retrying, refreezing and seeking approval.
caption: For either proposed candidate, retry flaky tests on the same commit and fix real bugs on master before freezing again.
review: "678.125×984 px, fit 90.7%, question and visual checks passed, 1 revision"
```

```mermaid
---
title: "Which commit should sase rehearse for 0.20.0?"
accTitle: "Proposed choice of rehearsal commit and retry policy"
accDescr: "Either no newer head or an unready one leaves pull request 327's original head plus the repair as the candidate. A newer head needs the repair and a published core. On either candidate, judge qualify and exercise. Retry flakes on the same commit and fix genuine bugs on master before freezing again."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 22
    wrappingWidth: 230
---
flowchart TD
  NEW{{"`**Newer head for<br/>pull request 327?**`"}}
  READY{{"`**Fix included and<br/>sase-core on PyPI?**`"}}
  ORIG["`**Use 11db3e2829**<br/>Add the confirmation fix`"]
  LATEST["`**Use the newer head**<br/>Fix already included`"]
  JOBS{{"`**Rehearsal result?**<br/>qualify and exercise`"}}
  RETRY["`**Rerun failed jobs**<br/>Same commit`"]
  ASK["`**Ask Bryan to approve**<br/>the tested commit`"]
  FIX["`**Fix master first**<br/>Freeze again`"]
  NEW -.->|"No"| ORIG
  NEW -.->|"Yes"| READY
  READY -.->|"No"| ORIG
  READY -.->|"Yes"| LATEST
  ORIG -.->|"Rehearse"| JOBS
  LATEST -.->|"Rehearse"| JOBS
  JOBS -.->|"Flaky test"| RETRY
  JOBS -.->|"Both pass"| ASK
  JOBS -.->|"Real bug"| FIX
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class NEW,READY,JOBS decision
  class ORIG,LATEST,RETRY,FIX focus
  class ASK outcome
  class NEW,READY,JOBS,ORIG,LATEST,RETRY,FIX,ASK proposed
```

## release-notes-limit

```yaml
anchor: |-
  PR 327 leaves out 350 of 690 features and fixes.
question: |-
  How should sase handle more than 500 unreleased commits now and on later releases?
illustrates: |-
  The 500-commit lookback explains the missing entries in pull request 327 and the
  proposed cutoff for future runs of release_cut.
caption: Disclose the missing entries for 0.20.0 and have the proposed release tool stop future cuts above 500 unreleased commits.
review: "606.359×529 px, fit 100.0%, question and visual checks passed, 1 revision"
```

```mermaid
---
title: "How should sase handle the 500-commit limit?"
accTitle: "Release notes for 0.20.0 and the proposed safeguard"
accDescr: "Release-please looks back 500 commits by default. Pull request 327 omits 350 of 690 features and fixes. Disclose this gap for 0.20.0. For future releases the proposed release_cut tool would stop when more than 500 commits are unreleased."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 24
    wrappingWidth: 246
---
flowchart TB
  subgraph FUTURE["Proposed for later releases"]
    direction TB
    COUNT["`**Unreleased commits**<br/>Since the last release`"]
    TOOL["`**release_cut**<br/>Proposed release tool`"]
    STOP["`**Proposed response**<br/>Stop the release`"]
    COUNT -.->|"Check the count"| TOOL
    TOOL -.->|"More than 500 commits<br/>await release"| STOP
  end
  subgraph NOW["sase 0.20.0 · Pull request 327"]
    direction TB
    HISTORY["`**Unreleased commits**<br/>991 since 0.19.0`"]
    LIMIT["`**release-please**<br/>Reads 500 by default`"]
    NOTE["`**Proposed response**<br/>Disclose the gap and ship`"]
    HISTORY -->|"Generate notes"| LIMIT
    LIMIT -.->|"350 of 690 features<br/>and fixes missing"| NOTE
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class HISTORY,LIMIT,COUNT,TOOL focus
  class NOTE,STOP outcome
  class NOTE,COUNT,TOOL,STOP proposed
  style NOW fill:none,stroke:#3B78C2
  style FUTURE fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

## failed-release-recovery

```yaml
anchor: |-
  Without these fixes, 0.20.0 would reach PyPI but the run would end red
question: |-
  Can a failed release already be on PyPI, and when can a retry help?
illustrates: |-
  A refused upload leaves nothing on PyPI, while a broken confirmation job can leave the
  package on PyPI and the GitHub release in draft.
caption: Correcting publisher settings can let a refused upload resume, but the same tag will rerun the broken confirmation checks.
review: "521.516×692 px, fit 100.0%, question and visual checks passed, 0 revisions"
```

```mermaid
---
title: "Can a failed sase release already be on PyPI?"
accTitle: "Two release failures with different recovery paths"
accDescr: "Wrong publisher settings block the upload and can be corrected before resuming. If a broken confirmation job runs after upload, the package is already on PyPI and the GitHub release stays a draft. The same tag retains that broken workflow."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 32
    wrappingWidth: 242
---
flowchart TD
  FAIL{{"`**Which failure occurred?**`"}}
  TRUST["`**Upload refused**<br/>Nothing published`"]
  LIVE["`**Already on PyPI**<br/>GitHub release stays a draft`"]
  CORRECT["`**Correct PyPI settings**<br/>Trust release.yml`"]
  TAG["`**Same tag**<br/>Same broken workflow`"]
  RESUME["`**Run mode=resume**<br/>Release can finish`"]
  AGAIN["`**Confirmation fails again**<br/>Draft remains`"]
  FAIL -->|"Wrong publisher settings"| TRUST
  FAIL -->|"Broken confirmation job"| LIVE
  TRUST -.->|"To recover"| CORRECT
  CORRECT -.->|"After correction"| RESUME
  LIVE -.->|"If retried"| TAG
  TAG -->|"Reruns broken checks"| AGAIN
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class FAIL decision
  class TRUST,LIVE,TAG,AGAIN risk
  class CORRECT,RESUME outcome
  class CORRECT,RESUME proposed
```
