# Which Software Factory Is the Most Mature?

**Date:** 2026-12-20 · **Scope:** the 32 agent-orchestration projects from the
[SASE vs. Paperclip peer survey](../sase_vs_paperclip_and_peer_orchestrators/sase_vs_paperclip_and_peer_orchestrators__final.md),
plus SASE as an unranked reference · **Maturity means:** how many of the 10 features critical
to a software factory each project actually ships. Each feature scores 0–1 and the 10 scores
add up to a rating out of 10.

---

## Bottom line

- **Most mature: Gas City, 9.5 / 10.** It gets full credit on 8 of the 10 features. It also has
  real release history: v1.5.3, about 8.2k commits, 1.7k ★, MIT license. It loses points on
  only two things: it has no curated project-memory store, and its sandbox (Kubernetes pods) is
  opt-in.
- **Four projects tie at 9.25:**

  | Project | Stands out for | Caveat |
  |---|---|---|
  | **Gas Town** | The most battle-tested of the leaders | Its README now steers new users to Gas City |
  | **Kraft** | The strictest gated spec → plan → verify → merge chain | 16 ★ |
  | **Bernstein** | The strongest verification and signed receipts | Beta, one maintainer |
  | **MAIster** | The richest workflow DSL | No tagged release, 11 ★ |

  Differences under 0.5 points are within rubric noise. Release history is what separates
  Gas City from these four.
- **Popularity does not mean completeness.** Paperclip (7.75, 123k ★), Multica (7.5, 61k ★),
  Orchestrator.inc (7.5, 16k ★) and Orca (6.75, 198k ★) all ship far fewer factory parts than
  the leaders. They most often lack automated landing, enforced gates, or default isolation.
- **SASE scores 9.0 on the same rubric.** It is shown for reference and is not ranked. It gets
  full credit on 6 features. It loses a quarter point on each of four:
  - sandboxing
  - host-enforced test gates before landing
  - a merge-queue or CI-repair loop
  - a watchdog for hung agents
- **Two features are weak across the whole field:**
  - **Delivery and landing** (average 0.58): only 5 of 32 projects automate merges *and*
    repair loops.
  - **Triggers** (average 0.59): 6 projects have no automation triggers at all.

  Isolation is even rarer at full credit: only Ordewell and Claude Code combine a per-task
  checkout with a default-on boundary. For Ordewell that boundary is a permission mode; for
  Claude Code it is a cloud VM.

![Ranked bar chart of maturity scores. Gas City leads at 9.5. Gas Town, Kraft, Bernstein and MAIster tie at 9.25. SASE is shown in gray at 9.0 as a reference. Archon and Shep follow at 8.25 and Claude Squad is last at 3.25.](software_factory_maturity_ranking.png)

*Figure 1. Five projects clear 9 / 10. Most of the field, 17 of 32, sits in the 5–6.9
"partial factory" band.*

---

## What counts as "critical": the 10-feature rubric

A software factory turns intent, such as a goal or an issue, into verified, merged code with
little human attention. The rubric scores the 7 features that make up that loop, plus the 3
always-on operations features that keep the loop running without a human babysitter.

```mermaid
---
title: "What must a software factory do end to end?"
accTitle: "The ten software-factory features used as the maturity rubric"
accDescr: "Three always-on operations features (triggers, resilience, observability) start and supervise a four-stage core loop: plan (planning, orchestration), build (agent breadth, isolation), prove (verification, human gates), and ship (delivery and landing); failed proof loops back to planning."
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 18
    wrappingWidth: 240
---
flowchart TD
  OPS["`**Always-on operations**<br/>F8 Triggers: cron, events, trackers<br/>F9 Resilience: watchdogs, resume, failover<br/>F10 Observability: live UI, cost, alerts`"]
  subgraph LOOP["Core loop: intent to merged code"]
    direction TB
    PLAN["`**1. Plan**<br/>F1 Planning & context<br/>F2 Orchestration & workflows`"]
    BUILD["`**2. Build**<br/>F3 Agent breadth<br/>F4 Isolation & safety`"]
    PROVE["`**3. Prove**<br/>F5 Verification & review<br/>F6 Human-in-the-loop`"]
    SHIP["`**4. Ship**<br/>F7 Delivery & landing`"]
    PLAN -->|dispatches tasks| BUILD
    BUILD -->|hands over diff| PROVE
    PROVE ==>|approved| SHIP
    PROVE -.->|fails: rework| PLAN
  end
  OPS -.->|start and supervise| LOOP
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class PLAN,BUILD,PROVE focus
  class SHIP outcome
  class OPS muted
  style LOOP fill:none,stroke:#3B78C2
```

