# Project Beads: Build Named Task Groups Outside Bead Streams

**Yes—explicit task grouping with a human review when open work runs out is worth building, but do not build it as a new bead type or a task subtype inside `beads/events/`.** Build it as a small, Rust-owned **task group** domain beside `beads/` and `goals/` in the beads sidecar (`groups/`), following [`decisions:goal-ledger`][goal-docs] and `decisions:rust-core-required`. Each group holds a name, a review question (or an optional link to a `goal:<id>`), and an exact set of **already-published** task IDs. It never enters the work queue, never breaks `sase-core-rs 0.47.4` readers, never forces running agents to reread their beads when you reorganize groups, and archives cleanly without canceling member tasks or stopping live agents.

Before writing code, settle four choices with Bryan: **(1)** whether task groups should be lightweight records that optionally link to a **Goal** (recommended) or whether **Goals** themselves should hold the task list, **(2)** whether one task can belong to multiple groups (recommended: yes), **(3)** whether v1 needs to span registered SASE projects, and **(4)** whether you want the end-of-work review loop or only easier filtering.

---

## Why an ordinary task + links feels wrong—and what Obsidian actually does

Grouping component tasks by creating one extra task bead and attaching `related` links breaks down for four structural reasons:

1. **Links express context, not membership.** SASE's artifact-link registry is a closed set of nine relations ([`relation.rs`][rel-reg]); the only generic one is undirected `related`. A background bug can explain a migration without belonging to it, so links cannot produce an exact progress count. In the live `sase` store today (9,762 beads; 1,893 tasks), task-to-task links are almost all `related` (1,430 `related`, 1 `derives-from`), and walking undirected links merges **255 tasks** (37 unclosed, max degree 36) into one connected component—illustrative of why undirected links blur group boundaries.
2. **Dependencies mean "wait for", not "belongs to".** Putting a container task at the end of a `depends_on` fan-in hides it while components are open, and both the CLI and the TUI preview card display both directions (`Blocked by` and `Blocks`, [`_bead_preview_related.py`][tui-rel]). Even so, dependencies mix execution order with membership, cannot cross bead stores ([`reduction.rs`][dep-store]), and once the last component closes, the unblocked container becomes launchable work instead of a human review checkpoint.
3. **A container task gets mistaken for launchable work.** Any ordinary task bead enters `+1` corroboration, `TaskTriage`, and `sase bead work`. SASE already hit this pattern with `sase-ct` (*Flaky ACE TUI tests under full parallel just test run*), which accumulated **62 `+1`s** and **8 close/reopen cycles** (six triggered by `+1`s) before an epic retired it with `RETIRED UMBRELLA - DO NOT +1 THIS BEAD`. Although `sase-ct` collected `+1`s rather than linked subtasks, the structural lesson stands: a container must stay outside the work queue.
4. **Substring search cannot substitute for membership.** `sase bead search` runs a case-insensitive literal substring match across title, description, notes, refs, and links ([`search.rs`][search-rs]). In a synthetic probe on `sase-core-rs 0.47.4`, searching `"bead:demo-a"` matched both prose (`See bead:demo-a as background`) and a prefix-colliding ref (`bead:demo-ab`).

### How Obsidian (`bob-cli`) splits the two jobs

Obsidian **does** give each project a task—`^prj`—but never treats it as an ordinary queued task ([`docs/projects.md`][bob-prj], [`sync.rs`][bob-sync]):

- **Membership is structural, not a link.** A `type: "[[project]]"` note owns every open `#task` residing inside it (and child projects nested via scalar `parent:`).
- **`^prj` is a hidden review trigger.** `bob projects sync` evaluates `should_surface_project(effective_unhidden, has_open_subprojects)` ([`sync.rs`][bob-sync]). While any unhidden open task or open sub-project remains (or while a future project schedule holds it), sync keeps `#hide` on `^prj` so it stays out of the dashboard and the `PROJECTS` review tier.
- **Work empties → human review fires.** The moment open work reaches zero, `#hide` is removed and `^prj` surfaces to ask whether the project's completion criteria are met or more tasks are needed.

