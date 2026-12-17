# Diagram proposals: Migrating agent orchestration from sase to Paperclip — consolidated report

Proposals for the swarm linker. Each diagram restates only what the source report says.

```yaml
source: research:202612/sase_to_paperclip_migration/sase_to_paperclip_migration__final.md
producer: research.9m.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## completion

```yaml
anchor: |-
  a successful *detached launch* can close a task
question: |-
  How can a successful launch close an unfinished task, and what should the wrapper wait for?
illustrates: |-
  The proposed wrapper waits for the SASE session and checks the host verdict, with separate paths for a human decision and a timeout.
caption: A launcher can exit successfully while work continues, so the proposed wrapper checks the SASE host’s verdict before posting a result.
review: "767.5×1093 px, fit 81.7%. Question and visual checks passed after 2 revisions. Direct launch and proposed wrapper are distinct. All three branches and message labels are clear."
```

```mermaid
---
title: "When can a Paperclip task close too early?"
config:
  sequence:
    mirrorActors: false
    messageMargin: 23
    boxMargin: 17
accTitle: "Detached launch versus verified completion"
accDescr: "A direct command can close a task while SASE still runs. The proposed wrapper waits for the session and checks the host verdict, links human pauses to one gate, and holds timeouts for checking."
---
sequenceDiagram
  autonumber
  participant P as Paperclip
  participant W as Bridge wrapper
  participant S as SASE
  rect rgb(253, 236, 236)
    Note over P,S: Risk with a direct command
    P->>S: Start sase run via pc tasks run
    S-->>P: Launcher exits with code 0
    Note over P,S: Task can close while work continues
  end
  rect rgb(232, 241, 251)
    Note over P,S: Proposed wrapper for the process adapter
    P-->>W: Start on heartbeat
    W-->>P: Read issue
    W-->>S: Launch, then wait
    alt Session finishes
      W-->>S: Get host verdict
      W-->>P: Post result and<br/>Patch link
    else Human input needed
      W-->>P: Review with waiting label<br/>Link to the SASE gate
    else Timeout
      Note over P,S: Keep checking, then alert without relaunching
    end
  end
```

## cutover

```yaml
anchor: |-
  Revisit a full cutover only when
question: |-
  When should the pilot stop, and when is a full switch worth reconsidering?
illustrates: |-
  The proposed pilot stops if the board adds nothing, and replacing the terminal interface still leaves three prerequisites for a full cutover.
caption: A full switch requires default workspace isolation, a written substitute for SASE change records (stitches) and acceptance of losing memory webs.
review: "624.375×722 px, fit 100.0%. Question and visual checks passed after 1 revision. The stop branch and all three prerequisites are visible. Yes and No lead to distinct outcomes."
```

```mermaid
---
title: "When should a full switch to Paperclip be reconsidered?"
accDescr: "Stop if the board adds nothing. If the operator stops opening the terminal interface, reconsider full replacement only when all three migration requirements hold."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 30
    wrappingWidth: 340
---
flowchart TD
  PILOT{{"`**What changed after the pilot?**`"}}
  STOP["`**Stop the pilot**<br/>Keep SASE`"]
  TEST["`**Check all three prerequisites**<br/>Isolate workspaces by default<br/>Document a substitute for stitches<br/>Accept losing memory webs`"]
  ALL{{"`**All three met?**`"}}
  WAIT["`**Defer full cutover**<br/>At least one condition unmet`"]
  CONSIDER["`**Revisit full cutover**<br/>Consider replacing SASE`"]
  PILOT -.->|"Board adds nothing"| STOP
  PILOT -.->|"You stopped opening<br/>the terminal interface"| TEST
  TEST -.-> ALL
  ALL -.->|No| WAIT
  ALL -.->|Yes| CONSIDER
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class PILOT,ALL decision
  class STOP,TEST,WAIT muted
  class CONSIDER outcome
  class PILOT,STOP,TEST,ALL,WAIT,CONSIDER proposed
```

## git-ownership

```yaml
anchor: |-
  the agent commits and the board reviews
question: |-
  Who commits the code and who accepts the task in each setup?
illustrates: |-
  Paperclip reviews the task in both designs, while the proposed bridge keeps verification and commits with the SASE host and native Paperclip agents commit directly.
caption: Paperclip reviews the task in both designs, while responsibility for commits shifts from the native agent to the SASE host under the proposed bridge.
review: "794.297×529 px, fit 82.2%. Question and visual checks passed after 1 revision. Both commit paths are traceable. Separate board labels keep task review distinct from Git operations."
```

```mermaid
---
title: "Who commits the code and who accepts the task?"
accDescr: "In the proposed bridge SASE agents declare and the SASE host commits. With native Paperclip adapters the agent commits and the adapter never pushes. Paperclip review governs the task in both cases."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 22
    wrappingWidth: 230
---
flowchart TB
  subgraph BRIDGE["Proposed bridge with SASE"]
    direction TB
    SA["`**Agent**<br/>Prepares a declaration`"]
    HOST["`**SASE host**<br/>Verifies changes`"]
    SB["`**Paperclip board**<br/>Reviews the task`"]
    SG["`**Git repository**<br/>Ordered commits across<br/>repositories`"]
    SA -.->|Submits declaration| HOST
    HOST -.->|Commits changes| SG
  end
  subgraph NATIVE["Paperclip alone"]
    direction TB
    PA["`**Agent**<br/>Runs Git commands`"]
    GIT["`**Git repository**<br/>No pushes by adapters`"]
    PB["`**Paperclip board**<br/>Reviews the task`"]
    PA -->|Commits changes| GIT
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class SA,HOST,SG focus
  class PA,GIT muted
  class SB,PB outcome
  class SA,HOST,SG,SB proposed
  style BRIDGE fill:none,stroke:#3B78C2
  style NATIVE fill:none,stroke:#6B7280
```
