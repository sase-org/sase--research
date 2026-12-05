# Diagram proposals: Gate answers carry inputs — consolidated research

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/gate_answers_carry_inputs/gate_answers_carry_inputs__final.md
producer: research.7x.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 1 of 1 Mermaid diagrams; Puppeteer --no-sandbox; malformed-source check exited nonzero"
```

## custom-follow-up-boundary

```yaml
anchor: |-
  authors: custom gates may key follow-up turns only on the **full compiled branch**
question: |-
  How do custom gates restrict follow-up routing?
illustrates: |-
  Custom gates restrict follow-up keys to the full compiled branch, while answered subsets inherit top-level next and unanswered reserved keys never do, separating creation from resolution.
caption: "Custom follow-up keys name full branches; answered subsets inherit the default follow-up, while timeout, stopped, and failed never inherit it."
review: "495.672x832 px, fit 100.0%; reader question and visual checks passed; every node and visible edge traced to the anchor paragraph; 0 revisions"
```

```mermaid
---
title: "How do custom gates restrict follow-up routing?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TD
  subgraph CREATE["At gate creation"]
    KEY{{"`**Follow-up key?**`"}}
    ALLOWED["`**Allowed key**<br/>Full compiled branch`"]
    REFUSED["`**Creation refused**<br/>invalid_shell`"]
    KEY -->|"Full compiled branch"| ALLOWED
    KEY -->|"Subset of a branch"| REFUSED
  end
  subgraph RESOLVE["When resolving the gate"]
    CASE{{"`**Outcome case?**`"}}
    INHERIT["`**Top-level next**<br/>Inherited`"]
    NOINHERIT["`**Top-level next**<br/>Never inherited`"]
    CASE -->|"Answered subset"| INHERIT
    CASE -->|"timeout / stopped / failed"| NOINHERIT
  end
  CREATE ~~~ RESOLVE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class KEY,CASE decision
  class ALLOWED,INHERIT outcome
  class REFUSED,NOINHERIT risk
  style CREATE fill:none,stroke:#C77C02
  style RESOLVE fill:none,stroke:#C77C02
```
