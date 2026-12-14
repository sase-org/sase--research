# Research Report: Fixing `sase tool` Typical Runtime Visibility in the Expanded Deck Header (`^fix-sase-tool-typ-runtime`)

## 1. Executive Summary

The bug reported in `^fix-sase-tool-typ-runtime` ("Fix `sase tool` typical runtime, which only seems to show when the deck header is collapsed!") is a pure Python TUI presentation defect in `src/sase/ace/tui/tool_runs/header_chip.py`. **No Rust (`sase-core`) or SQLite schema changes are needed**: `sase-core` already computes `typical_ms` identically for both `ToolRunGlanceWire` and `ToolRunBriefWire` (`crates/sase_core/src/tool_run/projection/shared.rs:953,997`), and Python already deserializes `typical_ms` onto both `ToolRunGlance` and `ToolRunBrief` (`src/sase/core/tool_run_views.py:172,245`).

When the user toggles the sticky deck header (`d` → `toggle_agent_header`), the collapsed view renders `header_chip_for_node()` → `header_chip_text()` (`src/sase/tool/view_vocabulary.py:232-345`), which includes the active stage, stage progress, elapsed time, and typical runtime (`⚒ check · test (scoped) 21/21 · 10m36s / typ 21m00s`). The expanded view instead renders `tool_runs_field_entries()` (`src/sase/ace/tui/tool_runs/header_chip.py:352-492`), a separate hand-rolled formatter that **reads `typical_ms` solely to switch the line color to amber when elapsed exceeds typical (lines 413-419)** while discarding `typical_ms`, elapsed time, and the current stage description from the displayed text (`Tool runs: check 21/21 6cbe7e43 → proc cwp3j0h4pty4`).

Auditing the full ToolRun UI surface exposed **four sibling parity bugs** in the same module plus **one bonus bug** in the Admin Center Tools pane:

1. **Expanded header loses stage and elapsed time along with `typ`:** Showing `typ 21m00s` without `10m36s` makes no sense; expanded live entries need `stage`, `k/n`, and `elapsed / typ` together.
2. **Admission-queue `waiting` runs are misclassified as red `⚠ silent` in the expanded header:** Commit `a144e9eadd` added `run_waiting_ahead()` checks to `_order_live()`, `_live_choice()`, row chips, the `⚒ Runs` card, run links, and Admin Center rows, but missed `tool_runs_field_entries()`. After 60 seconds in an admission queue, the expanded `Tool runs:` field turns red and claims `⚠ silent`.
3. **`summary.live` fallback is missing in `tool_runs_field_entries()`:** `header_chip_for_node()` merges `snapshot_runs` with `summary.live` (deduped by `run_id`), whereas `tool_runs_field_entries()` inspects only `snapshot_runs`.
4. **Settled runs lose duration, `typ`, and settle timestamp in the expanded header**, and **silent runs drop `current_stage.description`** in both collapsed and expanded headers despite `header_chip_text()` already supporting `stage=`.
5. **Bonus cross-surface finding (separate scope):** Admin Center → Tools → Runs detail (`src/sase/ace/tui/modals/tool_runs_pane_render.py:176-181`) calls `render_tool_run_block()` without `now_s` and without merging the live glance row, causing live runs in the Admin Center detail pane to drop stage, elapsed, waiting, and `typ` (visible in the committed golden `tests/ace/tui/visual/snapshots/png/tool_runs_admin_runs_120x40.png`).

**Recommendation (Option B):** Unify the collapsed header chip and expanded `Tool runs:` field on one shared live-merge helper (`_merged_live_runs`) and one shared state-body formatter in `src/sase/tool/view_vocabulary.py`. Render expanded `Tool runs:` entries with full live (`stage · k/n · elapsed / typ`) and settled (`verdict · duration (typ ...) · HH:MM`) parity, dim metadata tails (`· <8hex> → proc/monitor`), and aligned per-label rows when multiple tool labels exist. Add expanded-header PNG snapshots to `tests/ace/tui/visual/test_ace_png_snapshots_tool_runs_header.py` (all 10 existing collapsed PNG goldens stay pixel-identical). Track the Admin Center live-detail fix as an explicit opt-in phase or follow-up bead.

---

## 2. Evidence From the Task Media (`^fix-sase-tool-typ-runtime`)

The task in `~/bob/sase.md` (lines 127-131) attaches both a screenshot (`img/20261214_182926.png`) and a 5.73-second screen recording (`vid/20261214_182858.mp4`).

Probing `vid/20261214_182858.mp4` with `ffprobe` and extracting its embedded `Keystrokes` subtitle track (`mov_text`) shows three `d` keypresses (`00:00.838`, `00:01.931`, `00:03.475`), each triggering `toggle_agent_header` (`src/sase/ace/tui/bindings.py:254` → `AgentHeaderPanel.toggle_expanded()` in `src/sase/ace/tui/widgets/agent_header_panel.py:384-393`) on the selected session container `research.6p.plan`:

