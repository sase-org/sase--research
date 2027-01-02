# Designing SASE's TUI Tools Panel: Audit, Critique, and Architecture

- **Bead:** `sase-2bf` (`sase.md#^tools-penel`)
- **Researcher:** `gem`
- **Date:** 2027-01-02
- **Scope:** Top-bar `tools:` indicator click experience, Admin Center `Tools` vs. `Procs` placement, live command/agent/reason/ETA visibility, 1-keypress Tools↔Procs navigation, and `sase-core` backend extensions.

---

## 1. Executive Summary & Recommendation

**Bottom line:** **Do not build a new standalone "Tools Panel", and do not merge ToolRuns into the `Procs` tab.** Instead, **overhaul the existing `Admin Center › 7 Tools` (`ToolRunsPane`) in place** and upgrade the top-bar `tools:` indicator (`ToolsIndicator`) with per-chip click routing.

The single most important finding from the codebase is that **`Admin Center › Tools` already exists** (shipped in epic `sase-1bt.10` / `sase-1bt.11`) and **clicking `tools:` in the TUI header already opens it** (`action_open_live_tool_runs`). Yet in practice it feels broken and invisible for five concrete reasons:

1. **Zero TCSS styling:** `src/sase/ace/tui/styles.tcss` has **not a single CSS rule** for `ToolRunsPane` — unlike `ProcsPane` and `LogsPane` beside it, it renders raw default Textual widgets with monochrome unstyled rows, a duplicated header line, and a permanently open filter input box (`tests/ace/tui/visual/snapshots/png/tool_runs_admin_runs_120x40.png`).
2. **Critical cursor-selection bug:** `ToolRunsPaneRenderMixin._selected_identity()` reads `getattr(option_list.highlighted, "id", None)`, but Textual's `OptionList.highlighted` is an `int | None` index, not an `Option`. `_selected_identity()` **always returns `None`** in production — moving `j`/`k` never updates the detail pane or targets `a`/`s`/`v`/`y`/`r`.
3. **Header-to-panel mismatch:** In Bryan's screenshot (`image-1.png`), `tools: ⚒ 3  ⚒⚠ 3  ⚙ 1` counts 7 live items across three chips — healthy ToolRuns, silent ToolRuns, and **bare monitors** (`⚙ 1`). Today, clicking any chip runs the same action, drops bare monitors completely, discards `ToolRunGlance` live progress fields after sorting, omits live/silent runs older than the newest 100 briefs, and never passes `now_s`, `silent_after_s`, or `tail` to `render_tool_run_block()`.
4. **One-way Tools↔Procs link:** `ProcsPane` already jumps to `ToolRunsPane` in 1 keypress (`<enter>` → `7 Tools`), but `ToolRunsPane` has **no link back to `4 Procs`**, even though both tabs live inside the same `ConfigCenterModal` which already supports `proc_focus_target` and `switch_to_tab("procs")`.
5. **Missing `reason` and stage-aware ETA:** `sase tool run` has no `-r/--reason` flag (and `sase monitor start`'s `-r/--reason` defaults to `"run command"` and isn't forwarded to `ToolRun`), while live `apollo` telemetry proves naive whole-run `typical_ms` has a **49.2×** p10–p90 spread on `sase` `check` because early lint failures dilute full runs — whereas **conditional remaining-from-stage-$k$ empirical quantiles** in `sase-core` can produce honest, tight remaining-time bands (`p50–p90`).

### Requirement & Goal Scorecard

| Prompt Item | Current State | Recommended Design |
|---|---|---|
| **Placement** ("new panel or improve existing?") | `Admin Center › 7 Tools` already wired to `tools:` click, but unstyled and buggy | **Overhaul `Admin Center › 7 Tools` in place**; mirror header chips (`⚒`, `⚒◷`, `⚒⚠`, `⚙`) and default header opens to a `LIVE` focus mode |
| **Req 1:** Link to Procs in minimal keypresses | Procs→Tools works (`<enter>`), Tools→Procs missing | **1 keypress (`p` or `<enter>` on proc-backed rows)** jumps in-modal to `4 Procs` focused on the exact proc; **`#` or Procs `<enter>`** bounces back in 1 keypress; graceful handling for inline (proc-less) and dual-proc (adopted + joined monitor) runs |
| **Req 2:** Screenshots/mocks ("wow me") | Existing snapshot `tool_runs_admin_runs_120x40.png` is stark/broken | Full-width TUI wireframes in §7; implementation updates PNG visual goldens with real wire shapes + live `sase screenshot` evidence |
| **Goal 1:** Running tool + exact command | `display_argv` parsed in Rust `LeanRunRow` then discarded before `Glance`/`Brief`; only fetched in `Detail` | Expose `display_argv` on `ToolRunGlanceWire` & `ToolRunBriefWire` (near-zero cost); show `$ argv` + active stage `▶` in list and detail; show `ObservedProc.command` for bare monitors |
| **Goal 2:** Associated agent ("always one?") | **No** — human shells, `-H`, TUI `:`, and Catalog `r` have `agent=None`; pane shows raw hex ID or `—` | Explicit semantic origin badges (`@agent`, `tui :`, `manual`, `shell`); include bare monitors (`⚙`) so panel matches `tools:` 1-to-1 |
| **Goal 3:** Why the agent made the call | `sase tool run` has no `-r/--reason`; `sase monitor start -r` defaults to `"run command"` and isn't forwarded | Add nullable `reason` to `runs` in `sase-core`, add `-r/--reason` to `sase tool run` (**required for top-level agents**, optional for humans, inherited by nested/monitored runs), forward `monitor_reason`, update agent docs/skills/guards |
| **Goal 4:** Elapsed + expected remaining time | Elapsed omitted in pane; whole-run `typical_ms` is 49.2× wide on `check` | Live 1s in-memory elapsed ticker + Rust-owned **stage-aware conditional survival ETA (`p50–p90`)** gated on `n >= 5`, with honest overrun states and elapsed/timeout bar for bare monitors |

---

## 2. Current State Audit: What Already Exists & 8 Verified Bugs

### 2.1 How the Top-Bar `tools:` Indicator Actually Works

In `image-1.png`, the boxed top-bar cluster reads:

```text
tools:  ⚒ 3   ⚒⚠ 3   ⚙ 1
```

Tracing `src/sase/ace/tui/actions/_proc_action_observer.py:140-185`, `src/sase/ace/tui/tool_runs/top_bar.py`, `src/sase/ace/tui/widgets/tools_indicator.py`, and `src/sase/ace/tui/_proc_observer_models.py` (`proc_gear_lanes`):

1. **`⚒ N` (cyan `#87D7FF`):** Healthy unsettled `ToolRun`s (`state IN ('created', 'running')`) from `tool_run_live_glance()` (capped at `TOOL_RUN_GLANCE_MAX_RUNS = 200`), with live child runs folded into live parents (`_fold_live_children`) and excluding silent runs.
2. **`⚒⚠ M` (red `#FF5F5F`):** Live `ToolRun`s whose `now_ts - last_activity_ts >= silent_after_s` (60 s = 6 missed 10 s `LoadSampler` heartbeats).
3. **`⚙ K` (orange `MONITOR_GEAR_HUE`):** **Bare monitors** — active `ObservedProc` rows where `origin == MONITOR_PROC_ORIGIN` (`sase monitor start`) that do *not* carry a `tool-run` / `tool-run:<id>` / `tool-run-join:<id>` carrier tag (e.g., `bob-cli 4 (TESTING)` in `image-1.png`, `gh run watch`, `sleep`, or raw un-wrapped commands).
4. **Click wiring:** `ToolsIndicator` inherits `TopBarGroup` with a single class-level `CLICK_ACTION = "open_live_tool_runs"` (`src/sase/ace/tui/widgets/tools_indicator.py:28`). Clicking anywhere on `tools: ⚒ 3 ⚒⚠ 3 ⚙ 1` invokes `BaseAdminActionsMixin.action_open_live_tool_runs()` (`src/sase/ace/tui/actions/_base_admin.py:75-92`), setting `session_state.tools.active_view = "runs"` and `session_state.tools.all_projects = True`, and pushing `ConfigCenterModal(initial_tab="tools")`.

### 2.2 Visual Contrast: Existing `7 Tools` vs. `4 Procs`

Inspecting the committed PNG snapshots reveals immediately why `Admin Center › Tools` feels unfinished compared to its neighbor `Admin Center › Procs`:

