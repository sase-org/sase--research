# Show Bead Keymap on the Agents Tab: Design Research & Critique

**Bead:** `sase-2ba` · **Researcher:** `gem` · **Date:** 2027-01-01  
**Governing decisions:** `decisions:live-bead-not-snapshot`, `decisions:run-links-to-its-bead`, `decisions:project-labels-never-keys`, `decisions:rust-core-required`

---

## 1. Executive Summary & Recommended Direction

The core need behind `sase-2ba` — pressing a single memorable keymap on any selected **agent turn, session, or clan node** on the Agents tab to inspect its associated bead — is **strongly justified**. Although SASE already has five partial bead touchpoints on the Agents tab (the Context card's `BEAD` lane, `v` hint targets, `$` link-follow, `V` metadata pager, and `,n` add-note), none gives a fast, complete, always-available bead view across turns, sessions, clans, epic landers, research-swarm followers, monitors/gates, and archived rows.

However, **routing this feature through the `:` Command Line panel (`CommandLineScreen`) is the wrong primary surface**. Code inspection and live profiling against this repository show that `:` spawns a full CLI subprocess (`~6–7 s` end-to-end vs **`17 ms`** in-process Rust reads), renders output collapsed to the **bottom 12 lines** behind `│ ` transcript gutters with focus trapped in `INSERT` mode, executes in the wrong project directory for cross-project agents, pollutes `~/.sase/procs`, and strips away every bead-native interaction.

### Recommended Solution (Summary)

1. **Presentation surface — Upgrade SASE's existing `BeadPreviewModal` (not `:` Command Line), keeping `Enter` → `PagerScreen` for exhaustive link traversal:**
   - Opens at **0 ms** with a styled loading skeleton (`◌ <id>`) and populates in **~17 ms** off-thread via the Rust `show_issue_detail` facade.
   - Fix its current content gaps (most notably its 3-line truncation of notes!) by rendering **full chronological Notes**, **Creation Reason**, **Return Record**, **Close History**, **+1 Evidence**, **Refs**, **Attachments**, and a subtle **provenance subtitle** (e.g., `from sase-2ba.gem · launch bead`), all from data already returned in that 17 ms read.
   - Add an in-modal **"Inspect → Act"** loop: **`n`** (Add Note via `open_bead_note`, refreshing the card on save), **`w`** (jump to `works_on` target bead), and **`B`** (jump to Artifacts → Beads pane with a `Ctrl+O` trail back), alongside existing **`1–9`** (phases/children), **`p`** (parent/epic), **`Backspace`** (breadcrumb back), **`r`** (live reload), **`y`/`Y`/`o`/`Z`** (copy ID / plan actions), and **`Enter`** (full `PagerScreen` with clickable links, followers, and artifact-link neighborhood).
   - Keep `:` Command Line strictly as a **complementary polish**: upgrade `command_line/sources.py:selected_entity_values()` to reuse the shared row-bead resolver so manual `: bead …` commands rank the selected turn/session/clan's bead first (`sel`).

2. **Keymap — Reclaim bare `b` on the Agents tab for `show_agent_bead` and move 3-day-old `continue_paused_agents` to bare `c`:**
   - Exhaustive audit of every key on the Agents tab confirms only **one** lowercase key (`c`) and **five** uppercase keys (`C`, `M`, `O`, `S`, `Y`) are completely free — none mnemonic for "bead".
   - Bare **`b`** was claimed just three days ago (`74d3fffeec`, Dec 29, 2026) for `continue_paused_agents` — a rare post-reboot action that is inactive 99.9% of the time, already reads its key dynamically everywhere (`RebootDetailsModal`, `KeybindingFooter`, help modal), and naturally matches **`c`** (**c**ontinue paused agents).
   - Bare **`b`** gives **1-keystroke** ergonomics, a perfect mnemonic (**b**ead), and a conditional **`b bead`** chip right in the main Agents footer (obeying `ace.md`'s Footer Keybinding Convention).
   - *Zero-churn runner-up:* If moving `continue_paused_agents` is unwanted, bind **`leader_mode` → `,v`** (or `,s`) right next to `,n` (`add_bead_note`) in the `LEADER` footer. Never overload `b` contextually with `continue_paused_agents` (read-only peek vs bulk-launch mutation on the same key is a footgun).

3. **Bead resolution — Add a read-only `inspect` mode to `row_bead.py` that covers every Agents-tab node:**
   - Reusing `,n`'s strict write-mode `bead_for_row()` verbatim would **fail** on research-swarm followers (like `sase-2ba.gem`), scheduled standing-task runs, research-swarm clans without a loaded `.plan`, ad-hoc planners that launched an epic, archived agents (`,a`), and remote-fleet agents whose bead store is synced locally.
   - Extend `sase-core`'s `CompactAgentMetaWire` with one additive, schema-neutral field (`launch_bead_id`), hydrate it in `_compact_meta_enrichment.py`, and resolve read-only inspection across `phase_bead_id → bead_id → launch_bead_id → confirmed name-derived ID → unambiguous created_epic_ids`, supporting both Live Inbox and Archive rows as well as locally synced stores for remote-fleet rows.

---

## 2. Problem Validation: Why Existing Agents-Tab Bead Surfaces Fall Short

SASE already touches beads in several places on the Agents tab. Auditing each path against the full set of Agents-tab node types reveals why Bryan still lacks a reliable "show bead" action:

| Node / Selection on Agents Tab | Context Card `BEAD` Lane (`_agent_bead_section.py`) | `v` Bead Hints (`_agent_bead_touches.py`) | `$` Link-Follow (`link_subject.py`) | `V` Metadata Pager (`_metadata_pager.py`) | `,n` Add Bead Note (`_bead_note.py`) |
| --- | --- | --- | --- | --- | --- |
| **Phase worker** (`phase_bead_id`) | Partial (buried in Context card; Notes folded; no status/deps/runs/return) | Only if Context card visible & touches loaded | Only if edge exists in `artifact_links`; leaves Agents tab | Partial (`ResponsiveBeadSection` only) | Works (write-only) |
| **Task / Flag worker** (`bead_id`) | Partial (same gaps) | Same | Same | Partial | Works (write-only) |
| **Epic land agent** (`epic_bead_id`, `.land`) | **Missing** (`agent_associated_plan.py` renders `PLAN` lane, sets `phase_bead=None`) | Same | Same | **Missing** (`BEAD` section absent) | Works (write-only) |
| **Epic clan container** (`sase-1a`) | **Missing** (renders Clan Waves + roster) | **Missing** | **Missing** (clan has no `agent_name`) | **Missing** | Works (write-only) |
| **Research-swarm follower** (`sase-2ba.gem`, `launch_bead_id` only) | **Missing** (`launch_bead_id` not resolved) | Only after bead read/touch | Usually absent | **Missing** | **Refused** (`NoRowBead`) |
| **Research-swarm clan** (when `.plan` not loaded) | **Missing** | **Missing** | **Missing** | **Missing** | **Refused** (`NoRowBead`) |
| **Scheduled standing-task run** (`launch_bead_id` only) | **Missing** | Only if touched | Usually absent | **Missing** | **Refused** (`NoRowBead`) |
| **Monitor / Gate turn / Workflow step** | **Missing** (shows monitor/gate/step output) | **Missing** | Usually absent | **Missing** | Works via session walk |
| **Viewing Reply / Files / Tools / FINAL / RECORD deck** | **Hidden** (not in view) | **Unavailable** (hints only scan visible Context) | Only if link edge exists | Requires scrolling past Identity/Model/Workspace/Context | Works |
| **Archived Agents row (`,a`)** | Same partial coverage as live | Limited | Leaves Archive | Same partial coverage | **Blocked** (read-only guard) |

**Verdict on the core requirement:** A dedicated, node-agnostic Show Bead action on the Agents tab is a clear, high-value win. Every day Bryan monitors running turns, sessions, and clans while looking at `Reply`, `Files`, `Tools`, or `Clan Waves`; needing to switch decks, expand folds, or abandon the Agents tab for Artifacts → Beads just to read the bead's description, notes, or phases breaks flow.

---

## 3. Critique of the Original Plan & Presentation Surface Analysis

### 3.1 Critique of Using the `:` Command Line Panel (`CommandLineScreen`)

Bryan's note asked:

> *"I was thinking that the sase TUI's command-mode panel (triggered via the `:` keymap) would work for this?"*

Intuitively, this makes sense: `sase bead show <id>` is the canonical full bead view on the CLI, and `:` is the TUI's built-in runner for `sase` subcommands. However, inspecting `src/sase/ace/tui/command_line/` and `src/sase/procs/command_line.py` — and timing the real code paths on `gh_sase-org__sase` (`sase-2ba`) — exposes **six structural flaws** that make `:` a poor primary surface for Show Bead:

#### Empirical Latency Measurements (Measured on `gh_sase-org__sase`, `sase-2ba`)

| Path / Operation | Measured Time | Notes |
| --- | ---: | --- |
| **Rust `show_issue_detail(..., include_links=False)` (`BeadPreviewModal`)** | **17.1 ms** | Single in-process Rust call; full issue, ancestors, children, deps, blocks, notes, return, close history |
| `resolve_issue_detail(..., include_links=True)` | 101.8 ms | Adds bead-owned links |
| `enrich_with_artifact_link_neighborhood()` | 798.0 ms | Loads cross-repo artifact-link neighborhood |
| `build_show_batch_document()` (`reference_context_factory` 1,621 ms + `page_url_for` 266 ms + `render_issue_detail` 2,291 ms) | 3,585 ms | Full Rich CLI detail assembly |
| `load_followers(issue)` | 4,561 ms | Scans live agent sessions & change logs |
| In-process `bead_detail_link_resolution()` (`PagerScreen`) | **2,075 ms warm / 6,228 ms cold** | Complete `sase bead show` inside `PagerScreen` |
| CLI subprocess startup alone (`sase bead --help`) | **1,844 ms** | Pure Python + CLI parser boot overhead before touching any bead store |
| **Total `:` Command Line (`submit_command_line_proc` → `sase bead show`)** | **~6,000–8,000 ms** | Subprocess boot + full show/enrich/render + proc store write + 200 ms tail poll |

#### Six Concrete Failure Modes of `:` Command Line for Show Bead

1. **~350× slower than the native Rust read path:** `submit_command_line_proc()` (`src/sase/procs/command_line.py`) spawns `[sys.executable, "-m", "sase", *tokens]`, registers a pending proc observer placeholder, writes a durable proc record, and polls its log every `200 ms` (`TAIL_POLL_SECONDS = 0.2`). Waiting 6–8 seconds behind a spinner just to peek at a bead violates the instant-response feel of the TUI (and `tui_perf.md` Rule 11 discourages spawning subprocesses for read-only inspection).
2. **Hostile reading geometry (collapsed bottom tail + INSERT focus trap):** `CommandLineScreen` is a REPL transcript:
   - Its input row (`❯ sase `) plus a 13-row completion tray (`#command-line-completion-tray`) sits at the bottom and takes focus in **INSERT mode** on mount (`screen.py:322`).
   - Every transcript block is **collapsed to its LAST 12 lines** by default (`COLLAPSED_BLOCK_LINES = 12` in `block_render.py:19`). For a 54-line bead like `sase-2ba`, the user immediately sees the bottom 12 lines (`EXTERNAL`, `REFS`, boilerplate) behind `│ ` gutters — hiding the title, status, description, and notes.
   - To read the bead from the top, the user would have to exit INSERT mode (`Esc`), select the block (`k`), and expand (`o`, still indented behind `│ `) or push a pager (`v`, which constructs `PagerScreen(document)` **without** `links_enabled=True` in `screen_navigation.py:385`).
   - Even if we added special-case "auto-submit + auto-expand + enter NORMAL mode + scroll to top of block" flags onto `CommandLineScreen`, we would be fighting the widget's entire design and mutating a shared REPL session.
3. **Wrong working-directory / project context for cross-project rows:** `command_line/context.py:resolve_working_context()` runs commands in the TUI's *current project* (or `cd` pin), **not** the selected agent's project. Inspecting a `bob-cli` or `sase-core` agent while `current_project` is `sase` would require synthesizing `-p <project>` or relying on cross-project prefix disambiguation.
4. **Pollutes persistent proc history and REPL state:** Every `:` submission consumes a slot in the 50-entry `command-line` proc bucket (`COMMAND_LINE_PROC_HISTORY_LIMIT = 50`), appears in Admin Center → Procs, appends clutter to the user's Command Line transcript, and risks colliding with an unsent `session.draft`.
5. **Zero bead-native interactivity:** A plain ANSI log block cannot offer `1–9` phase drill-down, `p` parent epic navigation, `w` works-on jump, `n` Add Note, `o`/`Z` plan open, `B` jump to Beads tab, or clickable `bead:`/`plan:`/`@research:` links.
6. **Monospace log aesthetics vs TUI beauty:** Bryan specifically asked for a design that is *"intuitive, reliable, and (last but not least) beautiful!"* A transcript block indented with `│ ` inside a shell-like modal with an empty prompt bar underneath cannot match a dedicated card with status pills, Markdown formatting, progress bars, and hierarchy drill-down.

#### Where `:` Command Line *Should* Still Benefit

`src/sase/ace/tui/command_line/sources.py:selected_entity_values()` already boosts the selected agent's linked bead with a `sel` badge when completing CLI commands in `:`. Today, however, it only inspects `agent.phase_bead_id`, `agent.bead_id`, and `derive_agent_bead_id_from_name(agent_name)` — missing clans, session turns, and `launch_bead_id`. Routing `selected_entity_values()` through our shared row-bead resolver gives Bryan effortless `: bead close <Tab>`, `: bead dep <Tab>`, `: bead snooze <Tab>`, and `: bead show <Tab>` for free, **without** misusing `:` as the Show Bead viewer.

---

### 3.2 Head-to-Head Comparison of All Five Presentation Surfaces

| Dimension | A: `:` Command Line (`CommandLineScreen`) | B: **Upgraded `BeadPreviewModal` (+ `Enter` → `PagerScreen`)** | C: Direct `PagerScreen` (`bead_detail_link_resolution`) | D: 6th Agent Data Deck (`BEAD`, via `p b`) | E: Jump to Artifacts → Beads Tab |
| --- | --- | --- | --- | --- | --- |
| **Perceived open latency** | ~6–8 s (subprocess + tail poll) | **0 ms chrome / ~17 ms content** | 2.1–6.2 s blank wait before screen pushes | 0 ms switch / ~17 ms load | Instant switch, loses Agents tab |
| **Visual beauty** | Low (REPL transcript, `│ ` gutters, 12-line bottom tail) | **Highest** (pills, Markdown, phase meter, hierarchy card) | Medium (ANSI CLI text wrap at 88 cols, no Markdown tables/pills) | High (matches deck chrome; split-pane capable via `p B`) | Medium-High (existing Beads detail pane) |
| **Completeness of contents** | Full CLI output (after expand) | **Full** once upgraded (all notes, creation reason, return, close history, +1, refs, attachments) + **`Enter` for 100% CLI+links** | 100% CLI output + clickable links + followers + artifact links | Full (scrollable deck card) | Full (plus full Beads mutations) |
| **Bead-native interactions** | None | **`1–9` phases, `p` parent, `w` works-on, `Backspace`, `n` note, `Enter` pager, `B` beads tab, `o`/`Z` plan, `y` copy, `r` reload** | Clickable links, `/` search, split pane, `r` refresh, `y` copy (no `1–9`/`p`/`n`) | Scroll only unless extra deck-local keys added | Full Beads pane actions (`e`, `N`, `c`, `z`, `w`, `s`) |
| **Preserves Agents-tab flow** | Overlays, leaves transcript clutter | **Clean peek overlay (`b` open, `Esc`/`q` close)** | Clean overlay | Mode switch (replaces Reply/Main until switched back; adds 6th stop to `Ctrl+N`/`Ctrl+P` for bead-less agents too) | Destroys Agents-tab visual context (`Ctrl+O` to return) |
| **Keymap footprint** | Still needs a trigger keymap! | **1 keymap (`b` or `,v`)** | 1 keymap | **0 top-level keys** (`p b` / `p B`), but pollutes `Ctrl+N`/`Ctrl+P` cycle | 1 keymap |
| **Code reuse** | Fights `CommandLineScreen` | **Reuses existing `BeadPreviewModal` + `PagerScreen` + `open_bead_note`** | Reuses `PagerScreen` + `bead_detail_link_resolution` | New deck plumbing across `DeckId`, `panel.py`, `availability.py`, `picker.py`, footer | Reuses `_follow_artifacts_target` |

**Why Option B (Upgraded `BeadPreviewModal` + `Enter` → `PagerScreen` + `B` → Beads Tab) wins decisively:**

- It already exists in SASE (`src/sase/ace/tui/modals/bead_preview_modal.py`, already enlarged to `90% × 90%`, `max-width: 160` in `df06821acc`), and improving it simultaneously upgrades the prompt composer's `K` bead preview.
- It gives **two-speed progressive depth**: ~17 ms for a clean, gorgeous, complete structured bead view (`BeadPreviewModal`), with one keypress (`Enter`) to escalate to the full link-traversing `PagerScreen` (`sase bead show`) and one keypress (`B`) to jump straight to that bead in Artifacts → Beads for full triage/editing/closing.
- Unlike a 6th `BEAD` deck (Option D), it never interrupts `Ctrl+N`/`Ctrl+P` cycling on ad-hoc agents without beads and requires zero layout toggling to peek and dismiss. *(If Bryan later wants a persistent side-by-side bead view pinned next to a live agent's Reply in a split deck, a `BEAD` deck via `p B` can still be added cleanly on top of the exact same `row_bead` resolver and render helpers — the two are complementary, not mutually exclusive.)*

> **Side perf observation for `Enter` → `PagerScreen`:** Profiling revealed that `bead_detail_link_resolution` currently spends `1,621 ms` in `reference_context_factory` and `2,291 ms` in `render_issue_detail`. Because `BeadPreviewModal` opens in 17 ms, users will rarely need to wait for `PagerScreen`, and `BeadPreviewModal.action_open_detail()` already runs it off-thread; optimizing `reference_context_factory` caching is a separate follow-up worth noting, not a blocker here.

---

### 3.3 Explicit Requirement Adjustments (Called Out Clearly)

Relative to the original task brief, this design recommends **four intentional adjustments**:

1. **Replace `:` Command Line with Upgraded `BeadPreviewModal` (+ `Enter` → `PagerScreen` + `B` → Beads Tab).** Justified by the 350× latency gap (`17 ms` vs `6–8 s`), collapsed 12-line transcript UX, cross-project CWD mismatch, and proc-store pollution. Keep `:` enhanced via `selected_entity_values()` for manual CLI mutations.
2. **Fix `BeadPreviewModal`'s content gaps so it truly shows the bead's *contents*, not just a summary.** Today `bead_preview_render.py:_notes_value()` truncates notes to only the latest note's first 3 lines and omits `creation_reason`, `return_record`, `close_history`, `plus_one_evidence`, `refs`, `external_ref`, and `attachments`. Rendering all of these directly from the already-loaded `Issue` costs **0 ms** extra I/O and turns `BeadPreviewModal` into a complete reader.
3. **Broaden bead resolution beyond `,n`'s write-only rules.** Separate read-only *inspect* resolution from mutating *note* resolution so Show Bead works on research-swarm followers (`launch_bead_id`), scheduled standing runs (`launch_bead_id`), ad-hoc planners with a single launched epic (`created_epic_ids`), archived Agents rows (`,a`), and remote-fleet agents whose bead store is synced locally.
4. **Add an in-modal "Inspect → Act" loop (`n` Add Note, `w` Works-On jump, `B` Open in Beads Tab).** Under `decisions:live-bead-not-snapshot`, reading a running agent's bead is frequently immediately followed by leaving a steering note; pressing `n` without dismissing the bead card makes that workflow seamless.

---

## 4. Exhaustive Agents-Tab Keymap Audit & Key Choice

Bryan warned: *"You should think hard about which keymap to use (I don't think many are left available)."*

To avoid guessing, every key in `src/sase/default_config.yml`, `src/sase/ace/tui/bindings.py`, `_app_action_availability_agents.py`, `_app_action_availability_artifacts.py`, and the action handlers was audited.

### 4.1 Complete Agents-Tab Key Inventory (Code-Verified)

#### Lowercase `a–z` (26 keys)
- **24 active on Agents tab:** `a` (`open_artifact_files`), **`b` (`continue_paused_agents` — conditional, post-reboot only)**, `d` (`toggle_agent_header`), `e` (`edit_spec`), `f` (`agents_filters`), `g` (`scroll_to_top`), `h` (`hooks_or_collapse`), `i` (`show_notifications`), `j`/`k` (move), `l` (`expand_or_layout`), `m` (`toggle_mark`), `n` (`rename_cl`), `o` (`choose_agent_grouping`), `p` (`pick_deck`), `q` (`quit`), `r` (`agents_refresh`), `s` (`save_marked_agents`), `t` (`start_tmux_mode`), `u` (`clear_marks`), `v` (`view_files`), `w` (`reword` / edit wait), `x` (`kill_agent`), `y` (`agents_copy_reference`), `z` (`start_fold_mode`).
- **1 completely free on Agents tab (tab-disjoint):**
  - **`c`** (`start_checkout_mode` on Patches, `beads_close` on Beads — explicitly guarded `if self.current_tab != "artifacts": return`).

#### Uppercase `A–Z` (26 keys)
- **21 active on Agents tab:** `A` (`accept_proposal`), `B` (`toggle_deck_view_lock`), `D` (`toggle_attempt_view`), `E` (`edit_panel`), `F` (`edit_hooks`/fork), `G` (`scroll_to_bottom`), `H` (`hooks_or_collapse_all`), `I` (`toggle_hide_non_run_agents`), `J`/`K` (next/prev panel), `L` (`expand_all_folds`), `N` (`edit_agent_tribe`), `P` (`cycle_deck_view`), `Q` (`stop_axe_and_quit`), `R` (`agents_retry`), `T` (`open_tmux`), `U` (`toggle_agent_unread`), `V` (`view_agent_metadata`), `W` (`add_tag`/wait), `X` (`open_agent_cleanup_panel`), `Z` (`zoom_panel`).
- **5 completely free on Agents tab (tab-disjoint):**
  - **`C`** (`checkout`, Patches-only)
  - **`M`** (`mail`, Patches-only)
  - **`O`** (`cycle_grouping_mode_reverse` explicitly `False` on Agents; `beads_open_attachments` Beads-only)
  - **`S`** (`bulk_change_status`, Patches-only)
  - **`Y`** (`sync` / `files_copy_path`, Patches/Files-only)

#### Digits, Symbols, and `Ctrl+`
- **Digits `0–9`:** Taken by numbered member/neighbor jumps on Agents tab (`0` also saved-query slots in Archive).
- **Symbols:** 30 of 32 printable symbols are taken on Agents tab. Only **`&`** (globally unbound) and **`~`** (`start_sibling_mode`, explicitly no-op on Agents) are free.
- **`Ctrl+a..z`:** Free non-terminal-reserved keys are `ctrl+a` (tmux prefix), `ctrl+e`, `ctrl+v` (paste), `ctrl+w` (word delete), `ctrl+y`. None is mnemonic for "bead". `Ctrl+]` is used inside the prompt composer (`_prompt_bead_preview.py`), never as a top-level ACE app binding, and is awkward on non-US keyboards. `Alt+` is never used in `ace.keymaps.app`.

#### Leader Mode (`,`) — 27 Completely Free Keys!
- **Taken globally / on Agents:** `,` (repeat), `/` (metadata search), `a` (Archive), `b` (`reboot_details`), `h` (`agent_home`), `j` (next unread done), `k` (`hijack_agent`), `l` (`capacity_inspector`), `m` (Launch settings), **`n` (`add_bead_note`)**, `r` (`revert_agent`), `u` (mark all read), `x` (kill & edit), `y` (full history refresh), `<space>`, `.`, `@`, `>`, `Ctrl+G`, `B` (capture repro), `E` (update everything), `H` (collapse fold hint), `J` (next stopped), `L` (last error), `R` (runners), `T` (repro checks), `U` (update panel), `X` (kill & edit last).
- **Artifacts-only (free on Agents):** `,!`, `,c`, `,A`, `,C`, `,M`.
- **100% free everywhere in Leader Mode:**
  - Lowercase (13): **`,d`**, **`,e`**, **`,f`**, **`,g`**, **`,i`**, **`,o`**, **`,p`**, **`,q`**, **`,s`**, **`,t`**, **`,v`**, **`,w`**, **`,z`**
  - Uppercase (14): `,D`, `,F`, `,G`, `,I`, `,K`, `,N`, `,O`, `,P`, `,Q`, `,S`, `,V`, `,W`, `,Y`, `,Z`

---

### 4.2 Evaluating Every Keymap Candidate

| Candidate | Keystrokes | Mnemonic | Footer Visibility | Churn / Risk | Assessment |
| --- | :---: | --- | --- | --- | --- |
| **1. Bare `b` (move `continue_paused_agents` → bare `c`)** | **1** | **Perfect (`b` = bead, `c` = continue)** | **Main footer (`b bead`, conditional!)** | Tiny: `continue_paused_agents` was added 3 days ago (`74d3fffeec`), inactive 99.9% of the time, dynamically rendered everywhere | **★ PRIMARY RECOMMENDATION** |
| **2. Leader `,v` (or `,s`)** | 2 | Good (`,v` = view bead, beside `,n` = bead note; mirrors `v`/`V`) | `LEADER` footer (`v show bead`, conditional beside `n bead note`) | **Zero churn** (completely free globally) | **★ ZERO-CHURN ALTERNATIVE** |
| 3. Bare `c` / `O` / `M` / `S` / `Y` | 1 | Poor (zero "bead" intuition; conflicts with mental models like close/checkout/mail/sync) | Main footer | Zero churn | Weak — unmemorable |
| 4. Overloading `b` with `continue_paused_agents` | 1 | Perfect | Conflicting | **HIGH RISK:** pressing `b` right after a reboot intending to peek at a bead would silently bulk-resume all paused agents! | **REJECT — dangerous** |
| 5. Swapping `,b` (`reboot_details` → `,o` / `,D`) | 2 | Good (`,b` = bead) | `LEADER` footer only | Moves a recent key yet still pays 2 keystrokes and loses main-footer visibility | Strictly worse than Candidate 1 |
| 6. Context-aware `Enter` (`act_on_agent`) | 1 | Moderate | Main footer | **Broken ergonomics:** either hides bead whenever a gate or Patch exists (the exact moments you most want to read the bead!) or turns every `Enter → go to PR` into a 2-step chooser | **REJECT as primary** |
| 7. `&` / `~` / `Ctrl+]` | 1–2 | Poor | Main footer | Awkward shifted/terminal keys; breaks SASE conventions | **REJECT** |

### 4.3 Why Reclaiming Bare `b` (and Moving `continue_paused_agents` → `c`) Is the Right Call

Three facts verified directly in the repository make the `b` / `c` swap unusually clean:

1. **Frequency mismatch:** `show_agent_bead` is an everyday, multi-dozen-times-per-day read-only inspection action on bead-driven agents. `continue_paused_agents` only becomes available in the rare window immediately after a host reboot pauses local agents (`continuable_pauses(app) > 0`), after which `b` sits completely dead on the Agents tab for days or weeks.
2. **Negligible muscle-memory cost:** `continue_paused_agents` landed on `b` only three days before this task (`74d3fffeec`, Dec 29, 2026). Every single surface that displays its key — `KeybindingFooter._continue_paused_binding`, `RebootDetailsModal`, and `agents_main_sections.py` — already reads `app._keymap_registry.app.continue_paused_agents` dynamically. Nothing hardcodes `b`.
3. **Better mnemonic for *both* keys:** **`b`** = **b**ead (matching `b` on the Beads pane), **`c`** = **c**ontinue paused agents (currently the *only* completely free lowercase letter on the Agents tab!). Both stay cleanly tab-disjoint with Artifacts (`rebase` / `start_bead_issue_mode` on `b`; `start_checkout_mode` / `beads_close` on `c`) via `_CONTEXTUAL_APP_DUPLICATES` in `src/sase/ace/tui/keymaps/registry_app.py`.
4. **Main-footer discoverability (`ace.md`):** Because availability depends on whether the selected row has an associated bead, **`b bead`** obeys `ace.md`'s Footer Keybinding Convention Rule 1 ("appears in the footer if and only if it has a condition that is sometimes true and sometimes false"). Users immediately see `b bead` light up in the primary footer on any bead-linked turn, session, clan, or archived row.

*(And if Bryan prefers zero disruption to `b` regardless, **`,v`** — "view bead" in Leader mode right beside `,n` "bead note" — is ready as a drop-in fallback with identical behavior and full config override support via `ace.keymaps`.)*

---

## 5. Bead Resolution Semantics: Turns, Sessions, Clans, Archive & Remote

### 5.1 Why Write Resolution (`,n`) ≠ Inspect Resolution (`b`)

`src/sase/ace/tui/models/row_bead.py` (`bead_for_row`) was built for `,n` (`add_bead_note`, commit `f36370b4f3`), which is a **mutating action that can stop a running monitor**. Because sending a note to the wrong bead can interrupt another agent, `row_bead.py` intentionally:
- checks ONLY `turn.phase_bead_id or turn.bead_id` (ignoring `launch_bead_id`),
- refuses `epic_bead_id` on planners,
- rejects archived rows (`guard_archive_live_action`),
- rejects remote-fleet rows (`fleet_origin_alias`).

For **read-only Show Bead**, copying those restrictions verbatim breaks everyday workflows — **including this very research swarm (`sase-2ba.gem`, `sase-2ba.cdx`, `sase-2ba.cld`, `sase-2ba.grk`, `sase-2ba.final`, `sase-2ba.linker`)**, because `src/sase/agent/launch_bead.py` deliberately records only `launch_bead_id` (not `bead_id`) on swarm followers and scheduled standing-task runs!

### 5.2 Complete Resolution Matrix (All 12 Selection Cases)

Introduce a shared, pure, zero-I/O helper in `src/sase/ace/tui/models/row_bead.py` — e.g., `bead_for_row(row, rows, *, mode: Literal["write", "inspect"] = "write")` (or `inspect_bead_for_row(row, rows)`) — returning a typed `RowBead(project, bead_id, relation)` (or `MultipleRowBeads(project_beads)` / `NoRowBead(reason)`):

| # | Selected Node | Write Mode (`,n`) | **Inspect Mode (`b`)** | Provenance Chip Shown in Modal |
| --- | --- | --- | --- | --- |
| 1 | **Phase worker** (session/turn with `phase_bead_id`) | `phase_bead_id` | **`phase_bead_id`** (`p` jumps to parent epic) | `phase of <agent>` |
| 2 | **Task / Flag / Epic Lander** (`bead_id`) | `bead_id` | **`bead_id`** (`w` jumps to `works_on` if run bead) | `assigned to <agent>` |
| 3 | **Session container / Monitor / Gate / Workflow step** | Lineage walk over `phase_bead_id`/`bead_id` | Same lineage walk, falling back to **`launch_bead_id`** across session turns | `session <name>` |
| 4 | **Research-swarm follower** (`launch_bead_id` only, e.g., `sase-2ba.gem`) | `NoRowBead` | **`launch_bead_id`** (`sase-2ba`) | `launched for <agent>` |
| 5 | **Scheduled standing-task run** (`launch_bead_id` only) | `NoRowBead` | **`launch_bead_id`** | `launched for <agent>` |
| 6 | **Epic clan container** (`sase-1a` with phases) | `epic_bead_id` (`sase-1a`) | **`epic_bead_id`** (`1–9` drills into every phase) | `epic of clan <clan>` |
| 7 | **Research / Task-swarm clan container** (`sase-2ba`) | `sase-2ba` only if `.plan` loaded | **`sase-2ba`** via members' `bead_id` OR `launch_bead_id` (works even without `.plan`!) | `clan <clan>` |
| 8 | **Ad-hoc planner that launched an epic** (no own bead; `len(created_epic_ids) == 1` or unambiguous `epic_bead_id`) | `NoRowBead` | **Lowest-priority fallback:** `created_epic_ids[0]` (else `epic_bead_id` only when no higher-precedence bead exists) | `launched epic` |
| 9 | **Archived Agents row (`,a`)** | Blocked by archive guard | **Allowed (read-only!)** via `resolve_agents_read_agent(app)` | `archived · <relation>` |
| 10 | **Remote fleet agent** (`fleet_origin_alias` set, e.g., `apollo`) | Blocked (`sase bead note …` toast) | **Allowed when locally synced:** extract bead ID from row/clan, look up project's local `sase--beads` sidecar; on miss toast `"<id> not found locally — run sase bead show <id> on <alias>"` | `remote (<alias>)` |
| 11 | **Multi-bead clan or session** (2+ distinct beads, e.g., mixed custom clan) | `NoRowBead` toast | **Compact bead picker modal** listing the distinct beads (each with member label), or toast if v1 stays minimal (see §7) | Selected bead's relation |
| 12 | **Tribe panel header / Group banner / Empty list** | `NoRowBead` | `b` hidden from footer; pressing `b` toasts `"Select an agent row first."` | — |

**Strict safety invariant preserved:** All of `row_bead.py`'s existing project-isolation and parent-timestamp disambiguation rules (`_project(row)` + `_is_parent` session/workflow proof, rejecting cross-project timestamp collisions and parallel side-by-side siblings) remain intact! And per `decisions:project-labels-never-keys`, no user-facing toast or provenance label ever exposes a raw directory key like `gh_sase-org__sase`.

### 5.3 Rust Core Boundary (`decisions:rust-core-required`) & `launch_bead_id` Plumbing

Checking both repos revealed an important detail:
- `sase-core/crates/sase_core/src/agent_scan/wire.rs` (full `AgentMetaWire`) and `agent_scan/index/storage.rs` (SQLite `agent_artifacts.launch_bead_id` column) **already record and index `launch_bead_id`**.
- However, `sase-core/crates/sase_core/src/agent_scan/list/wire.rs` (`CompactAgentMetaWire`) and `list/project.rs` currently copy `bead_id`, `epic_bead_id`, and `phase_bead_id` — **omitting `launch_bead_id`**. Likewise, `src/sase/ace/tui/models/_loaders/_compact_meta_enrichment.py` omits `agent.launch_bead_id`.
- **Clean fix (zero schema bump):**
  1. In `sase-core`: add trailing additive `#[serde(default, skip_serializing_if = "Option::is_none")] pub launch_bead_id: Option<String>` to `CompactAgentMetaWire` (`list/wire.rs`) and copy `meta.launch_bead_id.clone()` in `list/project.rs` (exact pattern used for `escalation_lineage` and `bead_id`), plus round-trip unit test in `list/tests.rs`.
  2. In `sase`: ratchet `sase-core-revision.txt` past that commit (per `docs/rust_backend.md`), add `launch_bead_id: str | None = None` to the Python compact wire mirror, and set `agent.launch_bead_id` in `_compact_meta_enrichment.py` (with `getattr` fallback so older wheels degrade safely).
  3. **What stays in Python vs Rust:** The bead store read itself (`show_issue_detail`) **already runs in Rust** (`sase_core::bead` via `sase.core.bead_read_facade`). The `row_bead` tree walk operates strictly over ACE's TUI-projected `Agent` rows (`runtime_children`, `followup_agents`, `is_clan_container`, `cached_bead_display`), so keeping `row_bead.py` in Python alongside `,n` obeys the Core Memory 1.3 litmus test today. *(Reopen trigger: if the mobile gateway or a future web UI adds a "show node's bead" endpoint over clan/session records, lift the precedence rule into `sase_core` alongside `bead/cancel/rule.rs`.)*

### 5.4 Direct Store Lookup Without Full-Directory Scans

When opening `BeadPreviewModal` from the prompt composer (`K`), `_prompt_bead_preview.py` must route a bare mention across every enabled project (`load_bead_store_directory()` took `419 ms` cold). From the Agents tab, we **already know `RowBead.project` (the project directory key)**!

Off-thread (`asyncio.to_thread`):
1. Resolve `beads_dir = canonical_beads_dir_for_project(row_bead.project)` and `project_label` from the memory-only project display snapshot (`PROJECT_NAME`, honoring `decisions:project-labels-never-keys`) + `primary_workspace` from the project's spec.
2. Construct `BeadStoreRef(project_key, project_label, beads_dir, primary_workspace)` directly (falling back to `route_bead_mention` only if `project` is empty or the bead lives in a foreign store).
3. Push `BeadPreviewModal(store, bead_id)` — or push `BeadPreviewModal` **immediately** with a lightweight `store_resolver` callback so even `canonical_beads_dir_for_project` runs off the UI thread while the `◌ <bead_id>` loading skeleton paints at **0 ms**!

---

## 6. Visual & Interaction Design: Upgraded `BeadPreviewModal`

### 6.1 Visual Layout

Reusing `BeadPreviewModal` (`width: 90%`, `max-width: 160`, `height: 90%`, thick `$primary` border, `$surface` background) with upgraded body sections produces an immediately recognizable, cohesive, and genuinely beautiful SASE TUI surface:

```text
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ ◈ TASK · bob  sase-2ba                                                 sase  ┃
┃ Show Bead Keymap on Agents Tab                                               ┃
┃  ◐ in progress   large   ◈ bob    ·  from sase-2ba.gem (launch bead)         ┃
┃ ┌──────────────────────────────────────────────────────────────────────────┐ ┃
┃ │ WHY  Bob #agent request (sase block)                                     │ ┃
┃ │                                                                          │ ┃
┃ │ ## Bob Task                                                              │ ┃
┃ │ Show Bead Keymap on Agents Tab                                           │ ┃
┃ │ - I need a way to show the contents of the current bead associated...    │ ┃
┃ │ - You should think hard about which keymap to use...                     │ ┃
┃ │ - I was thinking that the sase TUI's command-mode panel (`:`)...         │ ┃
┃ │                                                                          │ ┃
┃ │ ## Description                                                           │ ┃
┃ │ This task lives in Bryan's Bob vault. Never edit vault files...          │ ┃
┃ │                                                                          │ ┃
┃ │ ── NOTES (2) ──────────────────────────────────────────────────────────  │ ┃
┃ │ #1 · 2027-01-01 18:20 · bryan                                            │ ┃
┃ │   Focus especially on keymap ergonomics and Archive support.             │ ┃
┃ │ #2 · 2027-01-01 18:35 · sase-2ba.plan · 📎 notes.png                     │ ┃
┃ │   Swarm launched across 4 researchers.                                   │ ┃
┃ │                                                                          │ ┃
┃ │ ── RELATED ────────────────────────────────────────────────────────────  │ ┃
┃ │ Works on  ◐ sase-1zz · Agents tab bead navigation · closes on done       │ ┃
┃ │ PHASES                                                                   │ ┃
┃ │   1 ✓ .1  Core wire launch_bead_id                               small   │ ┃
┃ │   2 ◐ .2  Upgraded BeadPreviewModal                             medium   │ ┃
┃ │                                                                          │ ┃
┃ │ ───────────────────────────────────────────────────────────────────────  │ ┃
┃ │ Project    sase                                                          │ ┃
┃ │ Assignee   sase-2ba.plan                                                 │ ┃
┃ │ Owner      bryanbugyi34@gmail.com                                        │ ┃
┃ │ External   bob:req:ccb5d6cf6b57                                          │ ┃
┃ │ Created    2027-01-01 18:05 EST · 44m ago                                │ ┃
┃ │ Updated    4m ago                                                        │ ┃
┃ └──────────────────────────────────────────────────────────────────────────┘ ┃
┃ ──────────────────────────────────────────────────────────────────────────── ┃
┃ j/k | n note | ⏎ pager | B beads | 1-2 phase | p parent | w works-on |       ┃
┃ y id | o edit | r reload | esc                                               ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
```

### 6.2 Content Upgrades to `BeadPreviewModal` (All 0 ms Extra I/O!)

Every field below is **already present** on `preview.issue` from the 17 ms Rust `show_issue_detail` call:

1. **Full Notes section (replaces the 3-line `_notes_value` truncation):** Render every note in chronological order with `#ordinal · local timestamp · author [· edited]`, full wrapped body text (sanitized via `strip_terminal_controls`, never Rich-markup-interpreted), and inline attachment pills (`📎 <name>`).
2. **Creation Reason line:** Shown compactly above the body when `issue.creation_reason.strip()` is non-empty.
3. **Return Record block:** Shown when `issue.return_record` is present (outcome chip `✓ done` / `◐ partial` / `⊘ declined`, summary, verification line, evidence ref or no-evidence reason).
4. **+1 Evidence block:** Shown when `issue.plus_one_evidence` is non-empty (matches `beads_detail.py` and `_agent_bead_section.py`).
5. **Close History, External Ref, Patch/Bug, Refs, and Attachments:** Included cleanly in the property grid when non-empty.
6. **Optional Provenance Tag:** When opened from an Agents-tab row, show a subtle dim cue on the chip row (`from <agent> · assigned / launch bead / epic / archived / remote (<alias>)`) so the user immediately sees *why* this bead matched the selected node.
7. **Followers — Keep Off the 17 ms Critical Path:** Because `load_followers()` takes **~4.56 s**, it must **never** run inside `load_bead_preview()`. Either:
   - Leave full `FOLLOWERS` in `Enter` → `PagerScreen` (simplest, zero background load), **or**
   - Load `load_followers()` in a secondary, cancellable Stage-2 worker *after* the 17 ms Stage-1 card has already painted, guarded by `(request_id, bead_id, paint_generation)` so navigating away or closing cancels cleanly with zero flicker.

### 6.3 Complete In-Modal Keybindings (Zero Collisions Verified)

Audited directly against `BeadPreviewModal.BINDINGS` (`src/sase/ace/tui/modals/bead_preview_modal.py:51–72`):

| Key | Action | Status |
| --- | --- | --- |
| `j` / `k`, `Ctrl+D` / `Ctrl+U`, `g` / `G` | Scroll body | Existing |
| `1`–`9` | Drill into numbered phase / child bead | Existing |
| `p` | Drill up to parent / epic bead | Existing |
| **`w`** | **Drill into `works_on` target bead** (`decisions:run-links-to-its-bead`, when present) | **New** (free key) |
| `Backspace` | Navigate back through breadcrumb history | Existing |
| **`n`** | **Add note to the currently shown bead** via `open_bead_note`, then reload card & invalidate Agents-tab caches (`_forget_cached_bead`) | **New** (free key) |
| **`Enter`** | Open full `PagerScreen` (`bead_detail_link_resolution`) with clickable links, followers, artifact-link neighborhood, `/` search, and split panes | Existing (label footer `⏎ pager`) |
| **`B`** | **Jump to this bead in Artifacts → Beads pane** (only shown when launched from ACE app; dismisses modal, focuses bead, records link-trail hop so `Ctrl+O` returns to Agents tab) | **New** (free key) |
| `y` / `Y` | Copy bead ID / copy linked plan path | Existing |
| `o` / `Z` | Open linked plan in `$EDITOR` / viewer | Existing |
| `r` | Reload live bead from canonical store (`decisions:live-bead-not-snapshot`) | Existing |
| `q` / `Esc` | Close modal and return cleanly to the Agents tab | Existing |

### 6.4 Performance & Concurrency Contract (`tui_perf.md`)

- **Footer & action availability (UI thread):** Strictly O(1) memory-only via `inspect_bead_for_row()` — zero `stat()`, zero `glob()`, zero bead-store opens (`tui_perf.md` Rules 1 & 8).
- **Modal open (UI thread):** Push `BeadPreviewModal` synchronously with `◌ <bead_id>` loading header (**0 ms** perceived latency).
- **Store resolution & bead read (off-thread):** Both `BeadStoreRef` resolution and `load_bead_preview()` execute inside `asyncio.to_thread()` behind `BeadPreviewModal`'s existing `_load_request_id` / `_paint_generation` stale-drop guards (`tui_perf.md` Rules 1 & 4).
- **Live cache consistency after `n`:** Reusing `open_bead_note`'s `after_save` callback automatically invokes `_forget_cached_bead()` so the Agents tab's Context card and the open `BeadPreviewModal` stay synchronized with the canonical store.
- **No pump blocking:** No slow awaits in `call_later` / `call_after_refresh` / timers (`tui_perf.md` Rule 2).

---

## 7. Recommended Implementation Plan & Open Decisions

### Phased Rollout

1. **Phase 1 — `sase-core` Compact Projection (`launch_bead_id`)**
   - Add additive `launch_bead_id: Option<String>` to `CompactAgentMetaWire` (`crates/sase_core/src/agent_scan/list/wire.rs`, `project.rs`, `tests.rs`).
   - Mirror in `sase` (`src/sase/ace/tui/models/_loaders/_compact_meta_enrichment.py`) and ratchet `sase-core-revision.txt`.

2. **Phase 2 — Unified Read/Write Row-Bead Resolver + `:` Command Line Upgrade**
   - Extend `src/sase/ace/tui/models/row_bead.py` with `inspect_bead_for_row()` (covering `phase_bead_id`, `bead_id`, `launch_bead_id`, confirmed name-derived ID, unambiguous `created_epic_ids`, clans, Archive rows, and locally synced remote-fleet rows; keeping `,n`'s write semantics untouched).
   - Add exhaustive unit tests in `tests/ace/tui/models/test_row_bead.py`.
   - Upgrade `src/sase/ace/tui/command_line/sources.py:selected_entity_values()` to reuse `inspect_bead_for_row()` so manual `:` commands get accurate `sel` bead ranking on sessions, clans, and swarm followers.

3. **Phase 3 — Upgrade `BeadPreviewModal` into a Complete Bead Reader & Action Card**
   - Update `src/sase/ace/tui/modals/bead_preview_render.py` and `bead_preview_modal.py`:
     - Full chronological Notes section (removing the 3-line cap), Creation Reason, Return Record, +1 Evidence, Close History, External Ref, Patch/Bug, Refs, Attachments, and optional provenance chip.
     - Accept either an eager `BeadStoreRef` or a lazy off-thread store resolver (`project_key` → `BeadStoreRef`) so the modal mounts in 0 ms without pre-scanning enabled projects.
     - Wire **`n`** (Add Note → `open_bead_note` → live reload), **`w`** (`works_on` drill-down), and optional **`B`** (jump to Artifacts → Beads pane with `Ctrl+O` trail back).
   - Add unit & visual snapshot tests covering task, epic, phase, flag, standing, Bob task, `works_on` run, and multi-note beads.

4. **Phase 4 — Agents-Tab Action, Keymap, Footer, Palette, Help, and Footprint Wiring**
   - Add `show_agent_bead` action (`src/sase/ace/tui/actions/agents/_show_bead.py`) supporting Live Inbox and Agents Archive (`,a`), plus multi-bead handling and friendly `NoRowBead` toasts (never exposing raw project directory keys).
   - Rebind `continue_paused_agents` from `b` → `c` and bind `show_agent_bead` to `b` in `src/sase/default_config.yml`, `AppKeymaps`, `bindings.py`, `metadata.py`, `registry_app.py` (`_CONTEXTUAL_APP_DUPLICATES`), `_app_action_availability_agents.py`.
   - Surface conditional **`b bead`** chip in `KeybindingFooter` (`_keybinding_bindings_agents.py`, `_display_detail_footer.py`, including Archive footer!).
   - Register in `;` Command Palette (`commands/_app_metadata_actions.py`, `commands/_availability_agents.py`), `?` Help modal (`modals/help_modal/agents_main_sections.py`, `agents_archive_sections.py`), and Footprint catalog (`src/sase/footprint/catalog.jsonl`).

### Key Decisions for Bryan / `.plan` to Confirm

1. **Keymap choice:** Confirm reclaiming bare **`b`** for Show Bead (moving 3-day-old `continue_paused_agents` to bare **`c`**) vs the zero-churn leader alternative **`,v`** (beside `,n`).
2. **Multi-bead clan / session behavior:** When a custom clan or session spans 2+ distinct beads, should pressing `b` open a tiny **bead chooser modal** (recommended for polish) or toast `"The agents of <name> follow different beads. Select one agent."` (simpler v1, matching `,n`)?
3. **Followers in `BeadPreviewModal`:** Keep full `FOLLOWERS` behind **`Enter` → `PagerScreen`** (simplest, zero background load) or stream it in via a non-blocking **Stage-2 worker** (~4.5 s after the 17 ms Stage-1 paint)?
