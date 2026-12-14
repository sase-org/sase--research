# Diagram proposals: Merge "Future Work" into "How I use SASE"

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/future_work_merge_into_how_i_use/future_work_merge_into_how_i_use__final.md
producer: research.98.image
check: "mmdc 12.0.0 with the PDF-mirroring config and Puppeteer --no-sandbox rendered 3 of 3 Mermaid diagrams"
```

## preserve-the-beat

```yaml
anchor: |-
  carrying folds `bead_lifecycle`, `files_not_tracked_by_a_vcs`, and `goals`. They land
question: |-
  Where does the grouped future-work beat sit before and after the proposed move?
illustrates: |-
  The bob_task_events anchor carries its three folds from Future Work to How I use SASE after the worked example, preserving their grouping.
caption: "Keep Bob Task Events and its three folds together, immediately after the worked example in How I use SASE."
review: "410.984x692 px, fit 100.0%; question, source, labels, and visual checks passed; 1 revision"
```

```mermaid
---
title: "Proposed: keep the beat, change its section"
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 16
    wrappingWidth: 210
---
flowchart LR
  subgraph CURRENT["Current: Future Work"]
    direction TB
      OLD["`**Bob Task Events**<br/>Bead Lifecycle<br/>Files not tracked by version control<br/>Goals`"]
  end
  subgraph PROPOSED["Proposed: How I use SASE"]
    direction TB
    EXAMPLE["`**Worked example**<br/>Project cancellation fix`"]
      NEW["`**Bob Task Events**<br/>Bead Lifecycle<br/>Files not tracked by version control<br/>Goals`"]
    EXAMPLE -.->|"followed by, proposed"| NEW
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class OLD,EXAMPLE focus
  class NEW outcome
  class NEW proposed
  style CURRENT fill:none,stroke:#3B78C2
  style PROPOSED fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

## host-conflict-path

```yaml
anchor: |-
  any record whose `📎 Fold →` history disagrees with arrow evidence into a hostless
question: |-
  How can demoting the anchor create migration review work?
illustrates: |-
  Keeping the anchor and its three folds avoids host changes, while a record whose Fold history disagrees with arrow evidence becomes a hostless seed on the migration review list.
caption: "Keep hosts unchanged: conflicting Fold history and arrow evidence would otherwise turn records into hostless seeds for migration review."
review: "627.429x588 px, fit 100.0%; question, source, labels, and visual checks passed; conflicting-evidence branch only; 0 revisions"
```

```mermaid
---
title: "Why keep the anchor and fold hosts unchanged?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 20
    wrappingWidth: 220
---
flowchart TD
  KEEP["`**Recommended: keep hosts**<br/>Anchor and three folds`"]
  SAFE["`**No host-change conflicts**<br/>During migration`"]
  REWRITE["`**Rejected: demote anchor**<br/>Flatten folds; rewrite hosts`"]
  MISMATCH{{"`**History disagrees with arrows?**`"}}
  REVIEW["`**Hostless seed**<br/>Migration review list`"]
  KEEP -->|"avoids these conflicts"| SAFE
  REWRITE -->|"migration checks host evidence"| MISMATCH
  MISMATCH -->|"Yes: conflict rule applies"| REVIEW
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class KEEP focus
  class SAFE outcome
  class REWRITE,MISMATCH,REVIEW risk
```

## callout-publishing-blind-spot

```yaml
anchor: |-
  header (plus a `prettier=True` regression test). PDF proofs render callouts fine, so
question: |-
  Why can a good PDF proof and passing checks hide broken website callouts?
illustrates: |-
  PDF proofs render callouts fine, but the default Prettier pass collapses converted admonitions onto their header while every check exits 0.
caption: "A good PDF proof cannot validate website callouts: default publishing can collapse them while every check still passes."
review: "653.391x739 px, fit 99.9%; question, source, labels, and visual checks passed; 0 revisions"
```

```mermaid
---
title: "Why can a PDF proof miss broken callouts?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 16
    wrappingWidth: 210
---
flowchart TD
  CALLOUT["`**Callout content**<br/>Considered for the closing beat`"]
  subgraph PROOF["PDF proof"]
    PDF["`**Callouts render correctly**<br/>Does not reveal this bug`"]
  end
  subgraph PUBLISH["Default blog publishing, before the fix"]
    PRETTIER["`**Prettier formatting**<br/>proseWrap: always`"]
    BROKEN["`**Collapsed admonition**<br/>Content joins its header`"]
    CHECKS["`**Checks still pass**<br/>Bug is not caught`"]
    PRETTIER -->|"collapses converted content"| BROKEN
    BROKEN -->|"escapes existing checks"| CHECKS
  end
  CALLOUT -->|"rendered in proof"| PDF
  CALLOUT -->|"converted for publishing"| PRETTIER
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class CALLOUT,PRETTIER focus
  class PDF outcome
  class BROKEN,CHECKS risk
  style PROOF fill:none,stroke:#2E7D4F
  style PUBLISH fill:none,stroke:#C0392B
```
