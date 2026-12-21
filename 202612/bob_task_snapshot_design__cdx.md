# Put the original Bob task first

**Design review · 21 December 2026 · cdx**  
For `sase_bob.md#^bob-bead-task-field` and its annotated screenshot of `bob-cli-120`.

**Build it.** Give each Bob bead one frozen, readable copy of the request that created that generation. Put it in `issue.task_type_fields.obsidian_task`. Show it under **Bob task**, ahead of **Description**. Let people see the request immediately and unfold the operating instructions. Give workers both sections in full.

The decisive part is the order in which this ships. **Release the readers first.** A bridge-only change would make the screen tidier by silently taking requirements away from workers.

## What the screenshot tells us

The marked region is the **BEAD** section of the Agents tab’s Main deck, inside the Context card for a queued worker. A queued job is precisely when the reader needs to recognize the request at a glance. The missing words at the end of the visible title name the repository. The rest of the screen is largely occupied by rules about the vault, planning, delivery and closing.

I read the task through Bob, viewed its digest-checked attachment, then used an audited JSON read of the pictured bead. Its stored title is intact at 74 characters. Description is 1,206 characters over 22 source lines. The opening task fence starts after 198 characters. The bridge caps titles at 160, so raising that limit would do nothing here. SASE collapses whitespace in `agent/bead_display.py::normalize_bead_text` before handing the description to Rich. This removes the boundaries between the instructions, quote, source, and return contract. I could reproduce the dense paragraph, though the standalone renderer wrapped the full title. Test clipping in the actual deck too.

I also measured the six Bob beads returned by `sase bead list -s all -T bob -u 2026-12-20 -n 0 -f json` in the SASE project. Three were direct and three plan. Median description length was **984 characters**. The median quoted task was **82 characters**, with a range of 34–242 and one to six lines. All six used the same opening wrapper and repeated the title exactly. This small local sample favors a compact default. It contains no research or long checklist examples, so it cannot justify a storage limit.

## The interaction I would ship

### At rest

Keep the existing grid, heading, type chip and fold controls. When the snapshot starts with exactly the bead title, let one row serve both purposes. Wrap the last words. A reviewer can read the whole request without following a link, scrolling past a command or seeing a Markdown fence.

```text
▸ BEAD · ◆ task bob-cli-120
     Bob task: Remove clean/chore type lead expansion configuration from my
               chezmoi repo!
  Description: Plan · return required   ▸ zz to show
         Size: large
    Task type: ◈ bob
      Created: Dec 21
```

I passed the example through `_plan_free_bead_summary` and `ResponsiveBeadSection`, and sketched the above in memory using Rich with the same 15-cell label column. Counts include the BEAD heading. The sketch abbreviates the date. These measurements cover the layout only. The full TUI still needs testing.

| Available cells | Current section | Description alone | Compact sketch |
|---:|---:|---:|---:|
| 80 | 29 rows | 23 | 7 |
| 44 | 59 rows | 51 | 9 |

**For a longer request**, reserve space for one meaningful detail after the headline. Show the first pending requirement if available, else the first substantive note. Keep the body in source order on expansion. Avoid spending the preview on the locator, timestamp or retired work. Here is a synthetic example of a redo.

```text
▸ BEAD · ◆ task demo-42
     Bob task: Keep formatting when pasting
               into weekly planning notes
               1. [ ] Preserve nested lists
               … more · zz to show
  Description: Changes requested · Plan
         Size: large
    Task type: ◈ bob
```

