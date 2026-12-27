# Diagram proposals: Usage pacing: let each provider's weekly allowance pick the model behind a size alias

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/usage_paced_size_aliases/usage_paced_size_aliases__final.md
producer: research.sase-262.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## queue-timing

```yaml
anchor: |-
  reserves a model before the dependency and runner-slot waits.
question: |-
  When does a queued alias get its final model?
illustrates: |-
  The proposed launch would show a provisional pick through the dependency and runner-slot waits, then choose again at agent start and refresh the runner state.
caption: Usage pacing would keep the queued model provisional so the final choice could use the readings available at agent start.
review: "618.984×433 px, fit 100.0%. The aligned columns show when the choice becomes final. Labels and arrows passed visual review after 1 revision."
```

```mermaid
---
title: "When does a queued alias get its final model?"
accTitle: "Queue timing today and with proposed usage pacing"
accDescr: "Today the model is set before waiting. Under the proposal the queued model is provisional and the agent chooses again at start, then refreshes its runner and running marker."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 24
    wrappingWidth: 240
---
flowchart TD
  subgraph PACE["Proposed usage pacing"]
    direction TB
    PQ["`**In the queue**<br/>Show a provisional model`"]
    PW["`**Wait**<br/>Dependencies and a slot`"]
    PS["`**At start**<br/>Pick from live readings<br/>and refresh runner state`"]
    PQ -.-> PW
    PW -.-> PS
  end
  subgraph NOW["Today"]
    direction TB
    NQ["`**In the queue**<br/>Reserve the final model`"]
    NW["`**Wait**<br/>Dependencies and a slot`"]
    NS["`**At start**<br/>Keep the model<br/>chosen before the wait`"]
    NQ --> NW
    NW --> NS
  end
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class NQ,NW,NS,PW muted
  class PQ focus
  class PS outcome
  class PQ,PW,PS proposed
  style NOW fill:none,stroke:#6B7280
  style PACE fill:none,stroke:#3B78C2
```

## fallback-ranking

```yaml
anchor: |-
  Take the most preferred provider with room of 0 or better.
question: |-
  How would pacing rank a size’s own providers if readings are incomplete or all providers are over pace?
illustrates: |-
  The proposed fallback keeps today’s routing without usable readings, follows preference among providers with nonnegative room and chooses the most room when all are over pace.
caption: With usable readings, the proposed fallback would favor providers on or under pace, then the least over pace if none qualify.
review: "547.25×698 px, fit 100.0%. Missing data and negative room lead to distinct outcomes. Labels and branches passed visual review after 1 revision."
```

```mermaid
---
title: "How would pacing rank a size’s own models?"
accTitle: "When does room outweigh preference?"
accDescr: "With no usable readings, routing stays as it is today. Otherwise stale readings rank behind known room. Among providers at or above zero room, preference wins. If all are over pace, the most room wins."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 20
    wrappingWidth: 240
---
flowchart TD
  DATA{{"`**Usable weekly readings?**`"}}
  OLD["`**Today’s routing**<br/>No pacing`"]
  RANK["`**Rank providers**<br/>Fresh readings first<br/>Providers at reserve last`"]
  ROOM{{"`**Any room ≥ 0?**`"}}
  PREF["`**Preference wins**<br/>Consider only providers<br/>with room ≥ 0`"]
  MOST["`**Most room wins**<br/>Least over pace`"]
  DATA -.->|None| OLD
  DATA -.->|Yes| RANK
  RANK -.-> ROOM
  ROOM -.->|Yes| PREF
  ROOM -.->|No| MOST
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class DATA,ROOM decision
  class RANK focus
  class OLD,PREF,MOST outcome
  class DATA,ROOM,RANK,PREF,MOST proposed
```

## provider-order

```yaml
anchor: |-
  An unknown or repeated provider name should give a clear error
question: |-
  What happens if the provider preference list is missing, tied or invalid?
illustrates: |-
  The proposal defaults to the extra-large alias order when preferences are omitted, uses room to break ties and keeps today’s routing on invalid names.
caption: Omitting preferences would use the extra-large alias order, while unknown or repeated provider names would leave current routing in place.
review: "635.533×786 px, fit 100.0%. The default, error and tie branches are distinct. Labels and arrows passed visual review after 1 revision."
```

```mermaid
---
title: "How would pacing read provider preferences?"
accTitle: "Proposed provider order for preference-based picks"
accDescr: "If the preference list is omitted, use the extra-large alias order. Unknown or repeated names give an error and keep today’s routing. In a valid list, more room breaks ties such as Grok and Muse."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 12
    wrappingWidth: 240
---
flowchart TD
  SET{{"`**Preference list supplied?**`"}}
  DEFAULT["`**Default order**<br/>Use @xlarge order`"]
  ERROR{{"`**Unknown or repeated name?**`"}}
  KEEP["`**Configuration error**<br/>Report it and keep<br/>today’s routing`"]
  TIE{{"`**Equal priority?**`"}}
  NORMAL["`**List order**<br/>Follow user priorities`"]
  MORE["`**Break the tie**<br/>Prefer more room`"]
  SET -.->|No| DEFAULT
  SET -.->|Yes| ERROR
  ERROR -.->|No| TIE
  ERROR -.->|Yes| KEEP
  TIE -.->|No| NORMAL
  TIE -.->|"Yes, as with<br/>Grok and Muse"| MORE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class SET,ERROR,TIE decision
  class KEEP risk
  class DEFAULT,NORMAL,MORE outcome
  class SET,ERROR,TIE,KEEP,DEFAULT,NORMAL,MORE proposed
```
