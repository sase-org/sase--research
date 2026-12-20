# SASE vs. Paperclip and the 2026 Coding-Agent Orchestrator Landscape

**Date:** 2026-12-20  
**Scope:** Independent architectural comparison between **SASE** (Structured Agentic Software Engineering) and **Paperclip** (`paperclipai/paperclip`), plus a scored survey of the closest open-source tools and GitHub projects in the late-2026 coding-agent orchestration ecosystem.

---

## Executive Summary

### 1. How similar is SASE to Paperclip? — **6.0 / 10**

Paperclip (`paperclipai/paperclip`, ~123k GitHub stars, 10,444 commits, MIT) and SASE solve overlapping *control-plane* problems, but they are built around fundamentally different *product philosophies and operating models*:

- **Control-plane & infrastructure convergence (~7.5 / 10):** By December 2026 (7,500+ merged PRs), Paperclip has evolved well beyond an early org-chart demo. Like SASE, it wraps existing authenticated coding-agent CLIs via adapters (including Claude Code, Codex, OpenCode, Gemini CLI, Grok Build, and Google Antigravity), runs a native Rust execution runner (`paperclip-runner`), supports isolated git worktrees (`paperclipai worktree`), tracks goals and tasks with atomic checkout and blockers, enforces revisioned plan approvals and review gates, schedules recurring routines, monitors stopped task subtrees with verification watchdogs, and tracks verified artifacts (`register_deliverable`).
- **Product philosophy, domain & UX divergence (~3.0 / 10):** Paperclip is a **web-first "Corporate OS" for autonomous AI companies** (*"If OpenClaw is an employee, Paperclip is the company. Manage business goals, not pull requests."*). It centers on Node.js + PostgreSQL + React web UIs, multi-tenant organizations, org charts (CEO/CTO/engineering/marketing), hiring/pausing/terminating employee lifecycles, dollar/cent token salary budgets, SaaS connectors (Notion, Slack, Railway, Gmail), Agent Chat, and general business work beyond code. SASE is a **terminal/TUI/git-native software-engineering workbench for one developer supervising a team of coding agents** — built around Python + required Rust `sase-core`, ephemeral numbered clones, git-native Beads/Goals/Patches/Stitches, single-turn host-owned commit finalizers (`sase final submit`), non-blocking gate algebra, `ToolRun` verdict receipts, automated diff-matched Mentor reviews, parameterized `#macro`/`%directive` workflows, and tiered audited Markdown memory.

### 2. Are there GitHub projects even more similar to SASE than Paperclip? — **Yes (14 projects score 6.5–8.5 / 10)**

Across 24 ranked project families (26 project repos total: 24 project repos plus 1 curated landscape index `andyrewlee/awesome-agent-orchestrators` inspected directly via local checkouts, and 2 additional projects via current web/documentation sources), **14 projects score strictly higher than Paperclip's 6.0 / 10** because they target software engineering directly, adopt git-native work units or host-owned landing gates, and/or embrace terminal/CLI-first developer workflows:

| Distinction | Top Match | Repo | Score | Why It Leads |
|---|---|---|---:|---|
| **Closest overall & strongest Beads cousin** | **Gas City** *(+ Gas Town)* | `gastownhall/gascity` *(+ `gastownhall/gastown`)* | **8.5 / 10** *(8.0)* | Shares SASE's exact **Beads** lineage (`gastownhall/beads`), multi-CLI coding agents, multi-project Rigs, graph workflow **Formulas**, scheduled **Orders** (AXE equivalent), convergence/review gates, composable Packs, and CLI-first software-factory design. |
| **Closest philosophical & architectural twin** *(early/niche)* | **Atlas ADE** | `The-Anthropocene/ade` | **8.0 / 10** | Python/`uv` CLI + `ade cockpit` TUI, 5/7 of SASE's exact CLIs (incl. `agy` & Grok), deterministic host-owned `lane→build→review→test→land` loop, non-blocking questions, append-only git-branch records, immutable Rulings (like SASE `decisions`), opposite-engine review — intentionally omits a background scheduler/daemon. |
| **Closest large, mainstream active project** *(~16k ★)* | **Orchestrator.inc** *(ex-Composio)* | `OrchestratorInc/agent-orchestrator` | **7.5 / 10** | Supports **all 7** SASE CLIs (40+ total), worktree-per-task, automated PR reviewer agent, automatic CI-failure & PR-comment feedback loops, remote Linux SSH hosts, mobile approvals, `ao` CLI + Desktop Kanban. |
| **Closest on host-owned landing & verification gates** | **Software Factory** & **Kraft** | `agentrail-co/software-factory` · `itsOmidKarami/kraft` | **7.5 / 10** each | Agents never hold forge write credentials or clear their own gates; host runs offline/independent verification and owns PR/merge landing; declarative YAML chains/workflows (`fanout`, `gate`, `approval`, `effect`). |
| **Closest full-lifecycle Flow + multi-host control plane** | **MAIster** | `maister-dev/maister` | **7.5 / 10** | Host-owned worktrees & Git publication, multi-host supervisors, ACP harnesses (incl. `agy`), version-pinned Flow packages with gates/consensus/rework, persistent Markdown memory, typed artifact evidence, cron/webhook triggers. |
| **Closest historical TUI + Beads + Memory + Prompt twin** | **Overstory** *(archived)* | `jayminwest/overstory` *(→ `jayminwest/warren`)* | **7.5 / 10** *(6.5)* | 11 CLI adapters, Beads/Seeds tracker, Canopy prompt templates, Mulch memory, 3-tier watchdog, FIFO merge queue, `ov dashboard` TUI — archived May 2026. |
| **Closest terminal-native / Git-ledger ADEs** | **YYLO** & **Rove** | `yylo-dev/yylo` · `Sma1lboy/rove` | **7.0 / 10** each | YYLO pairs Git-native Ledger (`##slug` prompt hydration), model shortcuts, receipt-backed loops, and lease-token Git landing (`agy`/Claude/Codex/Pi); Rove delivers a TUI-first multi-surface ADE with 20+ CLIs, quota-limit cross-engine handoff, scheduled/CI Routines, SSH remotes, and Mods. |

### 3. Why no project scores 9 or 10 / 10

No other public repository combines all of SASE's pillars into a single solo-developer, TUI-first control plane. Tools that nail TUI ergonomics (`agent-of-empires`, `agent-deck`, `rove`, `claude-squad`) omit structured work-unit ledgers, host-owned commit finalizers, and verification receipts. Tools that nail corporate governance and multi-harness orchestration (`paperclip`, `rudder`, `multica`) optimize for web/Postgres org-chart business operations rather than git/PR engineering loops. Tools that nail deterministic host-owned landing and verification gates (`gascity`, `ade`, `software-factory`, `kraft`, `maister`, `needle`) either drop the TUI, drop the background scheduler, or lack SASE's parameterized `#macro`/`%directive` DSL, size-alias effort ladder, and tiered audited Markdown memory webs.

---

## Methodology & 10-Dimension Similarity Rubric

### Sources & Verification

To avoid relying on outdated early-2026 blog summaries, **25 external GitHub repositories** (24 project repos including `paperclipai/paperclip`, plus `andyrewlee/awesome-agent-orchestrators` as a landscape index) were cloned and audited directly via `sase repo open` on **2026-12-20** (checking READMEs, architecture docs, licenses, package layouts, commit counts, and last-commit dates). Two additional high-profile projects (`multica-ai/multica` and `RunMaestro/Maestro`) were evaluated via current product documentation and web search to stay within local disk headroom. GitHub star counts are approximate web-indexed snapshots as of late 2026 and are noted alongside verified local git commit counts so high-overlap niche projects are clearly distinguished from large mainstream ecosystems.

### Scoring Scale (1–10)

Every project is scored across **10 equal-weight architectural dimensions (1.0 point each, summed to 10.0 and rounded to the nearest 0.5)** derived directly from SASE's core architecture and governing decision records (`decisions` memory web):