- Aim for three wrapped headline rows and up to two detail rows in the digest. Count terminal cells, including wide characters. Use an explicit overflow cue whenever text is hidden, even for a single very long line. At widths below 40 cells, stack label and value. Keep a contiguous key hint.
- Use the existing Bob lilac accent (`#D7AFFF`) for the label or glyph, normal high-contrast text for the request, and dim only metadata. Keep the checkbox, labels and fold glyph meaningful in monochrome, following [W3C’s use-of-color guidance](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html). No new border, tab, hotkey or second scroll area.
- Use the existing fold scale. Default `zz` cycles levels, `zA` toggles the focused section. Resolve hints from the active keymap. Update foldability detection, logical text, responsive rendering, selection ranges and pager output together. When full, retain paragraphs, code, indentation and checkboxes. The metadata pager should always have the full version.
- Derive the description hint from stored mode and close-policy stamps. Say “return required” only when stamped. For custom descriptions preserve a real excerpt. Put the quoted feedback first in new redo descriptions, ahead of the generic instructions. “Changes requested” needs positive evidence such as the bridge’s exact feedback wrapper. Generation alone is insufficient.
- If the current title differs, show both **Task title** and the original **Bob task**. Never strip a prefix on substring similarity. This matters for renamed beads and titles longer than the cap. A title-only original is still a valid task.

### Expanded

```text
     Bob task: Keep formatting when pasting into weekly planning notes
               Task: notes.md#^weekly-paste · in notes ‹ dev
               Created: 2026-12-21

               Requirements:
               1. [ ] Preserve nested lists
               2. [ ] Keep code indentation

               Notes:
               - Example in image-1.png

  Description: Requested changes (quoted feedback)
               Keep the empty line before the code sample.

               Never edit vault files. Read-only bob query is fine.
               [full plan and return instructions continue here]
```

The full view shows the complete approved mirror. The last line above abbreviates the illustration only. Keep the generated attachment note and its existing open action. Checkboxes are historical text and cannot change the vault. Where Markdown is a transport or the user is copying a body into a prompt, emit explicit literal quoting. Where the renderer can draw literal text directly, leave the transport fence off the screen.

## What to store and why

Bob already owns the extraction. Its targeted schema-2 request supplies ordered rows, title parts, attachment references, metadata and relations. It separates the SASE recipe. The bridge already builds the representation we want.

