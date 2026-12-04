# Diagram proposals: SASE blog zettel album: consolidated review and critique

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/sase_blog_zettel_claims_review/sase_blog_zettel_claims_review__final.md
producer: research.7p.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 1 of 1 Mermaid diagrams; Puppeteer --no-sandbox; invalid-syntax negative control passed"
```

## hijack-editorial-choice

```yaml
anchor: |-
  If instead hijack stays as a feature,
question: |-
  How should the post resolve hijack versus deletion?
illustrates: |-
  The hijack/delete-stuff contradiction has two resolutions: the usage census supports a "What I got wrong" story, while retaining the feature requires a different deletion example.
caption: The census supports an unused-feature lesson; keeping hijack as a showcase requires a different deletion example.
review: "540x858.609 px, fit 100%; question, visual, and source-trace checks passed; 0 revisions"
```

```mermaid
---
title: "How should the post resolve hijack versus deletion?"
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 18
    wrappingWidth: 210
---
flowchart TD
  subgraph CURRENT["Current contradiction"]
    SHOW["`**agent_hijack note**<br/>Showcase hijack`"]
    DELETE["`**delete_stuff note**<br/>Delete hijack first`"]
  end
  CHOICE{{"`**Keep the feature showcase?**`"}}
  LESSON["`**Recommended: lesson**<br/>What I got wrong`"]
  CENSUS["`**Tell the usage story**<br/>One recorded human hijack`"]
  FEATURE["`**Alternative: feature**<br/>Keep hijack as showcase`"]
  REPLACE["`**Change delete_stuff**<br/>Choose another deletion example`"]
  SHOW -->|"both require a choice"| CHOICE
  DELETE -->|"both require a choice"| CHOICE
  CHOICE -.->|"No: proposed"| LESSON
  LESSON -.->|"proposed content"| CENSUS
  CHOICE -.->|"Yes: alternative"| FEATURE
  FEATURE -.->|"required if chosen"| REPLACE
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class SHOW,DELETE,FEATURE,REPLACE muted
  class CHOICE decision
  class LESSON,CENSUS outcome
  class LESSON,CENSUS,FEATURE,REPLACE proposed
  style CURRENT fill:none,stroke:#6B7280
```