- **`tests/ace/tui/visual/snapshots/png/config_center_procs_tab_120x40.png` (`4 Procs`):** Crisp title bar with mirrored gear/tool chips (`⚙ 2  ⚒ 1  ⚙ 1  [4 running · 4 done]`), collapsible syntax-highlighted `ProcsFilterBar`, bordered `40% / 60%` panels with `config-region-header` captions (`Procs` / `Output — tool:check`), colored 2-line rows, live spinner + output tail, `'` quick-jump hints, and conditional `⏎: run` jump into `7 Tools`.
- **`tests/ace/tui/visual/snapshots/png/tool_runs_admin_runs_120x40.png` (`7 Tools`):** Monochrome raw `OptionList` wrapped inside Textual's default blue focus outline, **no border** on the detail panel, duplicated title text (`⚒ Tools   Runs | Failures | Catalog`) sitting directly on top of `PanelTabStrip` (`Runs | Failures | Catalog`), a tall empty default `Input` widget eating 3 rows even when unused, plain text rows wrapping run IDs awkwardly across lines, and the detail pane displaying `⚒ check ? untriaged / run detail unavailable · summary retained` even while row 0 is a waiting live run.

### 2.3 Eight Verified Production Bugs in Existing `ToolRunsPane` & `top_bar.py`

| # | Location | Verified Defect | User-Visible Impact |
|---|---|---|---|
| **1** | `src/sase/ace/tui/modals/tool_runs_pane_render.py:110-118` | `_selected_identity()` does `highlighted = option_list.highlighted; identity = getattr(highlighted, "id", None)`. In Textual, `OptionList.highlighted` is `int \| None`, not an `Option` (compare `procs_pane_selection.py:266`, which calls `option_list.get_option_at_index(option_list.highlighted)`). Unit tests in `tests/ace/tui/test_tool_runs_pane.py` monkeypatched `_selected_identity` and visual tests never pressed `j`. | `_selected_identity()` **always returns `None`**. Moving `j`/`k` never updates the detail pane; `a`, `s`, `v`, `y`, and `r` ignore the cursor row. |
| **2** | `src/sase/ace/tui/modals/tool_runs_pane_loading.py:92-120` | `_load_runs()` fetches `tool_run_briefs({"limit": 100})` and `tool_run_live_glance()`, sorts only `briefs`, discards the `glance` objects, and **never unions `glance.runs` into `briefs`**. Never includes bare monitors (`⚙`). | Any live/silent run older than the newest 100 settled runs vanishes from the panel while `tools:` still counts it; live stage/activity/join metadata is thrown away; bare monitors (`⚙`) are completely absent. |
| **3** | `src/sase/ace/tui/modals/tool_runs_pane_render.py:169-175` | Calls `render_tool_run_block(brief, detail_obj, level=STANDARD, width=width)` **without** `now_s`, `silent_after_s`, or `tail`. | Live runs never render `_live_outcome_line` (no elapsed, no `k/n`, no `typ`, no silent warning, no growing Gantt bar), and every run prints `no log recorded`. |
| **4** | `tool_runs_pane_render.py:179`, `tool_runs_pane_events.py:76`, `tool_runs_pane_loading.py:191` | Calls `tool_run_detail(run_id)` synchronously on the UI thread on highlight; `on_input_changed` calls `_load_runs()` (2 SQLite queries!) synchronously on **every keystroke**; `_select_run` sets `option_list.highlighted` without `ProgrammaticSelectionGuard`; `_on_poll_tick` has a dead `if not self._is_active_tab() and self._tab_active is False: pass`. | Violates `tui_perf.md` Rules 1, 7, 11, 12, and 14 — causes UI stalls during cursor movement and filter typing, plus echo loops on rebuild. |
| **5** | `src/sase/ace/tui/styles.tcss` | **Zero CSS rules** exist for `ToolRunsPane`, `#tools-panels`, `#tools-list-panel`, `#tools-detail-panel`, or `#tools-hints`. | Unstyled layout with dead whitespace, missing panel borders, and unstyled raw widgets. |
| **6** | `src/sase/ace/tui/tool_runs/top_bar.py:62-67` | `_run_is_silent()` checks `is_silent(last_activity, now_ts, silent_after_s)` without checking `run_waiting_ahead(run) is not None` (unlike `deck.py:211` and `tool_runs_pane_data.py:155`). Because `admit_before_spawn()` runs before `LoadSampler` starts (`executor_run.py:86`), waiting runs write no samples. | Every admission-queued run waiting ≥60 s is **falsely counted as a red silent run (`⚒⚠`)** in the top bar while `deck.py` / `order_runs` classify it as waiting (`⚒◷`). |
| **7** | `tool_runs_pane_data.py:255`, `tool_runs_pane_render.py:82,213` | Wire field mismatches masked by hand-crafted snapshot mocks (`test_ace_png_snapshots_tool_runs_admin.py`): `sase-core`'s `failures.rs:255` emits `newest_class` (not `class`/`bucket`), `first_seen_ts`/`last_seen_ts` are raw Unix ints, and `tool_run_summary`'s `last` is a `ToolRunWire` with `state` (not `bucket`). | In real production, Failures rows print `?` instead of `NEW`/`KNOWN` plus raw epoch integers (`1798840122`), and Catalog rows print `LAST ?` for every run. |
| **8** | `src/sase/ace/tui/modals/tool_runs_pane_shell.py:209` | `_title_text()` renders raw `self._scope_project` (directory key e.g. `gh_sase-org__sase`) instead of `PROJECT_NAME` (`sase`). | Violates `decisions:project-labels-never-keys`. |

---

## 3. Placement Analysis: Where Should This Live?

Bryan's note explicitly asks: *"Make sure there is not another panel where this functionality should be placed instead of creating a new one."* Evaluating all four architectural options:

| Option | Mental Model & Discoverability | Keypresses to Procs | Data Model Fit | Layout / Chrome Cost | Verdict |
|---|---|---|---|---|---|
| **A. Overhaul `Admin Center › 7 Tools` (`ToolRunsPane`)** | Already exists, already wired to `tools:` click, already has `tool_runs` keymap scope & palette commands. One canonical home for live runs, history, failures, and catalog. | **1 key** (`p` or `<enter>`) inside the same `ConfigCenterModal`; **1 key** (`#` or Procs `<enter>`) to bounce back. | **Exact fit.** Reads Rust `ToolRun` SQLite projections + merges live bare monitors from `ProcProjection`. | Uses standard Admin Center frame (consistent with `Procs`, `Logs`, `Machines`, `Updates`); reclaiming permanent `Input` + duplicated title gains 4 rows. | **Recommended** |
| **B. New standalone modal ("Tools Panel")** | Splits the user's mental model across *two* Tools surfaces (one live modal, one Admin Center tab). | 2+ transitions (must dismiss modal, push `ConfigCenterModal("procs")`, losing `#` alternate-tab toggle). | Duplicates `ToolRunsPane` loaders, detail rendering, and stop/log actions. | Saves ~3–4 rows of Admin Center tab strip at the cost of a redundant UI surface. | Reject |
| **C. Merge into `Admin Center › 4 Procs` (`ProcsPane`)** | Conflates two distinct SASE concepts (`glossary:tool-run` vs. `glossary:proc`). | 0 (same tab), but destroys separation between `bg:` and `tools:`. | **Structurally incompatible.** `ProcsPane` reads `~/.sase/procs/procs.jsonl` (`history_limit: 100`, explicitly rejected in `decisions:record-before-admit`). **Cannot represent inline ToolRuns** (`owner_kind=None`, no proc row!), stage waterfalls, ETA quantiles, failure groups, or tool catalog. | Overloads an already dense process log viewer. | Reject |
| **D. New 4th top-level TUI tab (`Agents \| Artifacts \| Services \| Tools`)** | Always visible in top bar, even when 0 tools are running. | Still requires opening `ConfigCenterModal("procs")` (modal transition). | Good fit, but Tools is an episodic operational inspector like `Procs`/`Logs`/`Updates`. | Permanently consumes top-bar horizontal cells, forcing `TopBarIndicators` into compact density earlier. | Reject |

**Decision:** **Option A (Overhaul `Admin Center › 7 Tools`)** is unambiguously the right architecture. Keeping `4 Procs` and `7 Tools` as cross-linked siblings inside `ConfigCenterModal` preserves SASE's domain boundary (`ToolRun` ledger vs. `Proc` store) while making the Tools↔Procs transition instantaneous and reversible in one keystroke.

---

## 4. Critique of the Original Plan & Proposed Requirement Adjustments

### General Critique: Is This a Good Idea?

**Yes — the user intent is spot-on.** When `tools: ⚒ 3  ⚒⚠ 3  ⚙ 1` lights up in the TUI header (as in `image-1.png`), Bryan is asking a live operational question: *"What heavy work is currently burning CPU/RAM on this host, who asked for it, why, how long until it finishes, and how do I inspect or stop its underlying process?"* Today, clicking that indicator dumps him into an unstyled, half-broken screen that answers almost none of those questions.

However, four assumptions in the initial brief collide with how SASE actually works under the hood and need deliberate adjustments so the implementation is honest, fast, and reliable rather than brittle:

### 7 Explicit Requirement Adjustments

1. **Adjust title/scope — Upgrade `Admin Center › 7 Tools` instead of creating a new panel:**
   - *Why:* `Admin Center › 7 Tools` already owns this domain and click target. Creating a second panel duplicates maintenance and breaks 1-key in-modal `Tools ↔ Procs` switching.
