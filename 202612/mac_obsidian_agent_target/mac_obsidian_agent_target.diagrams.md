# Diagram proposals: Running SASE agents on the MacBook from Obsidian (`sase @mac`)

Proposals for the swarm linker. Each diagram restates only what the source report says.

```yaml
source: research:202612/mac_obsidian_agent_target/mac_obsidian_agent_target__final.md
producer: research.sase-254.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## automatic-launches

```yaml
anchor: |-
  After about five good launches, wait until no launch is pending.
question: |-
  When can the Mac launch agents automatically?
illustrates: |-
  The proposed pilot would stop if one agent makes the Mac hard to use and require a confirmed handoff before automatic launches.
caption: "After about five good launches and no pending launch, verify that the handoff reports `authority: approved` because exit code 0 alone proves nothing."
review: "607.371x922 px, fit 96.8%. Both stop paths and the verified handoff are legible. Question and visual checks passed after 1 revision."
```

```mermaid
---
title: "When can the Mac launch agents automatically?"
accDescr: "Proposed pilot. Stop if one agent makes the Mac unpleasant to use. Otherwise ask first, then verify the handoff after about five good launches and no pending launch."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 26
    wrappingWidth: 244
---
flowchart TD
  OK{{"`**Mac usable with**<br/>**one small agent?**`"}}
  STOP["`**Stop the trial**<br/>Use athena over SSH`"]
  ASK["`**Proposed pilot**<br/>Ask before each launch`"]
  SWITCH["`**Enable approved_launch**<br/>Apply the dispatch handoff`"]
  CHECK{{"`**Does the handoff report**<br/>**authority: approved?**`"}}
  AUTO["`**Automatic launches**<br/>Handoff confirmed`"]
  WARN["`**Unconfirmed**<br/>Exit 0 can mean no change`"]
  OK -.->|No| STOP
  OK -.->|Yes| ASK
  ASK -.->|"After about five<br/>good launches and<br/>none pending"| SWITCH
  SWITCH -.-> CHECK
  CHECK -.->|No| WARN
  CHECK -.->|Yes| AUTO
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class OK,CHECK decision
  class ASK,SWITCH,AUTO outcome
  class STOP,WARN risk
  class OK,STOP,ASK,SWITCH,CHECK,AUTO,WARN proposed
```

## mac-hostnames

```yaml
anchor: |-
  Everything that decides ownership then uses the row's **name**, `mac`.
question: |-
  How would Bob match the @mac target?
illustrates: |-
  Bob would match either Mac hostname to the same machine name and save that name so Obsidian can select the Mac gateway.
caption: "The hostname differs from `mac` today, so Bob would use the configured name for both ownership and gateway selection."
review: "620.516x673 px, fit 100.0%. The two columns show where the current match fails and how the saved name reaches the card. Question and visual checks passed after 1 revision."
```

```mermaid
---
title: "How would Bob match the @mac target?"
accDescr: "Today the hostname differs from mac. Under the proposal either listed hostname would identify the mac row, whose name directs Obsidian to the Mac gateway."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 24
    wrappingWidth: 262
---
flowchart TB
  subgraph PLAN["Proposed"]
    direction TB
    HOSTS["`**Mac hostnames**<br/>kellys-macbook-pro-local<br/>kellys-mbp`"]
    MAP["`**Bob**<br/>Matches the mac row`"]
    SAVE["`**Saved owner**<br/>dispatch_host = mac`"]
    CARD["`**Obsidian card**<br/>Selects the Mac gateway`"]
    HOSTS -.->|Uses either hostname| MAP
    MAP -.->|Saves the row name| SAVE
    SAVE -.->|Guides gateway choice| CARD
  end
  subgraph NOW["Today"]
    direction TB
    HOST["`**Mac hostname**<br/>kellys-macbook-pro-local`"]
    LOOK["`**Bob**<br/>Compares names directly`"]
    MISS["`**No match**<br/>The target is mac`"]
    HOST -->|Uses the hostname| LOOK
    LOOK -->|Names differ| MISS
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class HOST,LOOK focus
  class MISS risk
  class HOSTS,MAP,SAVE,CARD outcome
  class HOSTS,MAP,SAVE,CARD proposed
  style NOW fill:none,stroke:#3B78C2
  style PLAN fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

## arming-on-the-mac

```yaml
anchor: |-
  When you arm a task in Obsidian on the Mac,
question: |-
  Why can the Mac block a task for athena?
illustrates: |-
  The local preview ignores the wrong-machine refusal when arming a task for athena but still checks the Mac’s research and public project settings.
caption: "A task for athena can still be refused on the Mac if research mode or public project access is off."
review: "637.672x518 px, fit 100.0%. The three branches distinguish the ignored refusal from the two settings that still apply. Question and visual checks passed after 1 revision."
```

```mermaid
---
title: "Why can the Mac block a task for athena?"
accDescr: "The planned Task Card uses the Mac’s local arming preview. Only a wrong-machine refusal is ignored. Disabled research or public project access can each block arming."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 14
    wrappingWidth: 220
---
flowchart TD
  TASK["`**Planned Task Card**<br/>Arm a task for athena`"]
  PRE["`**Arming preview**<br/>Uses the Mac’s settings`"]
  TARGET["`**Wrong machine**<br/>Refusal ignored`"]
  RESEARCH["`**Research task**<br/>Refused if<br/>research mode is off`"]
  PUBLIC["`**Public project**<br/>Refused if<br/>allow_public is off`"]
  TASK -.->|Checks on the Mac| PRE
  PRE -->|Target is athena| TARGET
  PRE -->|For research| RESEARCH
  PRE -->|For public projects| PUBLIC
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class TASK,PRE focus
  class TASK proposed
  class TARGET outcome
  class RESEARCH,PUBLIC risk
```
