# Add a note to the selected agent’s bead

Independent design research for **sase-24c** · cdx · 23 December 2026

**Build it.** Press **`,n`** (comma, then n) on a node in Agents, type in the existing **Add
note** dialog, then press **Ctrl+S**. When the bead’s assignee is waiting on an eligible
monitor, **Ctrl+R** checks a box naming the command to stop after the note is saved. **Esc**
returns to the same place.

This fits the moment someone notices a mistake in an agent’s work. The Beads workflow makes
them find the same bead again under Artifacts. The shortcut removes that search and preserves
the context that prompted the correction. The hard part is making the destination and the
consequence unmistakable.

## What I would change in the brief

1. **Say “stop the monitor” wherever the person makes the choice.** The CLI’s `-i` can end a
   monitored command or skip a staged one and arrange a follow-up. It cannot inject text into
   a running model turn. Keep `,k` for hijacking. An ordinary note already participates in the
   live bead change mechanism. A tracked agent normally gets a notice after its next SASE
   command or in its follow-up. Late changes, untracked sessions and the default `observe`
   policy mean a save is no guarantee of a read.
2. **Define “attached” as the assignment of the selected turn, or the turn currently
   representing a session.** A phase worker needs the correction on its phase. Its parent epic
   reaches a different assignee. The context card can also show beads the agent read, edited,
   created or waits for. Picking the first one risks sending a correction to the wrong worker.
   Keep arbitrary bead browsing, editing and creation in Artifacts.
3. **Constrain the optional stop to the command the person saw.** This is a deliberate extra
   consent check for an interactive dialog. The CLI still resolves its target at execution
   time. Both use the same eligibility, publication, interruption and recovery logic. If that
   command has been replaced, keep the note and leave the replacement running.
4. **Start with one local Inbox selection.** Allow evidence on a completed Inbox turn with a
   verified assignment, even on a closed bead. Appending never reopens it. Leave bulk notes,
   remote fleet actions and Archive mutations out of this release. The Archive already treats
   lifecycle changes as read-only, and local file attachments make implicit cross-machine
   writes particularly confusing.

The governing decisions are `decisions:live-bead-not-snapshot`, `decisions:single-turn-agents`, `decisions:handoffs-end-through-host-completion`, `decisions:project-labels-never-keys` and `decisions:rust-core-required`. See also `docs/reference/work-units/bead-changes.md` and `src/sase/default_config.yml:2395–2400`. A second messaging channel would split the work instructions and lose this history.

## Interaction design

