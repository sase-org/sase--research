# Migrating agent orchestration from sase to Paperclip: what it would take and what you'd lose

_Researcher: cld · 2026-12-17 · Paperclip at `paperclipai/paperclip@5ba5531ec7` (2026-12-17) · sase at
`a83f10217f`_

## Bottom line

**Recommendation: do not migrate wholesale.** If something specific in Paperclip is what pulls you, run a bridge
pilot instead. Two cases:

- **You want a web/mobile board, mid-run steering, or connectors.** Pilot Paperclip as a front-end that
  hands work to sase. Do not rebuild your workflow on it.
- **You mainly want to stop maintaining sase.** Paperclip would cut that burden. In exchange you would lose most
  of what your own usage shows you rely on every day.

Paperclip (paperclip.ing, MIT, ~122.6k GitHub stars nine months after its first commit) is a serious, fast-moving
product. Its core execution model is close to sase's:

- One wake is one run of a headless provider CLI.
- Work continues mechanically through session resume plus a later wake.
- The agent never waits in place for a human.

That overlap makes the *runtime* half of a migration fairly easy. The hard part is that Paperclip is built
around a different center of gravity:

- an org chart of "employee" agents
- multi-human governance
- dollar budgets
- connectors to business apps
- a web dashboard

It deliberately leaves git, commits, and PRs to the agents themselves.

**The sase features you would miss most** (ranked by your measured usage, detail in §4):

1. **The macro and directive language.** 95% of the prompts you typed this fall use a named macro, and 66%
   pick a model per prompt. Paperclip has no equivalent; it shipped and then removed two workflow experiments.
2. **Host-owned landing.** This covers finalizers, Patches, stitches, and commit hooks. In Paperclip, agents run
   `git` and `gh` themselves, with `--dangerously-skip-permissions` on by default.
3. **The git-native plan → epic → phase-bead → land pipeline.** It runs at a scale of 9,171 beads, with its own
   recovery and escalation machinery. Paperclip's plans and child issues are the closest analog, but you would
   need an import tool and would lose git-native history.
4. **Memory.** This means per-invocation instruction bundles, core vs. reference memory, memory webs (decisions,
   glossary), and audited reads. Agents call `sase memory read` ~11.9k times per 90 days.
5. **The keyboard TUI supervision loop.** You start leader mode ~56 times a day. Paperclip is web-only; its
   desktop app is "planned".
6. **Multi-provider fan-out and research swarms.** These include Muse Code, which has no Paperclip adapter.
7. **Monitors, ToolRuns, guarded recipes, and sudo gates.** These are the agent-safe handling of long
   commands and of privileged commands.

---

## 1. Method and evidence

- **Paperclip code and docs.** Opened as an external repo through `sase repo open gh:paperclipai/paperclip` and
  read at HEAD `5ba5531ec7`. The repo's own `AGENTS.md` says code beats `doc/` when they disagree, so I preferred
  code and the public `docs/` tree, and I note where they disagree.
- **Paperclip website and third-party coverage.** paperclip.ing, its `/about/` and `/solutions/coding-agents/`
  pages, plus a scan of 2026 reviews. Those reviews are mostly vendor-adjacent, so I treated them as
  directional only.
- **GitHub metadata.** Stars, forks, and open issues via `gh api repos/paperclipai/paperclip`.
- **sase docs.** Concept pages under `docs/concepts/`, the decision records (`decisions:host-owned-completion`,
  `decisions:single-turn-agents`, `decisions:gates-never-block`), and glossary entries.
- **Your actual usage of sase.** This is what makes the "what you'd miss" ranking yours rather than generic:
  - `sase footprint list -l hot -r 90d` covers 2026-09-19 → 2026-12-17, for both you and agents.
  - Prompt-history macro and directive counts cover 1,871 launched prompts from 2026-09-01 to 2026-12-17; 1,139
    of them are marked `origin: typed`.
  - `sase stats project -p sase -r all`.
  - `sase bead list -s all -n 0`.
- **Not done.** I did not install or run Paperclip, so the Paperclip side is code- and doc-grounded, not
  hands-on.

