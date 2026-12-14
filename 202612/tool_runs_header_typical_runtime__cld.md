# Showing the typical runtime in the expanded agent header

Independent research by **cld**, 2026-12-14, for the `^fix-sase-tool-typ-runtime` task in `~/bob/sase.md`:

> Fix `sase tool` typical runtime, which only seems to show when the deck header is collapsed!

**Recommendation: fix it, but not by adding `typ` alone. Make each expanded `Tool runs:` entry reuse the collapsed chip's text, then add the run id after it.**

- The typical runtime is one of several things the header drops when you expand it. Elapsed time, the current stage, finished durations and finish times go too.
- The cause is a second, shorter formatter for the expanded row. Deleting it fixes every gap at once.
- I built this in a scratch copy. It removes about 60 lines net, and only two tests failed, both because they pin the old text.
- It is a small Python-only change that one agent can do. It needs no `sase-core` change, feature flag or epic.

Nothing has been changed in the repo. I read `sase` at `534c897997` and `sase-core` at `3fcd576d`.

## What is wrong

These are the two states of the same run in your recording:

| Header | Text |
| --- | --- |
| Collapsed | `⚒ check · test (scoped) 21/21 · 10m36s / typ 21m00s` |
| Expanded | `Tool runs: check 21/21 6cbe7e43 → proc cwp3j0h4pty4` |

The data is there. The expanded row already reads the typical runtime, but only to decide whether to turn amber (`src/sase/ace/tui/tool_runs/header_chip.py:418`). It never prints the number. So a slow run turns amber when expanded, with nothing on the row to say why.

The collapsed chip gets its text from `header_chip_text()` in `src/sase/tool/view_vocabulary.py`. The expanded row builds its own text in `tool_runs_field_entries()` (`header_chip.py:352`). The two have drifted apart.

**This looks like a gap in the original plan, not a choice.** Section 3.7 of `plan:202609/tool_runs_tui_surfaces.md` gives the collapsed chip a seven-row table of states. The expanded field gets one example, for finished runs only: `check ✗ 3 NEW 6c3d5107 · test ✓ 81ef0cb1`. It never says what a live run should look like.

### What else the expanded row loses

I ran both formatters on the same inputs:

| Run state | Collapsed chip | Expanded row today |
| --- | --- | --- |
| Running | stage, position, elapsed, `typ` | position only |
| Passed | `✓ 4m01s · 19:25` | `✓` |
| New failures | counts, duration, finish time | counts only |
| Timed out | `⊘ timed out at 4m01s · 19:25` | `⊘ killed · timeout` |
| Waiting for a slot, over 1 minute | `⚒◷ check · waiting for check (2 ahead)`, amber | `check ⚠ silent 10m`, **red** |
| Known to the node summary but not yet in the live snapshot | shown | missing |

The waiting row is a real bug. The docs say a waiting run "is never shown as silent". The commit that added waiting (`a144e9eadd`) updated the chip and missed this row. You won't have seen it, because slot limits are off by default and neither athena nor apollo recorded a wait in the last 30 days. It would appear the first time you set a limit.

## Is this a good idea?

Yes. Expanding a header should never show you less, and the fix is cheap.

**I would not do the literal version.** Adding only `typ` gives `check 21/21 / typ 21m00s`, which is not useful without the elapsed time beside it. Adding both to the second formatter works today, but leaves two formatters to drift again. The waiting bug shows that has already happened once.

**Don't read too much into the number.** `typ` is the median of up to 30 earlier runs of the same tool from the last 30 days. I replayed that rule over athena's `check` runs (1,111 runs with at least one earlier sample):

| Question | Result |
| --- | --- |
| Is the median centred? | Yes. The middle run took 0.97× its `typ`. |
| How many runs landed within 25% of `typ`? | 19% |
| How many took more than twice as long? | 26% |
| Where did the middle 80% fall? | From 0.12× to 3.61× `typ` |

The wide spread makes sense, because `check` chooses its tests from your diff. So `typ` answers "is this unusually long?" loosely, and "when will it finish?" badly. The original plan's "never an ETA" rule is right, and this fix should not add a progress bar or countdown.

It also won't always appear. On athena, 96% of named-tool runs had at least one earlier sample. Ad-hoc commands, about a third of all runs, never get a `typ`.

## Options

| Option | Fixes `typ` | Fixes the rest | Can drift again | Verdict |
| --- | --- | --- | --- | --- |
| A. Append `typ` only | Partly, with no elapsed time | No | Yes | Too narrow |
| B. Append elapsed and `typ` to the second formatter | Yes | No | Yes | Fine as a five-line stopgap |
| **C. Share the chip's renderer, then add the run id** | Yes | Yes | No | **Recommended** |
| D. Keep the collapsed line pinned above the expanded fields | Yes | Mostly; the waiting bug stays | Yes | Repeats the other chips and costs rows |
| E. Move the wording into `sase-core` | Yes | Yes | No | Wrong layer |

