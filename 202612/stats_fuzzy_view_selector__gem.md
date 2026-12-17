---
title: "Statistics Fuzzy View Selector: Design, Critique, and Implementation Blueprint"
description: "Architectural critique, keystroke analysis, visual design, and implementation plan for replacing the Admin Center Statistics 9-tab horizontal strip with a Rust-backed fuzzy view selector (^stats-fuzzy-views)."
---

# Statistics Fuzzy View Selector: Design, Critique, and Implementation Blueprint

**Task:** `^stats-fuzzy-views` (`~/bob/sase.md`) — *Migrate "Statistics" sub-tabs to fuzzy view selector!*  
**Blocks:** `^usage-stats-view` (*Add new "Usage" view to "Statistics" sub-tab!*)  
**Governing decisions:** `decisions:rust-core-required`, `decisions:project-labels-never-keys`

---

## Executive Summary

Replacing the Statistics pane's horizontal 9-tab strip (`PanelTabStrip`) and single-digit `0N` chord with a **fuzzy view selector** is not just a polish upgrade — it is **structurally required** before `^usage-stats-view` (view #10) can land. At 9 views, the current strip already consumes ~145 columns in full mode, degrades to cryptic abbreviations (`Rnrs`, `P&Q`, `Prf`) on medium terminals, visually collides with the 8-tab Admin Center header right above it, and hits a hard single-digit parsing ceiling (`01`–`09`).

However, a **naive** fuzzy-only replacement (`open → type → Enter`) fails Bryan's core ergonomic requirement (*"switch views with a minimal number of key presses"*): four of the ten views begin with **`P`** (`Projects`, `Providers`, `Plans & Questions`, `Perf`), making plain prefix typing slower than today's 2-key `0N` chord, while stripping the tab bar removes passive orientation (`1/10`) and mouse discoverability.

### Recommended Solution (At a Glance)

1. **Compact Clickable Header Pill (reclaims 1 vertical row):** Remove `#statistics-views` (`PanelTabStrip`) and replace the redundant title + tab strip with a single left-aligned header bar: `Statistics ▸ [ v ] ◆ Overview ▾  ◀ 1/10 ▶` (clickable to open the switcher or step neighbors), with the `#statistics-description` caption left-aligned directly beneath it.
2. **Upper-Center Floating Modal (`StatisticsViewPickerModal`):** Opens on **`v`** (primary `select_view`, matching `t`/`p`/`g`/`m`/`c`/`r`) or **`'`** (Admin Center-wide `jump_to_entry`), or by clicking the header pill. Keeps **`[`** / **`]`** for 1-key neighbor cycling and Overview KPI tiles for click-through.
3. **Minimal-Keypress Ergonomics Without Auto-Select Hazards:**
   - **1 key:** `[` / `]` to step neighbors.
   - **2 keys:** `v` + `Enter` or `''` (double-apostrophe) to ping-pong to the **previous view** via a pre-highlighted pinned `↩ Last` return row.
   - **3 keys (8 of 10 views):** `v` + 1 character + `Enter` using `sase_core_rs.fuzzy_match` with **active-view demotion** and **session MRU tie-breaking** (so even the 4-way `P` collision resolves to your active workflow view in 3 keys).
   - **4 keys (worst case):** `v` + 2-character initials (`pj`, `pv`, `pl`, `pf`) + `Enter` — zero visual scanning required, scaling cleanly to 50+ views.
4. **Precision Multi-Field Rust Fuzzy Search:** Match `label` → `keywords/groupings/cli_name` → `description` via `sase.core.fuzzy_facade.fuzzy_match` (zero `sase-core` changes needed), with an empirically verified `tier <= 2` guard on prose descriptions to eliminate scattered-subsequence noise, rendered with `bold #FFD700` match highlights via `append_highlighted`.
5. **Session Continuity (`StatisticsSessionState`):** Add `active_view`, `previous_view`, and bounded `mru_views` to `AdminCenterSessionState` — fixing an existing gap where Statistics is the only multi-view Admin Center pane that resets to its first view on modal close.

---

## 1. Problem Diagnosis & Codebase Audit

Inspecting the task screenshot (`~/bob/img/20261217_103326.png`) alongside the current Statistics implementation (`src/sase/ace/tui/modals/statistics_pane*.py`, `src/sase/stats/registry.py`, `src/sase/ace/tui/modals/config_center_session.py`) surfaces **four structural walls**:

1. **Hard 9-view chord ceiling (`statistics_pane_actions_views.py:209-223`):**
   - Pressing `0` (`select_view`) or `'` (`jump_to_entry`) sets `_pending_view_select = True` and intercepts the **next single decimal digit** (`1`–`9`) in `StatisticsPane.on_key()`.
   - Adding view #10 (`Usage`) cannot work with single-digit parsing: `"10"` collides with `"1"` (`Overview`), and extending to 2-digit timed chords breaks instant dispatch and adds latency to every single view switch.
2. **Horizontal saturation & double-tab-strip clutter (`statistics_pane_layout.py:25-39`):**
   - As documented directly in `statistics_pane_layout.py:25`: *"The full nine-tab line needs about 145 cells with 01-style shortcuts."* Below 150 columns it drops to compact labels (`Plans/Q`), and below 100 columns to micro labels (`Ovr`, `Rnrs`, `Proj`, `Prov`, `Act`, `Mac`, `P&Q`, `Prf`, `Foot`).
   - In the screenshot, the 9-tab strip sits directly below the 8-tab Admin Center strip (`1 Config | ... | 8 Updates`) and its caption, creating **two stacked tab strips and two stacked `›` description rails** (4 header rows above the scope filter bar) while duplicating the active view name (`Statistics · Overview` AND `01 OVERVIEW`).
