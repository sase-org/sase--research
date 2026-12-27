# Diagram proposals: A Bob task for a bead that already exists

The swarm linker decides which proposals to publish. Each figure restates only what the source report says.

```yaml
source: research:202612/bob_task_for_existing_bead/bob_task_for_existing_bead__final.md
producer: research.sase-25r.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## dependency-recovery

```yaml
anchor: |-
  If the bridge crashes in between, the next pass adds the missing dependency
question: |-
  How would the bridge recover if it crashed after publishing the Bob bead but before adding the dependency?
illustrates: |-
  Both paths use the published Bob bead ID because publication can renumber the run, and the next bridge pass adds any missing dependency.
caption: "The bridge would use the published run ID to block the existing bead, either immediately or on the next pass after a crash."
review: "532.312×788 px, fit 100.0%. Question and visual checks passed. Both branches reach the same blocker with clear arrowheads. One revision."
```

```mermaid
---
title: "How would the link survive a bridge crash?"
accTitle: "Proposed dependency setup and crash recovery"
accDescr: "The Bob bead records its target at creation. Either the current bridge pass or the next one installs a dependency using the published run ID."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 32
    wrappingWidth: 300
---
flowchart TD
  CREATE["`**Create the Bob bead**<br/>works_on sets target and close rule`"]
  PUB["`**Publish the Bob bead**<br/>Run ID may change`"]
  CRASH{{"`**Crash before linking?**`"}}
  NOW["`**Current bridge pass**<br/>Add the dependency`"]
  NEXT["`**Next bridge pass**<br/>Add the missing dependency`"]
  LINK["`**Existing bead**<br/>Depends on published run ID`"]
  BLOCK["`**Blocked during the run**<br/>Off the ready list`"]
  CREATE -.-> PUB
  PUB -.-> CRASH
  CRASH -.->|No| NOW
  CRASH -.->|Yes| NEXT
  NOW -.-> LINK
  NEXT -.-> LINK
  LINK --> BLOCK
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class CREATE,PUB,NOW,NEXT focus
  class CRASH decision
  class LINK,BLOCK outcome
  class CREATE,PUB,CRASH,NOW,NEXT,LINK proposed
```

## manual-versus-linked

```yaml
anchor: |-
  `sase-23n` looked free to anyone for the 5½ hours that `sase-23p` existed
question: |-
  How would linking change availability during the run and responsibility for closing the original bead?
illustrates: |-
  The manual example left the original bead looking free for 5½ hours, while the proposed link would block new work and let SASE handle closure.
caption: "The proposed link would block duplicate work during the run and let SASE close the original on a qualifying `done` return."
review: "653.172×505 px, fit 99.9%. Question and visual checks passed. Aligned rows show availability and closure side by side. One revision."
```

```mermaid
---
title: "What would linking change for the original bead?"
accTitle: "Manual example versus the proposed link"
accDescr: "In the manual example, the original looked free for five and a half hours and the agent closed it. The proposed link blocks new work and allows automatic closure."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 24
    wrappingWidth: 240
---
flowchart TB
  subgraph PROP["Proposed link"]
    direction TB
    PR["`**Bob run**<br/>Linked to the existing bead`"]
    PB["`**Existing bead**<br/>Unavailable for new work`"]
    PC["`**Closure**<br/>SASE closes it automatically`"]
    PR -.->|while active| PB
    PB -.->|if eligible and done| PC
  end
  subgraph MAN["Manual example"]
    direction TB
    MR["`**Bob run**<br/>sase-23p named sase-23n`"]
    MB["`**Existing bead**<br/>Looked free for 5½ hours`"]
    MC["`**Closure**<br/>Agent closed it by hand`"]
    MR -->|while active| MB
    MB -->|at completion| MC
  end
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef proposed stroke-dasharray:5 3
  class MR,MB,MC muted
  class PR,PB,PC focus
  class PR,PB,PC proposed
  style MAN fill:none,stroke:#6B7280
  style PROP fill:none,stroke:#3B78C2,stroke-dasharray:5 3
```

## dispatch-upgrades

```yaml
anchor: |-
  Release phase 1 to athena, apollo, and the Mac before phase 2.
question: |-
  Which upgrades would make it safe to use `#for` on every dispatch machine?
illustrates: |-
  An old core reads the link but skips automatic closure, while an old sase-bob warns about the macro and launches the agent unattached.
caption: "Update the core first, then update sase-bob on every dispatch machine before using `#for`."
review: "691.113×762 px, fit 94.5%. Question and visual checks passed. Each version hazard has a separate labeled branch. One revision."
```

```mermaid
---
title: "When would it be safe to use #for?"
accTitle: "Proposed rollout checks for linked Bob tasks"
accDescr: "An old core misses automatic closure. An old dispatch bridge warns and launches without attaching the run. Update the core first, then the bridge everywhere."
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 28
    wrappingWidth: 260
---
flowchart TD
  CORE["`**Update sase-core and sase**<br/>athena, apollo and the Mac`"]
  OLDCORE{{"`**Any old core left?**`"}}
  MISSED["`**Old core**<br/>Reads link, leaves bead open`"]
  BRIDGE["`**Update sase-bob**<br/>Every dispatch machine`"]
  OLDBRIDGE{{"`**Any old sase-bob left?**`"}}
  UNLINKED["`**Old sase-bob**<br/>Warns and launches unattached`"]
  READY["`**Use #for**<br/>In the task’s sase block`"]
  CORE -.-> OLDCORE
  OLDCORE -.->|Yes| MISSED
  OLDCORE -.->|No| BRIDGE
  BRIDGE -.-> OLDBRIDGE
  OLDBRIDGE -.->|Yes| UNLINKED
  OLDBRIDGE -.->|No| READY
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class CORE,BRIDGE,READY focus
  class OLDCORE,OLDBRIDGE decision
  class MISSED,UNLINKED risk
  class CORE,OLDCORE,BRIDGE,OLDBRIDGE,READY proposed
```
