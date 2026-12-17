# Diagram proposals: Upgrading from Google AI Pro: Ultra options, the Gemini 4 lineup, and what else the subscription buys

Each proposal restates findings from the source report. The swarm linker decides which figures to publish and where to place them.

```yaml
source: research:202612/google_ai_ultra_upgrade_and_gemini_lineup/google_ai_ultra_upgrade_and_gemini_lineup__final.md
producer: research.70.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## ultra-renewal

```yaml
anchor: |-
  keep 5x only if it recovers ~$80/month in saved time
question: |-
  How should you evaluate a month of Ultra 5x?
illustrates: |-
  The trial connects the Google One charge preview and both quota windows to the decision to return to Pro, keep Ultra 5x or consider Ultra 20x.
caption: "Keep Ultra 5x only if saved time, avoided overages and benefits you use are worth about $80 a month."
review: "687.125×836 px, fit 95.0%. The three renewal choices are legible and their conditions are distinct. Question and visual checks passed after 1 revision."
```

```mermaid
---
title: "How should you evaluate a month of Ultra 5x?"
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  BILL["`**If on annual Pro**<br/>Preview the Google One charge`"]
  MONTH["`**Ultra 5x**<br/>Try one month at $99.99`"]
  TRACK["`**Track 5-hour and weekly quotas**<br/>Log blocked hours and<br/>overages avoided`"]
  REVIEW{{"`**What did the trial show?**`"}}
  PRO["`**Return to Pro**<br/>Keep the new mix`"]
  KEEP["`**Consider keeping 5x**<br/>Time saved, overages<br/>avoided, perks used`"]
  MORE["`**Consider Ultra 20x**<br/>4× the 5x quota`"]
  BILL --> MONTH
  MONTH --> TRACK
  TRACK -->|Before renewal| REVIEW
  REVIEW -->|"Pro fits the<br/>new model mix"| PRO
  REVIEW -->|"5x recovers about<br/>$80 per month"| KEEP
  REVIEW -.->|"5x still blocks<br/>valuable work"| MORE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class BILL,MONTH,TRACK focus
  class REVIEW decision
  class PRO,KEEP,MORE outcome
```

## gemini-quota-options

```yaml
anchor: |-
  enable overage for a burst
question: |-
  What can you do when Gemini quota runs out?
illustrates: |-
  The December reading shows why waiting for the reset, switching to Claude 5.5 or temporarily enabling AI credits are separate options on Pro.
caption: "On Pro, Claude uses a separate allowance, while extra Gemini work in Antigravity before the reset requires AI credits and enabled overages."
review: "642.859×676 px, fit 100.0%. The reset, separate allowance and temporary credit path are easy to follow. Question and visual checks passed after 1 revision."
```

```mermaid
---
title: "What can you do when Gemini quota runs out?"
config:
  flowchart:
    rankSpacing: 15
    nodeSpacing: 14
    wrappingWidth: 260
---
flowchart TD
  ZERO["`**Pro on 16 Dec 2026**<br/>Gemini weekly quota at 0%<br/>No credits, overages off`"]
  CHOICE{{"`**What do you need?**`"}}
  RESET["`**Wait for reset**<br/>Sunday, 20 Dec`"]
  CLAUDE["`**Claude 5.5**<br/>Separate quota<br/>100% remaining`"]
  PACK["`**One-time credit pack**<br/>Shared with Flow<br/>Turn on “Use AI Credits”`"]
  DISABLE["`**Disable overages**<br/>Keep auto-reload off`"]
  ZERO --> CHOICE
  CHOICE -.->|"Gemini later"| RESET
  CHOICE -.->|"Another model"| CLAUDE
  CHOICE -.->|"More Gemini now"| PACK
  PACK -->|"After the burst"| DISABLE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class ZERO,PACK focus
  class CHOICE decision
  class RESET,CLAUDE,DISABLE outcome
```

## model-selection

```yaml
anchor: |-
  `agy/…` directives pass through anyway (verified in `_registry_resolution.py`)
question: |-
  Why can a model outside the sase catalog work?
illustrates: |-
  The two paths show how sase passes through explicit Antigravity names missing from its catalog while its tier defaults still point to rejected models.
caption: "Explicit model names can work in Antigravity even when sase omits them from autocomplete and its bundled defaults fail."
review: "750.734×652 px, fit 87.0%. The live route, rejection and proposed fix are clear without color. Question and visual checks passed after 1 revision."
```

```mermaid
---
title: "Why can a model outside the sase catalog work?"
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 14
    wrappingWidth: 260
---
flowchart TD
  ROUTE{{"`**What selects the model?**`"}}
  EXPLICIT["`**Explicit agy/… name**<br/>Carbon, Orchestrator<br/>or Claude 5.5`"]
  DEFAULT["`**Bundled tier defaults**<br/>Old Flash or Argon names`"]
  PASS["`**sase passes it through**<br/>No autocomplete or advice`"]
  LIVE["`**Antigravity lists it**<br/>Available on Pro`"]
  FAIL["`**Antigravity rejects it**<br/>Enterprise only`"]
  FIX["`**Proposed default**<br/>Hydrogen`"]
  ROUTE -->|"Explicit name"| EXPLICIT
  ROUTE -->|"Tier default"| DEFAULT
  EXPLICIT -->|"Missing in catalog"| PASS
  PASS --> LIVE
  DEFAULT -.->|"Current failure"| FAIL
  DEFAULT -.->|"Suggested fix"| FIX
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class ROUTE decision
  class EXPLICIT,DEFAULT,PASS,LIVE,FIX focus
  class FAIL risk
  class FIX proposed
```
