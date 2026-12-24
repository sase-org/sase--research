# Diagram proposals: Standing agent instructions on Bob area and project notes

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/bob_inherited_agent_instructions/bob_inherited_agent_instructions__final.md
producer: research.sase-24e.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## edits-after-drafting

```yaml
anchor: |-
  A bead keeps the instructions it was drafted with. A redo reads them fresh.
question: |-
  After a Bob note edit, what changes for a retry, a redo or an agent already working?
illustrates: |-
  A retry keeps the original bead and a redo reads the current notes, while a running agent must read any bead note before finishing.
caption: A retry keeps the draft, a redo reads current instructions, and a bead note can redirect work in progress.
review: "674.031×518 px, fit 96.9%, retry, redo and in-flight paths are distinct, question and visual checks passed, 1 revision"
```

```mermaid
---
title: "Which instructions apply after a Bob note edit? (proposed)"
accTitle: "Proposed handling of standing instructions after a note edit"
accDescr: "A retry reuses the draft. A running agent keeps that copy and must read any bead note before finishing. A redo reads the notes again."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TD
  EDIT["`**Bob note**<br/>You edit an instruction`"]
  RETRY["`**Same bead**<br/>Keeps the draft copy`"]
  LIVE["`**Running agent**<br/>Keeps the draft copy`"]
  REDO["`**Fresh read**<br/>Uses current notes`"]
  NOTE["`**Add a bead note**<br/>Agent must read it<br/>before finishing`"]
  EDIT -.->|"Retry"| RETRY
  EDIT -.->|"In flight"| LIVE
  EDIT -.->|"Redo"| REDO
  LIVE -.->|"To change the guidance"| NOTE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class EDIT focus
  class RETRY,LIVE muted
  class REDO,NOTE outcome
  class EDIT,RETRY,LIVE,REDO,NOTE proposed
```

## yaml-dispatch-errors

```yaml
anchor: |-
  Name the note and the fix in both
question: |-
  Which YAML mistakes block new dispatches, and how does the author clear the warning?
illustrates: |-
  YAML can turn an unquoted instruction into a mapping or cut it short at a comment, and either error would block new dispatches under the note.
caption: Quoting each item clears these errors, while valid instructions over about 1,000 characters per note trigger only a warning.
review: "755.516×566 px, fit 86.4%, both examples and the separate length warning are legible, question and visual checks passed, 1 revision"
```

```mermaid
---
title: "When would a Bob note block dispatch? (proposal)"
accTitle: "Proposed checks for unquoted YAML items and long notes"
accDescr: "If YAML produces a mapping or drops a comment, new dispatches under that note stop. Quoting the items fixes these errors. Length alone warrants a warning."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 22
    wrappingWidth: 260
---
flowchart TD
  MAP["`**Unquoted item**<br/>Note: explore the repos`"]
  CUT["`**Unquoted item**<br/>Run #plan before you start`"]
  LONG["`**Length alone**<br/>Over about 1,000<br/>characters per note`"]
  BLOCK["`**Either error blocks**<br/>new dispatches<br/>under that note`"]
  FIX["`**Quote each item**<br/>The refusal clears`"]
  WARN["`**Warn only**<br/>No hard limit`"]
  MAP -.->|"Becomes a mapping"| BLOCK
  CUT -.->|"Only “Run” remains"| BLOCK
  LONG -.->|"Valid text"| WARN
  BLOCK -.->|"Task warning names the note"| FIX
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class MAP,CUT,LONG,WARN decision
  class BLOCK risk
  class FIX outcome
  class MAP,CUT,LONG,WARN,BLOCK,FIX proposed
```

## older-versions

```yaml
anchor: |-
  An older `bob` simply yields no instructions.
question: |-
  Where do instructions appear on a bead if Bob or SASE is older?
illustrates: |-
  An older Bob supplies no instructions, while SASE without section support puts the full text in the description where newer SASE would point to Instructions.
caption: Bob determines whether the bead receives instructions, and SASE section support determines where the reader finds them.
review: "677.304×610 px, fit 96.4%, both decisions and all three outcomes are legible, question and visual checks passed, 1 revision"
```

```mermaid
---
title: "Where would Bob instructions appear? (proposed)"
accTitle: "Proposed bead output with older versions of Bob or SASE"
accDescr: "An older Bob or an unset property gives no instructions. With instructions, SASE displays a separate section if supported and otherwise puts the text in the description."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 22
    wrappingWidth: 260
---
flowchart TD
  TEXT{{"`**Does Bob supply instructions?**`"}}
  NONE["`**Unchanged bead**<br/>No instructions added`"]
  SECTIONS{{"`**Does SASE support sections?**`"}}
  DIRECT["`**Description**<br/>Contains the full text`"]
  POINTER["`**Instructions section**<br/>Description points here`"]
  TEXT -.->|"No, older Bob<br/>or unset property"| NONE
  TEXT -.->|"Yes"| SECTIONS
  SECTIONS -.->|"No"| DIRECT
  SECTIONS -.->|"Yes"| POINTER
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class TEXT,SECTIONS decision
  class NONE muted
  class DIRECT,POINTER outcome
  class TEXT,SECTIONS,NONE,DIRECT,POINTER proposed
```
