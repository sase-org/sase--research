# Standing Tasks: Replacing Unbound Routine Agent Launches with Durable Invariant Beads

**Date:** 2026-12-27 · **Bead:** `sase-26h` (`sase_bob.md#^recurring-task-beads`) · **Researcher:** `gem`
**Repos inspected:** `sase` (`63ce7afed2`), `sase-core`, `sase-bob`, `bob-cli` (`297bc9e3e`), `chezmoi`, `bugyi-chops`, and Bryan's live Bob vault (read-only)

---

## Executive Summary & Verdict

**Verdict: Build this as a safe, evidenced launch — not a two-week manual pilot — with seven targeted adjustments to the original requirements.**

Unifying scheduled agent automation behind long-lived SASE beads closes the last major gap in SASE's work model: today, user-configured scheduler jobs (`bugyi_chop_toobig_split` and `sase_job_refresh_docs`) launch beadless agents via `proposed_launches` that leave no structured `sase bead return`, no unified run history, no circuit breaker, and no bridge to Bryan's issue layers (`Personal / Team / External`).

With `sase-25r` (`#for`, `works_on`, `RUNS`, and `sase bob add`) and `bob-cli-18s` (`bob templates` and pink `add:` chips) already shipped on December 27, roughly **60% of the required plumbing already exists in production**. The remaining design work is making the abstraction **intuitive, safe under unattended execution, and visually clean across CLI, TUI, and Obsidian**.

### Core Recommended Design (At a Glance)

