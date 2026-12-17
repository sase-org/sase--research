# Replace the Statistics strip with a hints-first view picker

> **Research query:** How should SASE implement `^stats-fuzzy-views` — migrate the
> Admin Center Statistics numbered sub-tabs to a fuzzy view selector that is
> intuitive, reliable, and beautiful, with a minimal number of keypresses? Critique
> the plan. Is it a good idea? Would a different approach be better? Call out
> justified requirement changes, then recommend a solution.
>
> Independent swarm draft · researcher `grk` · 2026-12-17 · sources: `~/bob/sase.md`
> (`^stats-fuzzy-views`, `^usage-stats-view`), the 2026-12-17 Statistics screenshot,
> Statistics pane / registry / keymap / test tree, Node Finder and Statistics picker
> modals, `decisions:rust-core-required`, `decisions:corpus-before-mechanism`,
> `sase/memory/tui_perf.md`, `sase/memory/sase_flags.md`.

## Short answer

**Do this.** The numbered 01–09 strip is already at a hard capacity limit, and the
blocked Usage view cannot land while it remains the design. A typing-first fzf modal
is the wrong shape of "fuzzy." Ship a **Node Finder–style picker**: HINTS by default
so `0` then `3` still jumps in two keys, SEARCH when the user types, `[` / `]` still
cycle, and the strip itself gone.

That is a good idea. The one-line task under-specifies the control. A search-focused
picker would *increase* keypresses for every view Bryan already knows, and it would
eat digit keys into a filter box. The "minimal keypresses" requirement is the
stronger of the two clauses, and it decides the design: **hints first, fuzzy second.**

## Is this a good idea?

Yes. Three independent facts make the current control the wrong one to extend:

1. **Capacity.** Numbered selection is `0` then a digit `1`–`9`. The second digit
   indexes `VIEW_ORDER[n - 1]`. Pressing `0` `0` *re-arms* and never selects a tenth
   view (`test_repeated_zero_prefix_stays_armed_without_selecting_a_view`). Usage is
   explicitly blocked on this task. There is no eleventh slot either.
2. **Width.** The layout already admits the strip does not fit:
   "The full nine-tab line needs about 145 cells with 01-style shortcuts." Compact
   kicks in below 150 columns, micro below 100, with `Ovr` / `Rnrs` / `P&Q` labels.
   The 2026-12-17 screenshot boxes that strip because it is the thing that is
   crowding the pane.
3. **Redundancy.** The heading already reads `Statistics · Overview`. The description
   rail already teaches the active view. The strip is a third copy of the same fact,
   paid for in a full row.

A picker is also the *consistent* SASE control for "choose one named thing from a
small catalog." Node Finder (`"`), the Statistics macro picker (`m`), the Footprint
feature finder (`/`), and the Agents-tab picker already exist. Statistics should
join that family, not invent a fourth matching dialect.

The idea is *not* "replace `[` / `]` with typing." Cycling adjacent views is still
the fastest motion, and it stays.

## What the task actually asks

From `~/bob/sase.md`:

- **In progress:** *Migrate "Statistics" sub-tabs to fuzzy view selector*
  (`sase__stats-fuzzy-views`). "The user should be able to switch views with a
  minimal number of key presses!" The attached screenshot highlights the 01–09
  strip on Overview.
- **Blocked on it:** *Add new "Usage" view to "Statistics" sub-tab*
  (`sase__usage-stats-view`), with a sibling `sase stats usage` command and a
  trend graph. That view is the tenth catalog entry.

The plan is a title plus a keypress constraint plus a screenshot. There is no
keymap, no open/close behavior, no statement about the strip, no CLI scope, and no
flag. The design has to fill those in.

Today's views, in registry order: Overview, Runners, Projects, Providers, Activity,
Macros, Plans & Questions, Perf, Footprint. The CLI currently implements only
`sase stats project`. The registry already has `cli_name` for every view; TUI and
CLI share that catalog.

## How switching works today

| Motion | Keys | Notes |
| --- | --- | --- |
| Adjacent view | `[` / `]` | Wraps; keep this. |
| Numbered jump | `0` then `1`–`9` | Also armed by `'`. Footer paints `0N`. |
| Mouse | click a strip tab | Overview tiles also jump to Projects / Plans. |
| Admin Center tabs | bare `1`–`8` | *Must keep working.* `5` from Statistics opens Projects. |