## 2. What Paperclip is, as of today

| Fact | Value | Source |
| --- | --- | --- |
| Positioning | "The app people use to manage AI agents for work"; "If OpenClaw is an employee, Paperclip is the company"; "Manage business goals, not pull requests" | `README.md`, paperclip.ing |
| Mission | "The backbone of the autonomous economy… companies that rival the GDP of nations" | `doc/GOAL.md` |
| Stack | Node ≥ 24.11 + React UI. Embedded Postgres by default; external Postgres for production. Optional Rust "Paperclip Runner" daemon | `README.md`, `package.json`, `AGENTS.md` |
| Size & churn | 552 SQL migrations. 3,893 commits since 2026-11-01, 1,247 of them in December. ~2,000 of those carry a Claude co-author trailer. Top author has 2,792 commits | `git log` |
| Community | 122,566 stars, 20,473 forks, 6,785 open issues; repo created 2026-03-02 | GitHub API |
| Releases | CalVer, about every 1–2 weeks (v2026.1202, .1207, .1214) | `releases/` |
| License / company | MIT; Paperclip Labs, Inc., "a small team"; Paperclip Cloud waitlist, no pricing published | `LICENSE`, paperclip.ing/about |
| Telemetry | **On by default**; opt out with `PAPERCLIP_TELEMETRY_DISABLED=1` or `DO_NOT_TRACK=1` | `README.md` §Telemetry |

### Mental model

A **company** has **goals** → **projects** (with repo-backed project workspaces) → **issues**. Issues have:

- a single assignee and atomic checkout
- parent/child links and `blocks` edges
- comments, documents (with revisions), attachments, and work products

**Agents** are org-chart employees. Each has:

- an adapter (Claude Code, Codex, Cursor, Gemini, OpenCode, Pi, Hermes, Grok Build, Kimi, Copilot, Antigravity,
  OpenClaw, process, or HTTP)
- a model
- an instructions directory with `AGENTS.md`
- skills and a budget

**Heartbeats** wake an agent for an assignment, a comment, a timer, or a routine. Each wake is one run:

- **Legacy path.** `claude --print --output-format stream-json [--resume <id>] --append-system-prompt-file …`
  (`packages/adapters/claude-local/src/server/execute.ts:888-913`).
- **Native path.** The Rust runner over ACP / `codex app-server`.

Agents talk back through the REST API, using a short-lived run JWT passed in `PAPERCLIP_API_KEY` and the
`skills/paperclip/SKILL.md` skill. The native runner also gives them first-class tools: `create_task`,
`write_task_document`, `set_task_monitor`, `paperclip_finish`, and others.

Around this core:

- **Governance.** Approvals, interactions (`ask_user_questions`, `request_confirmation`, …), and execution-policy
  review/approval stages.
- **Scheduling.** Routines with cron, webhook, or API triggers.
- **Integrations.** Plugins, connectors, and an MCP tool gateway.
- **Execution environments.** Sandboxes and SSH environments.

### Design convergence worth knowing

Paperclip arrived independently at sase's "single-turn agent" model. Look at how it handles a wait:

1. The agent creates the interaction or blocker.
2. It sets the issue to `in_review` or `blocked` and exits.
3. A later wake resumes the provider session (`skills/paperclip/SKILL.md:169, 427, 757`).

That is the same pattern as `decisions:single-turn-agents` and `decisions:gates-never-block`. Those records say
they reopen only when a platform ships a true suspend/resume primitive. Paperclip has not shipped one, so
adopting it would not reopen those decisions.

## 3. Concept map: sase → Paperclip

Fit legend: ✅ direct · 🟡 partial or lossy · ❌ none

### Workspaces, runs, and providers

