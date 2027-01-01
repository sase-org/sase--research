# Standing Task Log & Automations Interface Design

*Independent research report (`gem`) for bead `sase-2ax` · 2027-01-01*
*Repositories audited: `sase` (`19a725486e`), `sase-core` (`b0090cb2`), `sase-bob` (`84c89e1`), `bob-cli` (`0d121336d`)*

---

## Executive Summary & Verdict

**Verdict: Build it — and elevate the design from "add a `log` subcommand" into SASE's first-class Automations Console.**

Under the hood, SASE's standing tasks (shipped in `sase-26h` / `plan:202612/standing_tasks.md`) already have a stronger architecture than OpenAI Codex Automations, Claude Code Scheduled Tasks/Routines, or Cursor Automations. Competitors fire blind prompts on a cron/webhook schedule; SASE runs **closed-loop invariant enforcement** — cheap zero-token checks, one-at-a-time runs, post-run re-verification verdicts (`fixed` / `missed` / `interrupted`) with before/after proof, per-item 7-day set-asides, and a 3-miss circuit breaker.

On the surface, however, SASE currently loses badly on usability and observability. Today, checking your seven live standing tasks requires jumping across **four disjoint places** (`sase standing`, `sase bead show`, `sase tui` filtered over 1,943 beads, and `sase agent search`), while the most critical link — **which agents worked on a run and why it failed** — is completely missing on every standing surface.

To make this genuinely intuitive, reliable, beautiful, and usable by **both humans and agents**, we should build **one deterministic Standing Log read model in `sase-core`** and project it coherently across four surfaces:

1. **Durable cross-machine provenance (Data Layer):** Record settled agent sessions on run beads, export `launch_bead_id` in `agents_sync`, persist `review: each` verdicts durably in the bead store (not only in host-local `.verdicts.json`), and expose set-aside expiry dates (`until`) and miss-streak counts from `sase-core`.
2. **SASE TUI `Standing` Tab (Primary Human Interface):** A dedicated 4th top-level tab (`Agents │ Artifacts │ Services │ Standing`) with an attention-first left rail (`NEEDS ATTENTION`, `ACTIVE`, `IDLE / HEALTHY`) and a navigable, progressively disclosed right-hand **Standing Task Log** (`ACTIVE` → `TODAY` → `THIS WEEK` → collapsed `THIS MONTH` / `EARLIER` rollups), live actions (`c` check, `w` start, `z` pause/resume, `x` cancel), and one-key jump directly into any linked agent's decks/diffs in the `Agents` tab or Archive. *(An `Artifacts ▸ Standing` sub-pane is evaluated honestly as the lower-chrome alternative.)*
3. **CLI for Humans & Agents (`sase standing log` + upgraded `sase standing` & `sase bead read`):** Progressive disclosure by default in both Rich text and schema-versioned JSON (`-f json`) so neither humans nor agent context windows get flooded by hundreds of historical runs, with explicit expansion flags (`-e`/`-a`/`-s`/`-v`) and direct agent + commit links.
4. **Published GitHub Bead Pages & Surgical `sase-bob` Integration:** Fix stale publication (`dev-5v`), render native `<details>` progressive disclosure + `## Agents` on standing/run pages, and keep `bob-cli`'s Obsidian vault clean — surfacing post-review standing verdicts only on `review: each` Agent Notes and pointing new standing-run agents at `sase standing log <id>` instead of mirroring noisy auto-runs into Obsidian.

---

## 1. Ground-Truth Audit: Live State & Verified Gaps

All findings below were verified directly against the four repositories and live `athena` state on `2027-01-01` (7 open standing tasks across 5 projects: `sase-29k`, `sase-29l`, `actstat-1`, `bob-cli-1b5`, `bob-cli-1bi`, `fleet-5a`, `sase-spotify-1`; 9 runs on `sase-29k`; 2 missed runs on `bob-cli-1b5`; 2 reviewed runs on `bob-cli-1bi`; 18 indexed agent turns across those runs).

### Six Concrete Gaps in the Current System

| # | Gap | Verified Code & Live Evidence | Impact on Human & Agent UX |
|---|---|---|---|
| **G1** | **No forward link from Run → Agents (local or cross-machine)** | `standing_launch.py` sets `SASE_LAUNCH_BEAD_ID`, and `sase-core` already indexes `agent_artifacts.launch_bead_id` via `idx_agent_artifacts_launch_bead_nocase` (`crates/sase_core/src/agent_scan/index/storage.rs:417`). Yet `standing_settle.py` calls `look_at_agents()` and discards agent names before writing the settlement; `bead_pages/associations/_artifacts.py:76` only derives bead IDs from agent *names* (missing `toobig-*` and `chop.refresh_docs.*`); `agents_sync/bead_links.py:113` and `v2_validation.py` ignore `launch_bead_id`; and `sase artifact link list bead:sase-2au` returns 0 links. | Impossible to see which agents worked on `sase-2au` or why `bob-cli-1b5` missed twice without manually querying SQLite or `sase agent search`. Completely invisible on `hypnos`/`apollo` (where `agents-sync` has no import leg per `decisions:agents-sync-publish-only`). |
| **G2** | **SQLite `agent_artifacts.status` trap for crashed/dismissed runs** | Querying `~/.sase/agent_artifact_index.sqlite` live for the 13 standing runs returned 18 turns — and showed `toobig-ek` (`sase-29x`, missed), `toobig-el` (`sase-2a9`, fixed), `toobig-em` (`sase-2al`, interrupted), and both `chop.refresh_docs.bob-cli.2_209959.{1,2}` (`bob-cli-1bk`, missed) with `status='running'`, `has_done_marker=0`, `done_outcome=NULL`, even though `error_report.md` exists on disk and `sase agent search 'in:archive'` correctly reports `failed` / `interrupted` / `done`. | A naive log query reading `agent_artifacts.status` directly will **lie** and show yesterday's failed runs as `running`. The log resolver must reconcile archive/settled-turn outcomes (`turn_facts` / dismissed archive). |
| **G3** | **Reviewed (`review: each`) verdicts are invisible everywhere** | Live `~/.sase/axe/standing/gh_bobs-org__bob-cli--release.verdicts.json` records `bob-cli-1bj` → **`missed`** and `bob-cli-1bs` → **`fixed`**. Yet `sase bead read -P bob-cli bob-cli-1bi` displays **both** as `✓ done`, hiding the miss completely — and no other machine has that file (`src/sase/axe/standing_reviewed.py:157`). | Bryan and agents inspecting `bob-cli-1bi` think `bob-cli-1bj` succeeded; `bob-cli-1bs` had to manually discover and read `bob-cli-1bj`. |
| **G4** | **Stuck and verifying states are disguised as `open` / `running`** | `crates/sase_core/src/axe_chop/standing.rs:58-65` computes `ItemHistory.aside_since` (+7 days) and `History.consecutive_misses`, then discards both from `StandingStartDecisionWire` (`set_aside` returns only bare item strings). Live right now: `bob-cli-1b5` is completely set aside until ~Jan 8 yet `sase standing` lists it as idle `○ open`; `sase-2aw` finished `toobig-ep` 20 minutes ago and is blocked on git checkout lag (`open_run.last_question`: `"does not have commit 19a725486e of the run yet"`) yet `sase standing` lists it as `● running`. | Stuck automations look healthy (`open`), and post-agent verification delays look like active agent compute (`running`). |
| **G5** | **Verdict bug (`sase-2al`), wall-of-text CLI, and broken pages/hints** | (a) In `crates/sase_core/src/axe_chop/standing.rs:359`, `else if interrupted` overrides `Fixed` even when `missed_items` is empty and the finding is gone — causing `sase-2al` to read `✗ interrupted · no longer found, was 1029 lines`. (b) `standing_inventory.py:114-121` joins all 24 findings onto one line in `sase standing`, dumping a 20-line wall of filenames. (c) `StandingStore.publish()` never refreshes bead pages (`dev-5v`: all 9 `sase` run pages still say `open` on GitHub, and `pages/sase-29k/README.md` has no `## Runs`). (d) `settle_unstarted()` points to nonexistent `sase axe job runs` (`dev-5w`). | Every existing read surface currently erodes trust with contradictory or unreadable output. |
| **G6** | **No dedicated "Automations" home; buried across 3 tabs** | Standing tasks live inside `Artifacts ▸ Beads` (requiring `/ task_type:standing` + `j` + `l` to unearth 7 tasks among 1,943 beads), their backing jobs live in `Services` (which already stacks 4 sidebar panels and keeps only 10 chop ticks = <2h), and their agents live in `Agents` / Archive. `Beads` offers only `z` (pause/resume) — no `check`, `start`, `cancel`, or agent jump. | High friction destroys the everyday "glance at my automations" workflow. |