| Header State | Key / Subtitle | Rendered ToolRun Text on `research.6p.plan` | Visible Facts |
|---|---|---|---|
| **Collapsed** (`vid` frame 1 & 6, `18:28:58`) | `▼ d more` | `⚒ check · test (scoped) 21/21 · 10m36s / typ 21m00s` | Label, current stage, progress `21/21`, elapsed `10m36s`, typical `typ 21m00s` |
| **Collapsed** (`img`, `18:29:26`, 28 s later) | `▼ d more` | `⚒ check · test (scoped) 21/21 · 10m56s / typ 21m00s` (red callout box drawn around `typ 21m00s`) | Same 5 facts; elapsed advanced by 20 s after a header rebuild |
| **Expanded** (`vid` frame 3 & 9, `18:28:58`) | `▲ d less` | `Tool runs: check 21/21 6cbe7e43 → proc cwp3j0h4pty4` | Label, progress `21/21`, 8-hex run id, handoff proc owner — **drops stage, elapsed, and `typ`** |

Every other field in that same `SESSION` header honors progressive disclosure (expanded is a strict superset of collapsed):

- `Models: opus` → `Models: claude/opus`
- `3 turns` → `Turns:` listing `--plan`, `--gate`, and `--code` with model, effort, alias, and gate answer
- `❋ #research_swarm · ⌘ #gh · ▣ #research/plan` → `Macros: 1 swarm · 1 workflow · 1 part` plus indented rows with arguments (`⌘ #gh sase`)
- `⏳ research.6p.final ✓ ↪` → `Wait: [agents] research.6p.final ✓ ↪`

`Tool runs:` is the **only** header field where expanding (`d` = "more") removes active operational information that was visible while collapsed.

Note also why `research.6p.plan` shows no live row chip on the left Agents list in the capture: its `check` run was handed off to `proc cwp3j0h4pty4`. Per `plan:202609/tool_runs_tui_surfaces.md` decision D10 / §3.3, the exclusive live row chip attaches to the owning proc row, while the header chip and expanded `Tool runs:` field show inclusive history (both owned and started runs) and annotate the handoff with `→ proc cwp3j0h4pty4`.

---

## 3. Root-Cause Analysis & Architecture

### 3.1 `sase-core` Already Projects `typical_ms` Everywhere Needed

Per `decisions:rust-core-required` and `decisions:record-before-admit`, deterministic ToolRun state, verdict buckets, stage progress, and typical duration live in `sase-core` and flow to Python through PyO3 projection wires:

- **Typical duration calculation (`sase/repos/linked/sase-core/crates/sase_core/src/tool_run/store/query.rs:263-306`):** `typical_duration_for()` computes the upper median (`durations[durations.len() / 2]`) of `duration_ms` over up to `TOOL_RUN_TYPICAL_SAMPLE_LIMIT = 30` recent native `succeeded`/`failed` runs within `TOOL_RUN_TYPICAL_WINDOW_DAYS = 30` days matching `(project, tool_name, definition_digest, extra_args_digest)`.
- **Live glance wire (`projection/shared.rs:931-988`):** `BatchContext::glance_for_row()` populates `typical_ms` and `typical_samples` on `ToolRunGlanceWire`, alongside `current_stage`, `stages_done`, `stages_expected`, `running_ts`, `created_ts`, `last_activity_ts`, and `admission`.
- **Settled brief wire (`projection/shared.rs:990-1031`):** `BatchContext::brief_for_row()` populates `typical_ms`, `duration_ms`, `settled_ts`, `verdict`, and `admission` on `ToolRunBriefWire`.
- **Python dataclasses (`src/sase/core/tool_run_views.py:172,208,245,280`):** Both `ToolRunGlance.from_wire()` and `ToolRunBrief.from_wire()` parse `typical_ms: int | None`.

Therefore, **no Rust edits, wire schema updates, or `sase-core-revision.txt` ratchets are required.** The entire defect sits on the Python TUI presentation side of the boundary (`rust_core_backend_boundary`).

### 3.2 Two Divergent Formatters Inside `header_chip.py`

`build_header_text()` (`src/sase/ace/tui/widgets/prompt_panel/_agent_display_header.py:207-229`) and `finish_header_text()` (`_agent_display_header_finish.py:112-145`) construct one frozen `IdentityHeader(expanded=..., compact=...)` containing both views simultaneously:

- **Collapsed path:** `_identity_header_compact.py:243-270` (`_tool_runs_chip`) → `header_chip_for_node()` (`src/sase/ace/tui/tool_runs/header_chip.py:282-328`) → `_live_choice()` / `_render_settled()` → `header_chip_text()` (`src/sase/tool/view_vocabulary.py:232-345`).
  - For live runs (`view_vocabulary.py:270-290`), `header_chip_text()` renders:
    `⚒ {label} · {stage} {k}/{n} · {elapsed} / typ {typical}` (switching to amber `bold #FFAF5F` when `elapsed * 1000 > typical_ms`).
- **Expanded path:** `_agent_display_header_metadata_fields.py:128` → `append_tool_runs_field()` (`_agent_display_header_metadata_sections.py:202-233`) → `tool_runs_field_entries()` (`src/sase/ace/tui/tool_runs/header_chip.py:352-492`).
  - Instead of calling `view_vocabulary.py`, `tool_runs_field_entries()` builds its own strings via `_live_progress()` (lines 443-461) and `_settled_fragment()` (lines 464-491).
  - **The smoking gun (`header_chip.py:410-420`):**
    ```python
    progress = _live_progress(run, now)
    text = f"{label} {progress} {_short_id(run_id)}{suffix}"
    style = LIVE_STYLE
    typical_ms = getattr(run, "typical_ms", None)
    ...
    if typical_ms is not None and _elapsed_s(run, now) * 1000 > typical_ms:
        style = AMBER_STYLE
    ```
    When `stages_expected` is known, `_live_progress()` returns only `f"{position}/{expected}"` (`"21/21"`), dropping `current_stage.description`, `elapsed`, and `typical_ms`. When elapsed crosses `typical_ms`, the expanded line turns amber **without displaying either elapsed or typical time to explain why it turned amber.**