| sase concept | Paperclip counterpart | Fit | Notes |
| --- | --- | --- | --- |
| Project + linked repos | Company/Project + project workspaces; extra repos materialized under `.paperclip-repositories/` | 🟡 | Several repos per task are supported, but committing across repos is up to the agent (`doc/workspace-repositories.md`). |
| Sidecar repos (`plans`, `beads`, `research`, `agents`, `attachments`) | Postgres rows + local/S3 file storage | ❌ | No git-native store. The Markdown "Agent Companies" export is a portability artifact, not the live store. |
| Numbered workspace (a full clone per agent) | Execution workspace: `project_primary` or `git_worktree` of one shared managed clone; full clone is only a fallback | 🟡 | `packages/shared/src/types/workspace-runtime.ts:359`; `doc/project-repositories.md`. |
| Agent turn / agent session | Heartbeat run / issue-scoped provider session resume | ✅ | Resume only when session, cwd, prompt bundle, and target all match (`execute.ts:818-829`). |
| Clans, tribes, hoods, `%wait` clan waves | Parent/child issues + `blocks` edges + dependency wakes | 🟡 | No named groups of agent runs. Grouping is the issue tree. |
| Per-prompt `%model` / size aliases (`@xlarge`) / effort ladder | Model is set **per agent** | ❌ | Choosing a model means assigning a different "hired" agent or editing its config. |
| Providers: Claude, Codex, Grok, Antigravity, OpenCode, Qwen, Muse Code | Claude, Codex, Grok, Antigravity, OpenCode, Pi, Cursor, Gemini, Kimi, Copilot, Hermes, OpenClaw | 🟡 | **No Muse Code or Qwen adapter.** `doc/muse-personal-agent.md` is about personal Meta Muse, not Muse Code. You would need an external or `process` adapter. |
| Remote dispatch to tailnet machines | SSH environments, a Tailscale connector, and sandbox providers (E2B, Modal, Daytona, Cloudflare, K8s, …) | ✅ | Arguably stronger than sase here (`packages/shared/src/constants.ts:751`; `doc/tailscale-environments.md`). |

### Prompts, planning, and work tracking

| sase concept | Paperclip counterpart | Fit | Notes |
| --- | --- | --- | --- |
| Macros and workflows (`#plan`, `#research_swarm`, `#gh`, `#beau`, Jinja inputs, embeddable workflows, macro LSP) | Skills (`SKILL.md`), agent instructions, `{{var}}` in adapter templates, routine variables | ❌ | Pipelines were removed in `9077748894` (2026-10-19) and Cases ("reusable prompt workflows") in `c7bbfe5009` (2026-12-11). |
| SDD plans + `sase plan propose` + plan approval modal | `plan` issue document with revisions + `request_confirmation` bound to a revision + `issue_plan_decompositions` | ✅/🟡 | The best-fitting part of the migration. There are no plan tiers (epic vs tale) and no `plan validate`. |
| Beads (git-native; plan/phase/task; task types; triage) | Issues in Postgres: statuses, priority, labels, `blocks`, `workMode`, `reviewPolicy` | 🟡 | Data model fits; storage and audit model do not. `doc/TASKS.md` is "a target model… some aspirational". |
| Epic machinery (`#bd/work_phase_bead`, `#bd/land_epic`, epic_liveness/rearm, stranded-bead recovery, escalation floors) | Child issues, task watchdog, liveness recovery | 🟡 | No "land agent" step that integrates and closes an epic. Recovery has different semantics. |
| Goals | Goals (company → project → task ancestry, injected into agent context) | ✅ | Paperclip's goal context injection is arguably richer. |

### Landing, gates, and autonomy

| sase concept | Paperclip counterpart | Fit | Notes |
| --- | --- | --- | --- |
| Host-owned completion: finalizers, `sase final`, commit workflows | Agents run `git`/`gh` themselves through brokered, token-free launchers. "Completion contracts" govern task acceptance, not VCS | ❌ | "Adapters must never `git push` from runtime code" (`docs/guides/board-operator/execution-workspaces-and-runtime-services.md:164`). |
| Patches + stitches (WIP → Draft → Ready → Mailed → Submitted) | `issue_work_products` (pull_request/branch/commit…) with review state | 🟡 | Mostly links; no CI rollup or stitch history. |
| Mentors (automated Patch review) | Execution-policy review stages with agent reviewers; GitHub Code Review Bot connector | 🟡 | `docs/guides/execution-policy.md`; `docs/guides/board-operator/github-review-bots.md`. |
| Gates (plan, question, launch, triage, custom; option algebra; command-backed; answerable from TUI, Telegram, mobile, CLI) | Interactions and approvals; chat connectors | 🟡 | Options never run commands, and there is no option algebra. |
| `%auto` autonomy profiles | Resolver policies (`anyone`, `not_creator`, `human_only`) + execution policies | 🟡 | You can let agents resolve confirmations; there is no `autonomy explain`-style prediction. |
| Sudo gates | None; Claude runs with `dangerouslySkipPermissions: true` by default | ❌ | `execute.ts:454`. |

