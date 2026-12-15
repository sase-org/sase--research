# Fix `sase tool` typical runtime missing in expanded views (`^fix-sase-tool-typ-runtime`)

- Researcher: mus (swarm `research.9b.mus`)
- Date: 2026-12-15 (UTC)
- Task: `~/bob/sase.md` `^fix-sase-tool-typ-runtime` — "Fix `sase tool` typical runtime, which only seems to show when the deck header is collapsed!"
- Evidence: `~/bob/img/20261214_182926.png`, `~/bob/vid/20261214_182858.mp4` (5.73 s)
- Decisions cited: `decisions:rust-core-required`
- Glossary: deck panel (`sase memory read glossary:deck-panel`)

## 1. What the evidence actually shows

The still image and the video agree on one precise symptom.

- Collapsed SESSION / agent identity header shows the reference typical:
  `test (scoped) 21/21 · 10m36s / typ 21m00s` (still image, red-boxed `typ 21m00s`;
  video frame `f0` at 00:00 shows `10m36s / typ 21m00s` in the same header row).
- Expanded SESSION detail (video frame `f2`) shows the same run area as
  `Tool runs: check 21/21 6cbe7e43 …` with **no** `/ typ …` and no `(typ …)` fragment.
- The bottom `@research` roster in the same screenshots shows per-row live text such as
  `17m17s / 31m25s` for `research.6p.plan`, i.e. elapsed plus a reference, while the
  expanded `Tool runs:` field for the selected node carries neither.

So "deck header collapsed" is the compact identity header (chip). "Expanded" is the
`Tool runs:` metadata field plus the SESSION expanded detail. The typical value exists
in the data layer (the collapsed chip renders it) but is dropped by the expanded
renderers.

## 2. Where "typical" comes from (no Rust change needed)

`typical_duration_ms` / `typical_sample_count` are computed in the linked `sase-core`
Rust core (`tool_run/store/query.rs` `typical_duration_for`, `duration.rs`
`typical_duration_ms: Option<u64>`), projected onto the wire
(`projection/wire.rs` `typical_samples`, `projection/shared.rs` `typical_for_row`),
and consumed in Python through `sase_core_rs` with no Python fallback, per
`decisions:rust-core-required`. The TUI-side Python types already carry it:

- `src/sase/core/tool_run_views.py`: `ToolRunGlance.typical_ms` (line 172),
  `ToolRunBrief.typical_ms` (line 245), both via `_optional_int` (line 23, bool-safe).
- `src/sase/ace/tui/tool_runs/deck.py`: `_live_number` (line 172, bool-safe).

This fix is presentation-only in this repo. Do not touch the Rust median, the sample
threshold, or the wire. The litmus test in core memory (`rust_core_backend_boundary`)
keeps deterministic backend behavior in `sase-core`; choosing where and how to print
`typ` is TUI presentation and belongs here.

## 3. Full surface inventory (the inconsistency)

There are six places that can show a typical. Only some do, and they use three
different formats.

### 3.1 Collapsed chip — SHOWS typical for live runs only

- `src/sase/ace/tui/widgets/prompt_panel/_identity_header_compact.py:243`
  `_tool_runs_chip` → `header_chip_for_node`.
- `src/sase/ace/tui/tool_runs/header_chip.py:110` `_live_choice`,
  lines 159–178: reads `typical_ms`, passes it to `header_chip_text`.
- `src/sase/tool/view_vocabulary.py:232` `header_chip_text`, lines 285–289:

```python
if typical_ms is not None:
    return f"{TOOL_RUN_GLYPH} {label} · {detail} · {elapsed} / typ {format_min_sec(typical_ms / 1000)}{suffix}"
```

- Amber overrun signal lives here too (`header_chip.py:180`):
  `elapsed * 1000 > typical_ms` → `bold #FFAF5F`.
- Settled chips (`header_chip.py:215` `_render_settled` →
  `view_vocabulary.py:293`ff) show duration but **never** typical:
  `pass` → `✓ {duration}`, `new_failures` → `✗ {new} NEW · {known} KNOWN{duration}`,
  `known_only` / `undetermined` / `killed` / `stopped` / `lost` likewise omit it.

