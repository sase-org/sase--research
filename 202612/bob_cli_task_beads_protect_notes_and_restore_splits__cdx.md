# Seven bob-cli fixes to protect task notes and restore same-note splits

Independent research by cdx · 16 December 2026

**Start with the two unattended losses.** A successful reconcile can erase a sentence, a second task link, and even both Pomodoros involved. Then fix cancellation, which can discard a whole branch of notes in one gesture. I recommend **seven tasks in one sequential epic**, with one phase per row and one lander responsible for integrated verification and task closure. The order is the proposed work order.

| Rank | Ready task | Size on file | Why work it here |
| --- | --- | --- | --- |
| 1 | `bob-cli-xd` — preserve prose when deduplicating a completed task | S | Background processing deletes authored text. I found two independent deletion paths and an order that empties both entries. |
| 2 | `bob-cli-xc` — keep continuation paragraphs during cancellation and blocking | S | The same unattended writer silently loses ordinary indented text under two different task states. |
| 3 | `bob-cli-xa` — retain child notes on immediate cancellation | M | One cancel can remove other tasks' links too. A project cancel can affect many residents. Reuse the survival rule from phase 2. |
| 4 | `bob-cli-xb` — preserve the Markdown list marker when pruning a link | S | A surviving task silently disappears from reconcile's active references. Finish the same prune code and shared fixtures while they are in scope. |
| 5 | `bob-cli-yk` — protect text beside an unclosed cancel field | S | A malformed field can swallow the new completion date or the following field. I reproduced the latter in both writers. |
| 6 | `bob-cli-yl` — remove stale dates on opposite-state closes | M | Prevent a cancelled task from also matching completion queries. Build on phase 5's field boundaries. |
| 7 | `bob-cli-ye` — restore same-note Task Split | S | A common command rolls back even a valid write. This one gives visible feedback and restores the input, so it comes after silent damage. |

## How I chose the cutoff

I queried the **bob-cli** store using `sase bead list` with explicit task statuses and unlimited results, checked `stats`, `ready`, active plans and phases, and used audited `sase bead read` on the finalists and competing issues. The host project is SASE. Its default list is a different backlog. Of 892 bob-cli tasks, 393 were closed, 15 snoozed, one open and **483 ready**. The ready pool contained 152 bugs, 212 features, 40 CI failures, 39 flakes, 39 memory tasks and one untyped task. All seven appeared in `sase bead ready` with no recorded dependencies, assignees or +1s. There were no claimed or in-progress task beads and no in-progress phase beads at the check. Recheck ownership before launch.

I weighted silent loss first, then how often the writer can run, the number of notes exposed, independent reproduction, and whether one regression suite can verify multiple fixes. `docs/tick.md:27` gives the tasks step a 15-minute cadence when enabled. That makes a rare input to reconcile worth protecting. I did not measure how often these cases occur in the live vault. Seven covers three related parts of task editing with five small and two medium tracker estimates. Budget extra review for phases 1 and 3 because the current documentation explicitly describes destructive behavior.

**Evidence boundary.** I inspected bob-cli `93eeda0d` and bob-plugins `6f216e07`. CLI experiments used the installed `bob 0.9.1+34.g36c7ed8`. Git showed zero diff from that build's revision to the inspected head in `task_status_hooks/`, `task_cancel/`, `project_cancel/`, `task_complete/retirement.rs`, `projects/sync_engine.rs` and `task_close_fields.rs` under `src/native/`. I used isolated temporary vaults, a fixed clock, offline mutations and plugin harnesses. I did not rebuild Rust, operate on the live vault, run full CI or test an interactive Obsidian session.

## Evidence and acceptance tests in phase order

Paths to Rust modules below are relative to `src/native/`. Plugin fragment numbers refer to `plugins/bob-navigation-hotkeys/src/` unless the cycler is named. Use the isolated fixture settings in the landing checklist.

### 1. Protect prose at both duplicate checks

In a vault with `- [x] #task Finished ^done` in `tasks.md`, run `bob task reconcile -f json` on this daily note.

```markdown
## Pomodoros

- [ ] Current (0900-0930)
  - ~~[[tasks#^done]]~~
- [ ] Later
  - wrote it up in [[tasks#^done]]
```

It exited 0. The JSON reported `removed_duplicate_lines` for line 6 and removed the empty Later entry. Adding `with [[tasks#^beta]]` lost that live link too. Replacing Current with `- [x] Early (0800-0830)` still lost the sentence, this time without an early duplicate report. Putting the prose in an untimed first entry and the struck link in a timed second entry left **only the section heading**.

