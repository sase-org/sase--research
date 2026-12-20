# How similar is sase to Paperclip, and which projects are more similar?

> **Research query:** Help me determine how similar sase is to Paperclip. Also find any
> other tools or GitHub projects that are even more similar to sase. Give Paperclip and
> every other project worth flagging a similarity score between 1 and 10.

_Researcher: cld · 2026-12-20 · sase pin `31a0164cc4` (v0.19.0) · Paperclip pin
`1da59af4f3` (2026-12-20). All other pins are in [Appendix B](#appendix-b--sources-and-pins)._

## Bottom line

- **Paperclip scores 4 out of 10 (4.2).** It matches a lot of what sase does,
  scoring 6.3 out of 10 on mechanics. Like sase, it drives several vendors' headless
  coding CLIs, runs each agent wake as one bounded run, tracks issues with blockers,
  schedules routines, and keeps run and cost records. But it is built for a different
  person and job. It is a company control plane for org charts of agent "employees",
  run from a web and mobile board, with issues in Postgres. Its agents do their own git
  work, and there is no prompt language (its README says "Not a prompt manager").
  sase is one developer's terminal cockpit for software work that the host lands.
- **About ten projects are more similar to sase than Paperclip is.** None is a clone.
  - **Atlas ADE scores 8 (7.9).** It shares sase's philosophy most closely: the host
    commits and lands, records live in git, rulings work like decision records,
    questions never stall the board, and it has a terminal cockpit over the same
    provider set. Caveat: it has been public for five weeks and has 27 stars.
  - **A group scores 6 (5.5–6.4):** YYLO, Gas City and Gas Town (Steve Yegge's
    projects, built on the same beads idea sase borrowed), Ordewell, AWS's CLI Agent
    Orchestrator, ai-devkit, NEEDLE, Claude Code's own native multi-agent features,
    Archon, and maister.
- **No project has sase's full combination.** That combination is: an inline
  macro-and-directive prompt language, frozen per-invocation instruction bundles built
  from curated memory webs, single-turn agents whose long commands go to monitors, and
  host-owned multi-repo landing from agent declarations. Each piece has a nearest
  analog somewhere ([see below](#what-still-sets-sase-apart)), but no one project has
  more than three of the four.
- **The field has converged.** Most serious tools now have multi-CLI adapters,
  worktree isolation, schedules, and mobile or chat control, so feature overlap alone
  overstates similarity. Treating "who it is for and where work state lives" as a
  separate axis is what separates Paperclip at 4 from Atlas ADE at 8.

## Scoreboard

The score is the computed value rounded half up; the decimal is shown for ordering.
"Mechanics" measures how much of sase's machinery a project has. "Design centre"
measures whether it is built the way sase is: for one developer, terminal-first, with
work state in git. The [method section](#how-the-scores-work) explains both.

| Rank | Project | Score | Computed | Mechanics | Design centre | What it is, in one line | Scale |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | [Atlas ADE](#atlas-ade--8) | **8** | 7.9 | 7.9 | 1.00 | Deterministic conductor moves each "card" through worktree → build → review → test → land; the driver commits | 27★, created 2026-11-16 |
| 2 | [YYLO](#yylo--6) | **6** | 6.4 | 6.8 | 0.83 | CLI harness over Pi/Antigravity/Claude Code/Codex with a git-native Ledger and `##ID` prompt references | 69★, 2,574 commits |
| 3 | [Gas City](#gas-city-and-gas-town--6) | **6** | 6.3 | 7.9 | 0.50 | Gas Town's successor: orchestrator-run formula graphs over beads, orders, packs, any provider | 1,681★ |
| 4 | [Ordewell](#ordewell--6) | **6** | 6.1 | 6.6 | 0.83 | Goal → editable task graph, each task on its own runner/model in a worktree, landed on evidence | 233★ |
| 5 | [Gas Town](#gas-city-and-gas-town--6) | **6** | 6.1 | 6.6 | 0.83 | Mayor, polecats, beads, convoys, Refinery merge queue, tmux plus `gt feed` TUI | 19,159★ |
| 6 | [AWS CLI Agent Orchestrator](#aws-cli-agent-orchestrator-cao--6) | **6** | 5.9 | 7.4 | 0.50 | Local server plus Rust TUI; supervisor delegates to 16+ provider CLIs in tmux | 1,989★ |
| 7 | [ai-devkit](#ai-devkit--6) | **6** | 5.9 | 6.3 | 0.83 | One config across agent CLIs, tmux-backed TUI console, SQLite memory, Telegram channel | 1,683★ |
| 8 | [NEEDLE](#needle--6) | **6** | 5.9 | 6.3 | 0.83 | Headless workers claim beads atomically and dispatch them to CLIs through an outcome state machine | 33★ |
| 9 | [Claude Code (native)](#claude-codes-native-multi-agent-features--6) | **6** | 5.7 | 6.6 | 0.67 | Agent view, teams, workflows, routines, channels, all on one vendor | first-party |
| 10 | [Archon](#archon--6) | **6** | 5.6 | 7.6 | 0.33 | YAML DAG workflow engine with approvals, triggers, worktrees, and cross-provider model aliases | 24,164★ |
| 11 | [maister](#maister--6) | **6** | 5.5 | 9.2 | 0.00 | Team web platform: supervisor owns git publication; wait nodes free slots; consensus nodes | 11★, 3,953 commits |
| 12 | House Party Protocol | 5 | 5.0 | 5.8 | 0.67 | Lanes, dependency waves, cross-model councils, evidence-bound "done" | 10★ |
| 13 | agent-deck | 5 | 4.8 | 5.5 | 0.67 | Multi-harness TUI with conductor agent, standing orders, Telegram/Slack | 1,427★ |
| 14 | Software Factory | 5 | 4.7 | 7.9 | 0.00 | Team platform: sandboxed agents without write credentials, an effector lands PRs | 132★ |
| 15 | ruflo (ex-claude-flow) | 4 | 4.4 | 5.5 | 0.50 | Plugin swarm bundle that runs inside Claude Code | 84,808★ |
| 16 | **Paperclip** | **4** | **4.2** | **6.3** | **0.17** | **Company control plane: org-chart agents wake on heartbeats to work tickets** | **123,260★** |
| 17 | Rudder | 4 | 4.2 | 6.3 | 0.17 | Fork of early Paperclip, with goals, budgets, and feedback-to-skills | 302★ |
| 18 | Ivy Tendril | 4 | 4.2 | 6.3 | 0.17 | Desktop app: plan → worktree job → verify → PR, multi-provider profiles | 209★ |
| 19 | Multica | 4 | 3.9 | 6.6 | 0.00 | Team issue board where agents are assignees, with autopilots and channels | 61,044★ |
| 20 | Agent Orchestrator (Composio → Orchestrator.inc) | 4 | 3.8 | 5.8 | 0.17 | Desktop/mobile fleet manager that follows each PR through CI and review | 16,036★ |
| 21 | Codex app / cloud | 4 | 3.6 | 5.0 | 0.33 | OpenAI-only parallel chats in worktrees, plus automations | first-party |
| 22 | Vibe Kanban | 4 | 3.5 | 4.7 | 0.33 | Web kanban of agent workspaces; community-maintained since the April 2026 shutdown | 29,062★ |
| 23 | Conductor | 3 | 3.1 | 4.2 | 0.33 | Mac worktree-per-agent app; acquired by Meta 2026-11-04, cloud shut down | closed |
| 24 | OpenAI Symphony | 3 | 2.6 | 3.9 | 0.17 | Spec plus Elixir daemon: one Codex run per tracker issue | 28,556★ |
| 25 | Claude Squad | 2 | 2.2 | 2.6 | 0.67 | tmux + worktree TUI for parallel agent sessions | 9,002★ |

For calibration, sase itself scores 10 by construction. Its GitHub repo has 6 stars, so
every open-source project in this table is ahead of it on adoption.

## How the scores work

I scored each project against twelve sase pillars plus two "design centre" questions.
Each answer is ● yes (1), ◐ partial (0.5), or ○ no (0). The full matrix is in
[Appendix A](#appendix-a--full-scoring-matrix).

**Mechanics: eleven pillars, weighted.** Pillars that define sase's identity count
double (×2). Pillars that most of the category now shares count once (×1).

| # | Pillar | Weight | "Yes" means |
|---|---|---:|---|
| P1 | Multi-provider adapters | 2 | Three or more vendors' CLIs, with the model chosen per task or per prompt (per-agent config only earns ◐) |
| P2 | Per-agent isolation | 1 | Each agent gets its own checkout, worktree, or sandbox by default |
| P4 | Git-native work tracking | 2 | A versioned, beads-like issue graph with dependencies (a database or SaaS tracker earns ◐) |
| P5 | Prompt/workflow language | 2 | A reusable prompt library *and* a multi-step workflow language with control flow |
| P6 | Host-owned landing | 2 | The orchestrator, not the agent, creates the commits or PRs by design (an orchestrator-owned merge queue or PR step earns ◐) |
| P7 | Turn-level continuation | 2 | Bounded headless runs, continuation that is mechanical, and human waits that never hold a runner |
| P8 | Durable memory/instructions | 2 | Curated memory beyond AGENTS.md (notes, decisions, lessons) delivered to agents |
| P9 | Scheduler/automation | 1 | Cron plus event triggers |
| P10 | Remote/chat ops | 1 | A chat bridge or mobile app, plus dispatch to remote machines |
| P11 | Multi-model fan-out | 1 | One prompt sent to several models or a council, with a synthesis step |
| P12 | Evidence/audit | 1 | Run records, artifacts, and usage or cost tracking |

`Mechanics = 1 + 9 × (weighted sum ÷ 17)`.

**Design centre: three questions.** D1: is it built for one developer, rather than a
team or company? D2 (P3 above): is the terminal the primary surface, with a TUI or CLI
cockpit? D3: does work state live in git or text records? The design centre is the
mean of the three, from 0 to 1.

**Combination.** `Computed = Mechanics × (0.6 + 0.4 × design centre)`. A project with
every sase mechanism but the opposite design centre therefore tops out at 6. The
discount exists because, by December 2026, most tools have the mechanisms; what
separates them is the kind of product they are.

**Evidence.** I verified Paperclip, Gas Town, and Gas City myself in fresh checkouts.
For the other 19 open-source projects, helper agents read each repo through
`sase repo open`. I re-checked the claims that set the top scores: Atlas ADE's
driver-commits and default-and-deadline questions (`ARCHITECTURE.md:296-336`), maister's
supervisor-owned git and slot-freeing waits (`README.md:78-82`,
`site-docs/guides/flow-waits-and-ci.md:6-10`), CAO's provider list, Ordewell's
WorktreeIsolation landing (`docs/adr/isolation/0013-worktree-isolation.md:20-34`),
YYLO's Ledger and `##ID` references (`README.md:13-17,124-134`), and NEEDLE's rejection
of worktrees (`docs/adr/015-*.md:26-30`). Conductor, Claude Code, and Codex are
closed or first-party, so their scores rest on web documentation only. Expect about ±1
point of rater noise on any single score; the ordering of the top and bottom thirds is
more robust than adjacent ranks.

## sase vs. Paperclip

Paperclip at `1da59af4f3` (2026-12-20): 123,260 stars, 20.6k forks, about 6.9k open
issues, MIT, TypeScript (a Node.js server and React UI), created 2026-03-02. Its tagline
is "the app people use to manage AI agents for work", and its banner reads "Manage
business goals, not pull requests." This agrees with the earlier
[sase → Paperclip migration report](sase_to_paperclip_migration/sase_to_paperclip_migration.md)
(2026-12-17). I re-checked its key facts at today's pin, and two things have changed
since then (noted below).

### Where they line up (mechanics 6.3)

| sase | Paperclip analog | Fit |
|---|---|---|
| Provider adapters for 7 CLIs | `packages/adapters/`: claude-local, codex-local, cursor-local/cloud, gemini-local, grok-local, hermes(+gateway), kimi-local, openclaw-gateway, opencode-local, pi-local, plus process/HTTP/external adapters | ◐: wide, but chosen per *agent*, and there is no Muse Code or Qwen adapter |
| Single-turn agents; continuation is mechanical | Heartbeat: one bounded headless run per wake; on a wait the agent records the blocker and exits; a later wake resumes the session | ●: the clearest convergence between the two |
| Beads, plans, epics | Issues with parent/goal links, first-class blocker dependencies, plan documents with revisions, plan decomposition into child issues | ◐: rich, but stored in a database rather than git |
| AXE scheduler | Routines with cron, webhook, and API triggers; each run creates a tracked issue | ● |
| Gates and plan approval | Review/approval stages, approval-bound plan confirmations, budget hard-stops | ◐: approvals hold the *task*, not a runner |
| Telegram, mobile gateway, `%dispatch` | Responsive mobile web, `--bind tailnet`, SSH/sandbox environments, experimental Slack/Discord/Telegram connectors | ● |
| Artifacts, ToolRuns, usage stats | Work products, artifacts with anchored comments, activity log, cost per company/agent/project/goal/issue/model | ● |
| Memory and instruction bundles | Per-agent AGENTS.md, Skill Studio with evals and version restore, runtime skill injection | ◐ |

### Where they differ (design centre 0.17)

- **Who it is for.** Paperclip models a *company*: org charts, titles, reporting lines,
  multi-human RBAC, multi-organization deployments, and "hire" approvals. sase models
  *one developer* supervising agent turns. Solo operators do use Paperclip (its README
  mentions "20 simultaneous Claude Code terminals"), so D1 earns ◐.
- **Surface.** Paperclip is web-first and mobile-ready, with no TUI; its CLI and SDK
  are scripting surfaces. sase is a keyboard TUI plus CLI.
- **Where state lives.** Paperclip keeps state in embedded Postgres. sase keeps beads,
  plans, memory, and research in git sidecars.
- **Landing.** By default a Paperclip agent runs `git`/`gh` itself, and claude-local
  defaults `dangerouslySkipPermissions` to true
  (`packages/adapters/claude-local/src/server/execute.ts:457`); review stages govern acceptance of the
  *task*. In sase the agent declares and the host commits.
- **Prompt language.** Paperclip's README says "Not a prompt manager. Agents bring
  their own prompts, models, and runtimes." It shipped and then removed two
  workflow-layer experiments this quarter (Pipelines and Cases, per the migration
  report). In sase, 95% of typed prompts use a macro.
- **Isolation.** `enableIsolatedWorkspaces` and `enableIsolatedWorkspacesByDefault`
  are still feature flags (`packages/shared/src/feature-catalog.ts:77-98`) and cover
  one repo per worktree. sase has numbered full clones plus linked and sidecar repos.

### What moved since the 2026-12-17 report

- **A host-mediated PR path, 2026-12-19.** Commit `20289787cb` adds a
  controller-mediated `propose_pull_request` tool for `low_trust_review` agents. The
  controller runs deterministic safety checks on the diff, pushes only to `low-trust/*`
  branches, and opens Draft PRs with provenance, so no GitHub credential reaches the
  sandbox. This is the first piece of sase-style host-owned landing in Paperclip, and
  it is why P6 earns ◐ rather than ○. It is scoped to the low-trust preset; ordinary
  agents still push for themselves.
- **Ongoing churn.** Recent `feat` commits are mostly connectors, Decisions-page UX,
  and native-runner tool binding. Nothing moves Paperclip toward a terminal surface or
  git-native tracking.

**Verdict: 4/10.** Paperclip shares sase's execution contract (bounded headless runs,
mechanical continuation, asynchronous approvals) and much of its supporting machinery.
On the axes that make sase *sase* it sits at the opposite pole: per-prompt control,
host-owned landing, git as the record, and a terminal cockpit for one developer. This
matches the migration report's finding that the two "occupy different layers".

## Projects more similar than Paperclip

### Atlas ADE — 8

[The-Anthropocene/atlas-ade](https://github.com/The-Anthropocene/atlas-ade) is pinned at
`9a9ae32` (2026-12-14). It is MIT-licensed, written in stdlib Python, and has 27 stars.
It was created on 2026-11-16 after private development, and each release lands as one
commit. It calls itself a "meta-harness". A deterministic conductor moves each *card*
through five stages (lane, build, review, test, land) and wakes a model only when a
judgement is needed.

**Why it scores highest.** It is the only project that matches sase's *philosophy*
across the board:

- **The host lands.** "The driver commits" (`ARCHITECTURE.md:300`). Landing is "the one
  door to trunk", with a single locked runway. `ade push` is the only push and refuses
  non-fast-forwards. A `pr` mode opens PRs for protected trunks. This is the closest
  analog anywhere to `decisions:host-owned-completion`.
- **Records live in git.** Cards and decisions live on a git `ade-records` branch that
  merges and is never rewritten.
- **Rulings work like decision records.** Rulings attach to governed paths, are put in
  front of any agent touching those paths, carry review dates, and are kept or retired
  with a reason. Counted budgets cap how many rulings the rule book holds.
- **Questions never stall the board.** Every question carries a recommendation, a
  default, and a deadline, so "silence never stalls the board"
  (`ARCHITECTURE.md:296-298`). This is close to `decisions:gates-never-block`.
- **Same provider set, terminal-first.** It supports Claude Code, Codex, OpenCode, Pi,
  Grok Build, and Antigravity, with per-role engine, model, and effort. `ade cockpit`
  is its terminal cockpit.

**What it lacks.** It has no scheduler and no notifications, both deliberately out of
scope (`ARCHITECTURE.md:177`). There is no card dependency graph, no prompt-macro
language, and no multi-model fan-out beyond opposite-engine review. It also caps itself
at 20k lines, enforced by `ade budget`. Treat it as a design sibling to study, not a
competitor: it is very new and tiny.

### YYLO — 6

[yylo-dev/yylo](https://github.com/yylo-dev/yylo) is pinned at `6fe20ae3`
(2026-12-18). It is MIT-licensed TypeScript with 69 stars and 2,574 commits. It is a CLI
harness over the official Pi, Antigravity, Claude Code, and Codex runtimes, used with
your own subscriptions.

- **Shared with sase.** YYLO Ledger is "an independent Git-native store for tasks,
  wikis, workflows, and artifacts". Writing `##ID` or `##slug` *inside a prompt* pulls
  in bounded Ledger context. It is the only project outside sase where I found an inline
  prompt reference to *tracked work records*; skill invocations such as Codex's
  `$skill-name` are more common. It also has model shortcuts and aliases (`:opus`), YAML workflows
  (`yylo loop`), and an advanced mode in which a metadata controller hands out task
  worktrees and lands them with a deterministic native-git `yy merge land`.
- **Lacks.** The agent still commits in its worktree. There is no scheduler and no
  monitor or gate machinery. The surface is terminal plus a `yylo web` UI.

### Gas City and Gas Town — 6

This is Steve Yegge's lineage, and the most important comparison historically: sase's
README credits Yegge's beads, and Gas Town is the orchestrator built on them. The
[May 2026 comparison](../202605/sase_vs_gastown.md) is now stale on both sides.

- **Gas Town** ([gastownhall/gastown](https://github.com/gastownhall/gastown)) is pinned
  at `c781c120` (2026-12-17, v1.2.1). It is MIT-licensed Go with 19,159 stars. It
  provides a Mayor coordinator, polecat workers (persistent identity, ephemeral
  sessions, a git worktree each), beads (in Dolt), convoys (with `mountain` convoys for
  epic-scale work), molecules and formulas, the Witness/Deacon/Dogs watchdogs, mail,
  handoffs, a Refinery Bors-style merge queue, and a `gt feed` three-panel TUI. Its
  README now opens with a banner that tells users to run Gas Town inside Gas City.
- **Gas City** ([gastownhall/gascity](https://github.com/gastownhall/gascity)) is pinned
  at `9441a5423` (2026-12-20, v1.5.3). It is MIT-licensed Go with 1,681 stars, stewarded
  by Gas City, Inc. It describes itself as "the open-source platform for building
  software factories from teams of coding agents". The orchestrator hardcodes zero
  roles, and all of Gas Town's roles become a "Gastown pack". Its primitives:
  - **Formulas** (TOML; v2 compiles to an orchestrator-run graph with
    check/retry/drain/loop/vars/extends).
  - **Beads**: every formula step materializes as a bead.
  - **Orders**: exec or formula orders on schedules or events.
  - **Packs**: shareable agents, formulas, and orders.
  - **Providers and runtimes**: `gc sling <rig>/<provider>` chooses Claude, Codex,
    Gemini, Kiro, OpenCode, Copilot, Grok, Pi, and others per task, over tmux,
    subprocess, ACP, or Kubernetes.
  - **A web dashboard**, but no TUI.

**Shared with sase.** Gas City has the strongest overlap with sase's *work model*: a
bead graph as the durable record, workflows that materialize into tracked work, an
orchestrator that owns lifecycle and reconciliation, schedules, and per-task provider
choice. "Sessions crash and recycle, but the work persists" is close to sase's
single-turn stance.

**Lacks.** Agents commit their own work, and the Refinery is a merge step, not
host-owned completion. There is no curated memory or decision layer beyond prompt
templates and `gc prime`. Neither project has inline prompt macros, and neither uses
numbered full clones.

The two score the same for different reasons. Gas City has stronger mechanics (7.9),
while Gas Town is closer in design centre: one developer, terminal and tmux first.
**If you study only one project from this report, study Gas City.**

### Ordewell — 6

[ordewell/ordewell](https://github.com/ordewell/ordewell) is pinned at `7d697b0dc`
(2026-12-19). It is Apache-2.0 TypeScript with 233 stars, created 2026-07-31. A
read-only planner turns a goal into an editable plan of dependent tasks.

- **Shared with sase.** Each task carries its own runner, model, and effort, and
  Claude Code, Codex, OpenCode, and about 11 more are supported. Each task runs in a
  worktree with an integration branch per run, and multi-repo workspaces are
  supported. A core `WorktreeIsolation` module "owns every git and filesystem
  operation" and lands work only after an evidence-based verdict. Ordewell writes the
  commits, with a `Planned-with: Ordewell` trailer. It has a first-class TUI. When a
  provider hits a usage limit, it carries the task over to another runner. The planner
  keeps an append-only decision record.
- **Lacks.** Plans are session-scoped JSON, not a durable git backlog. There is no
  scheduler, no chat ops, no PR lifecycle tracking, and no cross-session memory.

### AWS CLI Agent Orchestrator (CAO) — 6

[awslabs/cli-agent-orchestrator](https://github.com/awslabs/cli-agent-orchestrator) is
pinned at `e39ca0f3` (2026-12-20). It is Apache-2.0 Python with a Rust TUI and 1,989
stars.

- **Shared with sase.** It has the broadest provider list after sase itself, including
  antigravity_cli, qwen_cli, grok_cli, kiro, codex, opencode, and claude_code. It
  offers a `cao-tui` front door, Python workflow scripts with fan-out and a resume
  journal, and five-scope memory with a self-learning loop that promotes lessons into
  instructions. `cao schedule` runs cron flows. A plan-approval gate refuses unapproved
  workflow runs. Its PR-review panel (two reviewers, two voters, an adjudicator) is
  close to sase's research swarms.
- **Lacks.** The work model centres on a supervisor agent, with long-lived tmux
  sessions. Tracking is a SQLite backlog. The host does not own commits.

### ai-devkit — 6

[codeaholicguy/ai-devkit](https://github.com/codeaholicguy/ai-devkit) is pinned at
`8de819fd` (2026-12-20). It is Apache-2.0 TypeScript with 1,683 stars.

- **Shared with sase.** It is the best match on the single-developer terminal cockpit.
  `agent console` is a TUI, and `agent start --type` covers Claude, Codex, Gemini, Grok
  Build, OpenCode, Pi, Copilot, Kiro, Devin, Muse Code, and the Antigravity CLI. It also
  has SQLite memory over MCP and CLI, `channel start telegram`, durable headless agents
  owned by a daemon, and a "distill" artifact handed to successor sessions.
- **Lacks.** Agents commit through a skill. There is no dependency-tracked work graph
  and no scheduler.

### NEEDLE — 6

[jedarden/NEEDLE](https://github.com/jedarden/NEEDLE) is pinned at `23fdca1e`
(2026-12-20). It is MIT-licensed Rust with 33 stars; the GitHub repo mirrors a Forgejo
source of truth.

- **Shared with sase.** It is the most *beads-native* candidate. Headless workers
  claim beads atomically and dispatch each to Claude Code, OpenCode, Codex, or Aider.
  Every exit outcome is routed through a deterministic state machine, which is close
  to sase's single-turn model. Its escalation ladder (retry → decompose → quarantine →
  analysis → human) parallels `decisions:below-floor-strands-escalate`. A
  content-addressed ContextManifest per attempt parallels sase's instruction manifests,
  and evidence-gated reflection turns observations into lessons and then policy.
- **Lacks.** It deliberately rejects per-worker isolation (ADR-015). Agents commit and
  push. There is no prompt language and no TUI in the core repo.

### Claude Code's native multi-agent features — 6

These are first-party and evidenced from web docs only. They include agent view
(`claude agents`, with a supervisor daemon), agent teams (experimental), skills,
`/workflows`, routines and scheduled tasks, Remote Control and channels
(Telegram/Discord/iMessage), `/batch` fan-out to worktree subagents, and auto memory.

- **Shared with sase.** It ticks most baseline boxes from inside the harness that sase
  already drives.
- **Lacks.** It is single-vendor (P1 ○), and agents commit and push for themselves
  (P6 ○). These are exactly the two pillars sase was built to add. This is the
  "substrate is catching up" risk rather than a competitor to switch to.

### Archon — 6

[coleam00/Archon](https://github.com/coleam00/Archon) is pinned at `99f1610d0`
(2026-12-19). It is MIT-licensed TypeScript with 24,164 stars; the current codebase is
a rewrite of the earlier Python RAG app.

- **Shared with sase.** It has the most complete workflow language in this set: a YAML
  DAG with `depends_on`, `loop.until_bash`, approval waits, `when`, `include`, child
  workflows, and `fan_out`. Cross-provider model tiers with `@aliases` are the nearest
  analog to sase's size aliases. Approval waits become attention items that a separate
  continuation host resumes, so a human never blocks a process. It also has schedule,
  GitHub-event, and webhook triggers, a Slack plugin, and per-run cost and event logs.
- **Lacks.** It is a deterministic workflow engine with a web console. Work is tracked
  in GitHub issues, and an agent node opens the PR.

### maister — 6

[maister-dev/maister](https://github.com/maister-dev/maister) is pinned at `13e11e1c7`
(2026-12-18). It is MIT-licensed TypeScript with 11 stars and 3,953 commits. Scored on
mechanics alone, maister is the closest project to sase: 9.2, the highest in this
report.

- **Shared with sase.**
  - The supervisor "prepares the worktree and handles Git publication".
  - A `wait` node "keeps its Git working copy and frees its execution slot and agent
    process" until CI or the PR resolves, which is nearly sase's monitor and gate
    contract.
  - `consensus` nodes take participants plus a synthesizer, which resembles a research
    swarm.
  - It has cron and event triggers, persistent markdown memory, and multi-host
    supervisors.
- **Lacks.** It is the opposite design centre: a multi-tenant Next.js plus Postgres
  team platform with RBAC and Product/Engineering views, and no terminal-first
  surface. Its score drops from 9.2 to 5.5, which rounds up to 6.

### Close behind (5): House Party Protocol, agent-deck, Software Factory

- **[House Party Protocol](https://github.com/rusharlabs/house-party-protocol)** (10★,
  stdlib Python). Lanes are worktrees, specs compile into dependency waves, a
  `/deliberate` council spans at least two model families, and "done" is bound to
  evidence. It is a verification layer under other orchestrators, closest to sase's
  clan waves and research swarms.
- **[agent-deck](https://github.com/asheshgoplani/agent-deck)** (1,427★, Go). It has a
  terminal-first multi-harness TUI (including Muse and Antigravity), a conductor agent
  that reports over Telegram, Slack, or Discord, and timer-driven standing orders. It
  has no work tracker and no host landing.
- **[Software Factory](https://github.com/agentrail-co/software-factory)** (132★). Its
  agents have "zero write credentials"; offline gates re-verify each change, a human
  approves the exact SHA, and an isolated effector opens or merges the PR. That is the
  strongest host-owned landing outside sase, Atlas ADE, and maister, but it sits in a
  team governance web platform.

## As similar as Paperclip, or less

| Project | Score | Why not higher |
|---|---:|---|
| ruflo | 4 | Lives *inside* Claude Code as a plugin bundle; not an external multi-CLI host; no landing or turn model |
| Rudder | 4 | An early-Paperclip fork, so it scores like Paperclip (same heartbeat model, DB-backed issues, desktop board) |
| Ivy Tendril | 4 | Plan → worktree → verify → PR pipeline and profile aliases, but a GUI app with plans in a home folder, not git |
| Multica | 4 | Team board where agents are issue assignees; its own comparison page places Beads, Conductor, and Claude Squad in a separate "one developer" niche |
| Agent Orchestrator (Composio → Orchestrator.inc) | 4 | Broad providers, PR/CI follow-through, mobile apps, but a GUI with no tracker, prompt language, or memory layer |
| Codex app / cloud | 4 | Worktrees and automations, but OpenAI-only and GUI-first |
| Vibe Kanban | 4 | Host auto-commits after each run and monitors PRs, but a web board on SQLite; the company shut down in April 2026 |
| Conductor | 3 | Mac worktree app with a PR flow; acquired by Meta on 2026-11-04, cloud shut down 2026-11-20 |
| OpenAI Symphony | 3 | One Codex run per Linear/GitHub issue; the agent lands its own PR; no tracker, memory, or prompt language |
| Claude Squad | 2 | Only the minimal core: parallel CLIs + worktrees + TUI |

**Considered but not scored.** These came from the curated lists
([andyrewlee/awesome-agent-orchestrators](https://github.com/andyrewlee/awesome-agent-orchestrators)
at `b01515a`, 2026-12-17, with about 400 entries; and
[kyrolabs/awesome-ade](https://github.com/kyrolabs/awesome-ade)). From their list
descriptions they would score at Claude Squad or Conductor level: herdr, Orca, Emdash,
Superset, Sculptor, Crystal/Nimbalyst, Coder mux, Agentbox, and Hub by Icons8
(Telegram dispatcher; worth a look for its single-task executors). Agent frameworks
such as CrewAI and LangGraph are a different category. [Beads](https://github.com/gastownhall/beads)
is a shared ancestor component rather than an orchestrator. I found no other project
that implements the *Agentic Software Engineering* paper's ACE/AEE vision under the
SASE name.

## What still sets sase apart

Every distinctive sase mechanism has a nearest analog in someone else's code, but none
of them has the bundle.

| sase mechanism | Nearest analog elsewhere | Gap |
|---|---|---|
| Inline macro and directive language (`#macro`, `%model`, `%wait`, `+project`) used in about 95% of prompts | YYLO `##ID` references; Archon/Gas City workflow files | I found no other project that composes control directives (model, wait, project) inside the prompt text |
| Host-owned completion from a `/sase_final` declaration, with ordered multi-repo commits and stitches | Atlas ADE driver-commits; Ordewell WorktreeIsolation; Software Factory effector; Paperclip's new low-trust PR tool | None accepts an agent *declaration* across several repos, or rejects dirty or protected paths before committing |
| Single-turn agents, monitors that wake a follow-up, gates that never hold a runner | Paperclip heartbeats; maister wait nodes; Archon continuation host; NEEDLE outcome state machine | Closest is maister; nobody hands an arbitrary long shell command to a monitor that survives the agent |
| Per-invocation instruction bundles from core/reference memory, memory webs, rosters on demand, audited reads | NEEDLE ContextManifest; Atlas ADE rulings; CAO five-scope memory; Paperclip Skill Studio | No one else separates always-loaded from on-demand memory, or audits each read |
| Git-native beads → plans → epics → phase beads → land agent | Gas City formulas over beads; NEEDLE beads; YYLO Ledger | Gas City is the only peer that ties a workflow language to a bead graph; none has plan tiers or a land agent |
| Typed artifact refs with immutable snapshots, and research swarms with lead synthesis | CAO adjudicated review panel; maister consensus nodes; HPP councils | No artifact registry with citable snapshots after the workspace is gone |
| Numbered full-clone workspaces with linked and sidecar repos opened through an audited protocol | Ordewell multi-repo groups; Vibe Kanban multi-repo workspaces | Everyone else uses worktrees, and none audits cross-repo access |

## Ideas worth borrowing

These are optional and not part of the score. Each is a concrete mechanism that a
higher-scoring peer has and sase lacks.

- **Atlas ADE:** a deadline and a default answer on non-critical questions; review
  dates on rulings, comparable to decision records; a "refusal codes must keep firing
  or be retired" budget.
- **maister:** a wait node that frees the agent slot until CI or a PR resolves, as a
  first-class workflow node rather than a monitor convention.
- **Gas City:** checking a run for drift against the formula it came from
  (`gc formula version-check`), and a city-level health patrol that reconciles desired
  and running sessions.
- **Ordewell:** usage-limit carry-over of a task to another provider. This fits
  sase's size-alias ladder.
- **Paperclip:** steer or interrupt a live turn; that verdict comes from the earlier
  migration report.

## Caveats

- **Rater judgement.** Any single score carries about ±1 point of rater noise. The ◐
  calls are judgement, and the rules above are mine, so other raters could set the
  thresholds differently.
- **Scale and maturity are not scored.** Similarity is about design, not adoption.
  Atlas ADE (27★), maister (11★), NEEDLE (33★), and House Party Protocol (10★) are
  tiny. Paperclip (123k★) and ruflo (85k★) are huge.
- **Fast-moving targets.** Paperclip has 1,683 reachable commits dated since
  2026-12-01, about 85 a day, and Gas City shipped v1.5.3 this week. Re-pin before
  quoting any row.
- **Web-only evidence.** Conductor, Claude Code, and Codex are scored from web
  documentation only; their internals were not inspected.
- **Delegated evidence.** Helper agents gathered the evidence for the 19 other open-source
  projects. I verified only the claims listed in the method section.

## Appendix A — full scoring matrix

The P and D columns are defined in [How the scores work](#how-the-scores-work): P1
multi-provider, P2 isolation, P3 terminal-first, P4 git-native tracking, P5
prompt/workflow language, P6 host-owned landing, P7 turn-level continuation, P8 memory,
P9 scheduler, P10 remote/chat, P11 multi-model fan-out, P12 evidence. D1 asks whether
it is built for one developer; D3 asks whether work state lives in git or text records.
P3 doubles as design-centre question D2.

| Project | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | P9 | P10 | P11 | P12 | D1 | D3 | Mechanics | Design centre | Computed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Atlas ADE | ● | ● | ● | ◐ | ◐ | ● | ● | ● | ◐ | ○ | ◐ | ● | ● | ● | 7.9 | 1.00 | 7.9 |
| YYLO | ● | ◐ | ◐ | ● | ● | ◐ | ◐ | ◐ | ○ | ◐ | ◐ | ◐ | ● | ● | 6.8 | 0.83 | 6.4 |
| Gas City | ● | ● | ◐ | ● | ● | ◐ | ◐ | ◐ | ● | ◐ | ◐ | ● | ◐ | ◐ | 7.9 | 0.50 | 6.3 |
| Ordewell | ● | ● | ● | ◐ | ◐ | ● | ◐ | ◐ | ○ | ◐ | ◐ | ◐ | ● | ◐ | 6.6 | 0.83 | 6.1 |
| Gas Town | ◐ | ● | ● | ● | ◐ | ◐ | ◐ | ◐ | ● | ◐ | ◐ | ◐ | ● | ◐ | 6.6 | 0.83 | 6.1 |
| AWS CAO | ● | ◐ | ● | ◐ | ● | ○ | ◐ | ● | ● | ◐ | ● | ● | ◐ | ○ | 7.4 | 0.50 | 5.9 |
| ai-devkit | ● | ◐ | ● | ◐ | ◐ | ○ | ◐ | ● | ◐ | ● | ◐ | ◐ | ● | ◐ | 6.3 | 0.83 | 5.9 |
| NEEDLE | ● | ○ | ◐ | ● | ○ | ○ | ● | ● | ◐ | ◐ | ○ | ● | ● | ● | 6.3 | 0.83 | 5.9 |
| Claude Code (native) | ○ | ● | ● | ◐ | ● | ○ | ◐ | ● | ● | ● | ● | ◐ | ● | ○ | 6.6 | 0.67 | 5.7 |
| Archon | ● | ● | ◐ | ○ | ● | ◐ | ● | ◐ | ● | ● | ◐ | ● | ◐ | ○ | 7.6 | 0.33 | 5.6 |
| maister | ● | ● | ○ | ◐ | ● | ● | ● | ● | ● | ◐ | ● | ● | ○ | ○ | 9.2 | 0.00 | 5.5 |
| House Party Protocol | ◐ | ● | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ○ | ○ | ● | ● | ● | ◐ | 5.8 | 0.67 | 5.0 |
| agent-deck | ● | ◐ | ● | ○ | ◐ | ○ | ◐ | ◐ | ● | ● | ◐ | ◐ | ● | ○ | 5.5 | 0.67 | 4.8 |
| Software Factory | ● | ● | ○ | ◐ | ◐ | ● | ◐ | ◐ | ● | ● | ● | ● | ○ | ○ | 7.9 | 0.00 | 4.7 |
| ruflo | ◐ | ◐ | ◐ | ◐ | ◐ | ○ | ○ | ● | ● | ◐ | ● | ◐ | ● | ○ | 5.5 | 0.50 | 4.4 |
| Rudder | ◐ | ◐ | ○ | ◐ | ◐ | ○ | ● | ● | ● | ◐ | ○ | ● | ◐ | ○ | 6.3 | 0.17 | 4.2 |
| Paperclip | ◐ | ◐ | ○ | ◐ | ○ | ◐ | ● | ◐ | ● | ● | ◐ | ● | ◐ | ○ | 6.3 | 0.17 | 4.2 |
| Ivy Tendril | ● | ● | ○ | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ○ | ● | ◐ | ○ | 6.3 | 0.17 | 4.2 |
| Multica | ◐ | ● | ○ | ◐ | ◐ | ◐ | ◐ | ◐ | ● | ● | ◐ | ● | ○ | ○ | 6.6 | 0.00 | 3.9 |
| Agent Orchestrator | ● | ● | ○ | ○ | ○ | ◐ | ◐ | ◐ | ● | ● | ◐ | ◐ | ◐ | ○ | 5.8 | 0.17 | 3.8 |
| Codex app/cloud | ○ | ● | ○ | ○ | ◐ | ◐ | ◐ | ◐ | ● | ◐ | ◐ | ◐ | ● | ○ | 5.0 | 0.33 | 3.6 |
| Vibe Kanban | ● | ● | ○ | ◐ | ○ | ◐ | ◐ | ○ | ○ | ◐ | ○ | ◐ | ● | ○ | 4.7 | 0.33 | 3.5 |
| Conductor | ● | ● | ○ | ○ | ○ | ◐ | ○ | ◐ | ◐ | ◐ | ○ | ○ | ● | ○ | 4.2 | 0.33 | 3.1 |
| OpenAI Symphony | ○ | ● | ◐ | ○ | ◐ | ○ | ◐ | ◐ | ◐ | ◐ | ○ | ◐ | ○ | ○ | 3.9 | 0.17 | 2.6 |
| Claude Squad | ◐ | ● | ● | ○ | ○ | ◐ | ○ | ○ | ○ | ○ | ○ | ○ | ● | ○ | 2.6 | 0.67 | 2.2 |

## Appendix B — sources and pins

**Repository checkouts**, opened through `sase repo open` on 2026-12-20. The pin is the
HEAD commit and its date; stars, license, and created date come from the GitHub API
metadata.

| Repo | Pin | Stars | License | Created |
|---|---|---:|---|---|
| paperclipai/paperclip | `1da59af4f3` 2026-12-20 | 123,260 | MIT | 2026-03-02 |
| gastownhall/gastown | `c781c120` 2026-12-17 (v1.2.1) | 19,159 | MIT | 2025-12-16 |
| gastownhall/gascity | `9441a5423` 2026-12-20 (v1.5.3) | 1,681 | MIT | 2026-02-22 |
| The-Anthropocene/atlas-ade | `9a9ae32` 2026-12-14 | 27 | MIT | 2026-11-16 |
| yylo-dev/yylo | `6fe20ae3` 2026-12-18 | 69 | MIT | 2026-01-06 |
| ordewell/ordewell | `7d697b0dc` 2026-12-19 | 233 | Apache-2.0 | 2026-07-31 |
| awslabs/cli-agent-orchestrator | `e39ca0f3` 2026-12-20 | 1,989 | Apache-2.0 | 2025-07-29 |
| codeaholicguy/ai-devkit | `8de819fd` 2026-12-20 | 1,683 | Apache-2.0 | 2025-10-14 |
| jedarden/NEEDLE | `23fdca1e` 2026-12-20 | 33 | MIT | 2026-03-21 |
| coleam00/Archon | `99f1610d0` 2026-12-19 | 24,164 | MIT | 2025-02-07 |
| maister-dev/maister | `13e11e1c7` 2026-12-18 | 11 | MIT | 2026-09-05 |
| rusharlabs/house-party-protocol | `9336de9` 2026-12-04 | 10 | MIT | 2026-09-20 |
| asheshgoplani/agent-deck | `31e193d6` 2026-12-20 | 1,427 | MIT | 2025-12-03 |
| agentrail-co/software-factory | `2999a360` 2026-12-19 | 132 | Apache-2.0 | 2026-11-22 |
| ruvnet/ruflo | `9c032d260` 2026-12-13 | 84,808 | MIT | 2025-06-02 |
| Undertone0809/rudder | `2069830db` 2026-12-20 | 302 | Apache-2.0 | 2026-03-30 |
| Ivy-Interactive/Ivy-Tendril | `ae5064be` 2026-11-23 | 209 | FSL-1.1-ALv2 (source-available) | 2026-04-15 |
| multica-ai/multica | `499642a7d` 2026-12-20 | 61,044 | Multica License (source-available) | 2026-01-13 |
| OrchestratorInc/agent-orchestrator (ex-ComposioHQ) | `987eaad9f0` 2026-12-20 | 16,036 | Apache-2.0 | 2026-02-13 |
| BloopAI/vibe-kanban | `09576b3e6` 2026-12-05 | 29,062 | Apache-2.0 | 2025-06-14 |
| openai/symphony | `be10a1b` 2026-09-15 | 28,556 | Apache-2.0 | 2026-02-26 |
| smtg-ai/claude-squad | `070eb93` 2026-11-13 | 9,002 | AGPL-3.0 | 2025-03-09 |
| andyrewlee/awesome-agent-orchestrators | `b01515a` 2026-12-17 | n/a | n/a | n/a |
| kyrolabs/awesome-ade | `028f774` 2026-11-11 | n/a | n/a | n/a |

**Key Paperclip evidence at `1da59af4f3`:**
- README: positioning, the "What Paperclip is not" table (`README.md:349-358`), and the
  systems list.
- `ls packages/adapters/`.
- `packages/shared/src/feature-catalog.ts:77-98` (isolation flags).
- Commit `20289787cb` (2026-12-19), the low-trust `propose_pull_request` tool.

**Prior research consulted** (earlier, unrelated swarms):
- [sase → Paperclip migration](sase_to_paperclip_migration/sase_to_paperclip_migration.md)
  (2026-12-17)
- [sase vs. Gas Town](../202605/sase_vs_gastown.md) (2026-05-11)

**Web sources:**
- [Conductor workflow docs](https://www.conductor.build/docs/concepts/workflow) and
  [Conductor API docs](https://www.conductor.build/docs/api)
- [TechCrunch on Meta acquiring Conductor](https://techcrunch.com/2026/11/04/meta-acquires-ai-coding-startup-conductor/)
  and [SiliconANGLE](https://siliconangle.com/2026/11/04/meta-acquires-ai-coding-startup-conductor-whose-app-runs-several-coding-agents-at-once/)
- [Vibe Kanban shutdown post](https://www.vibekanban.com/blog/shutdown)
- Claude Code docs: [agents](https://code.claude.com/docs/en/agents),
  [agent view](https://code.claude.com/docs/en/agent-view),
  [agent teams](https://code.claude.com/docs/en/agent-teams),
  [routines](https://code.claude.com/docs/en/routines),
  [channels](https://code.claude.com/docs/en/channels)
- Codex docs: [worktrees](https://learn.chatgpt.com/docs/environments/git-worktrees),
  [automations](https://learn.chatgpt.com/docs/automations),
  [cloud](https://learn.chatgpt.com/docs/cloud)
- Hassan et al., [*Agentic Software Engineering: Foundational Pillars and a Research Roadmap*](https://arxiv.org/abs/2509.06216)
- Overview articles that informed the candidate list:
  [heise on Gas Town](https://heise.de/-11178824),
  [Augment Code's open-source orchestrators list](https://www.augmentcode.com/tools/open-source-agent-orchestrators),
  [agentlist.io's Paperclip alternatives](https://www.agentlist.io/articles/paperclip-alternatives)