Covered by `tests/ace/tui/test_tool_runs_header_chip.py:174`
`test_live_chip_progress_typical_and_amber` (`typ 4m13s`, amber past typical).

### 3.2 Expanded `Tool runs:` field — NEVER shows typical (the bug)

- `src/sase/ace/tui/widgets/prompt_panel/_agent_display_header_metadata_sections.py:202`
  `append_tool_runs_field` → `tool_runs_field_entries`.
- `src/sase/ace/tui/tool_runs/header_chip.py:352` `tool_runs_field_entries`:
  - Live per-label (lines 410–420): `f"{label} {progress} {_short_id}"` — progress is
    `7/11` or `format_age(elapsed)` via `_live_progress` (line 443). `typical_ms` is
    read (lines 413–417) **only** for the amber style (line 418), never appended.
  - Settled per-label (lines 422–432) via `_settled_fragment` (line 464): glyph plus
    counts only (`✗ 3 NEW`, `known only · N KNOWN`, `✓`, `untriaged`, …). No
    `duration_ms`, no `typical_ms`.
- Locked in by `tests/ace/tui/test_tool_runs_header_chip.py:315`
  `test_field_entries_format_per_label`, which asserts the typical-less strings
  `"check ✗ 3 NEW · 1 KNOWN 6c3d5107"` and `"test ✓ 81ef0cb1"` even though the
  `_brief` helper defaults to `duration_ms=241000`. That test will need updating.

This is the exact frame-`f2` symptom: the expanded detail has the `typical_ms` value
in hand and throws it away except for color.

### 3.3 Runs deck outcome line — SHOWS typical for live and settled

- `src/sase/ace/tui/tool_runs/deck.py:302` `_live_outcome_line`, lines 373–390:
  `· {elapsed} / typ {typical}` when live and `typical_ms is not None`.
- `src/sase/ace/tui/tool_runs/deck.py:394` `tool_run_outcome_line`, lines 422–424:
  settled path calls `tool_run_duration_part(duration_ms, typical_ms)`.
- `src/sase/ace/tui/tool_runs/deck.py:492` `tool_run_duration_part`:
  `4m12s (typ 4m13s)`, or bare `4m12s` when typical is missing. Float-safe
  (`float(...)`, unlike the CLI helper below).
- `tool_run_block_header_text` (line 542) reuses the outcome line, so block headers
  already show typical while the agent-header expanded field does not.

### 3.4 Child-run line — SHOWS typical

- `src/sase/ace/tui/tool_runs/blocks.py:177` `_child_run_line`, lines 193–197: same
  `tool_run_duration_part` helper, so `↳ child run … (typ …)` is consistent.

### 3.5 Admin Center Tools catalog row — SHOWS typical plus sample count

- `src/sase/ace/tui/modals/tool_runs_pane_render.py:75` `_catalog_row`, lines 78–93:
  `TYPICAL {ms} n={samples}` or `TYPICAL n={samples}` when `typical_ms is None`.
  Uses its own `_format_ms` (lines 96–106: `ms` / `Ns` / `Nm`, no seconds decimals).

### 3.6 `sase tool list` CLI `TYPICAL` column — SHOWS typical when samples exist

- `src/sase/main/parser_tool.py:110`: `List named tools with LAST and TYPICAL`.
- `src/sase/main/tool_handler.py:239` `_list_envelope` (typical passthrough),
  `src/sase/main/tool_handler.py:299` `_print_catalog_table`, column `TYPICAL`,
  lines 314–317 via `src/sase/tool/render.py:25` `format_typical`:

```python
def format_typical(duration_ms: object, sample_count: int) -> str:
    if duration_ms is None or sample_count <= 0:
        return EMPTY
    if type(duration_ms) is not int:
        return EMPTY
    return f"{format_duration_ms(duration_ms)} (n={sample_count})"
```

Notes: strict `type(...) is not int` rejects floats and bools (bools are already
filtered upstream by `_optional_int`; Rust `u64` arrives as `int`, so this is
normally fine). Format is `4m12s (n=12)` — duration plus count, no `typ` word,
unlike the TUI. No test covers `format_typical` (grep over `tests/` finds none);
the TUI `format_min_sec` vs CLI `format_duration_ms` split is intentional
(short rows vs human table) but worth noting in review.

## 4. Root cause (one sentence)

