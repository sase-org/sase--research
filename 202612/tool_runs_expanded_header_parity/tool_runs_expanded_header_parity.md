# Typical runtime vanishes when the agent header expands — consolidated report

> **Research query:** What is the best way to implement the `^fix-sase-tool-typ-runtime`
> task in `~/bob/sase.md`, and is it a good idea at all? Critique the plan, say whether a
> different approach would be better, clearly call out any justified changes to its
> requirements, and end with a recommended solution.

![Infographic: the collapsed and expanded Tool runs header today, the proposed shared rendering path, typical runtime as a reference value rather than an ETA, and the bounded patch scope](tool_runs_expanded_header_parity_infographic.png)

## Bottom line

**Verdict: BUILD.** All five researchers and my own code read agree: this is a
[real, confirmed TUI presentation bug](#the-bug-confirmed-in-code), Python-only, size
S–M, with the data already available at the render site. No researcher recommended
"don't build" or "not yet". [The fix](#recommended-solution) belongs in this repo;
[`sase-core` stays untouched](#what-typ-means-and-why-the-estimator-stays-untouched).

One title correction first (grk): despite [the words "`sase tool`"](#task-and-provenance),
the bug is **not** the CLI — `sase tool list` already has a TYPICAL column
(`src/sase/main/tool_handler.py`). The bug is the Agents-tab **identity header**:
pressing `d` (`toggle_agent_header`) swaps the collapsed ⚒ chip for the expanded
metadata fields, and the `Tool runs:` field there drops the typical runtime.

## The bug confirmed in code

Same run, same data, two renderers:

| Header state | Rendered text |
| --- | --- |
| Collapsed chip | `⚒ check · test (scoped) 21/21 · 10m36s / typ 21m00s` |
| Expanded `Tool runs:` field | `Tool runs: check 21/21 6cbe7e43 → proc cwp3j0h4pty4` |

- **Collapsed path:** `header_chip_for_node()`
  (`src/sase/ace/tui/tool_runs/header_chip.py:282`) → `header_chip_text()`
  (`src/sase/tool/view_vocabulary.py:232`), which prints
  `⚒ {label} · {stage} {k}/{n} · {elapsed} / typ {typical}` and turns amber
  (`bold #FFAF5F`) past typical.
- **Expanded path:** `append_tool_runs_field()`
  (`src/sase/ace/tui/widgets/prompt_panel/_agent_display_header_metadata_sections.py:202`)
  → `tool_runs_field_entries()` (`header_chip.py:352`), a second hand-rolled formatter.
  Its live entry is `f"{label} {progress} {_short_id(run_id)}{suffix}"`
  (`header_chip.py:410-411`); it reads `typical_ms` **only** to pick the amber style
  (`header_chip.py:413-419`). I verified this directly. So a slow run turns amber when
  expanded with nothing on the row explaining why — cdx aptly calls this "inverted
  disclosure", and gem confirmed `Tool runs:` is the *only* header field where
  expanding ("more") removes information.

Why it shipped: the original plan (`plan:202609/tool_runs_tui_surfaces.md` §3.7) gave
the collapsed chip a seven-row state table but the expanded field only one settled
example; `test_field_entries_format_per_label`
(`tests/ace/tui/test_tool_runs_header_chip.py:315`) pins the typical-less strings; and
none of the 10 PNG goldens in
`tests/ace/tui/visual/test_ace_png_snapshots_tool_runs_header.py` ever calls
`toggle_header_expanded` (verified — zero expanded-header visual coverage).

## Sibling bugs in the same formatter

The divergence is not just `typ`. Found independently by 3–4 of 5 researchers and
verified by me in `tool_runs_field_entries()` (all confirmed):

1. **Waiting runs render as red `⚠ silent`.** The silence check at
   `header_chip.py:400` has no `run_waiting_ahead()` guard. Commit `a144e9eadd` added
   waiting-state rendering to the chip, row chips, Runs card, links, and Admin Center
   — and missed this one function. It directly contradicts
   `docs/reference/tui/agents-deck-panels.md:113` ("the run is never shown as
   silent"). Latent today only because slot limits are off by default (cld checked:
   no waits recorded on athena/apollo in 30 days); it fires the first time a limit is
   set. This is proof the two-formatter split has already caused one regression.
2. **`summary.live` merge is missing.** `header_chip_for_node()` unions the glance
   snapshot overlay with `summary.live`, deduped by run id with overlay precedence
   (`header_chip.py:308-315`); `tool_runs_field_entries()` reads only the overlay
   (`header_chip.py:374`). A run visible while collapsed can vanish when expanded.
3. **Settled entries drop duration and finish time** (and stage on silent runs). Chip:
   `⚒ check ✓ 4m01s · 15:31`; expanded: `check ✓ 6c3d5107`. `_settled_fragment()`
   (`header_chip.py:464`) renders glyph + verdict counts only. Also, `_live_choice()`
   never passes `stage=` to the silent branch of `header_chip_text()` even though the
   formatter supports it.

### Admin Center Runs detail

Separate-scope finding (gem, verified against the committed golden
`tool_runs_admin_runs_120x40.png`): **Admin Center → Tools → Runs detail** calls
`render_tool_run_block()` without `now_s` and without overlaying the live glance
(`src/sase/ace/tui/modals/tool_runs_pane_render.py:176-181`), so live runs there show
`? untriaged` instead of stage/elapsed/typ/waiting. Keep it out of this patch; filed as
follow-up task bead `sase-1yp` (small, root cause known).

## What typ means and why the estimator stays untouched

`typical_ms` is computed in Rust (`sase-core`
`crates/sase_core/src/tool_run/store/query.rs` `typical_duration_for`): the upper
median of `duration_ms` over at most the latest 30 native `succeeded`/`failed` runs in
the last 30 days matching (project, tool name, definition digest, extra-args digest).
Both `ToolRunGlance` and `ToolRunBrief` already carry it into Python
(`src/sase/core/tool_run_views.py:172,245`). Under `decisions:rust-core-required` the
statistic stays in Rust; nothing is missing there, so **no sase-core edits and no
`sase-core-revision.txt` bump**.

cld quantified how loose the number is by replaying the rule over 1,111 athena `check`
runs: the median run lands at 0.97× its `typ` (well-centred), but only 19% of runs fall
within ±25% and 26% take more than twice as long (middle 80% spans 0.12×–3.61×, since
`check` scopes tests to the diff). Conclusion shared by all: `typ` answers "is this
unusually long?" loosely and "when will it finish?" badly. Keep it a reference value;
never an ETA, progress bar, or countdown (`decisions:record-before-admit` counsels the
same). Ad-hoc commands (~⅓ of runs) never get a `typ`; ~96% of named-tool runs have
one.

## Critique and alternative approaches

**Good idea, yes — but the literal reading ("append `typ` to the expanded line") is
the wrong patch.** Converging reasons from all five reports:

- `typ 21m00s` without the elapsed `10m36s` beside it is useless — and the nearby
  session elapsed (`31m25s` in the screenshot) includes prior turns, so the reader
  would compare against the wrong number (gem).
- Patching only the string leaves two formatters to drift again; the waiting bug shows
  drift has already happened once (cld, gem, cdx).
- It would leave the [three sibling parity gaps](#sibling-bugs-in-the-same-formatter)
  in place.

[The header-paths diagram](#figure-shared-header-paths) traces how one shared live
merge and state formatter would give both header views the same body, the expanded
entry adding the short run ID and handoff.

<div id="figure-shared-header-paths">

```mermaid
---
title: "How does sharing the header renderer prevent drift?"
accTitle: "Current and proposed live header rendering paths"
accDescr: "Today separate collapsed and expanded formatters consume different live sources. The proposal shares both the live merge and state formatter, retaining chip content and appending run identity in the expanded view."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 20
    wrappingWidth: 260
---
flowchart TB
  subgraph TODAY["Today · separate live paths"]
    direction TB
    TE["`**Expanded formatter**<br/>Glance overlay only`"]
    TC["`**Collapsed formatter**<br/>Merges both live sources`"]
    TEOUT["`**Expanded entry**<br/>Progress · ID · handoff`"]
    TCOUT["`**Collapsed chip**<br/>Stage · elapsed · typical`"]
    TE -->|renders| TEOUT
    TC -->|renders| TCOUT
  end
  subgraph PROPOSAL["Proposed · shared live path"]
    direction TB
    MERGE["`**Shared live merge**<br/>Overlay + summary.live`"]
    FORMAT["`**Shared state formatter**<br/>One body for both views`"]
    PCOUT["`**Collapsed chip**<br/>Preserve existing content`"]
    PEOUT["`**Expanded entry**<br/>Same body + ID + handoff`"]
    MERGE -.->|feeds| FORMAT
    FORMAT -.->|renders| PCOUT
    FORMAT -.->|renders| PEOUT
  end
  TODAY ~~~ PROPOSAL
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class TC,TCOUT focus
  class TE,TEOUT risk
  class MERGE,FORMAT,PCOUT,PEOUT outcome
  class MERGE,FORMAT,PCOUT,PEOUT proposed
  style TODAY fill:none,stroke:#3B78C2
  style PROPOSAL fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

_The proposed shared live merge and state formatter preserve collapsed content while expanded entries append the run identifier (ID) and handoff._

</div>

The reports split on how far to go: grk wanted the minimal live-only fragment; cdx
wanted shared fragments plus the merge/waiting fixes while keeping two layouts;
cld and gem independently converged on **unifying both renderers on the chip's
formatter**, and cld prototyped it: net **−60 lines**, 199 tool-run tests passing,
only 2 failures — both pinned old strings. mus additionally wanted `typ` on the
*collapsed settled* chip; gem explicitly argued to keep collapsed settled compact
(width), and cld left settled `typ` out of headers entirely. The prototype evidence
plus the recurrence-prevention argument decide it: **unify**
([see recommendation](#recommended-solution)), and keep the collapsed chip
byte-identical in this patch (mus's collapsed-settled idea is rejected: 4 of 5
against, and it would churn all 10 collapsed goldens).

## Recommended solution

Python-only change in this repo, built around one invariant:

> **For every run state, the collapsed chip's text (minus the leading `⚒`/glyph
> prefix and trailing `+N`) must be the leading fragment of the matching expanded
> `Tool runs:` entry; the expanded entry then appends ` · {short_id}{handoff_suffix}`.**

Target rendering (live, the reported case):

```text
Tool runs: ⚒ check · test (scoped) 21/21 · 10m56s / typ 21m00s · 6cbe7e43 → proc cwp3j0h4pty4
```

Settled (chip parity — duration and finish time appear; `typ` stays off settled
entries in both states, matching today's chip):

```text
Tool runs: ⚒ check ✓ 4m01s · 15:31 · 6c3d5107
```

### Behavior rules

- Live entries print stage (when present), `k/n` progress, and
  `elapsed / typ {typical}` via the existing `format_min_sec`; `typ` segment omitted
  when `typical_ms is None` (no placeholder). Amber threshold unchanged.
- Waiting entries read `◷ … waiting for {key} ({N} ahead)` in amber — never silent
  (restores the documented contract).
- Silent/starting/stopping keep today's words; pass `stage` through to the silent
  branch in both renderers (gem verified the silent golden fixture has
  `current_stage=None`, so no golden churn).
- Live rows come from the shared overlay + `summary.live` merge with overlay
  precedence — extract the merge from `header_chip_for_node()` and use it in both.
- Multi-label nodes render **one entry per line** (hanging indent under
  `Tool runs: `); single-label nodes stay on one line. Entries now contain internal
  ` · ` separators, so the current ` · `-joined single line would blur entries
  together. cld measured only ~4% of agents ran >1 tool label in 30 days, so the
  height cost is rare. Plain indented lines in `append_tool_runs_field()` suffice; do
  not build the `ResponsiveToolRunsSection` grid unless narrow-width wrapping proves
  ugly in screenshots.
- Header times remain render-time snapshots. **No 1 Hz ticker** — the header module
  documents the no-repaint-loop contract (plan D6), and `tui_perf.md` rules 1/10
  forbid it; the `⚒ Runs` card already owns live ticking. Rendering stays pure over
  in-memory rows: no store/history queries on this path (`summaries.py` keeps loading
  on the enrichment worker).

### Code steps

1. `src/sase/tool/view_vocabulary.py`: expose the live `elapsed / typ` fragment (and
   the state-body builder) so both surfaces share it; keep `header_chip_text()` output
   byte-identical for existing collapsed cases.
2. `src/sase/ace/tui/tool_runs/header_chip.py`: extract `_merged_live_runs(...)` from
   `header_chip_for_node()` and a per-run `_render_live(run, …)` sibling to
   `_render_settled()`; rewrite `tool_runs_field_entries()` to delegate to the shared
   renderer and append ` · {short_id}{suffix}`; delete the then-unused
   `_live_progress()`/`_settled_fragment()`/`_age_word()` helpers (confirm each is
   truly unused — Symvision flags leftovers; see `symvision.md` memory if lint fires).
3. `_agent_display_header_metadata_sections.py`: one entry per line with hanging
   indent; style body in the entry's semantic style, id/handoff tail dim (optional
   polish).
4. Docs: update the expanded-field sentence in
   `docs/reference/tui/agents-deck-panels.md` (~line 141); `docs_writing.md` memory
   applies.

No keymap or `default_config.yml` changes. No new refresh paths.

### Tests (deliverable, not optional)

- **Anti-drift parity test** (the one that prevents recurrence): for every run state,
  assert the chip text (normalized as above) prefixes the expanded entry (cld's rule).
- Regressions: live with/without `typical_ms`, with/without stage counts (no doubled
  age word), amber past typical, waiting >60 s says "waiting" (never `⚠ silent`),
  `summary.live`-only run still renders expanded, multi-label → multi-line, settled
  entries carry duration + finish time, handoff suffixes and short ids preserved.
- Update the two pinned tests: `test_field_entries_format_per_label` (line 315) and
  `test_expanded_metadata_renders_tool_runs_field` (line 441) in
  `tests/ace/tui/test_tool_runs_header_chip.py`.
- **Add expanded-header PNG golden(s)** (live run with `typ`, ideally also a
  multi-label node) in `test_ace_png_snapshots_tool_runs_header.py` — all 10 existing
  collapsed goldens must stay pixel-identical. Read `tui.md` → `tui_screenshot.md`
  memory before touching snapshots; `just fix-tui-screenshots` + report review.
- Implementer must read `lint_and_test.md` and run `just fix` / `just check`
  (`decisions:check-full-is-explicit`: no `check-full` unless instructed).

cld's prototype perf probe found no added cost at a 500-line prompt and most of the
3,000-line repaint cost pre-existing; no perf mitigation needed beyond keeping
rendering pure.

### Coordination with in-flight work

**Coordination note for the plan:** epic `sase-1ih` ("tools:/bg: top-bar split and ⚒
tool-run visibility in tribes and clans") is in progress, its open phases touch the
ToolRun live glance (sase-1ih.2 adds a join fact in sase-core plus the Python mirror)
and Agents-tab headers/rollups (sase-1ih.4/.5), and its epic bead records a Full CI
failure in `test_ace_png_snapshots_tool_runs_header.py` — the same file this task adds
goldens to. Check for in-flight collisions (glance fields, header seeding helpers,
goldens) when sequencing this work.

## Open questions with recommended defaults

1. **`(typ …)` on settled expanded entries** (gem/mus wanted it, matching the Runs
   card; cld/grk left it out)? **Default: leave out.** Strict chip parity keeps the
   invariant simple and testable; the `⚒ Runs` card already shows settled
   `4m12s (typ 4m13s)` one jump away. Trivial follow-up flag if wanted later.
2. **Sample count (`n=`) in the header?** **No** — stays in the CLI and catalog pane
   (unanimous).
3. **`typ` on waiting/silent/starting/stopping entries?** **No** — no meaningful
   elapsed to compare (unanimous).
4. **Dedupe the collapsed `⚒ check · 2m · 2m13s` redundancy** (stage-less live rows,
   spotted by gem)? **Defer** — it changes collapsed chip strings this patch otherwise
   keeps byte-identical; note it for a cosmetic follow-up.
5. **[Admin Center Runs-detail live bug?](#admin-center-runs-detail)** **Separate small
   task** (bead `sase-1yp` filed and ready); ~10 lines + one golden rebaseline,
   different blast radius.
6. **Structural header nudge** (header only refreshes on the 30 s lane / drift probe,
   so expanded elapsed is a snapshot — gem traced why the video showed `10m36s`
   static)? **Out of scope**; if ever wanted, trigger on structural glance changes,
   never wall-clock.
7. **Narrow-pane collapsed clipping** (120-col split can clip `typ` even collapsed —
   grk/gem)? **Out of scope**; the expanded fix actually mitigates it by giving `d` a
   complete view.

## Task and provenance

Consolidated by the lead researcher (research.9b) on 2026-12-14 for the Bob task
`~/bob/sase.md` `^fix-sase-tool-typ-runtime`:

> Fix `sase tool` typical runtime, which only seems to show when the deck header is
> collapsed!

This merges five independent reports — `tool_runs_expanded_header_parity__cdx.md`,
`__cld.md`, `__grk.md`, `__mus.md`, `__gem.md` (same directory) — plus my own
verification of every load-bearing claim against the sase checkout at `534c897997`.
Evidence: `~/bob/img/20261214_182926.png` (red callout around `typ 21m00s`) and
`~/bob/vid/20261214_182858.mp4` (three `d` keypresses toggling the header).

- Five sibling reports in this directory (cdx, cld, grk, mus, gem); grk's rendered
  figure files (`fix_sase_tool_typ_runtime__grk_paths.*`) accompany its report.
- My own verification this turn: `header_chip.py:282-491`,
  `view_vocabulary.py:232-345`, `agents-deck-panels.md:113`, pinned test line numbers,
  absence of `toggle_header_expanded` in the visual suite, `tui_perf.md` memory,
  decisions roster (`rust-core-required`, `record-before-admit`,
  `check-full-is-explicit`).