### Observed Multi-Agent & Multi-Turn Shapes (Must Be First-Class)

Live data immediately disproves any naive "1 run = 1 agent" assumption:

- **0-agent run:** `sase-29r` (`interrupted`, `"No agent started: typed admission completed with no agent launches"`).
- **1-agent, 1-turn clan run:** `sase-2au` → clan `toobig-eo` (`toobig-eo.test_escalation_chop_chain.0`, `opus`, 1h19m, commit `fe34deed`).
- **2-agent sequential run:** `bob-cli-1bb` and `bob-cli-1bk` (`refresh_docs`) each launched **two** distinct agents (`...1` update docs, `...2` polish docs).
- **1-agent, multi-turn session (`review: each`):** `bob-cli-1bj` (`bob-cli-1bj--0` → `--mon` → `--1`) and `bob-cli-1bs` (`bob-cli-1bs--0` → `--gate` → `--1`) each ran **3 turns** inside one session.

Any good Standing Task Log must handle all four shapes gracefully: **group turns into agent sessions** (`bob-cli-1bj · 3 turns`), list **multiple distinct agents** cleanly under a single run (`refresh_docs .1, .2`), and explain **0-agent runs** cleanly with their refusal/admission reason.

---

## 2. Competitive Landscape: SASE vs. Agent "Automations"

Bryan's note frames the real design bar: *"Think hard about what the best interface for this is. This is sase's rival to the agent 'automations' supported by similar products."*

| Capability | OpenAI Codex Automations | Claude Code Routines / Scheduled Tasks | Cursor Automations / Cloud Agents | SASE Standing Tasks (Proposed Interface) |
|---|---|---|---|---|
| **Primary Home** | Dedicated **Scheduled / Automations** sidebar view + unread attention badges | Dedicated **Routines / Schedule** web & desktop panel + `/schedule` CLI | Dedicated **Cloud Agents / Automations** dashboard (`cursor.com/agents`) | Dedicated **`Standing` TUI tab** (with `!N` attention badge) + `sase standing` / `sase standing log` CLI |
| **Trigger Model** | Cron schedule | Cron, GitHub webhooks, HTTP API | Cron, Slack, Linear, GitHub PR/CI, webhooks | **Invariant checks** on routine cadence (zero LLM tokens when true) + manual/agent `start` |
| **Unit of History** | Inbox item / run thread | Run thread per execution | Cloud sandbox run log (commands, files, screenshots) | **Verified Run Bead** (before/after evidence + verdict + grouped agent sessions + commits + Bob review link) + **Lifecycle events** (pause/resume/set-aside) |
| **Noise Control** | Inbox grows on every triggered run | Thread per tick; manual webhook/Slack summaries | Run per trigger | **Zero-token quiet checks stay in header**; only actual runs & state transitions enter the log; progressive disclosure collapses older periods into rollups |
| **Failure Safety** | User notices failed thread | User inspects failed session logs | User checks Failed status | **2-miss 7d per-item set-aside**, **3-miss auto-pause**, **1 free retry on interruption**, visible directly in health strip & timeline |
| **Human Review** | Right-hand code diff review pane | PR / thread review | Diff / PR / takeover | Unreviewed fast lane (`toobig_split`, `refresh_docs`) **or** Obsidian review lane (`runs.review: each` via `sase-bob`) + direct TUI jump to Agents tab decks/diffs |
| **Agent Readability** | Human-only UI | Human UI + basic CLI | Human UI + MCP | **First-class progressive-disclosure JSON** (`sase standing log <id> -f json`) + enriched `sase bead read` so agents can diagnose prior misses without token bloat |

### Key Design Lesson

**Steal the front door; keep SASE's superior engine.**
Competitors feel intuitive because every automation lives in **one obvious top-level home** where you see health at a glance, scroll recent runs, and click straight into an agent's output/diff. Where competitors get noisy (one thread per cron tick, no verification loop, no circuit breaker), SASE's standing-task model is genuinely superior — **provided the interface surfaces what SASE already computes** (attention priority, verifying/set-aside states, before/after proof, linked agent sessions, and progressive-disclosure recency buckets).

