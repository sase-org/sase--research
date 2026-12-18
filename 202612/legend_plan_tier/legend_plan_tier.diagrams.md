# Diagram proposals: Legend Plan Tier: Critique, Architecture, and UX Design

These proposals restate the source report for the swarm linker's review. The linker decides which figures to publish and where to place them.

```yaml
source: research:202612/legend_plan_tier/legend_plan_tier__final.md
producer: research.78.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 4 of 4 Mermaid diagrams"
```

## child-epic-review

```yaml
anchor: |-
  Planned `xlarge` epic phases still auto-approve their child epics
question: |-
  After a person approves a Legend, which child epics still need human review?
illustrates: |-
  The phase policy controls approval for planned xlarge epics, while an epic proposed by a smaller support phase always goes to a person.
caption: Under standard policy, planned child epics qualify for automatic approval, while unexpected epics from support phases always need human review.
review: "635.26×650 px, fit 100.0%. Size and policy branches answer the question, with clear labels and separate arrowheads. 0 revisions."
```

```mermaid
---
title: "Which child epics need human review?"
accTitle: "Proposed child epic review rules after Legend approval"
accDescr: "A support phase always needs a person to approve an unexpected epic. For a planned epic the phase policy controls approval."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 22
    wrappingWidth: 240
---
flowchart TD
  CHILD["`**Proposed Legend rules**<br/>A phase proposes an epic`"]
  SIZE{{"`**Which phase size?**`"}}
  POLICY{{"`**Which phase policy?**`"}}
  EXTRA["`**Human review**<br/>Unplanned support epic`"]
  AUTO["`**Automatic approval**<br/>Planned child epic`"]
  ASK["`**Human review**<br/>Planned child epic`"]
  CHILD -.-> SIZE
  SIZE -.->|"xlarge"| POLICY
  SIZE -.->|"Any smaller size"| EXTRA
  POLICY -.->|"Standard"| AUTO
  POLICY -.->|"Manual or tale"| ASK
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class CHILD,EXTRA,ASK focus
  class SIZE,POLICY decision
  class AUTO outcome
  class CHILD,SIZE,POLICY,EXTRA,AUTO,ASK proposed
```

## phase-completion

```yaml
anchor: |-
  an `xlarge` phase as landed only when that phase
question: |-
  Which child epic outcomes can close a phase and advance the promised epic count?
illustrates: |-
  The proposed Done check prevents canceled or superseded child epics from closing their parent phase and shows when a promised epic counts as landed.
caption: Cancellation or supersession leaves the phase open, and a promised epic counts only when both the epic and its xlarge phase reach Done.
review: "725.117×587 px, fit 90.0%. The false completion and corrected paths are distinct, with readable labels and clear arrowheads. 1 revision."
```

```mermaid
---
title: "When can a child epic close its phase?"
accTitle: "Delegated phase completion today and under the Legend proposal"
accDescr: "Today canceled or superseded child epics can close their phases as Done. The proposal keeps those phases open and counts only completed xlarge phases with completed epics."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    padding: 10
    wrappingWidth: 220
    subGraphTitleMargin:
      top: 6
      bottom: 16
---
flowchart TB
  subgraph NEXT["Proposed Legend rules"]
    NEW{{"`**Child epic status?**`"}}
    OPEN["`**Open phase**<br/>Retry or review`"]
    DONE["`**Phase closes**<br/>Marked Done`"]
    COUNT["`**Epic progress**<br/>One epic landed`"]
    NEW -.->|"Canceled or<br/>Superseded"| OPEN
    NEW -.->|"Done"| DONE
    DONE -.->|"For an xlarge phase"| COUNT
  end
  subgraph NOW["Today"]
    OLD["`**Child epic**<br/>Canceled or<br/>Superseded`"]
    FALSE["`**Phase marked Done**<br/>Incorrectly closed`"]
    OLD -->|"Closes parent"| FALSE
  end
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class OLD,NEW,OPEN decision
  class FALSE risk
  class DONE,COUNT outcome
  class NEW,OPEN,DONE,COUNT proposed
  style NOW fill:none,stroke:#C0392B
  style NEXT fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

## research-verification

```yaml
anchor: |-
  When proposed inside an agent turn and the target is an artifact ref
