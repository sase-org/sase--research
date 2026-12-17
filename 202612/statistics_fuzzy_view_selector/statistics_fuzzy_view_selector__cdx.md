# Statistics in two keys, with a search box when you need it

**Design research for `sase.md#^stats-fuzzy-views` · cdx · 17 December 2026**

**Yes, replace the inner strip. Keep the short paths.** Put a clickable **0 View  Overview ▾** control where the current heading names the view. Press `0` or `'` to see every destination, already focused for typing. Press `4` to go straight to Providers, or type `pv` and press Enter. Keep `[` and `]` for browsing. Someone who knows `04` can keep typing it without waiting for the menu.

The gain is finding a view without remembering a number and fitting more reports on the same screen. A search-only design would make the fastest existing jumps slower. The most important quality test is whether a person can switch by memory, stop halfway to look, and finish by name, all with the same first key.

## What the task actually asks for

I read the task, its attachment `img/20261217_103326.png` and its dependent `^usage-stats-view` in Bob. The red outline encloses **01 Overview through 09 Footprint**. Above that are the Admin Center sections, including **5 Projects** and **6 Statistics**. Below it are a description, range, project and report. Preserve those boundaries. In particular, **5 Projects** manages projects and **03 Projects** shows their statistics. Mixing both in one global search would introduce a new ambiguity.

The dependent task asks for provider usage trends, a matching `sase stats usage` command and consideration of provider drilldown. This task should make room for that view. Keep the graph, provider selection, data model and CLI in the dependent work. A drilldown within Usage should stay inside Usage, like the area within Footprint.

### Why change a working strip?

At SASE `c7e9eadf5d` I measured Rich cell lengths with the actual `_VIEW_TABS` and `PanelTabStrip._build_content(tier)`, Overview active. I then appended a hypothetical `10 Usage` with compact label `Usage` and micro label `Use`. These are **inner content widths**, before the terminal loses space to the surrounding modal.

| Catalog | Full | Compact | Micro |
| --- | ---: | ---: | ---: |
| Nine views today | 145 | 101 | 66 |
| Ten with the example Usage row | 158 | 110 | 73 |

Statistics selects full at 150 cells, compact at 100–149 and micro below 100. That leaves a one-cell shortfall even today at exactly 100. With the example tenth view, 150, 100–109 and 70 are all problem widths. The 90×30 golden already asks people to distinguish `Proj` from `Prov` and `Prf`. On the wide screen in Bob the strip fits, but it repeats the current title and competes with the outer tabs. Removing it gives one row back to the report at every width.

There is also a hard input limit. `statistics_pane_actions_views.py::on_key` consumes **one** decimal after the opener and subtracts one. `01` immediately selects Overview. `00` re-arms. A displayed `10` would start with an Admin Center digit. Extending the existing hint to `1–10` would advertise a sequence that cannot work. The strip geometry and dispatch are separate problems.

| Alternative | Benefit | Cost |
| --- | --- | --- |
| Fit or scroll the existing strip | Keeps visible destinations and one-click mouse access | Still needs a new jump grammar. Hidden or abbreviated destinations get harder to recognize. |
| Search only | Scales and permits full names | Even a one-letter match needs opener, letter and Enter. An exact jump today costs two. |
| Auto-open on a unique match | Sometimes saves Enter | Typing `prov` can switch before the user finishes `providers`. Trailing keys can reach commands in the new view. Adding a view changes when this happens. |
| **One searchable menu with stable digit shortcuts** | Known jumps stay fast. The first press teaches the shortcuts. New rows remain searchable. | Loses the always-visible inventory and costs a second click with the mouse. The heading must visibly invite interaction. |

## The proposed experience

The Admin Center already says **Statistics** in its active tab. Use the existing one-line heading for a scope control matching the nearby range and project controls. Keep the current description below it and freshness right-aligned. The whole control, including its label and chevron, is one mouse target. The timestamp is outside it.

```text
 5 Projects   │   6 Statistics   │   7 Tools
──────────────────────────────────────────────────────────────────────────
 0 View  Overview ▾                                       updated 10:32:55
             › Scan run outcomes, work totals, and trends.
 t/T Range  Last 7 days                                  p/P Project  sase
```