The `0` prefix exists because digits `1`–`8` are Admin Center section keys
(Config … Updates). Binding `3` directly to the Projects *view* would steal the
Projects *tab*. Tests lock that in (`test_bare_digit_keeps_switching_admin_center_tabs`).
Any design that wants one-key jumps to views `1`–`8` without a prefix is incompatible
with Admin Center.

A second footgun: `0` then `Esc` (or `q`) cancels the arm *and the same key closes
Admin Center* (`test_non_digit_cancels_prefix_and_continues_to_modal`). A real modal
fixes that: Escape dismisses the picker, Statistics stays.

The Statistics pane is *not* a nav section in the glossary sense. Its views are
catalog rows in `STATISTICS_VIEW_SPECS`, rendered by `PanelTabStrip`. Agents-tab
overflow is a different problem: those chips carry live counts and attention, so
the strip has to stay visible. Statistics views carry no attention dots. Copying
the Agent overflow chip would keep a control whose only job is to say "there are
more views," which the picker already says better.

## Critique of the plan as written

Calling it a "fuzzy view selector" names the *family* (an overlay you type into)
and underspecifies the *mode*. In this TUI, "fuzzy" already means two different
things:

- **Node Finder:** HINTS mode on open; `/` or Tab starts SEARCH; digits are jump
  hints, not query characters; matching uses `sase.core.fuzzy_facade.fuzzy_match`
  (Rust, `decisions:rust-core-required`).
- **Agent tab picker / Statistics macro picker:** search input focused on mount;
  case-insensitive *substring*, not the Rust matcher; digits type into the box.

If this task copies the macro picker, `0` then `3` types `"3"` into a filter
instead of jumping to Providers. That fails the keypress requirement and breaks
muscle memory the 01–09 strip spent a year teaching.

If this task copies a typing-first fzf (`v`, `proj`, Enter), a known view goes from
**two keys** (`0` `3`) to **four or five**. That also fails the keypress
requirement.

The screenshot is the requirement that *is* clear: the strip is the thing to
remove. Keep the heading, the description rail, and the Range / Group / Project
chips. Those are not the problem.

## Adjustments to the requirements

These are deliberate changes to the one-line task. Each is marked so a planner can
accept or reject it.

1. **Hints first, fuzzy second.** "Fuzzy view selector" means a picker that *can*
   be filtered with the shared Rust matcher. It does **not** mean the search input
   is focused on open. HINTS is the default. This is required to keep two-key
   jumps.
2. **Keep `[` / `]`.** The task does not mention them. Adjacent cycling is the
   true minimum (one key) and must survive.
3. **Do not bind `/` as the opener.** Footprint already uses `/` for
   `find_feature`. Same key, different action by view, is a reliability bug.
   Openers are `0` (existing `select_view`), `'` (existing `jump_to_entry`), and
   `v` as a new comma-alternative on `select_view`.
4. **Remove the numbered strip entirely.** Do not keep a compact/micro strip
   beside the picker. The heading is `Statistics · Overview` already; make that
   heading the menu (click or `▾`). Reclaim the row.
5. **Do not implement the Usage view in this task.** Unblock it. Adding Usage
   must be one `StatisticsViewSpec` append. Building the usage graph and
   `sase stats usage` stays on `^usage-stats-view`.
6. **No feature flag.** This is pane chrome, not an API. A `sunset` flag would
   mean two navigation UIs and a wider visual-snapshot matrix. `select_view`
   keeps its keymap name; only its behavior changes from "arm a digit" to "open
   the picker." Remappers of `0` keep working. See `sase/memory/sase_flags.md`:
   flags are for deprecated *branches that callers migrate off*, not for a local
   TUI restyle.
