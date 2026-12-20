# Diagram proposals: How Similar Is SASE to Paperclip, and Which Projects Are Closer?

Proposals for the swarm linker. Each figure restates the source report.

```yaml
source: research:202612/sase_vs_paperclip_and_peer_orchestrators/sase_vs_paperclip_and_peer_orchestrators__final.md
producer: research.9w.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## git-ownership

```yaml
anchor: |-
  On Paperclip's standard coding path, the agent runs `git` and `gh` directly
question: |-
  Who controls Git in SASE and in each Paperclip coding mode?
illustrates: |-
  SASE hands declared changes to the host, while Paperclip gives standard agents direct Git access and routes low-trust pull request proposals through a controller that screens the diff.
caption: SASE’s host commits across repositories, while Paperclip agents usually run Git directly and the low-trust controller opens only quarantined drafts.
review: "829.648×815 px, fit 78.7%. Question and visual checks passed. Agent and controller roles are distinct and both diff outcomes are legible. 1 revision."
```

```mermaid
---
title: "Who controls Git in SASE and Paperclip?"
accDescr: "SASE agents declare changes for the host to commit. Standard Paperclip agents run Git directly. In low-trust review a controller can block a diff or open a quarantined draft pull request."
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 10
    padding: 10
    wrappingWidth: 240
---
flowchart TB
  subgraph SASE["SASE"]
    A["`**Agent**<br/>Declares changes`"]
    H["`**Host**<br/>Checks and commits<br/>across repositories`"]
    A -->|hands off| H
  end
  subgraph PC["Paperclip"]
    MODE{{"`**Which coding path?**`"}}
    DIRECT["`**Agent**<br/>Runs git and gh<br/>directly`"]
    CHECK["`**Controller**<br/>Checks the diff`"]
    BLOCK["`**Blocked**<br/>Examples include<br/>binaries and<br/>secret patterns`"]
    PUSH["`**Controller**<br/>Pushes only to a<br/>low-trust branch`"]
    DRAFT["`**Draft pull request**<br/>Quarantined`"]
    MODE -->|Standard| DIRECT
    MODE -.->|Low-trust review| CHECK
    CHECK -.->|Disallowed diff| BLOCK
    CHECK -->|Allowed diff| PUSH
    PUSH -->|opens| DRAFT
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class A,MODE,CHECK,PUSH focus
  class H,DIRECT,DRAFT outcome
  class BLOCK risk
  style SASE fill:none,stroke:#3B78C2
  style PC fill:none,stroke:#3B78C2
```

## worktree-isolation

```yaml
anchor: |-
  Per-task coding worktrees for agents are governed by
question: |-
  What does each Paperclip worktree feature isolate?
illustrates: |-
  The Paperclip development command isolates a server and database, while separate settings govern whether issues can share a directory or receive isolated coding worktrees.
caption: Paperclip’s development command isolates the server, its issue worktrees require opt-in, and SASE gives each running agent a clone by default.
review: "674.467×562 px, fit 96.8%. Question and visual checks passed. The server and task paths separate clearly and the default and opt-in labels are legible. 2 revisions."
```

```mermaid
---
title: "What do Paperclip worktrees isolate?"
accDescr: "The development command isolates a Paperclip server and database. Coding worktrees are separate and off by default, so issues can share a directory unless isolation is enabled."
config:
  flowchart:
    rankSpacing: 34
    nodeSpacing: 16
    wrappingWidth: 240
---
flowchart TD
  PURPOSE{{"`**What needs isolation?**`"}}
  CMD["`**paperclipai worktree**<br/>Development command`"]
  INSTANCE["`**Paperclip server**<br/>With its own database`"]
  FLAG{{"`**Issue worktrees enabled?**`"}}
  SHARED["`**Sharing possible**<br/>Issues may use<br/>one directory`"]
  GIT["`**Issue worktree**<br/>One repository<br/>per worktree`"]
  PURPOSE -->|Paperclip itself| CMD
  CMD -->|isolates| INSTANCE
  PURPOSE -->|Agent tasks| FLAG
  FLAG -->|No, default| SHARED
  FLAG -.->|Yes, opt in| GIT
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class CMD,SHARED focus
  class PURPOSE,FLAG decision
  class INSTANCE,GIT outcome
```

## merge-safeguards

```yaml
anchor: |-
  pins exact `refs/heads/<branch>` tips across checkouts at final review
question: |-
  When do Kraft, Atlas ADE and Gas City refuse a merge, roll it back or hold dependent work?
illustrates: |-
  Kraft checks for unreviewed commits after final review, Atlas ADE rolls back failing merges before pushing, and in pull request mode Gas City’s Gastown Refinery holds dependent work until the verified merge reaches the target branch.
caption: Kraft blocks unreviewed commits, Atlas ADE rolls back failed merges, and Gas City holds stacked pull requests until the verified merge reaches the target branch.
review: "719.219×433 px, fit 90.8%. Question and visual checks passed. Each condition leads to a distinct response and the three columns have no crossed arrows. 2 revisions."
```

```mermaid
---
title: "When do three close peers stop a change?"
accDescr: "Kraft blocks unreviewed commits after final review. Atlas ADE rolls back a failing merge before push. In pull request mode the Gastown Refinery in Gas City holds dependent work until the target branch contains the verified merge."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 10
    wrappingWidth: 225
---
flowchart TB
  subgraph G["Gas City"]
    QUEUE["`**Refinery queue**<br/>Stacked pull<br/>requests`"]
    WAIT["`**Hold**<br/>Dependent work`"]
    QUEUE -.->|"Verified merge<br/>still missing from<br/>target branch"| WAIT
  end
  subgraph A["Atlas ADE"]
    LOCK["`**Landing**<br/>One locked<br/>runway`"]
    BACK["`**Roll back**<br/>Before pushing`"]
    LOCK -.->|"Merge fails<br/>tests"| BACK
  end
  subgraph K["Kraft"]
    PIN["`**Final review**<br/>Pin each<br/>branch tip`"]
    STOP["`**Refuse merge**<br/>Stale approval`"]
    PIN -.->|"Unreviewed<br/>commit appears"| STOP
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class PIN,LOCK,QUEUE focus
  class WAIT decision
  class STOP,BACK risk
  style K fill:none,stroke:#3B78C2
  style A fill:none,stroke:#3B78C2
  style G fill:none,stroke:#3B78C2
```
