# How similar is SASE to Paperclip, and what is closer?

Date: 2026-12-20
Researcher: grk

## Answer

Paperclip and SASE are the same kind of program at the first cut, and different products after that. Both are control planes over coding-agent CLIs you already run. Neither is a model, and neither is a framework for writing agent loops. Paperclip's own line is "If OpenClaw is an employee, Paperclip is the company." SASE's own line is "One developer. A team of coding agents." That difference is the result.

**Paperclip scores 6 out of 10** on the rubric below (10 of 16 axis points). It is worth knowing, and it is not the nearest neighbor.

Two projects score **8**, and two score **7**. Those four are closer to SASE than Paperclip is:

| Score | Project | Repository | What it shares with SASE |
| ---: | --- | --- | --- |
| 8 | Gas Town | [gastownhall/gastown](https://github.com/gastownhall/gastown) | Beads ledger, git worktrees, a coordinator, a capacity scheduler, a merge queue, and workflow formulas. Terminal-first. |
| 8 | Orchestrator | [OrchestratorInc/agent-orchestrator](https://github.com/OrchestratorInc/agent-orchestrator) | One operator, one worktree and pull request per worker, CI and review routed back to that worker, automations, and a local daemon over many CLIs. |
| 7 | Orca | [stablyai/orca](https://github.com/stablyai/orca) | A personal fleet of the same CLIs, a git worktree per task, an agents feed, usage tracking, and an orchestration layer with decision gates. |
| 7 | CLI Agent Orchestrator | [awslabs/cli-agent-orchestrator](https://github.com/awslabs/cli-agent-orchestrator) | A local supervisor over many of the same CLIs, plus skills, cross-session memory, scheduled flows, and tool restrictions. |

Paperclip ties a band of **6** with Multica, OpenAI Symphony, Claude Squad, and Vibe Kanban. They match SASE on some axes and miss it on others. Scores and the arithmetic are in the next section.

Nothing in this survey scores 9 or 10. A 9 would be a personal, terminal-first control plane that isolates every agent in its own checkout by default, tracks work from a goal through a reviewable change, and keeps reusable workflows and memory. That bundle is SASE's. The 8s each cover a large piece of it and leave another large piece out.

## How the score is computed

Each axis is 0, 1, or 2. The score is `round(sum / 16 × 10)`, with halves rounded up. The axes are the parts of SASE that make it SASE, taken from the current docs in this workspace, not from a generic "multi-agent" checklist.

| Axis | 2 means |
| --- | --- |
| 1. Control plane | It runs existing coding-agent CLIs. It does not ship the model, and it does not ask you to write the agent loop. |
| 2. One operator | The product is one person supervising engineering work, rather than a company, a board, or a multi-user team workspace. |
| 3. Default isolation | Every concurrent agent gets its own checkout. Shared working trees are not the default. |
| 4. Terminal-first | The daily surface is a terminal UI or a CLI, rather than a website or a desktop IDE. |
| 5. Engineering graph | Work is durable from intent through review and version control: issues or beads, and pull requests or commits as product state. |
| 6. Reuse | Skills, workflows, or memory outlive one prompt. |
| 7. Schedule and checkpoints | Recurring work and a human checkpoint both exist. One of the two scores 1. |
| 8. Provider overlap | The CLI list overlaps SASE's set: Claude Code, Codex, Antigravity, Qwen Code, OpenCode, Muse Code, and Grok Build. |

| Project | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Sum | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gas Town | 2 | 1 | 2 | 1 | 2 | 1 | 2 | 1 | 12 | 8 |
| Orchestrator | 2 | 2 | 2 | 0 | 2 | 1 | 2 | 2 | 13 | 8 |
| Orca | 2 | 2 | 2 | 0 | 1 | 1 | 2 | 2 | 12 | 7 |
| CLI Agent Orchestrator | 2 | 2 | 0 | 1 | 0 | 2 | 2 | 2 | 11 | 7 |
| Paperclip | 2 | 0 | 1 | 0 | 1 | 2 | 2 | 2 | 10 | 6 |
| Symphony | 2 | 1 | 2 | 0 | 2 | 1 | 1 | 1 | 10 | 6 |
| Multica | 2 | 0 | 0 | 0 | 2 | 1 | 2 | 2 | 9 | 6 |
| Claude Squad | 1 | 2 | 2 | 2 | 1 | 0 | 0 | 1 | 9 | 6 |
| Vibe Kanban | 2 | 1 | 2 | 0 | 2 | 0 | 1 | 1 | 9 | 6 |

Orca's axis sum is 12, and 12/16 rounds to 8. I publish 7 instead. The checkout of `stablyai/orca` failed (disk full; the repository is about 5.6 GB), so the orchestration and scheduling claims come from orca.dev rather than the tree. Orchestrator's 8 rests on the published manual for v0.16.2 (19 December 2026) and GitHub metadata; that tree is about 1.2 GB and was not cloned, for the same disk reason. Every other score above is from a local checkout read on 20 December 2026.

## What SASE is, for this comparison

SASE (Structured Agentic Software Engineering) is a local coordination layer. The README describes one developer supervising parallel agents in isolated workspaces, with every run tracked, reviewable, and repeatable. It is alpha, MIT-licensed, and POSIX-only. It starts Claude Code, Codex, Antigravity (`agy`), Qwen Code, OpenCode, Muse Code, and Grok Build. It does not replace those CLIs.

The concept docs name seven nouns: project, workspace, agent, prompt or macro, patch, bead or plan, and the TUI. The work-unit picture is Goal, then Plan, then Beads, then agent work, then a Patch. A workspace is a numbered clone of the project's primary repo (`docs/reference/agents/workspaces.md`), allocated per running agent so agents do not share a working tree. After a turn, the host finalizer owns the commit, proposal, or pull request; a pull request becomes a Patch, and commits and proposals are recorded as Stitches (`docs/concepts/landing.md`).

Around that core, SASE keeps macros and workflows, instruction bundles and memory, scheduler routines, monitors, gates and autonomy profiles, mentor review, and subscription usage windows that feed a capacity admission gate (`docs/reference/providers/usage.md`, `docs/reference/providers/routing.md`). Beads are git-portable work records inside SASE, implemented in the Rust core and described as inspired by Fossil, with Steve Yegge's beads as the acknowledged ancestor (`README.md`, `docs/reference/work-units/beads.md`).

SASE does not present an org chart, a dollar budget, a heartbeat employment model, or a multi-company web board.

## Paperclip: same layer, company-shaped

Checked out at `paperclipai/paperclip` commit `1da59af4f3` (20 December 2026, `master`). GitHub reported 123,256 stars. The latest release note in the tree is v2026.1214.0, released 14 December 2026. Package metadata in `server/package.json` still says 0.3.1. License: MIT. Stack, from `docs/start/architecture.md` and the README: Node.js 24, Express, React, PostgreSQL or embedded PGlite. Windows is supported. A cloud offering is waitlist-only; the core is self-hosted.

### Where it matches

Paperclip says it is a control plane, not an execution plane, and "Not an agent framework" (`README.md`, `docs/start/architecture.md`). Adapters spawn the CLIs. Local adapter packages present on this commit include Claude Code, Codex, Gemini CLI, OpenCode, Cursor, Pi, Hermes, Grok Build, Kimi, and an OpenClaw gateway (`packages/adapters/*/package.json`). Antigravity and GitHub Copilot are harnesses through Paperclip Runner; the v2026.1207.0 notes call Antigravity a regular harness, with paid-key qualification waived. That list covers most of SASE's providers. Muse Code and Qwen Code were not adapter packages in this tree.

The work model has companies, goals, projects, and tasks with a single assignee and an atomic checkout (`README.md` "What's Under the Hood"; docs at `docs.paperclip.ing/guides/welcome/key-concepts/`). Tasks move backlog, todo, in progress, in review, done, and can be blocked or cancelled. Routines create a tracked task on a cron, webhook, or API trigger. Skills and a Skill Studio are first-class. Approvals cover strategy, hiring, review stages, and budget overrides. Activity is an audit log. Artifacts and comments attach to the work. Those are real cousins of SASE's goals, beads, routines, skills, gates, and artifacts.

The pain statement in the README is also the SASE pain: twenty Claude Code terminals, lost context, recurring jobs nobody kicks off, and runaway spend.

### Where it diverges

The product shape is a company. Agents have titles, one manager, and a budget. The CEO is an agent that proposes strategy and can request hires. Humans have board roles. One deployment holds many organizations. The daily surface is a React board, with a phone-oriented UI. The CLI is for setup and control, not the place you live.

Execution is a heartbeat, not a long-lived supervised turn. An agent wakes on a timer, an assignment, a comment, a manual invoke, or an approval, does a chunk of work through the REST API, and exits. The next heartbeat resumes from saved session state when the adapter supports it. SASE's session is a chain of turns in a workspace the operator can watch, hijack, and finish through a host finalizer.

Isolation is optional. `doc/experimental/issue-worktree-support.md` says the default, without `enableIsolatedWorkspaces`, is the project's primary checkout. Turning on that flag and `enableIsolatedWorkspacesByDefault` makes projects with a configured workspace and no stored policy use per-task git worktrees. The UI route `IsolatedWorkspacesRouteGate` hides the workspace pages until the flag is on. The same note's shared-workspace policy allows concurrent runs in one local or SSH folder. SASE's allocator hands each running agent a numbered clone. That is the default, not an experimental switch.

Landing is the sharpest product split. Paperclip's README says "Manage business goals, not pull requests." Coding and pull-request review are one kind of work beside research, operations, and content. SASE's landing path is the product: the host writes the commit or opens the pull request, and the Patch is the review record.

Cost control is a dollar budget with a warning and a hard pause (`key-concepts` on docs.paperclip.ing; README budget section). Recorded spend can lag in-flight work, which the README states. SASE tracks subscription usage windows and admits or queues agents against capacity. It does not pause an agent at a dollar ceiling.

`docs/start/architecture.md` is behind the README. It still lists only Claude, Codex, process, and HTTP adapters. The adapter directory and the v2026.1214.0 notes are the current picture.

### Paperclip axis notes

Control plane 2. One operator 0, because the designed object is a company with a board, even though a single founder can self-host it. Isolation 1. Terminal-first 0. Engineering graph 1, because tasks, review stages, and attached diffs exist, while the stated job is the business goal. Reuse 2, for skills, routines, and org context. Schedule and checkpoints 2. Provider overlap 2.

## Closer than Paperclip

### Gas Town — 8

Checkout `gastownhall/gastown` `c781c120` (17 December 2026). MIT. GitHub reported 19,159 stars. Go, git worktrees, tmux, and the `bd` beads CLI. The README's problem table is close to SASE's: agents lose context on restart, coordination by hand falls apart past a handful of agents, and work state should live outside the model's memory. Gas Town's answers are git-backed hooks (worktrees), a Mayor coordinator, polecat workers with persistent identity, convoys of beads, molecule formulas for multi-step work, a Witness/Deacon/Dog watchdog stack, a Refinery merge queue, severity-routed escalation to a human Overseer, and a capacity scheduler (`max_polecats`).

This is the closest structural cousin because SASE's beads and Gas Town's beads share an ancestor, and both treat git as the place work survives a crash. SASE's bead doc describes a Rust event log with JSONL projections and plan, epic, and task tiers. Gas Town uses upstream beads IDs (`gt-abc12`) and `gt sling` / `gt convoy`. The ideas match. The implementations do not.

Gas Town is a town of roles run from tmux and `gt`, not a TUI with Patches, Stitches, macros, memory webs, or a host that owns the commit. The default runtime in the README is Claude Code, with Codex, Copilot, Gemini, and Cursor as named alternatives. That is a narrower overlap than Paperclip's, which is why provider overlap scores 1. The README now tells new users to run the same workflow through Gas City (`gastownhall/gascity`), which adds a wider agent mix and more runtimes. I did not score Gas City separately. It is the recommended packaging of this design, and a second score would double-count it.

Axis notes: control plane 2, one operator 1 (a human overseer plus an AI mayor, not a personal TUI), isolation 2, terminal-first 1, engineering graph 2, reuse 1 (molecules and seance, not a memory web), schedule and checkpoints 2, providers 1.

### Orchestrator — 8

GitHub API on 20 December 2026: `OrchestratorInc/agent-orchestrator`, Apache-2.0, 16,036 stars, last push the same day, about 1.2 GB. Not cloned. The manual at docs.orchestrator.inc says it was checked against v0.16.2, published 19 December 2026, and that `main` may differ.

The manual's job is the SASE job said in desktop-app language: supervise coding agents, one worker per task, an isolated git worktree and branch from the repository default, a pull request, CI and review routed back to that worker, then merge and cleanup. A reviewer agent can request changes. The board groups sessions. `ao task start` hands a task to the local daemon. Automations schedule recurring work. Sessions have Chat or the harness's own terminal. Data lives under `~/.ao`. Worktrees share the git object database. A `.worktreeinclude` copies ignored files such as `.env`. Standing instruction files exist for workers, the orchestrator, and the reviewer.

That is closer to SASE than Paperclip on the operator, on isolation, and on landing code. It is farther on the daily surface (desktop and a phone companion, not a TUI) and on the internal records (no beads, no Patch, no host finalizer, no macro language). Skills are installable (`ao skills install` on the docs home), which is reuse at 1, not SASE's memory webs. Provider overlap scores 2: the docs name Claude Code, Codex, Cursor, OpenCode, and a catalog of on the order of forty harnesses; the repository description says 35 or more, including the CLIs SASE runs. Cloud sessions are a separate, smaller provider set.

Axis notes: 2, 2, 2, 0, 2, 1, 2, 2. Sum 13.

### Orca — 7

GitHub API: `stablyai/orca`, MIT, 198,410 stars, last push 20 December 2026, about 5.6 GB. `sase repo open` failed cloning it: the pack write ran out of disk. The score uses orca.dev pages fetched the same day, not the tree.

The docs home calls Orca an open-source desktop IDE for running Claude Code, Codex, Gemini CLI, and other coding agents side by side, each task in a git worktree with its own terminal. "Your first 3-agent session" (18 December 2026) is the SASE parallel-agent loop: add a repo, create worktrees, launch agents, watch status, ship one pull request. The agents feed (20 December 2026) is a single list of completions, blocking questions, and worktree events, which is the job of SASE's Agents tab in a desktop shell. Orchestration (20 December 2026) adds Runs, Tasks with dependencies, supervised workers, and decision gates, and names Claude, Codex, Copilot, Cursor, Antigravity, Grok, Muse, Pi, and OpenCode. Usage and rate-limit display is documented for Claude Code. Multi-repo projects materialize aligned worktrees, which rhymes with SASE linked repos inside one workspace. Orca launches several agents with their full-autonomy flags already set. SASE's default posture is a gate and an autonomy profile, not a skipped permission prompt.

I am not giving Orca the engineering-graph point that Orchestrator gets. The docs show a workbench plus an orchestration feature, and they do not show a durable review record that survives the session the way a Patch does. Holding the score at 7, rather than the rounded 8, is the checkout gap. If the tree matches these pages, the rubric sum is 12 and the rounded score is 8.

### CLI Agent Orchestrator — 7

Checkout `awslabs/cli-agent-orchestrator` `e39ca0f3` (20 December 2026). Apache-2.0. GitHub reported 1,989 stars. Python, a local `cao-server`, tmux, and an optional web UI. The README's job is a supervisor that delegates to specialist CLIs in parallel or in sequence. The first launch is `cd` into the project and `cao launch`. Isolation in that path is a terminal session, not a new checkout. Git worktrees show up in examples, including the AI-DLC portfolio showcase, and are not the default.

The overlap that beats Paperclip is the personal, local, terminal-capable supervisor, and the instruction machinery: skills, persistent cross-session memory, scheduled flows, and tool allowlists (`README.md` "Where to go next"). Named providers include Kiro, Claude Code, Codex, Antigravity, Hermes, Kimi, Qwen Code, Copilot, OpenCode, Cursor, and Grok Build. Muse is not in that README list. There is no bead ledger, no patch lifecycle, and no host-owned landing. That is why the engineering-graph axis is 0 and the score stays under Gas Town and Orchestrator.

Axis notes: 2, 2, 0, 1, 0, 2, 2, 2. Sum 11.

## Same band as Paperclip

### Multica — 6

Checkout `multica-ai/multica` `499642a7d` (20 December 2026). GitHub reported 61,044 stars. The license is Apache-2.0 plus extra conditions: self-hosting inside your own organization is allowed, and offering Multica as a hosted service to third parties needs a commercial license (`LICENSE`, Part I). The README calls it source-available.

Multica is a team board. A daemon on a machine you control spawns the CLIs. Humans and agents share issues. Work is supposed to end as a pull request, and review gates keep it out of the default branch until a person accepts it. Autopilots file recurring work. Skills are playbooks. The provider table lists 31 CLIs, including every CLI SASE names (Antigravity, Claude Code, Codex, OpenCode, Grok, Qwen Code, Muse) and many more. Gemini CLI is explicitly removed.

The README also says who should look elsewhere: one developer who wants a diff viewer and a terminal per task should use a local worktree manager. Searches of the markdown and Go tree did not show per-task worktrees as the execution model. Multica is therefore Paperclip's coding-specific neighbor: a better provider match and a clearer pull-request ending, and the same miss on "one operator" and "default isolation." Sum 9, score 6.

### Symphony — 6

Checkout `openai/symphony` `be10a1b` (15 September 2026). Apache-2.0. GitHub reported 28,556 stars. The README is a spec you can implement, plus an Elixir reference. Status in `SPEC.md` is Draft v1. The service polls an issue tracker, creates a per-issue workspace, and runs a coding agent there. A repository-owned `WORKFLOW.md` holds the prompt and the runtime settings. A run may stop at a human-review state. The spec refuses a rich web UI, a multi-tenant control plane, and a required approval policy. The demo narrative is Codex on a Linear board, landing a pull request after proof of work.

Symphony matches SASE's "isolated run per unit of work, then a human looks" more cleanly than Paperclip does, and it matches Paperclip's "manage the work, not the agent session" slogan from the other direction. It is a preview service, last touched in September 2026 in this checkout, not a daily environment. Provider overlap stays at 1 because the spec does not carry a harness catalog. Sum 10, score 6.

### Claude Squad — 6

Checkout `smtg-ai/claude-squad` `070eb93` (13 November 2026). AGPL-3.0. GitHub reported 9,002 stars. Go. The README is a terminal app, `cs`, that puts Claude Code, Codex, Gemini, Aider, and other local commands in tmux sessions and git worktrees, then lets you review a diff, commit, and push. Profiles are launch commands. There is no issue ledger, no scheduler, and no memory. An experimental `--autoyes` flag accepts prompts for you.

This is the closest surface to "a TUI of parallel agents in isolated checkouts," and almost none of the operating layer. I scored the control-plane axis at 1 because it is a session multiplexer, not a system of record. Sum 9, score 6. The number ties Paperclip. The kind of similarity is the opposite kind: Paperclip has the records and the wrong job; Claude Squad has the session picture and no records.

### Vibe Kanban — 6

Checkout `BloopAI/vibe-kanban` `09576b3e6` (5 December 2026). Apache-2.0. GitHub reported 29,062 stars. The README opens with "Vibe Kanban is sunsetting" and links an announcement. The product is a browser kanban: issues, a workspace per agent with a branch, a terminal, and a dev server, inline diff comments, a preview browser, and pull requests. Named agents include Claude Code, Codex, Gemini CLI, Copilot, Amp, Cursor, OpenCode, Droid, and Qwen Code. `DISABLE_WORKTREE_CLEANUP` in the README's environment table is the worktree evidence. There is no skill or schedule story in the overview. The sunset is a maintenance fact, not a reason to lower the shape score. Sum 9, score 6. I would not build on it.

## Shared ancestry, and projects that are not peers

Steve Yegge's beads (`gastownhall/beads` in the Gas Town Hall org) are the ledger Gas Town runs on and the idea SASE's bead system acknowledges. Beads alone do not launch agents or land patches. I would score the ledger, as a product, at **4**: real shared design, and not an orchestrator.

These are the wrong layer, and I would not put them on a short list of SASE substitutes:

| Score | Kind | Examples | Why the score stays low |
| ---: | --- | --- | --- |
| 2 | Agent frameworks | CrewAI, LangGraph, AutoGen | They define agent loops in code. SASE and Paperclip both refuse that job. |
| 2 | A single agent | OpenClaw, Hermes, and each CLI SASE already wraps | Paperclip's slogan treats OpenClaw as the employee. SASE treats the CLI as a provider. |
| 3 | In-harness swarms | Ruflo and similar Claude Code orchestrators | They run inside one agent, not above a fleet of foreign CLIs. |

I did not open those trees for this pass. The scores are category scores from their public positioning, so a lead who needs a finer number should re-read them. Conductor and Nimbalyst (formerly Crystal) showed up in December 2026 roundups as desktop workbenches. I did not score them. Conductor's ownership has been in flux in those writeups, and I did not get a primary tree.

## How to use this

If the question is "is Paperclip basically SASE, with a web UI," the answer is no. The shared sentence is "a control plane over the coding CLIs you already pay for." After that sentence, Paperclip organizes a company around goals, heartbeats, and dollar budgets, and SASE organizes one developer's engineering around workspace clones, a TUI, beads, and host-owned landing.

If the question is "what should we study when we want prior art for SASE's actual shape":

- Gas Town, for git-backed work that survives restarts, a capacity scheduler, and a merge queue. Read it next to SASE's bead and workspace docs, and expect the role names (Mayor, polecats, Refinery) to be their design, not ours.
- Orchestrator, for the supervised path from a task to a pull request with CI and review fed back to the owning worker. The evidence is the v0.16.2 manual, and a checkout would make this firmer.
- Orca, for a personal multi-agent workbench over the same CLIs, including Grok, Muse, and Antigravity, once the tree can be cloned.
- CLI Agent Orchestrator, for skills, memory, and scheduled flows on a local supervisor, with the caveat that it does not isolate git state by default.

Paperclip is still the right prior art for org-scoped secrets, skill versioning, and a hard spend stop. Those are the pieces SASE does not have. They are not a reason to treat the products as interchangeable.

## Evidence limits

- Orca's checkout failed with "Out of diskspace" during `git clone` of a repository GitHub sizes at about 5.6 GB. The failed temporary directory was removed by the open command. Orca's score uses orca.dev (pages dated 18–20 December 2026) and GitHub metadata. I did not read `README.md` from a tree.
- Orchestrator's tree was not cloned, for the same disk constraint (about 1.2 GB). The score uses docs.orchestrator.inc, which says it matches v0.16.2 from 19 December 2026, plus the GitHub API record from 20 December 2026.
- Star counts and license identifiers for the size check came from the GitHub API on 20 December 2026. They move.
- Paperclip's public docs and its in-repo experimental note disagree in tone about whether isolated workspaces are a hidden prototype or a flag-gated feature. I treated the route gate, the release notes through v2026.1214.0, and `doc/experimental/issue-worktree-support.md` as the code-side evidence: the runtime exists, and it is off until the instance flag is on.
- I did not run any of these products. Similarity here is product shape from primary docs and trees, not a measured workflow bake-off.
- Peer reports from this swarm were not read.

## Sources

SASE, this workspace, read 20 December 2026:

- `README.md`
- `docs/concepts/index.md`, `agents.md`, `work-units.md`, `landing.md`, `automation.md`, `prompts.md`, `memory.md`, `providers.md`
- `docs/reference/agents/workspaces.md`
- `docs/reference/work-units/beads.md`
- `docs/reference/providers/usage.md`, `docs/reference/providers/routing.md`

Paperclip checkout `sase/repos/external/gh/paperclipai/paperclip`, commit `1da59af4f3`:

- `README.md`
- `docs/start/architecture.md` (stale adapter list)
- `doc/experimental/issue-worktree-support.md`
- `docs/guides/board-operator/execution-workspaces-and-runtime-services.md`
- `ui/src/components/IsolatedWorkspacesRouteGate.tsx`
- `packages/adapters/*/package.json`
- `releases/v2026.1207.0.md`, `releases/v2026.1214.0.md`
- Published concepts: https://docs.paperclip.ing/guides/welcome/key-concepts/ and https://docs.paperclip.ing/guides/welcome/what-is-paperclip/

Other checkouts:

- Gas Town `gastownhall/gastown` `c781c120`, `README.md`
- Multica `multica-ai/multica` `499642a7d`, `README.md`, `LICENSE`
- Symphony `openai/symphony` `be10a1b`, `README.md`, `SPEC.md`
- Claude Squad `smtg-ai/claude-squad` `070eb93`, `README.md`
- Vibe Kanban `BloopAI/vibe-kanban` `09576b3e6`, `README.md`
- CLI Agent Orchestrator `awslabs/cli-agent-orchestrator` `e39ca0f3`, `README.md`

Docs sites used where a checkout was not available:

- https://orca.dev/docs , https://orca.dev/docs/first-session , https://orca.dev/docs/activity , https://orca.dev/docs/cli/orchestration , https://orca.dev/docs/model/agents-sessions
- https://docs.orchestrator.inc/ and https://docs.orchestrator.inc/plugins/workspaces/worktree.md