### Long commands, automation, and knowledge

| sase concept | Paperclip counterpart | Fit | Notes |
| --- | --- | --- | --- |
| Monitors (a long command outlives the agent; a follow-up agent runs on completion) | Issue monitors are **timer polls**; workspace Jobs; `pc tasks run -- <cmd>` | 🟡/❌ | "Paperclip is not notified the instant CI… finishes" (`skills/paperclip/SKILL.md:321`). |
| ToolRuns, guarded recipes, `record-before-admit` | Workspace Services/Jobs | 🟡 | No ledger, fingerprints, failure signatures, or triage. |
| AXE routines | Routines (cron/webhook/API/heartbeat; concurrency and catch-up policies) | ✅ | Webhook triggers are a gain. |
| AXE always-on loops (hooks, waits, comments, checks, usage, sidecar sync) | Internal server workers | 🟡 | Not user-configurable the same way. |
| Memory: core/reference notes, memory webs (decisions, glossary), per-invocation bundles, audited `memory read` | Per-agent `instructions/AGENTS.md` dir, company skills + Skill Studio, `para-memory-files` skill, experimental memory MCP connectors behind a flag | 🟡/❌ | Memory/Knowledge is 🟡 on the roadmap; "Automatic Organizational Learning" is ⚪ planned (`ROADMAP.md`). |
| Artifacts (`sase artifact create`, `@refs`, artifact links, research sidecar) | Work products, issue documents, attachments, Artifacts UI with anchored comments | 🟡 | Good review UI; no typed link graph and no git-backed research corpus. |

### Supervision surfaces and plugins

| sase concept | Paperclip counterpart | Fit | Notes |
| --- | --- | --- | --- |
| TUI (leader mode, done-agent triage, kill-and-edit, prompt stash, start agent from Patch) | Web UI + mobile PWA + inbox; the CLI is commander/clack, not a TUI | ❌ | Desktop app is ⚪ planned. |
| Kill-and-edit / hijack / `#fork` | **Steer** (inject a message into a live native turn) and **Interrupt** | ✅+ | A real gain (`doc/heartbeat-internals.md:279-292`). There is no cross-agent fork of another run's transcript. |
| Telegram plugin / mobile gateway | Experimental chat connectors (Telegram, Slack, Discord, Teams, email, iMessage) + PWA; no web push found | 🟡 | `packages/shared/src/types/chat-channels.ts:9`. |
| Usage windows, capacity admission | Providers tab shows quota windows; `provider_limit_wait` retries at reset. Budgets ignore subscription usage | 🟡 | "Subscription usage never moves a budget toward its limit" (`docs/guides/board-operator/costs-and-budgets.md`). |
| Prompt history / replay / stash, Footprint | Issue history, activity log; telemetry is sent to the vendor | ❌ | |
| Plugins (sase-github, telegram, research-artifacts, bob, listen, nvim) | TypeScript plugin SDK (out-of-process workers, jobs, webhooks, tools, UI slots), external adapters, connectors | 🟡 | All would need rewrites. There is no editor integration (sase-nvim, macro LSP). |

## 4. The sase features you'd miss most

### Your usage at a glance

The data covers 2026-09 → 2026-12. On your side:

- **What you type.** 1,139 typed prompts: 99.9% include a `#gh` workspace ref and 95.3% use at least one named
  macro. Per-prompt directives: 66.4% `%m`/`%model`, 23.8% `%auto`, 16.9% `%w`/`%wait`.