question: |-
  Which research checks run offline, and when does a proposal need an audited read?
illustrates: |-
  Archived validation stops at syntax, while proposals check the source itself and require an audited read when an agent cites an artifact.
caption: Proposals require readable research that predates the planning turn, and agents citing artifact references must also have a recorded read.
review: "727.511×960 px, fit 89.7%. The archive branch and read exceptions answer the question, with clear labels and no crossings. 1 revision."
```

```mermaid
---
title: "Which Legend research checks run offline?"
accTitle: "Proposed research checks for archived plans and proposals"
accDescr: "Archived validation stops after offline syntax checks. Proposals also require readable pre-existing research. Agents citing artifacts must show a recorded read."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 12
    wrappingWidth: 248
    padding: 12
---
flowchart TD
  CORE["`**Proposed syntax check**<br/>Validate offline`"]
  MODE{{"`**Which context?**`"}}
  CI["`**Syntax only**<br/>No live lookup`"]
  HOST["`**Verify the source**<br/>Readable, nonempty text`"]
  SAME{{"`**New or edited this turn?**`"}}
  BLOCK["`**Reject proposal**<br/>Research must predate turn`"]
  LOG{{"`**Agent citing an artifact?**`"}}
  READ["`**Require audited read**<br/>Session or handoff chain`"]
  SKIP["`**Skip read log check**<br/>Human or relative path`"]
  CORE -.-> MODE
  MODE -.->|"Archived validation"| CI
  MODE -.->|"Plan proposal"| HOST
  HOST -.-> SAME
  SAME -.->|"Yes"| BLOCK
  SAME -.->|"No"| LOG
  LOG -.->|"Yes"| READ
  LOG -.->|"No"| SKIP
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class CORE,CI,HOST,READ,SKIP focus
  class MODE,SAME,LOG decision
  class BLOCK risk
  class CORE,MODE,CI,HOST,SAME,BLOCK,LOG,READ,SKIP proposed
```

## dispatch-dependencies

```yaml
anchor: |-
  designed an 11-phase two-track DAG
question: |-
  In the example, what can follow dispatch and what also needs Rails?
illustrates: |-
  The five phases in the proposed example show that the dispatch rollout gate depends on dispatch, while enforcement requires both dispatch and Rails.
caption: In this five-phase excerpt, the rollout gate depends on dispatch, while enforcement needs both dispatch and the shared Rails work.
review: "614.388×494 px, fit 100.0%. The split and both prerequisites are visible, with legible edge labels and separate arrowheads. 1 revision."
```

```mermaid
---
title: "What can follow dispatch in the proposed Legend example?"
accTitle: "Five phases from the proposed Bob loop Legend example"
accDescr: "Dispatch depends on prep. The dispatch rollout gate depends on dispatch. Enforcement requires both dispatch and the shared recovery work called Rails."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 36
    wrappingWidth: 230
---
flowchart TD
  PREP["`**Prep**<br/>Retire duplicate planner`"]
  RAILS["`**Rails**<br/>Reboots and failed gates`"]
  DISPATCH["`**Dispatch epic**<br/>Launch one named worker`"]
  LIVE["`**Dispatch rollout gate**<br/>Enable after pilot checks`"]
  ENFORCE["`**Enforcement epic**<br/>Require approved launches`"]
  PREP -.->|"Required for"| DISPATCH
  DISPATCH -.->|"Required for"| LIVE
  DISPATCH -.->|"Required for"| ENFORCE
  RAILS -.->|"Also required for"| ENFORCE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class DISPATCH,ENFORCE focus
  class LIVE decision
  class PREP,RAILS muted
  class PREP,RAILS,DISPATCH,LIVE,ENFORCE proposed
```
