---
title: Migrating SASE agent orchestration to Paperclip
date: 2026-12-17
researcher: grk
query: What would migrating agent orchestration from SASE to Paperclip look like, and which highest-value SASE features would be hardest to migrate?
---

# Migrating SASE agent orchestration to Paperclip

> **Research query:** I'm thinking about migrating how I orchestrate agents from SASE to Paperclip. What would that migration look like? Which highest-value SASE features would be difficult or impossible to migrate (what would I miss most)?

_Independent swarm draft (`__grk`) · 2026-12-17. Paperclip checkout `5ba5531ec7` (`canary/v2026.1217.0-canary.998700`). SASE checkout `a83f10217f` (tag `v0.19.0`). Site and docs fetched the same day. Governing SASE decisions: `decisions:single-turn-agents`, `decisions:adapters-normalize-harnesses`, `decisions:host-owned-completion`, `decisions:gates-never-block`, `decisions:handoffs-end-through-host-completion`, `decisions:instructions-per-invocation`, `decisions:helpers-return-roots-declare`, `decisions:goal-ledger`, `decisions:goals-host-binds`, `decisions:rust-core-required`._

## Short answer

Treat Paperclip as a **company control plane** and SASE as a **software-engineering host**. A lift-and-shift of SASE launches onto Paperclip's Claude/Codex/Grok adapters would move task assignment, budgets, org charts, and heartbeat wakes, and it would drop the SASE stack that actually lands trusted git work: numbered workspaces, per-invocation instruction bundles, host-owned commits, Patches/stitches, monitors, gates, and the TUI.

The migration that preserves the work you already do is a **hybrid**: Paperclip owns company-level tasks, heartbeats, spend, and approvals; each coding task wakes a process-adapter employee that runs SASE; SASE still claims a numbered workspace, renders the instruction bundle, and lands through `/sase_final`. A Paperclip-only cutover is a product-category change, not a configuration change.

The features you would miss first, in order, are host-owned git landing, instruction bundles plus memory webs, numbered workspaces with the repo-open protocol, the macro/directive language (including swarms and `%dispatch`), and the TUI/Telegram/Neovim operator surface. Paperclip's closest surfaces for those are experimental, opt-in, or designed around a different contract.

![Paperclip sits above SASE: the operator assigns work on the Paperclip board, a process heartbeat wakes the SASE software-engineering host, and SASE still runs one provider turn against Claude, Codex, or Grok](sase_to_paperclip_migration_layers__grk.png)

**Caption.** Paperclip can take company-level task assignment, budgets, and heartbeats. SASE should keep isolated workspaces, instruction delivery, and host-owned git landing when invoked as a Paperclip employee.

Rendered size: 412.2 × 670 px; fit scale: 100.0%. Mermaid CLI 12.0.0, PDF-mirroring config.

## Method and pins

This draft compares **orchestration**: how work is launched, isolated, continued, reviewed, and landed. It does not score popularity, star counts, or runtime quality of either product. Nobody ran a matched workload.

| Project | Pin | What was read |
| --- | --- | --- |
| Paperclip | `5ba5531ec7` (2026-12-17 05:10 −0600), tag `canary/v2026.1217.0-canary.998700` | Repo README, `doc/PRODUCT.md`, `doc/GOAL.md`, `ROADMAP.md`, `AGENTS.md`, grok-local adapter, process adapter, feature catalog, experimental worktree note, memory connectors; site `paperclip.ing` plus docs for workspaces, heartbeats, and the five-minute path |
| SASE | `a83f10217f` (2026-12-17 04:10 −0500), tag `v0.19.0` | Docs for architecture, workspaces, host completion, commit workflows, instruction bundles, monitors, gates, beads, Patches, macros, plugins, remote dispatch, TUI, runner slots; plus the listed decisions and glossary strands |

Prior SASE research on *replacing SASE with Hermes* (`202610/can_hermes_replace_sase/`) is a different question (a coding harness versus a control plane). This draft does not reuse its verdicts.

## Two products, two layers

Paperclip's own product definition splits the world the same way this migration should:

1. **Control plane** — agent registry, org chart, task assignment, budgets, heartbeat monitoring, goal hierarchy, approvals. "The control plane doesn't run agents. It orchestrates them." (`doc/GOAL.md`, `doc/PRODUCT.md`)
2. **Execution services (adapters)** — Claude Code, Codex, Grok Build, Cursor, OpenClaw, process commands, HTTP webhooks. "If it can receive a heartbeat, it's hired." (README)

SASE is already an execution host *and* a small control plane, fused together. The home page states the job as "run, review, and land work from parallel coding agents in one terminal workspace." Architecture internals list CLI, TUI, service host, AXE, macros, workflows, gates, Patches, memory, SDD, beads, providers, and a required Rust core as one system (`docs/contribute/architecture.md`).

That fusion is the migration problem. Paperclip wants to own the company. SASE wants to own the git checkout, the instruction context, and the commit. Those are compatible **if** Paperclip treats SASE as one employee. They collide if Paperclip's grok-local / claude-local adapters replace `sase run`.

Paperclip also states what it refuses to become: "Not a prompt manager. Agents bring their own prompts, models, and runtimes. Paperclip manages the organization they work in." (README, "What Paperclip is not"). SASE's macros, memory webs, and instruction bundles *are* a prompt manager fused to a git host. Expecting Paperclip to grow that layer contradicts its product stance.

## What a migration would look like

![A Paperclip-only cutover drops the SASE software-engineering host; keeping SASE as a Paperclip employee preserves workspaces and landing; splitting by work type keeps coding on SASE](sase_to_paperclip_migration_cutover__grk.png)

**Caption.** A Paperclip-only cutover keeps task assignment and budgets. It drops host-owned git, memory bundles, numbered workspaces, and the TUI unless SASE remains the execution host.

Rendered size: 698.9 × 538 px; fit scale: 93.4%. Mermaid CLI 12.0.0, PDF-mirroring config.

### Option 1 — Hybrid (recommended)

Paperclip becomes the board. SASE remains the SWE host.

1. Stand up a local Paperclip instance (`npx paperclipai@latest onboard --yes`; Node.js 24.11+; embedded Postgres). Trusted-local loopback is the documented default.
2. Create one company whose goal is your real engineering mission, not a demo ARR target.
3. Hire a **SWE** employee on the **process adapter**. The heartbeat command is a thin wrapper, not `sase run` by itself: SASE launches are detached, and Paperclip's process adapter tracks a child until it exits (`server/src/adapters/process/execute.ts`). The wrapper needs to launch the SASE agent, wait for host completion (`sase.agent.host_completion.lookup` / CLI equivalent), then exit.
4. Pass the Paperclip issue body, run JWT, and `PAPERCLIP_API_URL` into the wrapper. The SASE agent can comment on the Paperclip task through curl (the grok-local adapter already tells agents to do this when those env vars are set).
5. Keep SASE's TUI, Telegram, Neovim, AXE, beads, and memory exactly as they are for coding work.
6. Optionally hire non-coding Paperclip employees (research, marketing, ops) on native adapters. Those jobs never needed numbered git workspaces.

**Cost of this option.** You operate two control planes for a while. Paperclip heartbeats and SASE single-turn sessions have different notions of "the agent is still working." The wrapper is real engineering: admission, workspace claims, and host completion have to surface as Paperclip task states (done, blocked, needs review).

**What this buys.** Org chart, dollar budgets, multi-human board, Skill Studio, and heartbeat wakes, without giving up host-owned commits.

### Option 2 — Split by work type

Leave SASE as the orchestrator for coding projects (`+sase`, `+bob`, linked repos, Patches). Use Paperclip for standing agent companies that are not landing git: content, outreach, recurring reports, support triage.

This is the lowest-risk experiment. It tests whether Paperclip's board, budgets, and routines are worth the extra daemon **before** any SASE launch path is touched. Isolated workspaces, instruction bundles, and stitches stay untouched.

### Option 3 — Paperclip-only cutover

Hire Claude Code, Codex, and Grok Build employees on Paperclip's first-party adapters. Tasks, heartbeats, and review stages become the whole orchestration story. SASE TUI launches stop.