- **Your top macros** across all 1,871 launched prompts:

  | Macro | Prompts |
  | --- | ---: |
  | `#plan` | 722 |
  | `#bd/work_phase_bead` | 416 |
  | `#research_swarm` | 373 |
  | `#beau` | 372 |
  | `#bd/land_epic` | 173 |
  | `#research` | 121 |
  | `#fork` | 118 |

  The bead macros are mostly system-launched.
- **How you drive the TUI** (Footprint, 90 days):

  | TUI action | Uses | Active days |
  | --- | ---: | --- |
  | Leader mode | 2,840 | 51 of 51 |
  | Mark done agents read | 1,253 | |
  | Jump to next unread done agent | 846 | |
  | Start agent from Patch | 822 | |
  | Plan-approval modal | 291 | |
  | Gate input panel | 244 | |
  | Prompts modal | 233 | |
  | Notifications | 198 | |
  | Kill-and-edit | 214 | |
  | Restore prompt stash | 153 | |

On the agent side (Footprint, 90 days):

| Agent command | Calls |
| --- | ---: |
| `bead read` | 13,041 |
| `memory read` | 11,859 |
| `skill use` | 10,356 |
| `artifact read` | 7,967 |
| `repo open` | 7,497 |
| `final context` | 6,449 |
| `final submit` | 4,294 |
| `stitch create` | 4,203 |
| `artifact create` | 3,962 |
| `bead search` | 2,821 |
| `plan validate` | 1,862 |

AXE automation ran ~2.6M agent-wait ticks, ~1.0M hook ticks, 121k comment ticks and 113k usage ticks.

Scale, from `sase stats` and `sase bead list`:

- 19,980 commits since 2026-02-14 (57% by agents) and 5,949 committed plans (1,351 epic).
- 9,171 beads: 1,191 plan beads, 6,326 phase beads, 1,654 task beads. Of these, 502 are ready and 250 in
  progress.
- 10 enabled projects and 8 linked repos.
- Agent commits by provider: Codex 3,534, Claude 1,741, Muse 1,173, Grok 1,134.

### Ranked list

**1. The macro and directive language. Difficulty: effectively impossible to reproduce natively.** This is the
interface you actually type into. A one-line prompt picks:

- a workspace (`#gh:…`)
- a workflow (`#plan`, `#research_swarm`)
- a style rider (`#beau`)
- a model by size (`%m:@xlarge`)
- an autonomy profile (`%auto`)
- a dependency (`%w`)

Paperclip's unit of instruction is an issue description, read by an agent whose model and harness are fixed in
its config. The nearest substitutes:

- skills, which the agent opts into
- "hire one agent per model" (`researcher-claude`, `researcher-codex`, …)
- routine variables

The Paperclip team tried twice to add reusable workflow layers and removed both: Pipelines, then Cases. So don't
expect this from upstream. Losing per-prompt model choice alone touches two-thirds of what you type.

**2. Host-owned landing: finalizers, Patches, stitches, commit hooks. Difficulty: hard.** sase's
`decisions:host-owned-completion` says an agent never creates commits, branches, or PRs. Instead, the agent
declares and the host verifies and lands. Agents lean on this constantly (4,294 `final submit`, 4,203
`stitch create`), and your config runs `commit_hooks.before` every day.

Paperclip takes the opposite position. The agent runs `git` and `gh` itself through credential-brokered
launchers, under the identity of the person who directed the work, with skip-permissions on by default. Its
completion contracts and review stages govern whether a *task* is accepted, not how a change reaches VCS. To keep
sase's guarantees you would need to write a Paperclip plugin that acts as a host-side finalizer. Paperclip's own
docs forbid adapters from pushing (`execution-workspaces-and-runtime-services.md:164`), so that plugin would be
working against the grain.

**3. The plan → epic → phase → land pipeline at scale. Difficulty: medium; the most portable of the big
ones.** Paperclip has a real analog:

- a `plan` document with revisions
- a confirmation bound to the revision, which goes stale on edit
- plan decomposition into child issues
- `blocks` edges and dependency wakes
- a task watchdog

What you'd lose:

