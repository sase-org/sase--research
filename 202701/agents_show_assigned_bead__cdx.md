# Show the selected agent’s bead

Independent design research for `sase-2ba` · cdx · 1 January 2027

**Build a shortcut to the existing full bead pager.** On Agents, press **`,v`** to view the bead the highlighted node follows. Press **`q`** or **`Esc`** to return. The same action appears as **Show assigned bead** in the **`;`** Command Palette. Keep **`,n`** for adding a note. The two commands should agree on the project and bead whenever both are available.

The strongest reason to build this is the moment before sending a note. A person can see the assignment, check the entire conversation on the bead, close it and write back without finding the ID or moving to another tab. Opening the wrong bead here would be worse than offering no shortcut.

## What is missing today

Agents already offers several ways to see bead information. Each answers a slightly different question.

| Existing surface | What it tells you | Why a direct action still helps |
| --- | --- | --- |
| Main deck and `V` metadata pager | Context about this agent, including a bead summary when available | The summary depends on the row and available metadata. It is part of a longer agent document. |
| `v` and a numbered Beads hint | Full live detail for the particular bead you picked | The list mixes assignments with creations, reads and other touches. It can aggregate multiple producers and show only the newest five. You must first identify the right item. |
| Artifacts → Beads | Browse, inspect and manage work | This involves a different selection, project scope and filters. |
| `:` Command Line | Run a command such as `bead show <full-id>` | Useful when you know the ID or want CLI flags. A selected row can lack a direct ID even when its assignment is knowable. |

The feature earns its place by making **which bead** predictable and eliminating the hunt through hints. If the request were simply to expose full detail somewhere, the existing `v` path would suffice. Keep it for deliberate selection of other beads. Avoid adding another deck, a permanent row or a second detail renderer.

Evidence in the SASE checkout at `d05da8e87e38` includes `docs/reference/tui/agents-main-deck.md` (Bead and Beads sections), `src/sase/ace/tui/actions/agents/_metadata_pager_document.py` and `actions/hints/_view_materialize.py`. Paths below starting with `actions/`, `commands/`, `models/`, `widgets/`, `keymaps/` or `modals/` are relative to `src/sase/ace/tui/`.

## Which key should win?

I compared the shipped `src/sase/default_config.yml` with the effective `ace.keymaps` from `sase config show -k ace`. Both have 33 distinct leader subkeys. Both leave **d e f g i o p q s t v w z** free under comma. All 26 lowercase letters occur somewhere in the app map across tabs. That last count alone says little about availability on a particular row, so I checked the competing actions by scope.

| Candidate | Disposition |
| --- | --- |
| `b`, `B`, `Ctrl+B` | Continue paused agents, lock deck view, reverse deck focus. Even when recovery is rare, giving `b` a second meaning would make its effect depend on unrelated machine state. |
| `,b`, `,B` | Reboot details and capture Agents repro. Neither is free. |
| `v`, `V`, `Enter` | Preserve view hints, metadata and contextual actions such as gate review. Adding an always-present choice to Enter would slow those workflows. |
| `,s` | Good runner-up for **show**. Bare `s` saves marked agents. A missed prefix changes intent, and `s` can also suggest status or search. |
| `,N` | Adjacent to `,n`, but Shift is easy to miss and both `N` on Beads and `,n` mean authoring. |
| **`,v`** | Two unshifted keys. Bare `v` means choose something to view, `,v` means view the assignment directly. A missed comma still lands in a viewing flow. |
| Palette only | Searchable and cheap to teach, slower for repeated inspection. Add it alongside the chord through the same command definition. |

Give the action the stable ID `leader.show_bead`, configurable through `ace.keymaps.modes.leader_mode.keys.show_bead`. Label it **Show assigned bead** with aliases **view bead**, **show bead**, **bead show** and **current bead**. Those exact alternatives matter because the palette supports substring searches. The label alone breaks up “show bead”. Scope it to Agents. The Beads pane has its own Enter action.

**Remapping deserves one small guard.** The leader loader deep-merges overrides, the dispatcher compares raw subkeys in order, and the palette replays a subkey. A pre-existing override on `v` could otherwise leave two advertised actions running the same handler. Honor the existing binding, suppress the colliding new shortcut and its misleading hint, and log the remap path. If the palette can still invoke the action independently, keep it available by name. Otherwise hide the collision there too until remapped. Test an alternate prefix and subkey. Never solve this by reassigning an existing action. See `keymaps/registry_modes.py`, `actions/agent_workflow/_leader_mode.py`, `commands/_mode_commands.py` and `commands/execute.py`.

## Where the content belongs

