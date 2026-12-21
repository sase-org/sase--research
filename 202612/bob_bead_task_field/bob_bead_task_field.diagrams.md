# Diagram proposals: Dedicated Obsidian Task Field for Bob Task Beads (`^bob-bead-task-field`)

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/bob_bead_task_field/bob_bead_task_field__final.md
producer: research.a0.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 2 of 2 Mermaid diagrams"
```

## bob-task-requirement

```yaml
anchor: |-
  rejects blank strings when `bob_task` or `requested_changes` is passed
question: |-
  When is Bob Task required?
illustrates: |-
  The proposal requires a nonblank snapshot for new split drafts, skips absent or
  blank sections on existing beads, and shows stored task text in a fenced field
  when the Bob plugin is missing.
caption: "The proposed catalog keeps Bob Task optional for historical beads while the writer rejects blank snapshots on new split drafts."
review: "768.857×538 px, fit 84.9%; question and visual checks passed; 2 look rounds, 2 revisions including a fit correction"
```

```mermaid
---
title: "When is Bob Task required?"
accTitle: "Proposed rules for drafting and reading Bob Task"
accDescr: "The catalog permits an absent field. New split drafts reject blank snapshots. Readers skip missing or blank sections. Stored text appears as Bob Task or as a fenced field without the plugin."
config:
  layout: dagre
  flowchart:
    rankSpacing: 14
    nodeSpacing: 12
    wrappingWidth: 215
---
flowchart TD
  SPEC["`**Proposed Bob Task**<br/>Optional in the catalog`"]
  DRAFT{{"`**Nonblank text?**`"}}
  READ{{"`**Nonblank field?**`"}}
  REJECT["`**Reject draft**<br/>Hide value<br/>in error`"]
  SAVE["`**bob_task**<br/>Save sanitized<br/>text verbatim`"]
  OMIT["`**Skip section**<br/>No heading`"]
  PLUGIN{{"`**sase-bob?**`"}}
  SHOW["`**Bob Task**<br/>Above<br/>Description`"]
  FALLBACK["`**bob_task**<br/>Fenced text`"]
  SPEC -.->|"New split draft"| DRAFT
  SPEC -.->|"Stored bead"| READ
  DRAFT -.->|"No"| REJECT
  DRAFT -.->|"Yes"| SAVE
  READ -.->|"No"| OMIT
  READ -.->|"Yes"| PLUGIN
  PLUGIN -.->|"Installed"| SHOW
  PLUGIN -.->|"Missing"| FALLBACK
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class SPEC,SAVE,OMIT,SHOW,FALLBACK focus
  class DRAFT,READ,PLUGIN decision
  class REJECT risk
  class SPEC,DRAFT,READ,REJECT,SAVE,OMIT,PLUGIN,SHOW,FALLBACK proposed
```

## compact-bead-view

```yaml
anchor: |-
  and fold multi-line `Description` whenever promoted sections are present
question: |-
  What does the proposed compact bead view show?
illustrates: |-
  The proposed compact view keeps Description visible without promoted sections,
  but with them it previews up to 12 rendered lines per section and folds a
  multiline Description until the reader opens the full view.
caption: "With promoted sections, the compact view folds only multiline descriptions, and either branch leads to the full text with `zz` or `V`."
review: "600.273×850 px, fit 100.0%; question and visual checks passed; 2 look rounds, 1 revision"
```

```mermaid
---
title: "What does the proposed compact bead view show?"
accTitle: "Proposed compact and full terminal views"
accDescr: "The compact view keeps Description visible without promoted sections. With sections it caps each preview at twelve rendered lines and folds only a multiline Description. Press zz or V for full text."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  Q{{"`**Any nonblank<br/>promoted sections?**`"}}
  OLD["`**Description**<br/>Keep all lines if present`"]
  TASK["`**Preview each section**<br/>Up to 12 rendered lines`"]
  LENGTH{{"`**Multiline Description?**`"}}
  FOLD["`**Fold Description**<br/>Show the line count`"]
  SINGLE["`**Single line**<br/>Show only if present`"]
  FULL["`**Full view**<br/>Show all available lines`"]
  Q -.->|"No"| OLD
  Q -.->|"Yes"| TASK
  TASK -.-> LENGTH
  LENGTH -.->|"Yes"| FOLD
  LENGTH -.->|"No"| SINGLE
  FOLD -.->|"zz or V"| FULL
  SINGLE -.->|"zz or V"| FULL
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class TASK,FOLD focus
  class OLD,SINGLE,FULL outcome
  class Q,LENGTH decision
  class Q,OLD,TASK,LENGTH,FOLD,SINGLE,FULL proposed
```