The expanded `Tool runs:` renderer has the typical value and uses it only for color;
every other expanded/summary renderer (`deck.py`, `blocks.py`, catalog pane, CLI)
appends it, and the collapsed chip appends it for live runs — so the expanded agent
header is the lone surface that drops the signal.

## 5. Critique: is this fix a good idea?

Yes, with scope guards. Rationale:

- The typical is already paid for (Rust median + wire + Python fields). Hiding it in
  exactly the view the user opens to investigate a slow tool (`Tool runs:` expanded,
  SESSION expanded) is pure loss.
- The collapsed chip already teaches the `elapsed / typ X` vocabulary
  (`view_vocabulary.py:288`, `deck.py:386`); the expanded view should speak the same
  language instead of switching to bare elapsed/counts.
- Cost is tiny: two append sites in `header_chip.py`, no data plumbing, no Rust
  coordination, no migration.

Risks that justify adjustments rather than a blind copy-paste:

- Width. The expanded field joins per-label entries with ` · ` on one line
  (`append_tool_runs_field` lines 228–233). Appending `(typ …)` to every settled label
  could bloat multi-label nodes. Prefer the compact deck vocabulary that already
  exists rather than the longer catalog `TYPICAL … n=…` form.
- Noise for thin samples. The CLI hides typical when `sample_count <= 0`
  (`render.py:27`); the TUI brief/glance carry `typical_samples` /
  `typical_ms` but the expanded path never checks count. Showing `typ` off one sample
  invites over-trust. Gate on presence of `typical_ms` only (as the chip and deck do),
  and do not add a count unless the row is wide — or explicitly decide counts stay in
  the catalog pane / CLI.
- Settled-chip gap. Fixing only the expanded field leaves the collapsed settled chip
  (`_render_settled`) still typical-less while the deck outcome line shows
  `4m12s (typ 4m13s)`. Either fix both or document why the chip stays terse (width).
  I recommend fixing both with the same fragment helper so all four agent-header
  states (live collapsed, settled collapsed, live expanded, settled expanded) agree.
- Amber duplication. Both chip and expanded field already compute amber past-typical
  (`header_chip.py:180,418`). Appending text must not change those thresholds.

What I would not do:

- Do not reimplement the median in Python and do not add a backend switch
  (`decisions:rust-core-required` forbids it).
- Do not "fix" this by removing `typ` from the collapsed chip to make views match.
  That destroys the only overrun signal operators have during long runs.
- Do not unify all six surfaces onto one format string in this task. CLI
  (`4m12s (n=12)`), catalog pane (`TYPICAL 4m n=12`), deck (`4m12s (typ 4m13s)`),
  chip (`10m36s / typ 21m00s`) differ deliberately by width. Normalizing them is a
  separate UX proposal, not this FIX.

## 6. Requirement adjustments (explicit)

The task as written ("fix typical, which only shows when collapsed") is correct but
under-specified. I would sharpen it to:

1. **In scope:** expanded `Tool runs:` field, live and settled per-label entries
   (`tool_runs_field_entries`), plus the collapsed settled chip
   (`_render_settled` / `header_chip_text` settled branches) so collapsed and
   expanded agree. Use the existing deck fragment `tool_run_duration_part`
   (settled: `4m12s (typ 4m13s)`) and the existing chip fragment
   `{elapsed} / typ {typical}` (live). No new format strings.
2. **Out of scope:** Rust median, sample-count thresholding policy, CLI column,
   catalog pane, waterfall, child-run lines. They already show typical; leave them.
3. **Sample-count rule:** keep current TUI rule (show whenever `typical_ms` is not
   None). If reviewers want count-gating, that is a follow-up with product input,
   not part of this FIX — call it out so the implementer does not invent a threshold.
4. **Width rule:** expanded entries stay single-line ` · `-joined; if a node has
   3+ labels the existing truncation/wrap behavior wins over showing every typical.
   Do not add wrapping logic in this task.
5. **Tests are deliverable:** update `test_field_entries_format_per_label` (it
   currently locks in the bug), extend `test_live_chip_progress_typical_and_amber`
   coverage to expanded entries and settled typical, and add a
   `header_chip_text` settled-typical case. No visual-snapshot regeneration is
   expected unless the golden suite covers these rows (check
   `tests/ace/tui/visual/test_ace_png_snapshots_tool_runs*.py` before landing).