3. **Unnecessary intermediate loads during linear cycling (`statistics_pane.py:285-315`, `src/sase/stats/loader.py:74-165`):**
   - Six views (`overview`, `runners`, `providers`, `activity`, `macros`, `plans_questions`) share one composite `StatisticsViews` payload, so switching among them is instant.
   - Three views — **`projects`** (git commits + deferred code-line worker), **`perf`** (telemetry + JSONL logs), and **`footprint`** (separate local usage ledger) — and the upcoming **`usage`** view each require separate loads. Stepping across them with `[` / `]` risks firing unwanted background loads whenever keystrokes pause past the 150 ms debouncer.
4. **Missing session persistence (`config_center_session.py:129-141`, `config_center_catalog.py:101-106`):**
   - Every other Admin Center pane (`config_hub`, `projects`, `tools`, `procs`, `updates`, `logs`, `machines`) receives `session_state` from `AdminCenterSessionState` so closing and reopening Admin Center preserves the active sub-view.
   - `_statistics_pane_factory()` passes only `id="statistics", keymaps=keymaps` — no `session_state` — so closing Admin Center with `Esc`/`q` and reopening it with `#` always resets Statistics to `overview`.

---

## 2. Critique of the Plan & Justified Requirement Adjustments

### Is Migrating to a Fuzzy View Selector a Good Idea?

**Yes — unconditionally.** Moving from positional tabs (`01`–`09`) to semantic fuzzy selection solves horizontal overflow permanently, removes the 9-view ceiling blocking `^usage-stats-view`, reclaims a full vertical row on every Statistics view, eliminates `compact_label` / `micro_label` maintenance, and unlocks **concept-based discovery** (searching `latency`, `quota`, `xprompt`, `skill`, or `cold` directly finds the right view even if you forget its exact tab title).

### Five Critical Weaknesses in a Naive Implementation — and Explicit Requirement Adjustments

If we merely deleted `#statistics-views` and popped up a generic `Input` + `OptionList` modal like the existing `StatisticsMacroPickerModal`, we would introduce **five real UX regressions**. Below is each critique paired with a concrete, justified requirement adjustment.

#### Adjustment 1: Solve the Keystroke Penalty & 4-Way `P`-Collision Without Auto-Select Traps

Testing `sase_core_rs.fuzzy_match` directly against the 9 existing views plus `Usage` exposes an awkward truth about pure fuzzy switching:

| View | Today (`0N`) | Pure Fuzzy (`open` + query + `⏎`) | Collision / Friction |
|---|---|---|---|
| Overview, Runners, Activity, Macros, Footprint, Usage | 2 keys (`01`..`06`) | **3 keys** (`v o ⏎`, `v u ⏎`, …) | +1 key vs `0N` |
| Plans & Questions | 2 keys (`07`) | **3 keys** (`v q ⏎`) or **4 keys** (`v p l ⏎`) | Shares `p` prefix |
| Perf | 2 keys (`08`) | **3 keys** (`v p ⏎` by length tiebreak) or **4 keys** (`v p f ⏎`) | Shares `p` prefix |
| Projects | 2 keys (`03`) | **4 keys** (`v p j ⏎`) or **6 keys** (`v p r o j ⏎`) | Ties `Providers` on `pr` |
| Providers | 2 keys (`04`) | **4 keys** (`v p v ⏎`) or **6 keys** (`v p r o v ⏎`) | Ties `Projects` on `pr` |

A tempting "shortcut" is **auto-selecting when only 1 match remains** (skipping `Enter`). **Do not do this.** Empirical testing against `sase_core_rs.fuzzy_match` shows why it fails:
- Only 2 of 10 views (`m` → `Macros`, `q` → `Plans & Questions`) are unique at 1 letter; `o`, `r`, `a`, `f`, `u` each match 2–4 views via subsequences (`u` matches `Usage`, `Runners`, `Plans & Questions`; even `ov` matches both `Overview` and `Providers`!).
- Adding a future view (e.g., `Models`) silently breaks `m` auto-select and destroys muscle memory.
- Worst of all, a fast typist intending to type `macros` who hits `v m a c` after `m` auto-closes the modal will leak **`a`** and **`c`** directly onto `StatisticsPane` — opening the custom-range editor!

**Justified Adjustment 1:** Keep explicit confirmation (`Enter` / click), and recover minimal-keypress speed through **three predictable, collision-free accelerators**:
1. **Pinned `↩ Last` return row (pre-highlighted on open):** Pressing `v` + `Enter` or `''` bounces back to the previous view in **2 keystrokes**, mirroring `DeckPickerModal`'s return row (`pp`) and `ConfigCenterModal`'s alternate jump (`#`).
2. **Active-view demotion + session MRU tie-breaking:** When multiple views tie on `(field_rank, match.tier, match.score)` — such as all four `P`-views on `p` or `Projects`/`Providers` on `pr` — demote the currently active view and promote the most recently visited view. Once you visit `Providers`, switching back from `Overview` drops to **3 keys** (`v p ⏎`).
3. **Keep `[` / `]` neighbor cycling (1 key)** and **Overview click-through tiles**, routing both through `_set_view()` so they also record `previous_view` and MRU history.

#### Adjustment 2: Switch Primary Trigger from `0` to `v` (Keep `'` as Admin Center Jump; Never Steal `/`)

