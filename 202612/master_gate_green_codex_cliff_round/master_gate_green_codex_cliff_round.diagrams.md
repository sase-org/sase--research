# Diagram proposals: High-impact task bead round: Master Gate green, Codex cliff, and silent-loss fixes

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/master_gate_green_codex_cliff_round/master_gate_green_codex_cliff_round__final.md
producer: research.6y.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 4 of 4 Mermaid diagrams"
```

## release-checks

```yaml
anchor: |-
  step to a fully green Full CI, which `ci_watch` needs for release
question: |-
  Why can a release stall after Master Gate passes?
illustrates: |-
  The extra pytest-xdist argument affects both release checks, while the missing MONITOR TURN heading can independently fail scheduled Full CI.
caption: "Master Gate and scheduled Full CI must both pass, so the missing MONITOR TURN heading can still block release."
review: "613.203×494 px, fit 100.0%, question and visual checks passed, shared and separate failures are clear, 1 revision"
```

```mermaid
---
title: "Why can a release stall after Master Gate passes?"
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 14
    wrappingWidth: 200
---
flowchart TD
  ORDER["`**Test order**<br/>Missing request`"]
  CALL["`**pytest-xdist 3.9**<br/>Extra argument`"]
  VIS["`**Visual test**<br/>No MONITOR TURN`"]
  PUSH["`**Master Gate**<br/>Per commit`"]
  FULL["`**Full CI**<br/>Scheduled`"]
  BOTH["`**Release**<br/>Requires both to pass`"]
  ORDER -->|can fail| PUSH
  CALL -->|fails shard 8| PUSH
  CALL -->|fails every leg| FULL
  VIS -->|fails| FULL
  PUSH -->|failure blocks| BOTH
  FULL -->|failure blocks| BOTH
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class ORDER,CALL,VIS risk
  class PUSH,FULL focus
  class BOTH outcome
```

## cancellation-order

```yaml
anchor: |-
  First import during the hijack test binds the test lambda for the life
question: |-
  Why does test order affect cancellation?
illustrates: |-
  The launch module keeps the hijack test’s patched path helper when that test runs first, while all three tests pass in reverse order.
caption: "When the hijack test runs first, the launch module keeps its temporary path helper and the cancellation test searches a deleted directory."
review: "436.703×828 px, fit 100.0%, question and visual checks passed, both test orders and outcomes are legible, 1 revision"
```

```mermaid
---
title: "Why does test order affect cancellation?"
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 20
    wrappingWidth: 220
---
flowchart TD
  FIRST{{"`**Same worker**<br/>Which test runs first?`"}}
  PATCH["`**Hijack test**<br/>Replaces path helper`"]
  IMPORT["`**First import**<br/>Keeps test path helper`"]
  LOOKUP["`**Cancellation test**<br/>Looks in deleted folder`"]
  FAIL["`**Missing launch request**<br/>One of three fails`"]
  PASS["`**Reverse order**<br/>All three pass`"]
  FIRST -->|Hijack| PATCH
  FIRST -->|Cancellation| PASS
  PATCH -->|during hijack test| IMPORT
  IMPORT -->|later in same worker| LOOKUP
  LOOKUP --> FAIL
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class FIRST,PATCH,IMPORT focus
  class LOOKUP,FAIL risk
  class PASS outcome
```

## escalation-recovery

```yaml
anchor: |-
  one transient `OSError` during escalation gate creation settles
question: |-
  How could a failed escalation still reach a reviewer?
illustrates: |-
  The proposed recovery gives the unpublished gate a distinct retry ID that survives restarts and sends one actionable inbox item if retries run out.
caption: "After a confirmed publication failure, the proposed bounded retry would deliver the decision through the gate or, on exhaustion, one inbox item."
review: "738.125×731 px, fit 88.4%, question and visual checks passed, retry and inbox branches are distinct, 1 revision"
```

```mermaid
---
title: "How could a failed escalation still reach a reviewer?"
config:
  flowchart:
    rankSpacing: 15
    nodeSpacing: 12
    wrappingWidth: 205
---
flowchart TD
  subgraph NOW["Today"]
    OLD["`**Gate creation fails**<br/>Before publication`"]
    REFUSE["`**Next pass**<br/>Rejects old ID`"]
    LOST["`**Decision stuck**<br/>No notification`"]
    OLD -->|Same gate ID| REFUSE
    REFUSE -->|Every time| LOST
  end
  subgraph PROPOSAL["Proposed recovery"]
    NEW["`**Gate creation fails**<br/>Before publication`"]
    CLAIM["`**New attempt ID**<br/>Reuse across restarts`"]
    RETRY{{"`**Bounded retry succeeds?**`"}}
    SHOW["`**Gate published**<br/>One decision`"]
    FALLBACK["`**One inbox item**<br/>Original decision`"]
    NEW -.->|Confirmed unpublished| CLAIM
    CLAIM -.->|Retry| RETRY
    RETRY -.->|Yes| SHOW
    RETRY -.->|No, limit reached| FALLBACK
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class OLD,NEW,REFUSE,LOST risk
  class CLAIM,RETRY focus
  class SHOW,FALLBACK outcome
  class CLAIM,RETRY,SHOW,FALLBACK proposed
  style NOW fill:none,stroke:#C0392B
  style PROPOSAL fill:none,stroke:#3B78C2,stroke-dasharray:5 3
```

## worker-flake-proof

```yaml
anchor: |-
  require a loaded-repeat proof recorded in phase notes
question: |-
  What proof would let the lander close each flake?
illustrates: |-
  Each worker fix needs its own evidence from repeated runs under load, while closing sase-1vx also requires proof that it shares the fixed cause of sase-1v2.
caption: "The lander would verify each worker fix under load and leave sase-1vx open unless the shared cause and fix are proven."
review: "685.643×564 px, fit 95.2%, question and visual checks passed, each task leads to its own proof requirement, 1 revision"
```

```mermaid
---
title: "What proof would let the lander close each flake?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 14
    wrappingWidth: 220
---
flowchart TD
  CRASH["`**sase-1vm**<br/>Crash test<br/>8 workers`"]
  GC["`**sase-1v2**<br/>20+ clean runs<br/>8+ workers`"]
  RELATED["`**sase-1vx**<br/>Possible link<br/>to sase-1v2`"]
  PROOF{{"`**Under load**<br/>Repeat proof recorded?`"}}
  SAME{{"`**Shared cause proven**<br/>and fixed?`"}}
  CLOSE["`**Close proven task**<br/>Cite fix and evidence`"]
  KEEP["`**Leave task open**<br/>Note missing proof`"]
  SIBLING["`**Close sase-1vx**<br/>Cite fix and evidence`"]
  CRASH -.->|Crash test| PROOF
  GC -.->|UI worker test| PROOF
  RELATED -.->|Check link| SAME
  PROOF -.->|Yes| CLOSE
  PROOF -.->|No| KEEP
  SAME -.->|No| KEEP
  SAME -.->|Yes| SIBLING
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class CRASH,GC,RELATED,KEEP focus
  class PROOF,SAME decision
  class CLOSE,SIBLING outcome
  class CRASH,GC,RELATED,PROOF,CLOSE,KEEP,SAME,SIBLING proposed
```
