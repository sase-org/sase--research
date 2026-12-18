# Diagram proposals: Unifying SASE-to-Bob Task Claiming Across `#bob(...)` and `/bob_task_bead`

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/bob_task_bead_skill/bob_task_bead_skill__final.md
producer: research.9p.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 4 of 4 Mermaid diagrams"
```

## duplicate-launch

```yaml
anchor: |-
  so an interrupted attach can never be staged for a gate
question: |-
  What prevents a second launch if attachment stops after the bead is drafted?
illustrates: |-
  Recording the claim source at reservation would keep dispatch from launching another worker, while assigning the open bead directly to the live worker would bypass triage and identify the owner to recovery.
caption: "Dispatch would skip an interrupted attachment, and direct assignment would let manual work and recovery recognize the running agent."
review: "643.859x694 px, fit 100.0%. Question and visual checks passed in 1 revision. The dispatch and assignment paths are legible and separate."
```

```mermaid
---
title: "How would Bob prevent a second launch?"
accDescr: "The proposed claim records its source before drafting. Dispatch skips the reservation even after interruption. The bead bypasses triage and identifies the live worker to manual work and recovery."
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 18
    wrappingWidth: 245
---
flowchart TD
  RES["`**Proposed reservation**<br/>Mark as non-intake`"]
  SKIP["`**Dispatch skips it**<br/>No gate or launch grant`"]
  DRAFT["`**Draft a Bob bead**<br/>Status is open`"]
  OWN["`**Assign the live worker**<br/>Set in_progress`"]
  TRI["`**No task triage**<br/>Only ready triggers it`"]
  WORK["`**Manual work**<br/>Already running`"]
  REC["`**Recovery**<br/>Session is owned`"]
  RES -.->|"Next tick, even<br/>after interruption"| SKIP
  RES -.->|"During attachment"| DRAFT
  DRAFT -.->|"Assign directly"| OWN
  OWN -->|"Skips ready"| TRI
  OWN -->|"By assignee"| WORK
  OWN -->|"By assignee"| REC
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class RES,DRAFT,OWN focus
  class SKIP,TRI,WORK,REC outcome
  class RES,DRAFT,OWN,SKIP proposed
```

## claim-retry

```yaml
anchor: |-
  If the current live generation already belongs to this
question: |-
  How would a retry distinguish the same worker from a competing claim or a concurrent task edit?
illustrates: |-
  The proposed claim would reuse a matching run or research clan lead, refuse a conflicting link and check the original task digest for either a first claim or a successor.
caption: "A matching claim can be reused, but a conflicting link or a changed task must stop the write without a blind retry."
review: "731.511x1048 px, fit 85.2%. Question and visual checks passed in 1 revision. The two new-claim paths meet at the digest check without crossing."
```

```mermaid
---
title: "How would Bob protect a task link on retry?"
accDescr: "Under the dispatch lock, check the current request and active links. Reuse a matching claim, reject a conflict and check the original task digest for either type of new claim."
config:
  flowchart:
    rankSpacing: 10
    nodeSpacing: 12
    wrappingWidth: 238
---
flowchart TD
  READ["`**Proposed claim**<br/>Check links under lock`"]
  LIVE{{"`**Active claim or link?**`"}}
  SAME["`**Already attached**<br/>Reuse claim`"]
  STOP["`**Conflict**<br/>Keep existing link`"]
  PRIOR{{"`**Prior request ended?**`"}}
  NEXT["`**Next generation**<br/>Cite the prior request`"]
  MATCH{{"`**Task digest unchanged?**`"}}
  WRITE["`**Claim the task**<br/>Link the running agent`"]
  EDIT["`**Concurrent edit**<br/>Stop on mismatch`"]
  READ -.-> LIVE
  LIVE -.->|"Same run or<br/>research clan lead"| SAME
  LIVE -.->|"None"| PRIOR
  LIVE -.->|"Other owner or<br/>unexplained link"| STOP
  PRIOR -.->|"Yes"| NEXT
  PRIOR -.->|"No, first claim"| MATCH
  NEXT -.->|"Successor claim"| MATCH
  MATCH -.->|"Yes"| WRITE
  MATCH -.->|"No"| EDIT
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class READ,NEXT,SAME,WRITE focus
  class LIVE,PRIOR,MATCH decision
  class STOP,EDIT risk
  class READ,LIVE,SAME,STOP,PRIOR,NEXT,MATCH,WRITE,EDIT proposed