- `src/native/task_status_hooks/sync.rs:742–765` deletes conflicts before structural planning. `structure.rs:100–153` assigns the first open owner and drops a whole later line on any overlap. The later destination set at `:195–216` can include an already deleted line. The guard at `:304–329` admits prose whenever no cancellation touched it. Capture completion also uses this latter planner in `task_complete/retirement.rs:182`.
- Recommend keeping a prose mention of an already represented completed task in its original entry and striking the completed token there. Preserve unrelated links and children. A prose mention should neither evict the dedicated copy nor count as a second planned task. Restrict destructive completed-copy deduplication to redundant dedicated links with no surviving content. Compute destination identities from surviving rows. Exercise both orders, no timed destination, closed fallback and a second run.
- Make that completed-link exception explicit in `docs/task-status-hooks.md:141–161`. The current whole-line rule is deliberate. Preserve the live-only ownership tests in `task_status_hooks/tests/structure.rs:75–165` and the pure-copy regression for closed `bob-cli-2l` in `tests/cli/task_status_hooks/structure.rs:334`. Avoid changing all duplicate policy in passing.

### 2. Recognize a surviving paragraph

Use `- [ ] Later` with a child `- [[tasks#^gone]]` indented two spaces and `a paragraph I wrote under it` indented four. Test both `- [-] #task Gone ^gone` and a link to `- [?] #task Future [scheduled:: 2026-07-20] ^future`. On July 16 both lost the paragraph and Later. The blocked case reported `local_schedule`. Prefixing the paragraph with `- ` retained it and changed the parent to plain text. A blank-only continuation was removed.

In `structure.rs:402–454,534–585,599–612` check for surviving nonblank content within the bullet's indentation and range. Exclude rows already deleted or moved away. Use the same decision for the edit and its reported action. Keep the clean parent label, child bytes and correct nesting. Cover nested canceled links, a moving completed child, blank seams, code examples, CRLF and EOF. Check capture's `keep_notes` caller in `capture/project_deps.rs:397` and the plugin's list-only test in `161-pomodoro-cleanup-agreement.js:33–70`. Update both canceled and blocked descriptions in `docs/task-status-hooks.md` and check PDL7–10 in `docs/task-dependencies.md`. Closed `bob-cli-v8` already covers child list items.

### 3. Keep notes on the immediate cancel paths

Use open Alpha, Beta and Gamma tasks with matching lowercase IDs. Set `relations.cancel_labels` to `[duplicate of]` and run `bob task relate -o -l "duplicate of" -t tasks:gamma tasks:alpha`. Under Later, a dedicated Alpha link lost its nested `- my authored note`. Substituting a nested Beta link also lost it. In a temporary Git vault, both `bob projects cancel Alpha -o` and a cancel label on `Alpha:prj` lost a note under a resident's link. The commands succeeded.

**Scope decision for the planner.** The `bob-cli-x9` review chose `direct_cancel_notes = no` for that epic. I recommend explicitly opting in here for direct, label and project cancellation. Leave deferral, merge and unrelated cleanup behavior intact. If that extension is declined, leave `bob-cli-xa` outstanding. Document the choice in `docs/projects.md:1407–1415,1469–1472`, `docs/task-status-hooks.md:231–240` and `docs/task-relations.md` CL4.

- `task_cancel/prune.rs:157–172` drops whole ranges. Pass a cancel-specific policy and display text by resolved path and ID from `task_cancel/mod.rs:179` and `project_cancel/cascade.rs:193`. Reuse `kept_notes_display_text`. Process nested targets from the bottom up. Test the same daily/source file, a multi-resident cascade, slot offsets for successors, row counts and reopen. Protect `task_merge/plan.rs:148`.
- In bob-plugins, target the cancel calls in navigation fragments `540`, `550` and `596-relation-cancel-compose.js`. My harness deleted the entire entry by default. Passing only `keepNotes: true` produced `^alpha`. Adding `displayText: "Alpha"` kept the right label, but **even both options still lost a paragraph**. Reuse phase 2. Check the actual gesture paths and preserve struck links on immediate cancel.
- Extend `tests/fixtures/task_cancel/vectors.json` and both runners to pass the policy and names. The first vector currently expects subtree deletion. Preserve a legacy control and update the hard-coded nine-case assertion in `task_cancel/tests.rs:285`. Follow the fixture README and copy the file byte-for-byte to `plugins/bob-navigation-hotkeys/scripts/fixtures/task_cancel/`. The copies currently match.

### 4. Keep the list marker intact

With the same relation command, `- [[tasks#^alpha]], [[tasks#^beta]]` became `-, [[tasks#^beta]]`. On that result reconcile did not promote Beta. The plugin produced `- , [[tasks#^beta]]`, which reconcile recognized and reported in `marked_next`. Preserve punctuation and the list prefix. Limit whitespace normalization to the body in `task_cancel/prune.rs:305`, following `structure.rs:622`. Add the exact shared vector, plus numbered markers, tabs, adjacent removals and a surviving child. Verify the next reconcile actually sees Beta.

### 5. Bound malformed fields before writing dates

The cycler dispatcher turned `- [ ] #task Unclosed [cancelled:: oops` into `- [x] #task Unclosed`. Adding `[priority:: 1] ^a` lost both `oops` and priority. Rust's cancel-label path also swallowed both on an open task with that suffix. Moving the strip earlier alone misses this second case. Bound each recognized field so it cannot consume another opening bracket, preserve malformed prose, and test repeat closes. Inspect cycler `src/022-task-close-fields-twin.js:34–42,123–136`, its navigation copy `016`, and Rust `task_close_fields.rs:281–343`. Replace the pinned destructive expectation in `task_close_fields/vectors.json`. Test the dispatcher with a trailing ID, another field and a normal cancel date.