- git-native, diffable beads and plans (sidecar repos) in favor of Postgres
- plan tiers (epic vs. tale) and `plan validate`
- the land agent that integrates an epic with everything that landed meanwhile
- reboot re-arm, stranded-bead recovery, and escalation floors
- bead task types and triage semantics

Moving 9k beads, or just the ~770 open ones, needs an import script against the REST API. Paperclip's "bring
your own ticket system" is still ⚪ planned.

**4. Memory and per-invocation instruction bundles. Difficulty: medium-hard, and lossy.** In sase, each agent
gets a bundle rendered from core memory, plus reference memory listed but read on demand, memory webs with
rosters, and decision records with supersession. Agents read this ~11.9k times per 90 days, every read audited
with a reason.

Paperclip gives each agent one instructions directory with an `AGENTS.md` entry file, plus company skills and a
PARA-style memory skill. The closest translation:

- core memory → each agent's `AGENTS.md`
- reference memory and web strands → skills

That translation loses audited reads, shared memory across agents (you would copy it into every agent, or every
skill), and the `memory_write` routing discipline. Memory is still 🟡 on Paperclip's roadmap.

**5. The keyboard-driven TUI supervision loop. Difficulty: impossible without building your own client.** You
open leader mode on every active day (2,840 times in 51 days). Your real loop is:

1. Triage finished agents.
2. Start the next agent from a Patch.
3. Approve plans in a modal.
4. Answer gates.
5. Kill-and-edit, and pop the prompt stash.

Paperclip has no TUI. Its CLI (`paperclipai`, `pc`) is a good scripting surface: `pc tail`, `pc wait`, DAG
`plan.json`, `pc confirm --human` (`doc/HEADLESS-TUTORIALS.md`). Supervision itself is web-first.

**6. Multi-provider fan-out and research swarms. Difficulty: hard.** `#research_swarm` (373 prompts) launches N
researchers on different providers plus a lead synthesis, and registers durable artifacts in the research
sidecar. Paperclip has no "one prompt → N models" primitive. The only swarm is Antigravity's native `/swarm`
(`server/src/services/antigravity-swarm.ts`).

You could rebuild this as a lead-agent skill that creates three child issues for three hired agents, plus a
synthesis issue blocked on them. Two gaps remain:

- Muse Code produced 1,173 of your agent commits and has no adapter.
- The research corpus would live in Paperclip documents instead of a git repo.

**7. Monitors, ToolRuns, guarded recipes, and sudo gates. Difficulty: medium; buildable as a plugin.** sase lets
an agent hand off a long command, end its turn, and have a follow-up agent pick up the result. Every command is
recorded first and fingerprinted, and privileged commands go through a reviewed sudo gate. Paperclip's
"monitors" are timers that re-wake the agent to poll. Its closest pieces:

- workspace Jobs (no agent wake on completion found)
- `pc tasks run`

**Also missed, smaller:**

- AXE's always-on reconciliation (mentors, comment threads, CI checks, usage-window polling). Paperclip
  routines cover cron only.
- `#fork` of another agent's transcript: 118 typed, plus 1,567 agent-side uses.
- Prompt history and replay; Footprint.
- chezmoi-managed config.
- sase-nvim and the macro LSP.
- Bob, listen, and Telegram plugins, which would need TypeScript rewrites.
- Local-only privacy: Paperclip sends telemetry by default.

## 5. What you'd gain

- **Steer and Interrupt.** You can talk to a live agent turn instead of killing it, editing the prompt, and
  relaunching. This would replace much of your ~214 kill-and-edit uses.
- **Web and mobile board.** Issue threads, inbox, document comments anchored to passages, artifact previews,
  and company-wide search, reachable from a phone over a tailnet bind (`onboard --bind tailnet`).
- **Execution environments.** Sandbox providers and SSH runners with a Tailscale connector, plus per-workspace
  runtime services (dev servers, preview URLs).
- **Governed connectors.** An MCP gateway with Allowed / Ask first / Off actions, a secrets manager, and
  per-person GitHub identity on shared agents.
