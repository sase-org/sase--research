# Diagram proposals: Statistics Fuzzy View Selector: Design, Critique, and Implementation Blueprint

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/statistics_fuzzy_view_selector/statistics_fuzzy_view_selector__final.md
producer: research.72.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## queued-digits

```yaml
anchor: |-
  checking the live `self.value` when the key actually arrives in order
question: |-
  Why does a fast `04` open Providers while `0p4` keeps the 4 in the filter?
illustrates: |-
  The proposed picker checks the live filter on either path, so a queued p takes effect before the 4 can trigger a shortcut.
caption: |-
  After the picker opens, 04 selects Providers, while the p in 0p4 makes the final 4 part of the query.
review: "429.801×890 px, fit 100.0%. Question and visual checks passed, both typing paths traced, labels and arrows clear. 1 revision."
```

```mermaid
---
title: "Proposed picker: why do 04 and 0p4 differ?"
accTitle: "Rapid digit handling in the proposed Statistics picker"
accDescr: "After the picker mounts, a typed 4 waits behind queued input. An empty filter selects Providers. An earlier p makes the query p4."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 28
    wrappingWidth: 260
---
flowchart TD
  OPEN["`**0 opens the picker**<br/>Wait for it to mount`"]
  QUEUE{{"`**Earlier input queued?**`"}}
  APPLY["`**Process keys in order**<br/>Apply any pending p first`"]
  EMPTY{{"`**Is the filter empty?**`"}}
  JUMP["`**04 opens Providers**<br/>4 is a shortcut`"]
  TYPE["`**0p4 leaves p4**<br/>4 is filter text`"]
  OPEN -.->|When 4 arrives| QUEUE
  QUEUE -.->|Yes| APPLY
  QUEUE -.->|No, check now| EMPTY
  APPLY -.->|Check live text| EMPTY
  EMPTY -.->|Yes| JUMP
  EMPTY -.->|No, it contains p| TYPE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class OPEN,APPLY focus
  class QUEUE,EMPTY decision
  class JUMP,TYPE outcome
  class OPEN,QUEUE,APPLY,EMPTY,JUMP,TYPE proposed
```

## range-change

```yaml
anchor: |-
  Switching `overview → providers` while a range change (`7d → 30d`) is still loading
question: |-
  When can Providers safely reuse a result while the selected range changes?
illustrates: |-
  The proposed check prevents Providers from showing seven days of data under a 30-day heading while the new range loads.
caption: |-
  The proposed fix reuses data only when it matches the selection and covers the requested view. Otherwise the pane shows loading.
review: "727.938×611 px, fit 89.7%. Question and visual checks passed, stale range and both proposed outcomes traced, columns and arrows clear. 1 revision."
```

```mermaid
---
title: "Can Providers reuse the cached result?"
accTitle: "Switching from Overview to Providers during a range change"
accDescr: "Today, a cached result can show seven days under a 30-day heading. The proposal requires both a matching selection and support for Providers."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 10
    wrappingWidth: 210
---
flowchart TB
  subgraph NEW["Proposed fix"]
    direction TB
    NEWVIEW["`**Switch to Providers**<br/>From Overview`"]
    BOTH{{"`**Selection matches<br/>and view covered?**`"}}
    WAIT["`**Show loading**<br/>Skip old data`"]
    REUSE["`**Reuse data**<br/>Record selection`"]
    NEWVIEW -.->|Check cached result| BOTH
    BOTH -.->|"No, 7 days<br/>instead of 30"| WAIT
    BOTH -.->|"Yes, both<br/>checks pass"| REUSE
  end
  subgraph OLD["Today"]
    direction TB
    OLDVIEW["`**Switch to Providers**<br/>From Overview`"]
    OLDTEST["`**Check view only**<br/>Providers covered`"]
    STALE["`**Wrong range**<br/>7 days shown<br/>under 30 days`"]
    OLDVIEW -->|Loading 30 days| OLDTEST
    OLDTEST -->|Reuse 7 days| STALE
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class OLDVIEW,NEWVIEW,BOTH focus
  class OLDTEST,STALE risk
  class WAIT,REUSE outcome
  class NEWVIEW,BOTH,WAIT,REUSE proposed
  style OLD fill:none,stroke:#C0392B
  style NEW fill:none,stroke:#2E7D4F
```

## last-view

```yaml
anchor: |-
  Closing and reopening Admin Center within a running ACE process resumes the last Statistics view
question: |-
  What happens when you press apostrophe twice before and after your first view switch?
illustrates: |-
  The proposed Last row survives reopening Admin Center in the same session and lets the user switch back and forth between the two views.
caption: |-
  With the default keys, a second apostrophe cancels on first use and returns to the previous view once one exists.
review: "697.594×652 px, fit 93.6%. Question and visual checks passed, first use and return traced, repeat key and branches clear. 1 revision."
```

```mermaid
---
title: "What does Last do in the proposed picker?"
accTitle: "First use and return behavior in Statistics"
accDescr: "With the filter empty and the default keys, the first open highlights Overview. After a switch, Last points to the previous view, even across Admin Center reopens in the same session."
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 22
    wrappingWidth: 240
---
flowchart TD
  OPEN["`**Open with apostrophe**<br/>Keep the filter empty`"]
  HISTORY{{"`**Previous view available?**`"}}
  FIRST["`**No Last row**<br/>Overview highlighted`"]
  LAST["`**Last highlighted**<br/>Kept across reopens`"]
  STAY["`**Stay on Overview**<br/>No view change`"]
  CANCEL["`**Cancel**<br/>Close the picker`"]
  SWAP["`**Return to previous view**<br/>View you left becomes Last`"]
  OPEN -.-> HISTORY
  HISTORY -.->|No| FIRST
  HISTORY -.->|Yes| LAST
  FIRST -.->|Enter| STAY
  FIRST -.->|Repeat apostrophe| CANCEL
  LAST -.->|"Enter or<br/>repeat apostrophe"| SWAP
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class OPEN,FIRST,LAST focus
  class HISTORY decision
  class STAY,CANCEL,SWAP outcome
  class OPEN,HISTORY,FIRST,LAST,STAY,CANCEL,SWAP proposed
```
