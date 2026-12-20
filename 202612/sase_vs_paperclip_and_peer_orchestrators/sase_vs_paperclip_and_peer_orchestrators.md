# How Similar Is SASE to Paperclip, and Which Projects Are Closer?

> **Research query:** How similar is SASE to Paperclip, and are there other tools or GitHub projects that are even more similar to SASE? Give Paperclip and every other similar project worth flagging a similarity score from 1 to 10.

![Infographic comparing SASE and Paperclip at an overall similarity of 6.0 / 10, and listing the closer tools Gas City, Kraft, Atlas ADE, Ordewell, and Gas Town with their similarity scores](sase_vs_paperclip_and_peer_orchestrators_infographic.png)

## Bottom line

### SASE vs. Paperclip: **6.0 / 10** (same control-plane layer, opposite product)

Paperclip ([`paperclipai/paperclip`](https://github.com/paperclipai/paperclip), ~123.3k ★, 10,454 commits, MIT) and SASE sit at the same architectural layer — **vendor-neutral control planes over authenticated coding-agent CLIs you already run** — and [diverge sharply](#deep-dive-on-sase-vs-paperclip) on who they serve, where state lives, and how code reaches Git:

- **Control-plane mechanics overlap (`7.0 / 10`):** Both wrap heterogeneous CLIs (Claude Code, Codex, OpenCode, Grok Build, Google Antigravity) without replacing their agent loops, execute work in bounded headless runs (SASE single-turn runs vs. Paperclip heartbeats), track hierarchical goals and blocker-linked tasks, schedule cron/event routines, enforce non-blocking human review gates, monitor stalled work, and record verified deliverables. Enabling Paperclip's [opt-in per-issue git worktrees](#three-factual-nuances-resolved-by-lead-code-inspection) raises its practical coding overlap to **`6.5 / 10`**.
- **Product philosophy, surface, and Git ownership (`3.0 / 10`):** Paperclip is a **web-and-Postgres "Corporate OS" for virtual AI companies** (*"If OpenClaw is an employee, Paperclip is the company. Manage business goals, not pull requests."*). Agents are persistent org-chart employees with titles, managers, chat threads, and dollar budgets; [standard agents run `git` and `gh` themselves](#figure-git-ownership); and Paperclip explicitly refuses prompt/workflow management (*"Not a prompt manager"*). SASE is **one developer's terminal-first, git-native software-engineering workbench** (*"One developer. A team of coding agents."*): ephemeral numbered clones, `#macro`/`%directive` prompt algebra, tiered audited Markdown memory, and single-turn agents that declare changes while the host verifies and writes multi-repo commits (`decisions:host-owned-completion`).

### Closer than Paperclip: **18 GitHub projects score 6.5–8.5 / 10**

Across [32 evaluated repositories and tools](#master-similarity-leaderboard-of-32-projects-and-categories), **18 software-engineering orchestrators are closer to SASE than Paperclip is**, led by [five projects](#tier-1-closest-architectural-and-process-peers) scoring **8.0–8.5 / 10**:

| Rank & Project | Score | Best SASE Comparison For | Decisive Gap vs. SASE |
|---|---:|---|---|
| **1. [Gas City](https://github.com/gastownhall/gascity)** *(+ Gas Town, `8.0`)* | **8.5 / 10** | Shared **Beads** lineage, TOML **Formulas** (bead DAGs), scheduled **Orders** (`AXE` analog), **Packs**, and **Refinery** verified merge queue | Web dashboard + CLI (no Textual TUI), Dolt store requirement, worker commits directly, no `#macro` DSL or tiered memory webs |
| **1. [Kraft](https://github.com/itsOmidKarami/kraft)** | **8.5 / 10** | End-to-end gated SDLC YAML chains (`spec → plan → verify → MR`), Textual 8 TUI (`kraft console`), tip-pinned final review (`reviewed_head.py`), session takeover, remote machines | SQLite store (no git-native Beads/Goals/Patches), worker commits first (host sweeps & merges), no `#macro` algebra or memory webs |
| **3. [Atlas ADE](https://github.com/The-Anthropocene/atlas-ade)** | **8.0 / 10** | Closest philosophical twin: Python/`uv`, `ade cockpit` TUI, 5/7 SASE CLIs, driver-owned commits + single landing runway, `ade-records` git branch, immutable Rulings, non-blocking deadline questions | Deliberately omits a background scheduler, notifications, task dependency DAGs, and macro/workflow DSLs (20k-LOC budget; 27 ★) |
| **3. [Ordewell](https://github.com/ordewell/ordewell)** | **8.0 / 10** | Host-owned multi-repo Git (`WorktreeIsolation` writes all commits after evidence verdicts), 6/7 SASE CLIs, TUI/Desktop/VS Code/CLI, usage-limit cross-runner carry-over | Session-scoped `.ordewell/` JSON plans (no git backlog or Patches), no recurring scheduler/remote fleet, no `#macros` or memory webs |

Behind that top group, **[Orchestrator.inc](https://github.com/OrchestratorInc/agent-orchestrator) (`7.5`)** is the closest large mainstream active repository (~16k ★, supporting all 7 SASE CLIs and automated PR/CI repair loops), tied at **`7.5 / 10`** with **[Bernstein](https://github.com/sipyourdrink-ltd/bernstein)** (cryptographic completion receipts and verifiable non-code artifacts), **[Software Factory](https://github.com/agentrail-co/software-factory)** (zero-credential sandboxes and offline base-commit verification gates), and **[MAIster](https://github.com/maister-dev/maister)** (highest raw workflow/landing mechanics in a multi-tenant web stack).

[The architectural routing tree](#figure-orchestrator-forks) shows the three structural forks where Paperclip, TUI session multiplexers, and SASE's closest engineering peers diverge.

<div id="figure-orchestrator-forks">

```mermaid
---
title: "Where do Paperclip and closer peers branch from SASE?"
accTitle: "Architectural forks separating Paperclip and closer peers from SASE"
accDescr: "Three decisions route multi-CLI agent orchestrators from company control planes (Paperclip, 6.0) and TUI session multiplexers (Agent Deck and Agent of Empires, 6.0) to SASE's closest software-engineering peers: Gas City (8.5), Kraft (8.5), Atlas ADE (8.0), and Ordewell (8.0)."
config:
  layout: dagre
  flowchart:
    rankSpacing: 28
    nodeSpacing: 16
    wrappingWidth: 210
---
flowchart TD
  Q1{{"`**Code-delivery focus?**`"}}
  CORP["`**Paperclip (6.0)**<br/>Company goals & budgets`"]
  Q2{{"`**Durable task gates?**`"}}
  MUX["`**Agent Deck (6.0)**<br/>**Agent of Empires (6.0)**<br/>TUI worktree sessions`"]
  Q3{{"`**How does Git land?**`"}}
  BEADS["`**Gas City (8.5)**<br/>Bead DAGs & Refinery`"]
  HOST["`**Kraft (8.5)**<br/>**Atlas ADE (8.0)**<br/>**Ordewell (8.0)**<br/>Host-verified Git`"]

  Q1 -->|Company board| CORP
  Q1 ==>|Code repos| Q2
  Q2 -->|Sessions only| MUX
  Q2 -->|Gated workflow| Q3
  Q3 -->|Bead queue| BEADS
  Q3 -->|Host-gated Git| HOST

  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class Q1,Q2,Q3 decision
  class CORP,MUX muted
  class BEADS,HOST outcome
```

_Paperclip shares SASE's multi-CLI control plane but branches off at the first fork toward company-wide Postgres workflows, whereas Gas City, Kraft, Atlas ADE, and Ordewell stay on the software-engineering path through isolated checkouts, durable gates, and verified Git landing._

</div>

### Why no project scores 9 or 10 / 10

Every major SASE subsystem now has at least one close external analog, yet no peer combines more than three of [SASE's five defining choices](#the-unmatched-five-part-sase-bundle): (1) inline `#macro`/`%directive` prompt composition with cross-provider `@xlarge`→`@xsmall` effort ladders (`decisions:size-alias-effort-ladder`), (2) single-turn agents whose `/sase_final` declarations let the host verify and write ordered multi-repo commits (`decisions:single-turn-agents`, `decisions:host-owned-completion`), (3) four distinct git-native work-unit layers (`Goal → Plan → Bead → Patch/Stitch`), (4) per-invocation instruction bundles rendered from Core/Reference/Web Markdown memory with audited reads, and (5) a solo-developer Textual TUI backed by Rust `sase-core`, `AXE` routines, long-command Monitors, and Tailscale `%dispatch`.

## Deep Dive on SASE vs Paperclip

*Unified score: `6.0 / 10`.*

### Where Paperclip genuinely converges with SASE

By commit `64d60c1784` (2026-12-20; 10,454 commits and 7,500+ merged PRs since March 2026), Paperclip has built serious systems machinery beneath its virtual-company framing:

1. **Broad BYOA CLI adapters + Rust runner:** `packages/adapters/` ships `claude-local`, `codex-local`, `opencode-local`, `gemini-local`, `grok-local`, `cursor-local`/`cloud`, `pi-local`, `kimi-local`, `hermes`(+`gateway`), and `openclaw-gateway`, while `packages/paperclip-runner` runs Google Antigravity (`agy`) and GitHub Copilot as regular harnesses (leaving only **Qwen Code** and **Muse Code** absent from SASE's seven).
2. **Bounded single-wake runs & non-blocking waits:** A Paperclip **heartbeat** (`docs/guides/agent-developer/heartbeat-protocol.md`) is one bounded headless invocation. When blocked on a human decision card, plan approval, or external dependency, the agent records state over REST and exits; a subsequent assignment, approval, comment, or cron/webhook **Routine** resumes the saved session. That mirrors `decisions:single-turn-agents` and `decisions:gates-never-block` closely.
3. **Verification watchdogs & deliverable schemas:** Paperclip distinguishes three automated monitors (`doc/TASK-WATCHDOG.md`): an opt-in **Task Watchdog** (waking a verification-shaped agent with server-enforced mutation scope when an issue subtree comes to rest with no live path), a **Silent Active-Run Watchdog** (detecting output stalls), and **Liveness Recovery**. Closing an issue can require SHA-256 verified `register_deliverable` artifacts (`doc/AGENT-ARTIFACTS.md`) or return HTTP 422 against an enforced result schema.

### Three factual nuances resolved by lead code inspection

1. **`paperclipai worktree` vs. per-task isolated workspaces:** One report cited `doc/worktrees.md` (`paperclipai worktree init`) as agent workspace isolation, while three flagged `feature-catalog.ts`. Direct inspection of both files confirms they solve different problems: `paperclipai worktree` seeds isolated *Paperclip server + embedded-Postgres development instances* when developing Paperclip itself in worktrees (and powers cloned board login handoffs). Per-task coding worktrees for agents are governed by `enableIsolatedWorkspaces` and `enableIsolatedWorkspacesByDefault` in `packages/shared/src/feature-catalog.ts:81-98` — **both still default to `false` on cloud and self-hosted installs**, isolate **one git repository per worktree**, and do not prevent two distinct issues from sharing a directory unless enabled. SASE allocates a numbered primary clone per running agent by default and audits linked, sidecar, and external repos via `sase repo open`.
2. **Who touches Git — including commit `20289787cb` (2026-12-19):** On Paperclip's standard coding path, the agent runs `git` and `gh` directly (`claude-local` defaults `dangerouslySkipPermissions` to `true` in `execute.ts`), while runtime code is forbidden from pushing. However, on **2026-12-19**, commit `20289787cb` added a 4,386-line controller-mediated `propose_pull_request` (`git.pr.propose`) tool in `PaperclipRunnerToolAuthority` for `low_trust_review` sandboxes (`allowsGitHubCredentialExport = false`). The controller reads the workspace diff without mutating the sandbox index, blocks `.github/workflows/**`, `.git/**`, binaries, symlinks, oversized diffs, and secret patterns, pushes only to `low-trust/<slug>-<short-id>`, and opens a quarantined Draft PR. That earns partial credit on [host-mediated landing](#unified-rubric-and-reconciled-1-10-scorecard) (`D5: ◐`), while remaining scoped to untrusted triage rather than SASE's universal multi-repo `/sase_final` commit finalizers.
3. **Why Paperclip will not add SASE's prompt or workflow layer:** In SASE, prior telemetry shows 95.3% of typed prompts invoke a `#macro` and 66.4% pick a model per prompt (`%m`). Paperclip binds harness and model to a persistent "employee" record, explicitly states *"Not a prompt manager"* in `README.md`, and removed both of its Q4 2026 workflow experiments (`Pipelines` in `9077748894` and `Cases` in `c7bbfe5009`). Similarly, Paperclip enforces dollar budgets (where flat-rate CLI subscriptions register `$0`), whereas SASE tracks subscription **usage windows** and gates runner admission against real provider quota.

[The Git-ownership diagram](#figure-git-ownership) shows SASE agents handing declared changes to the host, while standard Paperclip agents run Git directly and low-trust proposals pass through a diff-screening controller.

<div id="figure-git-ownership">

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

_SASE’s host commits across repositories, while Paperclip agents usually run Git directly and the low-trust controller opens only quarantined drafts._

</div>

[The worktree-isolation diagram](#figure-worktree-isolation) separates Paperclip's development command, which isolates a server and database, from the settings governing whether issues can share a directory or receive isolated coding worktrees.

<div id="figure-worktree-isolation">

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

_Paperclip’s development command isolates the server, its issue worktrees require opt-in, and SASE gives each running agent a clone by default._

</div>

## Unified Rubric and Reconciled 1-10 Scorecard

### Why the four independent reports scored Paperclip from 4 to 6.5

All four researchers observed the **same factual capabilities** in Paperclip and differed only in how their rubrics weighted *underlying mechanics* versus *product design center*:

- **`cdx` (`6.5 / 10`, `7.5` with per-issue isolation)** scored five workflow-transfer axes (Control, Isolation, Records, Workflow, Delivery) without docking web/Postgres/org-chart UX.
- **`grk` (`6 / 10`) and `gem` (`6.0 / 10`)** treated solo-operator focus, terminal-first ergonomics, and git-native engineering records as equal-weight dimensions alongside multi-CLI adapters, gates, and scheduling (`gem` explicitly splitting ~`7.5` control-plane overlap vs. ~`3.0` product/UX overlap).
- **`cld` (`4 / 10`, `4.2` computed)** scored Paperclip **`6.3 / 10` on mechanics** — matching the other three — and multiplied by a design-center discount (`0.6 + 0.4 × 0.17`) that capped any multi-tenant web/Postgres platform near `6`.

To preserve both signals without hiding mechanical peers behind a harsh multiplier, the unified rubric below scores **10 equal-weight SASE dimensions (1.0 point each, rounded to the nearest 0.5, floor 1.0)** and reports **Mechanics (`/10`)** and **Design Fit (`/10`)** side by side:

| # | Dimension (1.0 pt each) | Governing SASE Contract |
|---:|---|---|
| **D1** | **Multi-CLI Adapters & Routing** | Wraps authenticated vendor CLIs (Claude Code, Codex, Antigravity `agy`, Qwen Code, OpenCode, Muse Code, Grok Build) via normalized adapters (`decisions:adapters-normalize-harnesses`), per-task model choice, size-alias effort ladders (`decisions:size-alias-effort-ladder`), and multi-model fan-out. |
| **D2** | **Workspace & Multi-Repo Isolation** | Default per-agent checkout separation (SASE numbered clones; peer git worktrees or sandboxes) plus multi-repo / linked / sidecar coordination and audited external checkouts (`sase repo open`). |
| **D3** | **Solo-Dev Terminal / TUI Cockpit** | Built for **one developer supervising coding agents** from a keyboard-driven TUI and CLI (`sase tui`), rather than a multi-tenant corporate board or browser-only SaaS. *(Design Fit axis)* |
| **D4** | **Git-Native Engineering Work Units** | Durable, versioned separation between human-settled **Goals** (`decisions:goal-ledger`), **Plans**, dependency-tracked **Beads**, and PR-review **Patches & Stitches**. *(Design Fit axis)* |
| **D5** | **Single-Turn Host-Owned Landing** | Bounded single-turn execution (`decisions:single-turn-agents`); host — not the model — verifies dirty trees and owns commits/PRs (`decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion`). |
| **D6** | **Non-Blocking Gates & Escalation** | Human checkpoints (plans, questions, sudo, approvals) free the runner (`decisions:gates-never-block`), paired with autonomy profiles and capability escalation floors (`decisions:below-floor-strands-escalate`). |
| **D7** | **Verification Receipts & Review** | Recorded `ToolRuns`, failure-signature triage (`decisions:triage-annotates-does-not-change-exit-codes`), verdict receipts (`decisions:receipts-prove-before-they-skip`), and automated reviewer agents (**Mentors**). |
| **D8** | **Prompt Macros & Workflows** | Inline reusable prompt/directive language (`#macros`, `%model`, `%wait`, `+project`) plus authorable multi-step DAG/chain workflows and swarm synthesis. |
| **D9** | **Scheduler, Monitors & Remote Ops** | Always-on daemon + cron/event routines (`AXE`), long-command **Monitors** with prepared completion, chat/mobile notifications, and multi-machine `%dispatch`. |
| **D10** | **Tiered Audited Memory & Artifacts** | Git-tracked Core / Reference / Web Markdown memory (immutable `decisions`, `glossary`) rendered per invocation with audited reads, plus durable citable **Artifacts**. *(Design Fit axis)* |

### Master Similarity Leaderboard of 32 Projects and Categories

*Mechanics averages the 7 execution columns (`D1, D2, D5–D9`), scaled to 10; Design Fit averages `D3, D4, D10`, scaled to 10. Commit pins and counts were verified locally on **2026-12-20** unless marked `(web)`.*

| Rank | Project | Repository | Unified Score | Mech. | Fit | Verified Pin & Scale (2026-12-20) | Archetype & Key Trade-Off vs. SASE |
|---:|---|---|---:|---:|---:|---|---|
| 1 | **Gas City** | [`gastownhall/gascity`](https://github.com/gastownhall/gascity) | **8.5** | 8.9 | 7.3 | `9441a5423` (v1.5.3) · 8,237 commits · 1,681 ★ · MIT | Beads-native software factory: TOML v2 Formulas, Orders, Packs, multi-CLI Rigs, Gastown Refinery merge queue; web UI + CLI (no TUI), Dolt store. |
| 1 | **Kraft** | [`itsOmidKarami/kraft`](https://github.com/itsOmidKarami/kraft) | **8.5** | 9.1 | 7.0 | `69dc7a17ac` (v2.7) · 1,870 commits · Early · Apache-2.0 | Gated YAML SDLC chains, Textual 8 TUI (`kraft console`) + Web/VS Code, tip-pinned final review, session takeover, remote workers; SQLite store, no `#macros`/memory webs. |
| 3 | **Atlas ADE** | [`The-Anthropocene/atlas-ade`](https://github.com/The-Anthropocene/atlas-ade) | **8.0** | 7.4 | 9.3 | `9a9ae32` (v1.4.0) · 64 release commits · 27 ★ · MIT | Closest design twin: `ade cockpit` TUI, 5/7 SASE CLIs, driver commits + 1 runway, `ade-records` git branch, immutable Rulings, deadline questions; omits scheduler & DAGs. |
| 3 | **Ordewell** | [`ordewell/ordewell`](https://github.com/ordewell/ordewell) | **8.0** | 8.3 | 7.2 | `7d697b0dc` (v0.17.9) · 5,080 commits · 233 ★ · Apache-2.0 | Goal → editable task DAG, 6/7 SASE CLIs, TUI/Desktop/VS Code, core `WorktreeIsolation` writes all multi-repo commits on evidence verdicts, quota carry-over; `.ordewell/` JSON state, no scheduler. |
| 3 | **Gas Town** | [`gastownhall/gastown`](https://github.com/gastownhall/gastown) | **8.0** | 7.9 | 8.2 | `c781c120` (v1.2.1) · 7,786 commits · 19,159 ★ · MIT | Original Beads orchestrator: Mayor, Polecat worktrees, Convoys, Molecules, Witness/Deacon watchdogs, Refinery merge queue, `gt feed` TUI; now recommended via Gas City pack. |
| 6 | **Orchestrator.inc** | [`OrchestratorInc/agent-orchestrator`](https://github.com/OrchestratorInc/agent-orchestrator) | **7.5** | 8.4 | 5.3 | `987eaad9f0` (v0.16.2) · 5,693 commits · 16,036 ★ · Apache-2.0 | Largest active higher-scoring peer: **all 7 SASE CLIs** (40+ total), worktree/PR per worker, auto CI/conflict/review routing, reviewer agent, SSH hosts, mobile app; Desktop Kanban (no TUI/Beads). |
| 6 | **Bernstein** | [`sipyourdrink-ltd/bernstein`](https://github.com/sipyourdrink-ltd/bernstein) | **7.5** | 8.1 | 6.2 | `762d6ebb1` · 7,011 commits · Beta · Apache-2.0 | Deterministic Python scheduler, 55 CLI adapters, `bernstein live` TUI + cluster workers, offline ED25519/FIDO2 receipts & `ArtifactSpec` non-code deliverables; `.sdd/` state, non-blocking spawn quirk in YAML runner. |
| 6 | **Software Factory** | [`agentrail-co/software-factory`](https://github.com/agentrail-co/software-factory) | **7.5** | 8.9 | 4.3 | `2999a360` (v0.3) · 1,772 commits · 132 ★ · Apache-2.0 | Zero-credential sandboxes, offline `--network=none` base-commit gate verification, exact-SHA human approval, isolated Effector PR landing, path-scoped context; Web/macOS/iOS team UI. |
| 6 | **MAIster** | [`maister-dev/maister`](https://github.com/maister-dev/maister) | **7.5** | 9.2 | 3.7 | `13e11e1c7` · 3,953 commits · 11 ★ · MIT | Highest pure mechanics in a web stack: supervisor-owned worktrees/Git, slot-freeing `wait` nodes, `consensus` nodes, ACP multi-host (incl. `agy`), Markdown memory; Next.js + Postgres multi-tenant UI. |
| 10 | **YYLO** | [`yylo-dev/yylo`](https://github.com/yylo-dev/yylo) | **7.0** | 6.6 | 8.0 | `6fe20ae3` · 2,574 commits · 69 ★ · MIT | CLI harness (`agy`, Claude, Codex, Pi) with `:model` shortcuts, git-native YYLO Ledger + inline `##slug` prompt hydration, YAML loops, lease-token `yy merge land`; no daemon scheduler or gate algebra. |
| 10 | **Rove** | [`Sma1lboy/rove`](https://github.com/Sma1lboy/rove) | **7.0** | 7.6 | 5.7 | `1ee42b0cc` · 5,974 commits · 202 ★ · MIT | TUI-first ADE (`rove`) + Web/Desktop/Mobile, 20+ CLIs (6/7 SASE), automatic quota-limit cross-engine branch handoff, cron/CI Routines, SSH machines, Mods; interactive turns, no Beads/finalizers. |
| 10 | **Shep** | [`shep-ai/shep`](https://github.com/shep-ai/shep) | **7.0** | 7.3 | 6.2 | `5b2be0b5` (v1.254.0) · 1,247 commits · MIT | `shep tui` feature console + Web UI, worktree per feature, `--parent` dependency holds, `--no-fast` YAML PRD/plan gates, 3-retry CI auto-fix; narrower CLIs (2/7 SASE), agent executes git/PR. |
| 10 | **Orca** | [`stablyai/orca`](https://github.com/stablyai/orca) | **7.0** | 7.6 | 5.5 | `(web: orca.dev, 2026-12-20)` · ~198.4k ★ · MIT | High-adoption personal multi-agent desktop IDE (5.6 GB repo): aligned multi-repo worktrees, 5/7 SASE CLIs (incl. `agy`, Muse, Grok), orchestration DAGs + decision gates, usage display; GUI-first, full-autonomy defaults. |
| 10 | **AWS CAO** | [`awslabs/cli-agent-orchestrator`](https://github.com/awslabs/cli-agent-orchestrator) | **7.0** | 7.3 | 6.2 | `e39ca0f3` · 1,989 ★ · Apache-2.0 | Local Python supervisor + Rust `cao-tui`, 6/7 SASE CLIs, Python fan-out workflows + Adjudicated PR review panel, 5-scope self-learning memory, `cao schedule`; tmux sessions without default worktrees or host Git. |
| 10 | **Overstory** *(archived)* | [`jayminwest/overstory`](https://github.com/jayminwest/overstory) | **7.0** | 7.0 | 7.2 | `1,712 commits` · ~1.3k ★ · MIT *(archived May 2026)* | Historical near-twin: 11 CLIs, worktrees, Beads/Seeds tracker, Canopy prompts, Mulch memory, 3-tier watchdog, FIFO merge queue, `ov dashboard` TUI; archived in favor of headless runner `warren` (`6.0`). |
| 16 | **NEEDLE** | [`jedarden/NEEDLE`](https://github.com/jedarden/NEEDLE) | **6.5** | 6.4 | 6.8 | `23fdca1e` · 3,700 commits · 33 ★ · MIT | Rust deterministic state machine over atomic `bead-rs` claims: single-turn CLI dispatch, exit-code routing, 9-tier Strand Escalation, `ContextManifest`, reflection policy; rejects worktrees (ADR-015), no TUI. |
| 16 | **AI DevKit** | [`codeaholicguy/ai-devkit`](https://github.com/codeaholicguy/ai-devkit) | **6.5** | 6.3 | 7.0 | `8de819fd` · 1,039 commits · 1,683 ★ · Apache-2.0 | Unified config across 18 CLIs (**all 7 SASE CLIs**), `agent console` TUI, Telegram/Slack daemon, SQLite memory, distill handoffs, 28 SDLC skills; tmux injection, no worktrees/Beads/finalizers/scheduler. |
| 16 | **Archon** | [`coleam00/Archon`](https://github.com/coleam00/Archon) | **6.5** | 7.7 | 3.7 | `99f1610d0` · 24,164 ★ · MIT | Rich YAML DAG engine (`depends_on`, `loop.until_bash`, `fan_out`, non-blocking approval continuation host), cross-provider `@alias` tiers, worktrees, cron/GitHub/Slack triggers; web console over GitHub Issues. |
| 16 | **Maestro** | [`RunMaestro/Maestro`](https://github.com/RunMaestro/Maestro) | **6.5** | 6.9 | 5.5 | `(web, 2026-12-20)` · ~3.7k ★ · AGPL | Keyboard-centric desktop command center: multi-CLI worktrees, Playbooks, Cue event pipelines, markdown specs, **fresh isolated session per Auto-Run checklist task**; GUI-only, no Beads or host finalizer. |
| 16 | **Contrabass** | [`junhoyeo/contrabass`](https://github.com/junhoyeo/contrabass) | **6.5** | 6.6 | 6.2 | `528 commits` (Jul 2026) · 233 ★ · Apache-2.0 | Go Bubble Tea TUI reimplementation of Symphony: `WORKFLOW.md`, local + Linear/GitHub board, worktrees, phased `plan → exec → verify` Teams, `BlockedBy` & branch-advance checks; 2/7 SASE CLIs, quiet since Jul 2026. |
| 16 | **Crewplane** | [`crewplaneai/crewplane`](https://github.com/crewplaneai/crewplane) | **6.5** | 6.7 | 5.8 | `191 commits` · 56 ★ · Apache-2.0 | Python/`uv` CLI running versioned Markdown DAG workflows with multi-CLI fan-out, executor→reviewer loops, and on-disk handoff receipts; pure workflow runner (no TUI, worktree pool, Beads, or scheduler). |
| **22** | **Paperclip** *(benchmark)* | [`paperclipai/paperclip`](https://github.com/paperclipai/paperclip) | **6.0** | **7.0** | **3.5** | **`64d60c1784` · 10,454 commits · 123,260 ★ · MIT** | **AI company control plane: 12+ adapters (5/7 SASE CLIs), Rust runner, heartbeats, routines, approvals, Task Watchdogs, verified artifacts, low-trust PR tool; web/Postgres org-chart OS, opt-in worktrees, no `#macros`.** |
| 22 | **Rudder** | [`Undertone0809/rudder`](https://github.com/Undertone0809/rudder) | **6.0** | 6.9 | 3.8 | `2069830db` · 6,425 commits · 302 ★ · Apache-2.0 | Early-Paperclip fork refocusing on a compounding `Goal → Plan → Run → Review → Feedback → Skills` loop in a Rust/Electron + Postgres client; same distance from SASE's TUI/git-native SE model. |
| 22 | **House Party Protocol** | [`rusharlabs/house-party-protocol`](https://github.com/rusharlabs/house-party-protocol) | **6.0** | 5.9 | 6.3 | `9336de9` · 10 ★ · MIT | Stdlib Python verification layer: worktree lanes, dependency waves, cross-model `/deliberate` councils, evidence-bound "done" (closest to SASE clan waves/research swarms); no TUI, daemon, or tracker. |
| 22 | **Agent Deck** | [`asheshgoplani/agent-deck`](https://github.com/asheshgoplani/agent-deck) | **6.0** | 6.3 | 5.3 | `31e193d6` · 5,018 commits · 1,427 ★ · MIT | Go Bubble Tea TUI + phone web UI across 15+ CLIs (incl. `agy` & Muse), worktrees, SSH hosts, session handoff, Telegram/Slack Conductor, timer standing orders; no work ledger, landing gates, or memory. |
| 22 | **Agent of Empires** | [`agent-of-empires/agent-of-empires`](https://github.com/agent-of-empires/agent-of-empires) | **6.0** | 6.1 | 5.5 | `4,211 commits` · ~5.5k ★ · MIT | Rust TUI + Web/mobile session manager over tmux/worktrees/Docker with diff review and `aoaoe` supervisor plugin; stops at session multiplexing (no work units, finalizers, workflows, or memory). |
| 22 | **Claude Code (native)** | *(Anthropic first-party docs)* | **6.0** | 6.1 | 5.7 | `(web: code.claude.com, Dec 2026)` · Commercial | `claude agents` supervisor view, experimental teams, `/workflows`, `/batch` worktrees, routines, Telegram/Discord/iMessage channels, auto-memory; **single-vendor only** and agents commit directly. |
| 28 | **Multica** | [`multica-ai/multica`](https://github.com/multica-ai/multica) | **5.5** | 6.7 | 2.7 | `499642a7d` · 61,044 ★ · Source-available | Multiplayer human+agent Kanban board whose local daemon spawns **all 7 SASE CLIs** (31 total) with Autopilots and review gates; no per-task worktree model and explicitly targets teams over solo TUI users. |
| 28 | **OpenAI Symphony** | [`openai/symphony`](https://github.com/openai/symphony) | **5.5** | 5.7 | 4.8 | `be10a1b` (Sep 2026) · 47 commits · 28,556 ★ · Apache-2.0 | Influential Draft v1 `SPEC.md` + Elixir Codex preview polling Linear/trackers into isolated workspaces under repo-owned `WORKFLOW.md`; deliberately omits UI, multi-CLI catalog, memory, and host commits. |
| 28 | **Desktop Worktree ADEs** | [`generalaction/emdash`](https://github.com/generalaction/emdash) · [`Ivy-Tendril`](https://github.com/Ivy-Interactive/Ivy-Tendril) · Conductor · Paseo · T3 Code | **5.5** | 5.9 | 4.5 | `b1441ba9` (Emdash, 12,095 commits, 6.3k ★) · Conductor acquired by Meta 2026-11-04 | Visual GUI workbenches giving parallel CLIs git worktrees, diff viewers, PR flows, and (in Emdash/Ivy) SSH or plan annotations; lack git-native Beads/Goals, host finalizers, `#macros`, and tiered memory. |
| 31 | **Vibe Kanban** | [`BloopAI/vibe-kanban`](https://github.com/BloopAI/vibe-kanban) | **5.0** | 5.4 | 4.0 | `09576b3e6` · 2,113 commits · 29,062 ★ · Apache-2.0 | Pioneering multi-repo web Kanban + worktrees + Rust auto-commit container; **officially sunsetting** (company shut down, community local maintenance only) and lacks workflows, scheduler, or memory. |
| 32 | **Claude Squad** | [`smtg-ai/claude-squad`](https://github.com/smtg-ai/claude-squad) | **4.5** | 4.0 | 5.7 | `070eb93` · 223 commits · 9,002 ★ · AGPL-3.0 | Minimalist Go TUI + tmux + git worktree multiplexer: captures the first five minutes of parallel agent isolation and none of SASE's nine engineering, workflow, verification, or memory layers above it. |

*(Lower-layer non-peers for calibration: **Ruflo** [`ruvnet/ruflo`, 84.8k ★] scores **`4.0 / 10`** as an in-harness Claude Code swarm plugin rather than an external multi-CLI host; standalone **Beads** [`gastownhall/beads`, ~30k ★] scores **`4.0 / 10`** as a shared ledger component without agent execution; programmatic agent SDKs like **LangGraph / CrewAI / AutoGen** and single coding agents like **OpenHands / Aider / OpenClaw** score **`2.0–3.0 / 10`** because SASE and Paperclip orchestrate rather than replace them.)*

### 10-Dimension Capability Matrix: Top Peers vs. Paperclip

Legend: `●` Strong match (`0.8–1.0`) · `◐` Partial (`0.4–0.75`) · `○` Weak / absent (`0.0–0.35`)

| Project | `/10` | D1 Multi-CLI | D2 Isolation | D3 TUI / Solo | D4 Git Units | D5 Host Git | D6 Gates | D7 Receipts | D8 Macros / DAG | D9 Sched / Remote | D10 Memory / Art. |
|---|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Gas City** | **8.5** | ● | ● | ◐ | ● | ◐ | ● | ● | ● | ● | ◐ |
| **Kraft** | **8.5** | ● | ● | ● | ◐ | ● | ● | ● | ● | ● | ◐ |
| **Atlas ADE** | **8.0** | ● | ● | ● | ● | ● | ● | ● | ◐ | ○ | ● |
| **Ordewell** | **8.0** | ● | ● | ● | ◐ | ● | ◐ | ● | ◐ | ◐ | ◐ |
| **Gas Town** | **8.0** | ◐ | ● | ● | ● | ◐ | ● | ◐ | ◐ | ● | ◐ |
| **Orchestrator.inc** | **7.5** | ● | ● | ◐ | ◐ | ◐ | ● | ● | ◐ | ● | ◐ |
| **Bernstein** | **7.5** | ● | ● | ● | ◐ | ● | ◐ | ● | ◐ | ◐ | ● |
| **Software Factory** | **7.5** | ● | ● | ○ | ◐ | ● | ● | ● | ● | ◐ | ◐ |
| **MAIster** | **7.5** | ● | ● | ○ | ◐ | ● | ● | ● | ● | ● | ● |
| **YYLO** | **7.0** | ● | ● | ● | ● | ◐ | ◐ | ◐ | ● | ○ | ◐ |
| **Rove** | **7.0** | ● | ● | ● | ◐ | ◐ | ◐ | ◐ | ◐ | ● | ○ |
| **Shep** | **7.0** | ◐ | ● | ● | ◐ | ◐ | ● | ◐ | ◐ | ◐ | ◐ |
| **Paperclip** *(benchmark)* | **6.0** | ● | ◐ | ○ | ◐ | ◐ | ● | ◐ | ○ | ● | ◐ |

## Detailed Profiles of the Closest Peers Above Paperclip

### Tier 1 Closest Architectural and Process Peers

*Score band: `8.0–8.5 / 10`.*

#### Gas City (`gastownhall/gascity`, **8.5 / 10**) & Gas Town (`gastownhall/gastown`, **8.0 / 10**)

- **Verified state:** Gas City `9441a5423` (v1.5.3, 8,237 commits, 1,681 ★, Go, MIT); Gas Town `c781c120` (v1.2.1, 7,786 commits, 19,159 ★, Go, MIT). Gas Town's README now directs new users to run Gas Town as a pack inside Gas City (`gc init --template gastown`).
- **Why it ties for #1:** SASE explicitly credits Steve Yegge's `beads`, and Gas City is the most mature orchestrator built natively on that work model. Version 2 TOML **Formulas** compile into orchestrator-run dependency graphs that materialize every step as a durable bead, fan ready beads out across Claude Code, Codex, Gemini, OpenCode, Copilot, Grok, Kiro, and Pi (`gc sling <rig>/<provider>`), validate artifacts, and model human approvals as non-blocking bead waits. **Orders** trigger formulas on schedules or events (matching SASE `AXE`), **Packs** bundle agents/formulas/orders for reuse, and the **Gastown pack's Refinery** provides a Bors-style verified merge queue that holds stacked dependents in PR mode until the validated merge commit is reachable on the target branch.
- **Where it stops short of SASE:** Gas City uses a CLI plus a local web dashboard (`127.0.0.1:8372`) rather than a Textual TUI (Gas Town keeps a simpler 3-pane `gt feed` TUI), requires a **Dolt** SQL server at `gc init` by default (though `GC_BEADS=file` exists, and its bead storage is incompatible with SASE's Rust event-log beads), lets workers commit in their worktrees before Refinery landing, and has no `#macro` inline prompt algebra or tiered audited Markdown memory webs.

#### Kraft (`itsOmidKarami/kraft`, **8.5 / 10**) — *Lead code audit reconciled `cdx` (9.0) vs. `gem` (7.5)*

- **Verified state:** `69dc7a17ac` (v2.7, 1,870 commits, Python 3.12+ / `uv` / POSIX-only, Apache-2.0).
- **Conflict resolved by source inspection:** `cdx` ranked Kraft #1 (`9/10`), `gem` scored it `7.5/10` after reading `README.md` (claiming *"no TUI, no recurring scheduler, no remote dispatch"*), and `cld`/`grk` missed it. Auditing `pyproject.toml` and `src/kraft/` directly proved Kraft ships all three:
  - **Textual 8 TUI (`kraft console`, `src/kraft/console/` — 20 modules + `kraft.tcss`)** alongside its loopback FastAPI web UI and VS Code extension.
  - **Multi-machine remote execution (`src/kraft/remote/` — 28 modules covering `hub.py`, `placement.py`, `bundle.py`, `sandboxed.py`)**, cron intake schedules (`src/kraft/triggers.py`, filing scheduled items `paused` so a human still starts them), rate-limit retry (`rate_limit_retry.py`, `when_free.py`), and interactive **session takeover** (`src/kraft/takeover.py`, `kraft item takeover` — directly analogous to SASE Agent Hijack).
  - **Strict gated SDLC chains & branch-tip pinning:** `config/chains/default.yaml` enforces `spec → spec_approval → plan → plan_approval → chain_revision → implementation → verification → local_review → draft_merge_request → merge_request_feedback (restarting verification on base change) → final_review → merge (with merge-queue repair)`. Gates run automated `gate_reviewer` checks first, refuse agent self-approval, and `src/kraft/reviewed_head.py` pins exact `refs/heads/<branch>` tips across checkouts at final review, refusing to merge if any unreviewed commit appears. Harnesses (`src/kraft/harnesses/`) cover Claude Code, Codex, Antigravity, OpenCode, Cursor, Gemini, Amp, and Pi.
- **Where it stops short of SASE:** State lives in SQLite (`db.py`, `sqlite-vec`) rather than git-native Beads/Goal/Patch sidecars; shipped chains default every task to Claude Code unless edited and lack SASE's `#macro`/`%directive` prompt language and `@xlarge`→`@xsmall` effort ladder; workers are still instructed to commit in their worktree (Kraft sweeps leftover dirty edits and owns push/MR/merge); and there is no tiered audited Markdown memory web.

[The merge-safeguards diagram](#figure-merge-safeguards) contrasts three peers' safeguards: Kraft refuses to merge unreviewed commits, Atlas ADE rolls back failing merges, and, in pull request mode, Gas City holds dependent work.

<div id="figure-merge-safeguards">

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

_Kraft blocks unreviewed commits, Atlas ADE rolls back failed merges, and Gas City holds stacked pull requests until the verified merge reaches the target branch._

</div>

#### Atlas ADE (`The-Anthropocene/atlas-ade`, **8.0 / 10**) — *Canonical repo rename verified*

- **Verified state:** `9a9ae32` (v1.4.0, 2026-12-14, 64 squashed release commits, 27 ★, zero-dependency Python 3.11+ / `uv`, MIT). Commit `9a9ae32` confirms `The-Anthropocene/ade` (opened by `gem`) was renamed to `The-Anthropocene/atlas-ade` (opened by `cld`).
- **Why it is SASE's closest philosophical twin:** Rebuilt under a self-enforced 20,000-LOC budget (`ade budget`) after its author tore down a 400k-line private agent harness, Atlas ADE independently arrived at five of SASE's signature decisions:
  - **Host-owned commits & single runway (`ARCHITECTURE.md:300, 355-368`):** *"The driver commits."* A deterministic conductor walks `lane → build → review → test → land` in per-card git worktrees, waking an LLM only for building, reviewing, or `needs-judgement` stops. `land` holds a single locked runway, re-tests if trunk moved, rolls back red merges before pushing, and supports `push = "pr"` for protected branches.
  - **Git-plumbing records & immutable Rulings:** Durable cards, decisions, verdicts, and refusal firings append to `.ade/records.jsonl` and write via git plumbing onto an orphan `ade-records` branch without touching the working tree. Path-scoped and standing **Rulings** govern matching files just in time, carry review dates, and are retired rather than deleted — closely echoing SASE's `decisions` memory web.
  - **Non-blocking deadline questions & opposite-engine review:** `ade decide --ask` attaches a recommendation, default, deadline, and `person`/`agent` stamp so *"silence never stalls the board."* `ade cockpit` provides a terminal board across **Claude Code, Codex, OpenCode, Pi, Grok Build, and Antigravity** (5/7 SASE CLIs), with opt-in opposite-engine review (Codex reviewing Claude Code and vice versa), code-graph test selection (`graph.json`), and a SQLite shrunk-output store (`q`, analogous to SASE `ToolRuns`).
- **Where it stops short of SASE:** Deliberately refuses (`ARCHITECTURE.md:177`) to build a scheduler, notifications, cross-session messaging, card dependency DAGs, multi-model research swarms, or a prompt-macro language, and has minimal public history (5 weeks, 27 ★).

#### Ordewell (`ordewell/ordewell`, **8.0 / 10**)

- **Verified state:** `7d697b0dc` (v0.17.9, 5,080 commits, 233 ★, TypeScript, Apache-2.0).
- **Why it scores 8.0 / 10:** A read-only planner turns a goal into an editable DAG where each task selects its own runner, model, and effort across **Claude Code, Codex, OpenCode, Qwen Code, Antigravity CLI, Grok Build** (6/7 SASE CLIs) plus 8 others, driven identically from a Terminal UI, Desktop app, VS Code extension, or CLI. Crucially, `docs/adr/isolation/0013-worktree-isolation.md` places **every Git and filesystem operation inside core `WorktreeIsolation` outside runner adapters**, supports multi-repo workspace groups (ADR-0014), writes host-owned commits (`Planned-with: Ordewell` trailer) onto `ordewell/<run-id>/integration` only after an attempt-bound completion verdict (`Done means evidence`), and supports pausing on account usage limits to hand unfinished work to another agent CLI.
- **Where it stops short of SASE:** Plans and `IsolationRun` records are run-scoped JSON under `.ordewell/` rather than a durable git-native Beads/Goals/Patches backlog; there is no recurring `AXE` scheduler, remote machine fleet, inline `#macro` language, or cross-session memory web.

### Tier 2 High-Overlap Engineering Control Planes

*Score band: `7.5 / 10`.*

- **Orchestrator.inc (`OrchestratorInc/agent-orchestrator`, `7.5 / 10`, ~16k ★, 5,693 commits, Apache-2.0):** The strongest high-star active benchmark. Supports **all 7 SASE CLIs** (40+ harnesses total), isolates every worker in a git worktree and branch, runs an automated reviewer agent before human review, routes failed CI checks, review comments, and merge conflicts back to the branch-owning session, and ships `ao` CLI, scheduled automations, remote Linux SSH hosts, and native mobile approval apps. Drops below Tier 1 because its daily cockpit is a Desktop Kanban GUI without git-native Beads/Goals, host-owned commit finalizers, `#macros`, or memory webs.
- **Bernstein (`sipyourdrink-ltd/bernstein`, `7.5 / 10`, 7,011 commits, Python 3.12+, Apache-2.0):** Strongest peer for **cryptographic verification and non-code artifacts** (like research reports or datasets). Pairs a deterministic Python scheduler ("no LLM in the coordination loop"), 55 CLI adapters, `bernstein live` two-column terminal dashboard + cluster workers, worktrees, declaration quarantine, and host merges into a working branch with offline ED25519/PIV/FIDO2 signed `run-receipt.json` verification and byte-canonical `ArtifactSpec` completion receipts (`docs/operations/artifacts.md`). Docked for `.sdd/` non-bead storage, lack of `#macros`/tiered memory, and a verified limit in its separate YAML `workflow_runner.py:2256-2272` where spawning an agent node can release dependents before completion and interactive workflow gates are unavailable.
- **Software Factory (`agentrail-co/software-factory`, `7.5 / 10`, 1,772 commits, 132 ★, Apache-2.0):** Strongest **security and trust boundary** on host-owned landing. Sandboxed agents receive zero forge write tokens or model API keys; a fresh `--network=none` container verifies proposed commits against `.factory/` gate rules read from the *trusted base commit*; a human approves the exact commit SHA; and an isolated Effector opens or merges the PR. Also packs path-scoped Team Context records and YAML `fanout`/`gate`/`approval` workflows, but targets teams via Web/macOS/iOS apps with several live integrations still fixture-tested.
- **MAIster (`maister-dev/maister`, `7.5 / 10`, 3,953 commits, 11 ★, MIT):** Scores **`9.2 / 10` on pure orchestration mechanics** — highest in the survey — because its supervisor daemon owns worktrees and Git publication, its Flow `wait` nodes keep the working copy while freeing the agent process and execution slot until CI or PR events resolve (closest workflow primitive to SASE Monitors + Gates), its `consensus` nodes run multi-agent synthesis, and it supports multi-host ACP supervisors (including `agy`), Markdown memory, artifact evidence gates, and cron/webhook triggers. Held to `7.5` overall because it is a multi-tenant Next.js + Postgres web platform with no TUI, no git-native Beads, and tiny adoption.

### Tier 3 Focused Neighbors and Partial Matches

*Score band: `6.5–7.0 / 10`.*

- **YYLO (`yylo-dev/yylo`, `7.0`):** TypeScript CLI harness over `agy`, Claude Code, Codex, and Pi with compact model aliases (`:opus`, `:neon`, `:carbon`), YAML loops, lease-token worktrees + deterministic `yy merge land`, and **YYLO Ledger** — the only peer outside SASE supporting inline prompt hydration (`##ID` / `##slug`) from a git-native store of tasks, wikis, workflows, and artifacts. Lacks a daemon scheduler, remote `%dispatch`, and rich human gate algebra.
- **Rove (`Sma1lboy/rove`, `7.0`):** Bun/TypeScript TUI-first ADE (`rove`) synchronized across Browser, Desktop, Phone, and chat apps, covering 6/7 SASE CLIs (`agy`, Claude, Codex, OpenCode, Grok, Qwen), worktrees, **quota-limit cross-engine branch handoff**, cron/CI/review **Routines**, SSH remote machines in one sidebar, `rove api land`, and TOML **Mods**. Uses interactive multi-turn sessions without git-native Beads, single-turn host commit finalizers, or audited memory webs.
- **Shep (`shep-ai/shep`, `7.0`):** Polished full-screen `shep tui` (`@mariozechner/pi-tui`) + Web UI with per-feature worktrees, `--parent` dependency holds, `--no-fast` YAML PRD/research/plan approval gates, and 3-retry CI failure repair; narrower provider overlap (Claude, Codex, Kimi, Copilot, Cursor, Gemini, Cline — missing 5/7 SASE CLIs) and delegates commit/push/PR execution to an agent node (`merge.node.ts`).
- **Orca (`stablyai/orca`, `7.0`, web-verified at `orca.dev` due to ~5.6 GB repo size):** Massive adoption (~198.4k ★) as a personal desktop multi-agent workbench with aligned multi-repo worktrees, an Agents activity feed, Claude usage tracking, and an orchestration layer (Runs, dependent Tasks, decision gates) across Claude, Codex, Antigravity, Grok, Muse, OpenCode, Copilot, Cursor, and Pi; desktop GUI surface, full-autonomy launch flags by default, and no durable git-native Patch/Bead ledger.
- **AWS CLI Agent Orchestrator (`awslabs/cli-agent-orchestrator`, `7.0`):** Local Python server + Rust `cao-tui` over 6/7 SASE CLIs (`antigravity_cli`, `qwen_cli`, `grok_cli`, `codex`, `opencode`, `claude_code`), Python workflow scripts with Adjudicated PR-review panels, 5-scope self-learning memory, plan-approval gate, and `cao schedule`; defaults to shared-tree tmux supervisor sessions without worktrees or host-owned Git.
- **Overstory (`jayminwest/overstory`, `7.0`, archived May 2026):** Combined `ov dashboard` TUI, 11 CLIs, worktrees, Beads/Seeds tracking, Canopy prompt templates, Mulch memory, 3-tier watchdogs, and a FIFO merge queue before archiving in favor of headless web/K8s runner `warren` (`6.0`, handed to a fork Nov 2026).
- **6.5 / 10 band:** **NEEDLE** (Rust deterministic state machine over atomic `bead-rs` claims, single-turn exit routing, 9-step Strand Escalation, `ContextManifest`, deliberately no worktrees); **AI DevKit** (all 7 SASE CLIs, `agent console` TUI, Telegram/Slack daemon, SQLite memory, SDLC skills, tmux injection without worktrees/finalizers); **Archon** (24.2k ★ YAML DAG workflow engine with `@alias` model tiers and non-blocking approval continuation host over a web UI); **Maestro** (desktop Auto-Run spawning a fresh isolated session per checklist task); **Contrabass** (Bubble Tea TUI over Symphony `WORKFLOW.md` with phased `plan → exec → verify` Teams); and **Crewplane** (Python CLI running versioned Markdown DAG fan-out/review workflows with on-disk receipts).

## What Remains Uniquely SASE and Peer Ideas Worth Borrowing

### The Unmatched Five-Part SASE Bundle

| SASE Capability | Closest External Analog | Remaining Gap in Every Peer |
|---|---|---|
| **Inline `#macro` & `%directive` prompt algebra + `@xlarge`..`@xsmall` effort ladder** | YYLO `##slug` Ledger hydration & `:model` shortcuts; Archon `@alias` tiers; Gas City Formulas | No peer composes execution directives (`%model`, `%wait`, `%auto`, `%dispatch`, `+project`) directly inside ad-hoc prompts alongside multi-provider effort descent (`decisions:size-alias-effort-ladder`). |
| **Single-turn `/sase_final` multi-repo host commits + prepared monitor completion** | Atlas ADE driver-commits; Ordewell `WorktreeIsolation`; Kraft `reviewed_head.py`; Software Factory Effector | None accepts a turn-end declaration covering primary, linked, sidecar, and opened external repos, adjudicates typed deferrals, or seals a `sase final prepare` check to land on green with zero extra LLM turn. |
| **Four-tier git-native records (`Goal → Plan → Bead → Patch/Stitch`) + Mentors** | Gas City Formulas over Beads; Kraft work-item chains | None separates human-settled `Goal` event ledgers (`decisions:goal-ledger`), plan/epic/phase beads, and local pre-PR `Patch`/`Stitch` review records with diff-matched Mentor reviewers. |
| **Per-invocation memory bundles + rosters on demand + audited memory/repo/artifact reads** | Atlas ADE path Rulings; NEEDLE `ContextManifest`; Bernstein `ArtifactSpec` receipts | No peer separates always-inlined Core memory from on-demand Reference/Web strands (`decisions`, `glossary`) while auditing every `memory read`, `repo open`, and `artifact read`. |
| **Solo-dev Textual TUI + required Rust `sase-core` + `AXE` + Tailscale `%dispatch`** | Kraft `kraft console` + `remote/`; Rove TUI + Routines + SSH | Peers with strong TUIs lack git-native work ledgers and host commit finalizers; peers with bead graphs or strict effectors default to web/Postgres or omit the background scheduler. |

### High-Signal Mechanisms Worth Studying from Top Peers

1. **Exact-SHA approval pinning & trusted-base offline gates (`Kraft` `reviewed_head.py`, `Software Factory`):** Pin every repository's branch tip at final gate approval so any post-approval mutation invalidates merge eligibility, and read verification policy from the trusted base commit inside `--network=none` sandboxes so an agent cannot weaken its own checks.
2. **Merge-commit reachability holds for stacked PRs (`Gas City` Gastown Refinery) & shareable `Packs`:** In PR mode, hold downstream dependent beads until the upstream validated head is both merged and reachable on the target branch; package macros, mentors, and `AXE` routines as versioned installable packs.
3. **Deadline-and-default non-blocking questions, opposite-engine review & refusal budgets (`Atlas ADE`):** Attach a recommended default and expiry to low-risk questions so unattended boards keep moving; pair builders with an opposite-vendor reviewer by default; track guardrail refusal codes (`ade budget --refusals`) to retire checks that never fire or always get overridden.
4. **Quota-limit cross-provider branch carry-over (`Ordewell`, `Rove`):** Automatically hand an in-flight workspace/branch to the next provider on SASE's size-alias fallback ladder when a subscription window saturates mid-task.
5. **Byte-canonical non-code deliverable contracts (`Bernstein` `ArtifactSpec`) & subtree watchdogs (`Paperclip`):** Combine SASE's audited `sase artifact` consumption lineage with optional deterministic schema/hash criteria for report/dataset tasks, and consider an opt-in epic-level subtree watchdog when all phase beads come to rest without settling the parent epic.

## Hands-On Shortlist Test Protocol

Because static code and doc audits measure architectural capability rather than day-two ergonomics, validate any candidate you consider adopting or borrowing from (`Gas City`, `Kraft`, `Atlas ADE`, `Ordewell`, and `Paperclip` with `enableIsolatedWorkspaces=true`) against `cdx`'s four-fault two-repository drill:

1. **Concurrent same-path edits:** Dispatch two different agent CLIs to modify the same file path in parallel across a two-repo project; verify both changes stay isolated and reviewable.
2. **Artifact-gated dependency:** Make task B depend on a Markdown report produced by task A; verify B waits for actual completion (not merely spawn) and preserves durable provenance back to A's snapshot.
3. **Out-of-turn verification & coordinator restart:** Fail the first verification run and restart the coordinator process mid-wait; verify the system recovers and routes the failure without holding a live LLM session open.
4. **Uncommitted second-repo edit & post-approval drift:** Leave an uncommitted edit in the second repository and push a commit after human approval; verify whether the host catches the dirty second repo and invalidates the stale approval before landing.

## Provenance and Evidence Limits

**Date:** 2026-12-20 · **Baseline:** SASE `31a0164cc4` vs. Paperclip `64d60c1784` / `1da59af4f3` · **Consolidated from:** 4 independent swarm reports (`cdx`, `cld`, `grk`, `gem`) + lead source verification across 32 tools and repositories

- **Swarm researcher reports** (consolidated in this directory):
  - [`sase_vs_paperclip_and_peer_orchestrators__cdx.md`](sase_vs_paperclip_and_peer_orchestrators__cdx.md) (`file:explicit:4d9d7de548527b2c41f392da`) — 13-project workflow-transfer rubric, Paperclip `execution-workspace-policy.test.ts` audit, Kraft `reviewed_head.py`, Bernstein `workflow_runner.py` spawn behavior, Shep, and the 4-step evaluation drill.
  - [`sase_vs_paperclip_and_peer_orchestrators__cld.md`](sase_vs_paperclip_and_peer_orchestrators__cld.md) (`file:explicit:157f7b46bfd1e107d4753eef`) — 25-project Mechanics × Design-Centre matrix, Paperclip commit `20289787cb` (`propose_pull_request`), Atlas ADE, YYLO, Ordewell, AWS CAO, Archon, MAIster, House Party Protocol, and prior Dec 17 migration report synthesis.
  - [`sase_vs_paperclip_and_peer_orchestrators__grk.md`](sase_vs_paperclip_and_peer_orchestrators__grk.md) (`file:explicit:68f0964b2add8abae9724f42`) — 8-axis control-plane rubric, Paperclip `IsolatedWorkspacesRouteGate.tsx` & usage-window vs. dollar-budget analysis, Gas Town, Orchestrator.inc v0.16.2, Orca (`orca.dev`), Multica license audit.
  - [`sase_vs_paperclip_and_peer_orchestrators__gem.md`](sase_vs_paperclip_and_peer_orchestrators__gem.md) (`file:explicit:94f3482dc872ea7a315f3a5a`) — 26-project 10-dimension rubric grounded in SASE decisions, Paperclip `paperclip-runner` & `TASK-WATCHDOG.md`, Software Factory, Rove, Overstory/Warren, NEEDLE, Contrabass, Crewplane, Agent of Empires, Agent Deck.
- **Prior SASE research consulted via audited read:** `research:202612/sase_to_paperclip_migration/sase_to_paperclip_migration.md` (2026-12-17 usage telemetry and Paperclip `Pipelines`/`Cases` removal verification).
- **Lead direct repository verification (`sase repo open`, 2026-12-20):** `paperclipai/paperclip` (`64d60c1784`: `doc/worktrees.md`, `packages/shared/src/feature-catalog.ts`, `doc/TASK-WATCHDOG.md`, `git show 20289787cb`), `itsOmidKarami/kraft` (`69dc7a17ac`: `pyproject.toml`, `config/chains/default.yaml`, `src/kraft/console/`, `src/kraft/remote/`, `src/kraft/triggers.py`, `src/kraft/takeover.py`, `src/kraft/reviewed_head.py`), `The-Anthropocene/atlas-ade` (`9a9ae32`: `README.md`, `pyproject.toml`, `ARCHITECTURE.md`), `gastownhall/gascity` (`9441a5423`), `ordewell/ordewell` (`7d697b0dc`: `README.md`, `docs/adr/isolation/0013-worktree-isolation.md`, `docs/planners-and-runners.md`), `shep-ai/shep` (`5b2be0b5`: `README.md`, `docs/tui/README.md`), `sipyourdrink-ltd/bernstein` (`762d6ebb1`: `README.md`, `docs/operations/artifacts.md`), and `Sma1lboy/rove` (`1ee42b0cc`: `README.md`).
- **Audited SASE memory reads:** `sase_artifacts.md`, `roster:decisions`, `decisions:host-owned-completion`, `decisions:single-turn-agents`, `decisions:gates-never-block`, `decisions:handoffs-end-through-host-completion`, `decisions:adapters-normalize-harnesses`, `decisions:below-floor-strands-escalate`, `decisions:goal-ledger`, `decisions:receipts-prove-before-they-skip`, `decisions:size-alias-effort-ladder`.
- **Figure verification:** Mermaid diagram rendered with `@mermaid-js/mermaid-cli@12.0.0` (`mmdc 12.0.0`) using SASE's PDF-mirroring strict neutral configuration (`725.9 × 628 px`, PDF fit scale `89.9% ≥ 75%`) and visually inspected for legibility, line breaks, and source fidelity.
- **Evidence limits:** `stablyai/orca` (~5.6 GB Git pack), `RunMaestro/Maestro`, `Conductor` (closed-source, acquired by Meta 2026-11-04), `Claude Code` native multi-agent features, and `Paseo` / `T3 Code` were evaluated from first-party documentation and December 2026 web metadata rather than local checkouts. All similarity scores reflect architectural and workflow inspection rather than timed live execution benchmarks, and carry approximately `±0.5` points of rubric sensitivity across adjacent ranks.