```

## research-closure

```yaml
anchor: |-
  records the augmented return citing `<clan>.linker`'s verified `clan.canonical_report.ref`
question: |-
  Who supplies the published report as evidence and closes the research bead when a linker runs?
illustrates: |-
  With the macro, the linker would cite its snapshot and close the bead, while the skill path would leave closure to harvest after the host verifies the linker’s canonical report.
caption: "Either path requires the linker’s verified report for Review, but only the skill path leaves closure to harvest."
review: "696.074x938 px, fit 93.8%. Question and visual checks passed in 1 revision. Both paths show who closes the bead and where missing registration fails."
```

```mermaid
---
title: "Who closes a research bead in the proposal?"
accDescr: "For either proposed path the host must verify the settled linker's canonical report. The macro instructs the linker to close the bead. For the skill, harvest adds the verified reference and closes the open bead."
config:
  flowchart:
    rankSpacing: 10
    nodeSpacing: 12
    wrappingWidth: 242
---
flowchart TD
  ROUTE{{"`**Which claim path?**`"}}
  MAC["`**Lead leaves bead open**<br/>Linker gets close steps`"]
  SKI["`**Lead returns done**<br/>Keeps bead in progress`"]
  SEND["`**Linker delivery steps**<br/>Cite snapshot and close`"]
  PUB["`**Linker publishes**<br/>No Bob instructions`"]
  CHECKM{{"`**Canonical report verified?**`"}}
  CHECKS{{"`**Canonical report verified?**`"}}
  ADD["`**Harvest adds citation**<br/>Closes bead as done`"]
  FAIL["`**Failed**<br/>Report not registered`"]
  OK["`**Review**<br/>Report verified`"]
  ROUTE -.->|"#bob macro"| MAC
  ROUTE -.->|"/bob_task_bead skill"| SKI
  MAC -.-> SEND
  SKI -.-> PUB
  SEND -.->|"Linker settled"| CHECKM
  PUB -.->|"Linker settled"| CHECKS
  CHECKM -.->|"Yes"| OK
  CHECKM -.->|"No"| FAIL
  CHECKS -.->|"No"| FAIL
  CHECKS -.->|"Yes"| ADD
  ADD -.-> OK
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class MAC,SKI,SEND,PUB,ADD,OK focus
  class ROUTE,CHECKM,CHECKS decision
  class FAIL risk
  class MAC,SKI,SEND,PUB,ADD,ROUTE proposed
```

## fallback-eligibility

```yaml
anchor: |-
  when the user's prompt names one specific anchored Bob task
question: |-
  Which assignments and agent roles would qualify for the fallback skill?
illustrates: |-
  The proposed skill would require an explicit assignment to deliver one anchored Bob task without the macro, and only the lead could invoke it in a research swarm.
caption: "Only a root agent explicitly assigned one anchored task without the macro could try the skill, with research swarms restricted to their lead."
review: "799.777x958 px, fit 81.6%. Question and visual checks passed in 1 revision. The branches distinguish a task reference from an assignment and separate the research lead from helpers."
```

```mermaid
---
title: "When could an agent try /bob_task_bead?"
accDescr: "The proposed fallback is for a root agent with one explicitly assigned anchored task and no Bob macro. In a research swarm only the lead can use it."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 12
    wrappingWidth: 228
---
flowchart TD
  MAC{{"`**Prompt uses #bob?**`"}}
  M["`**Use the macro**<br/>Skip the skill`"]
  TASK{{"`**One anchored task?**`"}}
  NO["`**Skip the skill**<br/>No unique target`"]
  ASSIGN{{"`**Assigned for delivery?**`"}}
  CONTEXT["`**Skip the skill**<br/>Context only`"]
  ROOT{{"`**Who is acting?**`"}}
  HELP["`**Skip the skill**<br/>No claim here`"]
  TRY["`**Proposed fallback**<br/>Try sase bob claim`"]
  MAC -.->|"Yes"| M
  MAC -.->|"No"| TASK
  TASK -.->|"No"| NO
  TASK -.->|"Yes"| ASSIGN
  ASSIGN -.->|"No"| CONTEXT
  ASSIGN -.->|"Yes"| ROOT
  ROOT -.->|"Helper or other<br/>research member"| HELP
  ROOT -.->|"Solo root or<br/>research lead"| TRY
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class MAC,TASK,ASSIGN,ROOT decision
  class M,NO,CONTEXT,HELP muted
  class TRY outcome
  class MAC,TASK,ASSIGN,ROOT,M,NO,CONTEXT,HELP,TRY proposed
```
