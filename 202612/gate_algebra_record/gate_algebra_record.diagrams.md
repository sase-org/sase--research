# Diagram proposals: A new Gates record — the gate algebra

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/gate_algebra_record/gate_algebra_record__final.md
producer: research.7v.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 2 of 2 Mermaid diagrams; Puppeteer --no-sandbox; SVG and PNG visually reviewed; broken syntax exited nonzero"
```

## partial-failure-recovery

```yaml
anchor: |-
  Every attempt is journaled; after a partial failure the
question: |-
  What can a reviewer do after a partially failed command sequence?
illustrates: |-
  After a partial failure, resume replays recorded results and retries from the failure, restart begins a fresh attempt over the whole branch, or the reviewer cancels.
caption: Resume reuses recorded results; restart begins a fresh attempt over the whole branch; cancel stops recovery. Failure never selects another OR branch.
review: "701x764 px, fit 93.1%; reader question answered, labels and arrowheads legible, no crossings, all nodes and edges source-checked; 0 revisions"
```

```mermaid
---
title: "What happens after a partial gate failure?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TD
  FAIL["`**Partial failure**<br/>Earlier commands took effect`"]
  Q{{"`**How should execution recover?**`"}}
  RESUME["`**Resume**<br/>Replay recorded results`"]
  RETRY["`**Retry**<br/>From the failure`"]
  RESTART["`**Restart**<br/>Fresh attempt over whole branch`"]
  CANCEL["`**Cancel**`"]
  FAIL -->|"Later commands stop"| Q
  Q -->|"Resume"| RESUME
  RESUME -->|"Then"| RETRY
  Q -->|"Restart"| RESTART
  Q -->|"Cancel"| CANCEL
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class RESUME,RETRY,RESTART focus
  class Q decision
  class FAIL,CANCEL risk
```

## acceptance-receipt

```yaml
anchor: |-
  An identical resubmission replays the receipt; a conflicting
question: |-
  What does an acceptance receipt prove when a decision is resubmitted?
illustrates: |-
  Decision acceptance writes a receipt and dismisses the notification before the terminal response, while identical resubmissions replay the receipt and conflicting resubmissions are rejected.
caption: The receipt acknowledges acceptance before execution finishes; identical resubmissions replay it, while conflicting resubmissions are rejected.
review: "645.679x716 px, fit 100.0%; reader question answered, optional path marked, labels and arrows legible, all nodes and edges source-checked; 0 revisions"
```

```mermaid
---
title: "What does a gate acceptance receipt prove?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TD
  ACCEPT["`**Decision accepted**`"]
  RECEIPT["`**Receipt recorded**<br/>Notification dismissed`"]
  TERMINAL["`**Terminal response.json**<br/>Execution result`"]
  Q{{"`**Resubmission matches?**`"}}
  REPLAY["`**Same answer**<br/>Replay receipt`"]
  REJECT["`**Conflicting answer**<br/>Reject submission`"]
  ACCEPT -->|"Writes"| RECEIPT
  RECEIPT -->|"After command execution"| TERMINAL
  RECEIPT -.->|"If resubmitted"| Q
  Q -->|"Identical"| REPLAY
  Q -->|"Conflicting"| REJECT
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class ACCEPT,RECEIPT,TERMINAL,REPLAY focus
  class Q decision
  class REJECT risk
```
