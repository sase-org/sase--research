# Diagram proposals: Carrying a Bob task's links onto its bead

Proposals for the swarm linker to place or omit. Each figure restates the lead report.

```yaml
source: research:202612/bob_task_link_mirroring/bob_task_link_mirroring__final.md
producer: research.sase-24k.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## linked-task-output

```yaml
anchor: |-
  This replaces the `Related:` block inside the quoted task.
question: |-
  What does a visible linked task add at dispatch?
illustrates: |-
  The proposed Linked Tasks section gives each visible task a line and uses bead status, existing links and extra content to decide what else to add.
caption: The proposal preserves existing links and attaches a snapshot only when a task without a bead has rows or media.
review: "774.828×650 px, fit 84.3%. Question and visual checks passed. All four outcomes and their branches are clear. 1 revision."
```

```mermaid
---
title: "What does a visible linked task add at dispatch?"
accTitle: "What does a visible linked task add at dispatch?"
accDescr: "The proposal gives each visible task a line. Keep existing links or add a local link. Without a bead, only extra rows or media call for a snapshot."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  LINE["`**Linked Tasks proposal**<br/>One line per visible task`"]
  TARGET{{"`**Target has a bead?**`"}}
  EXISTS{{"`**Link on either bead?**`"}}
  BODY{{"`**Rows or media?**`"}}
  KEEP["`**Keep link**<br/>Preserve reason`"]
  CREATE["`**Link locally**<br/>Use Bob’s words`"]
  COPY["`**Second note**<br/>Attach snapshot`"]
  TITLE["`**Title only**<br/>Line is enough`"]
  LINE -.-> TARGET
  TARGET -.->|Yes| EXISTS
  TARGET -.->|No| BODY
  EXISTS -.->|Yes| KEEP
  EXISTS -.->|No| CREATE
  BODY -.->|Yes| COPY
  BODY -.->|No| TITLE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class LINE focus
  class TARGET,EXISTS,BODY decision
  class KEEP,CREATE,COPY,TITLE outcome
  class LINE,TARGET,EXISTS,BODY,KEEP,CREATE,COPY,TITLE proposed
```

## bead-lookup

```yaml
anchor: |-
  by matching the target's agent link to `bob agents list`.
question: |-
  How would the bridge find a linked task’s bead?
illustrates: |-
  The bridge currently treats a rejected bead ID as missing, while the proposal matches agent links across machines and uses a local fallback for recent drafts.
caption: The proposed lookup checks Bob’s agent list across machines and can use the local ledger for a newly drafted bead.
review: "798.922×541 px, fit 81.7%. Question and visual checks passed. The failure and the proposed fallback read clearly from left to right. 1 revision."
```

```mermaid
---
title: "How would the bridge find a linked task’s bead?"
accTitle: "How would the bridge find a linked task’s bead?"
accDescr: "Today a prefixed ID fails the local lookup. The proposed lookup matches the agent link across machines and can fall back to the local ledger for a new draft."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TD
  subgraph NEXT["Proposed"]
    direction TB
    NEW["`**Draft link**<br/>Target’s agent link`"]
    LIST["`**Bead lookup**<br/>bob agents list`"]
    RESULT["`**Match**<br/>Bead, project, visibility`"]
    LEDGER["`**Local ledger**<br/>Check recent draft`"]
    NEW -.->|match across machines| LIST
    LIST -.->|found| RESULT
    LIST -.->|fallback for new draft| LEDGER
  end
  subgraph TODAY["Today"]
    direction TB
    NOW["`**Draft link**<br/>Adds bead: prefix`"]
    LOCAL["`**Bead lookup**<br/>Bare IDs only`"]
    MISS["`**Treated as missing**<br/>No link written`"]
    NOW -->|checks own store| LOCAL
    LOCAL -->|rejects prefixed ID| MISS
  end
  style TODAY fill:none,stroke:#3B78C2
  style NEXT fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class NOW,LOCAL focus
  class MISS risk
  class NEW,LIST,RESULT,LEDGER outcome
  class NEW,LIST,RESULT,LEDGER proposed
```

## public-bead-privacy

```yaml
anchor: |-
  Run the existing exposure check on the linked task.
question: |-
  What may a public bead show?
illustrates: |-
  The proposed checks distinguish hiding an entire linked task from omitting just the line or file that contains a raw link.
caption: Either privacy failure would hide the task, while a raw link would exclude the affected line or file.
review: "641.728×760 px, fit 100.0%. Question and visual checks passed. Both privacy failures and the separate raw link check are clear. 0 revisions."
```

```mermaid
---
title: "What may a public bead show?"
accTitle: "What may a public bead show?"
accDescr: "Under the proposal a failed exposure check or a nonpublic, unknown or missing route hides a task. A raw link excludes the affected line or file."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 30
    wrappingWidth: 260
---
flowchart TD
  EXP{{"`**Passes the exposure check?**`"}}
  ROUTE{{"`**Routes to a public project?**`"}}
  RAW{{"`**Raw link in line or file?**`"}}
  HIDE["`**Hide and count task**<br/>Either privacy failure`"]
  OMIT["`**Omit and count**<br/>Affected line or file`"]
  SHOW["`**Allowed by proposal**<br/>Linked title or text`"]
  EXP -.->|No| HIDE
  EXP -.->|Yes| ROUTE
  ROUTE -.->|"Private, unknown<br/>or no project"| HIDE
  ROUTE -.->|Yes| RAW
  RAW -.->|Yes| OMIT
  RAW -.->|No| SHOW
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class EXP,ROUTE,RAW decision
  class HIDE,OMIT risk
  class SHOW outcome
  class EXP,ROUTE,RAW,HIDE,OMIT,SHOW proposed
```