*Figure 2. A factory plans, builds in isolation, proves the result, and ships it. Failed proof
loops back to planning, and three always-on features start and supervise the whole loop.*

| # | Feature | Full credit (1.0) requires | Typical partial (0.5) |
|---|---|---|---|
| F1 | Planning & context | Goal or issue → spec → plan → tasks, **plus** persistent project memory | One spec or plan step, or tracker intake only |
| F2 | Orchestration & workflows | An authorable DAG or pipeline with dependencies, fan-out and fan-in, and waits on real completion | Parallel sessions or a simple linear chain |
| F3 | Agent breadth | 5+ agent CLIs with per-task runner and model routing | 2–4 CLIs |
| F4 | Isolation & safety | A per-task worktree or container by default, **plus** a default-on sandbox or permission boundary, **plus** multi-repo support | A per-task worktree or branch |
| F5 | Verification & review | Enforced test, CI or lint gates, **plus** a reviewer agent, **plus** evidence of done before close | Runs tests, or uses a reviewer prompt |
| F6 | Human-in-the-loop | Typed stage approvals, non-blocking questions, and session takeover | Basic approve or reject, or attach to a session |
| F7 | Delivery & landing | A merge queue or host-owned merge, **plus** CI-failure, conflict and review-comment repair loops | Commits and opens PRs |
| F8 | Triggers & automation | An always-on daemon with cron **and** event, webhook or tracker triggers | One trigger type |
| F9 | Resilience & recovery | Stall watchdogs, crash-safe resume, **and** rate-limit or quota failover | Retries or session resume |
| F10 | Observability & ops | A live dashboard or TUI, cost or usage tracking, chat or mobile notifications, **and** remote execution | One UI with live status |

**Scoring rule.** Full credit means the feature ships on the current default branch and users
can reach it. Anything opt-in-only, experimental, fixture-tested, or enforced only by a prompt
earns at most half credit for that element. Scores use 0.25 steps.

---

## Who ships what