Use the Statistics pink for the keycap, the normal high-contrast foreground for the view name and quieter text for the chevron and time. Keep the right edge available for **refreshing**, **stale** or **load failed**. Shorten a healthy timestamp first when space runs out. Preserve the full active name wherever it fits. Retain the bracket hints in the pane, remove `0N`, and teach the explicit keys in `?`. Keep the opener visible even in Footprint, whose current hint row is already crowded.

**Open from Overview.** The list is in catalog order and the current row starts highlighted. The query is empty on every open. Keep the search field focused while the highlighted row moves.

```text
╭──────────────────────────────────────────────────────────╮
│ Switch Statistics view                            9 of 9 │
│   Type a view name…                                      │
│                                                          │
│ ›  1   Overview                                ● current │
│    2   Runners                                           │
│    3   Projects                                          │
│    4   Providers                                         │
│    5   Activity                                          │
│    6   Macros                                            │
│    7   Plans & Questions                                 │
│    8   Perf                                              │
│    9   Footprint                                         │
│                                                          │
│ Scan run outcomes, work totals, and trends.              │
│ 1–9 open     ↑↓ move     Enter choose     Esc cancel     │
╰──────────────────────────────────────────────────────────╯
```

**Compare Projects with Providers.** From Projects, type `pro` and move down once. The text cursor stays in the field. Only the description at the bottom follows the highlight. The report behind the dialog still shows Projects. The sketch omits unused rows.

```text
╭──────────────────────────────────────────────────────────╮
│ Switch Statistics view                            2 of 9 │
│   pro▏                                                   │
│                                                          │
│        Projects                                ● current │
│ ›      Providers                                         │
│                                                          │
│ Compare model usage, success, and runtime.               │
│ ↑↓ move          Enter choose           Esc cancel       │
╰──────────────────────────────────────────────────────────╯
```

Use a single thin pink outline on the themed surface, aligned digits, a subtle full-row selection with a visible `›`, and bold underlined matching characters. Mark **● current** independently of the highlight. That distinction survives a light theme, monochrome output and a user moving away from the active row. Use Rich `Text` for result strings and any echoed query so characters such as `[` stay literal. Avoid nested borders, a different color per view or a live chart preview.

Aim for 60 cells wide, capped by the available width. A 56-cell interior fits the longest existing `compact_description`. Show up to ten rows, bounded by available height, with scrolling for more. Keep the field, list origin and footer stable as text changes. On a short screen, drop the spacer and caption before sacrificing the selection or Escape hint. On a narrow screen, reduce `● current` to `●` and trim the footer before truncating names. Use measured cells. A 90×30 terminal should easily show all nine full labels. Use the same layout on a very wide screen.

