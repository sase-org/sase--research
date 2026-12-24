# Diagram proposals: Adding a bead note from the Agents tab

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/agents_tab_bead_notes/agents_tab_bead_notes__final.md
producer: research.sase-24c.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## session-bead

```yaml
anchor: |-
  use `phase_bead_id`, then `bead_id`, from any turn in the session.
question: |-
  How would SASE find the assigned bead if the selected turn has none?
illustrates: |-
  The proposed lookup checks every session turn for a phase bead, then an assigned bead, before using the agent’s name for an old row.
caption: SASE would check the whole session because a turn can omit its bead and a launched epic can belong to another agent.
review: "648.602×848 px, fit 100.0%. Lookup order and fallback are clear, with readable arrows and no crossings. 1 revision shortened labels."
```

```mermaid
---
title: "Which bead would a session note reach?"
accTitle: "Proposed lookup for an agent session"
accDescr: "Check all turns for a phase bead, then a bead. For old rows, use the name if possible. An epic the agent launched does not establish assignment."
config:
  flowchart:
    rankSpacing: 15
    nodeSpacing: 14
    wrappingWidth: 230
---
flowchart TD
  SESSION["`**Proposed lookup**<br/>Check all session turns`"]
  PHASE{{"`**Any phase_bead_id?**`"}}
  BEAD{{"`**Any bead_id?**`"}}
  LEGACY{{"`**Old name contains bead?**`"}}
  USEPHASE["`**Target**<br/>Phase bead`"]
  USEBEAD["`**Target**<br/>Assigned bead`"]
  USENAME["`**Target**<br/>Bead in name`"]
  NONE["`**No assignment**<br/>Skip launched epics`"]
  SESSION -.-> PHASE
  PHASE -.->|Yes| USEPHASE
  PHASE -.->|No| BEAD
  BEAD -.->|Yes| USEBEAD
  BEAD -.->|No| LEGACY
  LEGACY -.->|Yes| USENAME
  LEGACY -.->|No| NONE
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class SESSION,NONE muted
  class PHASE,BEAD,LEGACY decision
  class USEPHASE,USEBEAD,USENAME outcome
  class SESSION,NONE,PHASE,BEAD,LEGACY,USEPHASE,USEBEAD,USENAME proposed
```

## monitor-choice

```yaml
anchor: |-
  The box always starts off, even on a monitor row.
question: |-
  When would saving a note stop a monitor?
illustrates: |-
  The proposed dialog leaves Stop off by default and checks that the offered monitor is still the same when the user saves with Stop selected.
caption: If the monitor changes before you save, the dialog would save the note and report that it stopped nothing.
review: "634.047×786 px, fit 100.0%. The default and both monitor checks are clear, with no crossed arrows or clipped text. 0 revisions."
```

```mermaid
---
title: "When would a note stop a monitor?"
accTitle: "Proposed stop checks for a note"
accDescr: "The stop box starts off. If selected, the dialog warns of a restart. If the offered monitor has changed at save, the note saves without a stop."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 22
    wrappingWidth: 228
---
flowchart TD
  OFFER["`**Proposed dialog**<br/>Remember the offered monitor’s ID`"]
  CHECK{{"`**Stop box checked?**`"}}
  KEEP["`**Add note**<br/>Let the monitor finish`"]
  WARN["`**Add note & stop**<br/>Show the restart warning`"]
  MATCH{{"`**Same monitor at save?**`"}}
  STOP["`**Save and stop**<br/>Restart the agent`"]
  CHANGED["`**Save the note**<br/>Report that nothing stopped`"]
  OFFER -.-> CHECK
  CHECK -.->|No, the default| KEEP
  CHECK -.->|Yes| WARN
  WARN -.-> MATCH
  MATCH -.->|Yes| STOP
  MATCH -.->|No, monitor changed| CHANGED
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class OFFER,KEEP focus
  class CHECK,MATCH,WARN decision
  class STOP,CHANGED outcome
  class OFFER,KEEP,CHECK,MATCH,WARN,STOP,CHANGED proposed
```

## shared-note-save

```yaml
anchor: |-
  Save through the project's own bead store, never the agent's workspace
question: |-
  How would the Agents tab and Beads pane share saving and recovery?
illustrates: |-
  Both panes would open the same dialog, which would read the bead afresh and reopen with the draft if saving failed.
caption: Either pane would save through the project’s bead store and keep your draft if the write fails.
review: "453.07×670 px, fit 100.0%. Both entry points and save outcomes are clear. 1 revision removed a label crossing the incoming arrows."
```

```mermaid
---
title: "How would either pane save a note?"
accTitle: "Proposed shared note flow"
accDescr: "Either pane opens the same dialog. It reads the bead fresh and saves through the project's bead store. A failed save reopens the draft. A successful one clears cached entries for the bead."
config:
  flowchart:
    rankSpacing: 30
    nodeSpacing: 26
    wrappingWidth: 246
---
flowchart TD
  AGENTS["`**Agents tab**<br/>Press comma, then n`"]
  BEADS["`**Beads pane**<br/>Press N`"]
  DIALOG["`**Proposed shared dialog**<br/>Read the bead afresh`"]
  STORE["`**Project’s bead store**<br/>Save the note`"]
  RETRY["`**Draft retained**<br/>Reopen the dialog`"]
  CLEAR["`**Note saved**<br/>Clear this bead’s cache`"]
  DIALOG -.->|Ctrl+S| STORE
  STORE -.->|Write fails| RETRY
  STORE -.->|Write succeeds| CLEAR
  AGENTS -.->|Open| DIALOG
  BEADS -.->|Open| DIALOG
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class AGENTS,BEADS,DIALOG,STORE focus
  class RETRY risk
  class CLEAR outcome
  class AGENTS,BEADS,DIALOG,STORE,RETRY,CLEAR proposed
```
