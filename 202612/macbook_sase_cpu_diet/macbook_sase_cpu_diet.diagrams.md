# Diagram proposals: Cutting SASE's CPU use on the MacBook

These proposals restate the lead report for the swarm linker to place or omit.

```yaml
source: research:202612/macbook_sase_cpu_diet/macbook_sase_cpu_diet__final.md
producer: sase-26s.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 2 of 2 Mermaid diagrams"
```

## bead-cache-upgrade

```yaml
anchor: |-
  On an old cache, the code tries to index the new column before it checks the version.
question: |-
  Why does every read replay the event history, and how would a version check break the cycle?
illustrates: |-
  Indexing the missing `works_on` column blocks the rebuild on every read, while checking the version first would let the first read upgrade the cache.
caption: The first read could upgrade the version 3 cache and return the same results as a full replay.
review: "644.887×625 px, fit 100.0%. The loop and first-read upgrade answer the question. Labels and arrows are clear after one layout revision."
```

```mermaid
---
title: "Why does the bead cache stay on version 3?"
accDescr: "Today, indexing a missing column prevents a rebuild on every read. The proposed version check would let the first read upgrade the cache."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 20
    wrappingWidth: 235
---
flowchart TB
  subgraph FIX["Proposed upgrade"]
    direction TB
    START["`**Bead read**<br/>Version 3 cache`"]
    CHECK["`**Check version first**<br/>Version 4 required`"]
    REBUILD["`**Rebuild**<br/>Recreate cache tables`"]
    READY["`**Version 4 cache**<br/>First read matches replay`"]
    START -.->|"before schema changes"| CHECK
    CHECK -.->|"version mismatch"| REBUILD
    REBUILD -.-> READY
  end
  subgraph NOW["Today"]
    direction TB
    OLD["`**Bead read**<br/>Version 3 cache`"]
    INDEX["`**Try to index works_on**<br/>Before version check`"]
    FAIL["`**Missing column**<br/>Rebuild never runs`"]
    REPLAY["`**Full replay**<br/>Read all events`"]
    OLD --> INDEX
    INDEX -.->|"fails"| FAIL
    FAIL --> REPLAY
    REPLAY -->|"next read"| OLD
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class OLD,INDEX,START,CHECK focus
  class FAIL,REPLAY risk
  class REBUILD,READY outcome
  class START,CHECK,REBUILD,READY proposed
  style NOW fill:none,stroke:#C0392B
  style FIX fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

## macos-session-checks

```yaml
anchor: |-
  and keep the commands as fallback.
question: |-
  How could macOS check sessions twice a second with fresh boot times and still keep a fallback?
illustrates: |-
  The terminal interface launches three commands per check today, while the proposed direct calls would read boot time afresh and reserve the commands for fallback.
caption: Reading boot time afresh would avoid stale values after clock corrections and keep `ps` and `sysctl` available as fallbacks.
review: "715.828×589 px, fit 91.2%. The normal and fallback paths answer the question. Timings and branching arrows are clear after one layout revision."
```

```mermaid
---
title: "How would macOS session checks change?"
accDescr: "The terminal interface checks its session twice a second. Direct process calls would read boot time afresh and reserve the existing commands for fallback."
config:
  flowchart:
    rankSpacing: 25
    nodeSpacing: 14
    wrappingWidth: 240
---
flowchart TB
  subgraph FIX["Proposed macOS checks"]
    direction TB
    CHECK["`**Session check**<br/>Twice a second`"]
    CALL["`**Direct calls**<br/>sysctlbyname<br/>proc_pidinfo`"]
    IDLE["`**No commands**<br/>0.004 ms or less<br/>in tests`"]
    FALL["`**Commands**<br/>ps and sysctl`"]
    CHECK -.->|"read boot time afresh"| CALL
    CALL -.->|"normal path"| IDLE
    CALL -.->|"fallback only"| FALL
  end
  subgraph NOW["Today"]
    direction TB
    POLL["`**Session check**<br/>Twice a second`"]
    SPAWN["`**Commands**<br/>ps twice, sysctl once`"]
    TIME["`**Check time**<br/>About 7 ms in tests`"]
    POLL -->|"every check"| SPAWN
    SPAWN --> TIME
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class POLL,CHECK,CALL focus
  class SPAWN,FALL,TIME muted
  class IDLE outcome
  class CHECK,CALL,IDLE,FALL proposed
  style NOW fill:none,stroke:#6B7280
  style FIX fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```