On E: Rust already owns how `typ` is calculated, and that part is correct. The wording and layout are display code, which the project's Rust boundary rule leaves in Python.

## Changes to the requirements

The task asks only for `typ` in the expanded header. I would change it as follows.

1. **Broadened:** the expanded row must say everything the collapsed chip says about a run. `typ` is one case of that rule.
2. **Added:** a run waiting for a slot reads as waiting, not silent.
3. **Added:** one tool per line. Entries are joined with ` · ` today, and the chip text uses ` · ` inside itself, so two tools on one line would blur together. About 4% of athena's agents ran more than one tool in 30 days, so most headers stay the same height.
4. **Clarified:** when a run has no history, leave `typ` out, as the chip does. Don't print a placeholder.
5. **Left out:** `typ` on finished runs. Neither header shows it today, and the `⚒ Runs` card already does (`4m12s (typ 4m13s)`). This is a judgement call and easy to add later.
6. **Left out:** changes to how `typ` is calculated, and a clock that ticks every second.

## Recommended solution

### Result

```text
Tool runs: ⚒ check · test (scoped) 21/21 · 10m56s / typ 21m00s · 6cbe7e43 → proc cwp3j0h4pty4
```

With two tools, one finished:

```text
Tool runs: ⚒ check · test (scoped) 21/21 · 10m56s / typ 21m00s · 6cbe7e43 → proc cwp3j0h4pty4
           ⚒ test ✓ 4m01s · 19:25 · 81ef0cb1
```

The run id and hand-off go last on purpose. The line grows from 51 to 93 characters, so it will wrap in a narrow panel. The timings sit in the first 62 characters, so the id is what wraps first.

### Code

1. In `header_chip.py`, move the per-run half of `_live_choice()` into `_render_live(run, now_ts, silent_after_s, extra_labels=0)`. `_render_settled()` already has this shape.
2. Move the code that merges snapshot and summary live runs into one helper, and use it for both the chip and the field.
3. In `tool_runs_field_entries()`, build each entry as the rendered text, then ` · `, the short id and the existing hand-off suffix.
4. Delete `_live_progress()`, `_settled_fragment()`, `_age_word()` and `_is_live_state()`, which are then unused. My prototype left the last one behind, and the unused-symbol check would probably flag it.
5. In `append_tool_runs_field()` (`_agent_display_header_metadata_sections.py:202`), write one entry per line, indented under the first.
6. Update the sentence about the expanded field in `docs/reference/tui/agents-deck-panels.md:141`.

No keymap, help popup or config changes are needed.

**Optional, one argument:** the plan also wanted the stage on silent runs (`⚒⚠ check · test (scoped) · silent 2d`). `header_chip_text()` supports it, but the caller never passes it. Once the renderer is shared, passing it fixes both headers.

### Tests

- **The rule itself:** for every run state, the chip's text (without its `+N`) must start the matching expanded entry. This is the test that stops the two drifting apart again.
- **Regressions:** a live run shows elapsed and `typ`; a run with no history shows elapsed and no `typ`; a run waiting over a minute says "waiting"; two tools take two lines.
- **Update two pinned strings:** `test_field_entries_format_per_label` and `test_expanded_metadata_renders_tool_runs_field`.
- **Add one expanded-header screenshot.** All ten existing header screenshots are of the collapsed state, which is how this went unnoticed.

Run `sase tool run check`, then `just fix-tui-screenshots` for the new image.

### What I checked

- **Tests:** against the prototype, 199 tests passed across the tool-run suites, including the header and session screenshots. The two failures are the pinned strings above. I did not run the full `just check`.
- **Scrolling:** the expanded header kept its scroll position while the row changed.
- **Repaint cost:** I compared a changing row with an unchanging one in a rough test harness, on a busy shared machine. With a 500-line prompt there was no added cost (98 ms against 108 ms). With 3,000 lines it rose from 574 ms to 734 ms. Most of that time is spent whether or not the row changes.

### One behaviour to expect

The elapsed time is a snapshot, not a ticking clock. In your recording it moved from 10m36s to 10m41s when the header refreshed. The expanded row will update on the same refresh as the collapsed one. For a live per-second view, use the `⚒ Runs` card.

## Possible follow-ups

I have not filed these.

- **Make `typ` more honest for `check`.** Options are a range (`typ 5–40m`), a sample count, or a comparison with runs that selected a similar number of tests. This needs work in `sase-core` and its own decision. I would only do it if the loose number bothers you.
- **Check other header chips for the same problem.** I compared only the tool-run chip with its expanded field. Retry, queue and wait have separate collapsed and expanded renderers too.