*(Scope note: these mechanics are verified from `bob-cli`'s docs, Rust source, and decision records. Bryan's original personal design motive when first adopting this pattern is not documented in accessible sources and is not assumed here.)*

![Separating group membership from the work queue: comparing Obsidian's project note and hidden ^prj task, SASE's broken task-plus-links and in-stream bead hacks, and the recommended Rust-owned task group store outside beads/events/.](task_group_model.png)

*Figure 1. Obsidian separates membership (note residence) from completion review (hidden `^prj`). Storing task groups outside `beads/events/` gives SASE the same separation without breaking bead readers or live agents.*

---

## Where a task group fits among SASE's existing work units

Even when every component of a large migration is known upfront, an **epic** is not always the right fit. `sase bead work` treats an epic as **one coordinated launch and delivery**: it preassigns all open phases to `in_progress`, schedules them through Kahn waves, and lands them together through `<epic>.land` ([`bead-work.md`][bead-work]). When a migration's components ship independently—one PR or service per week, interleaved with other work, or with individual components spawning their own epics—a **task group** tracks progress across those independent tasks and asks for one human check when the last one closes.

![Decision flowchart choosing between Dependency, Epic, Task Group (optionally linked to a Goal), and Artifact Link (related).](grouping_choice.png)

*Figure 2. Use an epic for coordinated launch-and-land delivery; use a task group whenever independent tasks need exact membership, progress counts, and a final human review—whether components are known upfront or discovered over time.*

---

## Blockers you may not know about

None of these kills the idea, but each rules out an intuitive implementation path.

### 1. In-stream bead schema changes break `sase-core-rs 0.47.4` or disrupt live agents

Testing disposable two-task stores against the installed `sase-core-rs 0.47.4` (and verifying each rule in `sase-core`) rules out storing containers or membership inside `beads/events/**`:

| Tested change inside `beads/events/**` | Result on `sase-core-rs 0.47.4` | Governing source |
| --- | --- | --- |
| New `issue_type: "project"` | **Full store read fails:** `unknown variant 'project', expected one of 'plan', 'phase', 'task'` | [`bead/wire.rs`][wire-enum] |
| Setting `parent_id` on a `task` bead | **Full store read fails:** `Task issues cannot have a parent_id` | [`bead/wire.rs`][wire-parent], `decisions:run-links-to-its-bead` |
| New artifact link relation `member-of` | **Full store read fails:** `unknown relation 'member-of'` | [`relation.rs`][rel-lookup], [`events/wire.rs`][ev-link] |
| New top-level `campaign_id` on `issue_created` | Silently ignored by reader (field dropped) | Serde default on `IssueWireRaw` |
| Later `issue_updated` carrying **only** `campaign_id` | **Full store read fails:** `issue_updated event has no fields` | [`events/wire.rs`][ev-update] |
| Storing group ID in `task_type_fields` | Works on typed tasks, **fails on untyped tasks** (`task_type_fields requires task_type`; 374 total / 8 unclosed tasks in `sase` are untyped) and **forces live agents to reread** their bead before finishing (`FieldsEdited`) | [`bead/wire.rs`][wire-ttf], [`unread.rs`][unread-rs], `decisions:live-bead-not-snapshot` |
| New `task_type` slug (e.g. `project`/`campaign`) | Still treated as ordinary work by older cores: one valid `+1` promotes an `open` draft container straight to `ready` | [`reduction.rs`][plus-one] (exempts `standing` and `run` only) |

*(Caveat: these probes tested temporary synthetic stores on `sase-core-rs 0.47.4`; neither earlier researchers nor I tested every deployed historical reader version or a production migration. Keeping groups outside `beads/events/**` sidesteps that rollout risk entirely because existing bead readers ignore sibling directories.)*

### 2. Unpublished bead IDs can renumber on publish conflict

