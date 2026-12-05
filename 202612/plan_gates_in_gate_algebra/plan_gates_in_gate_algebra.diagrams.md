# Diagram proposals: The plan gate in gate algebra — consolidated research

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/plan_gates_in_gate_algebra/plan_gates_in_gate_algebra__final.md
producer: research.7w.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 1 of 1 Mermaid diagrams; smoke render used Puppeteer's no-sandbox flag"
```

## plan-archive-acceptance

```yaml
anchor: |-
  so a known-dead credential refuses the answer while the gate is
question: |-
  When does a failure leave the gate pending versus leave an accepted receipt?
illustrates: |-
  A tale selection that includes commit probes the credential before acceptance, while a later archive failure keeps the receipt and withholds the terminal response.
caption: "For tale answers selecting commit, explicit credential denial precedes acceptance; later archive failure retains the receipt and withholds the terminal response."
review: "601.6x914 px, fit 97.7%; question, source tracing, labels, arrowheads, crossings and visual checks passed; 0 revisions; credential and archive failures only"
```

```mermaid
---
title: "Plan archive: pending or accepted?"
accTitle: "Credential refusal versus archive failure"
accDescr: "For a tale answer including commit, explicit credential denial refuses the answer before acceptance. Otherwise the answer can be accepted; later archive failure preserves the receipt and withholds the terminal response. This figure isolates those two failure boundaries."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 24
    wrappingWidth: 260
---
flowchart TD
  SELECT["`**Tale answer**<br/>Includes commit`"]
  CHECK{{"`**Credential explicitly denied?**`"}}
  PENDING["`**Gate stays pending**<br/>Answer refused`"]
  ACCEPT["`**Decision accepted**<br/>Receipt recorded`"]
  ARCHIVE{{"`**Host archive succeeds?**`"}}
  FAILED["`**Archive failed**<br/>Receipt kept; terminal response withheld`"]
  PUBLISH["`**Terminal response**<br/>Published by host`"]
  SELECT -->|Credential preflight| CHECK
  CHECK -->|Yes| PENDING
  CHECK -->|No; other checks pass| ACCEPT
  ACCEPT -->|After option commands| ARCHIVE
  ARCHIVE -->|No| FAILED
  ARCHIVE -->|Yes| PUBLISH
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class SELECT,ACCEPT,PUBLISH focus
  class CHECK,ARCHIVE decision
  class PENDING,FAILED risk
```