### 6. Keep only the date matching the new state

The cycler changed Done to `[-]` while leaving both dates. Rust label cancellation retained a stale completion on an open line too. I recommend clearing the opposite well-formed bracket date on explicit re-close in both directions, preserving each writer's placement and spacing. Scope this to new writes. Test both placements, both directions, same-day witness, wrong-day and recurring cases, reopen and repeated writes. Update Rust `task_close_fields/tests.rs:63–69,105–106` and the plugin's “Both fields” vectors together. Preserve other metadata and logs. Retain the existing date-only behavior when no minute was witnessed.

### 7. Resolve the split against the final text

I exercised `applyTaskSplitSameNote` with the navigation harness, a passthrough settled write and a restore spy. Splitting “Ping Alice about the cutover window” under a task returned false and restored the source with LF, CRLF and no input final newline. The staged line ended in LF in all three runs. Resolving with the stripped text and parsed ID found line 3. Use `taskSplitStripEnding` from `256-task-split-plan.js:453–475` before both lookups in `653-plugin-task-split.js:833–841`. The current test at `scripts/test-navigation-task-split-gesture.cjs:436` exercises only the editor transaction. Add a full gesture test with reordered rows, correct cursor and one undo, plus a genuinely missing anchor that still rolls back. Confirm the gesture in a disposable Obsidian vault.

## What stays out

| Contender | Why defer |
| --- | --- |
| `bob-cli-zc` and `bob-cli-xp` | Highest CI follow-ups. Replay **both** recorded seeds for zc, the original `b HostRequired` and the +1's `d HostInvalid`. The latter concerns a departing anchor. Changing the test's touched-row check alone would leave that case unexplained. The release runner hang needs separate instrumentation. Neither was reproduced in this investigation. |
| `bob-cli-3w` and `bob-cli-s2` | 36 and 13 corroborations respectively. The ranker test already measures CPU time and the docs page has been trimmed repeatedly. These need a fresh baseline and separate work on test load and page structure. |
| `bob-cli-yh` and `bob-cli-ys` | I also saw a stale “1 open” count after the project label cascade. Grouping and clock propagation are separate from preserving notes. Keep them out of the prune change. |
| `bob-cli-y4`, `bob-cli-xz` and `bob-cli-y0` | A retryable stale read and refused undo operations deserve separate testing of write guards and exact restoration. Their reports describe visible failures. |

## Instructions for the planner and lander

Create the epic in **bob-cli**. Chain 1 → 2 → 3 → 4 → 5 → 6 → 7 with explicit predecessor dependencies. Each worker starts from the preceding result, adds a failing regression, fixes it and records the before and after evidence. Workers leave the original task beads to the lander. The first four phases are the coherent minimum if capacity changes.

Apply `decisions:consumption-keeps-notes-and-recorded-time`, `decisions:projects-block-from-prj-line`, `decisions:task-lanes-are-sticky`, `decisions:project-cancel-takes-its-work`, `decisions:task-lines-carry-birth-and-close-minutes` and `decisions:task-block-anatomy`. Retain closed recorded time and unrelated empty placeholders. Resolve task identity by path and block ID. Keep Bob's normal release process under `decisions:bob-cli-releases-ride-a-daily-train`.

1. Rebuild the integrated Rust binary. Reproduce the cases above with isolated HOME, state and configuration, `BOB_DIR`, `BOB_DAY_FILE` set to the fixture's `2026/20260716.md`, `BOB_NOW="2026-07-16 10:20:00"` and the Tasks settings from `tests/cli/support.rs:734`. Check preview leaves files untouched, apply matches the intended edits, reports agree with bytes, and a second reconcile is stable. Run the hooks, retirement, cancel, project, relation, merge and close-field regressions, then `just check` and `just docs-check`.
2. In bob-plugins follow `AGENTS.md` for `npm ci`, source fragments, rebuild, build check, tests, docs check and guarded sync. Compare shared fixtures. My unchanged baseline passed **146/146** across the nine scripts below despite the failures. Add the new cases before relying on a green result.

```bash
node --test scripts/test-navigation-{task-cancel-vectors,hotkeys-deferred-pomodoro,hotkeys-cancel-task,hotkeys-project-cancel,relation-cancel-writer,task-split-gesture,task-split-vectors}.cjs \
  scripts/test-task-close-fields-twin.cjs scripts/test-task-status-cycler-reference-lifecycle.cjs
```

3. The lander checks both repositories' integrated revisions, deployment and outstanding failures. For each verified task use `sase bead close <full-id> --note "<revisions, original reproduction, passing regression and observed result>"` and confirm its resolution. Leave failed, untested or declined cases outstanding with precise evidence. Close the epic last after its phases are settled. No tasks were modified for this research.
