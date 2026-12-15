# Diagram proposals: Expected-commit policy: coders must stitch or explain — consolidated research

The swarm linker may place or omit each of these figures. All three draw on the source report.

```yaml
source: research:202612/expected_commit_policy/expected_commit_policy__final.md
producer: research.6w.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## commit-alerts

```yaml
anchor: |-
  and commit evidence always outranks the var.
question: |-
  When would a missing commit trigger an alert?
illustrates: |-
  The proposed check gives a qualifying commit priority over a reason and separates unreadable evidence from unexplained work.
caption: For required sessions without an upheld deferral, the proposal flags blocked, incomplete or unexplained work and reports unreadable evidence separately.
review: "805.292×666 px, fit 81.1%. Question and visual checks passed after 1 layout revision."
```

```mermaid
---
title: "When would a missing commit trigger an alert?"
accTitle: "When would a required coding session raise an alert?"
accDescr: "For settled sessions without an upheld deferral, evidence errors get a diagnostic. A qualifying commit prevails. Otherwise, blocked, incomplete and unexplained work trigger alerts."
config:
  layout: dagre
  flowchart:
    rankSpacing: 14
    nodeSpacing: 14
    wrappingWidth: 260
---
flowchart TD
  READ{{"`**Evidence readable?**`"}}
  ERR["`**Unavailable**<br/>Show a diagnostic`"]
  COMMIT{{"`**Qualifying commit?**`"}}
  MET["`**Met**<br/>Commit takes priority`"]
  REASON{{"`**Valid reason?**`"}}
  MISS["`**Unexplained**<br/>Badge and notification`"]
  KIND{{"`**Blocked or incomplete?**`"}}
  QUIET["`**Neutral reason**<br/>Dim badge`"]
  ALERT["`**Blocked or incomplete**<br/>Badge and notification`"]
  READ -.->|Yes| COMMIT
  READ -.->|No| ERR
  COMMIT -.->|Yes| MET
  COMMIT -.->|No| REASON
  REASON -.->|Yes| KIND
  REASON -.->|No| MISS
  KIND -.->|No| QUIET
  KIND -.->|Yes| ALERT
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef proposed stroke-dasharray:5 3
  class READ,COMMIT,REASON,KIND focus
  class ERR,MET,QUIET muted
  class MISS,ALERT decision
  class READ,COMMIT,REASON,KIND,ERR,MET,QUIET,MISS,ALERT proposed
```

## follow-up-inheritance

```yaml
anchor: |-
  expectation is stamped by the host into `agent_meta.json` at launch
question: |-
  Which commit rule survives a follow-up?
illustrates: |-
  A prompt can drop a selectable finalizer, while the proposed host record carries either commit mode through a follow-up to settlement.
caption: The proposed host record preserves both required and optional modes across turns, where prompt selections would be lost.
review: "711.594×505 px, fit 91.7%. Question and visual checks passed after 1 revision to shorten labels."
```

```mermaid
---
title: "Which commit rule survives a follow-up?"
accTitle: "A prompt selection can disappear, but the proposed host stamp survives"
accDescr: "A prompt can drop a selectable finalizer, and the follow-up does not inherit that selection. The host would instead copy an object carrying either mode and check it once at settlement."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 14
    wrappingWidth: 225
---
flowchart TB
  subgraph SELECT["Rejected prompt rule"]
    direction TB
    OPT["`**Launch**<br/>Selectable finalizer`"]
    DROP["`**Rule removed**<br/>Defaults cleared`"]
    LOST["`**Follow-up**<br/>Rule lost`"]
    OPT -->|"%final:none"| DROP
    OPT -->|"if kept this turn"| LOST
  end
  subgraph STAMP["Proposed host rule"]
    direction TB
    HOST["`**Launch**<br/>Required or optional`"]
    NEXT["`**Follow-up**<br/>Keeps either mode`"]
    TEST["`**Session settles**<br/>Host checks once`"]
    HOST -.->|"inherits object"| NEXT
    NEXT -.->|"when work ends"| TEST
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class OPT muted
  class DROP,LOST risk
  class HOST,NEXT,TEST focus
  class HOST,NEXT,TEST proposed
  style SELECT fill:none,stroke:#6B7280
  style STAMP fill:none,stroke:#3B78C2,stroke-dasharray:5 3
```

## monitor-outcomes

```yaml
anchor: |-
  the follow-up never ran, and the session ended with no commit
question: |-
  How would a stopped monitor differ from verification or prepared completion?
illustrates: |-
  The proposed session check counts qualifying commits before verification or at prepared completion and exposes a stopped monitor whose follow-up never ran.
caption: A qualifying commit in the same assignment counts, while a stopped monitor with no follow-up or commit leaves the work unexplained.
review: "672.445×494 px, fit 97.1%. Question and visual checks passed after 1 revision to clarify timing."
```

```mermaid
---
title: "Proposed outcomes for monitored work"
accTitle: "When does a monitor leave an assignment unexplained?"
accDescr: "A qualifying commit before verification or at prepared completion counts. A stopped monitor with no subsequent worker and no commit leaves the assignment unexplained."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 12
    wrappingWidth: 200
---
flowchart TD
  EARLY["`**Earlier commit**<br/>Same assignment`"]
  VERIFY["`**Monitor**<br/>Verifies the work`"]
  PRIOR["`**Met**<br/>Prior commit counts`"]
  PREP["`**Monitor**<br/>Prepared completion`"]
  HOST["`**Host commits**<br/>Same assignment`"]
  LATE["`**Met**<br/>Host commit counts`"]
  WAIT["`**Phase worker**<br/>Plans a follow-up`"]
  STOP["`**Monitor stops**<br/>Follow-up never runs`"]
  LOST["`**Unexplained**<br/>Monitor stopped`"]
  EARLY -->|"then"| VERIFY
  VERIFY -.->|"at settlement"| PRIOR
  PREP -->|"at completion"| HOST
  HOST -.->|"after commit"| LATE
  WAIT -->|"stages monitor"| STOP
  STOP -.->|"no commit"| LOST
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class EARLY,VERIFY,PREP,HOST,WAIT focus
  class PRIOR,LATE outcome
  class STOP,LOST risk
  class PRIOR,LATE,LOST proposed
```