```mermaid
---
title: "Why typical runtime vanishes on header expand — today vs. proposed"
accTitle: "ToolRun deck header rendering paths today versus proposed"
accDescr: "Compares today's two divergent formatters for collapsed and expanded ToolRun deck headers against a proposed unified projection merge and shared vocabulary formatter."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 18
    wrappingWidth: 230
---
flowchart TB
  subgraph TODAY["Today: two divergent paths"]
    direction TB
    CORE1["`**sase-core projections**<br/>Glance and Brief carry typical_ms`"]
    COLL1["`**header_chip_for_node**<br/>Snapshot + summary.live → header_chip_text`"]
    EXP1["`**tool_runs_field_entries**<br/>Snapshot only, skips waiting, drops typ text`"]
    OUT_C1["`**Collapsed header**<br/>Shows stage, elapsed, typ`"]
    OUT_E1["`**Expanded Tool runs:**<br/>Shows k/n + id only (amber past typ)`"]
    CORE1 --> COLL1 --> OUT_C1
    CORE1 --> EXP1 --> OUT_E1
  end

  subgraph PROPOSED["Proposed: one shared formatter"]
    direction TB
    CORE2["`**sase-core projections**<br/>Unchanged (zero Rust edits)`"]
    SHARED["`**Shared merge + view_vocabulary**<br/>Snapshot + summary.live, one state table`"]
    OUT_C2["`**Collapsed header**<br/>Primary label + +N`"]
    OUT_E2["`**Expanded Tool runs:**<br/>One aligned row per label + id + handoff`"]
    CORE2 ==> SHARED
    SHARED --> OUT_C2
    SHARED -.->|"adds id, settled typ,<br/>handoff suffix"| OUT_E2
  end

  TODAY ~~~ PROPOSED

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3

  class CORE1,COLL1,OUT_C1,CORE2 focus
  class EXP1,OUT_E1 risk
  class SHARED,OUT_C2,OUT_E2 outcome
  class SHARED proposed
  class OUT_E2 proposed
  style TODAY fill:none,stroke:#C0392B
  style PROPOSED fill:none,stroke:#2E7D4F
```

*Figure 1: Today's collapsed header chip and expanded `Tool runs:` field split after `sase-core` into separate merge and formatting code paths, causing the expanded field to drop `stage`, `elapsed`, `typ`, `waiting`, and `summary.live`. Unifying both on one live-merge helper and one `view_vocabulary` state formatter eliminates drift structurally. (Verified with `@mermaid-js/mermaid-cli@12.0.0`, 654.6 × 1100 px, 81.2% PDF fit.)*

### 3.3 Why This Escaped Epic `sase-1bt` and Visual Cutover

In `plan:202609/tool_runs_tui_surfaces.md` §3.7 (lines 389-407), the spec included a full 7-row state table for the collapsed header chip (`⚒ check · lint (mypy) 7/11 · 2m13s / typ 4m13s`, etc.) but only a single settled illustration for the expanded `Tool runs:` field (`check ✗ 3 NEW 6c3d5107 · test ✓ 81ef0cb1`). Phase `sase-1bt.5` implemented that minimal shape, and `sase-1bt.12` (cutover) added 10 visual goldens in `tests/ace/tui/visual/test_ace_png_snapshots_tool_runs_header.py` covering **only the collapsed header** (`toggle_header_expanded()` is never called in any `tool_runs` visual test).

---

## 4. Sibling Parity Bugs & Cross-Surface Audit

### 4.1 Four Sibling Parity Bugs in `header_chip.py`

Inspecting `header_chip.py` line-by-line against `header_chip_for_node()` uncovered four additional inconsistencies in the exact same function:

1. **Admission-queue `waiting` runs falsely turn red as `⚠ silent` in the expanded header (`header_chip.py:396-421`).**
   - Commit `a144e9eadd` ("feat(tool): render admission queue waits across CLI, monitors, and TUI") added `run_waiting_ahead(run)` checks to `_order_live()` (`header_chip.py:99`), `_live_choice()` (`header_chip.py:124-158`), `row_chip.py`, `deck.py`, `links_suffixes.py`, and `tool_runs_pane_data.py`, plus tests in `tests/ace/tui/test_tool_runs_waiting.py`.
   - `tool_runs_field_entries()` was skipped. Before `silent_after_s` (60 s), a queued run renders `check <1m <id>` (or `check 1/11 <id>`) in cyan instead of `◷ waiting for <key> (<N> ahead)` in amber. Once queued for ≥ 60 s, line 400 evaluates `is_silent(...)` without checking `run_waiting_ahead(run)` and renders **`check ⚠ silent 2m <id>` in bold red**, directly contradicting `docs/reference/tui/agents-deck-panels.md:113` ("the run is never shown as silent").
2. **`summary.live` fallback is missing in `tool_runs_field_entries()` (`header_chip.py:374-389`).**
   - `header_chip_for_node()` (lines 308-315) unions `overlay` (`snapshot_runs`) with `summary.live` (deduped by `run_id`), so a live run reported by `tool_run_node_summaries` still renders if the glance snapshot is cold or lagging.
   - `tool_runs_field_entries()` reads only `overlay` (`snapshot_runs`). When `snapshot_runs` is empty but `summary.live` is populated, collapsed shows the live run while expanded falls back to stale settled history or disappears altogether.
