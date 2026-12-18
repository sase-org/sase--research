# Diagram proposals: Explicit Tale Coder Models and `large` / `xlarge` Tale Sizes (`^allow-l-and-xl-tales`)

These proposals restate the source report. The swarm linker decides which figures to publish and where to place them.

```yaml
source: research:202612/tale_coder_model_routing_and_sizes/tale_coder_model_routing_and_sizes__final.md
producer: research.77.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## xlarge-direct-coding

```yaml
anchor: |-
  they already write `size: small | medium` + `model: "@xlarge"`
question: |-
  How can an epic phase or a tale use the `@xlarge` pool for direct coding?
illustrates: |-
  A medium size with `model: "@xlarge"` would keep both workflows on direct coding, while `size: xlarge` starts planning on an epic phase and fails tale validation under Option A.
caption: "Under Option A, a medium tale could use the `@xlarge` pool and still require a commit, just like a medium epic phase."
review: "497.703×692 px, fit 100.0%. Both input pairs and all four outcomes are legible, with distinct workflow boundaries and clear arrows. Question and visual checks passed. 0 revisions."
```

```mermaid
---
title: "How can the @xlarge pool code directly?"
accTitle: "Two ways to specify xlarge on an epic phase and a tale"
accDescr: "A medium size with the xlarge model pool keeps both units on direct coding. An xlarge size starts planning on a phase and fails tale authoring under Option A."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 22
    wrappingWidth: 240
---
flowchart LR
  subgraph PHASE["Epic phase today"]
    direction TB
    PS["`**size: xlarge**<br/>Workflow size`"]
    PP["`**Plan first**<br/>No commit expected`"]
    PM["`**size: medium**<br/>model: #quot;@xlarge#quot;`"]
    PC["`**Direct coding**<br/>Commit expected`"]
    PS -->|"adds #plan"| PP
    PM -->|"uses @xlarge"| PC
  end
  subgraph TALE["Tale under Option A (proposed)"]
    direction TB
    TS["`**size: xlarge**<br/>Workflow size`"]
    TR["`**Authoring fails**<br/>Maximum size is medium`"]
    TM["`**size: medium**<br/>model: #quot;@xlarge#quot;`"]
    TC["`**Direct coding**<br/>Commit expected`"]
    TS -.->|"invalid size"| TR
    TM -.->|"uses @xlarge"| TC
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class PS,PM,TS,TM,PP focus
  class PC,TC outcome
  class TR risk
  class TC proposed
  style PHASE fill:none,stroke:#3B78C2
  style TALE fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

## stale-alias-at-approval

```yaml
anchor: |-
  can still rescue a draft with a stale alias
question: |-
  When would a stale model alias block approval of a tale at a plan gate?
illustrates: |-
  The proposed gate check would block acceptance only if the coder would use the stale alias, so a reviewer could rescue the draft with an override.
caption: "Under the proposal, a stale tale alias would block approval only if the gate would launch a coder with that alias."
review: "681.676×760 px, fit 95.8%. The two bypasses and refusal are distinct, and the worker branch leads to the catalog check. Question and visual checks passed. 1 revision."
```

```mermaid
---
title: "When would a stale tale alias block approval?"
accTitle: "Proposed live catalog check for a tale with a model alias"
accDescr: "Only a coder launch using the tale alias checks that alias. A real override bypasses it. A stale winning alias blocks acceptance."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 14
    wrappingWidth: 240
---
flowchart TD
  RUN{{"`**Launch a coder?**`"}}
  SKIP["`**No coder**<br/>Skip alias check`"]
  OVERRIDE{{"`**Reviewer override?**`"}}
  RESCUE["`**Use the override**<br/>Skip tale alias`"]
  VALID{{"`**Alias in live catalog?**`"}}
  PASS["`**Alias valid**<br/>Continue checks`"]
  BLOCK["`**Block acceptance**<br/>Report stale alias`"]
  RUN -.->|"No"| SKIP
  RUN -.->|"Yes"| OVERRIDE
  OVERRIDE -.->|"Yes, picker, -m<br/>or custom %model"| RESCUE
  OVERRIDE -.->|"No, or #quot;worker#quot;"| VALID
  VALID -.->|"Yes"| PASS
  VALID -.->|"No"| BLOCK
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class RUN,OVERRIDE,VALID decision
  class SKIP,RESCUE,PASS outcome
  class BLOCK risk
  class RUN,OVERRIDE,VALID,SKIP,RESCUE,PASS,BLOCK proposed
```

## selector-whitespace

```yaml
anchor: |-
  accepts either a valid `parse_model_alias_selector` compound expression or a single whitespace-free token
question: |-
  How would the proposed checks reject spaces in a model name while preserving spaces between alternatives?
illustrates: |-
  The proposed validator would check each model token separately, while the launch formatter would protect the full selector from truncation at the first space.
caption: "The proposal rejects whitespace inside a model token and uses `%model(…)` to preserve spaces between alternatives at launch."
review: "677.665×960 px, fit 93.0%. The rejection paths and both directive forms are readable with no line crossings. Question and visual checks passed. 1 revision."
```

```mermaid
---
title: "Where would a model selector allow spaces?"
accTitle: "Checking model names and formatting the whole selector"
accDescr: "Reject spaces inside a member, check every member against the catalog, then format the entire expression for the launch directive."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 12
    wrappingWidth: 240
---
flowchart TD
  PARSE["`**Parse the selector**<br/>Pool | or fallback ||`"]
  SPACE{{"`**Whitespace in a token?**`"}}
  BAD["`**Reject token**<br/>claude/opus high`"]
  CHECK{{"`**All tokens pass<br/>catalog checks?**`"}}
  FAIL["`**Reject selector**<br/>Invalid model`"]
  FORMAT{{"`**Full selector has**<br/>**whitespace or ,()= ?**`"}}
  LONG["`**Format full value**<br/>%model(…)`"]
  BARE["`**Use bare syntax**<br/>%model:value`"]
  PARSE -.->|"check each token"| SPACE
  SPACE -.->|"Yes"| BAD
  SPACE -.->|"No"| CHECK
  CHECK -.->|"No"| FAIL
  CHECK -.->|"Yes, at launch"| FORMAT
  FORMAT -.->|"Yes"| LONG
  FORMAT -.->|"No"| BARE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class SPACE,CHECK,FORMAT decision
  class PARSE,LONG,BARE outcome
  class BAD,FAIL risk
  class PARSE,SPACE,CHECK,FORMAT,LONG,BARE,BAD,FAIL proposed
```
