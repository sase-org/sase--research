# Statistics Fuzzy View Selector: Design, Critique, and Implementation Blueprint

> **Research query:** What’s the best way to implement `^stats-fuzzy-views` in `~/bob/sase.md` so the feature is intuitive, reliable, and beautiful? Is the plan a good idea, or would you take a different approach? Critique the plan, call out any justified changes to the requirements, and recommend a solution.

![Proposed Statistics view selector with a clickable header, fuzzy search, and keyboard shortcuts](statistics_fuzzy_view_selector_infographic.png)

## Bottom line

**Build now.** Migrating the Admin Center Statistics pane off its [9-tab horizontal strip](#problem-diagnosis) (`PanelTabStrip`) and armed single-digit `0N` prefix is **structurally required** before `^usage-stats-view` (view #10) can land.

- **Reclaim one vertical row with a [clickable header pill and compact pager](#statistics-pane-header).** The longest label (`Plans & Questions`) plus a 10-view pager and full timestamp fits in **69 cells** — zero micro-abbreviations at any width, while giving mouse users one-click `◀`/`▶` neighbor stepping and a generous pill target.
- **[Search-focused upper-center modal](#statistics-view-picker) (`StatisticsViewPickerModal`) with empty-query `1`–`9` (future `0`) fast jumps and a pinned `↩ Last` row.** Set `ace.keymaps.statistics.select_view` default to **`"v,0"`** (displaying primary `v` in the header pill while keeping `0` active so `04` muscle memory never leaks into Admin Center's `4 Procs` tab), keep `jump_to_entry: "apostrophe"` (`'`), and keep `[` / `]` and Overview click-through tiles. Never touch `/` (Footprint `find_feature`).
- **[Precision multi-field Rust fuzzy ranking](#pure-ranking-algorithm) (zero `sase-core` changes):** Delegate matching to the existing `sase.core.fuzzy_facade.fuzzy_match` (`sase_core_rs`, per `decisions:rust-core-required`). Single-character queries search `label` only; `len(q) >= 2` adds `id`/`cli_name`/`keywords`/`groupings` and `description` capped at **`tier <= 2`** (eliminating scattered subsequence noise verified empirically against `sase_core_rs`), with active-view demotion, session MRU tie-breaking, and `bold #FFD700` match highlighting via `append_highlighted`.
- **[Session continuity](#reliability-and-performance-guarantees) (`StatisticsSessionState`):** Wire `StatisticsSessionState(active_view, previous_view, mru_views)` into `AdminCenterSessionState` — closing the verified gap where Statistics is the **only** one of all eight Admin Center panes without session state.
- **Hardening & latent bug fix:** Implement Codex's verified [burst-safe key ordering](#textual-key-ordering-and-burst-safety) (`check_consume_key` + in-order empty-query check + awaited modal mount) so fast bursts like `04`, `0p4`, and `0402` stay ordered, and fix the verified stale-range cross-view reuse bug in `StatisticsPane._set_view()`.

**[Minimal keypresses across every pattern](#keypress-cost-and-resolution):**

- **1 key:** `[` / `]` to cycle adjacent views.
- **2 keys (ping-pong):** `v ⏎`, `0 ⏎`, or `''` jumps to the previous view via a pre-highlighted `↩ Last` row.
- **2 keys (memorized direct):** `04`, `v4`, or `'4` jumps immediately when the query is truly empty (`1`–`9` pinned to the nine existing views; `0` reserved cleanly for view #10 `Usage`).
- **3 keys (name / MRU):** `v m ⏎`, `v q ⏎`, `v f ⏎`, `v u ⏎`, or `v p ⏎` (for your most recent `P`-view).
- **4 keys (disambiguated initials / concept search):** `v pj ⏎`, `v pv ⏎`, `v pf ⏎`, `v xprompt ⏎`, `v latency ⏎`.

## Problem diagnosis

At 9 views, the current strip already exceeds its compact breakpoint at 100 columns (`101` inner cells), degrades into cryptic abbreviations (`Ovr`, `Rnrs`, `Proj`, `Prov`, `P&Q`, `Prf`, `Foot`) below 100 columns, sits directly underneath the 8-tab Admin Center header (`1 Config … 8 Updates`) duplicating the active view title, hits a hard 1-digit input ceiling (`01`–`09`), and leaks `0 Esc` / `0 q` straight through to dismiss Admin Center.

Inspection of `~/bob/sase.md` (`^stats-fuzzy-views`, `^usage-stats-view`), the attached screenshot (`~/bob/img/20261217_103326.png`), and the live Statistics codebase confirms **four concrete structural walls**:

**Hard 9-view digit ceiling (`src/sase/ace/tui/modals/statistics_pane_actions_views.py:209-223`):**

- Pressing `0` (`select_view`) or `'` (`jump_to_entry`) sets `_pending_view_select = True` and intercepts the **next single decimal digit** (`1`–`9`), indexing `VIEW_ORDER[int(digit) - 1]`.
- Pressing `0` `0` re-arms (`test_repeated_zero_prefix_stays_armed_without_selecting_a_view`); a displayed `10 Usage` cannot parse without colliding with `01 Overview` or introducing keystroke-timeout latency.

**Horizontal saturation and stacked-chrome clutter (`statistics_pane_layout.py:25-39`):**

Measured with `PanelTabStrip._build_content(tier)` across all nine `_VIEW_TABS` (plus a hypothetical 10th `10 Usage` / `Usage` / `Use`):

| Catalog | Full (`>= 150`) | Compact (`100–149`) | Micro (`< 100`) |
| --- | ---: | ---: | ---: |
| Nine views today (`01`–`09`) | 145 cells | **101 cells** (overflows 100) | 66 cells (`Ovr`, `Rnrs`, `P&Q`, `Prf`) |
| Ten views with `10 Usage` | **158 cells** (overflows 150) | **110 cells** (overflows 100–109) | 73 cells |

Visually, Bryan's screenshot outlines the `01 OVERVIEW … 09 Footprint` strip sitting directly under the 8-tab Admin Center bar (`1 Config … 8 Updates`) and its description, creating two competing tab strips and duplicating `Overview` (`Statistics · Overview` + `01 OVERVIEW`).

**Cancel-key dismissal leak (`test_statistics_view_number_select.py:108-124`):**

Today, pressing `0` then `Esc` or `q` clears `_pending_view_select` and lets `Esc`/`q` bubble straight to `ConfigCenterModal`, closing the entire Admin Center when the user only meant to back out of view selection.

**Missing session state (`config_center_catalog.py:53-135`, `config_center_session.py:129-141`):**

Verified directly in `config_center_catalog.py`: all seven other Admin Center panes (`config`, `logs`, `machines`, `procs`, `projects`, `tools`, `updates`) receive session state from `AdminCenterSessionState`. `_statistics_pane_factory()` passes only `id="statistics", keymaps=keymaps`, so closing and reopening Admin Center always resets Statistics to `overview` and loses view history.

### Task and scope boundaries

**Task:** `~/bob/sase.md#^stats-fuzzy-views` (*Migrate "Statistics" sub-tabs to fuzzy view selector!*)

**Unblocks:** `~/bob/sase.md#^usage-stats-view` (*Add new "Usage" view to "Statistics" sub-tab!*)

- **Admin Center outer tabs (`1`–`8`):** Untouched. Bare `5` from Statistics continues opening Admin Center **Projects** (distinct from Statistics → **Projects**). Do not merge outer tabs and inner Statistics views into one picker.
- **Dependent task `^usage-stats-view`:** Out of scope for this task. Adding `Usage`, its trend graph, provider drilldown, and `sase stats usage` CLI stays on `^usage-stats-view` — which becomes a single `StatisticsViewSpec` append (automatically claiming empty-query digit `0`) once this ships.
- **Other Admin Center panes (`ConfigHubPane` `01`–`07`, `ToolRunsPane` 3 views):** Out of scope per `decisions:corpus-before-mechanism`; neither overflows today.

## Design alternatives compared

A naive replacement — swapping the strip for a plain typing-only filter modal like `StatisticsMacroPickerModal` — would fail Bryan's explicit constraint (*"switch views with a minimal number of key presses"*): four of the ten views start with **`P`** (`Projects`, `Providers`, `Plans & Questions`, `Perf`), turning 2-key jumps (`04`) into 4-key queries (`v pv ⏎`), while dropping the strip removes passive position awareness (`1/9`) and one-click mouse stepping.

| Option | Keys: Adjacent / Last / Known / Named | Scales Past 10 Views? | Layout & Key Isolation | Verdict |
| --- | --- | --- | --- | --- |
| A. Reflow or scroll `PanelTabStrip` | 1 / — / 2 (1–9 only) / — | **No** (hard 1-digit cap + hidden/cryptic tabs) | Keeps redundant strip row | **Reject** — fails to unblock `Usage` |
| B. Direct bare `1`–`9` (no prefix) | 1 / — / 1 / — | **No**; steals Admin Center `1`–`8` tabs | Breaks `test_bare_digit_keeps_switching_admin_center_tabs` | **Reject** — incompatible with Admin Center |
| C. `NodeFinderModal` HINTS-first + `/` SEARCH | 1 / 2 / 2 / 4–5 | Breaks past 10 (`a`–`z` hints collide with letter search) | Two-step `Esc`; `j`/`k`/`q` conflict with typing | **Reject** — over-engineered and self-contradictory for ~10 named items |
| D. Pure typing-first fuzzy modal + `↩ Last` (no digits) | 1 / 2 / 3–4 / 3–4 | **Yes** | Clean `ModalScreen`; reclaims 1 row | **Runner-up** — adds +1/+2 keypresses vs. today's `04`/`08` |
| E. Inline expandable bar or left sidebar | 1 / — / 3–4 / 3–4 | Yes | **High risk** (shifts tiles/tables; fights `ConfigCenterModal` priority `Tab`/`q`/`1`–`9`) | **Reject** — degrades dashboard geometry |
| **F. Hybrid search-focused modal + empty-query `1`–`9` (`0` for #10) + `↩ Last` + MRU *(Recommended)*** | **1 / 2 / 2 / 3–4** | **Yes** (infinite; #11+ searchable with blank gutter) | Complete `ModalScreen` isolation; reclaims 1 row | **Recommended** — strictly dominates on keypress count, discoverability, and scale |

### How the three researcher proposals were reconciled

**Governing decisions:** `decisions:rust-core-required`, `decisions:corpus-before-mechanism`, `decisions:project-labels-never-keys`

**Consolidated from:** `cdx` (`statistics_fuzzy_view_selector__cdx.md`), `grk` (`statistics_fuzzy_view_selector__grk.md`), `gem` (`statistics_fuzzy_view_selector__gem.md`), plus lead codebase verification against `sase_core_rs.fuzzy_match` and `src/sase/ace/tui/`.

The three independent reports agreed strongly on the verdict (**build now**), removing `#statistics-views`, keeping `[` / `]` and Overview tile clicks, using `sase.core.fuzzy_facade.fuzzy_match` (no `sase-core` change), avoiding auto-accept on unique fuzzy matches, and shipping without a feature flag. Lead verification resolved five substantive disagreements:

| Disagreement | Positions (`cdx` / `grk` / `gem`) | Lead Verification & Resolution |
| --- | --- | --- |
| **Modal mode & digit shortcuts** | `cdx`: Search-focused + empty-query `1`–`9` (future `0`).<br>`grk`: `NodeFinderModal` HINTS-first; `/` or letter enters SEARCH.<br>`gem`: Pure search-focused + `↩ Last` row + MRU; drops digits. | **Adopt `cdx` + `gem` hybrid; reject `grk` HINTS-first.** Verified internal contradiction in `grk`: binding `j`/`k`/`q` in HINTS collides with "letter enters SEARCH" (typing `q` closes instead of finding *Plans & Questions*), and `a`–`z` overflow hints break letter search entirely. Meanwhile, `cdx`'s empty-query digits add zero friction to fuzzy typing while preventing a +1/+2 keystroke regression on known views; combining them with `gem`'s `↩ Last` row + MRU delivers minimal keypresses for every access pattern. |
| **Primary opener keymap** | `cdx`: Keep `"0"`.<br>`grk`: `"0,v"`.<br>`gem`: Change `"0"` → `"v"`. | **Default `select_view: "v,0"` + keep `jump_to_entry: "apostrophe"`.** Lead check of `config_center_modal.py:106,562-566` caught a severe trap in `gem`'s `"v"`-only proposal: `ConfigCenterModal` binds `0` to `action_focus_center_tab(0)` (silent no-op), so habitual `04` would silently swallow `0` and yank the user out of Statistics into **`4 Procs`**! Binding `"v,0"` advertises the clean mnemonic `v` in the header pill (`split_key_alternatives()[0]`) while keeping `0` safe and functional. |
| **Fuzzy search fields & precision** | `cdx`: Label only + exact ID/alias fallback.<br>`grk`: Unrestricted `fuzzy_match` on label, compact/micro, `cli_name`, description.<br>`gem`: Multi-field with `tier <= 2` on descriptions; unrestricted on keywords/groupings. | **Empirical probe via `uv run python` against `sase_core_rs.fuzzy_match`:** Unrestricted description matching (`grk`) makes `"cold"` falsely match 5 wrong views and `"quota"` match `Overview`. Unrestricted keyword matching (`gem`) makes `"pj"` drag in `Macros` (`project` grouping) and `"pv"` drag in `Perf` (`provider` grouping). **Resolution:** `len(q) == 1` searches `label` only; `len(q) >= 2` allows all tiers on `label` and caps **both** keywords/groupings and descriptions at **`tier <= 2`**. |
| **Glyphs & header chrome** | `cdx`: `0 View Overview ▾`, drops `Statistics`.<br>`grk`: `Statistics · Overview ▾`.<br>`gem`: `Statistics ▸ [ v ] ◆ Overview ▾ ◀ 1/10 ▶`, left-aligned caption, 10 view glyphs. | **Adopt `gem`'s header pill + pager + left spine, fixing one glyph defect.** Lead `rich.cells.cell_len()` probe caught that `gem`'s `⚡` (U+26A1) for `Activity` is **`cell_len == 2`** (East Asian Wide color emoji), which misaligns every column in the picker. Replaced with monochrome 1-cell **`✦`** (U+2726); all 10 glyphs are verified `cell_len == 1`. |
| **Command Palette entry** | `grk`: Add `Go to Statistics view…` active inside Statistics.<br>`gem`: Defer direct jumps.<br>`cdx`: Not needed. | **Defer (`gem`/`cdx`).** Verified in `actions/_base_commands.py`: `;` Command Palette is an app-level action runnable only from top-level tabs, not while `ConfigCenterModal` is active, so `grk`'s in-pane command is infeasible as written. |

## Critique of the plan and justified requirement adjustments

**Is migrating Statistics sub-tabs to a fuzzy view selector a good idea?** **Yes.** The one-line task in `~/bob/sase.md` identifies the exact pain point (confirmed by the red-boxed screenshot) and the right destination family, while leaving interaction details intentionally open. The nine explicit requirement adjustments below make the feature intuitive, reliable, and fast without regressions:

1. **Hybrid search-focused modal with [empty-query `1`–`9` (future `0`) instant jumps](#keypress-cost-and-resolution).** Opening with `FilterInput` focused means users never toggle modes to type, while empty-query digit handling preserves 2-key muscle memory (`04`, `v4`, `'4`) and avoids renumbering when `Usage` claims `0`. Views #11+ remain first-class searchable with a blank shortcut gutter.
2. **Rebind `select_view` default from `"0"` to `"v,0"`, keep `'` (`jump_to_entry`), never bind `/`.** Keeps the existing config key name (`ace.keymaps.statistics.select_view`), advertises mnemonic `v` alongside `t`/`p`/`g`/`m`/`c`/`r`, prevents habitual `04` from jumping to `4 Procs`, aligns `'` with every other Admin Center pane, and leaves `/` free for Footprint's `find_feature`.
3. **Preserve `[` / `]` neighbor cycling and Overview tile click-through.** One-key adjacent cycling remains the fastest move between neighbors; all view transitions route through `_set_view()`.
4. **Replace `#statistics-views` with a clickable header pill (`[ v ] ◆ Overview ▾`) and neighbor pager (`◀ 1/9 ▶`), left-aligning `#statistics-description`.** Reclaims one full vertical row at every terminal width while preserving ambient position (`i/N`) and 1-click mouse navigation.
5. **Do not auto-accept unique fuzzy matches.** Empirically, only `m` (`Macros`) and `q` (`Plans & Questions`) are unique at 1 character across 10 views; auto-closing mid-word leaks trailing keystrokes (`a`, `c`, `r`) straight onto `StatisticsPane` (opening custom range or triggering Footprint review actions), and adding future views silently alters trigger timing. Require explicit `Enter` / click for typed queries; only unambiguous empty-query digits and `''` auto-commit.
6. **Do not copy two defects from existing Statistics pickers.** Both `statistics_macro_picker_modal.py:24-41` and `statistics_footprint_finder_modal.py:21-39` hijack `j`, `k`, and `q` inside `FilterInput` (making it impossible to type *Projects*, *Questions*, or *skills*, with `q` closing the modal!) and use plain substring matching. Follow `ExistingDefinitionFinderModal` / `CommandPaletteModal`: every printable character filters, `Up`/`Down`/`Ctrl+P`/`Ctrl+N`/`Tab`/`Shift+Tab` move the highlight, `Enter` accepts, and `Esc` cancels only the picker.
7. **Remove dead strip-only `compact_label` / `micro_label` fields (`VIEW_COMPACT_LABELS`, `VIEW_MICRO_LABELS`); add [1-cell `glyph` and `keywords`](#view-catalog) to `StatisticsViewSpec`.** Verified no callers outside `statistics_pane_layout.py` and strip tests use `VIEW_COMPACT_LABELS` / `VIEW_MICRO_LABELS`. Keep `compact_description` (used by both `_StatisticsDescription` and picker rows).
8. **No feature flag and no cross-pane abstraction; fix the [latent `_set_view()` scope-reuse bug](#reliability-and-performance-guarantees).** Per `sase/memory/sase_flags.md`, this is a complete pane chrome replacement rather than a deprecated caller API — do not maintain dual strips or duplicate visual snapshot matrices. Per `decisions:corpus-before-mechanism`, build one clean Statistics picker rather than a generic Admin Center framework. Fix `statistics_pane_actions_views.py:391-394` so cross-view composite reuse checks `_result_matches_selection()` alongside `_result_paints_view()` and updates `_painted_identity`.
9. **Add `StatisticsSessionState` (`active_view`, `previous_view`, bounded `mru_views`) to `AdminCenterSessionState`.** Closing and reopening Admin Center within a running ACE process resumes the last Statistics view and keeps the `↩ Last` return row and MRU tie-breaking warm.

The [last-view diagram](#figure-last-view) shows how the proposed `↩ Last` row would still let you switch between two views after reopening Admin Center in the same session.

<div id="figure-last-view">

```mermaid
---
title: "What does Last do in the proposed picker?"
accTitle: "First use and return behavior in Statistics"
accDescr: "With the filter empty and the default keys, the first open highlights Overview. After a switch, Last points to the previous view, even across Admin Center reopens in the same session."
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 22
    wrappingWidth: 240
---
flowchart TD
  OPEN["`**Open with apostrophe**<br/>Keep the filter empty`"]
  HISTORY{{"`**Previous view available?**`"}}
  FIRST["`**No Last row**<br/>Overview highlighted`"]
  LAST["`**Last highlighted**<br/>Kept across reopens`"]
  STAY["`**Stay on Overview**<br/>No view change`"]
  CANCEL["`**Cancel**<br/>Close the picker`"]
  SWAP["`**Return to previous view**<br/>View you left becomes Last`"]
  OPEN -.-> HISTORY
  HISTORY -.->|No| FIRST
  HISTORY -.->|Yes| LAST
  FIRST -.->|Enter| STAY
  FIRST -.->|Repeat apostrophe| CANCEL
  LAST -.->|"Enter or<br/>repeat apostrophe"| SWAP
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class OPEN,FIRST,LAST focus
  class HISTORY decision
  class STAY,CANCEL,SWAP outcome
  class OPEN,HISTORY,FIRST,LAST,STAY,CANCEL,SWAP proposed
```

_With the default keys, a second apostrophe cancels on first use and returns to the previous view once one exists._

</div>

## Recommended solution

### Before and after architecture

Remove `#statistics-views` (`PanelTabStrip`). Upgrade `#statistics-heading` to `Statistics  ▸  [ v ] ◆ Overview ▾   ◀ 1/9 ▶` with right-aligned freshness status, and left-align `#statistics-description` directly beneath it.

```mermaid
---
title: "How does Statistics view switching change?"
accTitle: "Statistics view switching before and after"
accDescr: "Compares today's 9-tab PanelTabStrip and single-digit chord with the proposed header pill, fuzzy modal, Rust matcher, and session state."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 14
    wrappingWidth: 240
---
flowchart TB
  subgraph TODAY["Today: capped at 9 views"]
    direction TB
    T_STRIP["`**PanelTabStrip**<br/>145 cols, 01-09 tabs`"]
    T_CHORD["`**0N / 'N prefix**<br/>1-digit on_key; Esc leaks`"]
    T_PANE["`**StatisticsPane**<br/>Resets on modal close`"]
    T_STRIP -->|"click tab"| T_PANE
    T_CHORD -->|"1-9 only"| T_PANE
  end
  subgraph PROPOSED["Proposed: scales past 10 views"]
    direction TB
    P_PILL["`**Header pill and pager**<br/>v/0 View + 1/N clicks`"]
    P_MODAL["`**StatisticsViewPickerModal**<br/>Empty-query 1-9 + fuzzy`"]
    P_CORE["`**sase_core_rs.fuzzy_match**<br/>Existing Rust binding`"]
    P_STATE["`**StatisticsSessionState**<br/>Active, last, and MRU`"]
    P_PILL -.->|"v, 0, ', or click"| P_MODAL
    P_MODAL -.->|"rank queries"| P_CORE
    P_MODAL -.->|"commit via _set_view"| P_STATE
  end
  TODAY ~~~ PROPOSED
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class T_STRIP,T_CHORD risk
  class T_PANE,P_CORE focus
  class P_PILL,P_MODAL,P_STATE outcome
  class P_PILL proposed
  class P_MODAL proposed
  class P_STATE proposed
  style TODAY fill:none,stroke:#C0392B
  style PROPOSED fill:none,stroke:#2E7D4F
```

*Caption: Removing the 145-cell `PanelTabStrip` and single-digit `on_key` prefix replaces them with a clickable header pill, `StatisticsViewPickerModal`, the existing `sase_core_rs.fuzzy_match` binding, and `StatisticsSessionState`, unblocking `Usage` (view #10) and preserving view history across modal reopens. (PDF render verified: 611 × 908 px, 98.3% fit.)*

### Statistics pane header

**Before (4 rows above tiles; duplicated active view name; overflows at 10 views):**

```text
Statistics · Overview                                                                      updated 10:32:55
     01 OVERVIEW │ 02 Runners │ 03 Projects │ 04 Providers │ 05 Activity │ 06 Macros │ 07 Plans & Questions │ 08 Perf │ 09 Footprint
                   › Scan run volume and outcomes, commits, plans, questions, and trends at a glance.
[ t/T ] Range Last 7 days · 2026-12-10 10:32 EST - 2026-12-17 10:32 EST                 [ p/P ] Project ■ sase
```

**After (3 rows above tiles; unified left spine; fits longest label + 10 views + status in 69 cells):**

```text
Statistics  ▸  [ v ] ◆ Overview ▾   ◀ 1/9 ▶                                                updated 10:32:55
› Scan run volume and outcomes, commits, plans, questions, and trends at a glance.
[ t/T ] Range Last 7 days · 2026-12-10 10:32 EST - 2026-12-17 10:32 EST                 [ p/P ] Project ■ sase
```

**Header widget structure & responsive rules:**

- `#statistics-heading` (`Horizontal`, height `1`) holds four non-focusable `Static` widgets:
  1. `#statistics-brand`: `Statistics  ▸` (`bold #FF87D7` + dim `▸`; hidden when pane width `< 68` cells so the active view label never truncates).
  2. `#statistics-view-trigger`: reverse bold `#FF87D7` keycap showing the **primary** configured `select_view` alternative (` v `; omitted cleanly if `select_view` is `unbound`), followed by `#FF87D7` view glyph, bold high-contrast view label, and `#FF87D7` chevron `▾`. Hover tint `#29293A`; click opens the picker; tooltip shows all effective openers (`Switch view (v / 0 / ') · [ / ] cycle`).
  3. `#statistics-view-pager`: `◀ 1/9 ▶` (`#888888`, hover brightens arrows). Clicking `◀` calls `action_prev_view()`, clicking `▶` calls `action_next_view()`, clicking the count opens the picker. Below `80` cells, drops arrows to `1/9`.
  4. `#statistics-status`: unchanged right-aligned status (`updated HH:MM:SS`, `refreshing…`, `stale · HH:MM:SS`, `load failed`). When tight, shorten healthy `updated HH:MM:SS` before truncating the active view label or error state.
- `#statistics-description`: keeps `_StatisticsDescription` width-aware full/compact switching, changed from `text-align: center` to `text-align: left` so header, caption, scope bar, tiles, and body share one left axis.
- `#statistics-hints` footer:
  - Standard views: **`v / 0 view   [ / ] cycle   c custom range   Ctrl+D/U scroll   r refresh   ? help`** (using effective keys; omits empty keys if unbound).
  - Footprint view: lead with **`v / 0 view   [ / ] cycle`** ahead of the existing `t range   g lens   a actor   j/k rows   …   / find` hints so the view opener remains visible when `/` means find-feature.

### Statistics view picker

`StatisticsViewPickerModal`

Positioned **upper-center** (`align: center top; padding-top: 4;` — sitting organically where the eye already scans for view selection while keeping the live dashboard visible underneath), styled with a crisp `round #FF87D7` border (`border-title-align: center`, `border-subtitle-align: center`, echoing `DeckPickerModal`), width `84` (`max-width: 92%`, `height: auto`, `max-height: 82%`).

**State 1 — Empty Query (Opened from `Overview`, after visiting `Providers`)**

```text
╭────────────────────────── ✦ Statistics Views ✦ ──────────────────────────╮
│  ❯ Filter views or metrics…                                      9 / 9   │
│ ──────────────────────────────────────────────────────────────────────── │
│ ▌ '  ↩  ◈ Providers          Compare model usage, success, & runtime last│
│ ──────────────────────────────────────────────────────────────────────── │
│      1  ◆ Overview           Scan run outcomes, work totals, & trends  ● │
│      2  ≡ Runners            Track occupancy, peaks, idle time, & limits │
│      3  ◫ Projects           Compare output, models, code, & runs        │
│      4  ◈ Providers          Compare model usage, success, & runtime     │
│      5  ✦ Activity           See top skills, memories, and workspaces    │
│      6  # Macros             Explore Macro usage, pairings, and focus    │
│      7  ? Plans & Questions  Review plan outcomes, epic shape, & quest…  │
│      8  ◔ Perf               Assess responsiveness, latency, & health    │
│      9  ◎ Footprint          Review feature usage and coverage           │
╰── 1-9 jump · type to filter · ⏎ select · '' last · ↑↓/tab move · esc ────╯
```

**State 2 — Active Fuzzy Filter (e.g., query `pro` from `Projects`, or `xprompt`)**

Typing hides the `↩ Last` row, divider, and digit gutter so only ranked matches appear; active `Projects` is demoted on ties so `Providers` rises to #1; matched characters glow in **`bold #FFD700`** via `append_highlighted`, and keyword/grouping hits display a muted source tag (`· provider`, `· project`, `· xprompts`):

```text
╭────────────────────────── ✦ Statistics Views ✦ ──────────────────────────╮
│  ❯ pro▏                                                          4 / 9   │
│ ──────────────────────────────────────────────────────────────────────── │
│ ▌       ◈ Providers          Compare model usage, success, & runtime     │
│         ◫ Projects           Compare output, models, code, & runs      ● │
│         ◔ Perf               Assess responsiveness, latency…  · provider │
│         # Macros             Explore Macro usage, pairings…    · project │
╰─────── type to filter · ⏎ select · ↑↓/^n^p/tab move · esc close ─────────╯
```

**Visual craft invariants:**

- **Focused row vs. current view:** Highlight uses `border-left: thick #FF87D7` + subtle `#FF87D7 14%` tint (matching `DeckPickerModal .deck-picker-row.focused`, avoiding Textual's solid-blue default `OptionList` bar) and a visible `▌` / `›` indicator. Current view carries an independent `#FF87D7` `●` marker so active vs. highlighted stays legible in light themes, dark themes, and monochrome output.
- **First open (`previous_view is None`):** Omit the `↩ Last` row and divider; pre-highlight the active view (`Overview`) so accidental `v ⏎` is a harmless no-op.
- **Zero matches:** Show one calm disabled row (`No Statistics views match ‘xyz’ · Backspace to edit or Esc to close`), clear highlight, and ignore `Enter`. Escape Rich markup by building every row and echoed query with `Rich.Text(..., style=...)` so literal `[` never parses as markup.
- **Narrow / short viewports:** Below `72` modal width, drop the description column (keep `digit + glyph + label + ● / match tag`) so names never truncate. Below `18` terminal rows, keep header/input/list scrollable with `scrollbar-gutter: stable` and trim the border subtitle ladder (as in `DeckPickerModal._build_deck_picker_legend`).
- **Mouse ergonomics:** Clicking any row commits immediately; clicking the dimmed backdrop outside the modal container dismisses cleanly (`None`).

## Keypress cost and resolution

Counts start with `StatisticsPane` focused and include every key event (including `Enter`):

| Intent | Input | Keys | Result |
| --- | --- | ---: | --- |
| Adjacent view | `]` or `[` | **1** | Wraps in `VIEW_ORDER` |
| Return to previous view | `v ⏎`, `0 ⏎`, or `''` | **2** | Instant ping-pong via `↩ Last` row |
| Memorized view (`1`–`9`) | `04`, `v4`, or `'4` | **2** | Direct jump to `Providers` (empty query) |
| Future `Usage` (view #10) | `00`, `v0`, `'0`, or `v u ⏎` | **2** or **3** | Once `Usage` claims slot `0` (stays open today) |
| View by unique letter or MRU `P`-view | `v m ⏎`, `v q ⏎`, `v f ⏎`, `v p ⏎` | **3** | Ranked #1 via Rust fuzzy + MRU |
| Disambiguated `P`-view | `v pj ⏎`, `v pv ⏎`, `v pl ⏎`, `v pf ⏎` | **4** | Pure single match on initials |
| Metric / alias concept search | `v xprompt ⏎`, `v latency ⏎`, `v p95 ⏎` | varies | `Macros`, `Perf`, `Perf` (#1 exact) |
| Cancel picker | `v Esc` or `0 Esc` | **2** | Closes **only** the picker; restores `StatisticsPane` focus |

```mermaid
---
title: "How does a keypress resolve inside the view picker?"
accTitle: "Keypress resolution in StatisticsViewPickerModal"
accDescr: "Decision tree showing escape, list movement, empty-query digit and back jumps, and Rust fuzzy filtering inside the view picker."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 14
    wrappingWidth: 240
---
flowchart TD
  OPEN["`**Open picker**<br/>v, 0, ', or header click`"]
  Q_KEY{{"`**Which key arrives?**`"}}
  Q_EMPTY{{"`**Empty query & idle?**`"}}
  NAV["`**Cancel or move**<br/>Esc closes; arrows/Tab move`"]
  FAST["`**2-key instant jump**<br/>1-9 view; '' previous view`"]
  FILTER["`**Rust fuzzy filter**<br/>Types text incl. j, k, q`"]
  COMMIT["`**Commit via _set_view**<br/>Update MRU and load`"]
  OPEN -->|"input focused"| Q_KEY
  Q_KEY -->|"Esc or nav"| NAV
  Q_KEY -->|"Enter or click"| COMMIT
  Q_KEY -->|"1-9, 0, or '"| Q_EMPTY
  Q_KEY -->|"letter or paste"| FILTER
  Q_EMPTY -->|"Yes"| FAST
  Q_EMPTY -->|"No"| FILTER
  FAST -->|"assigned target"| COMMIT
  FILTER ==>|"Enter or click"| COMMIT
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class OPEN,NAV,FILTER focus
  class Q_KEY,Q_EMPTY decision
  class FAST,COMMIT outcome
```

*Caption: Any arriving path into `Commit via _set_view` completes the switch. With `FilterInput` focused on open, empty-query digits `1`–`9` (and future `0`) or repeat `'` jump in 2 keys, unassigned `0` stays open today, and any typed character filters via `sase_core_rs.fuzzy_match` without hijacking `j`, `k`, or `q`. (PDF render verified: 793 × 910 px, 82.3% fit.)*

### Textual key ordering and burst safety

Codex's isolated Textual 8.0.1 timing probe uncovered three real event-ordering races under rapid key bursts (`04`, `0p4`, `0402`, `c0'`) and verified an **80/80 passing** mitigation pattern:

1. **Await modal mount on opener (`action_select_view` / `action_jump_to_entry`):** Make `select_view` and `jump_to_entry` priority bindings only when `StatisticsPane` itself owns focus (never while `#statistics-custom-range` is focused), and `await self.app.push_screen(modal, on_picked)` so a queued `4` in `04` lands on the picker rather than falling through to `ConfigCenterModal`'s `4 Procs` binding. Likewise, `action_custom_range` should focus `#statistics-custom-range` synchronously (`screen.set_focus(...)`) so `c0'` types `0'` into the range editor.
2. **Prevent priority digits from overtaking queued letters (`0p4`):** Inside `StatisticsViewPickerModal`, declare digit shortcuts on the modal and override `FilterInput.check_consume_key()` so a digit yields to the modal **only** when `not self.value and self.message_queue_size == 0` (and never during paste):

   ```python
   def check_consume_key(self, key: str, character: str | None) -> bool:
       if key in _DIGIT_KEYS and not self.value and self.message_queue_size == 0:
           return False  # Let modal's empty-query shortcut handle it.
       return super().check_consume_key(key, character)
   ```

   Pair this with an in-order fallback check in `on_key` when `message_queue_size > 0` (checking the live `self.value` when the key actually arrives in order). If a digit arrives while `self.value` is non-empty (e.g., `p95`, `p50`, `0p4`), it inserts as normal query text.
3. **Repeat `jump_to_entry` (`''`) back-jump rule:** Check repeat `jump_to_entry` only when `self.value == ""` and the configured key is non-alphanumeric (default `apostrophe`), so remapping `jump_to_entry` to a letter never blocks typing that letter. When `previous_view` exists, `''` jumps directly to `previous_view`; when `previous_view is None`, `''` cancels cleanly (`None`), preserving existing `test_repeated_jump_key_cancels_armed_selection` behavior!
4. **Synchronous reconciliation & single guarded dismissal:** Before `Up`/`Down`/`Ctrl+P`/`Ctrl+N`/`Tab`/`Shift+Tab`/`Enter`, synchronously reconcile visible rows if `input.value != last_applied_query` (ignoring delayed `Input.Changed` for the same query so manual highlight moves aren't clobbered). Keep `Tab`/`Shift+Tab` local to the picker (`priority=True`). Never commit on `OptionHighlighted`. Guard dismissal with `self._dismissed` so a double-Enter or click+Enter race cannot pop `ConfigCenterModal`.
5. **Pin digits to view IDs, never filtered row indices:** Maintain an explicit TUI-side mapping (`_VIEW_SHORTCUT_DIGITS: dict[StatisticsView, str]`) mapping the 9 current views to `"1"`–`"9"` (and `"usage": "0"` once `Usage` lands). Never compute shortcuts from filtered list indices. Validate any selected `Option.id` against current visible options.

The [queued-digits diagram](#figure-queued-digits) traces both paths to the live filter check, showing why a queued `p` would take effect before `4`.

<div id="figure-queued-digits">

```mermaid
---
title: "Proposed picker: why do 04 and 0p4 differ?"
accTitle: "Rapid digit handling in the proposed Statistics picker"
accDescr: "After the picker mounts, a typed 4 waits behind queued input. An empty filter selects Providers. An earlier p makes the query p4."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 28
    wrappingWidth: 260
---
flowchart TD
  OPEN["`**0 opens the picker**<br/>Wait for it to mount`"]
  QUEUE{{"`**Earlier input queued?**`"}}
  APPLY["`**Process keys in order**<br/>Apply any pending p first`"]
  EMPTY{{"`**Is the filter empty?**`"}}
  JUMP["`**04 opens Providers**<br/>4 is a shortcut`"]
  TYPE["`**0p4 leaves p4**<br/>4 is filter text`"]
  OPEN -.->|When 4 arrives| QUEUE
  QUEUE -.->|Yes| APPLY
  QUEUE -.->|No, check now| EMPTY
  APPLY -.->|Check live text| EMPTY
  EMPTY -.->|Yes| JUMP
  EMPTY -.->|No, it contains p| TYPE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class OPEN,APPLY focus
  class QUEUE,EMPTY decision
  class JUMP,TYPE outcome
  class OPEN,QUEUE,APPLY,EMPTY,JUMP,TYPE proposed
```

_After the picker opens, 04 selects Providers, while the p in 0p4 makes the final 4 part of the query._

</div>

## Multi-field Rust fuzzy search and catalog extensions

### View catalog

**`StatisticsViewSpec` Extensions (`src/sase/stats/registry.py`)**

Add `glyph: str` (verified `cell_len == 1` monochrome symbols) and `keywords: tuple[str, ...] = ()` to `StatisticsViewSpec`; remove dead strip-only `compact_label`, `micro_label`, `VIEW_COMPACT_LABELS`, and `VIEW_MICRO_LABELS`.

| Slot | View ID | Glyph (`cell_len=1`) | Label | `cli_name` | Curated Search Keywords (+ auto-indexed `spec.groupings`) |
| :---: | --- | :---: | --- | --- | --- |
| `1` | `overview` | `◆` | Overview | `overview` | `home`, `summary`, `dashboard`, `trends` |
| `2` | `runners` | `≡` | Runners | `runner` | `concurrency`, `occupancy`, `slots`, `idle`, `peaks`, `limits` |
| `3` | `projects` | `◫` | Projects | `project` | `repos`, `commits`, `code`, `languages`, `patches`, `pace`, `loc` |
| `4` | `providers` | `◈` | Providers | `provider` | `models`, `effort`, `runtime`, `success` |
| `5` | `activity` | `✦` | Activity | `activity` | `skills`, `memories`, `workspaces` |
| `6` | `macros` | `#` | Macros | `macro` | `xprompts`, `workflows`, `pairings`, `refs`, `swarms` |
| `7` | `plans_questions` | `?` | Plans & Questions | `plan` | `plans`, `questions`, `epics`, `tales`, `pq` |
| `8` | `perf` | `◔` | Perf | `perf` | `performance`, `latency`, `stalls`, `hitches`, `p50`, `p95`, `startup`, `telemetry` |
| `9` | `footprint` | `◎` | Footprint | `footprint` | `features`, `unused`, `cold`, `fading`, `coverage`, `lenses`, `review` |
| `0` *(later)* | `usage` | `▲` | Usage | `usage` | `quota`, `limits`, `windows`, `depletion`, `burn` |

*Note: Replacing `gem`'s `⚡` (`U+26A1`, `cell_len=2`) with `✦` (`U+2726`, `cell_len=1`) guarantees uniform 1-cell glyph alignment across all rows in Fira Code / DejaVu / Noto Emoji.*

### Pure ranking algorithm

`src/sase/ace/tui/modals/statistics_view_picker_model.py`

Keep all ranking logic pure and Textual-free, delegating to `sase.core.fuzzy_facade.fuzzy_match` (`sase_core_rs`, ~7.5 µs median / 16.4 µs p95 per 10-view pass — synchronous with zero debounce or worker overhead):

1. **Empty query (`q == ""`):** Return views in canonical `VIEW_ORDER` (no scoring). Prepend the `↩ Last` return row when `previous_view` is valid and `!= current_view`.
2. **Field 0 — `spec.label`:** Always evaluate `fuzzy_match(q, spec.label)` across all tiers (`0..3`, enabling initials `pj`, `pv`, `pl`, `pf`, `pq`). Render returned `runs` directly on `spec.label` via `append_highlighted(..., base_style="bold", match_style="bold #FFD700")` **before** adding padding or badges.
3. **Field 1 — `spec.id`, `spec.cli_name`, `spec.keywords`, and `spec.groupings` (`id` & `label`):** Evaluate **only when `len(q) >= 2`**, requiring **`match.tier <= 2`** (prefix, word-start, or contiguous substring). Store the winning keyword/grouping as `match_tag` for display (`· xprompts`, `· latency`); never highlight alias character runs inside `spec.label`.
4. **Field 2 — `spec.description`:** Evaluate **only when `len(q) >= 2`** (and no Field 0/1 hit), requiring **`match.tier <= 2`**.
5. **Multi-word fallback:** If `q` contains whitespace and no single field matched the full string, split on whitespace and require every token to match via steps 2–4 (e.g., `"proj lang"` → `Projects`, `"foot cold"` → `Footprint`).
6. **Deterministic sort key:**

   ```python
   sort_key = (
       field_rank,              # 0=label, 1=id/cli/keyword/grouping, 2=description
       match.tier,              # 0=prefix, 1=word-start, 2=substring, 3=subsequence
       -match.score,            # higher sase_core_rs score wins
       1 if is_current else 0,  # demote already-active view on equal-tier ties
       mru_rank,                # session MRU position (0=most recent, 999=unvisited)
       catalog_index,           # stable VIEW_ORDER tiebreaker
   )
   ```

### Empirically verified outcomes

`sase_core_rs.fuzzy_match`

| Query | Matches Returned (Ordered) | Notes |
| --- | --- | --- |
| `o` / `r` / `a` / `m` / `f` / `q` | Target view #1 (`Overview`, `Runners`, `Activity`, `Macros`, `Footprint`, `Plans & Questions`) | Single-letter queries hit labels only; zero keyword noise |
| `p` (from `Overview`, MRU `providers`) | **Providers**, Projects, Plans & Questions, Perf, Footprint | MRU breaks the 4-way `P` tie in 3 keys (`v p ⏎`) |
| `pro` (from `Projects`) | **Providers**, Projects, Perf (`· provider`), Macros (`· project`) | Active `Projects` demoted; `Providers` is #1 |
| `pj` / `pv` / `pf` / `pq` | **Projects** / **Providers** / **Perf** / **Plans & Questions** (sole match) | `tier <= 2` keyword guard eliminates `Macros`/`Perf` leakage |
| `xprompt` / `latency` / `cold` / `language` / `p95` / `performance` | **Macros** / **Perf** / **Footprint** / **Projects** / **Perf** / **Perf** (sole match) | Zero false prose hits; displays muted `· <term>` tag |
| `usage` (today / after `Usage` lands) | Today: Macros (`· usage`), Providers, Footprint · After: **Usage** (#1, `f0/t0`) | Seamless upgrade when `^usage-stats-view` appends `Usage` |

## Reliability and performance guarantees

- **Single commit funnel (`_set_view()`):** Picker dismissal checks that `StatisticsPane` is still mounted and active, restores pane focus on both commit and cancel, and routes valid non-None choices exclusively through `_set_view()`. Browsing inside the picker fires **zero** view changes, **zero** Footprint view records, and **zero** background reloads (`tui_perf.md` rule 1).
- **Session state (`config_center_session.py`):** Add `StatisticsSessionState(active_view: StatisticsView = "overview", previous_view: StatisticsView | None = None, mru_views: list[StatisticsView] = field(default_factory=list))` with `.record_view(view)` (updates `previous_view` when `view != active_view`, updates `active_view`, moves `view` to front of bounded `mru_views`). Filters, range, grouping, and Footprint state continue resetting on modal close; pass `session_state=modal._session_state.statistics` from `_statistics_pane_factory()`.
- **Preserved invariants:** Project labels keep resolving through `project_display_snapshot` (`decisions:project-labels-never-keys`); `validated_statistics_view("xprompts")` migration stays intact; custom-range input retains focus ownership (`c0v'` types into the range box); Footprint review actions (`k`/`l`/`x`/`u`/`F`/`/`) never fire while the picker is open.
- **Latent `_set_view()` bug fix (`statistics_pane_actions_views.py:391-394`):** Currently `_set_view()` checks only `self._result_paints_view(self._last_result, resolved)`. Switching `overview → providers` while a range change (`7d → 30d`) is still loading wrongly skips reloading and paints `7d` data under a `30d` header without updating `_painted_identity`. Fix by requiring **both** `self._result_matches_selection(self._last_result)` and `self._result_paints_view(self._last_result, resolved)` for cache reuse, updating `self._painted_identity = self._selection_identity()` when reusing, and immediately painting loading when incompatible.

The [range-change diagram](#figure-range-change) traces how the proposed check would prevent Providers from showing seven days of data under a 30-day heading.

<div id="figure-range-change">

```mermaid
---
title: "Can Providers reuse the cached result?"
accTitle: "Switching from Overview to Providers during a range change"
accDescr: "Today, a cached result can show seven days under a 30-day heading. The proposal requires both a matching selection and support for Providers."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 10
    wrappingWidth: 210
---
flowchart TB
  subgraph NEW["Proposed fix"]
    direction TB
    NEWVIEW["`**Switch to Providers**<br/>From Overview`"]
    BOTH{{"`**Selection matches<br/>and view covered?**`"}}
    WAIT["`**Show loading**<br/>Skip old data`"]
    REUSE["`**Reuse data**<br/>Record selection`"]
    NEWVIEW -.->|Check cached result| BOTH
    BOTH -.->|"No, 7 days<br/>instead of 30"| WAIT
    BOTH -.->|"Yes, both<br/>checks pass"| REUSE
  end
  subgraph OLD["Today"]
    direction TB
    OLDVIEW["`**Switch to Providers**<br/>From Overview`"]
    OLDTEST["`**Check view only**<br/>Providers covered`"]
    STALE["`**Wrong range**<br/>7 days shown<br/>under 30 days`"]
    OLDVIEW -->|Loading 30 days| OLDTEST
    OLDTEST -->|Reuse 7 days| STALE
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class OLDVIEW,NEWVIEW,BOTH focus
  class OLDTEST,STALE risk
  class WAIT,REUSE outcome
  class NEWVIEW,BOTH,WAIT,REUSE proposed
  style OLD fill:none,stroke:#C0392B
  style NEW fill:none,stroke:#2E7D4F
```

_The proposed fix reuses data only when it matches the selection and covers the requested view. Otherwise the pane shows loading._

</div>

## Open questions with recommended defaults

For `research.72.plan`

| # | Open Question | Recommended Default | Alternative & Trade-off |
| --- | --- | --- | --- |
| 1 | Default value of `ace.keymaps.statistics.select_view` | **`"v,0"`** (pill displays primary `v`; both `v` and `0` work; `'` stays `jump_to_entry`) | `"0"` avoids touching `default_config.yml` but keeps a non-mnemonic relic; `"v"` alone creates the `04` → `4 Procs` muscle-memory trap. |
| 2 | Empty-query digit shortcuts (`1`–`9`, reserving `0` for #10 `Usage`) | **Include** via burst-safe `check_consume_key` + in-order `on_key` guard | Drop digits for completely uniform rows and simpler input code, at the cost of +1/+2 keystrokes on memorized views. |
| 3 | Initial highlight when `previous_view` exists | **Pre-highlight pinned `↩ Last` row** (`v ⏎` / `0 ⏎` / `''` ping-pongs in 2 keys; omit on first open) | Pre-highlight current view row (`DeckPickerModal` style) so `v ⏎` is a no-op and only `''` ping-pongs in 2 keys. |
| 4 | Header brand & pager | **Keep `Statistics ▸` (hide `< 68` cols) + `[ v ] ◆ <View> ▾` pill + clickable `◀ i/N ▶` pager (hide arrows `< 80` cols)** | Omit `Statistics ▸` and `◀ i/N ▶` for a sparser heading, losing passive catalog position and 1-click mouse stepping. |
| 5 | `StatisticsSessionState` persistence across Admin Center close/reopen | **Include** (`active_view`, `previous_view`, bounded `mru_views` in `AdminCenterSessionState`) | Keep Statistics stateless on modal close, losing `↩ Last` and resetting to Overview every reopen. |
| 6 | Remove `compact_label` / `micro_label` from `StatisticsViewSpec` | **Remove** (along with `VIEW_COMPACT_LABELS` / `VIEW_MICRO_LABELS`; keep `compact_description`) | Retain unused fields for backwards compatibility; triggers dead-code/symvision drag when `Usage` lands. |
| 7 | Command Palette direct Statistics view commands | **Defer** to a small follow-up (`ConfigCenterModal(initial_statistics_view=...)`) | Build now — expands blast radius into `ConfigCenterModal` init and `commands/catalog.py` without unblocking `^usage-stats-view`. |

## Implementation blueprint and release gates

### Registry, session state, and pure ranking model

**Phase 1**

- **`src/sase/stats/registry.py`:** Add `glyph: str` (1-cell symbols from [the view catalog](#view-catalog)) and `keywords: tuple[str, ...] = ()` to `StatisticsViewSpec`; remove `compact_label`, `micro_label`, `VIEW_COMPACT_LABELS`, `VIEW_MICRO_LABELS` (and remove their re-exports from `src/sase/ace/tui/modals/statistics_pane_data.py`).
- **`src/sase/ace/tui/modals/config_center_session.py` & `config_center_catalog.py`:** Add `StatisticsSessionState` to `AdminCenterSessionState`; wire `session_state=modal._session_state.statistics` in `_statistics_pane_factory()`.
- **`src/sase/ace/tui/modals/statistics_view_picker_model.py` *(new)*:** Pure ranking module (`RankedStatisticsView`, `PickerEntry`, `rank_statistics_views()`, `build_picker_entries()`, `_VIEW_SHORTCUT_DIGITS`) calling `sase.core.fuzzy_facade.fuzzy_match` with the [tier guards and MRU/active-demotion sort key](#pure-ranking-algorithm).

### `StatisticsViewPickerModal`, header chrome, and `_set_view()` fix

**Phase 2**

- **`src/sase/ace/tui/modals/statistics_view_picker_modal.py` *(new)*:** Upper-center `ModalScreen[StatisticsView | None]` using `FilterInput` (burst-safe `check_consume_key` + in-order `on_key`), non-focus-stealing row list (`_programmatic_highlight` pattern from `ExistingDefinitionFinderModal`), `append_highlighted` gold runs, pinned `↩ Last` row, responsive `< 72` col mode, and click-outside dismissal. Export in `modals/__init__.py`, `modals/__init__.pyi`, and `modals/_export_table.py`.
- **`src/sase/ace/tui/modals/statistics_pane_layout.py`:** Remove `_VIEW_TABS`, `_VIEWS_COMPACT_BELOW_WIDTH`, `_VIEWS_MICRO_BELOW_WIDTH`, and `PanelTabStrip(id="statistics-views")`. Build `#statistics-heading` with `#statistics-brand`, `#statistics-view-trigger`, `#statistics-view-pager`, and `#statistics-status`.
- **`src/sase/ace/tui/modals/statistics_pane.py`, `statistics_pane_actions_views.py`, `statistics_pane_rendering.py`:** Accept `session_state: StatisticsSessionState | None = None`; remove `_pending_view_select`, pending `on_key`, `_on_view_clicked`, and `_view_selection_range_text()`; wire `action_select_view()` / `action_jump_to_entry()` (with awaited `push_screen` mount), header pill/pager clicks, responsive heading breakpoints, and updated footer hints; fix `_set_view()` composite reuse (`_result_matches_selection` + `_painted_identity`).
- **`src/sase/ace/tui/styles.tcss`:** Remove `StatisticsPane #statistics-views`; left-align `#statistics-description`; style `#statistics-brand`, `#statistics-view-trigger`, `#statistics-view-pager` (`#29293A` hover); add `StatisticsViewPickerModal` rules (`align: center top; padding-top: 4;`, `round #FF87D7`, `border-left: thick #FF87D7` focused row).

### Keymaps, help modal, schema, Footprint catalog, docs and verification

**Phase 3**

- **Keymaps & Schema:** Update `select_view` default `"0"` → `"v,0"` in `src/sase/default_config.yml:732` and `src/sase/ace/tui/keymaps/app_keymaps.py:286`; update label `"Select View by Number"` → `"Switch View"` in `src/sase/ace/tui/keymaps/metadata.py:209`; update descriptions in `src/sase/config/sase.schema.json:2858-2865`.
- **Help Modal (`src/sase/ace/tui/modals/statistics_help_modal.py`):** Update `_views_text()` (glyphs + digit shortcuts + active marker) and `_control_value()` for `select_view` and `jump_to_entry`.
- **Docs & Generated Artifacts (`docs_writing.md`):**
  - Update Reference docs: `docs/reference/tui/admin-center.md` (lines 42–43, 185–215), `docs/reference/tui/global-controls.md` (lines 43–56, 258–285), `docs/reference/tui/machines-and-tools.md` (lines 95–104 — also fixes its stale "eight sub-tabs" wording), `docs/contribute/telemetry.md` (lines 265, 329), and `docs/contribute/perf-runbook.md`.
  - Run `just fix` to regenerate `docs/reference/tui/keymaps.md`, `docs/reference/config/{tui,ace-behavior}.md`, and `src/sase/footprint/catalog.jsonl` (registers `view:modal.statistics_view_picker`).
- **Automated Tests:**
  - *New:* `tests/ace/tui/test_statistics_view_picker_model.py` (pure ranking tests: 1-letter label isolation, 4-way `P` MRU tie-break, active-view demotion, `tier <= 2` keyword & description guards, `xprompt`/grouping/multi-word search, synthetic 10th/11th rows, 1-cell glyph invariant).
  - *Rewrite / Extend:* `tests/ace/tui/test_statistics_view_number_select.py` (or replace with `test_statistics_view_picker_modal.py`) covering: `v` / `0` / `'` / header-pill click; `04` / `v4` / `'4` 2-key jumps; `00` stays open today; `v ⏎` and `''` 2-key ping-pong; `j`/`k`/`q`/`p95` typing without moving or closing; `Up`/`Down`/`Ctrl+N`/`Ctrl+P`/`Tab`/`Shift+Tab`; single-`Esc` dismiss leaving Admin Center open; burst tests (`04`, `0402`, `0p4`, `c0'`); custom-range focus guard; remapped/unbound `select_view`; session persistence across modal reopen; `_set_view()` stale-range reload regression test; delayed Projects code / Footprint card completions while picker is open.
  - *Update existing tests:* `tests/ace/tui/_statistics_pane_ui_helpers.py`, `test_statistics_pane_view_navigation.py`, `test_panel_tab_strip_compact.py:209` (replace `layout._VIEW_TABS` import with a local 9-tab fixture), `test_statistics_scope_header.py`, `test_statistics_pane_bindings.py`, and `test_statistics_help_modal.py`.
- **Visual PNG Snapshots (`tui_screenshot.md`):**
  - Regenerate the 5 Statistics PNG suites (`tests/ace/tui/visual/test_ace_png_snapshots_config_center_statistics*.py`) using targeted `just fix-tui-screenshots -- ...`, add dedicated snapshots of `StatisticsViewPickerModal` (empty query with `↩ Last` + filtered query with gold highlights), inspect every golden diff, and prove host-independence with two `just fix-tui-screenshots --check` runs (including `TZ=UTC`).

### Deferred follow-ups explicitly out of scope

1. **`^usage-stats-view`:** Append one `StatisticsViewSpec` (`id="usage"`, `glyph="▲"`, `cli_name="usage"`, `keywords=("quota", "limits", "windows", "depletion", "burn")`) and assign `"usage": "0"` in `_VIEW_SHORTCUT_DIGITS` (updating `00` from no-op to Usage jump).
2. **Fix `j`/`k`/`q` input hijacking & substring matching in `StatisticsMacroPickerModal` and `StatisticsFootprintFinderModal`** (small bug bead so all three Statistics pickers share clean input discipline).
3. **Command Palette direct jumps** (`Statistics: Usage`, `Statistics: Perf`, etc.) once `ConfigCenterModal` accepts `initial_statistics_view`.
4. **Migrating `ConfigHubPane` (`01`–`07`)** only if Config later approaches horizontal overflow.