- **Routine triggers.** Webhook and API triggers on routines.
- **Skill Studio.** Saved test inputs, evals, and version restore.
- **Portability.** Company export/import in the Agent Companies Markdown spec, and a team catalog.
- **Budgets — for API-billed work only.** Your subscription-based Claude and Codex usage records $0 and never
  trips a budget.
- **Someone else maintains the platform.** sase is 3.7M lines and 65 commits a day across your repos. Paperclip
  churns just as hard, though: 1,247 commits this month, and two features removed this quarter. You would trade
  maintaining sase for continuous upgrade risk.

## 6. What a migration would look like

### Option A (recommended first step): bridge, don't migrate

Put Paperclip in front of sase and keep sase as the execution engine.

1. Install Paperclip on apollo: `npx paperclipai@latest onboard --yes --bind tailnet` with
   `PAPERCLIP_TELEMETRY_DISABLED=1`.
2. Create one company with projects that mirror a low-stakes sase project, e.g. `+dev` or `+nut`.
3. Hire one agent with the **`process` adapter** (`docs/adapters/process.md`) whose command is a small script.
   The script:
   1. reads the issue through `PAPERCLIP_API_URL`, `PAPERCLIP_API_KEY`, and `PAPERCLIP_TASK_ID`;
   2. composes a sase prompt (`#gh:<project> %id:pc-<issue> <issue body>`);
   3. calls `sase run`, then blocks on `sase agent wait pc-<issue>`;
   4. posts the result and Patch link back as an issue comment and work product.

   Exit code becomes run success. A proper external adapter package could add a transcript parser later.
4. Turn on the Telegram chat connector and use the web or mobile UI for intake and review for 2–3 weeks.

What this gets you:

- Paperclip's board, mobile access, and connectors immediately.
- Macros, memory, landing, and the TUI stay untouched.

The cost is two task stores: beads and issues. Keep Paperclip as *intake and visibility only* so that beads
remain authoritative.

**Exit criterion.** Either you notice you stopped opening the TUI, which means it's time to go further, or the
board adds nothing, which means stop.

### Option B: full migration (only if A shows you want Paperclip's model)

| Phase | Work | Rough effort |
| --- | --- | --- |
| 0. Decide landing policy | Either accept agent-owned git (review stage + GitHub review bot + branch protection), or write a "finalizer" plugin that commits and PRs on `in_review`. This single choice decides how much of sase's safety you keep. | a day to decide; 1–2 weeks if building the plugin |
| 1. Runtime | Hire agents per provider×model: Claude Opus/Sonnet, Codex, Grok, Antigravity. Write an external adapter for Muse Code (and Qwen, if you still use it). Set `dangerouslySkipPermissions` deliberately. | 2–5 days, plus 1 week per new adapter |
| 2. Instructions & memory | Core memory → each agent's `AGENTS.md`. Reference memory, decision records, and glossary → company skills. Sase skills (`sase_plan`, `sase_new_task`, …) → Paperclip-flavored skills that call the REST API. Accept losing audited reads. | 1–2 weeks |
| 3. Macros → skills/routines | `#plan` → planning `workMode` + plan-approval skill. `#research_swarm` → lead skill that fans out child issues. `#beau` → agent instruction text. `%auto` → resolver policies. `%m` → reassign to a different agent. | 1–2 weeks; permanent ergonomic loss |
| 4. Work data | Script beads → issues: epics → parents, phases → children with `blockedByIssueIds`, plans → `plan` documents, goals → goals. Open beads only (~770); archive the rest read-only in git. | 3–5 days |
| 5. Automation | AXE routines → Paperclip routines. Mentors → review stages. Monitors → plugin job that runs a command and wakes the assignee on exit. Usage-window admission → none (pause agents manually). | 1–3 weeks |
| 6. Cutover | Project by project; keep sase sidecars as frozen history; turn off AXE last. | 1–2 weeks of overlap |

Realistic total: **6–12 weeks of focused work**, most of it TypeScript plugin and adapter code against a
codebase that changes ~40 commits a day. You would end with a system that is better at web/mobile oversight,
sandboxes, and connectors, and worse at:

- prompt ergonomics
- landing safety
- memory
- keyboard-speed supervision

### Option C: stay on sase and borrow the ideas