| # | Dimension | What a Full 1.0 / 1.0 SASE Match Looks Like |
|---:|---|---|
| **D1** | **BYOA Multi-CLI Harness & Routing** | Wraps multiple authenticated vendor coding CLIs (Claude Code, Codex, Antigravity, Qwen, OpenCode, Muse, Grok) behind normalized adapters (`adapters-normalize-harnesses`), with capability size aliases (`size-alias-effort-ladder`), fallbacks, and multi-model fanout. |
| **D2** | **Isolated Workspaces & Multi-Repo** | Ephemeral per-agent clones/worktrees plus structured multi-repo, linked/sidecar, and audited external-repo management (`sase repo open`). |
| **D3** | **Developer-First TUI / CLI Ergonomics** | Keyboard-driven TUI (`sase tui`) + CLI-first workflow (+ optional editor/Telegram/mobile companions) built for **one developer supervising coding agents**, not a multi-tenant web SaaS or virtual-company dashboard. |
| **D4** | **Structured Git-Native Work Units** | Distinct durable abstractions for **Goals** (`goal-ledger`, human-only settlement), **Plans**, git-backed **Beads** (dependencies/epics/phases/task types), and PR-centric **Patches & Stitches**. |
| **D5** | **Single-Turn Host-Owned Execution & Landing** | Single-turn agent contract (`single-turn-agents`); host owns commits, proposals, and PR landing via declarative finalizers (`host-owned-completion`, `handoffs-end-through-host-completion`) — agents never raw-commit. |
| **D6** | **Non-Blocking Gates & Autonomy Policies** | Structured human checkpoints (plans, questions, sudo, launch approvals) that never leave an agent process hung waiting (`gates-never-block`), paired with autonomy profiles and capability escalation floors (`below-floor-strands-escalate`). |
| **D7** | **Verification Receipts & Automated Code Review** | Recorded `ToolRuns`, failure-signature triage (`triage-annotates-does-not-change-exit-codes`), verdict receipts proving completion (`receipts-prove-before-they-skip`), and automated specialist review agents (**Mentors**). |
| **D8** | **Reusable Prompts, Macros & Workflows** | Parameterized prompt macros (`#macros`, `%directives`), declarative multi-step workflows, and multi-agent fanout/clan/swarm composition. |
| **D9** | **Background Scheduler, Monitors & Remote Fleet** | Always-on service host + recurring routines/jobs (`AXE` scheduler), async long-command **Monitors** with prepared host completion, and remote machine dispatch over private tailnet (`%dispatch`). |
| **D10** | **Tiered Audited Memory & Durable Artifacts** | Git-tracked Core/Reference/Web Markdown memory (including immutable ADR `decisions` & `glossary` webs) compiled into per-invocation instruction bundles with audited `sase memory read`, plus durable indexed **Artifacts**. |

---

## Deep Dive: SASE vs. Paperclip (`paperclipai/paperclip`) — **6.0 / 10**

### Late-2026 Reality Check on Paperclip

Early 2026 coverage often described Paperclip as a lightweight Node.js org-chart wrapper around Claude Code and OpenClaw. Inspecting the actual `paperclipai/paperclip` codebase in December 2026 (**10,444 commits**, **7,500+ merged PRs**, **~123k stars**, MIT) shows a much deeper control plane than its meme-friendly tagline suggests:

- **Native Rust runner (`packages/paperclip-runner`)** alongside a Node.js/TypeScript server, React web UI, and embedded PostgreSQL.
- **12+ built-in agent adapters** (`packages/adapters/`): `claude-local`, `codex-local`, `cursor-local`, `cursor-cloud`, `gemini-local`, `opencode-local`, `pi-local`, `grok-local`, `kimi-local`, `hermes`, `hermes-gateway`, `openclaw-gateway`, plus GitHub Copilot, Google Antigravity, HTTP/process adapters, and external adapter plugins.
- **Worktree & cloud sandbox support:** `paperclipai worktree init/repair/reseed` for isolated git worktree instances (`doc/worktrees.md`), plus sandbox provider plugins for E2B, Cloudflare, Daytona, Modal, Novita, boxd, exe.dev, and Kubernetes, and a Tailscale HTTPS broker (`packages/tailscale-https-broker`).
- **Sophisticated execution & verification machinery:** DB-backed heartbeat wakeup queues with tiered person/work/recovery dispatch fairness (`doc/heartbeat-internals.md`), explicit agent lifecycle state machines (`pending_approval → preparing → verifying → ready → pausing/paused → terminating → terminated`, `doc/AGENT-LIFECYCLE.md`), **Deep Planning** with revisioned plans and plan approvals, **Task Watchdogs** (`doc/TASK-WATCHDOG.md`) that wake a verification-shaped agent whenever a watched issue subtree comes to rest with no live path, **Issue Monitors** (`doc/idle-issue-monitors.md`), **Scheduled Routines** (cron/webhook/API), **Decision Models** (`doc/decision-models.md`), **Artifacts & Work Products** (`doc/AGENT-ARTIFACTS.md`, with SHA-256 verified `register_deliverable`), **MCP Tool Gateway** (`Allowed / Ask first / Off` per action), and **Skill Studio** with saved test inputs, evals, and version restore.

### Dimension-by-Dimension Comparison: SASE vs. Paperclip

| Dimension | SASE | Paperclip (Dec 2026) | Score |
|---|---|---|---:|
| **D1. BYOA Multi-CLI & Routing** | 7 coding CLIs (Claude, Codex, Antigravity, Qwen, OpenCode, Muse, Grok) behind normalized adapters; capability size aliases (`@xlarge`→`@small` effort ladder); multi-model fanout (`%model`). | 12+ adapters incl. Claude, Codex, OpenCode, Gemini, Grok, Antigravity, Cursor, Pi, Hermes, OpenClaw + plugin adapters + native Rust runner. Models/harnesses are bound to persistent org-chart employees rather than ephemeral size-alias ladders or inline fanout. | **0.85** |
| **D2. Isolated Workspaces & Multi-Repo** | Ephemeral numbered clones (`sase_<N>`) per agent; audited `sase repo open` for linked, sidecar, cross-project, and external GitHub repos. | Project repos + isolated git worktrees (`paperclipai worktree`) + cloud sandboxes (E2B, Modal, Daytona, K8s). Oriented around multi-company projects rather than audited sidecar/external-repo checkouts. | **0.70** |
| **D3. Developer-First TUI/CLI & Mental Model** | **Solo developer + coding-agent team.** Keyboard-driven Textual TUI (`sase tui`) + CLI + Neovim + Telegram. Code/git/PR-native. | **Virtual AI company OS.** React Web UI + mobile web + Postgres (no TUI). Explicitly *"Manage business goals, not pull requests"* — org charts, CEO/marketers/support, employee hiring, dollar budgets, SaaS connectors, Agent Chat, Databases & Records. | **0.20** |
| **D4. Structured Work Units** | Git-native separation: human-owned **Goal** event ledger (`⌖`), **Plans**, **Beads** (epics/phases/task-types), **Patches & Stitches** (local PR review records). | Postgres-backed **Goals** (company→project→task ancestry), **Issues** (atomic checkout, execution locks, blockers, comments, documents), **Deep Planning**. No git-native Beads and deliberately no Patch/PR-first review record model. | **0.65** |
| **D5. Single-Turn Host-Owned Execution & Landing** | Strict single-turn contract; host owns commits/proposals/PRs via `sase final submit` + `sase final prepare` — agents never raw-commit. | Heartbeat wakes are discrete bounded runs with session resumption and `register_deliverable`, but agents are persistent employees with ongoing chats/sessions and Paperclip lacks host-owned VCS commit finalizers. | **0.45** |
| **D6. Human Gates & Approvals** | Non-blocking gate algebra (`/sase_plan`, `/sase_questions`, `/sase_sudo`, `/sase_gate`), autonomy profiles, and below-floor escalation before humans see work. | First-class review/approval stages, hire approvals, plan approvals, tool-gateway `Allowed/Ask first/Off` gates, manual/budget/company pause holds, responsible-user attribution. | **0.85** |
| **D7. Verification Receipts & Code Review** | `ToolRun` control plane + failure-signature triage + verdict receipts (`receipts-prove-before-they-skip`) + diff-matched **Mentor** review profiles. | **Task Watchdogs** (verify stopped subtrees against evidence with route-enforced scope limits), Enforced Outcomes, review stages, Skill Studio evals. Not specialized around software-engineering `ToolRun` triage or diff-glob Mentor code reviewers. | **0.60** |
| **D8. Prompts, Macros & Workflows** | Parameterized `#macros` (`xprompts`), `%directives`, YAML/PDL-inspired multi-step workflows, clan/tribe waves, multi-agent fanout prompts. | Explicitly *"Not a prompt manager"* / *"Not just a workflow builder."* Ships Skill Studio (runtime skill injection) and portable team templates (`companies.sh`), but no inline macro language or declarative multi-step workflow DSL. | **0.40** |
| **D9. Scheduler, Monitors & Remote** | Always-on `sase service` host + `AXE` scheduler routines/jobs, long-command **Monitors** with prepared host completion, Tailscale `%dispatch` multi-machine fleet. | First-class **Scheduled Routines** (cron/webhook/API), deadline-driven **Issue Monitors**, heartbeat queue recovery, cloud sandboxes + Tailscale HTTPS broker + SSH targets. | **0.75** |
| **D10. Tiered Memory & Artifacts** | Git-tracked Core/Reference/Web Markdown memory (immutable `decisions`, `glossary`) rendered per invocation with audited `sase memory read`; durable indexed **Artifacts**. | Strong **Artifacts & Work Products** (SHA-256 verified uploads, previews, passage-level document comments, revision history) + `AGENTS.md` instruction working copies. **Memory/Knowledge** remains experimental via external connectors (Mem0, Zep, Supermemory, Cognee, LLM Wiki). | **0.60** |
| **Total** | | | **6.05 → 6.0 / 10** |