Auditing all 28 `StatisticsPaneKeymaps` bindings (`src/sase/default_config.yml:729-757`) and `ConfigCenterModal.BINDINGS` (`config_center_modal.py:94-109`):
- **`/` is NOT available:** `find_feature` already owns `/` on the Footprint view (`StatisticsFootprintFinderModal`). Using `/` for views would either break Footprint or act inconsistently across views.
- **`0` is a fossil of `01`–`09`:** `0` only existed because `1`–`8` were already claimed by top-level Admin Center tabs. Once numbered sub-tabs disappear, `0` is non-mnemonic (and diverges from `ConfigHubPane`, where `0` still arms `01`–`07` numbered sub-tabs).
- **`v` is completely free** on both `StatisticsPane` and `ConfigCenterModal`, sits naturally alongside `t` (Time range), `p` (Project), `g` (Group), `m` (Macro), `c` (Custom range), and `r` (Refresh), and reads effortlessly as a reverse-video keycap pill (` v `) in the header.
- **`'` (`jump_to_entry`) is already bound** on every Admin Center pane (`Config`, `Logs`, `Machines`, `Procs`, `Projects`, `Statistics`, `Updates`) and already delegates to `action_select_view()` in `StatisticsPane` (`statistics_pane_actions_views.py:241-249`). Keeping `'` opening the picker — and letting **`''` (double-apostrophe on an empty query)** jump directly to `previous_view` — aligns Statistics with `PaneEntryJumpMixin`'s universal back-jump convention across Admin Center, with zero collision against alphabetic view names.

**Justified Adjustment 2:** Rebind `ace.keymaps.statistics.select_view` default from `"0"` to **`"v"`** (keeping the config key name `select_view` so existing user overrides stay valid!), keep `jump_to_entry: "apostrophe"` opening the same modal with `''` empty-query back-jump, and cleanly retire `_pending_view_select`. *(Note: If Bryan prefers keeping `0` active as a muscle-memory bridge, `select_view: "v,0"` works out of the box with `split_key_alternatives`, though single-key `"v"` renders much cleaner in the header pill and hints bar.)*

#### Adjustment 3: Replace Lost Ambient Orientation With a Clickable View Pill + `1/N` Pager

Removing `PanelTabStrip` without upgrading `#statistics-heading` would leave plain static text `Statistics · Overview` — losing three things the tab strip provided passively: (a) knowing multiple views exist, (b) seeing your position in the catalog, and (c) clicking to switch views with a mouse.

**Justified Adjustment 3:** Replace `#statistics-heading` + `#statistics-views` (2 rows) with a **single** rich header row containing:
- `Statistics` (`bold #FF87D7`) + `▸` breadcrumb
- Clickable view selector pill (`#statistics-view-trigger`): ` v  ◆ Overview ▾` (reverse `#FF87D7` keycap matching `t/T`, `p/P`, `g`, `m/X`, hover background `#29293A`)
- Compact clickable neighbor pager (`#statistics-view-pager`): `◀ 1/10 ▶` (clicking `◀` / `▶` cycles prev/next view; below 80 cols drops arrows to `1/10`)
- Right-aligned freshness status (`updated 10:32:55` / `refreshing…` / `stale · …`)
- Left-align `#statistics-description` directly beneath `#statistics-heading` so the header, caption, scope bar, tiles, and body share one crisp left spine (eliminating the current left-vs-centered alignment tug-of-war) and **reclaiming 1 full vertical row** on every Statistics view.

#### Adjustment 4: Add `StatisticsSessionState` to `AdminCenterSessionState`

Because `StatisticsPane` currently receives no session state, closing and reopening Admin Center drops your active view back to `overview` and wipes any view history.

**Justified Adjustment 4:** Add `StatisticsSessionState(active_view="overview", previous_view=None, mru_views=[])` to `AdminCenterSessionState` (`config_center_session.py`) and pass it from `_statistics_pane_factory()`. Reopening Admin Center resumes your last Statistics view and keeps your `↩ Last` ping-pong target and fuzzy MRU tie-breaker warm for the entire ACE session.

#### Adjustment 5: Do NOT Copy Two UX Bugs Present in Existing Statistics Pickers

Inspecting `statistics_macro_picker_modal.py:24-41` and `statistics_footprint_finder_modal.py:21-39` reveals two defects we must **explicitly avoid**:
1. **Hijacking `j`, `k`, `q` inside `FilterInput._on_key()`:** Those modals steal `j`/`k` for cursor movement and `q` for cancel even while the text input is focused! In a Statistics view selector, hijacking `j`/`k`/`q` would make it **impossible to type `projects` (`j`), `questions` / `pq` / `quota` (`q`), or `skills` (`k`)** — typing `q` would abruptly close the modal! Follow `CommandPaletteModal` (`command_palette_modal.py:414-424`) and `ExistingDefinitionFinderModal` (`existing_definition_finder_modal.py:98-108`) instead: **every printable character types into the filter input**, while `Up`/`Down`, `Ctrl+N`/`Ctrl+P`, and `Tab`/`Shift+Tab` move the highlight, `Enter` confirms, and `Escape` cancels.
2. **Naive substring filtering instead of Rust fuzzy matching:** Both existing Statistics pickers use `needle in text.casefold()`, which fails `pj`, `pv`, `pq`, `pf` and renders no match-run highlights. Per `decisions:rust-core-required`, the view selector MUST use `sase.core.fuzzy_facade.fuzzy_match` + `append_highlighted`.

---

## 3. Design Alternatives Compared

Before finalizing the architecture, five credible designs were evaluated against keystroke speed, scalability past 10 views, visual beauty, layout stability, and consistency with SASE's TUI grammar:

| Option | Keystrokes (Last / Typical / Worst) | Scales to 20+ Views? | Layout / Reflow Risk | Key Isolation | Verdict |
|---|---|---|---|---|---|
| **A. Floating Fuzzy Switcher Modal + `↩ Last` Row + MRU Tie-Break *(Recommended)*** | **2** (`v⏎` or `''`) / **3** (8 of 10 views) / **4** (`v pj ⏎`) | **Yes** (infinite, uniform rows) | **None** (zero body reflow; reclaims 1 row) | **Complete** (`ModalScreen`) | **Winner** — best balance of speed, beauty, scalability, and SASE idioms |
| **B. Option A + Empty-Query `1`–`9` Positional Instant Jump** | **2** (`v 1`–`9`, `v⏎`) / **3** (row 10+) / **4** | Partial (visual asymmetry at row 10: `1`–`9` badged, `Usage` blank) | None | Complete | **Runner-up** — viable only if Bryan strongly prefers keeping `1`–`9` muscle memory; reintroduces the 9-slot cliff on Day 1 of `Usage` |
| **C. `DeckPickerModal`-Style Single-Letter Mnemonic Picker (No Fuzzy)** | **2** (`v` + letter, no `⏎`) | **No** (4 `P`-views collide; `j/k/q` reserved; arbitrary letters past ~10) | None | Complete | **Rejected** — fails at 10–15+ views and cannot search by metric (`quota`, `latency`) |
| **D. `NodeFinderModal`-Style HINTS-First, `/` for Fuzzy** | **2** (hint) / **5** (`v / u s ⏎`) | Yes (up to 35 1-char hints) | None | Complete | **Rejected** — contradicts fuzzy-first mental model; arbitrary non-mnemonic hints force visual scanning |
| **E. Inline Expandable Bar or Persistent Left Sidebar** | 2–4 | Yes | **High** (inline shifts tiles/tables; 24-col sidebar breaks 5-tile & split layouts below 132 cols) | **Fragile** (fights `ConfigCenterModal` priority `Tab`, `1`–`9`, `q`) | **Rejected** — degrades dashboard geometry and complicates key routing |

### Why Option A Beats Option B (Empty-Query `1`–`9` Digits)

Option B is the closest runner-up because typing `v 8` (2 keys, no `Enter`) looks faster on paper than `v p f ⏎` (4 keys). In practice, Hick's Law and upcoming scope cut against it:
- **Zero-scan motor recall beats visual index lookup:** Pressing `v m ⏎` (~180 ms) requires zero eye movement because you already know the word *Macros*. Pressing `v 6` only beats `v m ⏎` if you memorized that `Macros` is slot 6; scanning the list to read `6` costs ~500 ms.
- **The 10-view cliff returns immediately:** The very next task (`^usage-stats-view`) creates view #10 (`Usage`). Showing `[1]`–`[9]` badges with a blank gutter next to `Usage` undermines the exact reason we are migrating away from `01`–`09`.
- **Clean input semantics:** In Option A, the search box is always a pure text filter with zero mode-dependent digit interception (you can freely type `p95`, `50`, or `7d` without a digit unexpectedly firing a jump).

---

## 4. Recommended Solution: UX, Visual Craft, and Architecture

### 4.1 Before vs. After Architecture

The diagram below shows how removing the 9-tab strip and armed `on_key` chord simplifies Statistics navigation while introducing reusable Rust fuzzy ranking and process-local session state.

```mermaid
---
title: "How does view switching change from today to the proposed design?"
accTitle: "Statistics view switching before and after"
accDescr: "Compares today's 9-tab horizontal strip and single-digit chord with the proposed header pill, fuzzy modal, Rust matcher, and session state."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 18
    wrappingWidth: 220
---
flowchart TB
  subgraph TODAY["Today: capped at 9 views"]
    direction TB
    T_STRIP["`**PanelTabStrip**<br/>145 cols, 01-09 tabs`"]
    T_CHORD["`**0N / 'N chord**<br/>Single-digit on_key`"]
    T_PANE["`**StatisticsPane**<br/>Resets on modal close`"]
    T_STRIP -->|"click tab"| T_PANE
    T_CHORD -->|"1-9 only"| T_PANE
  end
  subgraph PROPOSED["Proposed: scales past 10 views"]
    direction TB
    P_PILL["`**Header selector pill**<br/>v View + 1/N pager`"]
    P_MODAL["`**StatisticsViewPickerModal**<br/>Fuzzy input + Last row`"]
    P_CORE["`**sase_core_rs.fuzzy_match**<br/>Label, keyword, desc`"]
    P_STATE["`**StatisticsSessionState**<br/>Active, previous, MRU`"]
    P_PILL -.->|"v, ', or click"| P_MODAL
    P_MODAL -.->|"rank queries"| P_CORE
    P_MODAL -.->|"commit view"| P_STATE
  end
  TODAY ~~~ PROPOSED
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class T_STRIP,T_CHORD risk
  class T_PANE focus
  class P_PILL,P_MODAL,P_CORE,P_STATE outcome
  class P_PILL proposed
  class P_MODAL proposed
  class P_STATE proposed
  style TODAY fill:none,stroke:#C0392B
  style PROPOSED fill:none,stroke:#2E7D4F
```

*Caption: Replacing the 9-tab `PanelTabStrip` and single-digit chord with a clickable header pill, `StatisticsViewPickerModal`, existing `sase_core_rs.fuzzy_match`, and `StatisticsSessionState` removes the 9-view ceiling and preserves view history across modal reopens.*

### 4.2 Refined Statistics Pane Header (Before vs. After)

**Before (4 rows above tiles; redundant view name; overflows at 10 views):**
```text
Statistics · Overview                                                                      updated 10:32:55
     01 OVERVIEW │ 02 Runners │ 03 Projects │ 04 Providers │ 05 Activity │ 06 Macros │ 07 Plans & Questions │ 08 Perf │ 09 Footprint
                   › Scan run volume and outcomes, commits, plans, questions, and trends at a glance.