7. **Do not build a generic Admin Center sub-tab picker.** Config still has 01–07
   numbered children; Tools has three unnumbered views. Those are a later corpus.
   `decisions:corpus-before-mechanism` applies: Statistics is the catalog that
   needs this control. Extract a shared widget only if a second pane asks for
   the same HINTS+SEARCH contract.
8. **Do not auto-accept unique fuzzy matches.** `p` hits Projects, Providers,
   Plans & Questions, and Perf. Auto-jump on a unique substring will surprise.
   Unique *hints* auto-jump. Typed queries need Enter. That is Node Finder's
   SEARCH contract.
9. **Append new views; do not renumber.** Usage is hint `0` (tenth). Existing
   `1`–`9` stay Overview … Footprint. Reordering would punish the only people
   who already have the numbers in their hands.
10. **`0` `0` becomes the tenth-view jump.** Today it re-arms. That is a real
    behavior change, and it is the point of unblocking Usage. Document it.
    Escape in the picker no longer closes Admin Center.

## Options considered

| Option | Keypresses for a known view | Survives a 10th view | Verdict |
| --- | --- | --- | --- |
| A. Keep 01–09 strip, add overflow | 2 (`0` `n`) | No, still 1–9 | Reject. Usage has nowhere to go. |
| B. Direct `1`–`9` with no prefix | 1 | No, and steals Admin Center tabs | Reject. Tests forbid it. |
| C. Typing-first fzf (`v` + query + Enter) | 4–5 | Yes | Reject. Violates "minimal keypresses." |
| D. Agent-tab overflow chip + substring picker | 2 + click | Yes | Reject. Wrong matching dialect; strip still spends a row. |
| E. Scope-row View chip, cycling only | 1 for adjacent, many for named | Yes | Incomplete. Named jumps still need a picker. |
| **F. HINTS+SEARCH picker, strip gone** | **2 (`0` then hint)** | **Yes (`0` = 10th, then `a`…)** | **Recommend.** |
| G. Command-palette-only | `,` then type | Yes | Too slow; palette already has only "Open statistics." |

Option F is Node Finder scaled down to a 10-row catalog. It reuses
`OptionListNavigationMixin`, `FilterInput` (unfocused until SEARCH), the magenta
`#FF87D7` double-border language of the macro picker, and `fuzzy_match` for
SEARCH highlighting.

## Recommended solution

### Chrome

Remove `#statistics-views` (`PanelTabStrip` with `show_numbers=True`). Keep:

- Heading `Statistics · Overview`, with a dim `▾` after the view name. Click
  opens the picker. Tooltip: `0 / v / '  go to view`.
- Description rail (`_StatisticsDescription`). It is the teaching line the strip
  never was.
- Scope chips (Range, Group, Actor, Project, Macro). View is a *page*, not a
  filter; it belongs in the heading, not as a sixth chip.

Footer today: `[ / ] · 0N views`. Footer after: `[ / ] cycle · 0/v view`. On
Footprint, keep the existing find / actor / row hints; add `0/v view` at the
front so the opener is still visible when `/` means find-feature.

![What chrome stays after the strip goes?](stats_fuzzy_view_selector__grk_chrome.png)

*The numbered strip is the only row that goes away. Heading, description rail, and
scope chips stay. The picker is an overlay opened from the heading. Rendered
743×563 px, fit 87.8%.*

### Openers

`action_select_view` opens the picker instead of setting `_pending_view_select`.
`action_jump_to_entry` (`'`) keeps calling `action_select_view` — the epic note on
that method still holds: do not put this pane on `PaneEntryJumpMixin`.

Default keymap:

```yaml
ace:
  keymaps:
    statistics:
      select_view: "0,v"   # was "0"
      jump_to_entry: "apostrophe"
      prev_view: "left_square_bracket"
      next_view: "right_square_bracket"
```

`v` is unbound in the Statistics pane today. Comma-alternatives are the existing
keymap style (`next_row: "j,down,ctrl+n"`). Update `src/sase/default_config.yml`
in the same change (gotchas).

### Picker contract

