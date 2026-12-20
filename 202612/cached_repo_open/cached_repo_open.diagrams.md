# Diagram proposals: Cached repo open: consolidated verdict on finishing `tailnet-3a.4.1`

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/cached_repo_open/cached_repo_open__final.md
producer: research.7e.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## checkout-admission

```yaml
anchor: |-
  Valid existing checkouts (including dirty ones) reopen
question: |-
  When can a repository reopen below the proposed free-space floor?
illustrates: |-
  The proposed admission check lets valid checkouts reopen offline and refuses new writes if a required space reading is missing or below the floor.
caption: Even a dirty checkout can reopen below the floor if its root, location and repository identity all pass validation.
review: "680.008×912 px, fit 96.0%. Question and visual checks passed. Both refusal paths and the reuse exception are clear. No crossings. 0 revisions."
```

```mermaid
---
title: "When can a repo reopen below the proposed floor?"
accTitle: "Proposed free-space checks for repository opens"
accDescr: "A valid existing checkout can reopen offline, even when dirty. New writes with a zero floor skip probing. With a positive floor, missing readings and low space both cause a clean refusal."
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 20
    wrappingWidth: 255
---
flowchart TD
  VALID{{"`**Valid existing checkout?**`"}}
  REUSE["`**Reopen even if dirty**<br/>No network or cache lookup`"]
  ZERO{{"`**Floor set to zero?**`"}}
  READ["`**Check available space**<br/>At the write destination`"]
  MET{{"`**At least the floor?**`"}}
  ALLOW["`**Admit this write**<br/>Recheck before retries`"]
  STOP["`**Refuse the write**<br/>Leave no partial state`"]
  VALID -.->|"Yes"| REUSE
  VALID -.->|"No, write needed"| ZERO
  ZERO -.->|"Yes, skip probe"| ALLOW
  ZERO -.->|"No"| READ
  READ -.->|"Reading available"| MET
  READ -.->|"Probe failed"| STOP
  MET -.->|"Yes"| ALLOW
  MET -.->|"No"| STOP
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class VALID,ZERO,READ,MET decision
  class REUSE,ALLOW outcome
  class STOP risk
  class VALID,ZERO,READ,MET,REUSE,ALLOW,STOP proposed
```

## pilot-disk-savings

```yaml
anchor: |-
  total peak bytes than the standalone arm
question: |-
  How would the Apollo pilot tell whether sharing saves disk space?
illustrates: |-
  The matched two-worker runs compare peak disk use with and without sharing, counting blocks once per device and inode and including the mirror on the sharing side.
caption: Sharing passes the disk test only if peak usage falls after counting the mirror and each shared file once.
review: "622.078×652 px, fit 100.0%. Question and visual checks passed. Both runs and the disk criterion are clear. Labels and arrows are separate. 1 revision."
```

```mermaid
---
title: "How would the proposed pilot count disk savings?"
accTitle: "Measuring peak disk use in the Apollo pilot"
accDescr: "Compare two matched two-worker runs, including the mirror in the sharing run. Count physical blocks once per device and inode in each run. A lower peak meets only the disk criterion."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 18
    wrappingWidth: 270
---
flowchart TD
  OFF["`**Sharing off**<br/>Two workers, standalone clones`"]
  ON["`**Sharing on**<br/>Two workers, hardlinked clones`"]
  PEAK["`**Compare both peaks**<br/>Count blocks once per<br/>device and inode`"]
  SAVE{{"`**Lower peak with sharing?**`"}}
  PASS["`**Disk test passes**<br/>Other checks still apply`"]
  FAIL["`**Pilot fails**<br/>Keep the floor and sweeper`"]
  OFF -.->|"Baseline"| PEAK
  ON -.->|"Include mirror bytes"| PEAK
  PEAK -.-> SAVE
  SAVE -.->|"Yes"| PASS
  SAVE -.->|"No"| FAIL
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class OFF,ON,PEAK,SAVE focus
  class PASS outcome
  class FAIL risk
  class OFF,ON,PEAK,SAVE,PASS,FAIL proposed
```

## warm-mirror-fallback

```yaml
anchor: |-
  every open fetches the real remote
question: |-
  Can a warm mirror serve a new clone if the real remote fetch fails?
illustrates: |-
  A failed remote fetch or a failed staging step leads to the same free-space check before a standalone clone can be attempted.
caption: A new clone needs a successful remote fetch to use the mirror, and any standalone retry must pass the free-space check.
review: "636.857×960 px, fit 93.0%. Question and visual checks passed. Both failures visibly lead to the retry check. Labels fit without crossings. 1 revision."
```

```mermaid
---
title: "Does the proposed cache require a fresh fetch?"
accTitle: "Remote authentication and fallback for a new clone"
accDescr: "For a new clone from a warm mirror the real remote must be fetched. Either a fetch failure or a staging failure sends the standalone retry through the same free-space check."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 24
    wrappingWidth: 255
---
flowchart TD
  HIT["`**Warm mirror, new clone**<br/>Fetch from the real remote`"]
  FETCH{{"`**Fetch succeeded?**`"}}
  CLONE["`**Stage hardlinked clone**<br/>Restore the real remote URL`"]
  STAGED{{"`**Staging succeeded?**`"}}
  PUBLISH["`**Publish atomically**<br/>Use the staged checkout`"]
  FLOOR{{"`**Retry meets space floor?**`"}}
  RETRY["`**Try a standalone clone**<br/>Bypass the mirror`"]
  STOP["`**Refuse retry**<br/>Publish nothing`"]
  HIT -.-> FETCH
  FETCH -.->|"Yes, if space permits"| CLONE
  FETCH -.->|"No, fetch failed"| FLOOR
  CLONE -.-> STAGED
  STAGED -.->|"Yes"| PUBLISH
  STAGED -.->|"No, staging failed"| FLOOR
  FLOOR -.->|"Yes"| RETRY
  FLOOR -.->|"No"| STOP
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class HIT,CLONE,PUBLISH,RETRY focus
  class FETCH,STAGED,FLOOR decision
  class STOP risk
  class HIT,CLONE,PUBLISH,RETRY,FETCH,STAGED,FLOOR,STOP proposed
```
