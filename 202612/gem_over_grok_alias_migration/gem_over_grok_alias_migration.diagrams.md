# Diagram proposals: Migrating SASE Model Aliases from Grok to Gemini (`^gem-over-grok`)

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/gem_over_grok_alias_migration/gem_over_grok_alias_migration__final.md
producer: research.71.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 4 of 4 Mermaid diagrams"
```

## carbon-trial

```yaml
anchor: |-
  promote public `lead_model` only after ~10–15 Carbon-led swarms prove out.
question: |-
  What can the Carbon trial change?
illustrates: |-
  The proposed one-week review can change the Fable–Carbon mix independently of Wave 2, while a public switch to `@xxl` requires evidence from Carbon-led swarms.
caption: "The trial can favor Fable without delaying the rename, and public adoption would wait for about 10–15 successful Carbon-led swarms."
review: "659.819×566 px, fit 98.9%. The trial, rename and public rollout are distinct. Checked branch labels and arrowheads. One revision clarified quota use and weighting."
```

```mermaid
---
title: "What can the Carbon trial change?"
accTitle: "Proposed trial of Fable and Carbon High"
accDescr: "Weekly results can change the private mix without delaying the rename. Public adoption requires separate evidence from Carbon-led swarms."
config:
  flowchart:
    rankSpacing: 30
    nodeSpacing: 16
    wrappingWidth: 220
---
flowchart TD
  TRIAL["`**Proposed @xxl trial**<br/>Fable and Carbon High`"]
  REVIEW["`**One-week review**<br/>Quality and quota use`"]
  PUBLIC["`**Public lead**<br/>Keep @xlarge, then @xl`"]
  MIX["`**Adjust @xxl**<br/>Ordered fallback or<br/>2:1 favoring Fable`"]
  RENAME["`**Wave 2**<br/>Shorten aliases<br/>regardless of mix`"]
  ADOPT["`**Consider @xxl**<br/>For the public lead`"]
  TRIAL -.->|"opt-in runs"| REVIEW
  TRIAL -.->|"outside the trial"| PUBLIC
  REVIEW -.->|"if Carbon lags or<br/>uses too much quota"| MIX
  REVIEW -.->|"once Wave 1<br/>is verified"| RENAME
  PUBLIC -.->|"only after about 10–15<br/>successful Carbon-led<br/>swarms"| ADOPT
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class TRIAL,REVIEW,PUBLIC focus
  class MIX,RENAME,ADOPT outcome
  class TRIAL,REVIEW,PUBLIC,MIX,RENAME,ADOPT proposed
```

## top-alias

```yaml
anchor: |-
  When Opus and Neon are both available, it round-robins strictly 50/50 between them and never selects Codex.
question: |-
  When does the top alias choose Codex Astra?
illustrates: |-
  The proposed top alias replaces the Opus, Astra and Grok fallback order with an Opus–Neon rotation backed by Codex Astra.
caption: "Opus and Neon would split turns equally when both are available, with Astra covering the case where both are disabled."
review: "666.469×505 px, fit 97.9%. The two routes answer when Astra takes over. Checked labels and arrows. One revision placed the routes side by side."
```

```mermaid
---
title: "When does the top alias choose Codex Astra?"
accTitle: "Top-tier selection before and after the proposed change"
accDescr: "Today the fallback order is Opus, Astra, then Grok. With the proposed pool, Opus and Neon split turns when both are available and Astra covers dual disablement."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 16
    wrappingWidth: 240
---
flowchart TB
  subgraph NEXT["Proposed · @xlarge, then @xl"]
    direction TB
    P["`**Opus and Neon**<br/>Round-robin pool`"]
    E["`**Equal rotation**<br/>50% each`"]
    F["`**Codex Astra**<br/>Last resort`"]
    P -.->|"both available"| E
    P -.->|"both disabled"| F
  end
  subgraph NOW["Today · @xlarge"]
    direction TB
    A["`**Claude Opus**<br/>First choice`"]
    B["`**Codex Astra**<br/>Second choice`"]
    C["`**Grok 4.7**<br/>Last resort`"]
    A -->|"Opus unavailable"| B
    B -->|"Astra unavailable"| C
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class A,B,C focus
  class P,E,F outcome
  class P,E,F proposed
  style NOW fill:none,stroke:#3B78C2
  style NEXT fill:none,stroke:#2E7D4F