1. **Vocabulary:** Name the eternal parent bead a **Standing Task** (`task_type: standing`, glyph `⟳`, `#5FAFFF`), each child work unit a **Standing Run** (short form: **Run**, matching the `RUNS` UI already shipped in `sase-25r`), and the trigger executable a **Standing Check** (short form: **Check**, avoiding collision with **Sase Gate** and Bob's **Recurring Task**).
2. **Ownership:** The Standing Task lives as a **SASE task bead** (`issue_type = 'task'`, `task_type = 'standing'`) in the owning project's bead store — **not** as an Obsidian recurring task and **not** as an Obsidian Area/Project note. Runs link to it via `works_on: {bead_id, close: "never"}` + blocking dependency (`decisions:run-links-to-its-bead`), never `parent_id` nesting.
3. **Two Execution Surfaces (`autonomous` vs. `obsidian`):** Every scheduled run gets a Run Bead linked to the Standing Task, eliminating beadless `proposed_launches`. High-frequency, deterministically verifiable chores (`toobig_split`) run **`autonomous`** (headless SASE run bead via `approved_launch`, zero Obsidian noise while healthy, escalating once to Obsidian if the circuit breaker trips). Low-frequency or human-judgment work (`refresh_docs`, `day-summary`, `week-review`, release unblocking) runs **`obsidian`** (one-time Obsidian `#task` linked via `#for:<standing-id>`).
4. **Trust & Git-Bloat Separation:** Executable checks, schedules, prompts/recipes, and brakes live strictly in **trusted local config** (`chezmoi` / `sase.yml`, mirroring `decisions:task-chips-name-a-template`). Synced bead stores hold durable identity, policy, pause state, and Run links. High-frequency no-op check ticks live in **local scheduler state** (`~/.sase/standing/`), preventing ~52,000 no-op git commits/year in `sase--beads`.
5. **Hard Safety Brakes:** Because `chezmoi/home/dot_config/sase/sase.yml` sets global `bead.approved_launch.daily_cap: 1000000` and `unreviewed_hold: 1000000`, every standing check MUST enforce its own per-standing-task `daily_limit`, single-flight `works_on` lock, per-`(item_key, fingerprint)` cooldown, post-run re-verification, and **2-miss circuit breaker** (auto-pause + one human escalation task).
6. **Agent-Ergonomic CLI (`sase standing run`):** One command serves both humans/schedulers (executes directly) and SASE agents (`SASE_AGENT=1` automatically stages a typed `StandingRunApproval` gate without weakening Bob's signed-agent guard).
7. **Phased, Evidenced Launch:** Build `sase-core` lifecycle rules + `sase standing` + standing-check dispatcher + Wave 1 standing tasks (`refresh_docs`, `toobig_split`, `day-summary`, `week-review`, `bob-cli` release-train unblocker), verify each with hermetic E2E tests and `--dry-run` checks, retire unbound `proposed_launches`, and activate the weekly `sase` frozen-commit release standing task immediately after epic `sase-264.1` ships `tools/release_cut`.

---

## 1. Critique of the Original Plan & Adjustments to Requirements

Bryan's core thesis — **no scheduled routine should launch an orphan agent without a durable standing bead** — is sound and aligns directly with SASE's bead/return architecture and his `sase_blog_zettel/three_layers_of_issues.md` vision. However, verifying the brief against `sase`, `sase-core`, `sase-bob`, `bob-cli`, `chezmoi`, and `bugyi-chops` uncovered **seven load-bearing flaws** in the initial framing that should be adjusted before implementation:

| # | Original Requirement / Assumption | Recommended Adjustment | Evidence & Why |
| --- | --- | --- | --- |
| **A1** | Name them **"recurring tasks"** (Notes & Req 1) | Rename to **Standing Task** / **Standing Run** (short: **Run**) / **Standing Check** | Bob already defines **Recurring Task** (`decisions:bob-owns-recurring-occurrence-spawn`, `docs/recurring-tasks.md`) with *Recipe*, *Record*, and *Occurrence Chain*. Both `sase-bob` (`scan.py:151`) and `bob-cli` (`accept.rs:215`) explicitly refuse recurring tasks. |
| **A2** | **Nest child beads** under the recurring task bead, corresponding to recurring Obsidian tasks (Notes) | **Link** Run beads via `works_on: {close: "never"}` + blocking dependency; Obsidian runs are **one-time tasks** | `sase-core/crates/sase_core/src/bead/schema.rs:44` enforces `CHECK(issue_type = 'task' AND parent_id IS NULL)`. `decisions:run-links-to-its-bead` (shipped in `sase-25r`) already provides `works_on`, single-flight locking, and the nested `RUNS` view (`run_presentation.py`). |
| **A3** | Every routine run creates an **Obsidian task** (Note 11:00 & Req 4) | Support **two surfaces**: `autonomous` (headless SASE run bead, escalates to Obsidian on 2nd miss) and `obsidian` (one-time Bob `#agent` task) | Three independent constraints: (1) `toobig_split` landed **125 commits in 30 days** (~4.2/day); `sase bob add` treats unaccepted `REVIEW` rows as open, stalling splits until manual clicks. (2) `decisions:agent-tasks-land-in-today` links every `#agent` task into Today's Pomodoro ledger. (3) `decisions:servers-queue-note-writes` (`notes.servers: [athena, apollo]`) queues vault writes for the Mac, so overnight `athena` chores would stall whenever the Mac sleeps. |
| **A4** | Call trigger executables **"Recurring Task Gates"** and generate tasks via `bob templates` (Req 4) | Call them **Standing Checks**; use `sase bob add` (with `capture-parse` sanitization) for dynamic findings and `bob templates add` for calendar-dated period drafts | **Sase Gate** (`glossary:gate`) means "pause for a human decision." And `bob-cli/src/native/task_templates/dates.rs` strictly allows only built-in date placeholders (`{yesterday}`, `{last-week}`, etc.) — interpolating untrusted file paths or commit subjects into raw capture drafts risks capture-syntax injection, whereas `sase bob add` (`capture.py:105`) already validates titles safely through `bob capture-parse`. |
| **A5** | **Req 2a (`toobig`)**: run daily when `just toobig` fails; **Req 2b/2c (summaries)**: "Every past daily/weekly file"; **Req 2d (docs)**: "X commits since last launch" | (a) Keep **10m cadence + `daily_limit`** and scan against **700-line info floor** (`just toobig` exits `0` today despite 6 files >700 lines!). (b) Bound summaries by explicit **`since` horizon** (`2026-11-17` / `2026-W27`) + rolling catch-up. (c) Count commits since last **successful `done` run**, not last launch | Verified live: `.venv/bin/toobig src 1000 850 700` and `tests 1000 850 700` both exit `0` today even with 6 files at 711–753 lines. Historical daily notes back to 2023 lack ~1,190 summaries (`bob periods list -k week` also shows `2026-W01`..`W15` unsummarized). Resetting docs count on *launch* hides drift after failed runs (`sase_athena.yml` already uses `checkpoint: on_action_success`). |
| **A6** | **Req 5 & 7**: Daily/weekly release task for `sase` and `bob-cli` | Split by actual release mechanism: **`bob-cli`** gets a daily *release-train unblocker* (fires only when GitHub Actions train is red/stalled); **`sase`** gets a **weekly** frozen-commit release task activating after `sase-264.1` ships `tools/release_cut` | `bob-cli` already runs an automated daily GitHub Actions train (`.github/workflows/release.yml`, `decisions:bob-cli-releases-ride-a-daily-train`), currently stalled 324 commits behind `v0.10.0` solely by Mac test `bob-cli-14e`. Meanwhile `sase-264.1` already locked Bryan's decision `weekly_cadence = weekly` (due to PyPI `sase-core-rs` storage limits) and requires human publish approval via `/sase_gate`. |
| **A7** | **Req 6**: Required attachments specified as **Obsidian task sub-bullets** | Specify optional `require_attachments` (typed kinds: `image,pdf,text,audio,video,mail,any`) as a field on the **Standing Bead**, enforced by `sase-bob` & SASE; automatically attach `@attachment:check-finding.json` to check-triggered runs | Standing tasks live in SASE (not Obsidian), so Obsidian sub-bullet syntax has no parent task to live on and would add anatomy bloat. `bob-cli` (`agents/requests/attachments.rs`) already classifies attachments into typed kinds, making bead-level validation tiny, clean, and medium-independent. |

---

## 2. Independent Review of `dev-30` (`standing_tasks_for_routine_agents.md`)

Bryan asked us to evaluate `dev-30` critically rather than inherit its claims unexamined. Every claim in `dev-30` was re-verified against live code and git history as of `2026-12-27 22:55 EST`:

### Where We Agree with `dev-30` (Verified Against Code)

- **Naming & non-nesting:** "Standing task" + linked runs via `works_on` is strictly right (`schema.rs`, `decisions:run-links-to-its-bead`).
- **`task_type: standing` over a new `IssueType`:** Confirmed by `sase-core`'s own migration history (`drop_flag_type_migration_sql()` in `schema.rs:1523` explicitly retired `IssueType::Flag` in favor of `task_type = 'flag'`).
- **Global brake hazard:** Confirmed in `chezmoi/home/dot_config/sase/sase.yml:53-54` — both `daily_cap` and `unreviewed_hold` are set to `1000000`, so automated standing launches have zero effective safety brake unless standing tasks own their own caps and circuit breakers.
- **Historical summary horizon & `just toobig` threshold bug:** Both confirmed live (6 Python files currently >700 lines while `just toobig` exits `0`; `2026-W01..W15` and pre-Nov-17 daily notes have no summaries).
- **Rejecting "delete 3 largest unused features/day":** Confirmed — a quota is not a falsifiable invariant and has no safe stopping condition.
- **`RUNS` display cap:** Confirmed in `src/sase/bead/_cli_detail_sections_runs.py:18` — `render_run_lines` currently renders every run unbounded.

### Where We Disagree with or Significantly Extend `dev-30`

| Topic | `dev-30` Position | Our Position & Why |
| --- | --- | --- |
| **Launch strategy** | Run a **two-week manual pilot** of `refresh_docs` on a hand-made `open` bead before building `standing`. | **Disagree — ship a safe, evidenced launch directly.** Bryan explicitly noted at 21:51 (*after* `dev-30`) that he prefers a safe launch with excellent evidence over a pilot. Moreover, a hand-made ordinary `open` bead lacks the exact guards that make unattended runs safe (forgetting `keep=true` closes it; a `+1` pushes it into `TaskTriage`; agents can close it; `daily_cap: 1000000` provides no brake). |
| **Why `toobig_split` needs `autonomous` runs** | Cited only `sase bob add` blocking on unaccepted `REVIEW` tasks. | **Materially incomplete diagnosis.** Even if Bob auto-accepted tasks, Obsidian runs for `toobig_split` would still fail on three structural rules: (1) `decisions:servers-queue-note-writes` stalls overnight `athena` work while the Mac sleeps; (2) `decisions:agent-tasks-land-in-today` injects 4–31 file-split links/day into Today's Pomodoro ledger; (3) `three_layers_of_issues` requires SASE's team-level invariants to work without coupling to Bryan's personal Bob vault. |
| **"Only two jobs start agents"** | Claimed only `toobig_split` and `refresh_docs` start agents. | **Imprecise — dangerous if implemented literally.** Only those 2 jobs use unbound `proposed_launches`, but SASE's `default_config.yml` has **9 builtin/plugin infrastructure jobs** that launch agents (`approved_launch_admission`, `bead_task_triage`, `epic_launch_flush`, `epic_rearm`, `escalation_chop`, `agent_auto_restart`, `mentor_checks`, `workflow_checks`, `bob_dispatch`). The ban MUST target **unbound `proposed_launches`**, never builtin bead/patch/escalation lifecycle jobs. |
| **Agent CLI for child runs (Req 3)** | "The agent opens a gate, and your approval runs the command." | **Too raw for everyday agent ergonomics.** Asking agents to hand-author 120-line `/sase_gate` JSON bundles every time is error-prone. Provide one first-class command — `sase standing run <id> [title] -w "<why>"` — that executes directly for humans/schedulers and **automatically stages a typed `StandingRunApproval` gate** when `SASE_AGENT=1`. |
| **Check telemetry storage** | Left ambiguous whether check timestamps/streaks live on the bead or locally. | **Must split explicitly.** Writing `last_checked_at` to the git-backed bead store on a 10-minute check would create **52,560 git commits/year** in `sase--beads`. Keep high-frequency telemetry and cooldowns in local `~/.sase/standing/state.sqlite`; write to the bead store ONLY on run creation, pause/resume transitions, and circuit-breaker escalations. |
| **Required attachments (Req 6)** | Dismissed as "Not yet — none of your examples needs one." | **Refine, don't dismiss blindly.** Check-triggered runs *do* immediately benefit from automatic `@attachment:check-finding.json` payloads. Meanwhile, an optional `require_attachments` kind-list on the standing bead (checked by `sase-bob` against Bob's existing `attachments[].kind` + `flags.gmail`) is ~40 lines of code and directly unlocks manual/hybrid standing tasks (UI screenshot bugs, Gmail CI/alert batches, bank QFX imports). |
| **Daily/Weekly summaries (`bob templates`)** | Recommended scheduling `bob templates add day-summary` on Mac as a standalone cron/tick step. | **Unify with Standing Tasks!** Add `#for:<standing-bead>` directly to `day-summary` and `week-review` in `bob/config.yml`, and back the check with a rolling lookback window (bounded by `since:`) so multi-day Mac sleep or travel still catches up missed days — while manual `⌘↵` chip presses and scheduled checks deduplicate via the same dated block ID (`^day-2026-12-27`) and log under the same Standing Bead's `RUNS`. |

---

## 3. Deep Architectural Design

### 3.1 Naming & Glossary Contracts (Requirement 1)

| Term | Scope | Role | Explicitly Distinct From |
| --- | --- | --- | --- |
| **Standing Task** (`task_type: standing`, glyph `⟳`, `#5FAFFF`) | SASE & Bob | Eternal SASE task bead stating an invariant or recurring operational standard that stays `open` until retired by a human. | Bob **Recurring Task** (`🔁` calendar repetition); SASE **Goal** (`⌖`, person-owned outcome record); Bob **Area/Project Note**. |
| **Standing Run** *(short: **Run**)* | SASE & Bob | One bounded work item (a `standing_run` bead or `bob` bead) linked via `works_on: {close: "never"}` to restore a Standing Task. | **Tool Run** (guarded command record); **Job Run** (one scheduler script execution); Bob **Occurrence** (`recurred from`). |
| **Standing Check** *(short: **Check**)* | SASE | Scheduled deterministic executable returning a structured verdict (`ok`, `violated` + `finding`, or `error`) for one Standing Task. | **Sase Gate** (pauses for a human decision); **Job** emitting unbound `proposed_launches`. |

> **Why glyph `⟳` (`U+27F3`)?** Verified against `sase-core/crates/sase_core/src/task_type/spec.rs:550` (`validate_glyph` requires display width `1`): `⟳` has Unicode `East_Asian_Width = N` (guaranteed 1-cell width everywhere, unlike `∞` which is Ambiguous `A`), does not collide with any existing SASE task-type glyph (`⨯ ⚙ ✦ ≈ ▤ ◈`) or Bob's `↻ synced` marker, and reads immediately as "continuous loop" in `#5FAFFF`.

#### Draft Glossary Strand — `sase` (`sase/memory/glossary/standing-task.md`, plus `standing-run.md` & `standing-check.md`)

- **Standing Task** *(aka standing, standing bug, standing bead)*: A builtin SASE task bead (`task_type: standing`, glyph `⟳`) representing an ongoing statement that should remain true — an engineering invariant, release standard, or recurring hygiene standard. A standing task stays `open` until explicitly retired by a human, never enters `TaskTriage` or stale-bead cleanup, never promotes on `+1`, and is never auto-closed when a linked run completes. Its executable check, schedule, recipes, and brakes live in trusted local config rather than inside the synced bead.
- **Standing Run** *(aka bead run, run)*: One bounded attempt to satisfy a [[glossary:standing-task]] when its check reports a violation or when requested on approval. Each run is its own task bead (`standing_run` when autonomous; `bob` when surfaced in Obsidian) linked to the standing task through `works_on` (`close: never`) and a blocking dependency (`decisions:run-links-to-its-bead`), enforcing at most one active run at a time.
- **Standing Check** *(aka invariant check)*: A scheduled, deterministic script bound to a [[glossary:standing-task]] via local config that emits a structured verdict (`ok`, `violated` with a finding payload, or `error`). Unlike a [[glossary:gate]], a standing check never asks a human for a decision; on a violation (within brakes), the host spawns one [[glossary:standing-run]].

#### Draft Glossary Strand — `bob-cli` (`sase/memory/glossary/standing-task.md`)

- **Standing Task** *(aka standing bug)*: A long-lived SASE task bead representing a condition that should stay true (such as keeping documentation current or summarizing past daily notes). Unlike a Bob **Recurring Task** (which repeats on a calendar schedule with a [[glossary:recipe]], [[glossary:record]], and [[glossary:occurrence-chain]], and is never dispatched to agents), a standing task lives in SASE and spawns ordinary one-time Obsidian tasks linked with `#for:<bead-id>` whenever human review or intervention is needed. Distinct from an [[glossary:area-note]], [[glossary:project-note]], and [[glossary:task-template]].

---

### 3.2 Ownership & Trust Boundaries (Where Everything Lives)

A clean separation across **three layers** preserves security (`decisions:task-chips-name-a-template`), avoids git bloat in `sase--beads`, and stays ready for Bryan's four-layer issue model (`three_layers_of_issues`: SASE internal → Personal/Bob → Team/Linear → External/GitHub):

| Layer | Stored In | Synced? | What Lives Here | What MUST NEVER Live Here |
| --- | --- | --- | --- | --- |
| **1. Trusted Local Config** | `chezmoi` → `~/.config/sase/sase.yml` & `sase_<host>.yml` (plus `bob/config.yml` for period `task_templates`) | Via `chezmoi` only (operator-controlled) | Check executable (`script`), `owner_machine`, `run_every` / `not_before`, `trigger` (`git.commits_since`), agent `recipe` template, `daily_limit`, `max_consecutive_misses`, `item_cooldown_hours`, `bob_template` ID | Live bead IDs created dynamically by agents; transient run counters |
| **2. Durable Bead Graph** | Project's `beads` sidecar (`sase-core` event store) | Yes (git-backed across hosts) | Standing bead (`task_type: standing`, title, `invariant`, `check_id`, `surface`, `require_attachments`, `state: active\|paused`, `pause_reason`); Run beads (`standing_run` or `bob`) with `works_on: {bead_id, close: "never"}`, blocking dependency, `@attachment:check-finding.json`, structured `return`, and circuit-breaker escalation notes | Raw shell commands or executable prompt recipes; no-op check timestamps (would cause 50k+ git commits/yr) |
| **3. Local Check Runtime** | `~/.sase/standing/state.sqlite` on `owner_machine` | No (host-local) | `last_checked_at`, `last_verdict`, `last_summary`, rolling 24h run timestamps, `consecutive_misses`, `(item_key, fingerprint)` attempt timestamps, pending post-run verification item | Source of truth for active/paused governance (always checked against the bead!) |

**Why this directly supports Team-Level Bugs (`sase_blog_zettel/three_layers_of_issues.md`):**
Because the Standing Task is a medium-independent SASE bead in Layer 2, Bob is purely a **Personal-layer surface adapter** (`surface: obsidian`). When a Team layer (Linear) or External layer (GitHub Issues) mirrors a standing bug in the future, adding `surface: linear` or mirroring escalations to a team tracker requires **zero changes** to `sase-core`, `works_on`, Standing Checks, or brakes.

---

### 3.3 `sase-core` Lifecycle Rules (Zero Special-Case Hacks)

Rather than scattering `if issue.task_type == "standing"` checks across Python and Rust (repeating `is_flag_task()`), extend `TaskTypeSpecWire` in `sase-core/crates/sase_core/src/task_type/spec.rs` with one clean declarative `lifecycle` block (stamped onto `IssueWire` at creation time as sparse booleans, matching `close_requires_return` and `close_on_delegated_child` so older/pluginless readers enforce them safely):

```rust
pub struct TaskTypeLifecycleWire {
    #[serde(default, skip_serializing_if = "is_false")]
    pub never_auto_close: bool,   // works_on MUST use close: "never"; deliver_named_bead never closes
    #[serde(default, skip_serializing_if = "is_false")]
    pub human_close_only: bool,   // close refuses when SASE_AGENT=1
    #[serde(default, skip_serializing_if = "is_false")]
    pub triage_exempt: bool,      // stays open; update -s ready refuses; +1 never promotes to ready
}
```

Four concrete guarantees enforced in `sase-core` (honoring `decisions:rust-core-required`):

1. **Auto-close impossible (`create.rs` + `close_remove.rs`):** Creating a run with `works_on.close == "when_done"` targeting a `never_auto_close` bead is refused; `deliver_named_bead()` also double-checks `never_auto_close` so a legacy run can never close it. In `sase-bob`, `#for:<standing-id>` automatically resolves `close = "never"` (`stays open`), so Bryan never has to type `, keep=true` (typing it remains valid and harmless).
2. **Agent retirement forbidden (`close_remove.rs`):** Closing a `human_close_only` bead inside a SASE agent (`SASE_AGENT=1`) fails with a clear teaching error. Humans retire it explicitly via `sase bead close <id> -R done|canceled -w "<reason>"`. Canceling a standing bead by a human still cancels any active Run via `decisions:canceled-bead-stops-agents`.
3. **Never leaks into triage or stale cleanup (`plus_one_snooze.rs`, `update.rs`, `sase_chop_bead_task_triage.py`, `sase_chop_bead_stale_cleanup.py`):** A standing bead starts `open` and stays `open` until retired. `sase bead update <id> -s ready` refuses. `sase bead +1 <id>` appends evidence without promoting `open → ready`. Both triage and stale-cleanup sweeps skip `triage_exempt` beads.
4. **Capped `RUNS` rendering (`src/sase/bead/_cli_detail_sections_runs.py` & TUI `beads_detail.py`):** Default `sase bead read` / TUI detail renders the newest **15** runs plus a compact roll-up header (`RUNS (142 total · 134✓ 5◐ 3✗ · showing newest 15; pass --all-runs for full history)`), preventing unbounded terminal dumps at 1,500+ runs/year.

---

### 3.4 Standing Check Lifecycle, Post-Run Verification & Circuit Breaker

*Figure 1 — Every standing check runs on its single configured owner host, passes single-flight and per-task brakes before creating either an autonomous or Obsidian run, and re-verifies the triggering item after the run ends so repeated failures pause and escalate cleanly.*

```mermaid
---
title: "How does a standing check create, verify, and brake a run?"
accTitle: "Standing check lifecycle and circuit breaker"
accDescr: "The owner host runs the check on schedule. Violations verify single-flight and daily limits, spawn an autonomous or Obsidian run, and re-verify the item after completion. Two consecutive misses pause the standing bead and escalate once."
config:
  layout: dagre
  flowchart:
    rankSpacing: 24
    nodeSpacing: 22
    wrappingWidth: 230
---
flowchart TD
  RUN["`**Owner host runs check**<br/>JSON verdict`"]
  V{{"`**Violated?**`"}}
  OK["`**No-op**<br/>log locally`"]
  FREE{{"`**Free & under cap?**`"}}
  HOLD["`**Wait**<br/>busy or capped`"]
  SURF{{"`**Surface?**`"}}
  AUTO["`**Autonomous Run**<br/>run bead + finding`"]
  OBS["`**Obsidian Task**<br/>#for + #agent`"]
  VER{{"`**Re-check passes?**`"}}
  PASS["`**Reset streak**<br/>move checkpoint`"]
  MISS{{"`**2nd miss?**`"}}
  COOL["`**Cooldown item**<br/>retry later`"]
  PAUSE["`**Pause & escalate**<br/>one Obsidian task`"]
  RUN --> V
  V -->|"ok / error"| OK
  V ==>|"violated"| FREE
  FREE -->|"no"| HOLD
  FREE -->|"yes"| SURF
  SURF -->|"autonomous"| AUTO
  SURF -->|"obsidian"| OBS
  AUTO -->|"run ends"| VER
  OBS -->|"run ends"| VER
  VER -->|"yes + done"| PASS
  VER -->|"no / fail"| MISS
  MISS -->|"no"| COOL
  MISS -.->|"yes"| PAUSE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class RUN,AUTO,OBS focus
  class V,FREE,SURF,VER,MISS decision
  class OK,HOLD,PASS,COOL,PAUSE outcome
  class PAUSE proposed
```

*(Verified render with `mmdc 12.0.0` under the Highlights PDF config: 713 × 1064 px, 83.9% fit, visually inspected.)*

#### Check Verdict JSON Contract (Requirement 4)

A Standing Check reuses SASE's existing `sase.jobs` execution engine (getting `run_every`, `for_each`, `trigger: git.commits_since`, `inhibit_if`, `JobReport`, Services tab live log tailing, `sase axe job run --dry-run`, and code-swap protection for free) while adding two small scheduler primitives:
1. **`not_before: "HH:MM"`** (optional wall-clock window in `timezone: America/New_York`, needed for nightly/morning release and summary checks).
2. **`standing:` job block** binding the job to a standing bead and replacing raw `proposed_launches` with a typed **`standing_verdict`** document:

```json
{
  "schema_version": 1,
  "status": "violated",
  "summary": "6 Python files exceed 700 lines; worst is tests/test_mobile_agent_kill_retry.py (753 lines)",
  "finding": {
    "item_key": "tests/test_mobile_agent_kill_retry.py",
    "fingerprint": "sha256:9f82c1...",
    "title": "Split tests/test_mobile_agent_kill_retry.py (753 → ≤700 lines)",
    "vars": { "file": "tests/test_mobile_agent_kill_retry.py", "lines": "753", "floor": "700" },
    "details": { "line_count": 753, "floor": 700, "backlog_count": 6 }
  }
}
```

- **`status: "ok"`** → local no-op (updates `~/.sase/standing/state.sqlite` only; zero git commits). If a previous run was awaiting verification, clears `consecutive_misses` to `0` and advances `git.commits_since`.
- **`status: "error"`** → records `check_error` on the Services tab; never spawns a run and never counts as a false violation.
- **`status: "violated"`** → host checks: (1) `state == active` on the standing bead, (2) `owner_machine == this_host`, (3) no open Run bead blocking the standing bead (plus, for `obsidian`, `sase bob add`'s check for an existing open/unreviewed task), (4) `runs_today < daily_limit`, (5) `(item_key, fingerprint)` not in cooldown (`attempts < max_item_attempts` in `item_cooldown_hours`).
- **Dispatch:**
  - If `surface == autonomous`: creates a `standing_run` bead (`works_on: {bead_id, close: "never"}`, `close_requires_return: true`, blocking dep published atomically via the same 5-step attach protocol from `sase-25r`), attaches `@attachment:check-finding.json`, renders the trusted local `recipe` with `finding.vars` (strictly as data / validated scalar variables), and grants an `approved_launch` (`via: "standing"`).
  - If `surface == obsidian`:
    - When `bob_template` is configured (e.g., `day-summary`, `week-review`): invokes `bob templates add <id> -f json` (already idempotent via dated block IDs and wired with `#for:<standing-id>` in `bob/config.yml`).
    - Otherwise (dynamic findings like `refresh_docs`, `release`, `ci_watch`): invokes `sase bob add <standing-id> "<finding.title>" --recipe "<rendered>" --attach <finding.json> --agent -f json`, which sanitizes `title` through `bob capture-parse` and guarantees at most one open Obsidian task per standing bead.
- **Obsoleting unbound `proposed_launches`:** Once `refresh_docs` and `toobig_split` migrate onto `standing:`, enable `axe.require_standing_for_launches: true` so AXE refuses any user job emitting `proposed_launches` without a `standing:` bead binding. Builtin infrastructure jobs (`approved_launch_admission`, `bead_task_triage`, `epic_launch_flush`, `escalation_chop`, `agent_auto_restart`, `mentor_checks`, `workflow_checks`, `bob_dispatch`) do not use `proposed_launches` and remain completely untouched.

---

### 3.5 Agent CLI & Gate Interface (Requirement 3)

Per `cli_rules.md` (alphabetical subcommands, short aliases on every public long option, bare `sase standing` delegates to `list`, rich color output):

```bash
sase standing                                      # delegates to `list`
sase standing check <id> [-n|--dry-run] [-f|--format]
sase standing create -t "<title>" -i "<invariant>" -w "<reason>" \
  [-c|--check <check-id>] [-s|--surface autonomous|obsidian] \
  [-A|--require-attachments <kinds>]
sase standing list [-a|--all] [-f|--format] [-p|--project <proj>]
sase standing pause <id> -r "<reason>"
sase standing resume <id> -r "<reason>"
sase standing run <id> [title] -w "<reason>" \
  [-a|--attach <path>...] [-d|--dry-run] [-f|--format] \
  [-n|--note <bob-note>] [-r|--recipe <text>] \
  [-s|--surface autonomous|obsidian] [-t|--turn]
sase standing show <id> [-a|--all-runs] [-f|--format] [-n|--limit N]
```

#### How `sase standing run` Works Inside an Agent (`SASE_AGENT=1`)

Both `sase bob add` (`add.py:98`) and `bob capture` (`decisions:task-owned-sase-blocks`) rightly refuse agents from writing `#agent` or `sase` blocks directly. Instead of forcing agents to hand-craft raw `/sase_gate` JSON, `sase standing run` handles both callers seamlessly:

1. **Human or scheduler caller (`SASE_AGENT` unset):** Validates standing bead is `open` and `active` (unless `--force`), checks required attachments (Req 6), enforces single-flight and brakes, and immediately creates the Run (`standing_run` bead or Obsidian task via `sase bob add`).
2. **Agent caller (`SASE_AGENT=1`):** Never touches the vault or bead store directly. Instead it validates the arguments, snapshots any `--attach` files into the gate bundle, and automatically stages a typed **`StandingRunApproval`** SASE Gate (as a gate turn when `--turn` is passed, obeying `decisions:gates-never-block` and `decisions:handoffs-end-through-host-completion`):
   - **Presentation:** Carries the `⟳ standing` identity chip (`#5FAFFF`), standing bead title + invariant, proposed run title, agent's `-w/--reason`, target surface, and attached evidence paths.
   - **Query:** `approve OR draft OR reject` (for `obsidian` surface; `approve OR reject` for `autonomous`):
     - **Approve & Launch:** Executes `sase standing run ...` in the host reviewer environment (outside `SASE_AGENT`, so Bob's signed-agent guard stays 100% intact!).
     - **Create Draft Only:** Runs `sase bob add <id> ...` *without* `--agent` so Bryan can edit the task in Obsidian before arming it.
     - **Reject:** No-op with optional feedback.
3. **Integration with `/sase_new_task`:** Update `/sase_new_task` so when an agent discovers an issue already governed by an active Standing Task (e.g., an oversized Python file or stale docs), it appends a note or calls `sase standing run` instead of filing a duplicate `bug` bead or running `sase bead +1`.

---

### 3.6 Required Attachments & Run Inputs (Requirement 6)

Requirement 6 asks: *"Recurring tasks should be able to specify required attachments (maybe specified as task sub-bullets somehow, for example) that child tasks need to specify in order to be worked by agents. Think hard about if and when we could use this functionality."*

**Honest Assessment — When It IS vs. IS NOT Useful:**

- **Do NOT use it for the automated Wave 1 use cases (`toobig_split`, `day-summary`, `week-review`, `refresh_docs`, `release`):** None of those expect Bryan to manually drag a file onto a task; they need *machine-generated structured context*, which our Check Verdict contract solves automatically by attaching `@attachment:check-finding.json` to every check-created Run!
- **DO support it cleanly for manual and event-driven hybrid standing tasks:** There are three genuine, high-value situations where a standing task SHOULD refuse to launch a Run until specific attachment evidence is present:
  1. **Visual / UI defect standing tasks** (e.g., *"Fix SASE TUI visual/layout regressions"*): `require_attachments: image` — stops a half-baked `#agent` task from wasting an `@xlarge` run without a screenshot!
  2. **Email-triggered standing tasks** (`bob-cli-18z` — e.g., *"Triage machine resource alerts"*): `require_attachments: mail` — guarantees the task carries a linked Gmail mail note before dispatch.
  3. **Document / statement workflows** (e.g., *"Reconcile monthly statement PDF / QFX"* or *"Review design PDF"*): `require_attachments: pdf` (or `text`).
- **Design (no Obsidian sub-bullet syntax!):**
  - Store an optional comma-separated `require_attachments` field on the Standing Bead (`image`, `pdf`, `text`, `audio`, `video`, `mail`, `any`).
  - `bob-cli` (`src/native/agents/requests/attachments.rs`) ALREADY parses every task embed/clip into `attachments[].kind` (`image | video | audio | pdf | text`) and `flags.gmail`!
  - In `sase-bob/src/bob_sase/for_bead.py` (`check_bead` / `intake.py` / `sase bob preview`), if the target standing bead declares `require_attachments`, verify that the Bob task has at least one `status == "resolved"` attachment matching each required kind (or `flags.gmail == true` for `mail`).
  - If missing, refuse cleanly with a clear Task Card & `⚠️ AGENT:` row:
    `needs an image attachment for sase-sb9 · attach one, or remove #agent`
  - **Cost:** ~40 lines in `sase-bob` + 1 optional field on the `standing` task-type spec; zero changes to `bob-cli` task anatomy!

---

### 3.7 Visual Polish Across CLI, TUI, and Obsidian

**1. SASE CLI (`sase standing`):**

```text
⟳ STANDING TASKS · 5 active · 1 paused · 1 running

ID        STATUS      SURFACE     CHECK        STREAK  7D RUNS      INVARIANT
sase-sb1  ● run 4m    autonomous  2m ago       0/2     26✓ 1◐       Keep Python files ≤ 700 lines
sase-sb2  ✓ ok        obsidian    18m ago      0/2      1✓          Keep sase docs up to date (83/100)
bob-sb1   ▲ paused    obsidian    12m ago      2/2      0✓ 2✗       Keep bob-cli release train shipping
dev-sb1   ✓ ok        obsidian    4h ago       0/2      7✓          Keep past daily notes summarized (≥2026-11-17)
dev-sb2   ✓ ok        obsidian    1d ago       0/2      1✓          Keep past weekly notes summarized (≥2026-W27)
```

**2. SASE Bead Detail (`sase standing show sase-sb1` & TUI Beads Pane):**
Standing tasks group under a collapsible `⟳ STANDING (N)` section at the top of the Beads pane (distinct from `TASKS` and `FLAGS`), showing a compact **HEALTH** block above the capped **RUNS** section:

```text
⟳ sase-sb1 · Keep Python files ≤ 700 lines                         standing · open
  HEALTH   active · autonomous · owner athena · check toobig_split (2m ago: 6 >700)
  BRAKES   3/12 today · 0/2 misses · 1 active run
  RUNS (142 total · 134✓ 5◐ 3✗ · newest 15)
    ● sase-29k   running 4m        Split tests/test_mobile_agent_kill_retry.py (753 → ≤700)
    ✓ sase-29a   done · today      Split src/sase/axe/chop_runner.py (741 → 412 + 308)
    ◐ sase-28x   partial · Dec 26  Split tests/test_github_actions_release.py (739 lines left)
    … +139 older runs (`--all-runs` to expand)
```

**3. Obsidian Task Card & Agent Card (`bob-plugins`):**
Already works out of the box from `sase-25r` (`for.line` & `for_bead_state`) with two tiny visual upgrades:
- Task Card launch check displays `⟳` when the `#for` target is a standing bead:
  `⟳ For sase-sb2 · Keep sase docs up to date · stays open`
- When `require_attachments` is unmet, Task Card surfaces the exact refusal row before `#agent` is armed.

---

## 4. Evaluation of First Use Cases & Additional Recommendations (Requirements 2, 5, 7)

### 4.1 The Requested Use Cases

| Use Case | Current Reality (Measured 2026-12-27) | Recommended Spec (Surface, Cadence, Owner, Check) | Verdict |
| --- | --- | --- | --- |
| **1. Keep Python files ≤ 700 lines (`sase`)** | **6 files > 700 lines** (711–753 lines); `just toobig` exits `0` because hard limit is 1000; **125 `toobig-` commits in 30 days** (~4.2/day). | **`autonomous`** · **10m check**, `daily_limit: 12`, `owner: athena` · Reuse `bugyi_chop_toobig_split` worst-first scanner against 700-line floor + `(path, sha256)` 24h cooldown (2 attempts) + `%if` admission recheck. Escalates to Obsidian on 2nd miss. | **Ship Wave 1** (replaces `toobig_split` `proposed_launches`) |
| **2. Documentation is up-to-date (`sase`, `bob-cli`, `actstat`, `fleet`, `sase-spotify`)** | 9 `refresh_docs` commits in `sase` over 30d (~1/week); `sase_athena.yml` currently checks every 3h at `threshold: 100` with `checkpoint: on_action_success`. | **`obsidian`** (1 standing bead per enabled project) · **3h check**, `owner: athena` · Keep `git.commits_since` with `checkpoint: on_action_success` (NOT "since last launch"!), per-project thresholds (`sase: 100`, `bob-cli: 100`, `fleet: 30`, `actstat: 25`, `sase-spotify: 25`), single Run bead executing update→polish macro workflow. | **Ship Wave 1** (first migration off `proposed_launches`) |
| **3. Every past daily file has a summary** | Last ~40 days summarized (since `2026-11-17`); ~1,190 older notes (2023–2026) unsummarized. `day-summary` template already exists in `bob/config.yml` (`bob-cli-18s`). | **`obsidian`** (in private project for `gtd_daily`) · **daily check (`not_before: "05:00"`)**, `owner: mac` · Horizon `since: 2026-11-17`, rolling 7-day catch-up via `bob periods` missing-summary check; add `#for:<standing-id>` to `day-summary` template so chip presses and scheduled checks share one block ID and one `RUNS` ledger! | **Ship Wave 1** (unifies with `bob-cli-18s`) |
| **4. Every past weekly file has a summary** | `2026-W01..W15` unsummarized (`bob periods list -k week`); recent weeks summarized. `week-review` template already chains `^day-{last-week.sunday}` → `^week-{last-week}` via `starts after`. | **`obsidian`** (same private project) · **weekly check (Mondays `not_before: "05:30"`)**, `owner: mac` · Horizon `since: 2026-W27`, rolling 4-week catch-up; add `#for:<standing-id>` to `week-review` template. | **Ship Wave 1** (unifies with `bob-cli-18s`) |
| **5. Public package release — `bob-cli` (Req 5)** | Daily GitHub Actions train (`.github/workflows/release.yml`) already automates releases with zero agent needed — but is **stalled 324 commits behind `v0.10.0` (Dec 16)** due to Mac-only test `bob-cli-14e` (`[READY] [+4]`). | **`obsidian`** · **daily check (`not_before: "08:00"`)**, `owner: athena`, `daily_limit: 1` · Invariant: *"bob-cli release train ships within 48h of new commits."* Check inspects latest GitHub Actions `Release` runs + commits since last tag; fires ONLY when unreleased commits exist AND train has failed/stalled ≥ 2 runs (attaching failing job/step JSON). | **Ship Wave 1** (immediate real-world value: unblocks 324 commits!) |
| **6. Public package release & release train — `sase` (Req 5 & Req 7)** | PyPI is on `v0.18.1` (Oct 25, **1,477 commits behind**); epic `sase-264.1` is actively shipping `0.20.0` + `tools/release_cut` with Bryan's explicit decision **`weekly_cadence = weekly`** (PyPI `sase-core-rs` storage constraint) and `/sase_gate` publish approval. | **`obsidian`** · **weekly check (`not_before: "02:00"` Sundays)**, `owner: athena`, `daily_limit: 1` · Invariant: *"PyPI has a weekly frozen-commit sase release."* Check runs `tools/release_cut plan --json`; fires when ≥7 days since PyPI release, unreleased commits > 0, and a green SHA has a published `sase-core-rs`. Worker rehearses, repairs CI if needed, pauses at Bryan's publish `/sase_gate`, copies bump back, and attaches 5-point PyPI proof (`sase-261`). | **Ship Wave 2** (right after `sase-264.1` lands `tools/release_cut`; fulfills Req 5 & Req 7 together) |

### 4.2 Explicitly Rejected Candidate vs. High-Value New Standing Tasks to Consider

- **Reject (Linked Task): *"Use a standing bug to delete the 3 largest unused features every day!"***
  - **Why:** A daily deletion quota can never become true, has no stopping condition, and risks ripping out dormant-but-vital recovery/safety code.
  - **Better alternative:** A **weekly `obsidian` audit standing task** (*"Review dormant zero-footprint feature candidates"*): fires at most once/week ONLY when `sase footprint` flags features with 0 observed uses over 60+ days, producing a ranked short-list for Bryan to prune selectively.

- **Five High-Value New Standing Tasks Worth Implementing Next (Wave 2/3):**
  1. **`master` CI is green (one per active repo: `sase`, `sase-core`, `bob-cli`, `sase-bob`)** — **`obsidian`** (or `autonomous` for deterministic lint/format fixes). Reuse `bugyi_chop_ci_watch`'s fail-closed GitHub API evidence (debounced 2 ticks / 10m) rather than routing CI emails through Gmail filters (`bob-cli-18z`): zero email parsing fragility, exact job/step/SHA JSON attached automatically.
  2. **No expired feature flags remain in code (`sase`)** — **`obsidian`**, daily check wrapping existing `tools/check_feature_flags` / `flag_due.py`. Spawns one bounded flag-removal Run when any flag passes `remove_by_date` or `remove_by_release`.
  3. **Plugin release PRs & `sase-core` pin stay current (`sase` org)** — **`autonomous`** (or `obsidian` for breaking bumps). Catches stuck plugin releases (e.g., `sase-research-artifacts` PR open since Oct 15 per `sase-261`) and stale `sase-core-revision.txt` pins.
  4. **Open task-bead backlog stays triaged (`sase`, `bob-cli`)** — **`obsidian`**, weekly check firing when open/ready task beads exceed a threshold (e.g., `> 20`), automating Bryan's manual `#bd/review_tasks` workflow into a top-7 impact ranking.
  5. **Vault period notes have zero dangling links (`bob` personal)** — **`obsidian`**, weekly check on `mac` wrapping `bob periods list -p` (which currently reports **4 real dangling links** in Nov–Dec 2026 notes!) scoped to `since: 2026-11-17`.

---

## 5. Recommended Implementation Plan (Safe Launch with Evidence)

Honoring Bryan's 21:51 guidance (*"prefer a safe launch with excellent evidence over a pilot"*), implement in **six clean, verifiable phases** across the repos — respecting `decisions:rust-core-required` and multi-machine upgrade ordering (`sase-core` → `sase` → `sase-bob` / `bob-cli` / `bugyi-chops` → `chezmoi`):

| Phase | Repo(s) | Deliverable | Acceptance Evidence |
| --- | --- | --- | --- |
| **1. Core lifecycle & spec** | `sase-core` | Add `TaskTypeLifecycleWire` (`never_auto_close`, `human_close_only`, `triage_exempt`) stamped on `IssueWire`; enforce in `create.rs`, `close_remove.rs`, `plus_one_snooze.rs`, `update.rs`; export capability probe `bead_create_supports_standing_lifecycle`. | Rust unit + replay golden tests covering every guard + PyO3 round-trip + `sase tool run check`. |
| **2. Builtin `standing` types, CLI & TUI** | `sase` | Ratchet `sase-core-revision.txt`; register builtin `standing` (`⟳`, `#5FAFFF`) and `standing_run` task types; skip `triage_exempt` in `bead_task_triage` and `bead_stale_cleanup`; cap `RUNS` to newest 15 (`--all-runs`); ship `sase standing list|show|create|check|run|pause|resume` (with automatic `StandingRunApproval` gate when `SASE_AGENT=1`); add `⟳ STANDING` group & Health block in TUI Beads pane; update `/sase_new_task`; add `sase` glossary strands. | `just check` green; CLI + TUI visual snapshot tests; E2E test proving `SASE_AGENT=1 sase standing run` stages a gate and host approval executes cleanly. |
| **3. Standing Check dispatcher & brakes** | `sase` | Extend scheduler jobs with `standing:` config block, `not_before` clock window, `standing_verdict` JSON contract, host-local `~/.sase/standing/state.sqlite`, per-task `daily_limit`, `(item_key, fingerprint)` cooldown, post-run re-verification, 2-miss auto-pause + single Obsidian escalation, and `axe.require_standing_for_launches` guard. | Hermetic multi-tick tests proving: no-op = 0 git commits; single-flight lock holds overlap; `daily_limit` stops runaway even with `approved_launch.daily_cap = 1_000_000`; 2nd miss pauses bead and creates exactly 1 escalation task. |
| **4. Bob integration & attachments** | `sase-bob`, `bob-cli`, `bob-plugins` | In `sase-bob`: `#for:<standing-id>` auto-infers `stays open`; extend `sase bob add` with `--attach <path>` (or note attachment staging) for `check-finding.json`; enforce optional `require_attachments` kinds in `for_bead.py` / `preview` / `intake`. In `bob-cli`: add `standing-task` glossary strand + `bob periods missing --since <date> -f json` helper for rolling summary catch-up. In `bob-plugins`: render `⟳` in Task Card `for.line` for standing targets. | `sase-bob` E2E tests on `real_sase_*` harness; `bob-cli` `sase tool run check`; `bob-plugins` build + tests + `bob plugins sync`. |
| **5. Wave 1 checks & migration** | `bugyi-chops`, `sase`, `chezmoi` | Port `toobig_split` and `refresh_docs` to emit `standing_verdict`; add `bob_release_unblock` check and `bob_period_summaries` check (`owner: mac`); add `#for:<standing-id>` to `day-summary` & `week-review` in `bob/config.yml`; create the 5 Wave 1 standing beads; update `sase`/`sase-bob`/`bob-cli` across `athena`, `apollo`, `mac` via `chezmoi update -a --force`; flip `axe.require_standing_for_launches: true`. | Dry-run every Wave 1 check (`sase standing check <id> -n`), then verify 1 live green run of each surface (`autonomous` split + `obsidian` docs/summary/bob-release) with `RUNS` history, return evidence, and zero unintended vault/git churn. |
| **6. Wave 2: `sase` weekly release** | `sase`, `chezmoi` | After `sase-264.1` lands `tools/release_cut`, add weekly `sase` frozen-commit release check (`owner: athena`, `surface: obsidian`, `not_before: "02:00"` Sundays, `/sase_gate` publish approval until 2 clean releases complete). | `sase standing check <sase-rel-id> -n` returns valid `release_cut plan` candidate JSON; first weekly run attaches 5-point PyPI proof. |

### Open Calls for Bryan (3 Quick Decisions at Plan Approval)

1. **`autonomous` surface for `toobig_split` (Recommended: Yes):** Confirm that file splits should run autonomously on `athena` (recorded in the Standing Bead's `RUNS` ledger, escalating to Obsidian only after 2 consecutive misses) rather than creating 4+ daily Obsidian tasks.
2. **Default `surface` for `refresh_docs` (Recommended: `obsidian`):** At ~1 run/week per active project, Obsidian review lets you skim prose quality on the Agent Card. Prefer `autonomous` if you want docs refreshes completely hands-off too.
3. **Summary horizon dates (Recommended: `2026-11-17` for daily, `2026-W27` for weekly):** Confirm no historical backfill of 2023–2026 unsummarized notes is wanted.