3. **Settled runs drop duration, `typ`, and settle timestamp in the expanded header (`header_chip.py:464-491`).**
   - `ToolRunBrief` carries `duration_ms`, `typical_ms`, and `settled_ts`.
   - For a settled `pass` run (`4m01s`, typical `4m13s`, settled at `15:31`):
     - `⚒ Runs` card (`deck.py:422-432`): `⚒ check ✓ pass 4m01s (typ 4m13s) · 16:21`
     - Collapsed header (`header_chip_text`): `⚒ check ✓ 4m01s · 15:31`
     - Expanded `Tool runs:` (`_settled_fragment`): `check ✓ 6c3d5107`
   - Even `killed` and `stopped` lose their `at 9m00s` / `at 1m02s` duration and `HH:MM` timestamp in `_settled_fragment()`.
4. **Silent runs drop `current_stage.description` in both collapsed and expanded headers (`header_chip.py:128-133, 400-408`).**
   - `header_chip_text()` (`view_vocabulary.py:264-269`) already supports `stage=` and formats silent runs as `⚒⚠ {label} · {stage} · silent {age}` (matching plan §3.7 `⚒⚠ check · test (scoped) · silent 2d` and `deck.py:359-361`), but `_live_choice()` never passes `stage=` in its silent branch, and `tool_runs_field_entries()` omits it too. (Fixing this in `_live_choice()` does **not** disturb `tool_runs_header_silent_120x40.png` because `tool_run_glance()` in `_ace_tool_runs_png_snapshot_shared.py:206` sets `current_stage=None`.)

### 4.2 Complete Cross-Surface Audit of ToolRun Typical Runtime

| Surface | Code Site | Live `typ`? | Settled `typ`? | Duration Format | Assessment |
|---|---|---|---|---|---|
| **Collapsed deck header chip** | `_identity_header_compact.py:243` → `header_chip.py:282` → `view_vocabulary.py:232` | **Yes** (`10m36s / typ 21m00s`) | No (`4m01s · 15:31`) | `format_min_sec` (`MmSSs`) | Correct per §3.7; note narrow 120-col split clipping in `tool_runs_header_live_120x40.png` |
| **Expanded deck header `Tool runs:`** | `_agent_display_header_metadata_sections.py:202` → `header_chip.py:352` | **No** (used for amber color only!) | **No** (drops duration & time too) | `format_age` fallback only | **Primary bug** (`^fix-sase-tool-typ-runtime`) + waiting/live-merge bugs |
| **`⚒ Runs` card outcome line** | `src/sase/ace/tui/tool_runs/deck.py:373-391, 422-432, 492-508` | **Yes** (`2m13s / typ 4m13s`) | **Yes** (`4m12s (typ 4m13s)`) | `format_min_sec` (`MmSSs`) | Gold standard; pending waterfall rows also show `typ <dur>` (`waterfall.py:253`) |
| **Agents list row chip** | `src/sase/ace/tui/tool_runs/row_chip.py` → `view_vocabulary.py:175` | No (`⚒ check 7/11` / `⚒ check 2m`) | N/A (live-only, D3) | `format_age` (`Nm`) | Intentional: 20-cell cap (`ROW_CHIP_MAX_CELLS = 20`) |
| **Top bar `tools:` tooltip** | `src/sase/ace/tui/tool_runs/top_bar.py:136-164` | No (`⚒ check 7/11 · 2m`) | N/A (live-only) | `format_age` (`Nm`) | Concise hover summary; fine as-is (optional future polish) |
| **Run links (LLM Calls / slow tools / Context)** | `src/sase/ace/tui/tool_runs/links_suffixes.py:43-157` | No (`⚒ check 7/11`) | No (`⚒ check ✓`) | `format_age` | Inline jump suffixes on compact rows; intentionally brief |
| **Admin Center → Tools → Runs list** | `src/sase/ace/tui/modals/tool_runs_pane_data.py:189-221` | No | No | N/A | Compact list row; detail pane owns duration/typical |
| **Admin Center → Tools → Runs detail** | `src/sase/ace/tui/modals/tool_runs_pane_render.py:155-184` | **BROKEN** (omits `now_s` & glance!) | **Yes** (`4m12s (typ 4m13s)`) | `format_min_sec` | **Bonus bug discovered** (details in §4.3) |
| **Admin Center → Tools → Catalog** | `src/sase/ace/tui/modals/tool_runs_pane_render.py:75-106` | N/A | **Yes** (`TYPICAL 4m n=41`) | `_format_ms` (rounds to `Nm`) | Minor inconsistency vs CLI `format_typical` (`4m 12s (n=41)`) |
| **CLI `sase tool list`** | `src/sase/main/tool_handler.py:314-317` → `sase/tool/render.py:25` | N/A | **Yes** (`18m 39s (n=2)`) | `format_duration_ms` | Healthy |
| **CLI `sase tool runs` / `show`** | `src/sase/tool/query_runs.py`, `_query_shared.py` | No | No | `format_duration_ms` | Out of scope for TUI header fix |

### 4.3 Bonus Finding: Live Runs Lose `typ` (and Progress/Waiting) in Admin Center → Tools → Runs Detail