Bryan’s panel idea has a real advantage. The Command Line already understands SASE syntax and retains previous results. It is a useful place to compare several explicit queries. But `:` opens an editable command session with a draft, history, transcript, working-directory pin and execution policies. Even its helpful selection ranking looks at direct IDs and agent names, which misses some inherited and clan associations. Prefilling a command still asks the user to execute it. Automatically submitting it creates an execution record for an inspection and has to account for all that session state.

Use **`;` for discovery** and the **full pager for reading**. Leave `:` untouched. See `docs/reference/tui/global-controls.md` under Command Palette and Command Line, `command_line/context.py` and `command_line/sources.py` in the TUI.

The existing `BeadPreviewModal` is a credible alternative for a glance. It has a themed title, Markdown, parent/child navigation, retries and copy-ID. But `modals/bead_preview_render.py::_notes_value` shows only the first three lines of the latest note. Moving through that card to full detail adds Enter and another layer to close. A person looking for earlier instructions or a long correction should land directly on the document. Keep the preview for prompt mentions.

### Interaction and visual hierarchy

- **At rest** leave the Agents layout alone. After the configured leader prefix, show a conditional **v view bead** hint alongside **n bead note** in the existing footer style. Add the chord and **Show assigned bead** to `?` near Add note. The command should remain findable through help when the current row has no assignment.
- **While opening** restore the normal footer and keep navigation responsive. Skip a loading flash on quick reads. If a read lasts about 200 ms, show a quiet, transient “Opening alpha-17.2…” only while that request is current. This threshold is a design suggestion, not a measured latency. Cancel the notice on success, failure or navigation.
- **On success** use the existing pager’s `ID · title` heading, rich status and project label, section spacing, links and search. Preserve promoted task sections such as Bob Task and Feedback, the description and all notes. Leave long text in the scrollable body. At 80 columns keep the ID legible ahead of the title. Reuse the theme’s text and status cues and avoid an extra frame, a repeated title or instructions over the body.
- **On return** preserve selection, folds, marks, filters, sub-tab, deck layout, focused panel and scroll state. No global refresh or forced tab change. Repeating with `,,` after moving should resolve the new selection.
- **On failure** give one short, literal-text explanation. “The turns of build follow different beads. Select one turn.” “No bead assigned to scout. Select its clan to view alpha-17.” “Can’t open alpha-17 in Alpha. Its store is unavailable here.” No empty pager, raw exception, note command or second generic failure.

## Make “current” precise

Use `models/row_bead.py::bead_for_row` and its `RowBead(project, bead_id)` result. It already serves `,n`. Extract the selection wrapper from `actions/agents/_bead_note.py` for both actions. Give refusals a neutral reason plus any structured context needed for action-specific wording. The current remote and clan hints literally instruct the person to add a note. Keep those messages for Add note and avoid parsing or replacing text in the viewer.

| Focus | Result |
| --- | --- |
| Turn with an explicit assignment | Its own `phase_bead_id` takes precedence over `bead_id`. A phase opens that phase even if the epic is also known. |
| Session, follow-up, monitor, gate or workflow step | Respect the row’s own recorded assignment, then the nearest proven parent. Where inheritance needs a wider search, accept one distinct assignment on the proven lineage or sequential turns. Include folded rows. A session with no direct assignment and conflicting turns asks for a specific turn. |
| Clan | Prefer the single epic evidenced by actual phase/epic pairs, even with one loaded phase. Otherwise use the unique local assignment among members. Multiple distinct candidates require selecting a member. An unassigned member may point to its clan without silently opening the clan’s bead. |
| Planner, named run, old row | A launched epic alone does not make it the planner’s bead. A run’s `works_on` is a relationship, not a replacement target. Use the existing confirmed cache fallback for old names only. Never guess from free text, waits, a recent touch or a convenient ID prefix. |
| Remote or mixed clan | A remote-only row gets a machine-aware explanation. A mixed clan may have a local assignment even if the container carries a remote alias. Let the resolver decide. |
| No row, group heading, whole tribe or ambiguous parent | No target. Explain on direct invocation. Ignore marks, sticky deck contents and the previously highlighted row underneath a heading. |
| Archive | Support a hydrated local run with a proven recorded assignment and project. Show the bead as it exists now. For summaries, unhydrated rows or missing evidence, explain and stop. Never borrow a parked Inbox row or mix its relatives into Archive selection. |

This is a reliability boundary. Commit `8168a06605` fixed a real bug where two agents starting in the same second could direct a note to another project. The proof checks project plus session or workflow and excludes unrelated parallel rows. Keep that logic in one place. For Inbox pass `_agents_with_children`, not just visible rows. For Archive use `get_agents_tab_selection` or `archive_read_target` with its stable key and only the archived evidence. A blank project key is insufficient for a pinned read. The command, footer and palette should use one in-memory eligibility decision. Resolve again on execution and handle a missing store then.

