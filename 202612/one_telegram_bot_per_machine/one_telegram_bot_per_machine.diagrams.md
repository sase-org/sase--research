# Diagram proposals: Telegram on every machine: one bot each, one shared group

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/one_telegram_bot_per_machine/one_telegram_bot_per_machine__final.md
producer: research.sase-25a.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## apollo-independence

```yaml
anchor: |-
  With separate bots, each machine runs the full plugin on its own files
question: |-
  Why can Apollo work without Athena’s receiver?
illustrates: |-
  An Apollo request would reach its local plugin through Apollo’s own bot, while the single bot on Athena would depend on a machine link that omits plan previews.
caption: With its own bot, Apollo could handle plan approvals and agent launches even if Athena’s receiver stopped.
review: "580.609×529 px, fit 100.0%, question and visual checks passed, 1 revision"
```

```mermaid
---
title: "Why can Apollo work without Athena’s receiver?"
accTitle: "Two ways to reach Apollo from Telegram"
accDescr: "The single-bot design would depend on Athena and a machine link with an expired credential. In the proposal Apollo handles its own plans and launches."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 22
    wrappingWidth: 260
---
flowchart TB
  subgraph ONE["Alternative · one bot on Athena"]
    direction TB
    A1["`**Telegram**<br/>Current chat`"]
    A2["`**Athena’s bot**<br/>Receives the request`"]
    A3["`**Link to Apollo**<br/>Credential expired<br/>No plan previews`"]
    A1 -.->|"sends to"| A2
    A2 -.->|"would need"| A3
  end
  subgraph OWN["Proposed · one bot per machine"]
    direction TB
    B1["`**Telegram**<br/>Private supergroup`"]
    B2["`**Apollo’s bot**<br/>Receives the request`"]
    B3["`**Apollo’s local plugin**<br/>Plan reviews<br/>Agent launches`"]
    B1 -.->|"sends to"| B2
    B2 -.->|"uses"| B3
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class A1,A2,B1,B2 focus
  class A3 risk
  class B3 outcome
  class B1,B2,B3 proposed
  style ONE fill:none,stroke:#C0392B
  style OWN fill:none,stroke:#2E7D4F
```

## supergroup-reply-test

```yaml
anchor: |-
  a thread ID with no visible original means the reply is for another bot
question: |-
  How can a second bot recognize your reply when the original is hidden, and when should you keep separate chats?
illustrates: |-
  The proposed test checks whether bot B can identify your reply to bot A from the original message or the thread ID and shows when to retry.
caption: Keep three private chats if bot B still sees neither the original message nor the thread ID after one retry.
review: "620.75×914 px, fit 97.7%, question and visual checks passed, 1 revision"
```

```mermaid
---
title: "Can a second bot recognize your reply?"
accTitle: "Proposed Telegram supergroup reply test"
accDescr: "Reply to bot A and inspect bot B's update. An original message or a thread ID passes the test. If neither is present, enable bot-to-bot communication and retry. A second failure means using separate chats."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 14
    wrappingWidth: 260
---
flowchart TD
  TEST["`**Proposed test**<br/>Private supergroup, Topics off`"]
  CHECK{{"`**What does bot B see?**`"}}
  DIRECT["`**Pass**<br/>A owns the reply`"]
  HIDDEN["`**Pass**<br/>B can ignore it`"]
  RETRY["`**Retry**<br/>Enable Bot-to-Bot<br/>Communication Mode`"]
  AGAIN{{"`**Either field present now?**`"}}
  OK["`**Pass**<br/>Reply detected`"]
  FAIL["`**Test failed twice**<br/>Use three private chats`"]
  TEST -.->|"You reply to bot A"| CHECK
  CHECK -.->|"Original visible"| DIRECT
  CHECK -.->|"Neither field"| RETRY
  CHECK -.->|"Thread ID only"| HIDDEN
  RETRY -.->|"Repeat the test"| AGAIN
  AGAIN -.->|"Yes"| OK
  AGAIN -.->|"No"| FAIL
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class TEST,CHECK,AGAIN decision
  class DIRECT,HIDDEN,OK outcome
  class RETRY,FAIL risk
  class TEST,CHECK,DIRECT,HIDDEN,RETRY,AGAIN,OK,FAIL proposed
```

## sleeping-mac

```yaml
anchor: |-
  The note should say the message is lost if the mac stays asleep for 24 hours
question: |-
  What happens to a launch sent while Mac is asleep?
illustrates: |-
  Athena could warn you that Mac is asleep while Telegram holds the message, leaving Mac to ask for confirmation on late pickup.
caption: Mac would ask about launches picked up over 15 minutes late and miss them entirely if it stayed asleep for 24 hours.
review: "711.363×542 px, fit 91.8%, question and visual checks passed, 1 revision"
```

```mermaid
---
title: "What if Mac sleeps through a launch?"
accTitle: "Proposed handling for a delayed launch on Mac"
accDescr: "Athena can warn that Mac is asleep. A launch picked up more than 15 minutes late requires confirmation. If Mac stays asleep for 24 hours the message is lost."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 20
    wrappingWidth: 260
---
flowchart TD
  MAC["`**Mac is asleep**<br/>You send a launch to @mac`"]
  NOTICE["`**Proposed warning**<br/>Athena tells you Mac is asleep`"]
  HOLD["`**Telegram**<br/>Holds messages up to 24 hours`"]
  LATE["`**Mac asks first**<br/>Launch now or discard`"]
  LOST["`**Message lost**<br/>Delivery window closed`"]
  MAC -.->|"Athena can check<br/>Tailscale status"| NOTICE
  MAC -->|"Message awaits pickup"| HOLD
  HOLD -.->|"Mac picks it up more<br/>than 15 minutes late"| LATE
  HOLD -.->|"Mac stays asleep<br/>for 24 hours"| LOST
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class MAC,NOTICE,HOLD focus
  class LATE decision
  class LOST risk
  class MAC,NOTICE,LATE proposed
```