### Bottom Line on SASE vs. Paperclip

If you look strictly at **hard systems engineering problems under the hood** — adapting heterogeneous CLI harnesses, preventing concurrent claims on a work item, recovering orphaned runs, scheduling recurring routines, monitoring stopped work, enforcing approval gates, and verifying deliverables — Paperclip and SASE have independently converged on remarkably similar machinery (~7.5/10 overlap).

If you look at **what the product actually is to a daily user**, they point in opposite directions (~3.0/10 overlap):

1. **Company OS vs. Engineering Workbench:** Paperclip models *organizations* (multiple companies, org charts, hiring, monthly dollar budgets, personal vs. shared SaaS accounts, Notion/Slack/Email/Voice, Databases & Records). SASE models *software engineering* (ephemeral repo clones, `sase repo` audit boundaries, Beads, Patches, Stitches, diff-regex Mentors, `just check` ToolRuns, verdict receipts).
2. **Postgres Web App vs. Git-Native TUI:** Paperclip puts state in PostgreSQL behind a browser UI (even needing isolated DB seeding/cloning per worktree in `doc/worktrees.md`). SASE puts state in git-native Markdown/JSONL/sidecar stores behind a keyboard-driven Textual TUI + Rust core.
3. **Persistent AI Employees vs. Ephemeral Single-Turn Workers:** Paperclip gives agents long-lived personas, titles, managers, chat threads, and salaries. SASE deliberately makes turns ephemeral and mechanical (`single-turn-agents`), strips commit authority from agents (`host-owned-completion`), and composes work dynamically via `#macros`, `%directives`, size aliases, and multi-model swarms.

*(Direct Paperclip fork note: **`Undertone0809/rudder`** explicitly began as a fork of Paperclip and shares the same 6.0/10 tier, shifting emphasis from org-chart administration toward a compounding `Goal → Plan → Run → Review → Feedback → Learning` loop with a Rust/Electron desktop client.)*

---

## Master Similarity Scorecard: Paperclip & Similar GitHub Projects

Projects are ordered by **similarity to SASE (1–10)**, with **Paperclip highlighted as the 6.0 / 10 benchmark**. Projects above the line are **more similar to SASE than Paperclip**.