Open in **HINTS**. Do not focus the filter input.

- Rows: registry order, one per `StatisticsViewSpec`. Columns: hint, label,
  compact description. Current view marked `◆`, pre-highlighted.
- Hints: `1`–`9` for the first nine views, then `0`, then `a`–`z`. Assigned from
  `VIEW_ORDER`, never from first letters (Projects / Providers / Perf / Plans
  collide). Completing a unique hint dismisses and calls the existing `_set_view`.
- `j` / `k` / arrows / `Ctrl+N` / `Ctrl+P` move. `Enter` accepts the highlight.
  `Esc` / `q` dismiss. Copy-mode `%` still forwards through the existing mixin.
- Letter or `/` enters **SEARCH**. Filter with `fuzzy_match` against `label`,
  `compact_label`, `micro_label`, `cli_name`, and `description`. Bold the match
  runs (same visual as help-modal / artifact completion). Empty query returns to
  HINTS. `Esc` in SEARCH returns to HINTS with the query cleared, picker still
  open.
- No I/O. The catalog is the in-memory registry. `_set_view` already skips a
  reload when the current result paints the target; keep that. Opening the picker
  is a thin UI-thread mount of ≤12 rows (`tui_perf.md` rule 1 is satisfied).
- Style: `StatisticsViewPickerModal`, double border `#FF87D7`, 76-column card,
  title `✦ Go to view · N views`. Copy the macro picker's TCSS, do not start a
  third palette.

![How should a Statistics view change?](stats_fuzzy_view_selector__grk_switch.png)

*Adjacent views stay on one bracket key. Every named jump opens the picker. A
unique hint is the second key of a two-key chord; a typed name is for views the
user does not have numbered. Rendered 476×650 px, fit 100%.*

![How does the view picker take keys?](stats_fuzzy_view_selector__grk_picker.png)

*HINTS is the default so digits jump. Letters or slash enter SEARCH. Escape from
SEARCH returns to HINTS; Escape from HINTS closes, and unlike today's prefix it
does not close Admin Center. Rendered 404×406 px, fit 100%.*

### Reliability

- `_set_view` remains the only mutation path (footprint recording, tab-strip
  update today, reload coalescing). The picker returns a view id; the pane
  applies it.
- Overview tile click-through stays. Mouse users who clicked the strip click the
  heading `▾` or a picker row.
- Custom-range input still owns keys while focused; the picker does not open
  over a focused range editor, or it closes the editor first (same as today's
  `on_key` early-return).
- Help modal (`?`) replaces "press 0 then 1–9" with "0 / v / '  go to view;
  hints 1–9, 0; type to filter."
- Command palette: add **Go to Statistics view…** (`app.pick_statistics_view`)
  in the Display category, available while Statistics is the active Admin Center
  pane. Do not add nine separate "Open Overview / Runners / …" commands.

### Unblocking Usage

After this lands, `^usage-stats-view` is:

1. Append a `StatisticsViewSpec` (`id="usage"`, `cli_name="usage"`, label
   `Usage`, description about provider windows and trend).
2. Hint `0` appears automatically.
3. Implement the view body and `sase stats usage` on that later task, sharing
   the loader the way Projects already shares `sase stats project`.

Do not insert Usage in the middle of `VIEW_ORDER`. Do not give it hint `1`.

The older `sase_usage` project ("Drastically improve the Usage view") is a
different, still-blocked product ask about per-window depletion. Do not fold it
into this chrome change.

### Docs and tests

Docs routing (`docs_writing.md`): keymap and pane behavior are Reference.

- `docs/reference/tui/admin-center.md`
- `docs/reference/tui/machines-and-tools.md`
- `docs/reference/tui/keymaps.md`
- `docs/reference/tui/global-controls.md` (the `'` / numbered-view paragraph)
- `docs/contribute/telemetry.md` (the 01–09 table stays as a *catalog* table;
  drop "press 0 then 1–9" as the only jump method)
- `docs/contribute/perf-runbook.md` ("press 0 followed by 8")
- `docs/reference/config/tui.md` / `ace-behavior.md` examples

