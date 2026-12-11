# Diagram proposals: Out of Tokens: GitHub issue intake and the closing job ask

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/out_of_tokens_issue_intake_and_job_ask/out_of_tokens_issue_intake_and_job_ask__final.md
producer: research.90.image
check: "mmdc 12.0.0 with Puppeteer --no-sandbox and the PDF-mirroring config rendered 1 of 1 Mermaid diagrams"
```

## chooser-scope

```yaml
anchor: |-
  `config.yml` with `blank_issues_enabled: false` hides the blank option from
question: |-
  Who uses the chooser, and which issue-creation paths bypass forms?
illustrates: |-
  The proposed chooser hides blank issues from Read/Triage users, while Write+ users retain a blank-issue escape hatch and API/CLI creation bypasses forms.
caption: "With forms live on master, web permissions determine the blank option; API (programmatic) and CLI (command-line) creation bypass forms."
review: "732.937x788 px, fit 89.1%; question, visual, source, and unique-anchor checks passed; 0 revisions; alternative paths converge at the chooser"
```

```mermaid
---
title: "Proposed intake: who can bypass forms?"
accTitle: "Web permission and API bypass paths"
accDescr: "With the proposed forms on master, Read and Triage users use the chooser, Write users can choose a blank issue, and API or CLI creation bypasses forms."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TD
  ROUTE{{"`**Issue creation path?**`"}}
  MAINT{{"`**Use a template?**`"}}
  PICK["`**Template chooser**<br/>Bug, Feature, Question`"]
  FORM["`**Form submission**<br/>Preset label; configured type`"]
  BLANK["`**Maintainer blank issue**<br/>Forms bypassed`"]
  API["`**API / CLI issue**<br/>Forms bypassed; bots unchanged`"]
  ROUTE -.->|"Web: Read / Triage"| PICK
  ROUTE -.->|"Web: Write+"| MAINT
  ROUTE -.->|"API / CLI"| API
  MAINT -.->|"Yes"| PICK
  MAINT -.->|"No"| BLANK
  PICK -.->|"Choose and submit a form"| FORM
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class ROUTE,MAINT decision
  class PICK,FORM focus
  class BLANK,API outcome
  class PICK,FORM proposed
```