[ t/T ] Range Last 7 days · 2026-12-10 10:32 EST - 2026-12-17 10:32 EST                 [ p/P ] Project ■ sase
```

**After (3 rows above tiles; unified left spine; works identically at 60–240 columns and 10–50 views):**
```text
Statistics  ▸  [ v ] ◆ Overview ▾   ◀ 1/10 ▶                                               updated 10:32:55
› Scan run volume and outcomes, commits, plans, questions, and trends at a glance.
[ t/T ] Range Last 7 days · 2026-12-10 10:32 EST - 2026-12-17 10:32 EST                 [ p/P ] Project ■ sase
```

**Responsive & interactive details for the new header:**
- `#statistics-heading` (`Horizontal`, height `1`) holds four non-focusable `Static` children:
  1. `#statistics-brand`: `Statistics ▸` (`bold #FF87D7` + dim `▸`; hidden below 68 cols so the pill never truncates).
  2. `#statistics-view-trigger`: `[ v ] ◆ Overview ▾` — reverse bold `#FF87D7` keycap using `self._effective_key("select_view")`, semantic view glyph (`#FF87D7`), bold active view label, and `#FF87D7` dropdown chevron `▾`. Hover highlights background `#29293A`; clicking calls `action_select_view()`; tooltip reads `Switch view (v or ') · [ / ] cycle`.
  3. `#statistics-view-pager`: `◀ 1/10 ▶` (dim `#888888`, hover brightens `◀`/`▶`; clicking `◀` calls `action_prev_view()`, clicking `▶` calls `action_next_view()`, clicking `1/10` opens the picker; below 80 cols renders compact `1/10`).
  4. `#statistics-status`: unchanged right-aligned freshness indicator (`updated HH:MM:SS`, `refreshing…`, `stale · HH:MM:SS`, `load failed`).
- `#statistics-description`: keeps `_StatisticsDescription` width-aware full/compact switching, changed from `text-align: center` to `text-align: left` to lock cleanly onto the left visual axis.
- `#statistics-hints` footer: updated from `[ / ] · 0N views` to **`v view   [ / ] cycle   c custom range   Ctrl+D/U scroll   r refresh   ? help`** (and on Footprint: `v view   [ / ] cycle   t range   g lens   a actor   j/k rows …`).

### 4.3 `StatisticsViewPickerModal` Visual Craft

