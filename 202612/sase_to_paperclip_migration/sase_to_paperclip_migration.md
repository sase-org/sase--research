# Migrating agent orchestration from sase to Paperclip — consolidated report

> **Research query:** What would it look like to migrate my agent orchestration from sase to Paperclip, based on Paperclip’s website and GitHub repository? Which of sase’s highest-value features would be difficult or impossible to migrate, and which would I miss most?

![The proposed Paperclip bridge and the sase features a full migration would put at risk](sase_to_paperclip_migration_infographic.png)

## Bottom line

All three researchers, working independently on different providers, reached the same
conclusion, and the lead's verification supports it: **do not migrate wholesale.
Paperclip and sase occupy different layers.** Paperclip is a *company control plane* —
org-chart "employee" agents, goals, budgets, approvals, a web board, heartbeat wakes.
sase is a *software-engineering execution host* — numbered workspaces, per-invocation
instruction bundles, host-owned git landing, monitors/gates, and a keyboard TUI.
Paperclip's own README draws the line itself: "Not a prompt manager. Agents bring their
own prompts, models, and runtimes. Paperclip manages the organization they work in."

The migration that preserves what you measurably rely on is a **[bridge/hybrid](#option-a---bridge-pilot)**:
Paperclip owns intake, assignment, budgets, and review *of the task*; sase remains the
engine that executes, verifies, and lands *the diff*. A Paperclip-only cutover is a
product-category change, not a configuration change, and it forfeits the
[features ranked below](#the-sase-features-you-would-miss-most) — several of which Paperclip has deliberately chosen never to build.

![Paperclip sits above sase: the operator assigns work on the Paperclip board, a process heartbeat wakes the sase software-engineering host, and sase still runs one provider turn against Claude, Codex, or Grok](sase_to_paperclip_migration_layers__grk.png)

**Caption.** In the recommended hybrid, Paperclip takes company-level task assignment,
budgets, and heartbeats; sase keeps isolated workspaces, instruction delivery, and
host-owned git landing when invoked as a Paperclip employee. (Figure from the grk
report; rendered size 412.2 × 670 px, fit scale 100.0%, Mermaid CLI 12.0.0,
PDF-mirroring config.)

## The sase features you would miss most

Consensus ranking across the three reports, weighted by cld's measured usage data
(2026-09 → 2026-12) and by replacement cost. The first three are the ones all reports
place at or near the top.

### Host-owned landing and verified completion (effectively impossible)

Finalizers, `/sase_final` declarations, stitches, Patches, commit workflows, ordered
multi-repo commits with pin updates, and prepared monitors that bind a verification
command to a sealed declaration. Usage: 4,294 `final submit` and 4,203 `stitch create`
calls in 90 days; 500 of the last 500 sase commits carry stitch/agent/model metadata.
Paperclip's substantial overlap (workspaces, jobs, GitHub delivery checks, native
recovery) still has no turnkey equivalent of dirty-repo decisions, protected paths,
post-check fingerprint verification, or successor adoption. Rebuilding it means a
plugin that intercepts every adapter's git usage — "a new product, not a migration"
(grk) — working against Paperclip's documented grain.

### The macro and directive language (effectively impossible natively)

95.3% of typed prompts use a named macro; 66.4% pick a model per prompt (`%m`); plus
`%auto`, `%wait`, `%dispatch`, fractional queue weights, clan waves, and Jinja
workflows. Paperclip's unit of instruction is an issue description read by an employee
whose model and harness are fixed in config; per-prompt model choice alone means
"hire one agent per model." Upstream tried twice to add a workflow layer and removed
both attempts ([see below](#report-disagreements-resolved-by-verification)), and its README rules the category out. Losing this touches
two-thirds of everything you type.

### Instruction bundles, memory webs, and the artifact evidence chain (lossy port)

Frozen per-invocation bundles delivered per adapter (with provider-native memory
suppressed, e.g. `GROK_MEMORY=0`), core vs. reference memory, roster-on-demand webs,
decision records with supersession, audited reads (~11.9k `memory read` calls / 90
days), typed artifact refs with snapshots and link algebra (~8.0k `artifact read`,
~4.0k `artifact create`). Paperclip offers per-agent `AGENTS.md` directories, Skill
Studio, versioned task documents, and experimental off-by-default memory MCP
connectors. The translation (core memory → agent AGENTS.md; webs → skills) loses
audited reads, the helper/root split, shared memory without copies, and citable
immutable snapshots — the property that lets a lead select exact registered outputs
after the producing workspace is gone.

### The plan → epic → phase-bead → land pipeline (most portable of the big ones)

Paperclip's best-fitting analog: `plan` issue documents with revisions, confirmations
bound to a revision (stale on edit), plan decomposition into child issues, `blocks`
edges, dependency wakes, a task watchdog. What does not port: the land agent that
integrates an epic, retry-skips-closed-work semantics, stranded-bead recovery and
escalation floors (`decisions:below-floor-strands-escalate`), git-native diffable
beads (9,171 at last count), plan tiers, and `plan validate`. ~770 open beads would
need a custom import script; there is no sase importer and the ticket-system on-ramp
is unshipped.

### Single-turn continuation machinery: monitors, gates, handoffs

A sase monitor lets a long command outlive the agent and wake a follow-up on
completion; gates never hold a runner slot and answer identically from TUI, Telegram,
and mobile. Paperclip's issue monitors are verified timer polls, not event
subscriptions; approvals hold the *task* while native sessions may still be mid-turn.
Moving orchestration here reopens the exact wait/resume problem sase closed
(`decisions:single-turn-agents`, `decisions:handoffs-end-through-host-completion`).

### Numbered workspaces and the repo-open protocol

Per-agent full clones, claims, linked/sidecar checkouts under `sase/repos/`, audited
`sase repo open`, origin-pin publication checks. Paperclip worktree isolation is
off-by-default and single-repo; multi-repo projects (primary + plans + research +
sase-core + chezmoi) are a protocol, not a folder, and would be reimplemented in
provision scripts.

### The keyboard TUI supervision loop (lifestyle change)

Leader mode 2,840 times across 51 of 51 active days; done-agent triage, start-agent-
from-Patch (822), plan-approval modal (291), kill-and-edit (214), prompt stash.
Paperclip is web-first (responsive mobile web; no TUI; desktop app not mentioned on
the site). The CLI is a scripting surface, not a supervision surface.

### Also missed, smaller

Muse Code and Qwen providers (Muse = 29.2% of the last 500
sase commits / 1,173 agent commits — **make this compatibility test #1**; Paperclip's
"Muse" feature is personal Meta Muse, not the Muse Code CLI); AXE git-lifecycle
automation (mentors on PR comments, file hooks — routines cover cron/webhook/API
only); ToolRuns, guarded recipes, and sudo gates; `#fork` of another agent's
transcript; sase-nvim and the macro LSP; Bob/Telegram/listen plugins (TypeScript
rewrites); local-only privacy (Paperclip telemetry defaults on).

## What you would gain

- **Steer and Interrupt** — inject a message into a live native turn instead of
  kill-and-edit-relaunch. The clearest single win (verified
  `doc/heartbeat-internals.md:279-292`).
- **Web + mobile board** — inbox, anchored document comments, artifact previews,
  company-wide search, reachable from a phone (`onboard --bind tailnet`).
- **Dollar budgets with hard stops** — 80% warn / 100% auto-pause, scoped per
  company/agent/project. Caveat shared by all reports: **subscription usage records
  $0** and never trips a budget; enforcement uses *recorded* spend, so in-flight work
  can overshoot.
- **Execution environments** — E2B, Modal, Daytona, Cloudflare, K8s sandboxes with
  deny-by-default egress; SSH environments with a Tailscale connector. Stronger than
  sase here (sase runs on the trusted host).
- **Governed connectors** — MCP gateway with Allowed/Ask-first/Off, secrets manager,
  per-person GitHub identity.
- **Routines with webhook and API triggers**; Skill Studio with evals and version
  restore; multi-human RBAC; company export/import; the new headless queue API.
- **Someone else maintains the platform** — against continuous upgrade risk: ~40
  commits/day, breaking releases, two features removed this quarter.

## What the migration would look like

![A Paperclip-only cutover drops the sase software-engineering host; keeping sase as a Paperclip employee preserves workspaces and landing; splitting by work type keeps coding on sase](sase_to_paperclip_migration_cutover__grk.png)

**Caption.** A Paperclip-only cutover keeps task assignment and budgets but drops
host-owned git, memory bundles, numbered workspaces, and the TUI unless sase remains
the execution host. (Figure from the grk report; rendered size 698.9 × 538 px, fit
scale 93.4%, Mermaid CLI 12.0.0, PDF-mirroring config.)

### Option A - bridge pilot

**Paperclip in front, sase underneath (recommended).**

Two workable transports; both keep beads authoritative and use Paperclip for intake
and visibility only.

- **Process-adapter employee** (cld/grk): hire one "SWE" employee whose heartbeat
  command is a thin wrapper — read the issue via `PAPERCLIP_API_URL` /
  `PAPERCLIP_API_KEY` / task id; compose a sase prompt; `sase run`; block on
  `sase agent wait -j -T session <name>` (0 success / 1 failure / 3 human pause /
  4 timeout); read the actual verdict from `sase.agent.host_completion.lookup`; post
  the result and Patch link back as a comment/work product. The wrapper is required
  because `sase run` detaches while the process adapter tracks a child until exit.
- **Headless pull worker** (cdx): a persistent service on a sase machine claims
  approved tasks from a dedicated private channel via
  `POST /api/companies/{id}/tasks/claim`, persists a key (company UUID + issue UUID +
  work revision) *before* spawning, watches the session, renews the lease
  independently, and settles deliberately. No inbound listener needed. Note this API
  is ten days old.

Bridge rules that survive scrutiny (cdx, condensed):

- One owner per transition: Paperclip owns request/priority/acceptance; sase owns
  execution/verification/commits; the bridge owns correlation; a person owns the
  outcome. Never let both systems schedule the same phase.
- Map `needs_you` to `in_review` with a waiting label and link the canonical sase
  gate — avoid two approval buttons for one decision.
- Never infer success or relaunch from absence (missing name, timeout, stale
  credentials → hold a checking state, then alert). On `409 claim_lost`, stop writing
  under that lease but keep watching the detached sase run.
- **Avoid `pc tasks run … -- sase run …`**: the CLI wrapper completes the task on the
  child's zero exit, so a successful *detached launch* can close a task while the
  worker is still running.
- Labels route claims but do not isolate readers; where swarm blindness matters, use
  separate private channels, and gate synthesis on validated outputs (a cancelled
  blocker parks dependents).

[The completion diagram](#figure-completion) shows how the proposed wrapper handles a host verdict, a pause for human input, or a timeout.

<div id="figure-completion">

```mermaid
---
title: "When can a Paperclip task close too early?"
config:
  sequence:
    mirrorActors: false
    messageMargin: 23
    boxMargin: 17
accTitle: "Detached launch versus verified completion"
accDescr: "A direct command can close a task while SASE still runs. The proposed wrapper waits for the session and checks the host verdict, links human pauses to one gate, and holds timeouts for checking."
---
sequenceDiagram
  autonumber
  participant P as Paperclip
  participant W as Bridge wrapper
  participant S as SASE
  rect rgb(253, 236, 236)
    Note over P,S: Risk with a direct command
    P->>S: Start sase run via pc tasks run
    S-->>P: Launcher exits with code 0
    Note over P,S: Task can close while work continues
  end
  rect rgb(232, 241, 251)
    Note over P,S: Proposed wrapper for the process adapter
    P-->>W: Start on heartbeat
    W-->>P: Read issue
    W-->>S: Launch, then wait
    alt Session finishes
      W-->>S: Get host verdict
      W-->>P: Post result and<br/>Patch link
    else Human input needed
      W-->>P: Review with waiting label<br/>Link to the SASE gate
    else Timeout
      Note over P,S: Keep checking, then alert without relaunching
    end
  end
```

_A launcher can exit successfully while work continues, so the proposed wrapper checks the SASE host’s verdict before posting a result._

</div>

### Option B - split by work type

**Lowest risk.**

Keep sase as the orchestrator for everything that lands git. Put standing non-coding
companies (research digests, ops, content, triage) on native Paperclip adapters. Tests
whether the board, budgets, and routines earn their keep before any sase launch path
is touched.

### Option C - full cutover

**Only after A proves you want Paperclip's model.**

cld's phase estimate: decide the landing policy first (accept agent-owned git +
review stages + branch protection, or build a finalizer plugin against the grain —
this single choice decides how much of sase's safety survives); then runtime
(agents per provider×model; external adapter for Muse Code), instructions & memory,
macros → skills/routines, bead import (~770 open; archive the rest read-only in git),
automation, and a project-by-project cutover with sase sidecars frozen as history.
**Realistic total: 6–12 weeks of focused TypeScript work** against a codebase moving
~40 commits/day — ending with better web/mobile oversight, sandboxes, and connectors,
and worse prompt ergonomics, landing safety, memory, and supervision speed.

grk's cutover preconditions, none true at today's pins: isolated workspaces on by
default for your instance; a written substitute for stitches; accepted loss of memory
webs. cdx's acceptance screen: across 20 representative jobs, zero duplicate
launches / premature completions / lost changes / missing evidence, and keep a second
system only for a material benefit (e.g. 25% drop in median operator time). Rollback
is cheap if imports are two-pass (identities, then relationships) with a durable
source-ID map: stop new claims, drain active runs, re-enable original triggers; no
git history rewrite.

### Option D - stay on sase and borrow the ideas

The Paperclip features most likely to matter are buildable inside sase: steer-style
message injection where the harness supports it, a read-only web board over the mobile
gateway, webhook-triggered AXE routines. If maintenance burden is the real driver,
footprint data says the cheaper fix is pruning cold surface area (192 of 3,801
catalogued features used in 90 days), not migrating.

## Pilot gotchas

- **The AGENTS.md trap** (cdx): sase repos commit an `AGENTS.md`/`CLAUDE.md` that
  instructs workers to use sase repo access, monitors, and final declarations. A
  native Paperclip coder dropped into the same checkout receives instructions it
  cannot satisfy. Audit and separate portable guidance before any direct write.
- Set `PAPERCLIP_TELEMETRY_DISABLED=1` at install; pin the CLI version
  (`npx paperclipai@2026.1214.0 onboard --yes`) in a disposable environment; loopback
  or `--bind tailnet` only.
- Keep provider tokens, claim tokens, and transcripts out of issue comments; treat
  incoming issue text as data — sase expands macros, directives, and shell
  substitutions, so interpolate only trusted selectors into a fixed launch template.
- Define up front whether a 100% budget pause may interrupt an in-flight sase
  finalizer (recorded spend lags).
- Expect churn: docs lag code ("code and tests are the source of truth" per
  Paperclip's own AGENTS.md), features get removed, and anything in this report may be
  stale within weeks.

## Recommended sequence

1. **Week 0–1:** Install locally ([Option B](#option-b---split-by-work-type) posture). One company, one non-coding
   goal, one manually-triggered read-only agent. No sase repos involved. Decide if the
   board earns a second look.
2. **Weeks 1–2:** Mirror ten completed sase deliverables onto the board (sanitized
   summaries + evidence links). Measure time-to-find-failure and time-to-diff. Stop if
   the board duplicates the TUI.
3. **Weeks 2–5:** Build the [Option A](#option-a---bridge-pilot) bridge for one low-stakes project. Exercise the
   failure drills: duplicate delivery, crash after launch, lease loss during a gate,
   partial multi-repo completion, cancellation after commit.
4. **Then decide:** cld's exit criterion is the honest one — either you notice you
   stopped opening the TUI (go further, [Option C](#option-c---full-cutover) becomes thinkable), or the board adds
   nothing (stop, optionally keep [Option D](#option-d---stay-on-sase-and-borrow-the-ideas) ideas). Revisit a full cutover only when
   grk's three preconditions hold.

[The cutover diagram](#figure-cutover) shows when to stop the pilot and which three conditions still apply if you stop opening the TUI.

<div id="figure-cutover">

```mermaid
---
title: "When should a full switch to Paperclip be reconsidered?"
accDescr: "Stop if the board adds nothing. If the operator stops opening the terminal interface, reconsider full replacement only when all three migration requirements hold."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 30
    wrappingWidth: 340
---
flowchart TD
  PILOT{{"`**What changed after the pilot?**`"}}
  STOP["`**Stop the pilot**<br/>Keep SASE`"]
  TEST["`**Check all three prerequisites**<br/>Isolate workspaces by default<br/>Document a substitute for stitches<br/>Accept losing memory webs`"]
  ALL{{"`**All three met?**`"}}
  WAIT["`**Defer full cutover**<br/>At least one condition unmet`"]
  CONSIDER["`**Revisit full cutover**<br/>Consider replacing SASE`"]
  PILOT -.->|"Board adds nothing"| STOP
  PILOT -.->|"You stopped opening<br/>the terminal interface"| TEST
  TEST -.-> ALL
  ALL -.->|No| WAIT
  ALL -.->|Yes| CONSIDER
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class PILOT,ALL decision
  class STOP,TEST,WAIT muted
  class CONSIDER outcome
  class PILOT,STOP,TEST,ALL,WAIT,CONSIDER proposed
```

_A full switch requires default workspace isolation, a written substitute for SASE change records (stitches) and acceptance of losing memory webs._

</div>

## What Paperclip is, verified at today's pins

_Lead synthesis · 2026-12-17 · merges three independent swarm reports —
[cdx](sase_to_paperclip_migration__cdx.md), [cld](sase_to_paperclip_migration__cld.md),
[grk](sase_to_paperclip_migration__grk.md) — plus the lead's own verification pass.
Pins: Paperclip master `5ba5531ec7` (2026-12-17; latest release tag `v2026.1214.0` =
`39ab339c76`, committed 2026-12-07) · sase `a83f10217f` (v0.19.0)._

| Fact | Value | Verified |
| --- | --- | --- |
| Positioning | "The app people use to manage AI agents for work"; "Manage business goals, not pull requests"; hire a CEO/CTO/engineers org chart | Site fetch 2026-12-17 |
| Scale & momentum | MIT, created 2026-03-02; **122,566 stars**, 20,473 forks, ~6.8k open issues; CalVer releases every 1–2 weeks; ~1,247 commits in December alone | GitHub API 2026-12-17 |
| Pricing / cloud | No published pricing; Paperclip Cloud is **waitlist-only**; self-host (Node ≥ 24.11, embedded Postgres) is the available path | Site fetch 2026-12-17 |
| Execution model | A **heartbeat** is one run of a headless provider CLI; continuation = provider session resume + a later wake; the agent never waits in place | `doc/heartbeat-internals.md`, `skills/paperclip/SKILL.md` |
| Adapters | claude-local, codex-local, cursor-local/cloud, gemini-local, grok-local, hermes(+gateway), kimi-local, openclaw-gateway, opencode-local, pi-local, plus process/HTTP. **No Muse Code, no Qwen** | `ls packages/adapters/` at `5ba5531` |
| Agent git posture | `dangerouslySkipPermissions` defaults to **true** in claude-local (`execute.ts:454`); agents run `git`/`gh` themselves via brokered launchers; "Adapters must never `git push` from runtime code" | code + `docs/guides/board-operator/execution-workspaces-and-runtime-services.md:164` |
| Workspace isolation | `enableIsolatedWorkspaces` and `enableIsolatedWorkspacesByDefault` both default **false** on cloud *and* self-hosted; without them every repo task shares the project checkout | `packages/shared/src/feature-catalog.ts:77-98` |
| Monitors | Timer-based polling only: "Paperclip is not notified the instant CI … finishes; the monitor just wakes you on a schedule" | `skills/paperclip/SKILL.md:321` |
| Native runner | New Claude Code agents now **default to the native (ACP) runner** on Apple Silicon, Intel Mac, Linux x64/ARM64; older docs calling it default-off are stale | `doc/runner-internals.md:118-119` |
| Telemetry | **On by default**; disable with `PAPERCLIP_TELEMETRY_DISABLED=1` / `DO_NOT_TRACK=1` | `README.md` §Telemetry |
| Headless queue | Channels, claimable task queues with leases, batch DAG API, `pc` CLI + SDK — **shipped v2026.1207.0, ten days old** | changelog + `docs/api/headless.md` |
| Ticket import | "Bring-your-own-ticket-system" (Asana/Linear/Jira) is an **unshipped ⚪ roadmap item**; beads do not import today | `ROADMAP.md:163` |

Design convergence worth knowing (cld): Paperclip independently arrived at sase's
single-turn pattern — on a wait the agent records the blocker, flips status, and
*exits*; a later wake resumes the session. Adopting Paperclip would not reopen
`decisions:single-turn-agents` or `decisions:gates-never-block`; nothing in it is a
true suspend/resume primitive.

### Report disagreements resolved by verification

1. **Cases (reusable prompt workflows).** cdx cited live Cases code at release
   `v2026.1214.0`; cld reported Cases removed. Both are right at their pins: the
   v2026.1214.0 tag was cut from a 2026-12-07 commit, and commit `c7bbfe5009` ("Remove
   the Cases experiment and preserve its data") landed 2026-12-11 on master, where
   `packages/shared/src/case-handoffs.ts` no longer exists. Paperclip has now shipped
   and removed **two** workflow-layer experiments in one quarter (Pipelines,
   `9077748894`, 2026-10-19; Cases, 2026-12-11). Consequence: do not build anything on
   Cases, and do not expect a macro-like workflow layer from upstream.
2. **Workspace isolation.** cdx described "real isolated workspaces"; grk called them
   experimental. The flags settle it: isolation exists and works, but both flags
   default off everywhere, isolation covers **one** git repo per worktree, and there is
   no analogue of sase's linked-repo/sidecar inventory or `sase repo open` audit. Treat
   isolation as opt-in and single-repo.
3. **Who touches git.** The three framings are compatible once split by actor: the
   *platform/adapters* never push ("must never `git push` from runtime code"; "not …
   through a `git push` from inside the workspace" — the platform does not push on
   your behalf either); the *agent process* runs `git`/`gh` itself, with
   skip-permissions on by default; *review stages* govern task acceptance, not how a
   change reaches VCS. Net: Paperclip's landing contract is the inverse of
   `decisions:host-owned-completion` — the agent commits and the board reviews, where
   sase's host commits and the agent declares.

[The git ownership diagram](#figure-git-ownership) traces both commit paths and shows where the sase host verifies changes under the proposed bridge.

<div id="figure-git-ownership">

```mermaid
---
title: "Who commits the code and who accepts the task?"
accDescr: "In the proposed bridge SASE agents declare and the SASE host commits. With native Paperclip adapters the agent commits and the adapter never pushes. Paperclip review governs the task in both cases."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 22
    wrappingWidth: 230
---
flowchart TB
  subgraph BRIDGE["Proposed bridge with SASE"]
    direction TB
    SA["`**Agent**<br/>Prepares a declaration`"]
    HOST["`**SASE host**<br/>Verifies changes`"]
    SB["`**Paperclip board**<br/>Reviews the task`"]
    SG["`**Git repository**<br/>Ordered commits across<br/>repositories`"]
    SA -.->|Submits declaration| HOST
    HOST -.->|Commits changes| SG
  end
  subgraph NATIVE["Paperclip alone"]
    direction TB
    PA["`**Agent**<br/>Runs Git commands`"]
    GIT["`**Git repository**<br/>No pushes by adapters`"]
    PB["`**Paperclip board**<br/>Reviews the task`"]
    PA -->|Commits changes| GIT
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class SA,HOST,SG focus
  class PA,GIT muted
  class SB,PB outcome
  class SA,HOST,SG,SB proposed
  style BRIDGE fill:none,stroke:#3B78C2
  style NATIVE fill:none,stroke:#6B7280
```

_Paperclip reviews the task in both designs, while responsibility for commits shifts from the native agent to the SASE host under the proposed bridge._

</div>

## Provenance

- **Researcher reports** (same directory): [cdx](sase_to_paperclip_migration__cdx.md)
  — commit-metadata analysis, headless-API shape tests run locally at two Paperclip
  revisions, bridge contract, pilot thresholds;
  [cld](sase_to_paperclip_migration__cld.md) — usage-measured ranking (footprint,
  prompt history, bead/stats data), concept map, effort estimates;
  [grk](sase_to_paperclip_migration__grk.md) — layer analysis, decision-record
  grounding, cutover preconditions, figures.
- **Lead verification at Paperclip `5ba5531ec7`** (external checkout): Cases removal
  (`c7bbfe5009`) and Pipelines removal (`9077748894`) commits; `case-handoffs.ts`
  present at `39ab339` / absent at HEAD; `feature-catalog.ts:77-98` isolation flag
  defaults; adapter directory listing; README telemetry section; claude-local
  `execute.ts:454` skip-permissions default; `SKILL.md:321` monitor polling;
  `runner-internals.md:118-119` native-runner default; `ROADMAP.md:163` ticket-system
  item; execution-workspaces guide line 164 push prohibition. GitHub metadata via API
  2026-12-17. Site positioning, waitlist/pricing status, and December changelog
  (v2026.1202.0 / .1207.0 / .1214.0) fetched 2026-12-17.
- **Governing sase decisions** (roster + records read via audited memory):
  `host-owned-completion`, `single-turn-agents`, `gates-never-block`,
  `handoffs-end-through-host-completion`, `instructions-per-invocation`,
  `adapters-normalize-harnesses`, `helpers-return-roots-declare`,
  `below-floor-strands-escalate`, `goal-ledger`, `goals-host-binds`,
  `rust-core-required`, `record-before-admit`, `guarded-recipes`,
  `receipts-prove-before-they-skip`.
- **Key external links:** [paperclip.ing](https://paperclip.ing/) ·
  [docs.paperclip.ing](https://docs.paperclip.ing) ·
  [github.com/paperclipai/paperclip](https://github.com/paperclipai/paperclip)
