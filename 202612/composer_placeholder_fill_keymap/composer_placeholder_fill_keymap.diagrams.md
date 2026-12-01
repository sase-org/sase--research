# Diagram proposals: Fill composer placeholders without launching

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/composer_placeholder_fill_keymap/composer_placeholder_fill_keymap__final.md
producer: research.78.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 2 of 2 Mermaid diagrams; Puppeteer --no-sandbox; invalid-source control exited nonzero"
```

## submit-only-risk

```yaml
anchor: |-
  warning, and one `Enter` too many on the last field launches agents.
question: |-
  Why can submit-only access launch when I only intend to fill?
illustrates: |-
  The current submit path can launch immediately with no live raw tags, or after an extra Enter on the last field when all rows are valid.
caption: Submit-only access risks an immediate launch with no collected tags, or a launch after an extra Enter when all rows are valid.
review: "405.156x740 px, fit 100.0%; question, source trace and visual checks passed; 0 revisions"
```

```mermaid
---
title: "Why is submit-only access risky for filling?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TD
  SUBMIT["`**Submit confirmed**<br/>Raw-tag-only prompt`"]
  LIVE{{"`**Live tags collected?**`"}}
  PANEL["`**Prompt Inputs panel**<br/>Fields shown`"]
  LAUNCH["`**Agents launch**<br/>Despite editing intent`"]
  SUBMIT -->|"follow current submit path"| LIVE
  LIVE -->|"Yes"| PANEL
  LIVE -->|"No: filled, literal,<br/>or collection off"| LAUNCH
  PANEL -->|"all valid + extra Enter<br/>on last field"| LAUNCH
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class SUBMIT,PANEL focus
  class LIVE decision
  class LAUNCH risk
```

## selected-pane-lifecycle

```yaml
anchor: |-
  entirely; thread origin metadata; deferred selected-pane removal (A5).
question: |-
  When may a selected pane be removed without losing cancelled work?
illustrates: |-
  Deferring selected-pane removal until launch acceptance keeps the origin pane mounted for cancel and apply.
caption: Keeping the selected pane until launch acceptance preserves Cancel and Apply; today's early removal loses cancelled work.
review: "825.641x553 px, fit 79.1%; question, source trace and visual checks passed; 1 revision to reading order"
```

```mermaid
---
title: "When may a selected pane be removed?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 170
---
flowchart TB
  subgraph PROPOSAL["Proposed: defer pane removal"]
    INPUTS["`**Prompt Inputs panel**<br/>Origin pane mounted`"]
    KEEP["`**Keep selected pane**<br/>Cancel unchanged; apply edits`"]
    ACCEPT["`**Remove selected pane**<br/>After launch acceptance`"]
    INPUTS -.->|"Cancel or Apply"| KEEP
    INPUTS -.->|"Launch accepted"| ACCEPT
  end
  subgraph TODAY["Today: selected-pane submission"]
    REMOVE["`**Remove selected pane**<br/>Before inputs open`"]
    PANEL["`**Prompt Inputs panel**<br/>Origin pane gone`"]
    LOST["`**Cancel**<br/>Pane stays missing`"]
    REMOVE -->|"then open"| PANEL
    PANEL -->|"Esc"| LOST
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class PANEL,INPUTS focus
  class REMOVE,LOST risk
  class KEEP,ACCEPT outcome
  class INPUTS,KEEP,ACCEPT proposed
  style TODAY fill:none,stroke:#C0392B
  style PROPOSAL fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```
