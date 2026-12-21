# Diagram proposals: Fixing `toobig_split`: Breaking the `%wait` Poison Chain, Hardening Admission Coordinators, and Redesigning the Split Queue

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/toobig_split_stall_and_queue_redesign/toobig_split_stall_and_queue_redesign__final.md
producer: research.7h.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## split-priority

```yaml
anchor: |-
  falling back to uncooled priority order when every candidate is cooling down.
question: |-
  Which file does a scan propose when high-priority files are cooling down?
illustrates: |-
  The proposed scan ranks oversized files by severity, tree, line count and path, then skips unchanged files proposed twice in 24 hours unless every candidate is cooling down.
caption: The proposed queue picks the highest-ranked file outside cooldown and uses the full ranking only when every file is cooling down.
review: "477.172×788 px, fit 100.0%. Question and visual checks passed. Both choices are distinct and the priority rules read top to bottom. 1 revision."
```

```mermaid
---
title: "Which file would the proposed queue pick?"
accTitle: "Proposed single-file selection with a retry cooldown"
accDescr: "Rank oversized files by severity, tree, size and path. Skip versions proposed at least twice in 24 hours unless every candidate is cooling down."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 24
    wrappingWidth: 340
---
flowchart TD
  BAND["`**Rank files over 700 lines**<br/>Violations, warnings, then FYIs`"]
  TIES["`**Within each band**<br/>Source before tests`"]
  SIZE["`**Within each tree**<br/>Longest first, then path`"]
  MARK["`**Cooldown after 2 proposals in 24h**<br/>Same path and content hash`"]
  ALL{{"`**All candidates cooling down?**`"}}
  PICK["`**Propose one file**<br/>First outside cooldown`"]
  FALL["`**Use the full ranking**<br/>Propose the top file`"]
  BAND -.-> TIES
  TIES -.-> SIZE
  SIZE -.-> MARK
  MARK -.-> ALL
  ALL -.->|"No"| PICK
  ALL -.->|"Yes"| FALL
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class BAND,TIES,SIZE,MARK focus
  class ALL decision
  class PICK,FALL outcome
  class BAND,TIES,SIZE,MARK,ALL,PICK,FALL proposed
```

## named-waits

```yaml
anchor: |-
  For a genuine pipeline chop
question: |-
  When should the scheduler retain a named wait, skip a dependent, or avoid a dependency entirely?
illustrates: |-
  The proposed scheduler omits wait_on for independent splits, preserves named waits for successful or remote predecessors, and skips downstream dependents after a local failure.
caption: The proposal keeps context and outputs for either a successful or remote predecessor while a failed local dependency stops its branch.
review: "648.653×936 px, fit 95.4%. Question and visual checks passed. Both routes to the named wait and the downstream skip are clear. 1 revision."
```

```mermaid
---
title: "Which jobs would keep a named wait?"
accTitle: "Proposed wait rules for independent splits and dependent jobs"
accDescr: "Independent splits omit wait_on. For true dependencies, retain named waits on remote or successful predecessors. Skip failed local dependencies and their dependents without launching runners."
config:
  flowchart:
    rankSpacing: 10
    nodeSpacing: 20
    wrappingWidth: 245
---
flowchart TD
  KIND{{"`**Required predecessor?**`"}}
  SPLIT["`**Independent splits**<br/>Omit wait_on`"]
  REMOTE{{"`**Remote predecessor?**`"}}
  OK{{"`**Did it succeed?**`"}}
  KEEP["`**Keep named %wait**<br/>Preserve context and outputs`"]
  SKIP["`**Record dependency_failed**<br/>Launch no runner`"]
  MORE["`**Skip downstream jobs**<br/>Propagate the failure`"]
  KIND -.->|"No"| SPLIT
  KIND -.->|"Yes, via wait_on"| REMOTE
  REMOTE -.->|"No, settled locally"| OK
  REMOTE -.->|"Yes"| KEEP
  OK -.->|"Yes"| KEEP
  OK -.->|"Failure or<br/>dependency_failed"| SKIP
  SKIP -.->|"via wait_on"| MORE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class KIND,REMOTE,OK decision
  class SPLIT,KEEP outcome
  class SKIP,MORE risk
  class KIND,SPLIT,REMOTE,OK,KEEP,SKIP,MORE proposed
```

## coordinator-recovery

```yaml
anchor: |-
  a permanent binary mismatch for that process, not a transient lock.
question: |-
  When should the coordinator poll again, restart, or alert an operator?
illustrates: |-
  The proposed coordinator polls a busy or rebuilding index again, restarts after a code swap and limits restarts for a newer schema before notifying an operator.
caption: The proposed coordinator releases its lock before either restart and alerts the operator when schema retries run out.
review: "753.771×786 px, fit 86.6%. Question and visual checks passed. All three triggers are legible and the two restart paths meet without crossings. 1 revision."
```

```mermaid
---
title: "When would the coordinator restart?"
accTitle: "Proposed coordinator recovery after a code swap or index error"
accDescr: "A busy or rebuilding index can be polled again. A newer schema triggers a bounded restart or an operator alert. A code swap triggers a restart after waiting for the writer."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 14
    wrappingWidth: 240
---
flowchart TD
  INDEX{{"`**What triggered recovery?**`"}}
  POLL["`**Temporary delay**<br/>Poll again`"]
  LOG["`**Log schema mismatch**<br/>Request restart`"]
  LIMIT{{"`**Restart limit reached?**`"}}
  ALERT["`**Stop**<br/>Notify the operator`"]
  WRITER["`**Wait for swap writer**<br/>120-second timeout`"]
  LOCK["`**Release admission lock**<br/>On either restart path`"]
  EXEC["`**Restart coordinator**<br/>Reload the code`"]
  INDEX -.->|"Index busy<br/>or rebuilding"| POLL
  INDEX -.->|"Newer index schema"| LOG
  LOG -.-> LIMIT
  LIMIT -.->|"Yes"| ALERT
  LIMIT -.->|"No"| LOCK
  INDEX -.->|"Code swap<br/>between actions"| WRITER
  WRITER -.-> LOCK
  LOCK -.-> EXEC
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class POLL,LOG,WRITER,LOCK,EXEC focus
  class INDEX,LIMIT decision
  class ALERT risk
  class INDEX,POLL,LOG,LIMIT,ALERT,WRITER,LOCK,EXEC proposed
```