This follows the [VS Code Quick Pick guidance](https://code.visualstudio.com/api/ux-guidelines/quick-picks) on brief detail and useful cues, and the [W3C editable combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/) and [modal dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) keyboard conventions for editing, explicit acceptance, Escape and focus return. Those are interaction precedents for a terminal interface.

## Keyboard contract and deliberate requirement changes

These are design choices beyond the short Bob request. Counts start with Statistics focused and count each key event, including Enter.

| Intent | Default input | Keys | Result |
| --- | --- | ---: | --- |
| Browse next or previous | `]` or `[` | 1 | Wrap in `VIEW_ORDER` |
| Known destination | `04` or `'4` | 2 | Providers immediately |
| Find by a distinctive letter | `0 q Enter` | 3 | Plans & Questions |
| Disambiguate | `0 pj Enter` or `0 pv Enter` | 4 | Projects or Providers |
| Back out | `0 Esc` | 2 | Same report and focus |
| Future Usage | `0 u Enter`, or `00` with the proposed slot | 3 or 2 | Only after Usage exists |

For nine views in a ring, choosing the shorter bracket direction averages 2.5 presses to the other eight destinations. Choosing one bracket for either neighbor and a two-key jump otherwise averages **1.75**, with a maximum of two. This calculation assumes equally likely destinations. I did not measure user behavior. A fuzzy selector earns its place when you do not know the number.

1. **Keep both existing openers.** `ace.keymaps.statistics.select_view` defaults to `0` and `jump_to_entry` to `apostrophe`. Both open the same picker. Keep `[`, `]`, Overview tile clicks and the outer section keys. Avoid a third opener or making `/` global within Statistics. Footprint already uses `/` to find a feature. Outside the picker, bare `1`–`9` still belong to Admin Center. A focused custom-range editor owns its input.
2. **Replace the armed prefix with a real input field.** While open, `q` searches Questions, `j` can complete Projects, and `k` is text. `Esc` cancels just the picker in one stroke. This deliberately changes `0 q` and `0 Esc`, which currently dismiss Admin Center. Other letters no longer fall through to filters, refresh or Footprint decisions. Keep `''` as empty-query cancellation with the default jump key. Do not reserve a custom printable opener such as `p` once inside. With a query, even digits are text. Paste never triggers a shortcut. The first Escape after `0` or `'` closes only the menu. A subsequent Escape follows normal Admin Center behavior.
3. **Make digits stable shortcuts, independent of result position.** With a truly empty field, `1` through `9` open the existing IDs in the shown order, immediately. Keep `00` open and empty today. When Usage lands, explicitly give it the free `0` digit, changing `00` from re-arm to jump at that point. Call out that change with Usage. No timeout, `10` parsing or renumbering. Future views without a digit still get search, click, arrows and brackets. Use a small TUI-only ID-to-digit mapping next to the picker. Never assign digits by enumerating filtered rows. Test the exact assignments. The registry alone supplies the rows and their order.
4. **Use explicit acceptance for text.** On edits, select the top match. On clearing, restore catalog order and the current ID. Up/Down, Ctrl+P/N and Shift+Tab/Tab move through matches and scroll the highlight into view. Keep Tab local to this screen. Enter or a row click accepts that ID. With no matches show “No views match …” and “Backspace to edit · Esc cancel”, clear the highlight and ignore Enter. Accepting the current ID closes without reloading. No ordering by recency or remembered query.
5. **Charge the extra click consciously.** The heading opens the menu and a row opens the report. Make both targets generous, with hover feedback. Keep Overview tiles as direct mouse links. If frequent mouse switching proves painful, test small previous/next targets beside the control before considering a second permanent strip.

## Search evidence

Use `src/sase/core/fuzzy_facade.py`, already used by `existing_definition_entries.py`. For each full label, call `fuzzy_match(trimmed_query, label)` and sort matches by `fuzzy_sort_key(match, label)`, then catalog position for exact ties. Bypass scoring for an empty query. Apply half-open character runs directly to the label **before** adding padding, digits and metadata. Never use terminal cell offsets as string indices.

I ran this against the nine real labels plus a synthetic Usage. The local wheel was `sase-core-rs 0.46.8`. The Rust matcher `crates/sase_core/src/editor/fuzzy.rs` has identical Git blob `f2f641e0` at `v0.44.2` (the Python package pin), `v0.46.8` and the CI revision `4d19cad6`.

| Query | Observed order or result |
| --- | --- |
| `p` | Perf, Projects, Providers, Plans & Questions, Footprint |
| `pro` | Projects, Providers |
| `pj` / `pv` | Only Projects / only Providers |
| `q` / `pq` | Only Plans & Questions. For `pq` the runs are `[0,1)` and `[8,9)`. |
| `pf` | Only Perf |
| `u` | Usage, Runners, Plans & Questions |
| `performance` / `plans_questions` | No label matches |

For the last case, allow an **exact** case-insensitive fallback to the canonical ID, CLI name or an explicit alias such as `performance` for Perf. Show why a hidden alias matched in the caption. Do not highlight offsets from the alias in the label. Keep broad descriptions and metric glossaries out of matching. “Usage” occurs in several descriptions already. Searching the prose would dilute short matches. The shared engine matches ordered characters, so don't promise spelling correction.

A warm microprobe of 1,100 ten-label rank-and-sort passes took about 7.5 µs median and 16.4 µs p95 on this host. That excludes widget updates, mounting and rendering. It supports synchronous in-memory ranking without a search debounce, new index, worker or external finder. Reuse the existing Rust behavior per `decisions:rust-core-required`. Keyboard policy, formatting and selection are presentation logic. No backend change is needed for this task.

## Implementation and the timing trap

TUI file names below refer to `src/sase/ace/tui/` and its `modals/` directory. This is a design study. All sketches are illustrative, and the prototypes ran in memory.

**1. Replace only the inner navigation.** In `modals/statistics_pane_layout.py` remove the local `_VIEW_TABS`, thresholds and `#statistics-views` strip. Adapt `#statistics-heading` and `styles.tcss`, preserving the status, description rail, scope, range editor, tiles and scroll container. Update the trigger from the same heading refresh as the caption. In `statistics_pane_actions_views.py` remove the old strip message handler, the strip update in `_set_view` and pending-number interception. Retire `_pending_view_select` in `statistics_pane.py` and its range hint in `statistics_pane_rendering.py`. Leave the shared `PanelTabStrip` and outer tabs alone.

**2. Use one typed return value.** Add a small `StatisticsViewPickerModal(ModalScreen[StatisticsView | None])` with `FilterInput` and `OptionList`. Follow the [Textual screen callback pattern](https://textual.textualize.io/guide/screens/) and the local `statistics_pane_actions_filters.py::action_focus_macro` push site. Build from `src/sase/stats/registry.py::STATISTICS_VIEW_SPECS` even during loading, empty and failed reports. Set each `Option.id` to `spec.id`. Validate the [selected option ID](https://textual.textualize.io/widgets/option_list/) against the current visible options, ignoring superseded events. A filtered row index has no meaning in `VIEW_ORDER`.

Borrow the look of `statistics_macro_picker_modal.py`. Its substring matcher and the `j/k/q` interception in both that picker and `statistics_footprint_finder_modal.py` break valid view queries. The Agents tab picker also uses substring search. Reuse components selectively. No shared picker rewrite is necessary.

**3. Keep keystrokes in order.** I used an in-memory Textual 8.0.1 harness with subclasses of the real `ConfigCenterModal` and `StatisticsPane`, recording outer digit dispatch and view calls, suppressing seed and data work. A normal Pilot press of `04` passed on the current code. Posting both Key events without yielding could route `4` to the outer tab handler. A simple new modal also let its text input swallow the digit. A priority digit alone could overtake a queued `p` in `0p4`. The failures appeared under synthetic input. They do not establish how often users encounter them.

The following combination worked in the probe.

- Give the two pane openers priority **only when the pane owns focus**. Await the UI mount from `push_screen(picker, callback)`, never a data load or the user's decision. Protect the competing `c` transition too. In the probe, making the editor opener priority and setting focus synchronously with `screen.set_focus` kept a burst of `c0'` in the editor. Test remaps and other focus owners before adopting any priority change.
- Let the focused input process text, navigation and acceptance in order. For the fast digit path I used modal priority bindings and an input `check_consume_key` override that yielded a digit only for an empty field with no queued input messages. Otherwise the input's own `on_key` rechecked the live value when the key arrived in order, handling a shortcut only if still empty. `history_pane.py` shows a local key-consumption override. Textual documents [priority](https://textual.textualize.io/guide/input/), [input consumption](https://textual.textualize.io/widgets/input/) and [queue size](https://textual.textualize.io/api/message_pump/). Queue size gives only a conservative hint. It cannot guarantee event order. Keep the ordered fallback. Prefer a simpler mechanism if it passes the same burst tests.
- Before moving or accepting, reconcile rows with the field's **current** value if it differs from the query last applied. A delayed `Input.Changed` for the same value must leave manual movement alone. Never commit on `OptionHighlighted`. Stop handled events, use a single guarded finish path and ignore events once closing. A second dismissal can pop the parent screen.

The key distinction is between an empty **displayed** query and input still being processed. In the revised prototype the input's narrow exception looked like this.

```python
def check_consume_key(self, key: str, character: str | None) -> bool:
    if key in tuple("0123456789") and not self.value and self.message_queue_size == 0:
        return False  # Let the modal's priority shortcut handle this key.
    return super().check_consume_key(key, character)
```

Pair this with the in-order `on_key` check above. A declined key needs a matching modal binding, including handling an unassigned zero without selecting anything.

I repeated five sequences four times at each of 0, 1, 5 and 15 ms requested spacing via `app.post_message(events.Key(...))`, with no yield between keys at zero and a settle after each sequence. **80 of 80 passed** in the revised probe. `0402` selected Providers then Runners, `0p4 Enter` left `p4` in the open field, `0pro Down Enter` picked Providers, `0q Enter` picked Plans & Questions and `0pj Enter` picked Projects. The probe exercised input dispatch in isolation. Full ACE integration, rendering and key-to-paint latency still need verification. Keep both ordinary Pilot tests and queued bursts in the implementation.

**4. Commit one view and preserve scope.** On return, verify that the pane is still mounted and active. Restore its focus on both paths. Only a valid choice goes to `_set_view`, shared with brackets and tiles. That keeps ID validation, `xprompts` migration, same-view suppression, Footprint view recording and `_selection_changed` centralized. Opening a modal may itself be recorded by `_app_watchers_footprint.py`. Browsing must generate zero **Statistics view changes** and zero picker-driven loads. Normal refresh and pending background work can still complete.

Keep range, project, macro focus, grouping and Footprint lens/actor/area where they are. Continue to resolve human-facing project names through the existing display snapshot (`decisions:project-labels-never-keys`). A provider filter or new scope is outside this change. Preserve Perf’s global indication. Reuse a compatible composite snapshot for Overview → Providers. Projects, Perf and Footprint have distinct payload requirements. Keep the existing debounce, generations and worker guards in `statistics_pane.py` and `statistics_pane_workers.py`.

One edge deserves a regression test. `_set_view` currently checks whether the payload can paint the destination. That alone does not establish that its range and filters are still current. Switch during a range reload and fail the next refresh after a cached switch. Require both scope compatibility and renderability, update painted identity on a valid reuse, and immediately show loading for incompatible content so an old chart cannot sit under a new title. Use `_result_matches_selection` and `_result_paints_view` together. Comparing the full old and new identities for equality would defeat cross-view reuse because they include the view ID.

## What should gate release

- **Input and focus.** Test every digit via both openers, wraparound, empty `00` and `''`, remapped `f4`, a printable remap, `q/j/k`, paste, no results, cancel, mouse, Tab containment, same-view acceptance and re-opening. Exercise focused range input, Macro focus and the Footprint finder. Verify no review action fires while typing. Add a synthetic tenth and eleventh row without exposing either to users.
- **State and rendering.** Cover refresh while filtering, delayed Projects code and Footprint card completions, stale/error recovery, and a switch away before callback. Update `tests/ace/tui/test_statistics_view_number_select.py`, `test_statistics_pane_view_navigation.py`, `_statistics_pane_ui_helpers.py`, `test_panel_tab_strip_compact.py`, scope header, help and binding tests. Keep shared strip coverage. Replace assertions about internal pending flags with visible outcomes, focus, load counts and view IDs.
- **Visual review.** Check wide, 120×40, 90×30 and short/narrow layouts, light and dark, open, filtered, current versus highlighted, empty and long status. Inspect the changed Statistics PNGs under `tests/ace/tui/visual/` and a live `sase screenshot` after implementation. Verify the newly available report row, aligned text and actual hit targets. Use the targeted `just fix-tui-screenshots` workflow and inspect its report.
- **Truthful help.** Keep `src/sase/default_config.yml` and `keymaps/app_keymaps.py` defaults unchanged. Update `keymaps/metadata.py`, `src/sase/config/sase.schema.json`, `statistics_help_modal.py`, pane hints and effective-key display, including remaps and missing bindings. Replace the fixed `01–09` instructions in `docs/reference/tui/{admin-center,global-controls,machines-and-tools}.md` and `docs/contribute/telemetry.md`. Regenerate keymap/config references and the Footprint catalog through the project recipes. Deliver one complete change without a parallel legacy strip or permanent switch.
- **Try it with a person.** Start in Overview and ask for Providers without mentioning a key. Then ask them to compare Projects and Providers twice, find Questions by name and cancel a search from Footprint. Watch for attempts to use outer Projects, waits for the menu before typing, and confusion between current and highlighted. If the opener is missed, improve the heading before adding commands.

## Recommended solution

Ship one **searchable Statistics view menu** in the heading, opened by `0`, `'` or click. Keep bracket navigation and the nine known two-key jumps. Let the user type freely and confirm a name with Enter. Reserve `0` inside the empty picker for Usage when it ships. Keep all view changes behind `_set_view` and prove that a fast sequence cannot accidentally leave Statistics. That gives the user a short path today and a clear place for the next report.