I ran the bead mirror against this very task. Five rows and one attachment were accounted for with no holds. The screenshot appeared as `image-1.png`. With the parent `dev` supplied as a private source in memory, the locator disappeared and the requirements stayed. This is why a fresh vault read, raw Markdown slice or generic Obsidian embed would be a step backwards. [Obsidian’s own link documentation](https://obsidian.md/help/links) also illustrates how vault-specific names and paths enter links.

| Stored fact | Proposed contract |
|---|---|
| `issue_type=task`, `task_type=bob` | Both must match. Continue bridge-only creation. |
| `task_type_fields.obsidian_task` | One UTF-8 string, the final `_require_complete(projection.worker).text` with its line breaks, after attachment naming. Never add an outer fence, instruction prefix or JSON envelope to this value. |
| `title` | Keep the existing capped first line for identity and lists. Preserve the complete first line inside the snapshot for fidelity. |
| `description` | Vault rules, plan or research delivery, enforced return or legacy return block, and separately quoted redo feedback. Drop the old task lead-in and quoted task. Keep a short missing-request recovery instruction for older workers. |
| Other fields and records | Keep request ID digest, generation, mode, optional linker, exact recipe and its digest, external reference, size, close stamps, lineage, notes, links, attachment manifests and ledger mirror digest in their current roles. |

Use the plugin’s `_field("obsidian_task", required=False, type="string", label="Bob task", …)` with the existing `data` role. **Optional in the catalog, required and nonblank in every new bridge draft.** The bridge must enforce that invariant before publication, including when a caller passes an already built projection. The current `_require_complete` call inside `bead_description` is easy to accidentally delete with the quote. Do the check once in a common initial/redo draft builder. Keep the stored text byte-for-byte after testing for blankness.

One generation gets one snapshot. On redo, freeze the then-approved mirror for the new bead, retain `derives-from` and leave the previous bead intact. Display the generation where it helps disambiguate a redo. A later edit in Obsidian cannot silently change the work already approved. Nobody needs a vault checkout to read the bead.

### Why this option wins

| Approach | Evaluation |
|---|---|
| Extract a quote from every description forever | Useful as a narrow historical reader. Editable prose and nested fences make a poor schema. |
| Reuse `body_template` | Cheap for some Markdown outputs. It appends after description, substitutes verbatim, needs a template-role field and depends on the local plugin. It misses the exact panel in the screenshot and the swarm brief. |
| Store a whole Bob request, live link or second artifact | Adds vault coupling, privacy exposure or another lookup. The mirror already covers the task content. |
| Add a global `Issue` column or generic layout language | Broad migration and permanent API for one producer. Revisit if a second task type needs an independently authored source section. |
| **One typed string plus shared read logic** | Reuses event storage and JSON, supports missing plugins, preserves search and gives each renderer control over spacing and disclosure. Costs coordinated reader changes. |

## What I tested before recommending the split

I exercised current code with temporary in-memory models. A synthetic task had a unique `ONLY_IN_TASK` requirement, a code fence and a macro-like line. Its title and worker instructions did not contain the sentinel.

| Probe | Result on the checked-out software |
|---|---|
| Validate through `task_type_field_problems` | Current spec rejected the extra key. Adding one optional data string in memory accepted existing fields, the multiline value and a value with 30,000 extra Unicode characters. This tests validation only. |
| Move the task from description to that field | The requirement disappeared from both the Agents section and `_build_swarm_task_brief`. Before the move it appeared on row 8 at 80 cells and row 16 at 44 cells. |
| Render through `render_task_type_display_block` | Known Bob spec with the added field and no template returned an empty string. With the registry absent, the fallback printed both the field and a synthetic `sase_block` value. |
| Look up `search_field_value(issue, "obsidian_task")` | Empty. Rust’s searchable field list also excludes it. |
| Compare a text-only draft with a different stored task via `recovered_draft_matches` | Returned true. This helper currently checks the attachment manifest. Other identity checks happen separately. |
| Feed a fenced task containing an uppercase `NOTES` line into Telegram’s `bead_show_to_markdown` | The formatter opened a Notes section mid-quote. A new heading alone would leave this failure intact. |

I discarded the in-memory changes. I did not launch a production worker, run a full integration suite or conduct a user study.

## Implementation map

The source references below are relative to the named repos. I inspected SASE `e5749d15ae`, its pinned sase-core `8281196d`, sase-bob `e9a7716`, bob-cli `3a271866`, sase-telegram `8faefc3` and sase-android `6eecfb8`.

### 1. Give every reader the same answer

In **sase-core**, put a small pure projection beside `bead/wire.rs`. Given type, subtype, fields and description, return the task text if any, the display description and its provenance (stored field, recognized historical wrapper, absent or invalid). Keep ordinary bead output unchanged. Expose this through `sase_core_rs`, with a thin SASE adapter, and advance `sase-core-revision.txt`. This follows `decisions:rust-core-required`. Presenters own styles and fold state. The bridge owns Bob-specific source sanitization. No UI imports the plugin or invokes Bob.

The event wire already has a string map. See `bead/mutation/create.rs`, `bead/events/reduction.rs`, `bead/wire.rs` and SASE’s `core/bead_wire.py`. No database column or old-event rewrite is needed. Standard SASE updates already restrict typed field replacement to flag thresholds in `bead/_project_mutations_crud.py`. Guard replacement/removal of the snapshot in the Rust mutation path too, where `mutation/notes_update.rs` can replace the whole map. Preserve historical event replay.

**Historical beads.** The pictured bead should improve on day one. When the key is absent, recognize only the exact historical bridge preamble and quote lead, their immediately following variable-length `text` fence, a valid matching close and a known delivery/return boundary. Preserve the rules before it and everything after it, including later feedback fences. Never use “first code block”. If anything is ambiguous, show the entire original description with its line breaks. Keep stored JSON and old gate bytes unchanged. Preserve the legacy swarm brief when no field exists. A full read may reposition an unambiguous historical quote while preserving the text and the worker rules. A blank key on a new draft is an error. Show a visible missing-task warning on read and hold an affected launch for review.

**Worker delivery.** In `default_config.yml`, `bd/work_task` directs the worker to `sase bead read`. The single-worker compiler in `bead/work_sase_block.py` can inject that macro. The swarm path in `bead/work_sase_swarm.py` composes its own brief from title and description. Feed the snapshot explicitly to both paths. Fence the task once as quoted data. Retain the swarm’s inert enclosing brief, separate launch feedback and current trailing separator. Avoid duplicating the title when identical. Preserve the exact recipe as the only recipe input. Keep the distinct local `#bob` prompt path in `bob_sase/prompt.py` isolated from portable bead text.

Draw fences longer than any internal backtick run, as in `prompt.quote` and `_literal_fence`. This keeps nested code literal under [CommonMark §4.5](https://spec.commonmark.org/0.31.2/#fenced-code-blocks). Test the actual SASE expansion pipeline too, including `#plan`, `%id`, `$(...)`, `---`, template braces and attachment-like text. Markdown quoting alone cannot establish what a downstream parser will execute.

### 2. Cover the surfaces people actually use

Paths in the table start at `src/sase/` unless another repo is named. Use an explicit Bob branch **before** the unknown-plugin fallback in `task_types/body.py`. Consume the snapshot once and exclude the raw Bob field list from ordinary prose. Preserve other task types’ template rendering.

| Surface | Concrete change |
|---|---|
| Agents, metadata pager and session previews | Extend `ace/tui/models/_agent_associated_plan_types.py::BeadSummary` and `agent_associated_plan.py::_plan_free_bead_summary`. Carry multiline text separately without `normalize_bead_text`. Implement the two states in `widgets/prompt_panel/_agent_bead_section.py`. The metadata pager builds the same section directly. Update `agent_session_preview_cache.py` and `agent/bead_display.py` so summaries lead with the request. Compute during existing background enrichment. Zero vault, plugin discovery, disk or network I/O on paint. |
| CLI, pager and JSON | Emit **BOB TASK** before **DESCRIPTION** in `bead/cli_detail_render.py` and `cli_detail_sections.py`. Cover full read/show, batch, full list and search. Keep plain text copyable, with a quoted-data lead and safe fence. `cli_detail_json.py::issue_to_wire_dict` already carries the map. Keep `.issue.description` separate. Preserve compact row height. |
| Artifacts → Beads and modal | Add a sibling section in `widgets/artifacts/beads_detail_body.py`. Update the separate `modals/bead_preview_render.py::bead_description_markdown` path and modal label. In `bead_editor_modal.py`, put a read-only task above the editable description. Never save a composed display document as the description. |
| Copying and external issue creation | Body copy uses `pane.preview_for_row`, but the palette’s `_palette_artifact_previews.py::_bead_values` assembles description and notes itself. Align them. In `_artifacts_beads_issue_actions.py`, show the source for review and offer a deliberate way to include it in an outgoing issue. Respect audience boundaries. Never silently append private context. |
| Search and retained references | In core `bead/search.rs`, add one named `obsidian_task` field restricted to Bob. Both replay and `read_model/queries.rs::search_in` use the shared matcher. Update Rust `bead/cli/rendering.rs` and Python `bead/cli_query_render.py` to show the actual match ahead of boilerplate, including title hits. Include the field in `ace/tui/widgets/artifacts/beads_filtering.py` and preserve existing reference protection in `core/agent_artifact_run_protection.py`. Never index the recipe or all plugin fields. |
| Generated bead pages | Add the section in `bead_pages/rendering_identity.py::render_prose_sections` only for already publishable content. Maintain structural escaping, attachment visibility and the 10,000-character prose bound. Truncate **inside** the fence, then close it and signal omission. Keep full local reads lossless. Use normal refresh and publication paths per `decisions:machine-link-writes-off-primary`. |
| Launch, triage and snooze | Bob drafts open. Its normal `launch_gate.py` shows ID and destination, with special recipe review for command substitution. Preserve this narrow disclosure. A revoked request can enter ordinary triage. Add the task to new `_task_gate_preview.py` and inherited snooze previews outside the description/notes recovery region. Reproduce persisted previews byte-for-byte in `notification_gates/kind_validation/`. Suppress snapshot and recipe from generic `task_type_gate_presentation.py` facts even with no registry. |
| Telegram | `sase-telegram/src/sase_telegram/inbound_handlers/beads.py` runs show, then `bead_format.py` parses the output. Make the parser fence-aware, including variable lengths, indentation, blank lines and all-caps content. Treat BOB TASK as literal free text. Check final MarkdownV2 escaping and long-message splits. |
| Mobile | Python `integrations/_mobile_helper_beads.py` includes the map. Rust `sase_core/src/host_bridge.rs::MobileBeadDetailWire` omits it, as do the Android DTOs. Expose **only** an optional projected `obsidian_task` on detail. Update gateway `contract.rs`, snapshot and fixtures, Android `HelperWire.kt` and `HelpersScreen.kt::BeadDetailPanel`. The Android panel caps the visible description at three lines. Add separate disclosure with accessible labels and state, following the [WAI disclosure pattern](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/). |

Check both implementations of compact search. `main/bead_fast_path.py` defers read/show/list and full search to Python, while compact search can run in Rust. Keep the callable Rust `bead/cli/read_commands.rs::handle_show` in sync or explicitly defer Bob detail there. The task is already a complete JSON string, so adding a second top-level copy to the ordinary bead schema buys nothing.

I found no independent full bead renderer in the inspected sase-nvim (`1d04cc8`) or Bob Obsidian plugin (`7334c955`) sources. SASE’s editor helper returns a title/identity preview. An Agent Note or `@bead` citation is also a pointer. Keep these lightweight unless they grow a detail view.

### 3. Change the bridge and prove recovery

In sase-bob, start with `src/bob_sase/task_types.py`, `draft.py::bead_draft`, `bead_redo_draft`, `bead_description` and `bead_redo_description`. Check `claim.py` as well as intake and `reactions.py`. Intake and explicit claims share the initial builder. Use the same approved `TaskProjection` across draft, manifest, notes, links and digest. The existing create call in `sase_api.py` writes both the map and the description together. Update `docs/dispatch.md`, misleading field comments, field-count tests and description-based fixtures. Regenerate catalogs where Bob is actually snapshotted. No new Bob CLI verb is needed.

**Prevent leaks before the commit.** Use `MirrorPolicy.bead` from `mirror.py` with existing destination, private-source, link and attachment checks. Never substitute `local_prompt`. Run the existing `leaks_links` check on the final candidate snapshot before publication. Extend `harvest.py::_privacy_leak`, which checks description and gate presentation, to cover the field too. Check research harvest paths where the bead object can be absent. A later alarm cannot retract published bytes. Keep payloads out of logs, debug representations, exception text, gate summaries and analytics. Preserve the intentional recipe-only confirmation preview.

**Prevent silent adoption of different text.** Keep the existing external-reference lock, generation/owner checks, recipe validation, destination checks and attachment verification. Compare the stored snapshot with the prepared one whenever a draft is recovered or returned by a concurrent creator. A mismatch should hold that generation with an actionable reason, without rewriting it or creating another bead. Distinguish a text mismatch from a missing upload. `store.py::recovered_draft_matches` currently delegates to `sase_api.py::draft_manifest_matches`. Also address the exact field-map equality check before redo lineage repair in `sase_api.py`. Only tolerate a missing historical field when the recognized original quote proves equivalence and the remaining fields match. Never drop the key from both sides unconditionally.

Keep `request_digest` (identity), `sase_block_digest` (recipe) and `TaskProjection.digest()` (mirror plus attachment facts) distinct. A hash of the new text alone cannot reproduce the last one. Today the ledger transition precedes digest recording. Persist the two together or make recovery explicitly detect and verify an interrupted write. For resumed claims and launch preflight, verify a valid stored snapshot or known legacy envelope and the original reservation. If evidence is insufficient, hold for inspection. Never reconstruct historical text from today’s vault.

## Adjustments to the request

1. **Define “Obsidian representation” as the existing sanitized mirror.** Preserve the words, hierarchy, requirement states and allowed source context. Raw vault syntax can disclose private paths and would make the feature depend on a second parser.
2. **Define “initial” per bead generation.** A redo deserves its own approved context. Keep new feedback separate from the task. Allow navigation to the prior bead through existing lineage.
3. **Apply “all UX surfaces” according to purpose.** Full detail views show both sections. Dense lists, pickers and notifications show an identifiable first line or an existing safe pointer. Restricted launch approvals retain their existing audience. Showing the full payload everywhere would recreate the screenshot and widen disclosure.
4. **Include search, replay and worker delivery in acceptance.** These are easy to miss in a visual review. Preserve old records, use conservative read-time recognition and skip bulk backfill. Avoid an indefinite period of storing the same task twice.

## Rollout and acceptance

**Release order.** Land the core projection, search and mobile wire first, then the pinned SASE readers and prompt paths, Telegram and Android. Exercise them against synthetic split beads before changing the writer. Update the bridge’s dependency floor (currently `sase>=0.18.0`) and probe installed reader capability, including remote worker environments. Check the host running the writer and the hosts consuming the work independently. Keep the previous writer deployed until the active fleet passes. When cutting over, use a short guard in the description such as “If Bob task is missing, read `.issue.task_type_fields.obsidian_task` in the bead JSON before proceeding.” Fail closed on an incompatible launch. Follow the SASE sunset-flag policy for any temporary old behavior kept reachable during migration. Roll back by stopping new split writes while keeping the new readers.

**Release checks**

- Replay a captured legacy shape, a hand-edited near miss, an old redo with multiple fences, a plugin-absent host and a non-Bob task with the same key. No duplicate sections, fabricated source, lost bytes or recipe spill. Validate previously issued gates.
- Round-trip direct, plan, research with and without linker, explicit claim, redo and retry after a crash. Confirm the entire snapshot survives event replay, JSONL export, cached reads and JSON detail. Verify the required return, parent close and recipe behavior stay intact.
- Put a unique phrase only in a nested requirement. Require it once in each full task section and every applicable worker brief, zero times in the new stored description, and a real hit in both search paths and the TUI filter. Repeat for multiline code, retired requirements, a title over 160 characters, nested backticks and a task over 10,000 characters.
- Exercise private ancestors, blocked media, safe links, duplicate attachment bytes, changes under a stable ID and an omitted plugin. Confirm holds before publication, stable labels, no duplicate drafts and no raw vault paths or command expansion. Test the Telegram section trap and Android’s gateway round trip.
- Capture the **queued** Context card at 80 and 44 cells and in a narrow split. Check full metadata pager, Artifacts, preview, editor, copying, monochrome and large text. Test the pictured title ending and a task with a real first requirement. A reviewer should be able to name the job and target from the resting view, then reveal the full source and instructions with one familiar action. Measure navigation against the project’s p95 target under 16 ms. No paint-time lookups.

## Recommended solution

Ship **one immutable `obsidian_task` string on Bob task beads**, sourced from the final approved projection. Show the original request first, fold the operational description on dense screens, and keep both explicit in every full worker read. Give the bead in the screenshot the same visual treatment through strict historical recognition. Make the first release prove that a requirement visible in Bob reaches the queued card, search and every worker exactly where it belongs. Then switch the writer.