Relevant project decisions are `decisions:run-links-to-its-bead`, `decisions:project-labels-never-keys`, `decisions:rust-core-required` and `decisions:live-bead-not-snapshot`. The last decision governs agent accountability. A human inspecting a bead must never acknowledge changes on the agent’s behalf.

## Implementation boundaries and failure cases

1. **Wire one action.** Add the default in both YAML and `keymaps/mode_keymaps.py`. Use normal leader dispatch, repeat handling and the palette executor. Set Agents-only scope in `commands/_mode_commands.py`. Derive a separate read predicate in `commands/types.py`, `commands/context.py` and `commands/_availability_agents.py`. Reuse the assignment computation when both actions need it. The write predicate excludes Archive and includes Artifacts, so copying it directly would be wrong.
2. **Preserve discoverability.** Wire both initial leader entry and redraw during background updates through `actions/agent_workflow/_leader_mode.py`, `actions/agents/_display_detail_footer.py` and `widgets/_keybinding_modes.py`. Use configured key display in `modals/help_modal/agents_mode_sections.py`. Update the Agents modes reference, generated keymap reference and Footprint catalog. Commit `f36370b4f3` is the nearest change for finding these surfaces.
3. **Open a pinned document.** Follow `actions/agents/_metadata_pager.py` for the exclusive worker and screen handoff. Capture view, stable node identity, archive key if applicable, project key, full ID and request generation. Resolve off the UI thread with `sase.pager.beads.bead_detail_link_resolution(bead_id, project_ref=project, context=…)` using the selected project’s primary workspace anchor. Check for a document and present it through `PagerScreen` with links enabled and normal TUI link and syntax settings. Reject missing pins. Never fall back to the TUI’s working directory, a reused numbered workspace or an identically named bead elsewhere.
4. **Guard slow results.** The worker should recheck active screen, Agents view, selection and assignment before showing either content or errors. Discard results after a newer request, focus change, modal, tab change or teardown. No store I/O in key handling, footer, palette or row navigation. Reuse the existing Rust-backed store path. This adds presentation glue and needs no new shared resolution policy.
5. **Define freshness.** Open from the current local store every time. No remote fetch, background polling, generated Markdown page, CLI process or agent read receipt. Wire the pager’s `refresh_document_fn` to reload the same pinned bead on `r`. A bare pager normally only repaints. Keep the last good document on refresh failure. Check that following a link or switching panes during refresh cannot replace the new document with the original bead. If the callback cannot be scoped safely, defer in-place reload and document close/reopen.

The existing adapter requests full Rich output with links and can degrade when optional link enrichment fails. It does not run all CLI-only enrichment steps, including delivery and follower loading. Promise the same full document as a bead hint, without claiming identical CLI output. See `src/sase/pager/beads.py`, `src/sase/bead/cli_show_router.py`, `cli_show_batch_resolve.py`, `cli_show_batch_render.py`, `_cli_query_show.py` in the same bead package, and `src/sase/pager/_screen_body.py`.

## Verification and changes to the brief

**Evidence collected.** I inspected the implementation, regression history and test cases and compared effective and shipped keymaps. The host deferred the focused test run for capacity. No test pass, latency measurement or visual review is claimed.

Before shipping, extend `tests/ace/tui/models/test_row_bead.py` and mirror the running-app coverage in `tests/ace/tui/test_agents_bead_note_key.py`. Use `tests/pager/test_bead_live_links.py`, `tests/pager/test_resolve_beads.py` and `tests/ace/tui/actions/test_view_files_bead_hints.py` for document behavior. The highest-value acceptance checks are:

- Open the phase, its session and its clan with folds closed and the Beads pane removed. Confirm exact project and ID, including a same-second agent in another project and a planner that launched a different epic.
- Verify a four-line correction and an earlier note are readable immediately. With the Command Line pinned elsewhere, its draft, transcript and working directory remain untouched.
- Hold a read, change selection, then release it. Test both success and failure. Also test a changed assignment on the same row, a new modal, a missing store, a closed bead, and Archive with an unrelated parked Inbox selection.
- Check the chord, palette, repeat, alternate binding, collision, leader repaint and prompt typing together. Check help and footer at narrow and wide widths in both themes. Keep bare `v`, `V`, `,n`, `b`, `,b` and Enter unchanged.

**Requirement adjustments.** Define the target as one provable assignment, allow closed beads, and treat the result as current local content. Limit Archive to hydrated evidence and remote access to locally proven targets. Defer browsing ambiguous candidates, editing, bulk opening, new command syntax and automatic synchronization. These choices keep the shortcut predictable and leave the existing hint picker and Beads pane useful.

## Recommended solution

Ship **`,v` → Show assigned bead → full pager**, backed by the same assignment resolver as **`,n`**, with **`;`** search, conditional leader help and a single-step return. Preserve **`:`** for explicit CLI work. The release criterion is simple. Wherever both actions are offered, the bead you read must be the bead your note would reach.