---

## 3. Critique of the Proposal & Justified Requirement Adjustments

### Is This a Good Idea?

**Yes — unambiguously.** Without a clear, unified Standing Task Log and a first-class UI home, standing tasks feel like an extra bureaucratic layer on top of routines rather than SASE's flagship automation UX. Even on day 1 of live operation (`dev-5u`), Bryan hit the exact pain point: `bob-cli-1b5` missed twice, set itself aside for a week, looked `open`, and gave zero clue which agents ran or why they failed.

### Critique of the Narrow Scope (`dev-5u` Mockup) & Recommended Adjustments

The `dev-5u` guide proposed a solid starting mockup (`sase standing log sase-29k` + showing agents on runs + fixing `set aside` state). After auditing all four repos, I recommend **seven concrete adjustments** to the requirements and scope — called out explicitly below:

| # | Original Assumption / `dev-5u` Sketch | Recommended Adjustment | Justification |
|---|---|---|---|
| **1** | Improve the `Artifacts ▸ Beads` detail view + add `sase standing log` | **Promote Standing Tasks to a dedicated 4th top-level TUI tab (`Standing`)** alongside `Agents │ Artifacts │ Services` *(with `Artifacts ▸ Standing` documented as Option B)* | Standing tasks are live automations with active controls (`check`, `start`, `pause`, `resume`, `cancel`), not passive archive rows buried among 1,943 beads. `Services` already stacks 4 sidebar panels of daemon/chop plumbing. A top-level tab is the true rival to Codex/Claude/Cursor Automations. |
| **2** | "The missing link to agents is mostly a display problem" (`dev-5u`) | **Fix both live indexing AND durable cross-machine persistence** | Live SQLite (`launch_bead_id`) works only on the host that ran the job (and has the stale-`running` trap for crashed agents). Because SASE runs across `athena`, `apollo`, and `hypnos` (and publishes GitHub bead pages with no `agents-sync` import leg), settled runs must durably record agent summaries on the run bead, `agents_sync` must publish `launch_bead_id`, and `bead_pages` must index `launch_bead_id` + `return_record.evidence`. |
| **3** | Treat all runs as `task_type: run` beads | **Unify `task_type: run`, `task_type: bob` (`review: each`), and `ready` agent requests — and persist reviewed verdicts durably** | `bob-cli-1bi` proves `review: each` runs are `task_type: bob` beads whose `fixed`/`missed` verdicts are currently trapped in a host-local `.verdicts.json` file and invisible even on `athena`. Recording reviewed verdicts durably in the bead store makes every surface and every machine truthful. |
| **4** | Flat list of runs (`TODAY` / `THIS WEEK` / `EARLIER`) | **Five-tier progressive disclosure (`ACTIVE` → `TODAY` → `THIS WEEK` → collapsed `THIS MONTH` → collapsed `EARLIER` by month) + interleaved lifecycle events** | Including `ACTIVE` separates in-flight/verifying runs cleanly; keeping `THIS MONTH` and monthly `EARLIER` collapsed by default keeps both human screens and agent JSON payloads bounded even after 500+ runs/year. Interleaving `‖ paused`, `▶ resumed`, and `⏸ set aside → <date>` explains gaps in the timeline without needing `sase bead history`. |
| **5** | Show raw agent turns on a run | **Collapse multi-turn sessions (`bob-cli-1bj · 3 turns`); list distinct agents in multi-agent runs (`refresh_docs .1, .2`)** | Live data shows 3-turn sessions (`--0`, `--mon`, `--1`) and 2-agent runs. Showing raw turns clutters single-agent sessions; collapsing by session with expandable turns in `-V`/drill-down keeps the default view crisp. |
| **6** | Explore `bob-cli` and `sase-bob` for potential vault log | **Do NOT mirror standing logs into Obsidian or modify `bob-cli` task anatomy; make two surgical `sase-bob` additions only** | `toobig_split` landed 125 commits in 30 days (31 in one day). Mirroring auto-runs into Obsidian violates `sase-26h`'s Bob-independence decision and `bob-cli`'s closed 6-log `decisions:task-block-anatomy`. Instead: (a) reflect the durable standing verdict (`✓ fixed` / `◐ missed`) onto `review: each` Agent Notes in `sase-bob`, and (b) include a `sase standing log <id>` pointer in standing-run prompts so new repair agents read prior attempts immediately. |
| **7** | Treat `dev-5v`, `dev-5w`, and `sase-2al` separately | **Fold `dev-5v` (page refresh), `dev-5w` (phantom `sase axe job runs` hint), and the `sase-2al` `interrupted`-when-fixed core bug into this epic** | All three directly corrupt what the Standing Task Log displays and are small, cohesive fixes in the exact files this work touches. Keep `sase-2a2` (checkout lag) and `sase_gateway` mobile HTTP routes as separate follow-ups. |

---

## 4. Recommended Architecture: One Core Read Model, Four Surfaces

### Governing Architectural Decisions

