# Diagram proposals: Agents tab auto-refresh: consolidated findings and recommendation

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/agents_tab_auto_refresh/agents_tab_auto_refresh__final.md
producer: research.7g.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## small-update-cost

```yaml
anchor: |-
  Every 1–6 row exact delta therefore pays full-corpus preparation
question: |-
  When does a small update need full preparation?
illustrates: |-
  On athena, 107,246 dismissed rows yield about 80,922 bundle identities, so even a small update triggers full preparation under the current snapshot check.
caption: Phase 1 would reserve the fallback for incoming rows that were dismissed or recovered, letting other small updates use the fast path.
review: "814.125×635 px, fit 80.2%. Verified fallback branches, observed times and proposed target. Question and visual checks passed after 1 revision."
```

```mermaid
---
title: "When does a small update need full preparation?"
accTitle: "Current and proposed dismissal checks for small updates"
accDescr: "On athena, any dismissed bundle forces full preparation. The proposed check looks for a dismissed or recovered row in the incoming batch."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 16
    wrappingWidth: 245
---
flowchart TB
  subgraph NEXT["Proposed in Phase 1"]
    direction TB
    D["`**Small update**<br/>Up to 16 rows`"]
    E{{"`**Any incoming row<br/>dismissed or recovered?**`"}}
    F["`**Full preparation**<br/>Use fallback`"]
    G["`**Scoped preparation**<br/>95th percentile target<br/>under 150 ms`"]
    D -.->|checks rows against cached index| E
    E -.->|Yes| F
    E -.->|No| G
  end
  subgraph NOW["Today on athena"]
    direction TB
    A["`**Small update**<br/>1–6 rows observed`"]
    B["`**Dismissal snapshot**<br/>107,246 dismissed rows`"]
    C["`**Full preparation**<br/>2–4 seconds observed<br/>Blocks refresh ticks`"]
    A -->|checks whether the snapshot is empty| B
    B -->|nonempty, so falls back| C
  end
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class B,E decision
  class C,F risk
  class G outcome
  class D,E,F,G proposed
  style NOW fill:none,stroke:#C0392B
  style NEXT fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

## cursor-overflow

```yaml
anchor: |-
  tells the caller to do one ordinary Tier-1 load and re-anchor.
question: |-
  When would the proposed cursor require a broad reload?
illustrates: |-
  The proposed cursor handles overflow with one broad reload and otherwise keeps concurrent writes visible by saving the sequence read before loading.
caption: A rebuilt index, missing deletion history or too many results would each trigger one broad reload to reset the cursor.
review: "571.691×938 px, fit 95.2%. Traced the quiet tick, all three overflow causes and concurrent writes. Question and visual checks passed after 1 revision."
```

```mermaid
---
title: "When would the proposed cursor require a broad reload?"
accTitle: "Recovery from index cursor overflow"
accDescr: "A rebuilt index, expired deletion history or too many results cause one broad load. Otherwise the cursor uses the head read before applying changes."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 26
    wrappingWidth: 250
---
flowchart TD
  DRIFT{{"`**Did the index change?**`"}}
  QUIET["`**Quiet tick**<br/>No query or load`"]
  READ["`**Query changes**<br/>Read latest sequence`"]
  LIMIT{{"`**Did the query overflow?**`"}}
  FAIL["`**Any of three causes**<br/>Index rebuilt<br/>Deletion history expired<br/>Result limit exceeded`"]
  RESET["`**One broad reload**<br/>Reset the cursor`"]
  UPDATE["`**Apply exact changes**<br/>Keep the sequence read<br/>before loading`"]
  SAFE["`**Concurrent writes**<br/>Remain visible next time`"]
  DRIFT -.->|No| QUIET
  DRIFT -.->|Yes| READ
  READ -.->|inspect result| LIMIT
  LIMIT -.->|Yes| FAIL
  LIMIT -.->|No| UPDATE
  FAIL -.->|recover| RESET
  UPDATE -.->|so later writes qualify| SAFE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class DRIFT,LIMIT decision
  class FAIL risk
  class QUIET,RESET,SAFE outcome
  class DRIFT,QUIET,READ,LIMIT,FAIL,RESET,UPDATE,SAFE proposed
```

## mid-refresh-arrivals

```yaml
anchor: |-
  A broad load wipes delta dirs that arrived during it
question: |-
  What happens to a change queued during a broad refresh?
illustrates: |-
  The proposed scheduler snapshots pending work before a broad load so that cleanup can preserve changes queued while the load runs.
caption: Phase 1 would clear only consumed entries and drain pending changes whenever the load exits, even after an error.
review: "666.016×649 px, fit 98.0%. Compared aligned arrivals, cleanup and outcomes across both columns. Question and visual checks passed after 1 revision."
```

```mermaid
---
title: "What happens to a change queued during a broad refresh?"
accTitle: "Queue cleanup during a broad automatic refresh"
accDescr: "Today cleanup clears even new entries. The proposal snapshots pending work, removes only consumed entries and drains pending work even after errors."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 26
    wrappingWidth: 250
---
flowchart TB
  subgraph NEXT["Proposed in Phase 1"]
    direction TB
    PN["`**Broad refresh starts**<br/>Snapshot pending work`"]
    PA["`**New change arrives**<br/>Joins the queue`"]
    PC["`**Cleanup**<br/>Clear only consumed entries`"]
    PD["`**Drain pending work**<br/>Even after errors`"]
    PN -.->|while loading| PA
    PA -.->|load exits| PC
    PC -.->|new change survives| PD
  end
  subgraph NOW["Today in auto-refresh"]
    direction TB
    TN["`**Broad refresh starts**<br/>Load takes 4–8 seconds`"]
    TA["`**New change arrives**<br/>Joins the queue`"]
    TC["`**Cleanup**<br/>Clear all queued directories`"]
    TD["`**New change lost**<br/>Its queue entry is gone`"]
    TN -->|while loading| TA
    TA -->|load exits| TC
    TC -->|erases new entry| TD
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class PN,PA,TN,TA focus
  class TC,TD risk
  class PC,PD outcome
  class PN,PA,PC,PD proposed
  style NOW fill:none,stroke:#C0392B
  style NEXT fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```
