# Diagram proposals: Reading another project's memory: make it audited, visible and short

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202612/cross_project_memory_reads/cross_project_memory_reads__final.md
producer: sase-27k.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## checkout-selection

```yaml
anchor: |-
  a project name can point at the wrong checkout.
question: |-
  Which checkout would -p choose if several copies match or none is open?
illustrates: |-
  The proposed lookup prefers a checkout the run opened, uses the run’s workspace to break a tie, and distinguishes enabled projects from unopened linked repos.
caption: "The proposal uses the opened copy when possible and lists both paths if the workspace cannot settle a tie."
review: "849.388×634 px, fit 76.9%. Followed all five outcomes and checked label spacing and arrowheads. Passed after 1 revision."
```

```mermaid
---
title: "Which checkout would sase memory read -p use?"
accTitle: "Proposed checkout selection for a cross-project memory read"
accDescr: "A single opened match wins. Two matches require one in the run's own workspace. With no opened match, use the registered checkout of an enabled project or tell the agent how to open a linked repository."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  MATCH{{"`**Opened matches<br/>in this run?**`"}}
  TIE{{"`**One in this run’s<br/>workspace?**`"}}
  TYPE{{"`**Target type?**`"}}
  OPEN["`**Use the match**<br/>Opened copy`"]
  HERE["`**Use the copy**<br/>in this workspace`"]
  BOTH["`**Stop**<br/>List both paths`"]
  REG["`**Use fallback**<br/>Registered copy`"]
  LINK["`**Stop**<br/>Show the exact<br/>sase repo open<br/>command`"]
  MATCH -.->|Two| TIE
  MATCH -.->|One| OPEN
  MATCH -.->|None| TYPE
  TIE -.->|Yes| HERE
  TIE -.->|No| BOTH
  TYPE -.->|Enabled project| REG
  TYPE -.->|Linked repo| LINK
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class MATCH,TIE,TYPE decision
  class OPEN,HERE,REG outcome
  class BOTH,LINK risk
  class MATCH,TIE,TYPE,OPEN,HERE,BOTH,REG,LINK proposed
```

## instructions-output

```yaml
anchor: |-
  **Repos without `sase/memory/`** (`sase-core`) print their `AGENTS.md` unchanged.
question: |-
  When would an AGENTS.md read print project rules, the full file, or nothing?
illustrates: |-
  The command would refuse the agent’s own instructions and require a successful audit write before showing either the project view or an unchanged AGENTS.md.
caption: "After logging the read, the proposed command skips shared SASE text in project views and prints AGENTS.md unchanged for repositories without sase/memory/."
review: "563.664×808 px, fit 100.0%. Traced both refusal and write failure separately from the two output formats. Labels and arrows passed after 1 revision."
```

```mermaid
---
title: "What would an AGENTS.md read print?"
accTitle: "Proposed output of sase memory read for AGENTS.md"
accDescr: "The command refuses its own project's instructions. Foreign reads must be recorded before printing. For repositories with SASE memory the output is a project view, otherwise it is the unchanged file."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  OWN{{"`**Your own project?**`"}}
  REFUSE["`**Read refused**<br/>Already in context`"]
  WRITE{{"`**Audit row written?**`"}}
  FAIL["`**Write failed**<br/>Print nothing`"]
  MEM{{"`**Has a sase/memory<br/>directory?**`"}}
  VIEW["`**Project view**<br/>Full core notes<br/>Index of references<br/>and memory webs`"]
  RAW["`**Full file**<br/>AGENTS.md as is`"]
  OWN -.->|Yes| REFUSE
  OWN -.->|No| WRITE
  WRITE -.->|Yes| MEM
  WRITE -.->|No| FAIL
  MEM -.->|Yes| VIEW
  MEM -.->|No| RAW
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class OWN,WRITE,MEM decision
  class VIEW,RAW outcome
  class REFUSE,FAIL risk
  class OWN,WRITE,MEM,REFUSE,FAIL,VIEW,RAW proposed
```

## workspace-memory-status

```yaml
anchor: |-
  have in the WORKSPACES lane.
question: |-
  Which opens would get a memory marker, and when would a missed read appear in amber?
illustrates: |-
  The proposed WORKSPACES lane skips inherited opens, checks all of the run’s reads for the target and reserves amber for missed reads in projects the run changed.
caption: "The proposed WORKSPACES marker checks the whole run and highlights a missed read only if the run changed that project."
review: "589.181×784 px, fit 100.0%. Verified the four possible displays and checked the amber condition in words and color. Passed after 1 revision."
```

```mermaid
---
title: "Which memory status would WORKSPACES show?"
accTitle: "Proposed memory status in the WORKSPACES lane"
accDescr: "Skip inherited opens. For direct opens check the run's entire read history for this target. Mark a read with its time. A missing read can appear in amber only if the run changed that project."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  KIND{{"`**Inherited open?**`"}}
  SKIP["`**No marker**<br/>Skip inherited opens`"]
  FOUND{{"`**Read this project’s<br/>memory this run?**`"}}
  READ["`**memory read**<br/>Show the time`"]
  EDIT{{"`**Did the run change<br/>the project?**`"}}
  QUIET["`**memory not read**<br/>No amber highlight`"]
  WARN["`**memory not read**<br/>Amber highlight`"]
  KIND -.->|Yes| SKIP
  KIND -.->|No| FOUND
  FOUND -.->|No| EDIT
  FOUND -.->|Yes| READ
  EDIT -.->|No| QUIET
  EDIT -.->|Yes| WARN
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class KIND,FOUND,EDIT,READ focus
  class QUIET,SKIP muted
  class WARN decision
  class KIND,FOUND,EDIT,READ,QUIET,SKIP,WARN proposed
```