In `src/sase/ace/tui/modals/tool_runs_pane_render.py:176-181`, `_runs_detail_text()` calls:

```python
return render_tool_run_block(
    brief,
    detail_obj,
    level=ToolRunsDetailLevel.STANDARD,
    width=width,
)
```

Two issues compound here:
1. It omits `now_s=time.time()`. Inside `deck.py:318`, `_live_outcome_line()` starts with `if tool_run_display_bucket(brief) != "running" or now_s is None: return None`.
2. It passes the `ToolRunBrief` from `self._run_rows` instead of overlaying the live `ToolRunGlance` (which holds `current_stage`, `stages_done`, `stages_expected`, `last_activity_ts`).

Because `_live_outcome_line()` returns `None` and a live brief has `duration_ms=None`, `tool_run_outcome_line()` falls through to the settled formatter and emits no stage, no elapsed time, no `typ`, and no waiting/silent state. You can see this live in the committed golden `tests/ace/tui/visual/snapshots/png/tool_runs_admin_runs_120x40.png`: the highlighted row on the left says `⚒◷ check waiting for check (2 ahead) tr-live c1000000`, while the detail pane on the right says `⚒ check ? untriaged`.

### 4.4 Subtle Architectural Notes: Freshness (D6) and Narrow-Pane Clipping

1. **Header freshness & D6 (`plan:202609/tool_runs_tui_surfaces.md`):**
   - `AgentHeaderPanel.toggle_expanded()` flips between pre-built `IdentityHeader.compact` and `IdentityHeader.expanded` without recomputing timestamps, which keeps `d` instantaneous.
   - `ToolRunGlanceLoaderMixin._apply_tool_runs_snapshot()` (`src/sase/ace/tui/tool_runs/loader.py:252-319`) runs on every 2 s drift probe while live runs exist, patching visible agent list rows and the top bar, but **never nudges the selected node's `AgentHeaderPanel`**. The `tool-runs` detail-header lane has a 30 s TTL (`_agent_display_header_summary_cache.py:40,45`).
   - That is why `vid/20261214_182858.mp4` shows `10m36s` static across `d` toggles, and `img/20261214_182926.png` (28 s later) jumps to `10m56s`.
   - **Do NOT add a 1 Hz timer to `AgentHeaderPanel`:** D6 and `tui_perf.md` explicitly forbid a 1 s header repaint loop (`⚒ Runs` card already owns 1 Hz live repainting). If fresher stage transitions in the header are desired, only trigger a header rebuild when the selected node's structural glance state changes (`(run_id, state, stages_done, current_stage, waiting_ahead, is_silent)` — never wall-clock seconds).
2. **Narrow-pane collapsed clipping (`tool_runs_header_live_120x40.png`):**
   - Inspecting `tests/ace/tui/visual/snapshots/png/tool_runs_header_live_120x40.png` reveals that on a narrow 120×40 split (~30-cell right column), row 2 of the collapsed header (`⚒ check · 7/11 · 2m13s / typ 4m13s`) clips right after `2m13s /`, hiding `typ 4m13s`.
   - That makes the expanded header (`d`) doubly important: pressing `d` is the user's natural escape hatch to see untruncated live timing and `typ` when the collapsed chip runs out of horizontal width.

---

## 5. Critique of the Plan & Justified Requirement Adjustments

### 5.1 General Critique: Is This a Good Idea?

**Yes — the task identifies a genuine UX defect.** Hiding `typ 21m00s` (and `10m36s`, and `test (scoped)`) when the user presses `d` ("more") breaks the Agents tab's progressive-disclosure contract and leaves the amber overrun highlight unexplained in expanded mode.

**However, implementing the task literally ("just tack `typ 21m00s` onto the expanded `Tool runs:` line") would be the wrong approach** for four reasons:

1. `typ 21m00s` without `10m36s` has no denominator (`check 21/21 typ 21m00s` forces mental math against the sidebar's session duration, which includes prior turns — notice in the screenshot the session duration is `31m25s` while the `check` tool run is only `10m56s`!).
2. Leaving two separate state machines (`header_chip_text()` vs hand-rolled `_live_progress()`/`_settled_fragment()`) guarantees the next ToolRun state will regress the expanded header again — exactly as `waiting` already did in commit `a144e9eadd`.
3. Cramming longer entries onto a single `" · "`-delimited line (`Tool runs: entry1 · entry2`) causes inner `" · "` separators to collide with inter-label `" · "` separators and wraps awkwardly back to column 0.
4. Ignoring settled runs leaves another collapsed-vs-expanded regression in place (`check ✓ 4m01s · 15:31` collapsed → `check ✓ 6c3d5107` expanded).

### 5.2 Explicitly Called-Out Requirement Adjustments

| # | Adjustment | Classification | Justification |
|---|---|---|---|
| **R1** | Show **stage + progress + `elapsed / typ`** (not `typ` alone) on live expanded `Tool runs:` entries | **Core adjustment** | Typical duration is only actionable alongside elapsed duration; expanded must be a superset of collapsed. |
| **R2** | Fix the three sibling parity bugs in `header_chip.py`: **`waiting` before `silent`**, **`summary.live` merge**, and **silent `stage`** | **Core adjustment** | Eliminates a false-red `⚠ silent` bug on queued runs and guarantees collapsed/expanded never disagree on live state. |
| **R3** | **Unify collapsed and expanded formatting** in `src/sase/tool/view_vocabulary.py` via one shared body builder | **Core adjustment** | Structural prevention: future ToolRun states/metrics automatically flow to both header modes. |
| **R4** | Include **`duration (typ ...)` + `HH:MM`** on settled expanded entries, **dim the metadata tail** (`· <8hex> → proc/monitor`), and render **one aligned row per label** (when ≥ 2 labels) | **Recommended adjustment** | Matches the `⚒ Runs` card's settled format (`tool_run_duration_part`), keeps 1-label headers single-line (p50 = 1 run/agent), prevents `·` separator collision on multi-label rows, and matches `Turns:`/`Wait:`/`Timestamps:` visual alignment. |
| **R5** | Keep **`sase-core` untouched**, keep **collapsed settled chips compact** (no `typ` on collapsed settled), and **do not add a 1 Hz header timer** | **Scope guardrail** | Respects `decisions:rust-core-required` (nothing missing in Rust), D6 / `tui_perf.md` (zero tick overhead), and narrow-pane width limits. |
| **R6** | Track the **Admin Center live Runs detail bug** (`tool_runs_pane_render.py:176-181`) and optional **structural-transition header nudge** (`loader.py`) separately | **Optional follow-up** | Keeps this PR focused and golden churn predictable; Admin Center fix is ~10 lines + 1 golden rebaseline (`tool_runs_admin_runs_120x40.png`) and can either land as a second commit or its own small bead. |

---

## 6. Implementation Options Compared

### Option A: Minimal Patch in `tool_runs_field_entries()`

Add `elapsed / typ` (and optionally `stage`) inside `header_chip.py:410-421` while leaving `_settled_fragment()`, single-line `" · "` joining, and the duplicated live logic intact.

- **Pros:** ~15-line diff; minimal unit test churn.
- **Cons:** Leaves the `waiting` → false `⚠ silent` bug, `summary.live` discrepancy, settled duration/typ loss, and two divergent formatters; multi-label live entries wrap poorly with colliding `·` separators.

### Option B: Unified Vocabulary + Aligned Expanded `Tool runs:` Field *(Recommended)*

Extract one shared live-run merger (`_merged_live_runs`) in `header_chip.py` and one shared state-body builder in `src/sase/tool/view_vocabulary.py`. Give expanded `Tool runs:` full live + settled parity (including `typ`), dim metadata suffixes, and aligned per-label layout (plain aligned continuation lines or a lightweight `ResponsiveToolRunsSection`). Add expanded-header visual goldens without altering any of the 10 existing collapsed goldens.

- **Pros:** Fixes Bryan's reported bug *and* all 4 sibling parity bugs at their root; prevents future drift structurally; zero Rust changes; zero `tui_perf` regression; zero churn to existing PNG goldens.
- **Cons:** Updates 2 existing unit test assertions on settled expanded text (`test_field_entries_format_per_label` and `test_expanded_metadata_renders_tool_runs_field` in `tests/ace/tui/test_tool_runs_header_chip.py`).

### Option C: Option B + Cross-Surface Cleanup (Admin Center Live Detail + Structural Header Nudge)

Everything in Option B, plus:
1. Pass `now_s=time.time()` and overlay live `ToolRunGlance` in `ToolRunsPaneRenderMixin._runs_detail_text()` (`src/sase/ace/tui/modals/tool_runs_pane_render.py:155-184`), rebaselining `tool_runs_admin_runs_120x40.png` so the detail pane shows `⚒◷ check waiting for check (2 ahead)` instead of `⚒ check ? untriaged`.
2. In `_apply_tool_runs_snapshot()` (`src/sase/ace/tui/tool_runs/loader.py:252-319`), track a structural tuple for the selected node's live runs and trigger a detail-header repaint only when stage/state/silence/settlement changes.

- **Pros:** Closes every ToolRun live-display gap discovered in this audit in one sweep.
- **Cons:** Broader blast radius across Admin Center modal + snapshot loader + existing Admin golden; risk of scope creep if the user wants a tight, fast fix for `^fix-sase-tool-typ-runtime`.

### Comparison Matrix

| Criterion | Option A (Minimal) | Option B (Unified Header — Recommended) | Option C (Option B + Cross-Surface) |
|---|---|---|---|
| Fixes `typ` missing in expanded header | Yes (live only) | **Yes (live + settled)** | Yes (live + settled + Admin Center) |
| Fixes `waiting` misclassified as `⚠ silent` | No | **Yes** | Yes |
| Eliminates collapsed/expanded code drift | No | **Yes** | Yes |
| Clean multi-label layout | No | **Yes** | Yes |
| `sase-core` changes needed | None | **None** | None |
| Existing PNG goldens modified | 0 | **0** (adds new expanded goldens) | 1 (`tool_runs_admin_runs_120x40.png`) + new expanded goldens |
| `tui_perf` / D6 risk | None | **None** | Low (must guard structural-change check carefully) |

---

## 7. Recommended Solution & Implementation Blueprint

Adopt **Option B**, and file (or optionally bundle as a second step) the Admin Center live-detail fix from **Option C** as a small follow-up task.

### 7.1 Target Expanded `Tool runs:` Rendering Across All States

Using one shared body formatter in `src/sase/tool/view_vocabulary.py` (without the leading `⚒ ` on expanded lines, since the `Tool runs:` field label already scopes the row — or keeping `◷` / `⚠` / verdict glyphs just as today):

| Run State | Collapsed Header Chip (`header_chip_for_node`) | Expanded `Tool runs:` Row (`tool_runs_field_entries`) | Primary Style / Tail Style |
|---|---|---|---|
| **Live (with stage + typical)** | `⚒ check · test (scoped) 21/21 · 10m36s / typ 21m00s` | `check · test (scoped) 21/21 · 10m36s / typ 21m00s · 6cbe7e43 → proc cwp3j0h4pty4` | `bold #87D7FF` (or `bold #FFAF5F` if `elapsed > typical`) / `dim` for `· <id><suffix>` |
| **Live (no stage, with typical)** | `⚒ check · 7/11 · 2m13s / typ 4m13s` | `check · 7/11 · 2m13s / typ 4m13s · 6cbe7e43` | `bold #87D7FF` (amber past typical) / `dim` tail |
| **Live (no typical)** | `⚒ check · lint (mypy) 7/11 · 2m13s` | `check · lint (mypy) 7/11 · 2m13s · 6cbe7e43` | `bold #87D7FF` / `dim` tail |
| **Live (no expected stages)** | `⚒ check · 2m · 2m13s / typ 4m13s` *(dedupe elapsed → `⚒ check · 2m13s / typ 4m13s`!)* | `check · 2m13s / typ 4m13s · 6cbe7e43` | `bold #87D7FF` (amber past typical) / `dim` tail |
| **Starting / Stopping** | `⚒ check · starting` / `⚒ check · stopping` | `check · starting · 6cbe7e43` / `check · stopping · 6cbe7e43` | `bold #87D7FF` / `dim` tail |
| **Waiting (admission queue)** | `⚒◷ check · waiting for check (1 ahead)` | `◷ check · waiting for check (1 ahead) · 6cbe7e43` | `bold #FFAF5F` / `dim` tail |
| **Silent (with/without stage)** | `⚒⚠ check · test (scoped) · silent 2d` | `⚠ check · test (scoped) · silent 2d · 6cbe7e43` | `bold #FF5F5F` / `dim` tail |
| **Settled `pass`** | `⚒ check ✓ 4m01s · 15:31` | `check ✓ 4m01s (typ 4m13s) · 15:31 · 6c3d5107` | `#5FD75F` / `dim` for duration, time, id, suffix |
| **Settled `new_failures`** | `⚒ check ✗ 3 NEW · 1 KNOWN · 4m12s · 16:21` | `check ✗ 3 NEW · 1 KNOWN · 4m12s (typ 4m13s) · 16:21 · 6c3d5107` | `#FF5F5F` / `dim` tail |
| **Settled `known_only`** | `⚒ check ≈ known only · 2 KNOWN · 4m05s · 16:02` | `check ≈ known only · 2 KNOWN · 4m05s (typ 4m13s) · 16:02 · 6c3d5107` | `#87AF87` / `dim` tail |
| **Settled `undetermined`** | `⚒ check ? 2 UNKNOWN · 4m20s · 15:48` / `? untriaged` | `check ? 2 UNKNOWN · 4m20s (typ 4m13s) · 15:48 · 6c3d5107` | `#FFAF5F` / `dim` tail |
| **Settled `killed` / `stopped` / `lost`** | `⚒ check ⊘ killed at 9m00s · signal · 15:40` | `check ⊘ killed at 9m00s · signal · 15:40 · 6c3d5107` *(omits `(typ ...)` on aborted runs unless desired)* | bucket color / `dim` tail |

*(Notice one neat small bonus polish spotted while tabulating "Live, no expected stages": in `view_vocabulary.py:282-290` today, when `stages_expected` is `None` and `stage` is `None`, `header_chip_text()` sets `progress = format_age(elapsed_s)` and ALSO appends `elapsed = format_min_sec(elapsed_s)`, producing `⚒ check · 2m · 2m13s / typ 4m13s` — redundant `2m` right before `2m13s`! Omitting `progress` when `stages_expected` is absent or out-of-range cleans up `⚒ check · 2m13s / typ 4m13s` in both collapsed and expanded headers; verify `tests/tool/test_view_vocabulary.py` before touching that line.)*

**Multi-label layout** (1 label stays single-line; 2+ labels align under the value column at col 11, matching `Turns:`, `Wait:`, and `Timestamps:`):

```text
Tool runs: check · test (scoped) 21/21 · 10m36s / typ 21m00s · 6cbe7e43 → proc cwp3j0h4pty4
           test ✓ 1m02s (typ 1m10s) · 17:58 · 81ef0cb1
```

**Layout implementation choice (`Text` vs `ResponsiveToolRunsSection`):**
- **Pragmatic default (1 file):** Render aligned lines directly in `append_tool_runs_field()` (`_agent_display_header_metadata_sections.py:202-233`), prefixing row `0` with `"Tool runs: "` (`bold #87D7FF`) and rows `1+` with `" " * 11`, using primary semantic style for the body and `dim` for the `· <8hex><handoff>` tail. Matches `Timestamps:` and `Macros:` with minimal wiring.
- **Upgrade if narrow-pane hanging wrap matters (5 files):** Wrap in a ~35-line `ResponsiveToolRunsSection` (`Table.grid(padding=0)` with a fixed 11-cell `no_wrap=True` label column and `overflow="fold"` value column), modeled on `ResponsiveWaitSection` (`_agent_wait_section.py:639-685`), and register it in `_agent_display_header_metadata_fields.py`, `_agent_display_header.py`, `_agent_display_header_finish.py`, and `_agent_display_header_renderable.py`. Given that a single live entry is ~75–85 cells and will wrap on 120-col splits, `ResponsiveToolRunsSection` gives visibly cleaner wrapping on narrow terminals at a modest, well-precedented wiring cost.

### 7.2 File-by-File Change Plan

1. **`src/sase/tool/view_vocabulary.py`**
   - Extract shared formatting helpers used by both `header_chip_text()` and a new `tool_run_field_parts(...)` (or `tool_run_field_text(...)` returning `(headline, meta_tail)` so callers can style the body in the semantic bucket style and the `· <8hex><handoff>` tail in `dim`).
   - Support optional `include_typical_on_settled: bool = False` (False for collapsed `header_chip_text()` to keep row 2 compact; True for expanded `Tool runs:` using `format_min_sec`, matching `deck.py:tool_run_duration_part()`).
   - Keep `header_chip_text()` output byte-identical for all existing collapsed test cases (except passing `stage` when a silent run actually carries `current_stage.description`).

2. **`src/sase/ace/tui/tool_runs/header_chip.py`**
   - Add one shared helper `_merged_live_runs(summary, snapshot_runs, selector)` and call it from **both** `header_chip_for_node()` and `tool_runs_field_entries()`.
   - Add one shared helper `_coerce_typical_ms(run)` and `_live_style(run, now_ts, silent_after_s)` (or compute `(text, meta_tail, style)` together in one helper `_format_live_run()` / `_format_settled_run()`).
   - Update `_live_choice()` silent branch (line 128) to pass `stage=getattr(current_stage, "description", None) or None`.
   - Rewrite `tool_runs_field_entries()` to delegate to the shared formatter so live runs handle `waiting` → `silent` → `starting`/`stopping` → `running (stage + k/n + elapsed / typ)` in the exact same precedence order as `header_chip_for_node()`, and settled runs render verdict + `duration (typ ...)` + `HH:MM` + `· <short_id><handoff>`.
   - Extend `_ToolRunsFieldEntry` with an optional `meta_text: str = ""` (keeping `.text` as the full plain string `f"{headline}{meta_text}"` so existing callers/tests inspecting `entry.text` stay clean and backward-compatible!).
   - Delete the now-obsolete hand-rolled `_live_progress()` and `_settled_fragment()` helpers (avoiding unused-symbol Symvision lint failures).

3. **`src/sase/ace/tui/widgets/prompt_panel/_agent_display_header_metadata_sections.py`**
   - Update `append_tool_runs_field()` to render one aligned row per entry (`"Tool runs: "` on row 0, `" " * 11` on rows 1+), styling `entry.headline` in `entry.style` and `entry.meta_text` in `"dim"` (or return a `ResponsiveToolRunsSection` if opting for narrow-width `Table.grid` wrapping).

4. **`docs/reference/tui/agents-deck-panels.md` (lines 135-143)**
   - Update the sentence describing the expanded `Tool runs` field so it documents live stage/elapsed/typical progress, waiting/silent states, settled duration/(typ)/time, run id, and handoff owner.

5. **Tests & Visual Goldens**
   - `tests/tool/test_view_vocabulary.py`: unit tests for the shared expanded-field formatter across live (with/without `typical_ms`, with/without `stage`, over-typical amber), waiting, silent (with `stage`), starting/stopping, and settled buckets (with/without `typical_ms`).
   - `tests/ace/tui/test_tool_runs_header_chip.py`:
     - Add live expanded tests asserting `stage`, `k/n`, `elapsed / typ`, amber style past typical, and `summary.live` fallback when `snapshot_runs=()`.
     - Add multi-label expanded layout test verifying aligned continuation lines and no `" · "` entry collision.
     - Update `test_field_entries_format_per_label` and `test_expanded_metadata_renders_tool_runs_field` for the enriched settled format.
   - `tests/ace/tui/test_tool_runs_waiting.py`: add regression test asserting `tool_runs_field_entries()` renders `waiting for check (2 ahead)` in amber even when `now_ts - last_activity_ts > silent_after_s` (never red `⚠ silent`).
   - `tests/ace/tui/visual/test_ace_png_snapshots_tool_runs_header.py`: add expanded-header PNG snapshot(s) (calling `detail.toggle_header_expanded()`) for a live run with `typical_ms` and a multi-label node, and visually inspect the generated PNGs. All 10 existing collapsed header PNGs remain unchanged.

6. **Verification**
   - Targeted pytest: `pytest tests/tool/test_view_vocabulary.py tests/ace/tui/test_tool_runs_header_chip.py tests/ace/tui/test_tool_runs_waiting.py`
   - Visual snapshot suite for tool-run headers (`test_ace_png_snapshots_tool_runs_header.py`) + visual inspection of the new expanded PNGs.
   - Formatting & full project check: `just fix`, then `sase tool run check`.

7. **Recommended Separate Follow-Up Bead**
   - **Admin Center live Runs detail parity:** Fix `ToolRunsPaneRenderMixin._runs_detail_text()` (`src/sase/ace/tui/modals/tool_runs_pane_render.py:155-184`) to pass `now_s=time.time()` and overlay `self._live_by_id` onto live rows when calling `render_tool_run_block()`, add a unit test in `tests/ace/tui/test_tool_runs_pane.py`, and rebaseline `tool_runs_admin_runs_120x40.png` (fixing the visible `⚒ check ? untriaged` artifact on live waiting runs).