```

## gemini-errors

```yaml
anchor: |-
  Because SASE does not fail over after an invocation error
question: |-
  What happens after a Gemini launch fails?
illustrates: |-
  An invocation error ends the current launch without failover, while a recognized quota error also disables Antigravity machine-wide for later pool selections.
caption: "A plan or quota error ends the launch, and a recognized quota error sends later launches to other providers."
review: "556.247×742 px, fit 100.0%. Both errors lead to the same immediate outcome. Checked the separate later path and arrowheads. One revision clarified the conditions."
```

```mermaid
---
title: "What happens after a Gemini launch fails?"
accTitle: "Current invocation errors and later provider selection"
accDescr: "Either invocation error ends the current attempt without failover. A recognized quota error also disables Antigravity across the machine for later selections."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 22
    wrappingWidth: 250
---
flowchart TD
  CHECK["`**Antigravity installed**<br/>Plan access unchecked`"]
  SHARED["`**Shared Gemini quota**<br/>Neon, Hydrogen and Carbon`"]
  PLAN["`**Access error**<br/>Restricted Gemini model`"]
  LIMIT["`**Quota error**<br/>Gemini limit reached`"]
  FAIL["`**Either error**<br/>No provider switch<br/>for this launch`"]
  OFF["`**Antigravity disabled**<br/>Across the machine`"]
  LATER["`**Later launches**<br/>Pools use other providers`"]
  CHECK -->|"if plan denies access"| PLAN
  SHARED -->|"on a recognized error"| LIMIT
  PLAN --> FAIL
  LIMIT --> FAIL
  LIMIT -->|"also"| OFF
  OFF -->|"affects"| LATER
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class CHECK,SHARED focus
  class PLAN,LIMIT,FAIL,OFF risk
  class LATER outcome
```

## stored-names

```yaml
anchor: |-
  Migrate `llm_lb.json` and `llm_override.json` keys (`xsmall`..`xlarge` → `xs`..`xl`) on read
question: |-
  Which long names change in Wave 2?
illustrates: |-
  Wave 2 would migrate saved model keys on read and flag retired aliases in user settings while preserving phase sizes in plans and SQLite.
caption: "Saved model keys would migrate automatically, `sase doctor` would flag stale settings, and phase sizes would keep their long names."
review: "667.062×454 px, fit 97.9%. The three branches distinguish migration, warnings and preservation. Labels and arrows are clear. Zero revisions."
```

```mermaid
---
title: "Which long names change in Wave 2?"
accTitle: "Proposed handling of stored model aliases and phase sizes"
accDescr: "Saved balancing and override keys migrate on read. Doctor warns about retired aliases in configuration. Plans and databases retain long phase sizes."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 16
    wrappingWidth: 220
---
flowchart TD
  CUT["`**Proposed alias rename**<br/>@xlarge becomes @xl`"]
  KEYS["`**Saved model keys**<br/>Load balancing<br/>and overrides`"]
  CONF["`**User settings**<br/>Model defaults and<br/>escalation floors`"]
  PHASE["`**Phase sizes**<br/>Plans and SQLite`"]
  MOVE["`**Migrate on read**<br/>xlarge becomes xl`"]
  WARN["`**sase doctor**<br/>Warn about @xlarge`"]
  KEEP["`**Keep long values**<br/>xlarge stays xlarge`"]
  CUT -.->|"saved state"| KEYS
  CUT -.->|"configuration"| CONF
  CUT -.->|"separate names"| PHASE
  KEYS -.-> MOVE
  CONF -.-> WARN
  PHASE -.-> KEEP
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef proposed stroke-dasharray:5 3
  class CUT,KEYS,CONF,PHASE focus
  class MOVE,KEEP outcome
  class WARN decision
  class CUT,KEYS,CONF,PHASE,MOVE,WARN,KEEP proposed
```