When two machines mint the same local bead ID, `merge_bead_event_streams_with_relocation` renumbers the losing local creation on push ([`merge.rs`][merge-reloc]). A separate group store must therefore record **already-published task IDs** (refusing unpublished local IDs or updating after publication) and flag removed or unresolved IDs cleanly in UI and `doctor`.

### 3. "Project" is already taken in SASE

SASE already uses **project** everywhere for a registered repository and workspace context (`sase project`, `--project`, `+project`, `decisions:project-labels-never-keys`). Calling this a **task group** avoids that collision immediately and needs no metaphor to explain.

### 4. Goals already own human outcomes and settlement

Under `decisions:goal-ledger` and `decisions:goals-host-binds`, a **goal** (`⌖7k2mq`, [`docs/reference/work-units/goals.md`][goal-docs]) is already a Rust-owned, non-bead record in `goals/` (inside the beads sidecar, written through the hidden clone) that captures a human-defined outcome, completion criteria, `review` status, and human-only settlement. `sase goal list --status all` currently shows **zero goals** in `sase`, so aligning task groups with goals is cheap right now—before either accumulates history.

### 5. Bead stores are per-project, and canceling beads stops live agents

Each registered SASE project has its own beads sidecar (`sase--beads`, `bob-cli--beads`, etc.), and bead dependencies cannot cross stores ([`reduction.rs`][dep-store]). Separately, canceling a bead as a human or bridge stops every agent launched for it or below it (`decisions:canceled-bead-stops-agents`)—so group closure must never silently cascade cancellations.

---

## Recommended v1: a minimal Rust-owned task group

Build the smallest version that delivers the two things links cannot—**exact membership** and **end-of-work review**:

