---
create_time: 2026-12-14
updated_time: 2026-12-14
status: draft
researcher: grk
---

# Typical runtime vanishes from the expanded agent header

**Question.** What is the best way to implement Bob task
`^fix-sase-tool-typ-runtime` ("Fix `sase tool` typical runtime, which only
seems to show when the deck header is collapsed"), and is that task a good
idea?

**Researcher.** grk (`research.9b.grk`). Independent report. I did not read
peer reports from this swarm, their transcripts, or their contents.

Governing decisions: `decisions:rust-core-required` (typical duration stays
a Rust ledger fact; this bug is TUI presentation),
`decisions:record-before-admit` (the corpus already exists; the header is a
consumer), `decisions:check-full-is-explicit` (the live `check` in the
recording is a named tool run). Glossary: `glossary:tool-run`,
`glossary:tool-catalog`, `glossary:deck-panel`, `glossary:sase-turn`.

## Bottom line

Ship this. It is a real TUI glance bug, size S, and the data is already on
the live glance row.

The title in `~/bob/sase.md` is slightly misleading: this is the Agents-tab
identity header, not the `sase tool` CLI catalog. Pressing `d`
(`toggle_agent_header`) swaps the collapsed ⚒ chip, which prints
`10m36s / typ 21m00s`, for the expanded `Tool runs:` field, which prints
`check 21/21 6cbe7e43 → proc …` and uses `typical_ms` only to turn the line
amber.

**Recommended patch.** Teach the live branch of `tool_runs_field_entries` to
print the same `elapsed / typ` fragment the compact chip already uses.
Extract that fragment once in `sase.tool.view_vocabulary`. Leave the Rust
median, the CLI TYPICAL column, the row chip, and the ⚒ Runs card alone.

## Critique of the task

The Bob item is a `[type:: FIX]` with a screenshot and a 5.7 s recording.
That is the right size of plan for this change. A new epic, a sase-core
wire bump, or a header 1 Hz tick would all be too much.

The task is a good idea. Expanding the header is supposed to add facts.
Today it drops the two numbers that tell you whether this `check` is early
or late: elapsed and typical. The compact chip already answers that. The
expanded field already *reads* `typical_ms` for amber. Omitting the number
from the string is an inverted disclosure, and amber without a duration is
unexplained.

Three justified adjustments to the written requirements:

1. **Scope the title to the identity header.** The CLI `sase tool` table
   already has a TYPICAL column (`src/sase/main/tool_handler.py`). The ⚒
   Runs card already prints `2m13s / typ 4m13s`
   (`src/sase/ace/tui/tool_runs/deck.py`). The bug is only the expanded
   `Tool runs:` field under `d`.
2. **Print elapsed even when typical is missing.** Compact already does
   (`header_chip_text` falls back to `{elapsed}` alone). Match that.
3. **Keep header times as snapshots.** `header_chip.py` documents plan D6:
   the header has no 1 s repaint loop, so every time is a point-in-time
   snapshot. Do not add a tick to make expanded elapsed crawl.

Optional, still in the same patch if it stays cheap: keep the current
stage (`test (scoped)` in the recording) on the expanded live entry.
Expanding currently drops the stage as well as typical. I would include
it. I would leave settled `Tool runs:` rows (`check ✓ 6c3d5107`) for a
follow-up; the recording is a live run.

## What the recording shows

Source: `~/bob/sase.md` `^fix-sase-tool-typ-runtime`, screenshot
`~/bob/img/20261214_182926.png`, clip `~/bob/vid/20261214_182858.mp4`
(5.73 s, 2560×1546, Keystrokes stream `d` three times). Session
`research.6p.plan`, live tool `check`, stage `test (scoped)`, progress
`21/21`.

| Header state | `d` | Tool-run text |
| --- | --- | --- |
| Collapsed (compact identity) | start, after 2nd `d` | `⚒ check · test (scoped) 21/21 · 10m36s / typ 21m00s` |
| Expanded (metadata fields) | after 1st `d`, after 3rd `d` | `Tool runs: check 21/21 6cbe7e43 → proc cup3j0H4pty4` |

Collapsed still shows `Models:` and a one-line raw prompt. `d` is not
"collapse clan" here; it is `keymaps.app.toggle_agent_header: "d"` in
`src/sase/default_config.yml`, wired through
`AgentActions.action_toggle_agent_header` to
`AgentDetail.toggle_header_expanded`. The compact and expanded bodies
are two fields on `IdentityHeader` (`compact: Text`, `expanded:
AgentHeader`). Only one of them is on screen at a time.

## Why typical is present in one place and absent in the other

```mermaid
---
title: "Why does typical runtime vanish when the header expands?"
accTitle: "Compact chip prints typical; expanded Tool runs field does not"
accDescr: "The same ToolRunGlance.typical_ms value is printed in the collapsed header chip and used only for amber color in the expanded Tool runs field."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TD
  Glance["`**ToolRunGlance.typical_ms**<br/>median of last 30 native samples`"]
  D{{"`**Header expanded?**`"}}
  Compact["`**header_chip_text**<br/>prints elapsed / typ`"]
  Field["`**tool_runs_field_entries**<br/>live text is label k/n id`"]
  Amber["`**Amber style only**<br/>elapsed greater than typical`"]
  Shown["`**typ 21m00s visible**<br/>collapsed chip`"]
  Hidden["`**typ omitted**<br/>expanded Tool runs field`"]
  Glance --> D
  D -->|No d collapsed| Compact
  D -->|Yes d expanded| Field
  Compact ==> Shown
  Field --> Amber
  Field --> Hidden
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class Glance focus
  class D decision
  class Compact,Shown outcome
  class Field,Amber,Hidden risk
```

![Why typical runtime vanishes when the header expands](fix_sase_tool_typ_runtime__grk_paths.svg)

Rendered size: 783.8 × 588 px; fit scale 83.3%. Caption: the same
`ToolRunGlance.typical_ms` is printed in the collapsed ⚒ chip and used
only for amber color in the expanded `Tool runs:` field.

`typical_ms` is a ledger fact, computed once in
`sase_core::tool_run::store::query::typical_duration_for`: median
`duration_ms` over the last 30 native `succeeded`/`failed` rows for the
same project, tool name, definition digest, and extra-args digest, in a
30-day window (`TOOL_RUN_TYPICAL_SAMPLE_LIMIT = 30`,
`TOOL_RUN_TYPICAL_WINDOW_DAYS = 30`). Glance and brief projections both
call `typical_for_row`. Python does not recompute it. Under
`decisions:rust-core-required` that stays in sase-core.

The compact chip (`header_chip_for_node` → `header_chip_text`) already
formats live runs as:

```text
⚒ check · lint (mypy) 7/11 · 2m13s / typ 4m13s
```

That string is covered by `tests/tool/test_view_vocabulary.py` and
`test_live_chip_progress_typical_and_amber` in
`tests/ace/tui/test_tool_runs_header_chip.py`. Past-typical elapsed
turns the chip `bold #FFAF5F`.

The expanded field (`append_tool_runs_field` →
`tool_runs_field_entries`) builds live text as:

```python
progress = _live_progress(run, now)          # "21/21" or an age word
text = f"{label} {progress} {_short_id(run_id)}{suffix}"
```

Then it reads `typical_ms` only for the amber comparison. There is no
live-field test that asserts `typ` in the string.
`test_field_entries_format_per_label` covers settled rows only
(`check ✗ 3 NEW · 1 KNOWN 6c3d5107`). That is how the omission shipped.

Docs currently describe the split this way
(`docs/reference/tui/agents-deck-panels.md`):

> Live elapsed turns amber past the run's typical duration… The expanded
> `Tool runs` field lists each run with its verdict line.

The compact chip is specified as the glance. The expanded field is
specified as identity plus verdict. The user's recording shows that
split is the wrong progressive-disclosure order for a live run.

## Alternatives

**A. Print `elapsed / typ` on the live expanded field (recommended).**
Reuse the compact fragment. Keep short id and `→ proc` / `→ monitor`
suffixes. One Python file pair plus tests. Matches the recording.

**B. Keep the compact chip visible while the header is expanded.**
`IdentityHeader` already holds both renderables. Showing both would
duplicate the live line and steal vertical space the expanded metadata
is for. Worse layout than A.

**C. Add a dedicated `Typical:` metadata row.** Splits elapsed from
typical and from the run they describe. The compact chip already treats
them as one duration fragment.

**D. Send the user to the ⚒ Runs card.** That card already prints
elapsed against typical and ticks once a second. It is two jumps away
from the session header the recording is staring at. Fine as a diagnose
surface; it does not fix the glance.

**E. Change how typical is computed.** The 21m00s in the recording is a
plausible median of recent native `check` runs, not a display glitch.
Touching `typical_duration_for` is a different product question
(window, sample cap, even vs odd median at `len/2`) and is out of
scope.

**F. Tick elapsed in the header.** Violates the existing D6 snapshot
rule and would repaint the whole identity header. Compact elapsed is
already a snapshot. Keep expanded the same.

A is the only alternative that restores the fact the user circled
without expanding scope into core, CLI, or refresh policy.

## Recommended solution

Implement A as a presentation-only Python change in this repo.

### Behavior

For each **live** expanded `Tool runs:` entry (state `created` or
`running`, not silent, not waiting, not starting/stopping):

```text
check test (scoped) 21/21 · 10m36s / typ 21m00s 6cbe7e43 → proc cup3j0H4pty4
```

Rules:

- Always print `format_min_sec(elapsed)` for those live rows.
- When `typical_ms` is set, append ` / typ {format_min_sec(typical/1000)}`.
- Keep amber (`bold #FFAF5F`) when `elapsed * 1000 > typical_ms`.
- Keep short id and the handoff suffix.
- When `k/n` progress exists, keep it in front of the duration fragment.
- When there is no stage count, print only the duration fragment (avoid
  compact's redundant `2m · 2m13s` pair).
- Include `current_stage.description` when present (`test (scoped)`).
- Silent / waiting / starting / stopping copy stays as it is today.
- Settled entries stay identity-plus-verdict in this patch.

### Code

1. Add `live_elapsed_typical_fragment(elapsed_s, typical_ms) -> str` next
   to `format_min_sec` in `src/sase/tool/view_vocabulary.py`. Drive
   `header_chip_text`'s live duration tail through it so the two
   surfaces cannot drift.
2. In `src/sase/ace/tui/tool_runs/header_chip.py`, change the live
   non-silent branch of `tool_runs_field_entries` to append that
   fragment. Optionally fold stage into `_live_progress` or a sibling
   helper. Do not open SQLite on this path.
3. One sentence in `docs/reference/tui/agents-deck-panels.md` under
   "In context: the header chip and Tool runs field": live expanded
   entries show elapsed against typical, matching the compact chip.

Leave `sase-core` and `sase-core-revision.txt` untouched. Leave
`src/sase/ace/tui/tool_runs/deck.py` untouched unless the helper is a
two-line swap there; the Runs card is already correct.

### Tests

Minimum:

- New unit test beside `test_live_chip_progress_typical_and_amber`:
  `tool_runs_field_entries` for a glance with `stages_done=6`,
  `stages_expected=11`, `typical_ms=253000`, `now_ts=133+start` contains
  `7/11` and `2m13s / typ 4m13s`, keeps the short id, and is amber when
  elapsed is past typical.
- Same helper covered through `test_header_chip_live_with_typical` so
  compact output stays
  `⚒ check · lint (mypy) 7/11 · 2m13s / typ 4m13s`.
- Stage-less live row: `typ` still appears; no doubled age word.

Visual goldens: `tests/ace/tui/visual/test_ace_png_snapshots_tool_runs_header.py`
seeds compact chips. `test_ace_png_snapshots_agents.py` already expands
the header in a couple of pages. Inspect those PNGs after the string
change; update goldens only if an expanded live `Tool runs:` line is in
the fixture. Do not add a live TUI screenshot unless the unit tests
cannot name the string.

### Residual risks

- Compact second row uses `overflow="ellipsis"`. On a narrow detail
  column the fold chip sits after the ⚒ chip, so `typ` can clip even
  while collapsed. The recording is a wide 2560 px window and is not
  this bug. A later pass can prefer clipping the fold chip or wrapping
  the compact chip.
- Multi-label expanded lines join with ` · `. Adding a duration per
  live label can wrap. Wrapping is acceptable; the expanded header is
  already many lines.
- `21m00s` in the recording may look "too round". `format_min_sec`
  renders whole minutes as `21m00s`. That is existing vocabulary, not
  a rounding bug in typical.

## Would I take a different approach?

I would skip writing an epic plan and implement A directly. The Bob
task's screenshot-plus-video is enough of a spec once the title is
read as "header typical", and the missing assertion in
`test_tool_runs_header_chip.py` is the whole hole. I would not keep
the compact chip on screen during expand, would not tick the header,
and would not open sase-core.

## Sources

- Bob task `^fix-sase-tool-typ-runtime` in `~/bob/sase.md`; screenshot
  `~/bob/img/20261214_182926.png`; clip `~/bob/vid/20261214_182858.mp4`
  (Keystrokes: `d` at 0.838 s, 1.931 s, 3.475 s).
- `src/sase/ace/tui/tool_runs/header_chip.py`
  (`header_chip_for_node`, `tool_runs_field_entries`, amber-only
  `typical_ms`).
- `src/sase/tool/view_vocabulary.py` (`header_chip_text`,
  `format_min_sec`).
- `src/sase/ace/tui/widgets/prompt_panel/_identity_header_compact.py`
  (`_tool_runs_chip`, `chips_row` ellipsis).
- `src/sase/ace/tui/widgets/prompt_panel/_agent_display_header_metadata_sections.py`
  (`append_tool_runs_field`).
- `src/sase/ace/tui/actions/agents/_panel_detail.py`
  (`action_toggle_agent_header`); `src/sase/default_config.yml`
  (`toggle_agent_header: "d"`).
- `src/sase/ace/tui/tool_runs/deck.py` (`_live_outcome_line` already
  prints elapsed/typ).
- `tests/ace/tui/test_tool_runs_header_chip.py`,
  `tests/tool/test_view_vocabulary.py`.
- `docs/reference/tui/agents-deck-panels.md` (header chip vs Tool runs
  field).
- sase-core `crates/sase_core/src/tool_run/store/query.rs`
  (`typical_duration_for`);
  `crates/sase_core/src/tool_run/projection/shared.rs`
  (`glance_for_row`);
  `crates/sase_core/src/tool_run/wire.rs`
  (`TOOL_RUN_TYPICAL_SAMPLE_LIMIT`, `TOOL_RUN_TYPICAL_WINDOW_DAYS`).
- Decisions: `decisions:rust-core-required`,
  `decisions:record-before-admit`.