This design adheres to:
- **SASE decisions:** `decisions:rust-core-required` (shared log assembly, bucketing, state derivation, and rollup math live in `sase-core` with no Python fallback), `decisions:run-links-to-its-bead` (runs remain `works_on` linked beads, never nested children), `decisions:canceled-bead-stops-agents`, `decisions:agents-sync-publish-only`, `decisions:project-labels-never-keys`, `decisions:live-bead-not-snapshot`.
- **Bob decisions:** `decisions:agent-log-keeps-earlier-runs` (Bob's Agent Log stays scoped to sequential manual recipes on an Obsidian `#task`), `decisions:task-block-anatomy` (no new Obsidian managed log zone).

---

### Layer 1: Durable Data & Rust Core (`sase-core` + `sase`)

#### 1.1 Additive Enhancements in `sase-core`

All wire/storage changes are **strictly additive** and require **zero new bead event kinds**, preserving multi-machine rolling-upgrade compatibility across `athena`, `apollo`, and `hypnos`:

1. **Fix `decide_standing_verdict` (`crates/sase_core/src/axe_chop/standing.rs`):**
   - Currently, if `end == Interrupted` and the targeted items are *no longer present* in fresh `findings`, `missed_items` is empty and the `else if interrupted` branch wrongly emits `Interrupted` (`sase-2al`).
   - Change the rule: if none of `request.items` remains in `remaining`, verdict is **`Fixed`** regardless of whether an agent crashed after pushing its commit! Only return `Interrupted` when an item is still in `remaining` and eligible for its free retry.

2. **Expose set-aside expiry & streak metadata in `StandingStartDecisionWire` (`crates/sase_core/src/axe_chop/standing.rs`):**
   - Keep `set_aside: Vec<String>` unchanged for backward compatibility.
   - Add:
     - `set_aside_entries: Vec<StandingSetAsideWire>` (`{ item, since, until }`, where `until = since + 7d`)
     - `consecutive_misses: usize` and `pause_after: usize` (`3`)
   - Allows every surface to display `set aside until Jan 8 (6d left)` and `2/3 misses` without duplicating policy math in Python.

3. **Durable agent provenance on settled run beads (`crates/sase_core/src/bead/standing.rs`, `mutation/standing.rs`):**
   - Add optional `agents: Vec<StandingRunAgentWire>` (`{ name, session, global_name, model, outcome, turns, duration_seconds }`) to `BeadSettleRunRequestWire`.
   - Persist it as a compact JSON string in `task_type_fields["agents"]` inside the existing atomic settlement `IssueUpdated` event (same pattern as `verdict` and `missed_items`).
   - *Why `task_type_fields["agents"]` instead of only artifact links?* Because `sase bead read`, `cached_runs`, `sase standing log`, and `bead_pages` get every run's agents in **one single SQLite read** with zero N+1 lookups — even on `hypnos` (which never ran the agent) and even after local artifacts are reaped (default 14-day `run_artifact_seconds`).
   - Complement with:
     - Publishing `launch_bead_id` in `agents_sync` (`inventory_io.py`, `v2_validation.py`, `bead_links.py`) so every published agent page links back to its run bead (`Bead: sase-2au`).
     - Updating `bead_pages/associations/_artifacts.py` to associate agents via `meta.launch_bead_id` in addition to `agent_name_bead_id(raw_name)`, and including `return_record.evidence` SHAs on run pages when commits have no `SASE_BEAD` trailer.

4. **Durable verdicts for `review: each` (Bob) runs (`crates/sase_core/src/bead/mutation/standing.rs`):**
   - Add a `record_reviewed_verdict(beads_dir, run_id, request)` core mutation (callable only with `Origin::Host`) that writes `task_type_fields["standing_verdict"]` (`fixed` | `missed`) and optional `task_type_fields["standing_missed_items"]` onto a closed non-`run` bead whose `works_on` targets a standing task, without changing its `status`, `resolution`, or `return_record`.
   - `standing_reviewed.py` writes the verdict via this core mutation (and keeps `.verdicts.json` only as a read fallback for pre-migration runs like `bob-cli-1bj` / `bob-cli-1bs`, with a one-time backfill on next tick or `sase bead doctor`).
   - Result: `bob-cli-1bi` shows `bob-cli-1bj · missed` and `bob-cli-1bs · fixed` on **every** machine, CLI, TUI, and GitHub page.

5. **Pure `build_standing_log` reducer in `sase-core` (`crates/sase_core/src/bead/standing_log.rs`):**
   - Inputs (`StandingLogRequestWire`):
     - `now`, `timezone` (IANA `Tz`), `expand` (`active` | `today` | `week` | `month` | `all`), `since`, `limit`, `verdict_filter`
     - Standing `IssueWire` + its pause/resume event slice (filtered from bead events on `task_type_fields` changes — fast, O(standing task events), NOT full store replay!)
     - Bounded run `IssueWire` list from `cached_runs` (plus counts of older runs)
     - Local scheduler overlay (optional; `None` on non-runner machines): `last_check`, `open_run` (`ended_at`, `last_question`, `waiting_reason`), `per_day`, legacy `.verdicts.json` fallback
     - Local agent-session overlay (optional): resolved live/archived agent sessions keyed by `run_id`
   - Outputs (`StandingLogWire`, `standing_log_schema_version: 1`):
     - `task`: canonical metadata + derived **effective state** with exact priority:
       1. `paused` (explicit or 3-miss circuit breaker)
       2. `error` (last check failed/timed out/check_error)
       3. `unavailable` (store error)
       4. `missing` (configured job with no standing bead)
       5. `set_aside` *(NEW — all current findings, or project-level item, set aside; carries `until`)*
       6. `unsettled` *(NEW — open run ended and check failed/blocked > notice threshold, or waiting on missing checkout commit)*
       7. `verifying` *(NEW — open run's agents ended, recheck pending)*
       8. `waiting` (open run exists, no agent started yet; carries queue/wait reason)
       9. `running` (open run has live agent(s))
       10. `open` (idle; check skipped or unknown on this host)
       11. `true` (idle; last check confirmed 0 findings)
       12. `closed`
     - `health`: `started_today`, `per_day`, `consecutive_misses`, `pause_after`, `set_aside_entries`, `fix_rate_7d`, `total_runs`, `verdict_totals`
     - `buckets`: ordered recency buckets (`active`, `today`, `this_week`, `this_month`, `earlier:<YYYY-MM>`), each carrying `expanded: bool`, `counts`, `date_range`, `entries` (runs + interleaved `paused` / `resumed` / `set_aside` lifecycle events, sorted newest-first), and `omitted_count`.

#### 1.2 Reliable Hybrid Agent Resolution (`src/sase/axe/standing_log_agents.py`)

To completely avoid the SQLite `status='running'` trap observed in Gap G2:
1. Query `agent_artifact_index.sqlite` in one indexed batch using `sase-core`'s `LaunchBead` predicate (`WHERE launch_bead_id IN (...)`) — plus match `agent_name` / `agent_session` for `review: each` Bob beads whose `assignee` is the bead ID.
2. For each matched turn, resolve its authoritative terminal state using the existing `turn_facts` / dismissed-archive outcome resolver (not raw SQLite `status` alone!): a turn with `error_report.md` or dismissed archive outcome `failed`/`interrupted` reports `failed`/`interrupted`, never `running`.
3. Collapse turns sharing `agent_session` (or retry chain) into **one agent session summary** (`session_name`, `turns`, `model`, `provider`, `final_status`, `started_at`, `ended_at`, `duration_seconds`, `artifact_dir`, `in_archive`).
4. Merge with durable `run.task_type_fields["agents"]` (so runs whose local artifacts were reaped or that ran on another machine still render completely, marked `source: "recorded"` with hosted `sase--agents` page URL when resolvable).

---

### Layer 2: SASE TUI — The `Standing` Tab (Primary Human Interface)

#### Placement Decision: 4th Top-Level Tab vs. `Artifacts ▸ Standing` Sub-Pane

| Criterion | **Option A (Recommended): 4th Top-Level Tab `Standing`** (`Agents │ Artifacts │ Services │ Standing`) | **Option B: `Artifacts ▸ Standing` Sub-Pane** |
|---|---|---|
| **Discoverability & Speed** | 1 step from anywhere (`Tab` / click); optional `!N` attention badge right in top bar (`Standing !1`) | 2 steps (`Artifacts` → sub-pane cycle/number); no top-level attention badge |
| **Mental Model ("Automations rival")** | Matches Codex/Claude/Cursor: live autonomous workflows sit at top level alongside `Agents`, `Artifacts`, `Services` | Treats live automations as passive historical artifacts next to Commits and Plans |
| **Layout Freedom** | Purpose-built **two-pane focusable master-detail** (Left: grouped Standing Tasks rail; Right: navigable, foldable progressive-disclosure Timeline + inline run expansion + direct agent jump) | Constrained by `ArtifactsSnapshotPane` (`OptionList` + passive `Markdown` detail); harder to make right-hand log rows interactively selectable/foldable |
| **Implementation & Chrome Cost** | Touches `tab_order.py`, `tab_bar.py`, `app.py`, `default_config.yml` keymaps, and tab tests (~medium lift) | Reuses `ArtifactsSnapshotPane`, project scope chip, and filter bar (~smaller lift) |

**Recommendation:** **Option A (4th top-level `Standing` tab)** is worth the modest extra wiring because it transforms standing tasks from an insider's bead filter into SASE's headline automations experience. *(Flagged as Decision 1 below so Bryan can easily pick Option B if he strictly prefers 3 top-level tabs.)*

#### Visual & Interaction Design of the `Standing` Tab

```text
 Agents │ Artifacts │ Services │ Standing !1                                  [all projects]
╭─ Standing Tasks (7) ──────────────╮╭─ ⟳ sase-29k · Python files stay within 700 lines ───────╮
│ ! NEEDS ATTENTION (1)             ││ State:   ◌ verifying · waiting for commit 19a725486e    │
│   ⏸ bob-cli-1b5  Docs match code  ││ Job:     run_every/toobig_split · file-size · every 10m │
│     bob-cli · set aside → Jan 8   ││ Health:  today 4/12 · 0/3 misses · 7d: 5✓ 1◐ 3✗ (56%)   │
│                                   ││ Check:   24 files > 700 ln (top: approve_options… 782)  │
│ ● ACTIVE (1)                      │├─────────────────────────────────────────────────────────┤
│ ▸ ◌ sase-29k     Files ≤ 700 ln   ││ ▾ ACTIVE (1)                                            │
│     sase · verifying · 4/12 today ││   ◌ sase-2aw  verifying 20m  test_artifacts_beads_lo…   │
│                                   ││     710 lines · checkout lacks 19a725486e               │
│ ○ IDLE / HEALTHY (5)              ││     └─ 🤖 toobig-ep  opus · done 37m · commit 19a72548  │
│   ○ sase-29l     Docs match code  ││                                                         │
│     sase · 70/100 commits · 1h    ││ ▾ TODAY · Jan 1 (4 runs · 3 fixed, 1 fixed*)            │
│   ○ actstat-1    Docs match code  ││   ✓ sase-2au  fixed · 11:00   test_escalation_chop_ch…  │
│     actstat · 57/100 commits · 1h ││     was 728 lines · 🤖 toobig-eo (opus, 1h19m) · fe34de │
│   ○ sase-spot-1  Docs match code  ││   ✓ sase-2ar  fixed · 09:06   test_approve_options_mo…  │
│     sase-spotify · 19/100 · 1h    ││     was 763 lines · 🤖 toobig-en (opus, 1h17m) · a81c2b │
│   ○ fleet-5a     Docs match code  ││   ✓ sase-2al  fixed · 05:32   test_agent_queue_field.py │
│     fleet · 14/100 commits · 17m  ││     was 1029 lines · 🤖 toobig-em (opus, 37m)           │
│   ✓ bob-cli-1bi  Daily release    ││   ✓ sase-2a9  fixed · 04:53   cli_work_task.py          │
│     bob-cli · train healthy · 20m ││     was 892 lines · 🤖 toobig-el (opus, 9h40m)          │
│                                   ││                                                         │
│                                   ││ ▾ THIS WEEK · Dec 30–31 (4 runs · 1✓ 1◐ 2✗ · 2 events)  │
│                                   ││   ◐ sase-29x  missed · Dec 31 cli_work_task.py  888→892 │
│                                   ││     🤖 toobig-ek (opus, failed 4h39m)                   │
│                                   ││   ✗ sase-29u  interr · Dec 31 cli_work_task.py still 888│
│                                   ││     🤖 toobig-ej (opus, interrupted)                    │
│                                   ││   ✓ sase-29s  fixed  · Dec 31 _loading_delta_scaled.py  │
│                                   ││     was 810 lines · 🤖 toobig-ei (opus, 1h54m)          │
│                                   ││   ✗ sase-29r  interr · Dec 30 plan_research_host.py     │
│                                   ││     no agent started (admission had 0 launches)         │
│                                   ││   ▶ resumed   Dec 30 18:17 · cleared pause              │
│                                   ││   ‖ paused    Dec 30 18:17 · Live pause/resume proof    │
│                                   ││                                                         │
│                                   ││ ▸ THIS MONTH · Dec 2026 (0 older runs)                  │
╰───────────────────────────────────╯╰─────────────────────────────────────────────────────────╯
 j/k select  l/Tab focus log  Enter expand/open  a agent  b bead  c check  w start  z pause  x cancel  J job
```

#### Progressive Disclosure & Navigation Mechanics

1. **Two-pane focus model (mirrors familiar vim/SASE ergonomics):**
   - **Left rail (Standing Tasks):** `j`/`k` walks tasks across all enabled projects (or scoped by `p` project filter), sorted into `NEEDS ATTENTION` (`paused`, `set aside`, `error`, `unsettled`, `missing`, `pending request`), `ACTIVE` (`running`, `waiting`, `verifying`), and `IDLE / HEALTHY` (`open`, `true`). Pressing `H` toggles closed standing tasks.
   - **Right pane (Standing Task Log):** Fixed compact **Health & Check Header** at top + navigable **Timeline OptionList** below. Press `l` or `Enter` on a task to move focus into its timeline; `h` or `Esc` returns to the task rail.
2. **Progressive Disclosure by Recency:**
   - `ACTIVE` & `TODAY`: Expanded by default with rich 2-line cards (verdict, time, item, delta proof, linked agent session(s), commit SHA, and `◈ Bob` review badge when `review: each`).
   - `THIS WEEK` (last 7 days): Expanded by default when ≤ 12 entries (else collapsed); interleaves `‖ paused`, `▶ resumed`, and `⏸ set aside → <date>` milestones.
   - `THIS MONTH` (8–30 days) & `EARLIER` (grouped by `YYYY-MM`): **Collapsed by default** as single rollup lines (`▸ 2026-12 · 42 runs · 37✓ 3◐ 2✗ · 35 commits`). Pressing `l`/`Enter` on a collapsed bucket lazy-loads that month off-thread.
   - **Inline Run Expansion (`Enter` / `l` on a run row):** Expands sub-rows for each individual agent session (and its turns/error excerpt), landed commits (with subject), before/after check evidence, and Bob task locator (`bob.md#^...`).
3. **One-Key Cross-Tab Jumps & Live Actions:**
   - `a` (or `Enter` on an agent sub-row) → jumps directly to that agent on the **`Agents` tab** (live inbox if present, otherwise automatically opens it in the **`Agents ◷` Archive** reader so you see its full Context, Reply, Files Diff, LLM Calls, and FINAL decks!).
   - `b` → opens the selected run (or standing task) in **`Artifacts ▸ Beads`**.
   - `J` → jumps directly to the backing chop in the **`Services` tab**.
   - `c` → **Check now** (off-thread pump-free worker running `check_now()`, displays live findings inline without starting any agent).
   - `w` → **Start run now** (checks first, prompts/confirms, launches run — or opens the triage confirmation for a pending `ready` agent request).
   - `z` → **Pause / Resume** (reuses existing `StandingPauseModal`; resuming clears pause, miss streak, and set-aside items).
   - `x` → **Cancel active run** (with confirmation, stops queued and running agents via existing bead cancel).
   - `n` → **Create / Reopen** when positioned on a `? missing` configured job row.
   - `/` → quick filter inside the timeline (e.g., `verdict:missed`, item substring, or agent name).
4. **Strict `tui_perf.md` Compliance:**
   - Zero startup work: `Standing` tab loads lazily on `on_first_activate` (tab-bar `!N` badge updates opportunistically off-thread on the slow cadence, never blocking first paint).
   - All bead/SQLite/check calls run via `spawn_pump_free_task` + `asyncio.to_thread` with cancellation on unmount and stale-state re-capture after `await`.
   - Highlight moves paint immediately; right-pane log rebuilds pass through `DetailPanelDebouncer` (150ms).
   - Idle refresh ticks use stat-only tokens (beads cache mtime + axe `standing_runs/` mtime + agent index `change_seq`), opening zero files when nothing changed.
   - `Artifacts ▸ Beads` and `Services` stay fast and gain lightweight cross-links (`Standing: sase-29k` on chops; `set aside` / `verifying` badges on standing beads).

---

### Layer 3: CLI — Built for Both Humans and Agents

All new options obey `cli_rules.md` (alphabetical sorting, short aliases on every public long option, Rich color output).

#### 3.1 New Command: `sase standing log`

```text
usage: sase standing log [-h] [-a] [-e {active,today,week,month,all}]
                         [-f {json,text}] [-l LIMIT] [-P PROJECT]
                         [-s SINCE] [-v VERDICT] [-V] [id]
```

- With an `id` (bead ID, suffix like `29k`, or job name like `toobig_split` / `refresh_docs -P bob-cli`): renders the progressive-disclosure log for that standing task.
- With **no `id`** (`sase standing log`): renders a compact cross-project recent digest (`ACTIVE` + `TODAY` across all standing tasks, plus any attention alerts) — ideal for a morning terminal check!

**Human Text Output Example (`sase standing log sase-29k`):**

```text
⟳ sase-29k · Python files stay within 700 lines  [sase · file-size]
  State   ◌ verifying · checkout lacks commit 19a725486e (ended 20m ago)
  Job     run_every/toobig_split · today 4/12 runs · 0/3 misses · 7d: 5✓ 1◐ 3✗
  Check   24 files > 700 lines (top: approve_options_modal.py 782 lines) · 1m ago

ACTIVE (1)
  ◌ sase-2aw   verifying 20m   tests/ace/tui/test_artifacts_beads_loading.py  710 lines
               🤖 toobig-ep (opus · done 37m) · commit 19a72548 · waiting for checkout

TODAY · 2027-01-01 (4 runs · 4 fixed)
  ✓ sase-2au   fixed   11:00   tests/test_escalation_chop_chain.py        was 728 lines   🤖 toobig-eo (1h19m)  fe34deed
  ✓ sase-2ar   fixed   09:06   tests/test_approve_options_modal_state.py  was 763 lines   🤖 toobig-en (1h17m)  a81c2b91
  ✓ sase-2al   fixed   05:32   tests/ace/tui/widgets/test_agent_queue…    was 1029 lines  🤖 toobig-em (37m)
  ✓ sase-2a9   fixed   04:53   src/sase/bead/cli_work_task.py             was 892 lines   🤖 toobig-el (9h40m)

THIS WEEK · Dec 30–31 (4 runs · 1 fixed, 1 missed, 2 interrupted · 2 events)
  ◐ sase-29x   missed  Dec 31  src/sase/bead/cli_work_task.py             888 → 892 lines 🤖 toobig-ek (failed 4h39m)
  ✗ sase-29u   interr  Dec 31  src/sase/bead/cli_work_task.py             still 888 lines 🤖 toobig-ej (interrupted)
  ✓ sase-29s   fixed   Dec 31  _loading_delta_scaled.py                   was 810 lines   🤖 toobig-ei (1h54m)
  ✗ sase-29r   interr  Dec 30  src/sase/sdd/plan_research_host.py         no agent started (0 launches)
  ▶ resumed    Dec 30 18:17    bryanbugyi34@gmail.com
  ‖ paused     Dec 30 18:17    Live pause/resume proof for sase-26h.1.11

EARLIER · 0 older runs  (pass -e month or -a for full history; -v missed to filter failures)
```

**And for a `review: each` task (`sase standing log bob-cli-1bi`):**

```text
⟳ bob-cli-1bi · bob-cli's daily release keeps landing  [bob-cli · release]
  State   ✓ true · train_healthy · 20m ago
  Job     run_every/release_watch · review: each · today 0/2 runs · 0/3 misses

THIS WEEK · Dec 31 (2 runs · 1 fixed, 1 missed)
  ✓ bob-cli-1bs  fixed   Dec 31  release after v0.10.0 · ◈ Bob  The train now stops before…   🤖 bob-cli-1bs (3 turns)
  ◐ bob-cli-1bj  missed  Dec 31  release after v0.10.0 · ◈ Bob  Fixed the macOS unit test…    🤖 bob-cli-1bj (3 turns)
```

**Agent-First JSON Contract (`sase standing log <id> -f json`):**

Designed explicitly for progressive disclosure inside LLM context windows:
- Top-level `standing_log_schema_version: 1`.
- `task`: full state, `job`, `set_aside_entries` (with `since`/`until`), `consecutive_misses`, `started_today`/`per_day`, `last_check`.
- `buckets`: ordered array; **collapsed buckets include full `counts` + `date_range` + `omitted_count`, with `entries: []`** so an agent sees the complete historical shape in ~150 tokens and only requests `-e month`, `-s 30d`, or `-v missed` when it actually needs older runs!
- Every run entry carries structured `agents[]` (`name`, `session`, `global_name`, `model`, `provider`, `status`, `outcome`, `turns`, `duration_seconds`, `page_url`, `source`), `commits[]`, `items[]`, `evidence_before`, `summary`, `verdict`, `verdict_source`, and `bob_task` (if reviewed).
- Includes concise `hints` (e.g., `next_expand_cmd`, `inspect_agent_cmd`) so agents never guess CLI syntax.

#### 3.2 Upgrades to Existing CLI Commands

1. **`sase standing` (`sase standing list`):**
   - Fix the 24-file wall of text: summarize findings cleanly (`24 findings · top: approve_options_modal.py 782 lines`), keeping full finding lists in `sase standing check`.
   - Surface `⏸ set aside → Jan 8` and `◌ verifying · commit 19a725486e` in priority order (right under `paused` and `error`).
   - Add compact pulse metadata per task (`today 4/12 · last: ✓ 2h ago`).
2. **`sase bead read` / `sase bead show`:**
   - On a **standing bead**: show effective state (`set aside` / `verifying` / `paused`), inline agent name(s) on each row of `RUNS`, accurate reviewed verdicts (`missed` vs `fixed`), and a footer pointer `Full timeline: sase standing log <id>`.
   - On a **run bead** (`sase-2au`, `bob-cli-1bk`): add an **`AGENTS`** section showing every linked agent session (name, model, outcome, runtime, hosted page URL).

---

### Layer 4: Published GitHub Bead Pages & Surgical `sase-bob` / `bob-cli` Integration

#### 4.1 Published Bead Pages (Fixes `dev-5v` + Makes Web History Great)

1. **Refresh on record and settle (`dev-5v`):** Call targeted bead-page lineage refresh for `(run, standing_task)` when `StandingStore` records or settles a run (and when a standing task pauses/resumes or records a reviewed verdict), plus a one-time `sase bead pages refresh --write` backfill for existing runs.
2. **Progressive-disclosure `## Runs` on Standing Task Pages (`src/sase/bead_pages/rendering_tables.py`):**
   - Render an **Active & Recent (last 7 days / newest 20)** Markdown table with columns: `Run | Verdict | When | Item & Proof | Agents | Commits` — every run, agent (`sase--agents`), and commit SHA is a clickable link!
   - Fold older runs (up to a bounded window, e.g., newest 100) into native GitHub **`<details><summary>Earlier · YYYY-MM (N runs · X fixed, Y missed, Z interrupted)</summary>...</details>`** blocks, plus a single monthly summary table for history beyond 100 runs so pages stay bounded and git diffs stay small.
   - Render `## Agents` and `## Commits` on each **run page** by reading `meta.launch_bead_id`, durable `task_type_fields["agents"]`, and `return_record.evidence` SHAs.

#### 4.2 `sase-bob` and `bob-cli` Boundaries (Why Less Is More)

After exploring both `bob-cli` and `sase-bob`:
- **`bob-cli`: Zero required code changes.**
  - `bob-cli`'s `🤖 **AGENT LOG**` (`decisions:agent-log-keeps-earlier-runs`) and closed 6-log `decisions:task-block-anatomy` exist for sequential manual agent runs on an individual Obsidian `#task`. Mirroring high-volume automated standing runs (`toobig_split`, `refresh_docs`) into Obsidian would bloat the vault, cause sync churn, and violate `sase-26h`'s clean separation.
  - Only optional doc polish: cross-link `sase standing log` from `bob-cli`'s glossary entry for `Standing Task`.
- **`sase-bob`: Two small, high-leverage improvements only:**
  1. **Surface the durable standing verdict on `review: each` Agent Notes:** When `sase-bob` refreshes an Agent Note for a `#for(<standing_id>, keep=true)` task whose bead now carries `standing_verdict` (`fixed` / `missed`), display a one-line `Standing verdict: ✓ fixed` / `◐ missed` fact in the agent note's managed header (and in `sase bob dispatch status`) — so Bryan learns in Obsidian when an accepted release repair actually cleared or missed the check.
  2. **Inject recent standing-log context pointer into standing-run prompts:** Both `sase-bob`'s prompt builder (for `#for(<standing_id>, keep=true)`) and SASE's scheduled run prompt preamble can include a 1-line pointer (`Run history: sase standing log <standing_id> -f json`) so repair agents immediately inspect previous misses instead of repeating failed fixes.

---

## 5. Risks, Edge Cases & Mitigations

| Risk / Edge Case | Concrete Failure Mode | Mitigation |
|---|---|---|
| **Stale `status='running'` in `agent_artifact_index.sqlite`** | Observed live on `sase-29x`, `sase-2a9`, `sase-2al`, `bob-cli-1bk`: crashed/dismissed agents have `has_done_marker=0`, `status='running'` in SQLite. | Reconcile local index hits against `turn_facts` / dismissed archive outcomes; for closed run beads, never display a recorded agent as `running` unless its PID/session is genuinely active (`_is_working`). |
| **Unbounded run growth (1,000+ runs/year)** | Slow TUI open, bloated CLI/JSON output, massive git diffs on GitHub bead pages. | `cached_runs` fetches bounded recent window first (e.g., 100 runs covers ~10–30 days); older monthly buckets lazy-load only when expanded (`-a` / `-e` / TUI `Enter`); GitHub pages cap detailed rows at 100 and aggregate older months into a summary table. |
| **Multi-machine rolling upgrade (`athena` / `apollo` / `hypnos`)** | Older `sase-core` rejects unknown event kinds or missing fields. | Zero new bead event kinds — all durable fields use existing `IssueUpdated` on `task_type_fields` (`agents`, `standing_verdict`, `standing_missed_items`). Wire structs add only optional/defaulted fields. Non-runner machines (`hypnos`) render full durable history + clearly mark local check as `"Check runs on another host"`. |
| **Multi-agent runs vs. multi-turn sessions** | `refresh_docs` runs 2 agents (`.1`, `.2`); `bob-cli-1bj` runs 3 turns (`--0`, `--mon`, `--1`). | Group by `agent_session` (fallback to `agent_name`); show one chip per distinct agent session with `(N turns)` badge when `N > 1`; expand turns on `-V` or TUI row expansion. |
| **Overlap with `dev-5v`, `dev-5w`, `sase-2a2`** | Duplicated work or stale workarounds. | Explicitly subsume `dev-5v` (page publication on standing record/settle) and `dev-5w` (replace nonexistent `sase axe job runs` with `sase standing log <standing_id>`) into this epic. Leave `sase-2a2` (checkout freshness) independent — our new `◌ verifying` state makes `sase-2a2`'s lag immediately visible until `sase-2a2` lands. |
| **TUI performance & idle CPU regressions** | Reading 5 project bead stores + SQLite on every 1s tick would violate `tui_perf.md`. | Lazy activation on `Standing` tab, stat-only refresh tokens, 150ms detail debounce, pump-free off-thread workers, and `SASE_TUI_PERF=1` / `SASE_TUI_TRACE=1` verification. |

---

## 6. Recommended Phased Implementation Plan

Delivered cleanly in **4 shippable phases** across `sase-core`, `sase`, and `sase-bob`:

1. **Phase 1 — Core Data, Provenance & Verdict Fixes (`sase-core` + `sase` backend):**
   - Fix `decide_standing_verdict` (`sase-2al` `interrupted`-when-fixed bug) and expose `set_aside_entries` (`since`, `until`) + `consecutive_misses` / `pause_after` in `StandingStartDecisionWire`.
   - Persist durable settled `agents` in `BeadSettleRunRequestWire` and add `record_reviewed_verdict` for `review: each` runs (with `.verdicts.json` read fallback + backfill).
   - Implement the deterministic `build_standing_log` reducer + PyO3 binding (`sase_core_rs`), and ratchet `sase-core-revision.txt`.
   - Build the hybrid agent resolver (indexed `LaunchBead` SQLite query + archive/liveness reconciliation + durable fallback + session grouping).
   - Fix `dev-5w` (`sase axe job runs` → `sase standing log <id>`).

2. **Phase 2 — CLI & Agent-Readable Log (`sase` CLI + `agents_sync` + `bead_pages`):**
   - Ship `sase standing log` (text + progressive-disclosure `-f json`, all flags alphabetically sorted with short aliases per `cli_rules.md`, plus bare no-ID cross-project digest).
   - Upgrade `sase standing` (`set aside` with expiry, `verifying`, truncated finding summary, daily pulse) and `sase bead read/show` (agents on runs + accurate reviewed verdicts + log pointer).
   - Export `launch_bead_id` in `agents_sync`; update `bead_pages` to index `launch_bead_id` + `return_record.evidence`, refresh standing/run pages on record/settle (`dev-5v`), and render progressive-disclosure `<details>` runs tables on GitHub pages.

3. **Phase 3 — SASE TUI `Standing` Tab (Automations Console):**
   - Add the 4th top-level `Standing` tab (`Agents │ Artifacts │ Services │ Standing`) with `!N` attention badge, grouped task rail, navigable/foldable progressive-disclosure timeline, inline run expansion, direct jump to `Agents` / Archive (`a`), `Beads` (`b`), and `Services` (`J`), and live actions (`c` check, `w` start, `z` pause/resume, `x` cancel, `n` new/reopen).
   - Add cross-links from `Services` (chop → standing task) and `Artifacts ▸ Beads` (standing bead → `Standing` tab + updated `set aside` / `verifying` states).
   - Update `src/sase/default_config.yml` keymaps and verify with `tui_perf.md` latency & idle-tick checks.

4. **Phase 4 — Surgical `sase-bob` Polish & Docs:**
   - Reflect durable `standing_verdict` on `review: each` Agent Notes in `sase-bob`.
   - Add the `sase standing log <standing_id>` pointer to standing-run agent prompts (both scheduled runs and `sase-bob` `#for(..., keep=true)` runs).
   - Update `docs/reference/work-units/standing-tasks.md`, regenerate `docs/reference/cli/standing.md`, and cross-link from `bob-cli` glossary docs.

---

## 7. Open Decisions for Bryan (With Recommended Defaults)

| # | Decision | Recommended Default | Alternative |
|---|---|---|---|
| **1** | **Primary TUI Home:** 4th top-level `Standing` tab (`Agents │ Artifacts │ Services │ Standing`)? | **Yes — 4th top-level tab** (best rival to Codex/Claude/Cursor Automations; unlocks `!N` badge and focusable timeline) | `Artifacts ▸ Standing` sub-pane (keeps 3 top-level tabs, lower chrome cost, slightly less immediate) |
| **2** | **Top-bar Attention Badge:** Show `Standing !N` when tasks are paused, set aside, errored, or unsettled? | **Yes** (surfaces stuck tasks like `bob-cli-1b5` immediately without opening the tab) | Plain `Standing` label (rely on notifications only) |
| **3** | **Durable Reviewed Verdicts:** Persist `review: each` verdicts (`fixed` / `missed`) in the bead store? | **Yes** (makes `bob-cli-1bi` accurate on `hypnos`, `apollo`, CLI, TUI, and GitHub pages) | Keep host-local `.verdicts.json` only (only `athena` sees `bob-cli-1bj = missed`) |
| **4** | **Fold Nearby Defects (`dev-5v`, `dev-5w`, `sase-2al`):** Include page refresh, phantom command hint, and `interrupted`-when-fixed verdict fix in this epic? | **Yes** (small, tightly coupled to log accuracy and web pages) | Track separately (leaves known broken pages and false `interrupted` badges visible in the new log) |