2. **Adjust header click semantics — Per-chip click targets + include bare monitors (`⚙`) + `LIVE` default filter:**
   - *Why:* Clicking `tools: ⚒ 3  ⚒⚠ 3  ⚙ 1` must reconcile **1-to-1** with every badge counted in the header.
   - *Change:* Clicking `⚒ N` opens `Tools › Runs` focused on live healthy runs; clicking `⚒⚠ M` opens focused on silent runs; clicking `⚙ K` opens focused on bare monitors; clicking `tools:` opens all live items (`LIVE` mode). Add a 1-key `L` toggle between `LIVE` (only active items counted by the header) and `ALL` (live + recent settled history). Also fix `top_bar.py` so waiting runs (`⚒◷`) are never misclassified as red silent runs (`⚒⚠`), and optionally surface an amber `⚒◷ W` chip (hidden at zero) when runs are queued for admission slots.
3. **Adjust Requirement 1 (Procs linking) — Explicitly handle inline (proc-less) and dual-proc runs:**
   - *Why:* Not every `ToolRun` has a `Proc` in `~/.sase/procs/procs.jsonl` (inline foreground runs have `owner_kind=None`), and escalated runs joined by a monitor have **two** procs (`owner_id` adopting proc + `join_id` monitor proc).
   - *Change:* Bind `p` (and `<enter>` on proc-backed rows) to jump in **1 keypress** to the primary owning proc on `4 Procs`, auto-widening `ProcsPane`'s filter and `all_sessions` scope if needed so the target is never hidden; expose `P` (plus a clickable badge) for the secondary join-monitor proc when present; for inline runs without a proc, show `inline (no proc)` and have `<enter>` / `a` jump straight to the owning agent on the `Agents` tab.
4. **Adjust Goal 2 (Agent attribution) — Explicitly support agentless runs:**
   - *Why:* Bryan asked *"I think there should always be an agent associated with one of these tool runs, right?"* **No** — human shell runs, manual `-H` handoffs, TUI `: tool run`, and Catalog `r` runs have `agent=None` (§5.2 matrix).
   - *Change:* Render crisp semantic origin badges (`@<agent>`, `tui :`, `manual`, `shell (pid N)`) rather than assuming an agent exists or printing raw hex IDs / `—`.
5. **Adjust Goal 3 (Reason capture) — Require `-r/--reason` for top-level agent runs, NOT humans or nested children:**
   - *Why:* Demanding `--reason` from humans in an interactive terminal or from nested child recipes would create friction and break automation.
   - *Change:* Make `-r/--reason` **required when `SASE_AGENT` is set and no enclosing `parent_run_id` or `owner_id` is active** (matching `sase memory read -r`, `sase repo open -r`, `sase bead read -r`, `sase skill use -r`), optional for humans, auto-inherited by nested runs and monitors, and auto-stamped for TUI manual launches. Upgrade agent-initiated `sase monitor start` to also require `-r/--reason` (retiring the noisy `"run command"` default for agents) and propagate `monitor_reason` into reserved `ToolRun.reason`.
6. **Adjust Goal 4 (Duration prediction) — Ship stage-aware empirical `p50–p90` bands instead of a single naive ETA:**
   - *Why:* Live `apollo` telemetry proves whole-run `typical_ms` has a **49.2×** spread on `sase` `check` (`p50=47m1s`, `p90=151m48s`) because early lint failures mix with 60–120 m test runs. A single `typical_ms - elapsed` number would routinely mislead the user.
   - *Change:* Compute **conditional remaining-from-stage-$k$ empirical quantiles (`p50–p90`)** in `sase-core` (with succeeded-cohort whole-run fallback for non-staged tools), strictly gated on `n >= 5`, showing honest bands (`~33m left · p50–p90: 21m–1h24m`) and explicit overrun states (`past typ`, `+12m over p90`), while **never** printing optimistic ETAs for silent, waiting, or low-sample runs, and clearly labeling bare-monitor limits as `timeout`, not ETA.
7. **Adjust Requirement 2 (Visual evidence) — Replace misleading mocked fixtures in `test_ace_png_snapshots_tool_runs_admin.py`:**
   - *Why:* The existing admin snapshot test (`test_ace_png_snapshots_tool_runs_admin.py`) bypassed real wire schemas (`"class": "NEW"`, `"last": {"bucket": ...}`, missing `definition.argv`), which hid Bugs #1, #3, and #7.
   - *Change:* Drive new visual goldens from real `ToolRun*` dataclasses (`ToolRunGlance`, `ToolRunBrief`, `ToolRunDetail`) and real `ObservedProc` rows, covering Live+Silent+Waiting+Monitor, Stage Waterfall+ETA, Narrow 80×24, and live `sase screenshot` verification.

---

## 5. Deep Dive Into All Four Goals

### 5.1 Goal 1: What Tool Is Running & Exact Command

**Ground truth in `sase-core`:**
- In `sase-core/crates/sase_core/src/tool_run/projection/shared.rs:77,114`, `lean_projection_sql()` **already queries `display_argv_json` from `runs` and deserializes `row.display_argv: Vec<String>`** for every glance and brief row — only to discard it after computing the 12-char `label`.
- Meanwhile, `private_argv_json` is strictly excluded from lean projections and detail wires (`blocks.py` never reads `private_argv`).

**Design:**
1. **Add `#[serde(default)] pub display_argv: Vec<String>`** to `ToolRunGlanceWire` and `ToolRunBriefWire` (additive, schema version remains `1`, lenient for older readers). Zero extra SQL columns or parses!
2. **List-row command visibility:**
   - For **staged catalog tools** (`check`, `check-full`), `$ just check` alone isn't as informative as the **active stage** — so line 1 shows `⚒ check  22/22` and line 2 shows `▶ test (scoped)` (with `$ just check` in the detail card's Command field).
   - For **ad-hoc runs** (`sase tool run -- ...`) and **catalog tools with extra args** (`sase tool run test -- tests/foo.py`), line 2 shows the exact command/args preview (`$ pytest tests/foo.py`).
   - For **bare monitors (`⚙`)**, `ObservedProc.command` (formatted via `command_display()`) appears directly on line 2 and in full in the detail pane (`$ gh run watch 123 --exit-status`).
3. **Detail-pane Command field:** Always renders full `shlex.join(display_argv)` (wrapped cleanly at panel width, with `c` to copy command and `y` to copy full 32-hex run ID).

### 5.2 Goal 2: Associated Agent — Answering Bryan's Question Directly

> *"What agent is associated with that tool run? If any? I _think_ there should always be an agent associated with one of these tool runs, right?"*

**Answer: No.** While most live `tools:` items on a busy SASE machine come from agents, **four valid launch paths produce real `ToolRun`s with `agent = None`** (and **two valid paths produce `ToolRun`s with no durable `Proc`**). The complete codebase-verified matrix:

| # | Launch Path | Counted in `tools:`? | `agent` Field | `owner_kind` / `owner_id` | Row in `4 Procs`? | `a` (Agent) | `p` (Proc) |
|---|---|---|---|---|---|---|---|
| **1** | **Agent inline-escalated** (default for Claude/Codex/Gemini with sync budget via `try_inline_escalation`, `inline_escalation.py`) | Yes (`⚒` / `⚒⚠`) | `SASE_AGENT_NAME` (+ `starter.agent`) | `proc` / `<proc_id>` (+ optional `join_kind="monitor"`, `join_id=<mon_id>`) | **Yes** (1 proc, or 2 if monitor-joined) | Jump to agent turn (or join monitor turn) | Jump to owner proc (`P` → join monitor proc) |
| **2** | **Agent monitor-owned** (`sase monitor start -p verify -- just check` via `tool_handoff.py`) | Yes (`⚒` / `⚒⚠`) | `starter_agent` (`<session>--mon`) | `monitor` / `<monitor_id>` | **Yes** (`proc_id == monitor_id`) | Jump to monitor turn on Agents tab | Jump to monitor proc |
| **3** | **Agent explicit detach** (`sase tool run -d check`, `detach.py`) | Yes (`⚒` / `⚒⚠`) | `starter.agent` | `proc` / `<proc_id>` | **Yes** | Jump to agent turn | Jump to owner proc |
| **4** | **Agent plain inline** (no sync ceiling, detach fail-open fallback, or nested child run, `executor_entry.py`) | Yes (`⚒` / `⚒⚠`) | `SASE_AGENT_NAME` | `None` / `None` (`launch_mode="foreground"`) | **No** (child of agent's shell; tracked by `wrapper_pid`/`child_pid`) | Jump to agent turn | Unavailable (`inline — no durable proc`) |
| **5** | **Human TUI Command Line** (`: tool run check` inside `ace` proc) | Yes (`⚒` / `⚒⚠`) | **`None`** | `proc` / `<ace_proc_id>` (`origin="ace"`) | **Yes** | Unavailable (`TUI command line`) | Jump to Command Line proc |
| **6** | **Human Catalog `r` / CLI `-H`** (`execute_handoff`, `handoff_launch.py`) | Yes (`⚒` / `⚒⚠`) | **`None`** | `proc` / `<proc_id>` (`origin="tool-run"`) | **Yes** | Unavailable (`manual hand-off`) | Jump to owner proc |
| **7** | **Human terminal shell** (foreground `sase tool run check`) | Yes (`⚒` / `⚒⚠`) | **`None`** | `None` / `None` (`launch_mode="foreground"`) | **No** (foreground terminal process) | Unavailable (`human shell`) | Unavailable (`foreground shell · pid N`) |
| **8** | **Bare Monitor** (`sase monitor start` running non-ToolRun command — `⚙ K` chip) | **Yes (`⚙`)** | Monitor member (`proc_name` / `Agent.monitor_id`) | Monitor proc (`ObservedProc.proc_id`) | **Yes** (always) | Jump to monitor turn on Agents tab | Jump to monitor proc |

**Presentation rules:**
- Present agent names through `AgentIdentitySnapshot.current()` + `present_agent_name()` (matching `ProcsPane`'s `_resolve_monitor_agent_names()`), alongside `bead` (`◆ sase-2bc`) and `workspace` (`ws 4`) when present.
- When `agent` is `None`, classify the origin honestly from `(owner_kind, owner_proc.origin, launch_mode)` into `tui :`, `manual (proc)`, or `shell (pid N)` — never render a bare hex ID or ambiguous `—`.
- **Unify bare monitors (`⚙`) into `Tools › Runs`:** Pull `lanes.monitor_rows` from `proc_projection_for(self.app)` (the exact same `proc_gear_lanes()` source feeding `ToolsIndicator`), enriched with `Agent.monitor_reason`, `Agent.monitor_start_status`, `Agent.monitor_next_action`, and `Agent.presented_agent_name` from `self.app._agents_with_children`. Now every single badge counted in `tools: ⚒ 3  ⚒⚠ 3  ⚙ 1` maps 1-to-1 to a visible row in `Tools › Runs`!

### 5.3 Goal 3: Why Did the Agent Make That Tool Call? (`--reason` End-to-End)

**Current gap:**
- Every audit/action CLI in SASE already uses `-r/--reason` (`sase memory read`, `sase repo open`, `sase bead read`, `sase skill use`, `sase gate`, `sase monitor start`).
- **`sase tool run` (`src/sase/main/parser_tool.py:216-308`) has NO `-r/--reason` flag**, and `sase-core`'s `runs` table (`connection.rs:34-90`) has **no `reason` column**.
- **`sase monitor start` (`parser_monitor.py:390-395`)** has `-r/--reason`, stored as `monitor_reason` in `agent_meta.json`, **but** (a) it is optional and defaults to the unhelpful literal `"run command"`, and (b) `maybe_reserve_monitor_tool_run()` (`src/sase/monitor/tool_handoff.py:92-120`) never forwards `reason` into `reserve_handoff_run()`.

**End-to-end architecture:**

1. **`sase-core` storage & wire (non-breaking additive):**
   - Add `("reason", "TEXT")` to `CHILD_OBSERVATION_COLUMNS` in `store/connection.rs` (additive `ALTER TABLE runs ADD COLUMN reason TEXT` on first write; read-only opens of older stores project `NULL` safely via `runs_column_set`).
   - Add optional `reason: Option<String>` to `ToolRunBeginRequestWire`, `ToolRunWire`, `ToolRunGlanceWire`, `ToolRunBriefWire`, and `ToolRunDetailResultWire` (`schema_version` stays `1`). Normalize in core: collapse internal whitespace to single spaces, trim, cap at 240 chars, treat empty as `None`.
2. **CLI & enforcement policy (`src/sase/main/parser_tool.py`, `src/sase/tool/executor_entry.py`):**
   - Add `-r / --reason TEXT` to `sase tool run`.
   - **Enforcement rule (strict where valuable, frictionless elsewhere):**
     - **Top-level agent call** (`SASE_AGENT` is set, no live `parent_run_id`, no live enclosing `monitor`/`proc`): **require a non-empty `-r/--reason`** (exit `2` with actionable hint: `sase tool run -r '<why>' check`, matching `sase bead read -r`). Reject trivial placeholders (`"run command"`, `"run"`).
     - **Nested child run** (`parent_run_id` present): automatically inherit parent run's `reason` if `-r` is omitted (or allow override).
     - **Monitor-started / upgraded ToolRun** (`sase monitor start -p verify -- just check`): pass `request.reason` through `maybe_reserve_monitor_tool_run(..., reason=...)` into `reserve_handoff_run()` (and also via `SASE_TOOL_RUN_REASON` env var for E1.5 fallback wrapping).
     - **Agent `sase monitor start`**: also require `-r/--reason` when `SASE_AGENT` is set (retiring the `"run command"` default for agent calls while keeping the default for non-agent scripts/humans if needed).
     - **TUI launches**: Admin Center Catalog `r` stamps `"manual catalog run"` (with optional inline reason input in the confirmation dialog, defaulting to `"manual catalog run"` so 1-key `r` → `Enter` stays fast!); TUI Command Line `: tool run` stamps `"TUI command line"` if omitted.
     - **Human terminal shell** (`SASE_AGENT` unset): `-r/--reason` stays optional; if omitted, stored as `NULL` and displayed cleanly as dim `manual run` (never faked).
3. **Agent instructions & guard updates** (via `/sase_memory_write` for memory notes):
   - Update `sase/memory/lint_and_test.md`, `sase-core/AGENTS.md`, `src/sase/macros/skills/sase_monitor/`, `tools/require_tool_run` (refusal hint: `sase tool run -r '<why>' <tool>`), and `src/sase/tool/routing.py` (refusal & escalation snippets).

### 5.4 Goal 4: Elapsed Time & Honest Remaining-Time Prediction

#### Empirical Evidence from `apollo` (Live 14-Day Corpus)

Running `sase tool stats -t check -d 14` on `apollo` (`gh_sase-org__sase`, 49 runs) exposes a **critical statistical trap** that naive ETA designs would fall into:

```text
TOOL   RUNS  OK  FAIL  CENS  P50     P90       KILLED  WASTE
check    49   3    41     5  47m 1s  151m 48s       0   9.6h
backtest whole run: 78% of 36 inside p10–p90 · median width 49.2× · target ≥80% and ≤3×: NOT MET
```

Why is the whole-run distribution **49.2× wide**? Looking at the per-stage table from the exact same corpus:

| Stage | Runs | OK | Fail | p50 | p90 | p90 / p50 |
|---|---:|---:|---:|---:|---:|---:|
| `epic-symbol freshness` | 49 | 45 | 4 | 1.9 s | 4.2 s | 2.2× |
| `lint (mypy)` | 43 | 42 | 1 | 2m 6s | 2m 52s | **1.36×** |
| `lint (symvision)` | 41 | 24 | **17** | 1m 58s | 2m 29s | **1.26×** |
| `SASE validation` | 26 | 24 | 2 | 1m 31s | 1m 56s | **1.27×** |
| `docs (build + links)` | 19 | 19 | 0 | 1m 12s | 1m 27s | **1.21×** |
| `test (scoped)` | 26 | 3 | 20 | **58m 11s** | **119m 29s** | **2.05×** |

**Key insight:** Whole-run `typical_duration_for()` (`query.rs:263`) pools `state IN ('succeeded', 'failed')`, mixing 2-second stage-1 failures, 10-minute `symvision` failures (17 of 41 runs!), and 70–130 minute full runs into a single skewed median (`38m51s` / `47m01s`). Once a live run clears `symvision` and enters `test (scoped)`, naive `typical_ms - elapsed` underestimates remaining time by **30–60 minutes** — and hits zero halfway through the run! Meanwhile, individual stages have tight **1.2×–2.1×** ratios.

#### Recommended Two-Tier Empirical ETA Model (Owned in `sase-core`)

To satisfy both `decisions:record-before-admit` (*advisory prediction from real corpus, never guessing*) and `decisions:rust-core-required` (*shared backend logic lives in `sase-core`*), add a pure Rust ETA projection (`ToolRunEtaWire`) computed inside `BatchContext` during `tool_run_live_glance` and `tool_run_detail`:

```rust
pub struct ToolRunEtaWire {
    pub basis: ToolRunEtaBasisWire,       // StageRemaining | WholeRunSucceeded | WholeRunSettled | Insufficient
    pub sample_count: u32,                // Cohort size n (before survival conditioning)
    pub survivor_count: u32,              // Historical runs still running past current elapsed
    pub remaining_p50_ms: Option<i64>,    // Median remaining time (None if overrunning p90 or insufficient)
    pub remaining_p90_ms: Option<i64>,    // 90th-percentile remaining time
    pub total_p50_ms: Option<i64>,        // Expected total wall time for progress bar denominator
    pub total_p90_ms: Option<i64>,
    pub stage_p50_ms: Option<i64>,        // Current stage median (for stage-bar tooltip/detail)
    pub stage_p90_ms: Option<i64>,
    pub overrun_p50: bool,                // True when elapsed > total_p50_ms
    pub overrun_p90: bool,                // True when elapsed > total_p90_ms
}
```

**Algorithm:**

1. **Tier 1 — Direct Conditional Remaining-from-Stage-$k$ (for staged tools with a `current_stage`):**
   - Query the newest ≤30 settled runs within 30 days matching `(project, tool_name, definition_digest, extra_args_digest)` that **completed stage $k$ AND reached the end of the recipe** (all reference stages completed, i.e., filtering out runs that aborted early before stage $k$ or mid-lint; fall back to runs that completed stage $k$ if fewer than 5 completed all stages).
   - For each historical run $r$ in that cohort, compute its true remaining wall time from stage $k$'s start:
     $$R_r(k) = \text{run\_end\_ms}_r - \text{stage\_start\_ms}_r(k)$$
   - Given current stage elapsed $e_k = \text{now\_ms} - \text{current\_stage.started\_ms}$, form the **survival-conditioned residual set**:
     $$S(k, e_k) = \{ R_r(k) - e_k \mid R_r(k) > e_k \}$$
   - **Why direct remaining-from-stage-$k$ beats summing per-stage medians:**
     - Automatically captures **cross-stage correlation** (e.g., busy host slows both `mypy` and `test (scoped)` together).
     - Eliminates **early-failure bias** completely once past early lint stages.
     - Automatically adapts during **overruns**: when a run has already been in `test (scoped)` for 55 m, conditioning on historical runs that survived >55 m naturally shifts the remaining estimate into the upper tail instead of falsely reporting `"0m left"`.
   - If `cohort.len() >= 5` and `survivors.len() >= 3`: report `remaining_p50_ms = p50(S)`, `remaining_p90_ms = p90(S)`.
   - If `cohort.len() >= 5` and `survivors.len() < 3` (run is in the extreme tail past historical p90): set `overrun_p90 = true`, `remaining_p50_ms = None`, and show `+Xm over p90` honestly!
   - Cache the cohort per `(project, tool_name, definition_digest, extra_args_digest)` inside `BatchContext`, so glancing 10 concurrent `check` runs runs **one** indexed SQL query.
2. **Tier 2 — Whole-Run Survival Quantiles (for non-staged tools or before stage 1 starts):**
   - Use the newest ≤30 settled runs within 30 days matching `(project, tool_name, definition_digest, extra_args_digest)`. Prefer `state = 'succeeded'` when `n_ok >= 5` (`WholeRunSucceeded`), else `state IN ('succeeded', 'failed')` (`WholeRunSettled`). Apply the same survival conditioning against run elapsed `now - running_ts`.
3. **Strict Honesty & Display Contract:**

| Live State | Sample Count | Progress Bar & Copy |
|---|---|---|
| Healthy (`⚒`), within p50 | `n >= 5` | `[████████░░░░░░░░] 43%  elapsed 25m14s · est. ~33m left (p50–p90: 21m–1h24m, n=26)` |
| Healthy (`⚒`), past p50, ≤p90 | `n >= 5` | `[███████████████░] 88%  elapsed 1h04m · past typ (p90 in ~55m, n=26)` (amber bar) |
| Healthy (`⚒`), past p90 | `n >= 5` | `[████████████████!]      elapsed 2h12m · +12m over p90 (n=26)` (coral bar) |
| Healthy (`⚒`), low samples / ad-hoc | `n < 5` | `elapsed 4m12s · est. — (n=1, need ≥5 runs)` (no fake bar!) |
| Waiting (`⚒◷`) | any | `queued 1m14s · 2 ahead for check (limit 2 · typ ~38m once started)` |
| Silent (`⚒⚠`) | any | `silent 4m12s · ran 18m04s · last activity 21:05` (**never** show optimistic ETA!) |
| Bare Monitor (`⚙`) | n/a | `[███████░░░░░░░░░]  elapsed 25m07s / 1h timeout` (explicitly labeled `timeout`, never `ETA`) |

4. **Backtesting tie-in:** Extend `sase tool stats` with a stage-conditioned remaining-time backtest alongside the existing whole-run backtest (`stats/report.rs:1013`), so Bryan can empirically verify whether conditional stage ETA beats the 49.2× whole-run baseline!

---

## 6. Requirement 1: 1-Keypress Bidirectional Tools ↔ Procs Linking

Both `4 Procs` (`ProcsPane`) and `7 Tools` (`ToolRunsPane`) live inside `ConfigCenterModal`, which **already** wires `_proc_focus_target` (`config_center_modal.py:296-312`) and `_tool_run_focus_target` (`config_center_modal.py:314-332`). Completing the bidirectional bridge takes minimal plumbing and yields **1-keypress** jumps in both directions:

```text
  Top Bar Click                 Admin Center › 7 Tools               Admin Center › 4 Procs
  ─────────────                 ──────────────────────               ──────────────────────
  tools: ⚒ 3  ──click──▶        Runs (LIVE · healthy)   ── p / ⏎ ──▶ Focus exact owner proc
  tools: ⚒⚠ 3 ──click──▶        Runs (LIVE · silent)    ◀── ⏎ / # ── (auto-clears filter/scope)
  tools: ⚙ 1  ──click──▶        Runs (LIVE · monitors)  ── a ──────▶ Agents tab (reveal node)
```

### Exact Keypress Budgets & Edge Cases

- **From anywhere in TUI → Procs for a running tool:** **1 click** on `tools:` chip + **1 keypress** (`p` or `<enter>`) = **2 actions total** (or **0 clicks** via `#` → `7` → `p`).
- **From `7 Tools` → `4 Procs`:** **1 keypress** (`p`, or `<enter>` on any proc-backed run or bare monitor). Sets `screen._proc_focus_target = target_proc_id` and calls `screen.switch_to_tab("procs")`.
- **From `4 Procs` → back to exact run in `7 Tools`:** **1 keypress** (`<enter>` on a `tool-run` proc already jumps to `7 Tools` focused on `run_id` via `ProcsPaneAgentJumpMixin.action_open_tool_run()`, AND `#` toggles back to the previous Admin Center tab via `AdminCenterTabHistory`!).
- **Quick-jump to any row:** Add `PaneEntryJumpMixin` (`'` hints) to `ToolRunsPane` (identical to `ProcsPane`), so jumping from row 1 to row 7's proc is `'g` → `p` instead of hammering `jjjjjj`.
- **Edge Case 1 — Hidden by `ProcsPane` session scope or filter:** Today `ProcsPane.focus_proc_target()` (`procs_pane.py:166-191`) clears the filter if it hides the target, **but only searches `scoped_rows(all_sessions=self._all_sessions)`**. If the tool-run proc belongs to another TUI session while `ProcsPane` is on `this session`, `focus_proc_target()` silently returns `False`! **Fix:** if not found in current session scope, check `scoped_rows(all_sessions=True)`, flip `self._all_sessions = True` with a concise toast (`"Switched Procs to all sessions to show tool:check"`), and trigger `_request_store_reload(force=True)` if not yet in durable cache.
- **Edge Case 2 — Dual-proc escalated runs:** An inline-escalated run that was later joined by `sase monitor start -J` has **both** `owner_id` (the `tool-run` adopting proc that owns the live process & stdout) and `join_id` (the `sase tool _join` monitor proc).
  - `p` / `<enter>` jumps to **`owner_id`** (the primary execution proc with live command output).
  - `P` (shift+p) — and a clickable `[monitor <id> ↗]` badge in the detail pane — jumps directly to **`join_id`**!
- **Edge Case 3 — Inline runs (`owner_kind=None`):** No row exists in `procs.jsonl`.
  - Footer conditionally omits `p: proc` (per `ace.md` footer rules) and shows `⏎/a: agent` instead.
  - Pressing `p` manually shows an informative toast: `"Inline run has no durable proc — press a to view agent"`.
- **Edge Case 4 — Bare monitors (`⚙`):** Always backed by an `ObservedProc` (`proc_id`). `p` / `<enter>` jumps straight to that monitor proc in `4 Procs`; `a` closes Admin Center and reveals the `<session>--mon` turn on the `Agents` tab (reusing `ProcsPaneAgentJumpMixin._jump_to_monitor_agent`).

---

## 7. UX & Visual Design Specification (With TUI Mockups)

### 7.1 Top-Bar Per-Chip Click Routing

Upgrade `ToolsIndicator` (`src/sase/ace/tui/widgets/tools_indicator.py`) to stamp click metadata (or cell ranges, mirroring `PanelTabStrip._tab_id_at`) onto each rendered chip without changing `TopBarIndicators` layout/density math:

- `tools:` label → `action_open_live_tool_runs(focus="all_live")`
- `⚒ N` (cyan) → `action_open_live_tool_runs(focus="running")` (cursor on first healthy live run)
- `⚒◷ W` (amber, **new, hidden at 0**) → `action_open_live_tool_runs(focus="waiting")` (cursor on first queued run)
- `⚒⚠ M` (red) → `action_open_live_tool_runs(focus="silent")` (cursor on first silent run, pre-filtered or jumped directly to Silent section)
- `⚙ K` (orange) → `action_open_live_tool_runs(focus="monitors")` (cursor on first bare monitor row)

### 7.2 Mockup 1 — Overhauled `Admin Center › 7 Tools` (120×40, Live Mode)

Triggered by clicking `tools: ⚒ 3  ⚒⚠ 3  ⚙ 1` in `image-1.png`. Notice the zero-wasted-chrome header with mirrored clickable status chips, collapsible filter bar (hidden when empty), bordered `42% / 58%` panels matching `ProcsPane`, section-grouped 2-line rows, live ETA progress bar with honest `p50–p90` band, full Command/Reason/Agent/Proc grid, smart stage waterfall, and live log tail:

```text
╭──────────────────────────────────────────── SASE Admin Center ────────────────────────────────────────────╮
│   1 Config │ 2 Logs │ 3 Machines │ 4 Procs │ 5 Projects │ 6 Statistics │  7 Tools  │ 8 Updates           │
│                       › Inspect live tool runs, failure signatures, and the tool catalog.                 │
├───────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ ⚒ Tools · all projects · LIVE   [ ⚒ 3 ] [ ⚒⚠ 3 ] [ ⚙ 1 ]   [7 live · 93 recent]         Runs│Failures│Cat │
│                                                                                                           │
│ ╭─ Runs · 7 live (L: show all) ────────────────╮ ╭─ Detail — ⚒ check · sase-2bc ────────────────────────╮ │
│ │ ── ⚠ Silent (3) ──────────────────────────── │ │ ⚒ check  ▶ running · test (scoped) [22/22]           │ │
│ │ ⚒⚠ check   silent 4m               ran 18m   │ │ █████████░░░░░░░░░░░ 43%  elapsed 25m14s             │ │
│ │    sase-2b7 · lint (symvision) · ⚙proc       │ │ est. ~33m left (p50–p90: 21m–1h24m · n=26)           │ │
│ │ ⚒⚠ check   silent 2m               ran 41m   │ │ ──────────────────────────────────────────────────── │ │
│ │    sase-2ax · test (scoped) · ⚙proc          │ │ Command  $ just check                                │ │
│ │ ⚒⚠ test    silent 1m               ran 12m   │ │ Reason   Verify auth refactor before prepared        │ │
│ │    manual : · pytest -k auth · ⚙proc         │ │          host completion                             │ │
│ │ ── ▶ Running (3) ─────────────────────────── │ │ Agent    sase-2bc  +sase · ws 4 · ◆ sase-2bc  [a ↗]  │ │
│ │▌⚒ check    22/22         25m / ~33m left    ▌│ │ Proc     proc 9a4f1c20 (tool-run, running)    [p ↗]  │ │
│ │▌   sase-2bc · "Verify auth refactor…" ⚙proc ▌│ │          ↳ joined by mon sase-2bc--mon        [P ↗]  │ │
│ │ ⚒ check    9/22           2m / ~64m left     │ │ Run      c1000000 · started 20:41:12 · escalated     │ │
│ │    dev-68.1 · lint (mypy) · ⚙proc            │ │ ──────────────────────────────────────────────────── │ │
│ │ ⚒ test     running        4m / est. — (n=1)  │ │ Stages (21 passed · 9m42s — press l for all 22)      │ │
│ │    sase-2b9 · pytest tests/tui · inline      │ │   ✓ SASE validation            1m31s  ██             │ │
│ │ ── ⚙ Monitors (1) ────────────────────────── │ │   ✓ committed plans             18.7s  ▏              │ │
│ │ ⚙ TESTING  bob-cli         25m / 1h max      │ │   ✓ docs (build + links)       1m12s  █▌             │ │
│ │    bob-cli-1c0--mon · "Run bob-cli…" · ⚙mon  │ │   ▶ test (scoped)             15m32s  █████████…     │ │
│ │                                              │ │     stage p50 58m · p90 1h59m                        │ │
│ │                                              │ │ ──────────────────────────────────────────────────── │ │
│ │                                              │ │ Live output · 142 KB · v full pager                  │ │
│ │                                              │ │   tests/ace/tui/test_tool_runs_pane.py .....         │ │
│ │                                              │ │   tests/ace/tui/test_procs_pane.py ........          │ │
│ │                                              │ │   tests/ace/tui/test_config_center.py .....          │ │
│ ╰──────────────────────────────────────────────╯ ╰──────────────────────────────────────────────────────╯ │
│  j/k: move  p/⏎: proc  P: monitor  a: agent  s: stop  v: log  l: detail  L: all  /: filter  ': jump  Esc  │
│                                           [ # ] ↔ 4 Procs                                                 │
╰───────────────────────────────────────────────────────────────────────────────────────────────────────────╯
```

**Why this layout "wows" while staying blazing fast:**
- **Zero wasted space:** Collapsing the filter bar at rest (opening on `/` like `ProcsFilterBar`) and merging the redundant `Runs | Failures | Catalog` title gives **+4 vertical rows** to the list and detail panels.
- **Urgency-first hierarchy:** Silent runs (`⚒⚠`, red) pin to the top, followed by Waiting (`⚒◷`, amber), Healthy Running (`⚒`, cyan), and Bare Monitors (`⚙`, orange) — then Settled runs when `L` (All) is toggled on.
- **Every goal answered in <1 second without scrolling:** Hero progress bar (Goal 4) + Command (Goal 1) + Reason (Goal 3) + Agent & Bead (Goal 2) + clickable `[p ↗]` / `[P ↗]` Proc links (Req 1) sit cleanly above the fold, followed by the collapsed-passed Gantt waterfall and live log tail!
- **Zero focus-juggling:** `Ctrl+D`/`Ctrl+U`/`g`/`G` scroll the right detail pane while the cursor remains on the left list (identical to `ProcsPane`).

### 7.3 Mockup 2 — Silent Run Detail (`⚒⚠ 3` Click Target)

When Bryan clicks the red `⚒⚠ 3` chip, the cursor lands directly on the first silent run so he immediately sees *why* it is flagged and what to do (remembering the invariant that the TUI never reconciles or settles runs):

```text
╭─ Detail — ⚒⚠ check · sase-2b7 ────────────────────────────────────────────╮
│ ⚒⚠ check  silent 4m12s · last activity 21:05:18 · lint (symvision) [17/22]│
│ ⚠  No heartbeat for 4m12s (threshold 60s) · ran 18m04s before silence     │
│    The TUI never settles runs. Press s to stop, or run `sase tool runs`.  │
│ ───────────────────────────────────────────────────────────────────────── │
│ Command  $ just check                                                     │
│ Reason   Verify symvision fixes for epic sase-2b7.1                       │
│ Agent    sase-2b7  +sase · ws 11 · ◆ sase-2b7.1                    [a ↗]  │
│ Proc     proc 3e81a04c (tool-run, running · pid 91204)             [p ↗]  │
│ Run      8b14e92a · started 20:47:14 · detached                           │
│ ───────────────────────────────────────────────────────────────────────── │
│ Stages (16 passed · 7m12s — press l for all 22)                           │
│   ✓ lint (patch/stitch)           19.9s  █                                │
│   ▶ lint (symvision)             10m52s  ████████████████…  (p90 2m29s!)  │
│   · lint (docs contract)        typ 3.8s                                  │
│   · SASE validation            typ 1m31s                                  │
│   · test (scoped)              typ 58m11s                                 │
│ ───────────────────────────────────────────────────────────────────────── │
│ Last output · 38 KB · v full pager                                        │
│   [symvision] scanning 412 modules...                                     │
╰───────────────────────────────────────────────────────────────────────────╯
```

Notice the high-value signal: `lint (symvision)` has been stuck for `10m52s` vs its historical `p90 2m29s!` — instantly revealing a hung stage rather than a slow test run!

### 7.4 Mockup 3 — Bare Monitor Detail (`⚙ 1` Click Target)

When Bryan clicks the orange `⚙ 1` chip, the cursor lands directly on the bare monitor row:

```text
╭─ Detail — ⚙ TESTING · bob-cli-1c0--mon ───────────────────────────────────╮
│ ⚙ TESTING  bob-cli-1c0--mon · bare monitor (not a catalog ToolRun)        │
│ ████████░░░░░░░░░░░░  elapsed 25m07s / 1h timeout  (timeout, not ETA)     │
│ ───────────────────────────────────────────────────────────────────────── │
│ Command  $ pytest tests/integration/test_sync.py -x                       │
│ Reason   Run bob-cli integration suite against staging vault              │
│ Agent    bob-cli-1c0--mon  +bob-cli · ws 4 · ◆ bob-cli-1c0         [a ↗]  │
│ Proc     monitor 7d2c90e1 (running · pid 63411)                    [p ↗]  │
│ Followup "Fix any integration failures, then submit /sase_final" (@small) │
│ ───────────────────────────────────────────────────────────────────────── │
│ Live output · 19 KB · v full pager                                        │
│   tests/integration/test_sync.py::test_incremental_pull PASSED            │
│   tests/integration/test_sync.py::test_attachment_mirror ...              │
╰───────────────────────────────────────────────────────────────────────────╯
```

### 7.5 Mockup 4 — Narrow Terminal Fallback (80×24)

Below 90 columns (matching `WATERFALL_NARROW_WIDTH = 70` in `waterfall.py`), the split shifts to `38% / 62%` (or hides Gantt bars in detail), list rows tighten to compact labels, and `_fit_hints()` protects `p/⏎: proc`, `a: agent`, `s: stop`, `/: filter`, and `': jump`:

```text
│ ⚒ Tools · all · LIVE  [⚒ 3][⚒⚠ 3][⚙ 1]            Runs│Failures│Catalog │
│ ╭─ Runs · 7 live ────────────╮ ╭─ Detail — ⚒ check · sase-2bc ─────────╮ │
│ │ ── ⚠ Silent (3) ────────── │ │ ⚒ check ▶ test (scoped) 22/22         │ │
│ │ ⚒⚠ check  sil 4m    18m    │ │ █████░░░░░ 43% · 25m / ~33m left      │ │
│ │    sase-2b7 · ⚙proc        │ │ $ just check                          │ │
│ │ ── ▶ Running (3) ───────── │ │ Why: Verify auth refactor before…     │ │
│ │▌⚒ check  22/22  25m/~33m  ▌│ │ Agent: sase-2bc (+sase ws4)    [a ↗]  │ │
│ │▌   sase-2bc · ⚙proc       ▌│ │ Proc:  9a4f1c20 (tool-run)     [p ↗]  │ │
│ │ ── ⚙ Monitors (1) ──────── │ │   ✓ 21 passed · 9m42s (l: all)        │ │
│ │ ⚙ TEST bob-cli   25m/1h    │ │   ▶ test (scoped)   15m32s            │ │
│ ╰────────────────────────────╯ ╰───────────────────────────────────────╯ │
│  j/k: move  p/⏎: proc  a: agent  s: stop  /: filter  ': jump  ... +5     │
```

### 7.6 Color Tokens & Visual Language Alignment

Every token reuses SASE's existing palette (`src/sase/tool/view_vocabulary.py`, `src/sase/ace/tui/proc_gear_chips.py`, `src/sase/ace/tui/styles.tcss`):

| Semantic Element | Glyph / Token | Color / Style |
|---|---|---|
| Healthy live ToolRun / active focus border | `⚒` / `▶` | `bold #87D7FF` (`TOOL_RUN_ACCENT`) |
| Admission-waiting ToolRun | `⚒◷` | `bold #FFAF5F` (`WARNING_COLOR`) |
| Silent / stuck ToolRun / `NEW` failure | `⚒⚠` / `✗` | `bold #FF5F5F` (`FAILURE_COLOR`) |
| Bare monitor (non-ToolRun) | `⚙` | `bold #FFAF5F` (`MONITOR_GLYPH_COLOR`) |
| Passed stage / `pass` verdict | `✓` | `#5FD75F` (`SUCCESS_COLOR`, dim for rolled-up stages) |
| `KNOWN` only verdict | `≈` | `#87AF87` (`KNOWN_ONLY_COLOR`) |
| Overrunning p50 / p90 bar | `█` / `!` | `#FFAF5F` (past p50), `#FF5F5F` (past p90) |
| Linked proc pill (`⚙proc`, `[p ↗]`) | `⚙` | `#5F87FF` (`PROC_GEAR_HUE`, matching `4 Procs`) |
| Section divider headers & metadata keys | `── … ──` | `dim` (`$text-muted`) |

### 7.7 Keymap Reference (`ToolRunsPaneKeymaps` + `default_config.yml` + `?` Help Modal)

Remember `AGENTS.md` (`gotchas`) and `ace.md`: update `src/sase/default_config.yml`, `ToolRunsPaneKeymaps`, and the `?` help modal whenever adding bindings!

| Key | Action | Scope / Availability |
|---|---|---|
| `j` / `k` / `↑` / `↓` | Move list selection (skips non-selectable section headers) | Always |
| `p` | **Jump to owning Proc in `4 Procs`** (1 keypress, in-modal) | Conditional: proc-backed runs & bare monitors |
| `P` | Jump to joining monitor Proc in `4 Procs` | Conditional: escalated runs with `join_id` |
| `<enter>` | Smart primary jump: **Proc** if proc-backed, else **Agent** if inline | Conditional on Runs/Failures; Catalog → confirm run |
| `a` | Jump to owning Agent/Monitor turn on `Agents` tab | Conditional: agent-attributed runs & monitors |
| `s` | Confirm & stop live ToolRun or bare monitor (durable proc) | Conditional: live runs & live monitors |
| `v` | Open full retained/live output log in Pager | Conditional: runs & monitors |
| `l` | Cycle detail disclosure (`COMPACT` / `STANDARD` / `FULL`) | Runs view |
| `L` | Toggle **`LIVE ONLY` vs `ALL RUNS`** (live + recent settled) | Runs view |
| `'` | Quick-jump letter hints (`PaneEntryJumpMixin`) | All views |
| `/` | Open collapsible `ToolsFilterBar` (`tool:` `state:` `agent:` `project:` `verdict:` `owner:` + text) | Runs / Failures |
| `A` | Toggle `+current project` vs `all projects` | All views |
| `[` / `]` | Cycle `Runs` / `Failures` / `Catalog` sub-views | Always |
| `Ctrl+D` / `Ctrl+U` / `g` / `G` | Scroll detail pane without leaving list focus | Always |
| `y` / `c` | Copy full run ID / copy `$ command` | Runs / Catalog |
| `r` | Confirm & hand off selected catalog tool | Catalog view |
| `R` | Force reload | Always |
| `#` / `Esc` | Alternate Admin Center tab (bounces back from `4 Procs`) / Close | Always |

---

## 8. Performance & Reliability Architecture (`tui_perf.md` Compliance)

Every bug fixed in §2.3 must stay fixed under strict `tui_perf.md` invariants (target **p95 < 16 ms** on `j`/`k`):

1. **Two-phase instant + debounced detail painting (Rules 1, 7):**
   - On highlight change (`on_option_list_option_highlighted`): **0 ms I/O**. Immediately paint the Hero banner, live elapsed/ETA bar, `$ display_argv`, `Reason`, `Agent`, and `Proc` links **purely from the in-memory row (`ToolRunGlance` / `ToolRunBrief` / `ObservedProc`)**.
   - Schedule a **150 ms debounced off-thread worker** (`DetailPanelDebouncer`) to fetch `tool_run_detail(run_id)` (stage waterfall + triage items) and `tool_run_log_tail(...)` (last 15 lines) in one thread call.
   - Cache results in an LRU keyed by `(run_id, store_token, log_mtime_ns, log_size)`.
   - Re-verify `self._selected_identity() == run_id` after `await` before painting (Rule 4).
2. **In-memory keystroke filtering (Rule 11):**
   - Keep `self._unfiltered_live`, `self._unfiltered_briefs`, and `self._unfiltered_monitors` in memory. Typing in `ToolsFilterBar` filters pure Python lists in <1 ms — **zero SQLite calls per keystroke**.
3. **Zero-I/O 1-second live clock tick + stat-only 2-second drift probe (Rules 2, 8, 10, 14):**
   - Synchronous thin timer callback (`spawn_pump_free_task` for any async reload, never `async def` slow callbacks on `set_interval`).
   - **1 s clock tick** (active *only* while `self._tab_active` and `has_live_items`): repaints elapsed, ETA countdown, progress bar, and silent age purely from cached data + `time.time()` — **zero disk opens**.
   - **2 s drift tick** (paused completely when `not self._tab_active`): checks `store_token()` (2 `stat()` calls on `runs.sqlite` and `runs.sqlite-wal`) plus `app._proc_generation`; reloads off-thread **only when changed**.
4. **Union guarantee (header–panel consistency):**
   - `_load_runs` fetches both `tool_run_live_glance()` (unsettled runs, up to 200) and `tool_run_briefs({"limit": 100})`, **unions** all live glance runs so no live/silent run is ever dropped by newer settled runs, preserves the full `ToolRunGlance` object alongside each live row (preserving `current_stage`, `stages_done`, `stages_expected`, `last_activity_ts`, `eta`, `join_kind`, `join_id`, `display_argv`, `reason`), and merges live bare monitors from `proc_gear_lanes(proc_projection_for(app))`.
5. **Programmatic highlight guard (Rule 12):**
   - Subclass `OptionList` as `ToolsOptionList` (mirroring `TaskList` in `procs_pane_selection.py` + `ProgrammaticSelectionGuard`) so periodic live rebuilds never emit highlight echoes or jump the cursor.
6. **Failures & Catalog bug fixes in the same sweep:**
   - Fix `format_failure_row()` to read `newest_class` (falling back to `class`/`bucket`), render `first_seen_ts`/`last_seen_ts` via `format_local()`, style severity tags (`NEW` red, `KNOWN` `#87AF87`, `UNKNOWN` amber, `FLAKY` dim), and fix `_catalog_row()` to read `last["state"]` + `duration_class` + `p50` + `$ argv`.
   - Resolve `self._scope_project` display label via `PROJECT_NAME` (`decisions:project-labels-never-keys`).

---

## 9. Recommended Phased Implementation Roadmap

### Phase 1 — `sase-core` Backend Extensions (`sase-core` repo + `sase-core-revision.txt` ratchet)
- Add nullable `reason TEXT` column (`CHILD_OBSERVATION_COLUMNS`) and wire field on `ToolRunBeginRequestWire`, `ToolRunWire`, `ToolRunGlanceWire`, `ToolRunBriefWire`, `ToolRunDetailResultWire`.
- Expose existing `LeanRunRow.display_argv` on `ToolRunGlanceWire` and `ToolRunBriefWire`.
- Implement `ToolRunEtaWire` and conditional remaining-from-stage-$k$ / whole-run survival quantiles in `crates/sase_core/src/tool_run/projection/` with cohort caching in `BatchContext`, unit tests (early-failure bias, survival conditioning, low-sample `Insufficient`, overrun flags), and PyO3 bindings in `crates/sase_core_py/src/tool_run/`.
- Add stage-conditioned ETA backtest to `sase tool stats`.
- Ratchet `sase-core-revision.txt` in `sase` and update `src/sase/core/tool_run_views.py`.

### Phase 2 — `--reason` Capture, Monitor Forwarding & Agent Instructions (`sase` repo)
- Add `-r / --reason` to `sase tool run` (`parser_tool.py`, `executor_models.py`, `executor_entry.py`, `executor_recording.py`, `handoff.py`, `detach.py`, `inline_escalation.py`).
- Enforce non-empty `-r/--reason` for top-level agent invocations (`SASE_AGENT` set, no enclosing live parent/owner); auto-inherit for nested runs; keep optional for humans.
- Propagate `monitor_reason` into `maybe_reserve_monitor_tool_run()` and `SASE_TOOL_RUN_REASON`; require `-r/--reason` for agent-initiated `sase monitor start` (retiring `"run command"` default for agents).
- Update `sase/memory/lint_and_test.md`, `sase-core/AGENTS.md`, `src/sase/macros/skills/sase_monitor/`, `tools/require_tool_run`, and `src/sase/tool/routing.py`.

### Phase 3 — Top-Bar Per-Chip Clicks & `Admin Center › 7 Tools` Overhaul (`sase` repo)
- Fix `top_bar.py` `_run_is_silent()` waiting-run bug; optionally add amber `⚒◷ W` chip (hidden at 0); implement per-chip click hit-testing in `ToolsIndicator` routing to `action_open_live_tool_runs(focus=...)`.
- Fix all 8 bugs in `ToolRunsPane` (`_selected_identity`, live/brief union + bare monitor integration, `now_s`/`tail`/`silent_after_s`, async debounced detail+tail loading, `ProgrammaticSelectionGuard`, poll tick pause, `Failures`/`Catalog` wire fixes, `PROJECT_NAME` label).
- Add full `ToolRunsPane` CSS to `src/sase/ace/tui/styles.tcss` (harmonized with `ProcsPane`), `ToolsFilterBar` (collapsible `FilterBar` subclass), `PaneEntryJumpMixin` (`'`), rich 2-line rows with section dividers, Hero ETA progress bar, Command/Reason/Agent/Proc detail grid, and clickable `[p ↗]` / `[P ↗]` / `[a ↗]` links.
- Wire 1-keypress `p` / `P` / `<enter>` Tools→Procs jump and enhance `ProcsPane.focus_proc_target()` to auto-widen `all_sessions` if the target proc lives outside `this session`.
- Update `ToolRunsPaneKeymaps`, `src/sase/default_config.yml`, and the `?` help modal.

### Phase 4 — Verification, Real-Wire Visual Goldens & Live Screenshots
- Replace stale mocked dict shapes in `tests/ace/tui/visual/test_ace_png_snapshots_tool_runs_admin.py` with real `ToolRun*` / `ObservedProc` fixtures.
- Add visual PNG snapshots for: Live+Silent+Waiting+Monitor (`120x40`), Silent Detail (`120x40`), Bare Monitor Detail (`120x40`), Narrow (`80x24`), Failures (`120x40`), and Catalog (`120x40`).
- Add interaction tests covering real `OptionList` `j`/`k` selection, `p` → `4 Procs` focus + `#` bounce-back, per-chip `ToolsIndicator` clicks, and `SASE_TUI_PERF=1` verification (`j`/`k` p95 < 16 ms, idle tick 0 reloads).
- Capture a live `sase screenshot` PNG demonstrating the final panel on real running tools for delivery evidence (Requirement 2).

---

## 10. Governing Decisions & Key Source References

- **Governing decisions consulted:**
  - `decisions:record-before-admit` — ToolRun ledger owns its own machine-local SQLite store (never reused from `procs.jsonl` with `history_limit: 100`); duration prediction stays advisory and corpus-driven.
  - `decisions:rust-core-required` — All shared schema, projection, and ETA quantile logic lives in `sase-core` with no Python fallback.
  - `decisions:project-labels-never-keys` — Display `PROJECT_NAME` (`+sase`), never raw directory keys (`gh_sase-org__sase`).
  - `decisions:explicit-handoff-fails-closed` — Hand-off reservations remain fail-closed; foreground recording stays fail-open.
  - `decisions:guarded-recipes` — Agent invocations of guarded recipes route through `sase tool run` (`tools/require_tool_run`), providing a natural nudge for `-r/--reason`.
  - `decisions:triage-annotates-does-not-change-exit-codes` — Triage verdicts (`NEW`/`KNOWN`/`FLAKY`/`UNKNOWN`) remain read-only annotations.
  - `decisions:corpus-before-mechanism` — Empirical ETA is strictly gated on measured sample counts (`n >= 5`) and backtested via `sase tool stats`.
- **Key files inspected:**
  - TUI header & procs lanes: `src/sase/ace/tui/widgets/tools_indicator.py`, `src/sase/ace/tui/tool_runs/top_bar.py`, `src/sase/ace/tui/_proc_observer_models.py`, `src/sase/ace/tui/actions/_proc_action_observer.py`, `src/sase/ace/tui/actions/_base_admin.py`
  - Existing Admin Center Tools & Procs panes: `src/sase/ace/tui/modals/tool_runs_pane*.py`, `src/sase/ace/tui/modals/procs_pane*.py`, `src/sase/ace/tui/modals/config_center_modal.py`, `src/sase/ace/tui/styles.tcss`
  - ToolRun rendering & reveal: `src/sase/ace/tui/tool_runs/blocks.py`, `src/sase/ace/tui/tool_runs/deck.py`, `src/sase/ace/tui/tool_runs/waterfall.py`, `src/sase/ace/tui/tool_runs/reveal.py`, `src/sase/tool/view_vocabulary.py`
  - Tool CLI, execution, & monitors: `src/sase/main/parser_tool.py`, `src/sase/main/parser_monitor.py`, `src/sase/tool/executor_entry.py`, `src/sase/tool/inline_escalation.py`, `src/sase/tool/detach.py`, `src/sase/tool/handoff.py`, `src/sase/tool/handoff_launch.py`, `src/sase/tool/ownership.py`, `src/sase/tool/routing.py`, `src/sase/monitor/tool_handoff.py`, `src/sase/monitor/member.py`, `tools/require_tool_run`
  - Rust core (`sase-core`): `crates/sase_core/src/tool_run/wire.rs`, `crates/sase_core/src/tool_run/projection/{wire,glance,briefs,detail,shared}.rs`, `crates/sase_core/src/tool_run/store/{connection,query,failures}.rs`, `crates/sase_core/src/tool_run/stats/report.rs`, `crates/sase_core/src/tool_run/duration.rs`
  - Visual baselines: `tests/ace/tui/visual/snapshots/png/{tool_runs_admin_runs,tool_runs_admin_failures,tool_runs_admin_catalog,config_center_procs_tab,tool_runs_procs_marker,tool_runs_card_live}_120x40.png` and `tests/ace/tui/visual/test_ace_png_snapshots_tool_runs_admin.py`