This is the option that loses the features in [Highest-value SASE features](#highest-value-sase-features-that-are-hard-or-impossible-to-migrate). Paperclip already ships `@paperclipai/adapter-grok-local` 0.3.1, which stages skills and instructions into a managed Grok home and resumes sessions across heartbeats. That is a *different* Grok than the one SASE launches with `--rules`, `GROK_MEMORY=0`, and a frozen instruction bundle (`docs/reference/memory/instruction-bundles.md`).

Paperclip isolated workspaces can cover *some* of the checkout isolation, behind experimental flags that default **off** on self-hosted installs (`enableIsolatedWorkspaces` and `enableIsolatedWorkspacesByDefault` in `packages/shared/src/feature-catalog.ts`). Chaos tests state the consequence of leaving them off: "without it the server ignores the project policy and every repo task shares the primary checkout."

Paperclip's workspace guide also records a git-landing contract that is the inverse of SASE's: "Paperclip does not push them to a remote git host on your behalf — finished work is reviewed and merged through Paperclip, not through a `git push` from inside the workspace." Heartbeats are still expected to leave "a commit, a comment, a document, or a clearly-marked blocker" (`paperclip.ing/product/heartbeats`). The agent commits; the board reviews. SASE's host commits; the agent declares (`decisions:host-owned-completion`).

### A realistic sequence

| Phase | Work | Stop condition |
| --- | --- | --- |
| 0. Dual-run | Install Paperclip locally. Hire one CEO. Do **not** point it at sase.git. Run a non-coding goal for a week. | You either want the board, or you do not. |
| 1. SWE employee | Process-adapter wrapper around one SASE project. One Paperclip task = one SASE launch. | Wrapper reports host-completion verdicts as Paperclip task states. |
| 2. Budget and review | Put dollar caps and a review stage on that employee. Keep SASE stitches as the git source of truth. | Spend stops at 100% without killing an in-flight SASE finalizer. |
| 3. Optional split | Move research/ops/content companies onto native Paperclip adapters. | Coding still goes through SASE. |
| 4. Cutover decision | Only after 1–3: decide whether any SASE launch can die. | A written list of SASE features you are willing to lose. |

Bring-your-own-ticket-system (Asana / Linear / Jira as on-ramps) is still a **planned** roadmap item (`ROADMAP.md`, ⚪). Beads do not import today.

## Feature map: what moves, what approximates, what stays behind

| SASE surface | Paperclip analogue | Migration grade |
| --- | --- | --- |
| `sase run` / TUI composer / macros | Hire + assign + heartbeat wake | **Approximate** if SASE stays the employee; **lossy** if native adapters replace it |
| Numbered workspaces, claims, `sase repo open` | Experimental isolated git worktrees; project primary checkout | **Hard** (flags off by default; no sidecar/linked-repo protocol) |
| Instruction bundles + memory webs | Adapter `AGENTS.md` / `CLAUDE.md`; Skill Studio; experimental Mem0/Zep/… MCP | **Impossible** as a faithful port (`decisions:instructions-per-invocation`) |
| Host-owned completion, stitches, Patches | Agent commits + review stages + work products; no remote push on your behalf | **Impossible** without keeping SASE (`decisions:host-owned-completion`) |
| Beads, goals, SDD plans, research refs | Postgres tasks, documents, company/project goals | **Hard** (different source of truth; git-portable identity goes away) |
| Monitors, gates, handoffs (single-turn) | Heartbeat sessions, questions/approvals, watchdogs | **Architectural mismatch** (`decisions:single-turn-agents`, `decisions:gates-never-block`) |
| AXE scheduler, mentors, file hooks | Routines (cron/webhook/API), watchdogs | **Approximate** for cron; **lossy** for git-lifecycle hooks |
| `%dispatch` / machine tab / service host | Sandbox providers, Tailscale HTTPS broker, remote execution environments | **Approximate** for remote *compute*; **lossy** for enrolled SASE machines |
| TUI, Neovim, Telegram, mobile gateway | React web UI, mobile web, experimental Slack/email/Speko | **Lifestyle change** |
| Dollar-unaware usage windows + runner slots | Company/agent/project budgets, 80% warn / 100% pause | Paperclip is **ahead** |
| Clans / tribes / hoods | Org chart, reporting lines, roles | Paperclip is **ahead** as an org model |
| Skills as macros | Skills Manager, Skill Studio, Skills Store, version restore | Paperclip is **ahead** as a skill product |
| Sandbox / network policy | E2B, Cloudflare, Daytona, Modal, K8s, deny-by-default egress | Paperclip is **ahead** (SASE runs on the trusted host) |
| Multi-human RBAC | Owner/Admin/Operator/Viewer, private tasks/projects | Paperclip is **ahead** |

## Highest-value SASE features that are hard or impossible to migrate

These are ranked for **this** operator: someone who already runs a multi-provider coding fleet from a TUI, with git-portable work units, audited memory, and host-owned landing. A team that wanted a company of OpenClaw employees would rank Paperclip's org/budget layer higher.

### 1. Host-owned git landing (Patches, stitches, finalizers)

**Why it is high value.** SASE's public claim is "keep every change reviewable." The commit path is `agent edits → /sase_final declaration → builtin@commit finalizer → sase stitch create → CommitWorkflow`. Agents do not run `git commit` / `git push` on the success path (`decisions:host-owned-completion`; `docs/reference/vcs/commit-workflows.md`). Continuations inherit repository responsibility, including repos opened with `sase repo open`. Remote baseline validation can fail a clean tree with `remote_baseline_missing`.

**Paperclip's contract.** Heartbeats are supposed to leave a commit. Isolated workspaces are local copies; Paperclip does not push to the remote for you. Review stages sit on the *task*, after the agent has already mutated git. Shared-workspace concurrency even tells concurrent agents to "coordinate concurrent mutations through commits" (`doc/experimental/issue-worktree-support.md`).

**Miss.** You lose a mechanical guarantee that the host, not the model, created the commit, chose the files, and recorded a stitch on a Patch. Rebuilding that inside Paperclip means a plugin that intercepts every adapter's git usage. That is a new product, not a migration.

### 2. Per-invocation instruction bundles and memory webs

**Why it is high value.** Every SASE root invocation renders one frozen bundle from project memory, home memory, and SASE instructions, then delivers it once through an adapter-owned channel (Claude system-prompt file, Codex developer instructions, Grok `--rules`, Muse prefix). Helpers get a separate bundle. `sase instructions verify` compares intent with observed loads. Core memory, reference memory, and on-demand webs (`glossary:Instruction Bundle`; `decisions:instructions-per-invocation`; `decisions:helpers-return-roots-declare`) are how this very turn received its contract.

**Paperclip's contract.** "Not a prompt manager." Each adapter stages its own instruction files. Grok-local copies skills and an instructions file into the Grok home for that run (`packages/adapters/grok-local/src/server/execute.ts`). Company memory connectors (Mem0, Zep, Supermemory, Cognee, Honcho) are experimental, off by default, and are ordinary MCP tools with no automatic conversation upload (`doc/connections/MEMORY.md`). Skill Studio is excellent for *procedures*; it does not freeze a digest of `sase/memory/` per invocation or suppress provider-native memory.

**Miss.** Audited `sase memory read`, roster-on-demand webs, last-known-good fallback, helper/root split, and `sase instructions verify` have no Paperclip equivalent. Hiring grok-local would also re-enable Grok's own memory channel, which SASE currently turns off (`GROK_MEMORY=0`).

### 3. Numbered workspaces, claims, and the repo-open protocol

**Why it is high value.** A SASE workspace is a numbered clone (`#10+`) of a project's primary repo, claimed by one agent until completion, with linked and sidecar checkouts under `sase/repos/`. Agents must `sase repo open` before reading another repo; the printed path is the only legal path. Preparation snapshots nested clones before eviction. Publication identity checks origin URLs (`docs/reference/agents/workspaces.md`; `glossary:Sase Workspace`).

**Paperclip's contract.** Isolated execution workspaces are experimental. Both `enableIsolatedWorkspaces` and `enableIsolatedWorkspacesByDefault` default to false on self-hosted and cloud catalogs. Without the flag, repo tasks share the project checkout. With it, Paperclip can mint a git worktree per task, reuse a workspace, or run in the project primary. Subtasks get their own worktree. There is no first-class analogue of linked-repo / sidecar inventory, `sase repo open` audit, or "this directory is not a repo, it is a workspace."

**Miss.** Multi-repo SASE projects (primary + plans + research + sase-core + chezmoi) are a protocol, not a folder. Paperclip worktrees isolate *one* git repo. Nested `sase/repos/` clones, external `gh:` checkouts, and origin-pin checks would have to be reimplemented inside a provision script.

### 4. Macro language, directives, swarms, and `%dispatch`

**Why it is high value.** SASE orchestration *is* the prompt language: `#plan`, `#epic`, `#review`, `#fork`, `#commit`, `#bd/work_task`, project tags (`+sase`), `%wait`, `%clan`, `%queue`, `%hold`, `%dispatch:<alias>`, research swarms, Jinja macros (`docs/reference/macros/index.md`, `built-ins.md`, `docs/reference/integrations/remote-dispatch.md`). This turn exists because a swarm directive launched three researchers.

**Paperclip's contract.** Skills, routines, company templates (`companies` import/export), and agent YAML. Those are good tools for "CEO, check your reports every four hours." They are not a compiler for prompt text that fans out named agents onto numbered workspaces with `%wait` edges and clan waves.

**Miss.** Porting `#research_swarm`, epic `#plan` chains, and `%dispatch` to Paperclip skills would be a rewrite of SASE's launch planner (`LaunchPlan` in architecture.md) against Paperclip's heartbeat queue. Remote dispatch today enrolls a SASE gateway on another tailnet machine and renders instruction bundles *on the target*. Paperclip sandboxes give you remote *compute* with a different identity and instruction story.

### 5. Single-turn continuation: monitors, gates, handoffs

**Why it is high value.** A SASE agent run is one provider turn. Long work escapes through `sase monitor`, `/sase_handoff`, `/sase_plan`, `/sase_questions`. Creating a gate stages a handoff; the creator's turn completes through host completion; a gate shell publishes the decision and runs hashed commands (`decisions:single-turn-agents`, `decisions:gates-never-block`, `decisions:handoffs-end-through-host-completion`; `docs/reference/automation/monitors.md`, `notification-gates.md`). Adapters disable native background/wake primitives (`decisions:adapters-normalize-harnesses`). Telegram, TUI, and mobile answer the same gate bundle.

**Paperclip's contract.** Employees persist. Heartbeats resume adapter session state. Questions and approvals can pause a run for a human. Watchdogs restart stalled work. New agents default to *no timer heartbeat*, with on-demand wakes (`doc/PRODUCT.md`). That is a long-lived employee model.

**Miss.** SASE paid a large design cost to make "the process is gone" the success path, because hosted CLIs' background tools silently no-op when the runner exits. Paperclip *wants* the session to survive. Moving orchestration to Paperclip reopens the exact wait/resume problem SASE closed. Gates that never hold a runner slot have no equal; Paperclip approvals hold the *task*, and native adapters may still be mid-session.

### 6. Git-portable work units and artifact identity

**Why it is high value.** Goals are a Rust event ledger (`decisions:goal-ledger`, `decisions:goals-host-binds`). Beads are git-native issues with stranded-escalation and task-type catalogs. Plans and research live in SDD sidecars with `research:` / `plan:` refs. Artifacts have canonical `<kind>:<argument>` identity, typed links (`cites`, `derives-from`, `implements`, …), audited `sase artifact read`, and explicit snapshots (`glossary:Artifact`). This report is required to register as `research:202612/sase_to_paperclip_migration__grk.md`.

**Paperclip's contract.** Hierarchical tasks in Postgres, documents and attachments on the task, work products, company-wide search, private tasks. Company goals are a mission chain ("why am I doing this?"), which is a different object from a person-owned SASE goal. Record databases are experimental. Roadmap item "bring-your-own-ticket-system" is unshipped.

**Miss.** You can copy bead titles into Paperclip issues. You cannot keep git-portable IDs, hidden-clone machine writes, artifact-link algebra, or `sase artifact create -l research:…` as the identity of a document. A later SASE agent would lose the audited corpus.

### 7. TUI / ACE / Neovim / Telegram as the operator surface

**Why it is high value.** SASE's TUI is the primary operator UI: Agents tab with clans, decks, LLM-call panels, Launch Control, prompt composer with macro completion, Artifacts, Patches, Beads, Services, Machines (`docs/reference/tui/index.md`). Plugins add GitHub, Telegram jobs, Neovim, listen, research artifacts (`docs/reference/integrations/plugins.md`). Mobile gateway pairs a private remote. `%dispatch` talks to enrolled machines.

**Paperclip's contract.** A Linear-like React board, mobile web, command palette, experimental Slack/email/Speko, Tailscale HTTPS previews for workspace dev servers. The README even lists "manage your autonomous businesses from your phone" as a target.

**Miss.** Keyboard-first supervision of *this* coding fleet (leader-mode, bang-mode, deck splits, pager) does not exist in Paperclip. You would supervise Paperclip in a browser and, in the hybrid, still open `sase tui` for landing. Dropping the TUI without a hybrid means dropping the place where Patches, stitches, instruction readout, and gate answers currently live together.

### 8. AXE, service host, and git-lifecycle automation

**Why it is high value.** The scheduler proc runs hooks, mentors, workflow checks, comments, cleanup, digests. The service host keeps that alive across TUI exits. Linux systemd scopes bound agent-child processes so leaked loops die with the runner (`docs/contribute/architecture.md`).

**Paperclip's contract.** Routines with cron/webhook/API triggers, each creating a tracked issue. Plugin job scheduling. Watchdogs. Activity log.

**Miss.** Routines cover "every morning, file a report." They do not cover "when this Patch's PR is commented, run the mentor macro against the right workspace." Mentors, external-PR mirroring, and file-hook templates (`research-highlights`) are SASE-specific glue.

### 9. Required Rust core and feature-flag discipline

**Why it is high value.** Shared backend behavior lives in `sase-core` with no Python fallback (`decisions:rust-core-required`). Feature flags keep old branches reachable. That is how SASE keeps TUI, CLI, and editor views of beads/notifications/launch admission consistent.

**Paperclip's contract.** Node/TypeScript server, Drizzle/Postgres, a separate Rust `paperclip-runner` for sandboxed execution. Feature flags exist (experimental catalog) but they gate product experiments, not a multi-frontend domain core.

**Miss.** Irrelevant if you stop using SASE. Fatal if you expect Paperclip plugins to reproduce bead reduction, launch admission, and notification rows with the same invariants. That work stays in sase-core.

## What Paperclip would add (so the miss list is not the whole story)

A fair migration picture includes the SASE gaps Paperclip already fills:

- **Dollar budgets with a hard stop.** 80% warning, 100% auto-pause, scoped to company/agent/project. SASE has usage windows and runner-slot weights (`docs/reference/runner-slots.md`); it does not pause an employee at a dollar cap. Paperclip itself warns that enforcement uses *recorded* spend, so in-flight work can overshoot (README).
- **Org chart as the coordination model.** Reporting lines, titles, delegation, hire approvals. SASE clans/tribes/hoods group *launches*, not employees.
- **Multi-human board.** Owner/Admin/Operator/Viewer, private tasks and projects, invite flows. SASE is a single-operator toolkit with Telegram/mobile extras.
- **Skill Studio and Skills Store.** Version history, restore, saved tests. Stronger than SASE macros as a skill *product* (macros remain stronger as a *launch language*).
- **Sandbox providers and egress policy.** SASE runs on the trusted machine. Paperclip can put a task in Daytona/E2B/K8s with deny-by-default network.
- **Company portability.** Export/import zip bundles of agents, skills, optional projects and tasks.
- **Web/mobile operator UX** for people who do not live in a terminal.

Those are reasons to *add* Paperclip, especially for non-coding companies. They are weaker reasons to *delete* SASE's SWE host.

## Data you would have to move (if you insist on a cutover)

| SASE store | Naive Paperclip landing | Loss |
| --- | --- | --- |
| Beads (events + JSONL in git) | Tasks + blockers | IDs, task types, stranded escalation, flag-bead lifecycle, git sync |
| Goals (hidden-clone event ledger) | Company/project goals | Person-owned outcome records, host-bind-before-spawn |
| Plans / research sidecars | Task documents / attachments | `plan:` / `research:` refs, Highlights PDF hooks, swarm drafts |
| Patches + stitches | Review stage + GitHub PRs as work products | Host provenance, stitch IDs, mentor sections |
| `sase/memory/` webs | Skills + experimental memory MCP | Core vs reference vs roster-on-demand, audited reads |
| `~/.sase/projects/*.sase` | Paperclip projects + repos | Workspace registry, linked-repo inventory |
| AXE jobs | Routines | Mentor/PR/file-hook coupling |
| Gate bundles | Questions / approvals | Command-backed hashed argv, TUI/Telegram parity |
| Agent artifacts / chats | Heartbeat run transcripts | Instruction manifests, host-completion verdicts |

Company import/export will not read a SASE project spec. Any cutover is a manual or scripted copy, then a period where both stores claim to be source of truth.

## Recommendation

1. **Do not replace `sase run` with Paperclip's grok-local / claude-local / codex-local adapters** for repositories you currently land through SASE. That swap drops host-owned commits, instruction bundles, and numbered workspaces in one step.
2. **Do run Paperclip as a side control plane** if you want org-chart employees, dollar caps, or standing non-coding companies. Phase 0 in the sequence above is cheap and reversible.
3. **If orchestration itself should move,** implement Option 1: a process-adapter SWE employee whose heartbeat waits on SASE host completion. Keep the TUI. Let Paperclip own assignment, budget, and review *of the task*; let SASE own assignment, budget, and review *of the diff*.
4. **Revisit a Paperclip-only coding cutover only after** isolated workspaces are on by default for your instance, you have a written substitute for stitches, and you have accepted that memory webs become skills plus optional MCP memory. None of those three is true on the pins above.

The sentence that survives the evidence:

> Paperclip can become the company board. It cannot become SASE's git host, instruction compiler, or TUI without a hybrid, because those are the features Paperclip's product stance leaves to the agent runtime — and SASE *is* that runtime, with opinions Paperclip adapters do not share.

## Uncertainties

- Isolated-workspace UI: public docs describe a full Workspaces screen behind Settings → Experimental; `doc/experimental/issue-worktree-support.md` in this checkout still says the UI is "intentionally not shipping." Feature-catalog defaults (both flags off) are the conservative fact. Treat isolation as opt-in.
- Process-adapter + detached `sase run`: the wrapper is inferred from both codebases; nobody in this draft implemented or tested it.
- Paperclip budget hard-stops versus in-flight SASE finalizers: README says recorded spend can lag. A hybrid must define whether a 100% pause is allowed to interrupt `/sase_final`.
- Cloud Paperclip (waitlist) versus local-only: this draft assumes self-host. A hosted control plane would change the data-boundary story for beads and memory.
- No matched coding workload was run, so this is a feature-and-architecture comparison, not a speed or quality claim.

## Sources

- Paperclip site: [paperclip.ing](https://paperclip.ing/), [product](https://paperclip.ing/product/), [heartbeats](https://paperclip.ing/product/heartbeats/), [llms.txt](https://paperclip.ing/llms.txt)
- Paperclip docs: [five-minute path](https://docs.paperclip.ing/guides/getting-started/five-minute-path/), [execution workspaces](https://docs.paperclip.ing/guides/projects-workflow/workspaces/)
- Paperclip repo (`5ba5531ec7`): `README.md`, `doc/PRODUCT.md`, `doc/GOAL.md`, `ROADMAP.md`, `AGENTS.md`, `packages/shared/src/feature-catalog.ts`, `packages/adapters/grok-local/`, `server/src/adapters/process/execute.ts`, `doc/connections/MEMORY.md`, `doc/experimental/issue-worktree-support.md`, `tests/restart-chaos/README.md`
- SASE docs (`a83f10217f`): `docs/index.md`, `docs/contribute/architecture.md`, `docs/reference/agents/workspaces.md`, `docs/reference/agents/host-completion.md`, `docs/reference/vcs/commit-workflows.md`, `docs/reference/memory/instruction-bundles.md`, `docs/reference/automation/monitors.md`, `docs/reference/automation/notification-gates.md`, `docs/reference/work-units/beads.md`, `docs/reference/work-units/patches.md`, `docs/reference/macros/index.md`, `docs/reference/integrations/plugins.md`, `docs/reference/integrations/remote-dispatch.md`, `docs/reference/tui/index.md`, `docs/reference/runner-slots.md`
- SASE decisions (audited reads): `single-turn-agents`, `adapters-normalize-harnesses`, `host-owned-completion`, `gates-never-block`, `handoffs-end-through-host-completion`, `instructions-per-invocation`, `helpers-return-roots-declare`, `goal-ledger`, `goals-host-binds`, `rust-core-required`