Tests to rewrite, not delete:

- `tests/ace/tui/test_statistics_view_number_select.py` — `0` `2` still reaches
  Runners; `0` `0` becomes tenth-view (skip or xfail until Usage exists; while
  the catalog has nine views, `0` `0` is a no-op hint and stays on the picker).
  Bare `5` still opens Admin Center Projects. `0` `Esc` dismisses the picker and
  leaves Admin Center open.
- Keymap defaults: `select_view == "0,v"`.
- New modal unit tests: HINTS vs SEARCH, fuzzy runs, current-view preselect,
  `j`/`k`, empty catalog never happens.
- Visual snapshots under `tests/ace/tui/visual/test_ace_png_snapshots_config_center_statistics_*.py`
  will all shift by one row. Run `just fix-tui-screenshots` for those selectors
  after the chrome change; inspect the report before treating goldens as
  approved (`tui_screenshot.md`).

### Implementation sketch (this repo, not rust-core)

Presentation-only. Matching ten strings through `fuzzy_facade` is the existing
Rust binding, not new core logic (`rust_core_backend_boundary`). No
`sase-core-revision.txt` bump.

New: `src/sase/ace/tui/modals/statistics_view_picker_modal.py` plus TCSS block
next to the macro picker.

Change: `statistics_pane_actions_views.py` (`action_select_view` pushes the
modal; delete `_pending_view_select` state machine), `statistics_pane_layout.py`
(drop the strip, make the heading clickable), `statistics_pane_rendering.py`
(footer / heading `▾`), `statistics_help_modal.py`, `default_config.yml`,
keymap metadata, command catalog.

Delete with the strip: `_VIEWS_COMPACT_BELOW_WIDTH`, `_VIEWS_MICRO_BELOW_WIDTH`,
and Statistics-only use of `VIEW_MICRO_LABELS` in the strip. Keep the compact /
micro strings on the spec; SEARCH and narrow help can still use them.

## What I would not do

- A feature-flagged dual UI. Two strips, two footers, two snapshot sets.
- Recency ranking in a 10-row list. Muscle memory wants registry order.
- First-letter mnemonics (`o` Overview, `p` Projects). Collisions, and they
  fight SEARCH.
- Focusing the filter on mount (macro-picker copy).
- Python subsequence matching (Agent-tab picker copy).
- Preloading every view's data when the picker opens. Load on `_set_view` as
  today.
- Stealing Footprint `/`.
- Expanding this task into a Tools / Config migration. Mention it as follow-up
  only if those panes actually overflow.

## Governing decisions

- `decisions:rust-core-required` — SEARCH ranking and match runs go through
  `sase_core_rs.fuzzy_match` via `sase.core.fuzzy_facade`. Do not reimplement.
- `decisions:corpus-before-mechanism` — one Statistics picker, not a framework
  for every Admin Center strip.
- `decisions:project-labels-never-keys` — unchanged; the picker lists view
  *labels*. Project chips on the pane already use the display snapshot.
- `sase/memory/tui_perf.md` — picker mount is UI-thread and tiny; view loads
  stay on the existing off-thread coalesced path.
- `sase/memory/sase_flags.md` — no flag; this is not a deprecated API branch.
- `sase/memory/cli_rules.md` — out of scope for this task; `sase stats usage`
  lands with the Usage view and must follow default-`list`, short aliases, and
  sorted options when it does.

## Recommended solution (one paragraph)

Replace the Statistics 01–09 `PanelTabStrip` with a magenta HINTS+SEARCH picker
opened by `0` / `v` / `'`, keep `[` / `]` cycling, keep the heading and
description rail, match SEARCH with the Rust fuzzy matcher, assign stable hints
`1`–`9` then `0`, and leave Usage as a later one-spec append. That is intuitive
(the same picker grammar as Node Finder), reliable (digits no longer leak into
Admin Center, Escape no longer kills the pane), beautiful (one reclaimed row, a
single accent, match-run highlighting), and actually minimal: one key to cycle,
two keys to jump to a view Bryan already numbers in his head.