## 7. Recommended solution

1. Add a shared Python fragment for the expanded field (or reuse
   `tool_run_duration_part` from `deck.py:492` for settled and a
   `format_min_sec`-based `/ typ …` suffix for live) in
   `src/sase/ace/tui/tool_runs/header_chip.py`:
   - Live entry (line 411): `f"{label} {progress} {_short_id}{typ_suffix}{suffix}"`
     where `typ_suffix = f" / typ {format_min_sec(typical_ms/1000)}"` when present.
     Keep the existing amber style rule unchanged.
   - Settled entry (lines 425–426): `f"{label} {fragment} {duration_typ} {_short_id}{suffix}"`
     using `tool_run_duration_part(duration_ms, typical_ms)` so it reads
     `check ✗ 3 NEW · 1 KNOWN 4m12s (typ 4m13s) 6c3d5107`. When both are missing the
     string must fall back to today's text exactly (empty-string guard already in
     `tool_run_duration_part`).
2. Thread `duration_ms` into `_settled_fragment` (it currently takes only bucket and
   verdict counts; the caller `tool_runs_field_entries` already holds the brief, so
   pass `duration_ms`/`typical_ms` through). Do the same for the live path (it
   already holds `typical_ms`; add elapsed via existing `_elapsed_s`).
3. Fix the collapsed settled chip the same way (`_render_settled` + settled branches
   of `header_chip_text` in `view_vocabulary.py`): append
   `tool_run_duration_part`-equivalent duration/typical. If width review rejects this,
   record the rejection and keep the chip terse — but make it an explicit decision,
   not an accident.
4. Leave `format_typical` (`tool/render.py:25`) alone except optionally relaxing
   `type(...) is not int` to accept `float`/`int` via `numbers.Integral`-style check
   if telemetry ever emits floats; verify with a unit probe first, do not change
   blindly. File a separate note if the CLI ever shows `—` while the TUI shows a
   typical for the same tool (that would indicate a type mismatch, not this bug).
5. Tests + verification:
   - Update `tests/ace/tui/test_tool_runs_header_chip.py:315` expectations.
   - Add live-expanded-typical and settled-expanded-typical cases (mirror
     `test_live_chip_progress_typical_and_amber`).
   - Run the scoped suites: `tests/ace/tui/test_tool_runs_header_chip.py`,
     `tests/tool/test_view_vocabulary.py`, plus the deck/block suites that consume
     `tool_run_duration_part`. Run `just check` (per `decisions:check-full-is-explicit`,
     not `check-full`) before landing.
6. Do not open a `sase-core` checkout for this task; no `sase-core-revision.txt`
   bump is needed since no wire changes.

## 8. Open questions for the implementer

- Should the expanded settled entry also show the sample count (`n=`) like the CLI
  and catalog pane, or is `(typ …)` enough at this width? Current recommendation:
  no count (match the deck, not the catalog).
- Should silent/waiting/starting/stopping entries ever show typical? Current
  recommendation: no — they have no meaningful elapsed yet, and the chip already
  omits it there.
- If the multi-label line gets too long, is eliding the typical (keeping label +
  glyph + id) acceptable, or should labels wrap? Out of scope here; keep today's
  single-line join.

## 9. Files touched by this research (reads only)

Still image, video frames `f0`/`f2`, `src/sase/tool/render.py`,
`src/sase/tool/view_vocabulary.py`, `src/sase/main/tool_handler.py`,
`src/sase/main/parser_tool.py`, `src/sase/core/tool_run_views.py`,
`src/sase/ace/tui/tool_runs/deck.py`, `src/sase/ace/tui/tool_runs/header_chip.py`,
`src/sase/ace/tui/tool_runs/blocks.py`,
`src/sase/ace/tui/modals/tool_runs_pane_render.py`,
`src/sase/ace/tui/widgets/prompt_panel/_agent_display_header_metadata_sections.py`,
`src/sase/ace/tui/widgets/prompt_panel/_identity_header_compact.py`,
`tests/ace/tui/test_tool_runs_header_chip.py`,
`tests/tool/test_view_vocabulary.py`. No repo writes other than this report.
