# Diagram proposals: Fast, Stable Plans and Decisions on the ACE Main Deck (`^fix-main-deck`)

Proposals for the swarm linker. Each diagram restates only what the source report says.

```yaml
source: research:202612/main_deck_fast_plans_and_decisions/main_deck_fast_plans_and_decisions__final.md
producer: research.7b.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## session-plan-lookup

```yaml
anchor: |-
  if a `--2` feedback turn proposed a revised plan at a new path
question: |-
  How can the session preview find a plan that Main misses?
illustrates: |-
  The sidebar checks the newest turns first, while Main can miss a later proposal or revision by reading only the session root.
caption: The proposed lookup uses the newest plan-chain member with direct plan metadata, falling back to the session root.
review: "511.031×906 px, fit 98.5%. Question and visual checks passed. The two lookups and both fallback branches are clear. 1 revision."
```

```mermaid
---
title: "Why can Main miss a plan the sidebar found?"
accTitle: "Plan lookup in a sequential session"
accDescr: "Today the sidebar finds a later plan while Main can read an empty or stale session root. The proposal chooses the newest member with direct plan metadata or falls back to the root."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 240
---
flowchart LR
  subgraph PROPOSAL["Proposed · Shared lookup for Main and sidebar"]
    direction TB
    Q{{"`**Member with direct<br/>plan metadata?**`"}}
    MEMBER["`**Plan author**<br/>Newest matching member`"]
    ROOT["`**Session root**<br/>Use as fallback`"]
    KEY["`**Same target for both**<br/>Cache key and plan lookup`"]
    Q -.->|Yes| MEMBER
    Q -.->|No| ROOT
    MEMBER -.-> KEY
    ROOT -.-> KEY
  end
  subgraph TODAY["Today · A later turn proposed the plan"]
    direction TB
    M["`**Main**<br/>Reads the session root`"]
    S["`**Sidebar preview**<br/>Newest turns first`"]
    OLD["`**Missing or stale plan**<br/>No path or version 1`"]
    NEW["`**Current plan**<br/>Found on a later turn`"]
    M -->|"path absent or stale"| OLD
    S -->|"finds the plan path"| NEW
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class M,S,Q,MEMBER,ROOT focus
  class OLD risk
  class NEW,KEY outcome
  class Q proposed
  class MEMBER proposed
  class ROOT proposed
  class KEY proposed
  style TODAY fill:none,stroke:#3B78C2
  style PROPOSAL fill:none,stroke:#2E7D4F
```

## context-landing

```yaml
anchor: |-
  across initial partial/un-enriched deliveries until `"plan-bead"` and `"questions"` have resolved for that subject
question: |-
  When does a stopped review temporarily override Reply, and when does the override end?
illustrates: |-
  The proposed landing keeps Context at the top through partial updates without changing the saved card for running or completed rows.
caption: The proposed guard releases when both plan and question lookups finish or when the user navigates or pins an attempt.
review: "530.497×542 px, fit 100.0%. Question and visual checks passed. The partial update loop and both release paths are clear. 1 revision."
```

```mermaid
---
title: "When would Main release the Context guard?"
accTitle: "When would Main stop holding Context at the top?"
accDescr: "On a stopped row awaiting a review, question or gate decision, ordinary row navigation would temporarily prefer Context through partial updates. Either both lookups finish or user action releases the guard. Running and completed rows use the saved card."
---
stateDiagram-v2
  direction TB
  state "Saved card<br/>(e.g. Reply)" as Saved
  state "Context at top<br/>for this row" as Held
  state "Guard off" as Free
  Saved --> Held: j/k to a stopped row<br/>needing a decision
  Held --> Held: Partial update
  Held --> Free: Both lookups finish<br/>(plan and questions)
  Held --> Free: User scrolls, pins an<br/>attempt or changes card,<br/>block, deck or subject
  Free --> Saved: j/k to a running<br/>or completed row
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class Saved,Free focus
  class Held outcome
  class Held proposed
  class Free proposed
```

## worker-cancellation

```yaml
anchor: |-
  Deduplicate active/pending jobs per slot using
question: |-
  Why can a smaller request or a routine refresh cancel useful work?
illustrates: |-
  A new Agent object or a request for just the five remaining lanes can cancel an active job that already covers the request.
caption: The proposed worker keeps the active job when its keys match and it covers every requested lane.
review: "595.141×788 px, fit 100.0%. Question and visual checks passed. The two cancellation triggers and both required checks are clear. 1 revision."
```

```mermaid
---
title: "Why can a refresh cancel useful work?"
accTitle: "Two causes of cancellation and the proposed checks for duplicate work"
accDescr: "Today either a narrower request or a new Agent object can cancel work. The proposal keeps work when identity, plan, questions and attempt keys match and all requested lanes are covered."
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 20
    wrappingWidth: 238
---
flowchart LR
  subgraph NEXT["Proposed · Both checks must pass within a worker"]
    direction TB
    D["`**Lane coverage**<br/>Requested vs. active lanes`"]
    E["`**Identity**<br/>Agent, plan, questions<br/>and attempt settings`"]
    F["`**Keep active work**<br/>Skip the duplicate request`"]
    D -.->|"subset or equal"| F
    E -.->|"keys match"| F
  end
  subgraph NOW["Today · Either mismatch cancels the job"]
    direction TB
    A["`**Lane coverage**<br/>5 of 12 left after Batch 1`"]
    B["`**Identity**<br/>New Agent object every 2 s`"]
    C["`**Work cancelled**<br/>Even for the same agent`"]
    A -->|"lane sets differ"| C
    B -->|"objects differ"| C
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class A,B,D,E focus
  class C risk
  class F outcome
  class D proposed
  class E proposed
  class F proposed
  style NOW fill:none,stroke:#C0392B
  style NEXT fill:none,stroke:#2E7D4F
```
