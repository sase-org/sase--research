# Diagram proposals: Making `sase stats project` show the true commit count

Proposals for the swarm linker. Each diagram restates only what the source report says.

```yaml
source: research:202612/stats_project_confirmed_commit_counts/stats_project_confirmed_commit_counts__final.md
producer: research.sase-255.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## fetch-count-source

```yaml
anchor: |-
  It updates `origin/master`, then the count still reads `HEAD`.
question: |-
  Why can -F report two commits after fetching five, and which branch would the fix count?
illustrates: |-
  Without `origin/HEAD`, the same fetch leaves two commits on the checkout and five on `origin/master`, so the choice of branch changes the count.
caption: "In the test clone, the proposed fix would count all five commits on `origin/master` while the checkout stays at two."
review: "570.234×457 px, fit 100%. The panels show which branch supplies each count. Labels and arrows are clear after 1 revision to align the comparison."
```

```mermaid
---
title: "Why can -F count only 2 of 5 commits?"
accTitle: "Counting after a fetch when origin/HEAD is missing"
accDescr: "In the test clone, the checkout had two commits and the fetched branch had five. Today's fallback counts the checkout. The proposed rule counts the remote default branch."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 28
    wrappingWidth: 255
---
flowchart TD
  subgraph FIX["Proposed"]
    direction TB
    D["`**Fetch with -F**<br/>Update origin/master`"]
    E["`**Read origin/master**<br/>Remote default branch`"]
    F["`**Expected count**<br/>5 commits`"]
    D -.->|"No origin/HEAD alias"| E
    E -.-> F
  end
  subgraph NOW["Today"]
    direction TB
    A["`**Fetch with -F**<br/>Update origin/master`"]
    B["`**Read HEAD**<br/>Checked-out branch`"]
    C["`**Reported count**<br/>2 commits`"]
    A -->|"No origin/HEAD alias"| B
    B --> C
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class A,D focus
  class B,C risk
  class E,F outcome
  class D,E,F proposed
  style NOW fill:none,stroke:#C0392B
  style FIX fill:none,stroke:#2E7D4F
```

## check-outcomes

```yaml
anchor: |-
  the number itself changes, so even a screenshot is honest.
question: |-
  Why do skipped checks and failed checks look different in the report?
illustrates: |-
  The proposal leaves `-N` counts unmarked, flags affected counts after a partial check and shows one warning for a complete outage.
caption: "646.251×764 px, fit 100%. Each branch leads to the expected message with no crossings. Shorter labels restored full size in 1 revision."
review: "646.251×764 px, fit 100%. Each branch leads to the expected message with no crossings. Shorter labels restored full size in 1 revision."
```

```mermaid
---
title: "How would the report flag unchecked counts?"
accTitle: "Proposed check results for repos with an origin"
accDescr: "Choosing -N skips checks and leaves counts unmarked. Full success confirms the counts. Partial failure marks affected counts and names the repo. A complete outage gets one warning."
config:
  flowchart:
    rankSpacing: 15
    nodeSpacing: 15
    wrappingWidth: 225
---
flowchart TD
  MODE{{"`**Chose -N?**`"}}
  PASS{{"`**All checks passed?**`"}}
  DOWN{{"`**Any check passed?**`"}}
  SKIP["`**Skipped**<br/>Unmarked<br/>local counts`"]
  OK["`**Confirmed**<br/>Counts match<br/>origin`"]
  SOME["`**Partial**<br/>≥ on affected counts<br/>Name unchecked repos`"]
  ALL["`**Offline**<br/>One warning<br/>for all repos`"]
  MODE -.->|Yes| SKIP
  MODE -.->|No| PASS
  PASS -.->|Yes| OK
  PASS -.->|No| DOWN
  DOWN -.->|Yes| SOME
  DOWN -.->|No| ALL
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class MODE,PASS,DOWN decision
  class SKIP,OK muted
  class SOME,ALL risk
  class MODE,PASS,DOWN,SKIP,OK,SOME,ALL proposed
```

## last-checked-time

```yaml
anchor: |-
  The fetch above deliberately leaves `FETCH_HEAD` alone
question: |-
  How can the next offline run get an accurate age if the fetch leaves FETCH_HEAD untouched?
illustrates: |-
  The proposed `-N` report would use each code repo’s cached check time or `FETCH_HEAD` fallback to find the oldest check.
caption: "The oldest check among code repos sets the displayed age, with `FETCH_HEAD` supplying the time only where a cache entry is missing."
review: "509.797×652 px, fit 100%. The two time sources and oldest-time rule are clear. Line wrapping improved in 1 revision."
```

```mermaid
---
title: "Which check would set the age shown by -N?"
accTitle: "Proposed source of the last checked time"
accDescr: "Save confirmed checks together. On a later run with network checks disabled, use the cached time or fall back to FETCH_HEAD for each code repo. Show the oldest time across the code repos."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 26
    wrappingWidth: 250
---
flowchart TD
  WRITE["`**Online check**<br/>Save confirmed times together`"]
  CACHE{{"`**Time cached for this repo?**`"}}
  HIT["`**Fetch cache**<br/>Use confirmed check time`"]
  MISS["`**Fallback**<br/>Use FETCH_HEAD time`"]
  AGE["`**Last checked**<br/>Oldest time across code repos`"]
  WRITE -.->|"Later with -N<br/>For each code repo"| CACHE
  CACHE -.->|Yes| HIT
  CACHE -.->|No| MISS
  HIT -.-> AGE
  MISS -.-> AGE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class WRITE,HIT,MISS focus
  class CACHE decision
  class AGE outcome
  class WRITE,CACHE,HIT,MISS,AGE proposed
```