![Heatmap of 33 rows (32 projects plus SASE) by 10 features. The leaders' rows are almost entirely dark blue. Agent breadth (F3) is the most complete column, with an average of 0.81 and 20 of 32 projects at full credit. Delivery and landing (F7, average 0.58) and triggers (F8, 0.59) are the weakest columns, and isolation (F4) has only 2 of 32 projects at full credit.](software_factory_maturity_heatmap.png)

*Figure 3. Agent breadth is now a commodity: 20 of 32 projects reach full credit. The hard
parts of a factory are automated landing (F7), triggers (F8), and real isolation (F4).*

Three things the heatmap shows:

1. **The leaders fail in different places.**
   - Gas City lacks a memory store.
   - Gas Town lacks typed approval stages and webhooks.
   - Kraft has no default sandbox, and work it triggers waits for a human to start it.
   - Bernstein's YAML runner marks a spawned agent node as done before it finishes.
   - MAIster puts autonomous landing behind a platform flag.
2. **Several mid-pack projects are one feature short of the top tier.**
   - Ordewell (7.25) is strong on isolation and orchestration but has no triggers (F8 = 0).
   - Archon (8.25) has a production-grade DAG and merge queue but supports only 3 runtimes and
     has no task decomposition.
3. **Session multiplexers top out near 5–6.** These are Agent Deck, Agent of Empires, Emdash,
   Vibe Kanban and Claude Squad. They score well on agent breadth and UI but have no verification
   gates or automated landing.

---

## Scorecard

**Readiness** is shown alongside each score but is not part of it. It lists version, GitHub
stars as of 2026-12-20, and project status. Ties share a rank.

| Rank | Project | Maturity | Readiness | Strongest at | Biggest gap |
|---:|---|---:|---|---|---|
| 1 | **Gas City** | **9.5** | v1.5.3 · 1.7k ★ · active | Bead-DAG formulas, review quorum, CI and merge-queue repair, order triggers, rate-limit ladder | No memory store; sandbox opt-in; needs a Dolt server |
| T2 | **Gas Town** | **9.25** | v1.2.1 · 19.2k ★ · active | Bisecting merge queue, Witness/Deacon watchdogs, typed memories, quota rotation | Few typed approval gates; do-it-yourself sandbox; no webhooks |
| T2 | **Kraft** | **9.25** | v2.7.0 · 16 ★ · young | Gated spec → plan → verify → MR chain, tip-pinned final review, takeover, remote workers | Sandbox off by default; triggered items wait for a human |
| T2 | **Bernstein** | **9.25** | v4.1.2 · 1.2k ★ · beta | Required lint, type and test gates; FIFO merge queue with CI autofix; signed receipts; 55 adapters | YAML runner releases dependents at spawn; sandbox opt-in; one maintainer |
| T2 | **MAIster** | **9.25** | no release · 11 ★ · beta | Flow DSL (DAG, consensus, waits), human nodes with takeover, artifact evidence gates | Autonomous landing behind a flag; no sandbox; tiny adoption |
| — | *SASE (reference)* | *9.0* | `31a0164cc4` · personal | Goal → plan → bead ledger, gate algebra and hijack, scheduler triggers, 7 CLIs, tiered memory | No sandbox; tests not host-enforced before landing; no merge queue or CI-repair loop; no hung-agent watchdog |
| T6 | Archon | 8.25 | v0.20.2 · 24.2k ★ · active | YAML DAG engine; head-pinned merge queue that routes failures back to the build queue | Only 3 runtimes; no decomposition or memory |
| T6 | Shep | 8.25 | v1.254.0 · 300 ★ · active | Analyze → requirements → plan pipeline, CI watch-fix, hung-worker sweeps | Bypass-permissions by default; cron and auto-merge are opt-in |
| 8 | Claude Code (native) | 8.0 | commercial | Workflows, cloud VM per task, PR auto-fix, stall restart | Single vendor; many parts are preview or Team/Enterprise only |
| T9 | Paperclip | 7.75 | canary · 123.3k ★ · active | Cron and webhook routines, typed approvals, watchdogs, 12 adapters | Isolation off by default; agents run git themselves; no merge automation |
| T9 | Rove | 7.75 | v0.9 · 204 ★ · active | Daemon triggers (CI, PR, issue, webhook), quota failover, multi-repo landing | No planning, memory or DAG; verification not enforced |
| T11 | Multica | 7.5 | v0.17.0 · 61.0k ★ · active | 31 CLIs, autopilots, multi-machine daemons | No sandbox, enforced gates or automated landing |
| T11 | Orchestrator.inc | 7.5 | v0.16.2 · 16.0k ★ · active | 40+ harnesses, CI/review/conflict nudges, remote hosts, mobile | Merge is user-triggered; no authorable DAG or memory |
| 13 | Ordewell | 7.25 | v0.17.9 · 233 ★ · beta | Editable DAG, default Guarded mode, host-owned multi-repo merges | No triggers; no reviewer agent; partial crash resume |
| T14 | Atlas ADE | 6.75 | v1.4.0 · 27 ★ · young | Separate reviewer seat, single-runway host merge | No scheduler, DAG or intake, by design |
| T14 | Orca | 6.75 | v1.4.316 · 198.5k ★ · active | 27 agents, automations, mobile push, SSH | Its task DAG is experimental; no enforced verification |
| T14 | Maestro | 6.75 | v1.0.6 · 3.7k ★ · active | Cue fan-out/fan-in pipelines, quota backoff | Isolation opt-in; the desktop app must stay open |
| 17 | Software Factory | 6.5 | v0.3.0 · 133 ★ · beta | Zero-credential sandbox, exact-SHA approvals | Most integrations are tested only against fixtures |
| 18 | AWS CAO | 6.25 | v2.6.0 · 2.0k ★ · active | Script workflows with journal resume, plan-approval gate | No git or PR landing; worktrees opt-in |
| 19 | Overstory | 6.0 | v0.11.0 · 1.3k ★ · **archived** | Merge queue with 4-tier conflict resolution, watchdog | Archived May 2026 |
| T20 | YYLO | 5.75 | v0.2.17 · 69 ★ · young | Ledger, evidence-and-repair steps | No daemon, PR flow or reviewer |
| T20 | Rudder | 5.75 | v0.7.24 · 302 ★ · active | Schedule and webhook automations | No git delivery; isolation not default |
| T20 | Agent Deck | 5.75 | v1.16.46 · 1.4k ★ · active | Standing orders, webhook watchers, phone UI | No verification or work units |
| 23 | Emdash | 5.5 | v1.2.19 · 6.4k ★ · active | 9+ CLIs, intake from 10 trackers, SSH | A human drives each step; no gates |
| T24 | NEEDLE | 5.25 | v0.6.55 · 33 ★ · alpha | Heartbeat reclaim, reapers, rate limits | No isolation (by design); no PR flow |
| T24 | OpenAI Symphony | 5.25 | v0.0.3 · 28.6k ★ · quiet since Sep | Tracker-driven isolated workspaces | Codex only; landing enforced by prompt; in-memory state |
| T26 | Agent of Empires | 5.0 | v1.30.0 · 5.5k ★ · active | Mobile approvals, push alerts, remote | Factory features are opt-in plugins |
| T26 | AI DevKit | 5.0 | cli 0.78 · 1.7k ★ · active | SDLC skills, SQLite memory | Its workflows are prompts; no triggers |
| T26 | Crewplane | 5.0 | v0.4.4 · 58 ★ · young | Markdown DAG, 9 CLIs | No triggers, gates or PR delivery |
| T26 | House Party Protocol | 5.0 | v2.15.2 · 10 ★ · young | Evidence-bound verification | Does not run agents itself; no triggers |
| T26 | Vibe Kanban | 5.0 | v0.1.48 · 29.1k ★ · **sunsetting** | Multi-repo worktree board | Company shut down; no automation |
| 31 | Contrabass | 4.75 | v0.5.1 · 233 ★ · quiet since Jul | Stall detection, backoff | No PR landing or approvals |
| 32 | Claude Squad | 3.25 | v1.0.20 · 9.0k ★ · slow | Clean tmux and worktree multiplexer | Nothing above session multiplexing |

*Unscored desktop worktree apps:* Conductor, Ivy Tendril, Paseo and T3 Code all land near
Emdash's 5–6 band. Meta acquired Conductor on 2026-11-04, and the app will get updates only into
early 2027.

---

## Feature-complete versus battle-tested

![Scatter plot of maturity score against GitHub stars on a log scale. Gas City, Gas Town, Bernstein and Archon are the only projects with at least 8 maturity and at least 1,000 stars. MAIster, Kraft and SASE are feature-complete but have little field use. Paperclip, Multica, Orca and Symphony are popular but are partial factories.](software_factory_maturity_vs_adoption.png)

*Figure 4. Only 4 projects have both a maturity of 8 or more and 1k+ stars: Gas City, Gas Town,
Bernstein and Archon. Kraft and MAIster match the leaders on features but have almost no users.*

How to read this when choosing a reference design:

- **Most complete and proven: Gas City.** Gas Town is the alternative if community size matters
  more than the newest features.
- **Most complete within a large community: Archon** (8.25, 24k ★). Its weak spots are runtime
  breadth and planning.
- **Best design ideas, more risk:**
  - Kraft, for gated SDLC and exact-tip review.
  - Bernstein, for receipts and enforced quality gates.
  - MAIster, for its workflow DSL and slot-freeing waits.

  All three are young or have very few users, so treat them as idea sources more than
  dependencies.

---

## Method, calibration and limits

- **Audit.** Four parallel source audits covered about 8 projects each. They read local
  checkouts pinned on 2026-12-20, opened through `sase repo open`, and consulted first-party
  docs only for Orca, Claude Code and repository metadata. Each score cites a file or doc.
  Commit pins:
  - **Repos:**
    - Gas City `9441a5423`
    - Gas Town `c781c120`
    - Kraft `69dc7a17ac`
    - Bernstein `762d6ebb1`
    - MAIster `13e11e1c7`
    - Archon `99f1610d0`
    - Shep `5b2be0b5`
    - Paperclip `2f06a67000`
    - Rove `dc2b39817`
    - Multica `499642a7d`
    - Orchestrator.inc `fb767ffc16`
    - Ordewell `7d697b0dc`
    - Atlas ADE `9a9ae32`
    - Maestro `8b09ec42a8`
    - Software Factory `2999a360`
    - AWS CAO `e39ca0f3`
    - Overstory `ff38f3f`
    - YYLO `6fe20ae3`
    - Rudder `2069830db`
    - Agent Deck `31e193d6`
    - Emdash `b1441ba90`
    - NEEDLE `23fdca1e`
    - Symphony `be10a1b`
    - Agent of Empires `6442b32c1`
    - AI DevKit `8de819fd`
    - Crewplane `08c089d`
    - House Party Protocol `9336de9`
    - Vibe Kanban `09576b3e6`
    - Contrabass `5fc728b`
    - Claude Squad `070eb93`
  - **Docs (as of 2026-12-20):** Orca v1.4.316; Claude Code, from code.claude.com.
  - **Stars:** GitHub repository metadata, 2026-12-20.
- **Lead calibration** made the four audits use the same rules:
  - **Sandbox defaults.** An opt-in sandbox was capped at 0.75 on F4.
    - Gas City dropped from 1 to 0.75. `docs/reference/trust-boundaries.md` says commands
      are *"a feature, not a sandbox"*; Kubernetes pods are opt-in.
    - Kraft dropped from 1 to 0.75. Its README says *"no sandbox is set by default, and an
      unsandboxed agent runs as you."*
    - Ordewell keeps 1.0, because its Guarded autonomy (ask before commands) is the default
      (`docs/planners-and-runners.md`).
  - **Agent of Empires.** F4 dropped from 0.75 to 0.5 because its worktrees are opt-in.
  - **Ordewell's total** was corrected from 8.25 to 7.25. Its feature scores sum to 7.25.
- **SASE** was scored by the lead against the same rubric, using SASE's own docs:
  - `docs/reference/automation/scheduler.md`
  - `scheduler-default-routines.md`
  - `providers/agent-clis.md`
  - `macros/directive-syntax.md`

  Agents run with bypass permissions and no sandbox. No hung-agent watchdog appears in the docs.
  Treat this as a self-assessment.
- **Limits.**
  - This is a static audit of code and docs, not a set of timed live runs.
  - A score of 0 means a feature was not found, not proof that it is absent.
  - Claude Code's credit includes Team/Enterprise and research-preview features.
  - Scores carry about ±0.5 noise, so ties and gaps under 0.5 are not meaningful.
  - Stars are only a rough proxy for real-world use.
- **Figures.**
  - Figures 1, 3 and 4 were rendered with matplotlib 3.11.2 (light mode, validated default
    palette, ordinal blue ramp for the heatmap).
  - Figure 2 was rendered with `@mermaid-js/mermaid-cli` 12.0.0 using the PDF-mirroring strict
    neutral config. It measures 424 × 1089 px, a PDF fit scale of 82.0%, and was visually
    inspected.
- **Prior work.** The project list and earlier evidence come from
  `sase_vs_paperclip_and_peer_orchestrators__final.md` (`file:explicit:031ecfc7f6179a7ac983dd97`).
  That report measured similarity to SASE; this one measures maturity.