| Rank | Project | GitHub Repo | Score | Scale & Status (Dec 2026) | Archetype | Primary Overlap / Primary Gap vs. SASE |
|---:|---|---|---:|---|---|---|
| 1 | **Gas City** *(+ Gas Town)* | `gastownhall/gascity` *(+ `gastownhall/gastown`)* | **8.5 / 10** *(GT: 8.0)* | ~113 ★ (`gastown` ~19k, `beads` ~30k) · 8,237 commits · Active · MIT | Beads-native software factory | **Overlap:** Direct Beads ancestor, multi-CLI agents, Rigs, Formulas (DAG workflows), Orders (scheduler), convergence gates, Packs, CLI-first. **Gap:** Web dashboard (no Textual TUI), Dolt dependency, no `#macro` DSL or tiered audited Markdown memory. |
| 2 | **Atlas ADE** | `The-Anthropocene/ade` | **8.0 / 10** | Niche/early · 64 public commits (post-400k-LOC rebuild) · Active · MIT | Host-owned gated SDLC kit | **Overlap:** Python/`uv` CLI + `ade cockpit` TUI, 5/7 exact SASE CLIs (incl. `agy`/Grok), deterministic host-owned build→review→test→land, non-blocking questions, git-branch records, immutable Rulings, opposite-engine review. **Gap:** Deliberately omits scheduler/daemon/notifications/macros; tiny community footprint. |
| 3 | **Software Factory** | `agentrail-co/software-factory` | **7.5 / 10** | ~100 ★ · 1,772 commits · Active (pre-1.0 v0.3) · Apache-2.0 | Zero-credential gated factory | **Overlap:** Rule-of-Two host-owned landing (zero write creds in sandbox, offline `--network=none` base-commit gates, exact-SHA human approval, isolated Effector), YAML `fanout`/`gate`/`approval` workflows, path-scoped context records. **Gap:** Web/macOS/iOS UI (no TUI), no Beads/Goals/Patches, some live integrations still fixture-tested. |
| 4 | **Orchestrator.inc** *(ex-Composio)* | `OrchestratorInc/agent-orchestrator` | **7.5 / 10** | ~16k ★ · 5,693 commits · Active daily · Apache-2.0 | Full-lifecycle multi-CLI ADE | **Overlap:** **All 7** SASE CLIs (40+ total), worktree-per-task, automated PR reviewer, CI/review feedback loops, remote SSH Linux hosts, mobile approvals, `ao` CLI. **Gap:** Desktop Kanban GUI (no TUI), no Beads/Goals ledger, no host-owned commit finalizers or `#macros`. |
| 5 | **MAIster** | `maister-dev/maister` | **7.5 / 10** | ~11 ★ · 3,953 commits · Active daily · MIT | Multi-host Flow control plane | **Overlap:** Host-owned worktrees & Git publication, multi-host supervisors, ACP harnesses (incl. `agy`), version-pinned Flow packages with gates/consensus/rework, persistent Markdown memory, typed artifact evidence, cron/webhook triggers. **Gap:** Next.js + Postgres web app (no TUI), ACP-only, tiny star count. |
| 6 | **Kraft** | `itsOmidKarami/kraft` | **7.5 / 10** | Niche/early · 1,870 commits · Active daily · Apache-2.0 | Spec-to-MR YAML chain runner | **Overlap:** Python/`uv`/POSIX, multi-CLI (incl. `agy`), non-skippable YAML chains (`spec→plan→build→verify→MR`), non-bypassable human gates (refuses agent self-approval), independent verifier & reviewer nodes. **Gap:** Web UI (no TUI), no Beads/Goals, no recurring scheduler or tiered memory. |
| 7 | **Overstory** *(→ Warren)* | `jayminwest/overstory` *(→ `jayminwest/warren`)* | **7.5 / 10** *(W: 6.5)* | ~1.3k ★ · 1,712 commits · **Archived May 2026** · MIT | CLI/TUI multi-agent swarm | **Overlap:** 11 CLI adapters, Beads/Seeds tracker, Canopy prompt templates, Mulch memory, 3-tier watchdog, FIFO merge queue, `ov dashboard` TUI, `ov doctor`. **Gap:** Archived (author moved to web/K8s runner Warren, also handed to a fork in Nov 2026); light on human approval gates. |
| 8 | **YYLO** | `yylo-dev/yylo` | **7.0 / 10** | ~69 ★ · 2,574 commits · Active daily · MIT | Git-ledger CLI harness & loops | **Overlap:** Pi/`agy`/Claude/Codex BYO sub, model shortcuts (`:opus`/`:neon`/`:sol`), Git-native Ledger (`##slug` prompt hydration for tasks/wikis/artifacts), receipt-backed YAML loops, lease-token worktrees & deterministic Git merge landing. **Gap:** No always-on AXE scheduler, remote `%dispatch`, or gate algebra. |
| 9 | **Rove** | `Sma1lboy/rove` | **7.0 / 10** | ~202 ★ · 5,974 commits · Active daily · MIT | TUI-first multi-surface ADE | **Overlap:** TUI-first (`rove`) + Web/Desktop/Mobile, 20+ CLIs + quota-limit cross-engine handoff, worktrees, Kanban mod, scheduled/CI Routines, SSH remote machines, extensible Mods. **Gap:** Interactive sessions rather than single-turn host-owned finalizers; no Beads/Goals/receipts/tiered memory. |
| 10 | **NEEDLE** | `jedarden/NEEDLE` | **6.5 / 10** | ~33 ★ · 3,700 commits · Active daily · MIT | Deterministic bead state machine | **Overlap:** Pure Rust CLI, `bead-rs` atomic queue, single-turn headless CLI dispatch, explicit outcome state machine, shipped-work & `git archive` validation gates, 9-step Strand Escalation routines. **Gap:** Shared checkout (no per-agent worktrees by default), no TUI, no macros/PR Patches/Goals. |
| 11 | **Maestro** | `RunMaestro/Maestro` | **6.5 / 10** | ~3.7k ★ · Active · AGPL | Spec/goal Auto-Run command center | **Overlap:** Multi-CLI pass-through, git worktrees + PRs, spec/goal-driven Auto Run with **fresh isolated session per task**, reusable Playbooks, Cue event pipelines, filesystem-first markdown specs. **Gap:** Desktop GUI (no TUI), no Beads/Goals ledger, no host-owned commit finalizer or receipts. |
| 12 | **Contrabass** | `junhoyeo/contrabass` | **6.5 / 10** | ~233 ★ · 528 commits · Last push Jul 2026 · Apache-2.0 | TUI Symphony reimplementation | **Overlap:** Go + Charm Bubble Tea TUI, `WORKFLOW.md`, built-in local board + Linear/GitHub, git worktrees, phased Teams (`plan→exec→verify`), BlockedBy gating, branch-advance verification, stall recovery. **Gap:** Narrower CLI set (Codex/OpenCode/OMX/OMC), no macros/memory/gates/scheduler. |
| 13 | **AI DevKit** | `codeaholicguy/ai-devkit` | **6.5 / 10** | ~1.7k ★ · 1,039 commits · Active daily · Apache-2.0 | Multi-CLI operating layer | **Overlap:** 18 CLIs (all 7 SASE CLIs), `agent console` TUI, Telegram/Slack daemon, local SQLite retrieval memory, 28 composable SDLC skills (`dev-lifecycle`, `verify`). **Gap:** tmux prompt-injection model; no worktree/sidecar manager, Beads/Patches, host-owned finalizers, or AXE scheduler. |
| 14 | **Crewplane** | `crewplaneai/crewplane` | **6.5 / 10** | ~56 ★ · 191 commits · Active daily · Apache-2.0 | Markdown DAG workflow runner | **Overlap:** Python/`uv` CLI, multi-CLI parallel fanout + executor/reviewer loops, versioned Markdown DAGs, validated resumable stages, explicit on-disk handoff artifacts/receipts. **Gap:** No persistent TUI control surface, worktrees, Beads/Patches, scheduler, or memory system. |
| **15** | **Paperclip** *(benchmark)* | `paperclipai/paperclip` | **6.0 / 10** | ~123k ★ · 10,444 commits · Active daily · MIT | Corporate OS / AI company plane | **Overlap:** 12+ CLI adapters (incl. `agy`/Grok), Rust runner, Goals, Deep Planning, Watchdogs, Issue Monitors, Routines, verified Artifacts, Approvals. **Gap:** Web/Postgres corporate org-chart model (*"manage business goals, not PRs"*), no TUI, no git-native Beads/Patches/finalizers/macros. |
| 16 | **Agent of Empires (`aoe`)** | `agent-of-empires/agent-of-empires` | **6.0 / 10** | ~5.5k ★ · 4,211 commits · Active daily · MIT | Rust TUI + Web session manager | **Overlap:** Rust TUI + Web/mobile, tmux + worktrees + Docker, multi-CLI, diff review, HTTP API, plugin supervisor (`aoaoe`). **Gap:** Session multiplexer only — no work units, workflows, host-owned landing, Mentors, scheduler, or memory. |
| 17 | **Agent Deck** | `asheshgoplani/agent-deck` | **6.0 / 10** | ~1.4k ★ · 5,018 commits · Active daily · MIT | Go TUI multi-harness deck | **Overlap:** Bubble Tea TUI + CLI + Web/phone, 15+ CLIs (incl. `agy`/Muse), worktrees, SSH remotes, cross-agent handoff, Telegram/Slack Conductor. **Gap:** Session/conductor layer only — no Beads/Goals/Patches, host-owned landing, receipts, or workflows. |
| 18 | **Rudder** | `Undertone0809/rudder` | **6.0 / 10** | ~302 ★ · 6,425 commits · Active daily · Apache-2.0 | Paperclip fork (learning teams) | **Overlap:** Same control-plane core as Paperclip + stronger emphasis on compounding Goal→Plan→Run→Review→Feedback→Learning memory/skills. **Gap:** Same org-centric Desktop/Web/Postgres gap vs. SASE. |
| 19 | **OpenAI Symphony** | `openai/symphony` | **5.5 / 10** | ~28.5k ★ · 47 commits · Spec/preview · Apache-2.0 | Tracker-driven orchestration spec | **Overlap:** Influential `WORKFLOW.md` + Linear polling + isolated per-issue workspaces + retry/reconciliation + proof-of-work philosophy. **Gap:** Spec + Elixir Codex preview only; deliberately omits UI, multi-CLI, local work units, gates, and memory. |
| 20 | **Multica** | `multica-ai/multica` | **5.5 / 10** | ~61k ★ · Active · Source-available | Multiplayer human+agent Kanban | **Overlap:** Local CLI daemon (incl. `agy`), shared Kanban, Squads, compounding Skills, scheduled Autopilots, human review before merge. **Gap:** Web/GUI multiplayer project board (Linear-for-agents) rather than solo-dev TUI/git-native SE plane. |
| 21 | **Emdash Classic** | `generalaction/emdash` | **5.5 / 10** | ~6.3k ★ · 12,095 commits · Active daily · Apache-2.0 | Desktop parallel-agent ADE | **Overlap:** 20+ CLIs, git worktrees, 10+ issue-tracker integrations, diff/PR/CI review, SSH remote projects, local SQLite. **Gap:** Desktop parallel-workbench only — no Beads/Goals, host-owned finalizers, workflows, scheduler, or memory. |
| 22 | **Ivy Tendril** | `Ivy-Interactive/Ivy-Tendril` | **5.5 / 10** | ~200 ★ · 4,403 commits · Active Nov 2026 · FSL-1.1-ALv2 | Plan-annotation desktop ADE | **Overlap:** Parallel worktrees, inline plan annotations, verification-gated reviews, GitHub webhook inbox, Cloudflare tunnel, multi-CLI (`agy` plugin). **Gap:** GUI IDE-replacement focus; lacks git-native work units, host-owned finalizers, scheduler, and macro DSL. |
| 23 | **Vibe Kanban** | `BloopAI/vibe-kanban` | **5.0 / 10** | ~28.9k ★ · 2,113 commits · **Sunsetting (Dec 2026)** | Local web Kanban + worktrees | **Overlap:** 10+ CLIs, isolated git worktrees, inline diff commenting, PR creation, Rust backend. **Gap:** **Officially sunsetting**; no TUI, workflows, scheduler, host-owned finalizers, Beads/Goals, or memory. |
| 24 | **Claude Squad** | `smtg-ai/claude-squad` | **4.5 / 10** | ~9k ★ · 223 commits · Active Nov 2026 · AGPL-3.0 | Minimalist TUI + tmux worktrees | **Overlap:** Pioneering Go TUI + tmux + git worktrees + multi-CLI profiles. **Gap:** Pure multiplexer — no work units, workflows, gates, automated reviews, scheduler, receipts, or memory. |