The Paperclip features most likely to matter to you are buildable inside sase:

- **Steer.** A sase analog would be injecting a message into a live provider turn where the harness supports
  it.
- **A read-only web board over the mobile gateway.**
- **Webhook-triggered AXE routines.**
- **Per-person GitHub identity.** Low priority for a solo developer.

If maintenance burden is the real driver, the fix is pruning sase's cold surface area, not migrating. Footprint
shows 192 of 3,801 catalogued features used by you in 90 days.

## 7. Caveats

- **No hands-on run.** Paperclip claims come from its code and docs at one commit. Behavior on a live instance,
  especially the native runner and Steer, was not exercised.
- **Paperclip moves fast.** Several `doc/` files disagree with code. For example, `runner/CODEX_PROVIDER.md` still
  calls the runner "default-off", while `doc/runner-internals.md` says new Claude/Codex agents default to native.
  Anything here may be stale within weeks.
- **Usage data limits.**
  - Footprint "you" data covers only 51 observed active days for CLI and TUI.
  - Large `~other` buckets (TUI 29k, macro 15.8k, config 10k) mean uncatalogued surfaces are undercounted.
  - Prompt-history `origin` is missing on 673 older prompts, so "typed" percentages use the 1,139 prompts that
    have it.
- **Third-party reviews of Paperclip** are mostly vendor-adjacent. I found no independent benchmark of coding
  output quality under Paperclip vs. direct harness use.

## Sources

- Paperclip repository (opened via `sase repo open gh:paperclipai/paperclip`, HEAD `5ba5531ec7`):
  - Overview: `README.md`, `ROADMAP.md`, `AGENTS.md`, `doc/GOAL.md`
  - Runtime: `doc/heartbeat-internals.md`, `doc/runner-internals.md`, `doc/HEADLESS-TUTORIALS.md`
  - Git and workspaces: `doc/execution-github-identity.md`, `doc/workspace-repositories.md`,
    `doc/project-repositories.md`, `docs/guides/board-operator/execution-workspaces-and-runtime-services.md`
  - Board operator guides: `docs/guides/board-operator/costs-and-budgets.md`,
    `docs/guides/board-operator/github-review-bots.md`, `docs/guides/execution-policy.md`
  - Adapters: `docs/adapters/process.md`, `docs/adapters/external-adapters.md`,
    `packages/adapters/claude-local/src/server/execute.ts`
  - Agent skill and schema: `skills/paperclip/SKILL.md`, `packages/db/src/schema/issues.ts`,
    `packages/db/src/schema/completion_contracts.ts`, `packages/shared/src/constants.ts`
  - Commits: `9077748894` (Pipelines removed), `c7bbfe5009` (Cases removed)
- Web:
  - [paperclip.ing](https://paperclip.ing/), [paperclip.ing/about](https://paperclip.ing/about/),
    [paperclip.ing/solutions/coding-agents](https://paperclip.ing/solutions/coding-agents/)
  - [GitHub: paperclipai/paperclip](https://github.com/paperclipai/paperclip)
  - [docs.paperclip.ing](https://docs.paperclip.ing)
  - Third-party (directional only): [eesel.ai review](https://www.eesel.ai/blog/paperclip-ai-review),
    [fast.io review](https://fast.io/resources/paperclip-ai-review-2026/),
    [Better Stack guide](https://betterstack.com/community/guides/ai/paperclip-multi-agent/)
- sase:
  - Docs: `docs/concepts/*.md`, `docs/reference/automation/scheduler-default-routines.md`
  - Decision records: `decisions:host-owned-completion`, `decisions:single-turn-agents`,
    `decisions:gates-never-block`
  - Glossary entries: Patch, Stitch, Sase Gate, Sase Monitor, Tool Run, Agent Clan, Usage Window, Goal, Prompt
    Stash, Agent Hijack
  - Local data: `sase footprint`, `sase prompt stats`, prompt history (`~/.sase/prompt_history`),
    `sase stats project`, `sase bead list`, `sase project list`, `sase repo list`
- Prior related research: `202605/sase_vs_gastown.md` (headings skimmed for framing only)
