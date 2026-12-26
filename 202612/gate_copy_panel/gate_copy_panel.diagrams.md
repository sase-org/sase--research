# Diagram proposals: Copyable text in SASE gates

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/gate_copy_panel/gate_copy_panel__final.md
producer: research.sase-259.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## copy-or-submit

```yaml
anchor: |-
  you might press a bare `2` for the next snippet and submit decision 2.
question: |-
  After copying one snippet, how do I copy a second without submitting a decision?
illustrates: |-
  The proposed panel returns you to the waiting gate after each copy, so the next bare digit submits a decision and runs its command.
caption: Under the proposal, press `y` again before the next snippet number because a bare `2` submits decision 2.
review: "575.953×542 px, fit 100.0%, question and visual checks passed, 1 revision"
```

```mermaid
---
title: "When does pressing 2 submit a decision?"
accTitle: "Proposed copy shortcut on a custom gate"
accDescr: "A bare 2 submits decision 2. Priority y opens the proposed panel. Copying returns to the waiting gate, so use y again before the next snippet number."
config:
  flowchart:
    rankSpacing: 30
    wrappingWidth: 260
    nodeSpacing: 32
---
flowchart TD
  GATE["`**Custom gate**<br/>Awaiting a choice`"]
  PANEL["`**Copy panel**<br/>Choose a snippet`"]
  COPY["`**Snippet copied**<br/>Note and scroll<br/>position kept`"]
  SUBMIT["`**Submit decision 2**<br/>Run its command`"]
  GATE -->|"Press 2 alone"| SUBMIT
  GATE -.->|"Press y (proposed)"| PANEL
  PANEL -.->|"Press a snippet<br/>number"| COPY
  COPY -.->|"Same decision<br/>highlighted"| GATE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class GATE,PANEL focus
  class COPY outcome
  class SUBMIT risk
  class PANEL,COPY proposed
```

## preview-shortcuts

```yaml
anchor: |-
  Disable `p` when the preview was cut at 128 KiB or could not be read
question: |-
  When can I copy a preview, and which text do I get after an edit?
illustrates: |-
  The proposed launch and panel shortcuts both require a complete, readable preview, and the panel must copy the new text after an edit.
caption: The proposed shortcuts require a complete, readable preview, and `p` must copy the latest edit.
review: "649.943×586 px, fit 100.0%, question and visual checks passed, 0 revisions"
```

```mermaid
---
title: "Which gate previews could you copy?"
accTitle: "Proposed checks for copying a gate preview"
accDescr: "Both shortcuts require a readable, complete preview. Launch uses y directly. The custom gate panel uses p and must copy the new text after edits."
config:
  flowchart:
    rankSpacing: 32
    nodeSpacing: 20
    wrappingWidth: 260
---
flowchart TD
  COMPLETE{{"`**Preview complete and readable?**`"}}
  STOP["`**Shortcut disabled**<br/>Prevent incomplete copies`"]
  KIND{{"`**Which gate?**`"}}
  DIRECT["`**Launch shortcut y**<br/>Copy the preview directly`"]
  PANEL["`**Panel shortcut p**<br/>Use new text after edits`"]
  COMPLETE -.->|"No · cut at 128 KiB<br/>or read failed"| STOP
  COMPLETE -.->|"Yes"| KIND
  KIND -.->|"Launch"| DIRECT
  KIND -.->|"Custom"| PANEL
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class COMPLETE,KIND decision
  class DIRECT,PANEL outcome
  class STOP risk
  class COMPLETE,KIND,DIRECT,PANEL,STOP proposed
```

## declared-snippet-destinations

```yaml
anchor: |-
  Keep them out of the notification store and the next agent's prompt.
question: |-
  Where would a declared snippet appear, and which destinations must exclude it?
illustrates: |-
  The proposal shows declared snippets during review and on Telegram but keeps them out of the notification store and the next agent’s prompt.
caption: Telegram would use copy buttons for up to 256 characters and code blocks for longer snippets.
review: "725.819×542 px, fit 89.9%, question and visual checks passed, 1 revision"
```

```mermaid
---
title: "Where would a declared snippet appear?"
accTitle: "Proposed destinations for a custom gate snippet"
accDescr: "The copy panel, password warning and gate inspection include the snippet. The notification store and next agent prompt exclude it. Telegram uses a button up to 256 characters and a code block for longer text."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 10
    wrappingWidth: 220
---
flowchart TD
  SOURCE["`**Custom gate snippet**<br/>Proposed declaration`"]
  SHOW["`**Included**<br/>Copy panel,<br/>password warning<br/>and sase gate show`"]
  EXCLUDE["`**Excluded**<br/>Notification store and<br/>next agent’s prompt`"]
  SIZE{{"`**256 characters<br/>or fewer?**`"}}
  BUTTON["`**Copy button**<br/>Below decisions`"]
  CODE["`**Code block**<br/>For longer text`"]
  SOURCE -.->|"During review"| SHOW
  SOURCE -.->|"On Telegram"| SIZE
  SOURCE -.->|"Keep out of both"| EXCLUDE
  SIZE -.->|"Yes"| BUTTON
  SIZE -.->|"No"| CODE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class SOURCE,SHOW,BUTTON,CODE focus
  class SIZE decision
  class EXCLUDE risk
  class SOURCE,SHOW,SIZE,BUTTON,CODE,EXCLUDE proposed
```