| Entry | Assessment |
| --- | --- |
| **`,n` for note** | Best fit. Two unshifted keys, available among the 31 built-in leader bindings I checked. Shares the leader with agent operations like `,k`. The second key has a plain mnemonic. |
| `N` or `n` | `N` already edits the tribe and `n` renames on Agents. Borrowing `N` from Beads only on linked rows would make muscle memory depend on selection or cache timing. |
| `b`, `B` or `,b` | Lowercase `b` could be scoped to Agents but already denotes rebase and the external issue prefix elsewhere. `B` locks the deck view. `,b` suggests browsing a bead. |
| Enter or a new chooser | Enter already handles gates, Patches, stranded work and recovery. Adding a ubiquitous action would turn easy one-step visits into decisions. |
| Ctrl+I or a second “interrupt now” shortcut | Ctrl+I aliases Tab on common terminals. A separate urgent path makes an accidental stop easier and duplicates the editor. See [Textual keyboard aliases](https://textual.textualize.io/guide/input/#aliases). |

Expose **`,n` bead note** in the conditional Agents footer when a binding is known, **`n` bead
note** after the leader, **Add note to assigned bead** in `?` and the `;` command palette.
Include “note”, “bead” and “interrupt” as search terms. Show configured keys. No permanent
node badge or new panel. `,,` may reopen a **blank** dialog against a newly resolved
selection. It must never replay the text or stop choice.

### A small, target-first dialog

```text
╭──────────────────────────────────────────────────────────────╮
│                  Add note · demo-7.2 · Demo                  │
│         Preserve the JSON fields · assigned to worker        │
│  ╭────────────────────────────────────────────────────────╮  │
│  │ Keep the old field names for existing clients.▏        │  │
│  │                                                        │  │
│  ╰────────────────────────────────────────────────────────╯  │
│  @path attaches · Tab completes · @@ literal @               │
│  Attachments · Automatic                              Ctrl+T │
│  [ ] Stop `just check` after saving (8m so far)       Ctrl+R │
│                                                              │
│               [ Add note  Ctrl+S ]  [ Cancel  Esc ]          │
╰──────────────────────────────────────────────────────────────╯
```

Dim the Agents background and keep the rounded violet Beads frame and blue primary button. Put
the full ID first among the target details, show the project’s display name and use a muted
second line for title and current assignee. Shorten the title first. Make a different current
assignee obvious on an older turn. Render user text and command labels literally, strip
terminal controls and size by display cells. Keep the note body multiline and focused. Enter
inserts a newline. Follow
[the W3C dialog focus guidance](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/#keyboardinteraction)
for Escape and focus return, adapted to this terminal editor’s Tab completion.

Reserve one line while checking for a monitor. Replace it in place with an unchecked choice
when available. Otherwise use quiet text such as **Note only · no monitor to stop here**. A
lookup failure should say **Monitor unavailable · you can still add a note**. Avoid a jump in
the buttons or a selectable disabled checkbox. On a staged command say **Skip**. On a running
command say **Stop after saving**. Toggling changes the primary label to **Add & stop** or
**Add & skip**, with an amber check and a text label. No extra confirmation for that explicit
choice. Keep the confirmation for irreversible public attachment publication.

At 65×20 the current save button occupied rows 18–20 counting from zero, extending beyond the
frame and screen. With a shorter hint, a four-row editor and padding of zero rows and one
column, the button fit even with a one-line error. Use normal spacing at 80×24 and above. Keep
longer errors scrollable. See `src/sase/ace/tui/styles.tcss:973–1058` and the existing
`bead_note_modal_interrupt_120x40.png` and `agents_task_bead_notes_120x40.png` test images.

## Resolve the bead with evidence

Separate the highlight, the bead receiving the note, and the monitor eligible to stop. Each
can change independently.

| Selection | Resolution |
| --- | --- |
| Concrete local agent turn, including a session member | Use that turn’s own metadata. A phase ID wins over the generic bead ID. A lander’s explicit generic assignment can be the epic. Ignore marks and other visible turns. |
| Local monitor or gate turn | Accept only a verified binding on that turn. Keep gate review on Enter. The monitor case is especially important because this is where a long wait is visible. |
| Sequential session | Use its single active concrete turn, including a monitor. With no live turn use the displayed headline turn if it has an explicit assignment. If there are competing active targets or no clear representative, ask the user to expand and select a turn. Never scan backwards for a convenient bead. |
| Clan, group, whole panel, ordinary unbound process, unassigned node | Hide the footer entry. Direct invocation explains “Select a turn with an assigned bead” or “Expand the session and select a turn.” |
| Archive or remote fleet row | Guard before looking up the Inbox selection. Direct the person to Inbox or the owning machine. A local turn whose bead now has a remote assignee can still receive an ordinary note. |

Use `_get_selected_agent()` plus the group, panel, archive and remote guards. `concrete_agent_session_turn_rows` includes monitors. `concrete_agent_session_member_rows` omits them. `current_agent_session_turn_row` takes the last in-flight entry, so check ambiguity before relying on it. See `actions/agents/_selection.py:283`, `actions/agents/_archive_actions.py` and `models/_agent_session_turns.py:188–232,277–289` under `src/sase/ace/tui/`.

**There is a real gap between display data and assignment data.** The full Rust scan has `bead_id`, the compact list projection carries `phase_bead_id` and `epic_bead_id` but drops the generic ID, and the TUI plan fields track launched epics too. The planner can acquire an epic ID as a backfill. On synthetic metadata with an ordinary name (`runner`), I compared `own_bead_ids_for_agent` with `resolve_assigned_bead_id(env={}, artifacts_dir=…)`.

| Metadata | IDs from the display helper | Turn assignment |
| --- | --- | --- |
| Generic `demo-2` | none | `demo-2` |
| Generic `demo-2` and epic `demo-7` | `demo-7` | `demo-2` |
| Epic `demo-7` alone | `demo-7` | none |
| Phase `demo-7.2` and epic `demo-7` | both | `demo-7.2` |

Sources include `src/sase/assigned_bead.py:19–51`, `src/sase/agent/bead_binding.py:35–107`, `src/sase/bead/epic_launch.py:450–468`, `src/sase/bead/work_env.py:49–108`, `src/sase/ace/tui/_bead_touches_merge.py:75–100` and `sase-core/crates/sase_core/src/agent_scan/{wire.rs,list/project.rs,list/wire.rs}`.

**Look up only the selected turn off the UI thread.** Pass its verified local artifacts directory and an empty environment to the assignment resolver so it cannot pick up the process’s own bead. Cache by project, turn identity and artifact generation. The footer reads only memory. Direct `,n` should handle a cold cache with a brief loading indication. Use the selected-detail worker or coalesce requests as in `actions/agents/_hijack_decision_cache.py`. For unverified name-only legacy rows, direct the person to Artifacts → Beads.

1. Capture the tab, highlighted node, representative turn, project key and request generation.
   Drop a late result if the target or active screen changed.
2. Resolve the explicit project with `resolve_operation_context_for_project`. Use its primary workspace for relative attachments as in Beads. Read one issue with `show` and verify the full ID and store. Missing, ambiguous or read-only data should produce a clear error. Never fall back to the TUI’s working directory, another clone or the hidden Beads selection.
3. Pin the open draft to that destination. Revalidate the writable project context and ID at save. If the destination changed, retain the draft with an explanation. List refreshes must never redirect it. See `src/sase/bead/operation_context.py:50–90,200–300`.

This avoids a scan schema change for the shortcut. If every row later needs instant
eligibility, add the generic field to the compact Rust projection and its Python decoders,
cover compact/full/filesystem parity and move `sase-core-revision.txt` with the binding. Keep
shared domain rules in Rust and retain the existing Python I/O and presentation adapters.

## Reuse the existing write path

Extract the **note flow**. Each tab owns its selection and refresh. The Beads action calls `_selected_bead()` and takes its workspace from `pane.snapshot`. Calling it directly from Agents could write to a different selection or fail before the pane has ever loaded.

### Entry points

Keep `action_beads_add_note` as the Beads adapter. Add `ace.keymaps.modes.leader_mode.keys.add_bead_note` with value `n` to `default_config.yml` and `LeaderModeKeymaps`. Dispatch from `actions/agent_workflow/_leader_mode.py` with the same selection checks on repeat and palette invocation. Scope `leader.add_bead_note` explicitly to `AGENTS_ONLY` in `commands/_mode_commands.py`. My registry probe produced all three tabs when only the key was added.

Wire `commands/_availability_agents.py`, `ARCHIVE_LIVE_ONLY_ACTIONS`, `modals/help_modal/agents_mode_sections.py`, `widgets/_keybinding_bindings_agents.py` and `widgets/_keybinding_modes.py`. Both the initial leader footer and the `actions/agents/_display_detail_footer.py` redraw need the same condition. Respect remaps, existing custom leader collisions, disabled keys and prompt ownership. Regenerate the footprint catalog and keymap reference and update the Agents and bead-change guides.

### Shared editor

Extract the work in `actions/_artifacts_beads_mutations.py:115–269` into a shared controller taking a resolved note target (project key/display name, workspace, issue and origin identity) and refresh callbacks. Reuse `BeadNoteModal`, `BeadNoteResult` and `author_note_attachments`. Preserve file completion, paste, automatic/private/public audience, confirmation, inline diagnostics and draft recovery. Pass a real target to the mutation helper instead of synthesizing a Beads widget or moving the user to another tab.

### One append

Preserve `actions/_artifacts_beads_common.py:130–324`. Use a tracked `bead-note` worker, `bead_store_mutation` with the verified context, `watch_person_changes` before mutation, pre-write upload checks, `append_note` with author and manifest, outbox registration, commit and publication. Retain `beads:{operation}:{project}:{bead_id}` across tabs. Guard double submission from authoring onward. If the worker rejects a duplicate, keep the unsaved draft. Rust already emits an attributed event in `sase-core/crates/sase_core/src/bead/mutation/notes_update.rs:454–506`. Use the newly appended note from the mutation result as the CLI does. Never pick the last note from a later refreshed list.

### Optional stop

Honor `person_is_acting()` for the offer and recheck a requested stop before writing, just like `src/sase/bead/cli_crud_evidence.py:207–219`. A forged agent/host request must change nothing. Reuse the existing resolver for a human or bridge, assigned session, matching bead and latest eligible local monitor. Held stages, terminal monitors and SASE epic launches are excluded.

Run `bead-interrupt` only after save success and outside the store lock. `interrupt_for_note` rechecks the published assignee. `interrupt_monitor` records the request and handles identity, races and settlement. A reply can take 30 seconds. Never wait in a key handler, signal the process yourself, or spawn a follow-up from the UI. See `src/sase/bead/changes/interrupt.py:41–133,205–241`, `src/sase/monitor/interrupt.py:50–133` and [Textual’s worker guidance](https://textual.textualize.io/guide/workers/#thread-workers).

### Refresh

Make `pane.request_explicit_refresh()` a guarded callback for a mounted pane. Its absence or refresh failure must not prevent the second worker. Invalidate the affected association/peek and selected detail’s `plan-bead` and `artifacts` data, coalesce the existing background refresh and reject stale results. Refresh monitor status again after settlement. Preserve filters, folds, scroll, deck, selection and marks. The header normally revalidates these lanes at 30 seconds and positive plan associations can live for 60 seconds. A repaint alone can show an old note. See `widgets/prompt_panel/_agent_display_header_summary_cache.py:35–83` and `models/_agent_associated_plan_cache.py:26–30,153–192`. A human note must retain its author and must never be manufactured as a touch by the agent.

## Three integration risks I reproduced

**The audience shortcut quietly fails over Agents.** With the real `AcePage` on Agents, I mounted the existing modal, typed text and pressed Ctrl+T and Ctrl+R. The stop toggled but audience stayed automatic at all three sizes. The modal binds `app.beads_toggle_note_audience`, which `_app_action_availability_artifacts.py:206–211` rejects outside Beads. Bind a modal-local action that calls `toggle_audience()` using the same configured key. Keep the app-level guard so Ctrl+T outside the dialog still rotates a split deck. See `modals/bead_note_modal.py:340–353` and Textual’s [modal screens](https://textual.textualize.io/guide/screens/#modal-screens) and [action checks](https://textual.textualize.io/guide/actions/).

**A restored stop can be invisible.** With a prior checked draft and a blocked lookup
returning no choice, immediate Ctrl+S returned `interrupt=True` while the checkbox was hidden.
The existing `test_a_reopened_dialog_keeps_the_choice` intentionally covers quick
resubmission. Revise that expectation explicitly. For a restored checked draft, show
**Rechecking monitor…** and hold submission until resolved, with a bounded lookup and an
option to save note only. Recheck the box only for the same monitor. On expiry, failure or
change, explain that the stop was cleared. A fresh unchecked draft can always save
immediately.

**Preview and execution can disagree.** In a synthetic probe I changed the assigned monitor
between lookup and save. The dialog offered A and the shared helper called the mocked stop
adapter for B. The low-level exact-stop check protects the identity chosen at execution. It
cannot see what the dialog showed.

Return an opaque monitor identity alongside the existing choice label, carry it with the
draft, and let the shared interrupt adapter accept an optional expected identity. Compare
against the already re-resolved record immediately before the existing stop call. Include
project, session and monitor identity, never command text or elapsed time. On mismatch, stop
nothing and return `left_alone=True` so the normal delivery outlook is shown. Retain the CLI’s
unpinned behavior. Any new shared eligibility policy belongs in `sase-core` with binding tests
and a pin update.

## Tell the user what actually happened

| Outcome | Response |
| --- | --- |
| Ordinary save | **Added note to demo-7.2** plus attachment results and the existing watch’s delivery outlook when available. Do not promise immediate delivery. |
| Stop requested | Report the save first, then the actual stop and follow-up result. Use existing reply lines for skipped, finished first, stopped, refused, unconfirmed or restart failed. Show a warning or error for a failed stop without marking the note failed. |
| Monitor changed | **Note saved. The monitor changed, so nothing was stopped.** Include the normal outlook when available. |
| Definite pre-write failure | Keep the draft, target and audience. Focus the error. Allow correction without duplicating the note. |
| Publication uncertain | A local commit can survive a push failure (`src/sase/bead/cli_common.py:361–453`). Suppress the stop, reconcile by event ID when available and direct the user to check the bead before retrying. Never auto-append on uncertainty. |

## Evidence and acceptance checks

I inspected SASE `970bf588c220` and its pinned `sase-core` revision `a6d7a3061615`. Paths above beginning with `actions/`, `commands/`, `models/`, `modals/` or `widgets/` are relative to `src/sase/ace/tui/`.

**68 existing tests passed** across `tests/ace/tui/{test_artifacts_beads_interrupt,test_artifacts_beads_mutations,test_bead_note_upload_queue,modals/test_bead_note_modal}.py` and `tests/test_bead/test_bead_note_interrupt.py`. I ran 67 together and the isolated real-monitor test separately. That test stops its own subprocess and verifies one simulated launch with a change notice. The checkout’s 0.46.13 binding rejected the `origin` argument on the first attempt. I reran with the installed SASE 0.47.0 binding, local source and local test dependencies. No dependency changes were made.

Four additional temporary
[headless Textual probes](https://textual.textualize.io/guide/testing/) exercised the baseline
dialog. Four prototype checks then passed with a local audience binding, compact sizing and a
pending-choice guard, including remapped F8/F9 at 80×24. These tests measured interaction and
geometry. They did not implement the shortcut, durable writes from Agents or the monitor
identity guard. Visual review used the existing PNGs. No user bead, live agent or vault
content was changed.

Before shipping, add end-to-end coverage for the following.

- Select an arbitrarily named task, a phase with a parent epic, a lander, a collapsed session
  and its monitor. Confirm the exact project and ID without visiting Beads first. Repeat with
  a differently selected Beads pane, identical IDs in two projects, stale metadata, panel
  focus, multiple marks, remote and Archive rows.
- Exercise the shortcut, help, palette, footer, remaps and repeat. Type `,n` inside a prompt.
  Check Escape, blank text, multiline text, attachment errors, declined public confirmation
  and rapid save. Verify the state after a selection change during lookup and a tab switch
  during save.
- Record one event, then verify its ID reaches the optional stop. Test no monitor,
  unauthorized request, replaced monitor with identical command text, changed assignee, failed
  publish, failed stop and a finished command. Preserve the old Beads entry point and CLI
  behavior.
- Capture the Agents dialog with the stop off and on, note only, and an inline error at 120×40
  and 80×24. Stress short screens, long titles, wide characters, brackets and narrow footer
  space. Verify fresh detail on return and no filesystem reads in navigation or rendering.

## Recommended solution

**Ship `,n` as an Agents-only shortcut into the shared Add note dialog.** Resolve one verified
assignment from the selected turn, show the bead and current assignee, and default to adding
only the note. Let Ctrl+R request the same monitor interruption as the CLI, scoped to the
command shown. Ctrl+S saves first, then reports the stop separately. Keep the person on the
node they were investigating.