### 10-Dimension Heatmap: Top Contenders vs. Paperclip

Legend: `●` Strong match (0.80–1.00) · `◐` Partial match (0.45–0.75) · `○` Weak / absent (0.00–0.40)

| Project | Score | D1 Multi-CLI | D2 Workspaces | D3 TUI / Dev UX | D4 Work Units | D5 Host Landing | D6 Human Gates | D7 Verify / Review | D8 Macros / Flows | D9 Sched / Remote | D10 Memory / Art. |
|---|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Gas City** | **8.5** | ● | ● | ● | ● | ● | ◐ | ● | ● | ● | ◐ |
| **Atlas ADE** | **8.0** | ● | ◐ | ● | ● | ● | ● | ● | ◐ | ○ | ● |
| **Software Factory** | **7.5** | ● | ● | ◐ | ◐ | ● | ● | ● | ● | ◐ | ◐ |
| **Orchestrator.inc** | **7.5** | ● | ● | ◐ | ◐ | ◐ | ● | ● | ◐ | ● | ◐ |
| **MAIster** | **7.5** | ● | ● | ◐ | ◐ | ● | ● | ● | ● | ● | ◐ |
| **Kraft** | **7.5** | ● | ◐ | ◐ | ◐ | ● | ● | ● | ● | ◐ | ◐ |
| **Overstory** *(arch.)* | **7.5** | ● | ● | ● | ● | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ |
| **YYLO** | **7.0** | ● | ● | ● | ● | ● | ◐ | ◐ | ● | ○ | ◐ |
| **Rove** | **7.0** | ● | ● | ● | ◐ | ◐ | ◐ | ◐ | ◐ | ● | ○ |
| **NEEDLE** | **6.5** | ◐ | ○ | ◐ | ● | ● | ◐ | ● | ◐ | ● | ◐ |
| **Maestro** | **6.5** | ● | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ● | ◐ | ◐ |
| **AI DevKit** | **6.5** | ● | ◐ | ● | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ |
| **Paperclip** *(ref.)* | **6.0** | ● | ◐ | ○ | ◐ | ◐ | ● | ◐ | ○ | ◐ | ◐ |
| **Agent of Empires** | **6.0** | ● | ● | ● | ○ | ○ | ◐ | ○ | ○ | ◐ | ○ |
| **Agent Deck** | **6.0** | ● | ◐ | ● | ○ | ○ | ◐ | ○ | ○ | ● | ○ |

---

## Detailed Profiles: Projects More Similar to SASE Than Paperclip

### Cluster 1: Beads-Native & Software-Factory Control Planes

#### 1. Gas City (`gastownhall/gascity`) — **8.5 / 10** & Gas Town (`gastownhall/gastown`) — **8.0 / 10**
- **Lineage & maturity:** Direct ecosystem successor to Steve Yegge's Gas Town (~19k stars) and Beads (`gastownhall/beads`, ~30k stars). Gas Town's own README now recommends running Gas Town as a pack inside **Gas City** (`gc init --template gastown`), where active development lands first (8,237 commits, active daily, MIT).
- **Why it is SASE's closest overall peer:**
  - **Shared Beads DNA:** SASE's README explicitly acknowledges `steveyegge/beads`. Gas City builds directly on `bd`/Dolt (or a file-based store via `GC_BEADS=file`), modeling work, mail, convoys, session metadata, and waits as beads (`internal/beads/`, `internal/session/`).
  - **Formulas, Orders & Convergence:** Gas City's **Formulas** (e.g., `build-basic`: plan → review → parallel implement → code review → PR) decompose work into bead DAGs, fan ready items out to parallel agents, and gate steps on dependencies and reviews. **Orders** (`internal/orders/`) run formulas on schedules or events — a direct structural analog to SASE's `AXE` scheduler routines. `internal/convergence/` handles bounded iterative refinement loops and gates.
  - **Multi-CLI & Multi-Runtime:** Runs Claude Code, Codex, Gemini, and others side by side across tmux, subprocess, ACP, Kubernetes, or `herdr`.
  - **Gas Town specifics:** Adds memorable operational roles — **Mayor** (coordinator), **Polecats** (ephemeral worker sessions with persistent identity), **Rigs** (project containers), **Hooks** (git worktree persistence), **Refinery** (Bors-style bisecting merge queue with verification gates), **Witness/Deacon/Dogs** (3-tier patrol watchdogs), **Escalation** beads, and **Seance** (querying predecessor sessions).