- **Storage & ownership (`decisions:rust-core-required`, `decisions:goal-ledger`):** Store task groups in `sase-core` as immutable events (plus live markers, mirroring `goals/`) under a sibling directory such as `groups/` in the beads sidecar, written through the host's hidden clone. `beads/events/**` stays untouched.
- **Fields:** `id`, `name`, `review_question` (or optional `goal_ref: goal:<id>`), `status` (`active` | `review` | `archived`), and `members` (an explicit set of already-published task IDs; overlapping groups allowed).
- **Counting rules in Rust:** Count each member task once; exclude `works_on` run beads (`decisions:run-links-to-its-bead`); treat `open`, `ready`, `claimed`, `in_progress`, `snoozed`, and dependency-blocked tasks as unfinished; display `done` separately from `canceled` / `superseded` so the reviewer sees what shipped versus what was dropped; flag unresolved or removed IDs.
- **Lifecycle:** Groups never enter `sase bead ready`, `TaskTriage`, or `sase bead work`. While unfinished count > 0, the group stays quiet and shows progress (and each member task's card/CLI shows its groups). When unfinished count hits 0, the group transitions to `review` and prompts the human once: close/archive, or add follow-up tasks (which returns it to `active`).
- **Closure semantics:** Archiving or closing a group is human-only and **archive-only**—member tasks and live agents continue undisturbed.
- **Leave out of v1:** Nested groups, group-level schedules/blocking propagation, shared agent instructions, "launch all tasks" buttons, and Obsidian two-way sync.

---

## Settling the prior reports and verified corrections

Both [Claude's report](project_beads__cld.md) and [Codex's report](project_beads__cdx.md) endorsed explicit membership and a human review when work empties, but disagreed on design and several codebase facts. Checking the sources settles each split:

| Disagreement | Settled choice | Why |
| --- | --- | --- |
| **Storage:** Task subtype + `campaign_id` field (Claude) vs. separate `groups/` domain outside `beads/events/` (Codex) | **Separate `groups/` domain (Codex)** | Claude tested creation only. Updating `campaign_id` alone breaks `0.47.4` reads; `task_type_fields` fails untyped tasks and triggers agent rereads; a new `task_type` still promotes on `+1`. Separate storage matches `decisions:goal-ledger`. |
| **Cardinality:** One group per task (Claude) vs. overlapping groups (Codex) | **Overlapping groups (Codex)** | Unlike an Obsidian file, a SASE task routinely satisfies two migrations or properties at once; a set of IDs on the group supports overlap cleanly at zero extra cost. |
| **Cancellation:** Ask to cancel open tasks (Claude) vs. archive-only (Codex) | **Archive-only default (Codex)** | Overlapping tasks cannot safely cancel across groups, SASE close never cascades by default, and human cancels stop running agents (`decisions:canceled-bead-stops-agents`). |
| **Fixed migrations:** Always an epic (Claude) vs. task group when parts ship separately (Codex) | **Task group when parts ship separately (Codex)** | Epics couple all phases into one launch-and-land graph ([`bead-work.md`][bead-work]); independent component rollouts need a group even when all parts are known upfront. |

**Five factual corrections verified against source and live store:**

1. **Bob project cancellation *does* stop SASE agents:** Claude stated no agents are at stake when canceling an Obsidian project. In fact, `bob projects cancel` cascades `[-]` to open residents ([`docs/projects.md`][bob-cancel], `decisions:project-cancel-takes-its-work`), and after a 60-second vault-sync confirmation window ([`cancel.py`][bob-cancel-py], [`docs/dispatch.md`][bob-dispatch]), `sase-bob` closes each dispatched task's bead as `canceled`, which stops its agents under `decisions:canceled-bead-stops-agents`. Reopening the project restores the vault tasks, not the stopped runs.
2. **TUI bead preview shows both dependency directions:** Claude's table listed dependencies as showing the group *"Only in the command line."* [`_bead_preview_related.py`][tui-rel] renders both `Blocked by` and `Blocks` on the TUI preview card.
3. **`sase bead search "bead:<id>"` is not a reliable zero-code trial:** [`search.rs`][search-rs] matches substrings across prose and refs (`bead:demo-a` matches description mentions and `bead:demo-ab`). A distinctive title prefix (e.g. `[api-v2]`) is a safer no-code test if you only need filtering.
4. **The 255 linked tasks are a connected component, not a linear chain:** Walking undirected task-to-task links in the live `sase` store yields a 255-task connected component (84 nodes with degree > 2, max degree 36), which shows link entanglement rather than a chain or membership.
5. **Exact unclosed task counts (and what they do not prove):** Of the **680 unclosed tasks** in `sase` on Dec 28, 2026, only **14** are literally `status=open` (drafts); **649** are `ready`, **12** `in_progress`, and **5** `snoozed` (14 have `task_type=bob`; 17 unclosed start with `sase-bob:`). Raw backlog counts do not prove how many tasks have Obsidian homes or prove demand on their own (`decisions:corpus-before-mechanism`).

---

## Decisions needed from Bryan

| # | Open question | Recommended default |
| --- | --- | --- |
| 1 | **Task group vs. Goal:** Should a task group be its own lightweight record with an optional `goal:<id>` link, or should **Goals** themselves gain a member task list and enter `review` when tasks empty? | **Lightweight task group + optional `goal:<id>` link.** Keeps ad-hoc migration/property groups cheap while keeping formal outcome criteria in one place (Goals). |
| 2 | **Single-home vs. overlapping membership:** Should a task belong to at most one group, or multiple? | **Allow overlap.** A shared prerequisite counts once in each group without forcing an artificial single owner. |
| 3 | **Single-store vs. cross-project v1:** Does your first real migration span multiple registered SASE projects (e.g. `sase` + `bob-cli`), or live inside one store? | **Start in one store** (`groups/` in the project's beads sidecar), using a member record shape that can carry `<project>:<id>` if cross-repo migrations are your immediate first case. |
| 4 | **Scope check (`decisions:corpus-before-mechanism`):** Do you actually want the 0-open human review loop, or mostly a way to filter related tasks? | If **filtering only**, try a shared title prefix first. If you want **progress + the end-of-work review loop**, build the minimal Rust-owned task group above. |
| 5 | **Group end semantics:** Confirm archive-only (leaving tasks and live agents untouched), or do you want an explicit opt-in bulk-cancel confirmation later? | **Archive-only in v1.** Never cascade cancellation automatically. |

[wire-enum]: https://github.com/sase-org/sase-core/blob/c24b2d22a2b054374178f57eaa55f63faf1b6079/crates/sase_core/src/bead/wire.rs#L24-L31
[wire-parent]: https://github.com/sase-org/sase-core/blob/c24b2d22a2b054374178f57eaa55f63faf1b6079/crates/sase_core/src/bead/wire.rs#L1612-L1616
[wire-ttf]: https://github.com/sase-org/sase-core/blob/c24b2d22a2b054374178f57eaa55f63faf1b6079/crates/sase_core/src/bead/wire.rs#L1166-L1170
[ev-link]: https://github.com/sase-org/sase-core/blob/c24b2d22a2b054374178f57eaa55f63faf1b6079/crates/sase_core/src/bead/events/wire.rs#L540-L554
[ev-update]: https://github.com/sase-org/sase-core/blob/c24b2d22a2b054374178f57eaa55f63faf1b6079/crates/sase_core/src/bead/events/wire.rs#L626-L651
[dep-store]: https://github.com/sase-org/sase-core/blob/c24b2d22a2b054374178f57eaa55f63faf1b6079/crates/sase_core/src/bead/events/reduction.rs#L488-L495
[plus-one]: https://github.com/sase-org/sase-core/blob/c24b2d22a2b054374178f57eaa55f63faf1b6079/crates/sase_core/src/bead/events/reduction.rs#L772-L783
[merge-reloc]: https://github.com/sase-org/sase-core/blob/c24b2d22a2b054374178f57eaa55f63faf1b6079/crates/sase_core/src/bead/events/merge.rs#L19-L31
[unread-rs]: https://github.com/sase-org/sase-core/blob/c24b2d22a2b054374178f57eaa55f63faf1b6079/crates/sase_core/src/bead/changes/unread.rs#L191-L212
[search-rs]: https://github.com/sase-org/sase-core/blob/c24b2d22a2b054374178f57eaa55f63faf1b6079/crates/sase_core/src/bead/search.rs#L303-L355
[rel-reg]: https://github.com/sase-org/sase-core/blob/c24b2d22a2b054374178f57eaa55f63faf1b6079/crates/sase_core/src/artifact_link/relation.rs#L92-L105
[rel-lookup]: https://github.com/sase-org/sase-core/blob/c24b2d22a2b054374178f57eaa55f63faf1b6079/crates/sase_core/src/artifact_link/relation.rs#L191-L214
[tui-rel]: https://github.com/sase-org/sase/blob/14c543784c983e6ab5607f9af4e8a2f531331fff/src/sase/ace/tui/modals/_bead_preview_related.py#L59-L73
[bead-work]: https://github.com/sase-org/sase/blob/14c543784c983e6ab5607f9af4e8a2f531331fff/docs/reference/work-units/bead-work.md#L10-L20
[goal-docs]: https://github.com/sase-org/sase/blob/14c543784c983e6ab5607f9af4e8a2f531331fff/docs/reference/work-units/goals.md#L8-L32
[bob-prj]: https://github.com/bobs-org/bob-cli/blob/1ff3e23bc153a41001c4547fa7961dc2c247b1e4/docs/projects.md#L249-L328
[bob-cancel]: https://github.com/bobs-org/bob-cli/blob/1ff3e23bc153a41001c4547fa7961dc2c247b1e4/docs/projects.md#L1483-L1506
[bob-sync]: https://github.com/bobs-org/bob-cli/blob/1ff3e23bc153a41001c4547fa7961dc2c247b1e4/src/native/projects/sync.rs#L223-L236
[bob-dispatch]: https://github.com/bobs-org/sase-bob/blob/957d0c5218ea0c677f8d5e24a754de962ed4cae6/docs/dispatch.md#L603-L655
[bob-cancel-py]: https://github.com/bobs-org/sase-bob/blob/957d0c5218ea0c677f8d5e24a754de962ed4cae6/src/bob_sase/cancel.py#L70-L85