Positioned **upper-center** (`align: center top; padding-top: 4;` — sitting organically where the eye already looks for view navigation, like Spotlight / Linear / Telescope, while keeping the rest of the Statistics dashboard calmly visible underneath), with a crisp `round #FF87D7` border (`border-title-align: center`, `border-subtitle-align: center`, matching `DeckPickerModal`'s refined aesthetic) and width `82` (`max-width: 92%`, `height: auto`, `max-height: 82%`).

#### State 1: Empty Query (Opened from `Overview` after visiting `Providers`)
```text
╭────────────────────────── ✦ Statistics Views ✦ ──────────────────────────╮
│  ❯ Filter views or metrics…                                     10 / 10  │
│ ──────────────────────────────────────────────────────────────────────── │
│ ▌ ↩  ◈ Providers          Compare model usage, success, and runtime last │
│ ──────────────────────────────────────────────────────────────────────── │
│      ◆ Overview           Scan run outcomes, work totals, & trends ● cur │
│      ≡ Runners            Track occupancy, peaks, idle time, & limits    │
│      ◫ Projects           Compare output, models, code, & machine runs   │
│      ◈ Providers          Compare model usage, success, and runtime      │
│      ⚡ Activity           See top skills, memories, and workspaces       │
│      # Macros             Explore Macro usage, pairings, and focus       │
│      ? Plans & Questions  Review plan outcomes, epic shape, & questions  │
│      ◔ Perf               Assess responsiveness, latency, & health       │
│      ◎ Footprint          Review feature usage and coverage              │
│      ▲ Usage              Provider usage trends and quota over time      │
╰─── type to filter · ⏎ select · ↑↓/^n^p/tab move · '' last · esc close ───╯
```

#### State 2: Active Fuzzy Filter (e.g., query `quota` or `pv`)
When any character is typed, the `↩ Last` return row hides so only genuine matches appear, matched characters light up in **`bold #FFD700`** (via `append_highlighted`), and keyword matches that are not verbatim in the title display a crisp muted match tag on the right:

```text
╭────────────────────────── ✦ Statistics Views ✦ ──────────────────────────╮
│  ❯ pv                                                            2 / 10  │
│ ──────────────────────────────────────────────────────────────────────── │
│ ▌    ◈ Providers          Compare model usage, success, and runtime      │
│        ^  ^  (P and v highlighted bold #FFD700)                          │
│      ◔ Perf               Assess responsiveness, latency, & health · pr… │
╰─── type to filter · ⏎ select · ↑↓/^n^p/tab move · esc close ─────────────╯
```

*(When zero views match — e.g., query `xyz` — show a calm centered empty state: `No Statistics views match ‘xyz’ · Backspace to edit or Esc to close`, and pressing `Enter` is a safe no-op rather than closing with an error.)*

#### Visual Polish Details
- **Focused row highlight:** `border-left: thick #FF87D7` + subtle `#FF87D7 14%` tint (echoing `DeckPickerModal .deck-picker-row.focused`), instead of Textual's harsh default solid-blue `OptionList` selection bar!
- **Current view marker:** Subtle dim `● cur` badge on the active view row (in `#FF87D7`) so you always see where you came from without distracting from the focused target.
- **No-visit initial highlight:** On the very first open (when `previous_view is None`), omit the `↩ Last` divider row entirely and pre-highlight the active view's row (or the next view? Keep active view highlighted on first open with no `previous_view` so accidental `v ⏎` is a harmless no-op rather than jumping unexpectedly!).
- **Narrow terminals (`< 72` cols):** Automatically drop the description column and keep `glyph + label + status/keyword tag` so rows never wrap or clip awkwardly.
- **Clicking outside the modal container** dismisses cleanly (`None`), matching standard floating-palette ergonomics.

### 4.4 Semantic View Catalog Extensions (`src/sase/stats/registry.py`)

Extend `StatisticsViewSpec` with two lightweight presentation/search fields — **`glyph: str`** and **`keywords: tuple[str, ...] = ()`** — while removing the strip-only `compact_label` and `micro_label` fields (and `VIEW_COMPACT_LABELS` / `VIEW_MICRO_LABELS`):

| View ID | Glyph | Label | `cli_name` | Curated Search Keywords (+ auto-indexed `groupings`) |
|---|---|---|---|---|
| `overview` | `◆` | Overview | `overview` | `home`, `summary`, `dashboard`, `trends` |
| `runners` | `≡` | Runners | `runner` | `concurrency`, `occupancy`, `slots`, `idle`, `peaks`, `limits` |
| `projects` | `◫` | Projects | `project` | `repos`, `commits`, `code`, `languages`, `patches`, `pace`, `loc` |
| `providers` | `◈` | Providers | `provider` | `models`, `effort`, `runtime`, `success` |
| `activity` | `⚡` | Activity | `activity` | `skills`, `memories`, `workspaces` |
| `macros` | `#` | Macros | `macro` | `xprompts`, `workflows`, `pairings`, `refs`, `swarms` |
| `plans_questions` | `?` | Plans & Questions | `plan` | `plans`, `questions`, `epics`, `tales`, `pq` |
| `perf` | `◔` | Perf | `perf` | `performance`, `latency`, `stalls`, `hitches`, `p50`, `p95`, `startup`, `telemetry` |
| `footprint` | `◎` | Footprint | `footprint` | `features`, `unused`, `cold`, `fading`, `coverage`, `lenses`, `review` |
| *(upcoming)* `usage` | `▲` | Usage | `usage` | `quota`, `limits`, `windows`, `depletion`, `burn` |

Notice two intentional ergonomics wins in that table:
- Including **`xprompts`** on `macros` rescues users with muscle memory for SASE's pre-rename term.
- Auto-indexing every `group.id` and `group.label` from `spec.groupings` means `language` → `Projects`, `pairing` → `Macros`, `subsystem` → `Perf`, and `dead-paths` / `friction` → `Footprint` stay automatically in sync as groupings evolve!

### 4.5 Precision Rust Fuzzy Ranking Algorithm

Put the pure, Textual-free ranking model in `src/sase/ace/tui/modals/statistics_view_picker_model.py` (mirroring `existing_definition_entries.py` and `decks/picker.py`).

#### Matching Tiers (Verified Empirically Against `sase_core_rs.fuzzy_match`)

For each `StatisticsViewSpec` against stripped query `q`:
1. **Field 0 — `spec.label`:** Match with `fuzzy_match(q, spec.label)` across all tiers (`0..3`, allowing initials like `pj`, `pv`, `pq`, `pf`).
2. **Field 1 — `spec.cli_name`, `spec.id`, `spec.keywords`, and `spec.groupings`:** Pick best `fuzzy_match(q, kw)` where **`len(q) >= 2 or match.tier == 0`** (single-letter queries only match keyword prefixes, preventing noise like `q='m'` matching every keyword containing `'m'`).
3. **Field 2 — `spec.description`:** Only evaluate when `len(q) >= 2`, and require **`match.tier <= 2`** (prefix, word-start, or contiguous substring).
   - *Why `match.tier <= 2` matters:* During prototyping against `sase_core_rs.fuzzy_match`, unrestricted `tier == 3` subsequence matching on 75-char descriptions caused false positives such as `"cold"` matching `Providers`' description (`"Compare provider, model, and effort..."`) and `"quota"` matching `Overview`'s description (`"...questions...at a glance"`). Capping prose to contiguous `tier <= 2` eliminated 100% of noisy prose hits while preserving every genuine substring hit (`"commit"`, `"stall"`, `"skill"`).
4. **Multi-word fallback:** If `q` contains whitespace and no single field matched the full string, split on whitespace and require every token to satisfy steps 1–3 (e.g., `"proj lang"` → `Projects`, `"foot cold"` → `Footprint`).

#### Deterministic Sort Key
```python
sort_key = (
    field_rank,              # 0=label, 1=keyword/grouping, 2=description
    match.tier,              # 0=prefix, 1=word-start, 2=substring, 3=subsequence
    -match.score,            # higher Rust score wins
    1 if is_current else 0,  # demote already-active view on equal-tier ties
    mru_rank,                # session MRU position (0=most recent, 999=unvisited)
    catalog_index,           # stable VIEW_ORDER tiebreaker
)
```

#### Empirically Verified Query Outcomes (Against `sase_core_rs.fuzzy_match`)

| Query | Active View | Session MRU | Top Matches Returned | Keystrokes to Switch |
|---|---|---|---|---|
| *(empty)* + `⏎` or `''` | Overview | `(providers,)` | **↩ Providers (last)** | **2** |
| `o` / `r` / `a` / `m` / `f` / `u` / `q` | any other | any | **Overview / Runners / Activity / Macros / Footprint / Usage / Plans & Questions** (#1) | **3** |
| `p` | Overview | `(providers,)` | **Providers** (#1 via MRU), Projects, Plans & Questions | **3** |
| `p` | Providers | `(projects,)` | **Projects** (#1; active Providers demoted!) | **3** |
| `pj` / `pv` / `pl` / `pf` / `pq` | any | any | **Projects / Providers / Plans & Questions / Perf / Plans & Questions** (#1) | **4** |
| `xprompt` / `latency` / `quota` / `cold` / `language` | any | any | **Macros / Perf / Usage / Footprint / Projects** (exact #1, zero noise) | concept search |

### 4.6 Keypress Resolution Flow Inside the Modal

The decision tree below documents every key path inside `StatisticsViewPickerModal`, ensuring full text-input fidelity (never stealing `j`, `k`, or `q`) alongside 2-key ping-pong switching.

```mermaid
---
title: "How does a keypress resolve inside StatisticsViewPickerModal?"
accTitle: "Keypress resolution flow in StatisticsViewPickerModal"
accDescr: "Decision tree showing escape, navigation, empty-query previous-view bounce, and Rust fuzzy filtering inside the view picker."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 12
    wrappingWidth: 200
---
flowchart TD
  OPEN["`**Open picker**<br/>v, ', or click pill`"]
  Q_ESC{{"`**Esc or nav key?**`"}}
  Q_EMPTY{{"`**Empty query?**`"}}
  NAV["`**Cancel or move**<br/>Esc / Up, Down, Tab`"]
  LAST["`**Previous view**<br/>2-key ping-pong`"]
  FILTER["`**Fuzzy filter**<br/>sase_core_rs + MRU`"]
  COMMIT["`**Switch view**<br/>Update MRU and load`"]
  OPEN -->|"input focused"| Q_ESC
  Q_ESC -->|"Esc / Up / Down / Tab"| NAV
  Q_ESC -->|"Enter or repeat '"| Q_EMPTY
  Q_ESC -->|"Printable char"| FILTER
  Q_EMPTY -->|"Yes, on Last row"| LAST
  Q_EMPTY -->|"No, or other row"| COMMIT
  FILTER ==>|"Enter or click"| COMMIT
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class OPEN,NAV,FILTER focus
  class Q_ESC,Q_EMPTY decision
  class LAST,COMMIT outcome
```

*Caption: Every printable character filters via `sase_core_rs.fuzzy_match` without hijacking `j`/`k`/`q`, while empty-query `Enter` or repeated `'` delivers 2-key ping-pong to the previous view.*

#### Exact Keymap & Focus Contract Inside `StatisticsViewPickerModal`
- **Auto-focus:** `FilterInput` owns focus immediately on mount; highlight moves programmatically on the row list (using the `_programmatic_highlight` pattern from `ExistingDefinitionFinderModal` so mouse/arrow changes never steal focus from the input!).
- **Navigation bindings (`priority=True` on modal):**
  - `down`, `ctrl+n`, `tab` → move highlight down (wrapping).
  - `up`, `ctrl+p`, `shift+tab` → move highlight up (wrapping).
  - `enter` → dismiss with highlighted view (no-op if match list is empty).
  - `escape` → dismiss with `None` and restore focus to `StatisticsPane`.
  - Repeat `jump_to_entry` (`'` by default, checked only when `query == ""` and the configured key is non-alphanumeric so it can never block typing a letter) → immediately dismiss with `previous_view` if one exists, else cancel (`None`).
  - `ctrl+u` / `ctrl+w` → standard readline clear-line / delete-word inside `FilterInput`.
- **On dismiss:** `StatisticsPane` calls `self._set_view(chosen)` (if not `None`) and `self.focus()`, preserving the exact generation-guarded worker settlement and Footprint card debouncing already built into `StatisticsPane`.

### 4.7 Performance, Reliability & Architectural Boundaries

- **Rust Core Boundary (`decisions:rust-core-required`):** Fuzzy matching delegates directly to `sase.core.fuzzy_facade.fuzzy_match` (`sase_core_rs`). No new Rust bindings or `sase-core` commits are needed; no Python fuzzy matcher is duplicated.
- **TUI Performance (`tui_perf.md`):**
  - Opening `StatisticsViewPickerModal` performs **zero disk I/O and zero background workers** — it renders purely from the in-memory `STATISTICS_VIEW_SPECS` tuple (~10–20 items, <0.2 ms per keystroke through cached `_fuzzy_match_binding()`).
  - **Commit-on-select only** (never live-loading views on arrow hover) prevents thrashing `Projects` git/code scans, `Perf` telemetry queries, or `Footprint` ledger reads while browsing options.
  - Inline `#statistics-custom-range` focus guard stays intact: pressing `v` or `'` while editing a custom range types `"v"` or `"'"` into the range input instead of opening the view picker.
- **Project Display Names (`decisions:project-labels-never-keys`):** Unaffected; Statistics project scope continues rendering `PROJECT_NAME` through `project_display_snapshot`.
- **Footprint Telemetry (`src/sase/footprint/`):**
  - `_set_view()` continues calling `app._footprint_record_stats_view(resolved)`.
  - Regenerating `src/sase/footprint/catalog.jsonl` registers `view:modal.statistics_view_picker` and updates `tui:statistics.select_view`'s label to `"Switch View"`.

---

## 5. Implementation Blueprint & Blast-Radius Checklist

### Phase 1: Registry, Session State, and Pure Fuzzy Picker Model
- `src/sase/stats/registry.py` — Add `glyph: str` and `keywords: tuple[str, ...] = ()` to `StatisticsViewSpec`; populate all 9 views; remove strip-only `compact_label`, `micro_label`, `VIEW_COMPACT_LABELS`, `VIEW_MICRO_LABELS` (and remove compatibility re-exports from `src/sase/ace/tui/modals/statistics_pane_data.py`).
- `src/sase/ace/tui/modals/config_center_session.py` — Add `StatisticsSessionState(active_view: StatisticsView = "overview", previous_view: StatisticsView | None = None, mru_views: list[StatisticsView] = field(default_factory=list))` with a helper `.record_view(view)` (updates `previous_view`, moves `view` to front of bounded `mru_views`) and mount it as `AdminCenterSessionState.statistics`.
- `src/sase/ace/tui/modals/statistics_view_picker_model.py` *(new)* — Pure, Textual-free ranking engine (`RankedStatisticsView`, `rank_statistics_views()`, `build_picker_entries()`) calling `sase.core.fuzzy_facade.fuzzy_match` with the verified `tier <= 2` description guard, `len(q) >= 2` non-prefix keyword guard, active-view demotion, and MRU tie-breaking.

### Phase 2: `StatisticsViewPickerModal` & Header Chrome Migration
- `src/sase/ace/tui/modals/statistics_view_picker_modal.py` *(new)* — Upper-center `ModalScreen[StatisticsView | None]` using `FilterInput`, custom non-focus-stealing row list (or `OptionList` with `_programmatic_highlight`), `append_highlighted` gold match spans, pinned `↩ Last` row, responsive narrow mode (`< 72` cols), and click-outside dismissal. Export in `src/sase/ace/tui/modals/__init__.py` (and `.pyi` if listed).
- `src/sase/ace/tui/modals/statistics_pane_layout.py` — Remove `_VIEW_TABS`, `_VIEWS_COMPACT_BELOW_WIDTH`, `_VIEWS_MICRO_BELOW_WIDTH`, and `PanelTabStrip(id="statistics-views")`. Upgrade `#statistics-heading` to hold `#statistics-brand`, clickable `#statistics-view-trigger` pill, clickable `#statistics-view-pager` (`◀ i/N ▶`), and `#statistics-status`.
- `src/sase/ace/tui/modals/statistics_pane.py` & `config_center_catalog.py` — Accept `session_state: StatisticsSessionState | None = None`, initialize `_view` from `session_state.active_view`, remove `_pending_view_select`.
- `src/sase/ace/tui/modals/statistics_pane_actions_views.py` — Delete `_pending_view_select` armed-digit `on_key()` handler and `_on_view_clicked(PanelTabStrip.TabClicked)`. Wire `action_select_view()` (and `action_jump_to_entry()`) to push `StatisticsViewPickerModal`; wire click handlers for `#statistics-view-trigger` and `#statistics-view-pager`; update `_set_view()` to update `session_state.record_view(resolved)` and repaint header pill/pager.
- `src/sase/ace/tui/modals/statistics_pane_rendering.py` — Render header pill (`_view_trigger_text()`), pager (`_view_pager_text()`), updated footer hints (`v view   [ / ] cycle …`), and remove `_view_selection_range_text()` / pending-hint branch.
- `src/sase/ace/tui/styles.tcss` — Remove `StatisticsPane #statistics-views`, left-align `StatisticsPane #statistics-description`, style `#statistics-view-trigger` / `#statistics-view-pager` (with `#29293A` hover), and add `StatisticsViewPickerModal` styling (`round #FF87D7`, upper-center alignment, thick `#FF87D7` focused row border).

### Phase 3: Keymaps, Help Modal, Schema, Footprint Catalog, Docs & Tests
- **Keymaps & Schema:** Update `select_view` default `"0"` → `"v"` in `src/sase/default_config.yml:732` and `src/sase/ace/tui/keymaps/app_keymaps.py:286`; update label `"Select View by Number"` → `"Switch View"` in `src/sase/ace/tui/keymaps/metadata.py:209`; update descriptions in `src/sase/config/sase.schema.json:2858-2865`.
- **Help Modal (`src/sase/ace/tui/modals/statistics_help_modal.py`):** Update `_views_text()` (show glyphs + active marker instead of `01`..`09` numbers) and `_control_value()` for `select_view` and `jump_to_entry`.
- **Docs & Footprint:** Update `docs/contribute/telemetry.md:329` (`select_view: "v"` + picker description) and regenerate `src/sase/footprint/catalog.jsonl`.
- **Unit Tests to Add / Update:**
  - *New:* `tests/ace/tui/test_statistics_view_picker_model.py` (exhaustive pure ranking tests: `P`-collision MRU tie-break, active-view demotion, `tier <= 2` prose precision, `xprompt`/keyword/grouping search, multi-word fallback, empty state).
  - *New / Replace:* Replace `tests/ace/tui/test_statistics_view_number_select.py` with `tests/ace/tui/test_statistics_view_picker_modal.py` (open via `v`, `'`, and header pill click; `v ⏎` and `''` 2-key return to previous view; typing `j`, `k`, `q` filters without moving/closing; `Up`/`Down`/`Ctrl+N`/`Ctrl+P`/`Tab`/`Shift+Tab` highlight navigation; `Esc` cancels and restores focus; custom-range input still captures `v` and `'`; session state persists active/previous/MRU across modal reopen; configured custom `select_view` key works).
  - *Update existing strip/binding assertions:*
    - `tests/ace/tui/_statistics_pane_ui_helpers.py:140-152` (`assert_statistics_chrome`: assert `#statistics-view-trigger` + `#statistics-view-pager` instead of `#statistics-views`)
    - `tests/ace/tui/test_statistics_pane_view_navigation.py` (remove `PanelTabStrip` width test; verify header click & pager click alongside `[` / `]`)
    - `tests/ace/tui/test_panel_tab_strip_compact.py:209` (currently imports `statistics_pane_layout._VIEW_TABS` — replace with a local 9-tab fixture!)
    - `tests/ace/tui/test_statistics_scope_header.py`, `tests/ace/tui/test_statistics_pane_bindings.py`, `tests/ace/tui/test_statistics_help_modal.py`.
- **Visual PNG Snapshots (`tui_screenshot.md`):**
  - Regenerate the 5 Statistics PNG snapshot suites (`tests/ace/tui/visual/test_ace_png_snapshots_config_center_statistics*.py`), add a dedicated snapshot of `StatisticsViewPickerModal` (empty-query with `↩ Last` row + filtered query with gold highlights), and verify host-independence with two `just fix-tui-screenshots --check` runs (including `TZ=UTC`).

### Downstream Unblocking & Out-of-Scope Follow-Ups

- **Immediate payoff for `^usage-stats-view`:** Adding the 10th `Usage` view becomes a single entry in `STATISTICS_VIEW_SPECS` (with glyph `▲` and keywords `("quota", "limits", "windows", "depletion", "burn")`) — zero tab-strip width tuning, zero micro-labels, zero key-chord surgery.
- **Explicitly deferred (keep this PR focused):**
  1. **Command Palette direct jumps** (`Statistics: Usage`, `Statistics: Perf`, etc. in `src/sase/ace/tui/commands/catalog.py`) — easy follow-up once `ConfigCenterModal` accepts `initial_statistics_view`.
  2. **Fixing `j`/`k`/`q` hijacking in `StatisticsMacroPickerModal` and `StatisticsFootprintFinderModal`** — worth filing as a small follow-up bug bead so all three Statistics pickers share the same crisp fuzzy + input discipline.
  3. **Migrating `ConfigHubPane` (`01`–`07`)** — Config currently has only 7 sub-tabs (81 cells) and fits comfortably; revisit only if Config approaches 9+ sub-tabs.