- **Key differences from SASE:** Uses a CLI + local web dashboard rather than a rich keyboard-driven Textual TUI; leans heavily on Dolt + tmux + an AI "Mayor" coordinator (whereas SASE keeps the human developer directly in the driver's seat via TUI + deterministic host finalizers); lacks SASE's inline `#macro` prompt language, separate person-owned `Goal` ledger, `Patch`/`Stitch` PR-review files, and tiered audited Core/Reference/Web Markdown memory.

#### 2. Overstory (`jayminwest/overstory`, **7.5 / 10**, archived) & Warren (`jayminwest/warren`, **6.5 / 10**)
- **Status:** Overstory (~1.3k stars, 1,712 commits) was **archived in May 2026**; its author moved to **Warren** (`jayminwest/warren`, 2,777 commits, MIT — itself handed to `luantaraschi/warren` in Nov 2026).
- **Why Overstory is worth flagging:** At its peak, Overstory was one of the closest architectural matches to SASE in the ecosystem: 11 pluggable CLI runtimes (`claude`, `codex`, `gemini`, `opencode`, `copilot`, `cursor`, `pi`, `aider`, `goose`, `amp`, `sapling`), git worktrees, pluggable **Beads**/Seeds issue tracking, **Canopy** prompt templates, **Mulch** persistent memory, dynamic `CLAUDE.md` overlays + mechanical tool-call guards, a FIFO merge queue with 4-tier conflict resolution, a 3-tier watchdog daemon + AI failure triage, multi-repo orchestration, `ov doctor`, and a live TUI (`ov dashboard`).
- **Why Warren scores lower (6.5 / 10):** Warren pivoted to a headless web/Docker/Kubernetes workload runner (currently shipping Pi and Claude Code adapters) focused on server-side Git delivery and sandboxing, dropping the TUI and breadth of CLI adapters.

#### 3. NEEDLE (`jedarden/NEEDLE`) — **6.5 / 10**
- **Profile:** Rust CLI (3,700 commits, active daily, ~33 stars, MIT) built explicitly as *"a deterministic state machine that drives non-deterministic agents"* against a shared `bead-rs` SQLite queue.
- **Uncanny SASE overlaps:** Pure **single-turn headless execution** (`SELECT → CLAIM → BUILD → DISPATCH → EXECUTE → OUTCOME`) where every exit code (success, failure, timeout 124, crash >128, race lost) maps to an explicit host handler; built-in **shipped-work gate** and clean `git archive HEAD` validation gates; `needle doctor`; attempt archives; and a 9-tier **Strand Escalation** sequence (`Pluck`, `Mend`, `Explore`, `Weave`, `Unravel`, `Pulse`, `Reflect`, `Splice`, `Knot`) that mirrors SASE AXE's housekeeping, health-scan, and escalation routines.
- **Gaps vs. SASE:** Workers share a checkout by default instead of isolated clones/worktrees; no TUI; no macros, workflows, Patches, Goals, or interactive approval gates.

---

### Cluster 2: Deterministic Host-Owned Gated SDLC Orchestrators

#### 4. Atlas ADE (`The-Anthropocene/ade`) — **8.0 / 10**
- **Profile:** MIT-licensed Python 3.11+ kit (`uv tool install atlas-ade`), open-sourced in late November 2026 after its author tore down a 400k-line private agent setup and rebuilt the core under a hard 20,000-line budget (64 public commits, active Dec 2026).
- **Why it is SASE's closest philosophical & architectural twin:**
  - **Exact CLI & stack affinity:** Python + `uv`, terminal-native CLI + `ade cockpit` TUI, wrapping unmodified vendor CLIs: **Claude Code, Codex, OpenCode, Pi, Grok Build, and Antigravity CLI** (5 of SASE's 7 exact providers).
  - **Host-owned single-turn execution & landing:** A deterministic scripted conductor walks `lane → build → review → test → land`, waking a model *only* for building, reviewing, or judgement stops. Agents never mark their own homework and never push directly; `land` is the single host-owned door to trunk/PR with post-merge re-checks and rollback.
  - **Non-blocking human gates (`ade decide --ask`):** Questions carry a recommendation, default, deadline, and `person`/`agent` stamp (`ade decide --desk`), never stalling unrelated cards — an uncanny independent convergence with SASE's `gates-never-block` decision.
  - **Git-backed append-only records & immutable Rulings:** Durable facts (`cards`, `decisions`, landing outcomes, review verdicts, refusal counts) are written via git plumbing onto an orphan `ade-records` branch (like SASE's hidden-clone Goal/Bead stores). Path-scoped and standing **Rulings** are immutable and retired rather than deleted — directly paralleling SASE's `decisions` memory web.
  - **Opposite-engine review & tool-output store:** Every card gets an independent reviewer (e.g., Codex reviewing Claude Code), graph-selected tests cached by tree hash, and a local SQLite store for shrunk tool outputs (`q` — resembling SASE's `ToolRuns`).
- **Gaps vs. SASE:** Explicitly refuses to build a scheduler, daemon, notifications, cross-session messaging, or general memory/macro tooling (delegating those to external platforms to stay under 20k LOC); very small public adoption so far.

#### 5. Software Factory (`agentrail-co/software-factory`) — **7.5 / 10**
- **Profile:** Apache-2.0 TypeScript/Bun control plane (~100 stars, 1,772 commits, active daily, pre-1.0 v0.3.0) with `factory` CLI, Web UI, macOS app, and iOS TestFlight approval app.
- **Why it scores 7.5 / 10:**
  - **Gold-standard host-owned landing & security (`Rule of Two`):** Agent sandboxes hold *zero* upstream model keys, forge write tokens, or SSH keys (only a scoped per-run proxy token) and can only propose commits on `factory/<run>/...` branches. A fresh **offline (`--network=none`) verifier container** checks out the proposed commit against `.factory/` policy read from the *trusted base commit* (preventing an agent from weakening its own checks). Only after mandatory gates pass and a human approves the **exact commit SHA** (with CODEOWNERS & separation-of-duties excluding the agent) does an isolated **Effector** open/merge the PR.
  - **Rich declarative workflows & team context:** `.factory/` YAML workflows support `agent`, `gate`, `approval`, `effect`, `fanout`, `partitions`, `integrate`, `loop`, `spawn`, `wait`, and CEL risk rules, paired with versioned path-scoped **Team Context** records (`packages/context`) packed into prompts and an append-only replayable event ledger.
- **Gaps vs. SASE:** Web/Desktop/iOS UI rather than a TUI; no git-native Beads/Goals/Patches; its own README candidly notes that several live GitHub App / Slack / multi-attempt paths are still only verified against fixtures rather than live production services.

#### 6. MAIster (`maister-dev/maister`) — **7.5 / 10**
- **Profile:** MIT-licensed self-hosted Node/Next.js/Fastify/Postgres control plane (3,953 commits, active daily, ~11 stars).
- **Why it scores 7.5 / 10:** Replicates a remarkable share of SASE's end-to-end software-engineering control plane: host-owned git worktrees and Git publication via a dedicated `supervisor/` daemon, distributed multi-host supervisors, mixed ACP harnesses across Flow steps (Claude Code, Codex, Gemini CLI, OpenCode, MiMo, and **Antigravity CLI `agy`**), version-pinned **Flow packages** (wrapping `openspec`, `spec-kit`, `superpowers`, `aif`, `pstack`, `bmad`) with gates/bounded rework/consensus, persistent Markdown agent memory, typed artifact evidence checks before PR/merge/Space release, and cron/event/webhook triggers.
- **Gaps vs. SASE:** Web + Postgres + dual Product/Engineering UI (no TUI), ACP-only adapter model, no `#macro` language or Beads/Goals ledger, and very small external community so far.

#### 7. Kraft (`itsOmidKarami/kraft`) — **7.5 / 10**
- **Profile:** Apache-2.0 Python 3.12+ (`uv tool install kraft-sdlc`) local POSIX orchestrator (1,870 commits, active daily, early/niche adoption).
- **Why it scores 7.5 / 10:** Shares SASE's Python/`uv`/POSIX foundation and core thesis (*"a process the agent can't skip, checks it doesn't grade itself on, and a person at the decisions that matter"*). Work items progress through readable, diffable **YAML chains** (spec → plan → implement → verify → MR) in isolated git worktrees across Claude Code, Codex, Cursor, Gemini CLI, **Antigravity**, OpenCode, and Amp. Gate nodes pause for human approval (or send feedback to re-run the producing node) and explicitly refuse an agent's own attempt to clear its gate; separate nodes run tests, wait on CI, and invoke an independent reviewer agent; Kraft commits under git identity and manages GitHub/GitLab MRs.
- **Gaps vs. SASE:** Loopback Web UI + VS Code extension (no TUI), no Beads/Goals hierarchy, no recurring `AXE` scheduler or remote dispatch, and no tiered audited memory system.

#### 8. YYLO (`yylo-dev/yylo`) — **7.0 / 10**
- **Profile:** MIT-licensed TypeScript/Node CLI harness + companion Python `yylo-ledger` (~69 stars, 2,574 commits, active daily).
- **Why it scores 7.0 / 10:** Wraps **Pi, Antigravity (`agy`), Claude Code, and Codex** under BYO subscriptions with compact model shortcuts (`:opus`, `:sonnet`, `:neon`, `:carbon`, `:sol`). Its companion **YYLO Ledger** is a Git-native store for tasks, wikis, workflows, and artifacts that hydrates context directly into prompts via `##ID` / `##slug` (resembling SASE's `#macro` + `@goal:` + memory/artifact references). Advanced mode enforces lease-token isolated worktrees (`yy task start` / `finish --lease-token`), receipt-backed YAML workflow loops, and deterministic native Git merge landing (`yy merge land`).
- **Gaps vs. SASE:** No always-on scheduler (`AXE`), no remote multi-machine dispatch, lighter human gate algebra, and no automated PR-Mentor review profiles.

---

### Cluster 3: Full-Lifecycle Multi-CLI Dev Orchestrators & TUI ADEs

#### 9. Orchestrator.inc (`OrchestratorInc/agent-orchestrator`, ex-`ComposioHQ/agent-orchestrator`) — **7.5 / 10**
- **Profile:** Apache-2.0 desktop/daemon/CLI/mobile orchestrator (**~16k stars**, 5,693 commits, active daily) — the **largest actively maintained project that scores above Paperclip**.
- **Why it scores 7.5 / 10:** Supports **40+ coding CLIs**, including **every single one of SASE's 7 providers** (Claude Code, Codex, Agy/Antigravity, Qwen Code, OpenCode, Muse Code, Grok Build) with mid-session model/agent/effort switching. Runs each worker in its own git worktree/branch, organizes sessions into live PR/CI/review Kanban lanes (`Working`, `Needs you`, `In review`, `Ready to merge`), automatically feeds failed CI checks, review comments, and merge conflicts back to the owning worker, runs an **automated reviewer agent** on every PR before human review, and includes `ao` CLI, native iOS/Android approval apps, remote Linux SSH hosts, and optional cloud workers.
- **Gaps vs. SASE:** Desktop Kanban GUI first (no TUI), no git-native Beads/Goals ledger, no single-turn declarative commit finalizers, no parameterized `#macro` / YAML workflow language, and no tiered audited Markdown memory.

#### 10. Rove (`Sma1lboy/rove`) — **7.0 / 10**
- **Profile:** MIT-licensed Bun/TypeScript TUI-first ADE (~202 stars, 5,974 commits, active daily) sharing state across Terminal (`rove`), Web, Desktop, and iOS/Android.
- **Why it scores 7.0 / 10:** Closest match to SASE's **TUI-first + extensible-platform** feel: 20+ CLI engines (incl. Claude Code, Codex, Antigravity, OpenCode, Grok, Qwen), automatic **quota-limit handoff** transferring a task to another engine on the same branch, worktree-per-task, persistent host daemon surviving SSH drops, **SSH remote machines** in the same sidebar, scheduled/CI/review-triggered **Routines**, an Inbox of waiting agents with inline diff notes, a `rove api` for agent-to-agent dispatch + `rove api land`, and a **Mods** plugin architecture (`rove mod install kanban`) that can add panes, commands, engines, and long-lived procs.
- **Gaps vs. SASE:** Interactive multi-turn sessions rather than single-turn host-owned commit finalizers; no Beads/Goals/Plans hierarchy, verification receipts, or tiered audited memory.

#### 11. Maestro (`RunMaestro/Maestro`) — **6.5 / 10**
- **Profile:** AGPL keyboard-first desktop command center (~3.7k stars, active).
- **Why it scores 6.5 / 10:** Multi-CLI pass-through (Claude Code, Codex, OpenCode, Copilot, Qwen, etc.) with git worktrees, PRs, reusable **Playbooks**, Cue event pipelines, and **Spec-Driven / Goal-Driven Auto Run** — notably spawning a **fresh isolated session per checklist task** to avoid context degradation (strongly echoing SASE's single-turn / phase-bead execution model).
- **Gaps vs. SASE:** Desktop GUI (no TUI), no Beads/Patches/Goals ledger, no host-owned commit finalizer or ToolRun receipts, and no remote tailnet dispatch.

#### 12. Contrabass (`junhoyeo/contrabass`) — **6.5 / 10**
- **Profile:** Go + Charm Bubble Tea TUI reimplementation of OpenAI's Symphony spec (~233 stars, 528 commits, last push Jul 2026).
- **Why it scores 6.5 / 10:** Adds a real TUI + optional React dashboard, a built-in local task board (alongside Linear/GitHub Issues), git worktrees, **Teams** (phased `plan → exec → verify` multi-agent pipelines over tmux), `BlockedBy` gating, branch-advance verification, stall detection, and orphan claim recovery on top of Symphony's `WORKFLOW.md`.
- **Gaps vs. SASE:** Narrower CLI support (Codex/OpenCode/OMX/OMC), less active since July 2026, and no human gate algebra, macros, Mentors, or tiered memory.

#### 13. AI DevKit (`codeaholicguy/ai-devkit`) — **6.5 / 10**
- **Profile:** Apache-2.0 CLI/TUI operating layer (~1.7k stars, 1,039 commits, active daily).
- **Why it scores 6.5 / 10:** Reconciles config across **18 coding agents** (covering all 7 SASE CLIs), adds a live TUI (`agent console`), cross-agent `agent send` + groups, a **Telegram/Slack channel daemon**, **local SQLite retrieval memory** via MCP/CLI, and 28 composable SDLC skills (`dev-lifecycle`: requirements → design → planning → implementation → testing → review, plus `verify`).
- **Gaps vs. SASE:** Operates by injecting into tmux sessions rather than isolated worktrees + single-turn host-owned finalizers; no Beads/Goals/Patches store, no `AXE` scheduler, and no remote machine dispatch.

#### 14. Crewplane (`crewplaneai/crewplane`) — **6.5 / 10**
- **Profile:** Apache-2.0 Python 3.13+ (`uv tool install crewplane`) CLI workflow runner (~56 stars, 191 commits, active daily).
- **Why it scores 6.5 / 10:** Turns multi-CLI coding runs (Claude Code, Codex, Copilot, Gemini, OpenCode, Pi, DeepSeek, Kilo, Ollama) into **versioned Markdown DAG workflows** with parallel fan-out, sequential executor→reviewer loops, validated resumable stages, and explicit on-disk handoff artifacts and run receipts — very close to SASE's workflow/fanout/artifact layer.
- **Gaps vs. SASE:** Pure workflow runner (no persistent TUI control surface, worktree/multi-repo pool, Beads/Goals/Patches, scheduler, or memory system).

---

## Notable Adjacent Benchmarks Scoring ≤ Paperclip (4.5–6.0 / 10)

These projects are frequently mentioned alongside SASE or Paperclip in developer discussions and are worth flagging cleanly so their boundaries are clear:

### TUI Session & Worktree Multiplexers
- **Agent of Empires (`agent-of-empires/agent-of-empires`, 6.0 / 10 — ~5.5k ★, 4,211 commits, Rust, MIT):** Best-in-class Rust TUI + Web/mobile session manager over tmux + git worktrees + Docker with multi-CLI support, diff review, HTTP API, and an extensible supervisor plugin (`aoaoe`). Stops at the session/worktree layer — no Beads/Goals/Patches, host-owned landing, workflows, Mentors, or memory.
- **Agent Deck (`asheshgoplani/agent-deck`, 6.0 / 10 — ~1.4k ★, 5,018 commits, Go, MIT):** Single-binary Bubble Tea TUI + CLI + phone Web UI supporting 15+ CLIs (incl. `agy` and Muse), worktrees, SSH remotes, cross-agent handoff (`session send`/`handoff`), and a Telegram/Slack/Discord Conductor. Like `aoe`, it is a session/conductor layer rather than a structured SE lifecycle plane.
- **Claude Squad (`smtg-ai/claude-squad`, 4.5 / 10 — ~9k ★, 223 commits, Go, AGPL-3.0):** The minimalist tmux + git worktree + TUI pioneer. Useful as the baseline reference point: SASE adds nine full engineering layers above what Claude Squad does.

### Corporate & Multiplayer Agent Workspaces
- **Rudder (`Undertone0809/rudder`, 6.0 / 10 — ~302 ★, 6,425 commits, Apache-2.0):** Direct fork of Paperclip refocusing around a self-improving `Goal → Plan → Chat/Issue → Run → Review → Feedback → Learning` loop with Rust/Electron desktop + Postgres. Shares Paperclip's distance from SASE's TUI/git-native SE model.
- **Multica (`multica-ai/multica`, 5.5 / 10 — ~61k ★, active, source-available):** Huge community adoption as a multiplayer Kanban board where humans and local coding CLIs (Claude Code, Codex, Antigravity, Cursor, OpenCode) collaborate as teammates with Squads, compounding Skills, and scheduled Autopilots (Go + Next.js/Electron/iOS). Closer to Paperclip / Linear-for-agents than to SASE.

### Tracker-Driven Specs & Popular Desktop ADEs
- **OpenAI Symphony (`openai/symphony`, 5.5 / 10 — ~28.5k ★, 47 commits, Apache-2.0):** Influential language-agnostic `SPEC.md` + Elixir reference preview for polling Linear, running isolated Codex workspaces governed by in-repo `WORKFLOW.md`, and demanding proof-of-work before PR landing. Deliberately leaves UI, multi-CLI adapters, approval gates, and memory as non-goals.
- **Emdash Classic (`generalaction/emdash`, 5.5 / 10 — ~6.3k ★, 12,095 commits, Apache-2.0, YC W26):** Polished cross-platform Electron ADE supporting 20+ CLI agents, git worktrees, 10+ issue trackers (Linear, GitHub, Jira, Forgejo, etc.), diff/PR/CI review, and SSH remote projects — purely a visual parallel-session workbench without workflows, scheduler, Beads, or host-owned finalizers.
- **Ivy Tendril (`Ivy-Interactive/Ivy-Tendril`, 5.5 / 10 — ~200 ★, 4,403 commits):** Desktop/VS-Code ADE with parallel worktrees, inline plan annotations, verification-gated code reviews, GitHub webhook intake, Cloudflare tunnel, and multi-CLI plugins (including `agy`).
- **Vibe Kanban (`BloopAI/vibe-kanban`, 5.0 / 10 — ~28.9k ★, 2,113 commits):** Landmark local Kanban + git worktree + multi-CLI web UI. **Important status update:** its README now displays **"Vibe Kanban is sunsetting"**, making it a historical benchmark rather than a live peer.

### Distinct Categories Outside This Comparison (1–3 / 10)
- **Programmatic multi-agent frameworks** (`crewAIInc/crewAI`, `langchain-ai/langgraph`, `ag2ai/ag2`, `mastra-ai/mastra` — **~2.0 / 10**): Python/TS libraries for coding custom agent graphs from raw LLM APIs, not BYOA CLI engineering control planes.
- **Standalone autonomous coding agents** (`OpenHands/OpenHands`, `Aider-AI/aider`, `anomalyco/opencode`, `anthropics/claude-code` — **~2.0–3.0 / 10**): Execution engines that SASE, Paperclip, Gas City, and Orchestrator.inc *orchestrate* rather than replace (though OpenHands has added ACP delegation and scheduled runs).

---

## What Remains Uniquely SASE (and Ideas Worth Watching)

### SASE's Unmatched Combination

Even among the 7.5–8.5 / 10 peers, **five design choices distinguish SASE across the entire late-2026 landscape**:

1. **Declarative single-turn host completion + prepared monitor handoffs:** Agents never raw-commit (`host-owned-completion`), never block on long commands or gates (`gates-never-block`, `sase monitor`), and can seal a `sase final prepare` verification intent so passing checks land work with zero extra LLM turn — backed by `ToolRun` failure-signature triage and verdict receipts (`receipts-prove-before-they-skip`).
2. **Four clean, git-native work-unit layers:** Human-settled **Goals** (`goal-ledger`), reviewed **Plans**, machine-tracked **Beads**, and PR-lifecycle **Patches & Stitches** with diff-glob/regex **Mentor** review profiles.
3. **Composable prompt algebra + multi-provider effort routing:** Inline `#macros`, `%directives`, multi-model fanout clans/swarms, and cross-provider size aliases (`@xlarge`→`@small` effort ladders) let a solo developer orchestrate heterogeneous models on the fly without provisioning persistent org-chart personas.
4. **Audited tiered Markdown memory & repo boundaries:** Git-tracked Core / Reference / Web memory (immutable `decisions`, `glossary`) rendered per invocation with audited `sase memory read`, paired with audited `sase repo open` linked/sidecar/external checkouts and indexed `sase artifact` snapshots.
5. **TUI-first local ergonomics + Rust core + daemon + private tailnet fleet:** Full keyboard-driven Textual TUI (`sase tui`) backed by a required Rust core (`sase-core`), always-on `AXE` scheduler routines, Neovim/Telegram plugins, and credentialed Tailscale `%dispatch` across machines.

### High-Signal Ideas From SASE's Closest Peers

- **From Gas City (`8.5`):** Composable, shareable **Packs** (bundling roles, formulas, and scheduled orders as versioned installables) — a clean distribution pattern for SASE macro/routine/mentor bundles.
- **From Atlas ADE (`8.0`):** **Opposite-engine automatic review** (e.g., Codex always reviewing Claude Code diffs), **code-graph test selection** (running only tests reachable from changed files/headers), and **refusal-code budgets** (retiring guardrails that never fire or always get overridden).
- **From Software Factory (`7.5`):** **Base-commit offline verification (`--network=none`)** reading gate policies from the trusted base branch so an agent cannot weaken its own checks, plus **exact-commit-SHA approval invalidation**.
- **From Rove (`7.0`):** **Quota-limit automatic cross-engine handoff**, seamlessly transferring an in-flight branch to another provider CLI when one subscription hits a rate limit.
- **From Paperclip (`6.0`):** **Task Watchdogs** (verification-shaped agents woken automatically when an entire task subtree stops with no live path, with server-enforced mutation scope) and **Skill Studio saved-input evals** for testing prompt/skill revisions before rollout.

---

## Appendix: Directly Inspected External Repositories

All 25 repositories below were opened via `sase repo open` and inspected locally on **2026-12-20**:

| Repository | Local Commit Count | Last Commit Date | License |
|---|---:|---|---|
| `paperclipai/paperclip` | 10,444 | 2026-12-20 | MIT |
| `generalaction/emdash` | 12,095 | 2026-12-20 | Apache-2.0 |
| `gastownhall/gascity` | 8,237 | 2026-12-20 | MIT |
| `gastownhall/gastown` | 7,786 | 2026-12-17 | MIT |
| `Undertone0809/rudder` | 6,425 | 2026-12-20 | Apache-2.0 |
| `Sma1lboy/rove` | 5,974 | 2026-12-20 | MIT |
| `OrchestratorInc/agent-orchestrator` | 5,693 | 2026-12-20 | Apache-2.0 |
| `asheshgoplani/agent-deck` | 5,018 | 2026-12-20 | MIT |
| `Ivy-Interactive/Ivy-Tendril` | 4,403 | 2026-11-23 | FSL-1.1-ALv2 |
| `agent-of-empires/agent-of-empires` | 4,211 | 2026-12-20 | MIT |
| `maister-dev/maister` | 3,953 | 2026-12-18 | MIT |
| `jedarden/NEEDLE` | 3,700 | 2026-12-20 | MIT |
| `jayminwest/warren` | 2,777 | 2026-11-14 | MIT *(unmaintained; forked)* |
| `yylo-dev/yylo` | 2,574 | 2026-12-18 | MIT |
| `BloopAI/vibe-kanban` | 2,113 | 2026-12-05 | Apache-2.0 *(sunsetting)* |
| `itsOmidKarami/kraft` | 1,870 | 2026-12-20 | Apache-2.0 |
| `agentrail-co/software-factory` | 1,772 | 2026-12-19 | Apache-2.0 |
| `jayminwest/overstory` | 1,712 | 2026-05-28 | MIT *(archived)* |
| `codeaholicguy/ai-devkit` | 1,039 | 2026-12-20 | Apache-2.0 |
| `junhoyeo/contrabass` | 528 | 2026-07-17 | Apache-2.0 |
| `andyrewlee/awesome-agent-orchestrators` | 481 | 2026-12-17 | Curated index |
| `smtg-ai/claude-squad` | 223 | 2026-11-13 | AGPL-3.0 |
| `crewplaneai/crewplane` | 191 | 2026-12-20 | Apache-2.0 |
| `The-Anthropocene/ade` | 64 | 2026-12-14 | MIT |
| `openai/symphony` | 47 | 2026-09-15 | Apache-2.0 |
