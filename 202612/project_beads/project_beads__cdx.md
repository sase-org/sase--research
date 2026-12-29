# Project beads

**Yes. Give a migration a named task group and a final review.** Only the tasks enter the work queue. When the last task closes, ask whether the migration actually succeeded.

![Example migration. Checkout, search and billing have all moved. A week of request logs reveals one daily call to API v1 from a forgotten export. The reviewer adds a fourth task.](migration_review__cdx.png)

## Why a linked task feels incomplete

A bug can explain a migration without belonging to it. A [related link][link] can't tell you which bugs to count. Dependencies say who waits. The extra task itself can get launched.

Bob **does** use a task. Its [project note][bob] defines membership by where tasks live. A special `^prj` task defines success. Once no visible tasks or subprojects remain open, Bob normally brings that question back for review. I could verify the behavior, though Bryan's original reason is unknown.

Use an [epic][epic] for one coordinated launch and delivery. Use a group when components ship independently, even if you know them all today.

## What I would build first

Call it a **task group**. SASE already uses “project” for the workspace and repo context. Save a name, review question and list of published task IDs outside the bead event streams. Link a [goal][goal] if it already defines success.

Show groups on each task. Let Rust count tasks once, excluding runs. Blocked and snoozed work is unfinished. Show canceled and superseded tasks separately. The cost is syncing the list and flagging missing IDs.

## Where I disagree with Claude

[Claude](project_beads__cld.md) proposes a task subtype plus a field. **Creating a task and regrouping it later gave different results.** I tested disposable two-task stores with `sase-core-rs 0.47.4`.

| Change tested | Result |
| --- | --- |
| New `project` issue type, task with a parent, or new `member-of` link | Each broke the full store read |
| New top-level `campaign_id` at creation | Reader ignored it |
| [Update][update] only that field later | Full read failed with `issue_updated event has no fields` |
| New task subtype called `project` | One valid `+1` moved the draft to `ready` |

The existing `task_type_fields` map worked only on typed tasks. Edits can [force agents to reread][reread]. Upgrade readers before writing new event formats.

- The [bead preview][tui] displays dependencies in both directions.
- [Search][search] matched `bead:demo-a` in prose and in `bead:demo-ab`. A search result is an unreliable membership list.
- [Canceling a Bob project][cancel] can [stop agents][stop] on dispatched tasks once the bridge confirms cancellation. Reopening the project won't revive them.

## Decisions for Bryan

| Question | My default |
| --- | --- |
| Just find tasks, or review an outcome? | For search alone, try a shared title prefix first. |
| Can one task serve two migrations? | Yes. A shared fix counts once in each. |
| Must the first migration cross SASE projects? | Start in one store. Include the project with each ID if you need more. |
| Who can end a group, and what happens to members? | A person archives it. Tasks and agents keep going. |

[link]: https://github.com/sase-org/sase-core/blob/c24b2d22a2b054374178f57eaa55f63faf1b6079/crates/sase_core/src/artifact_link/relation.rs#L93-L102
[bob]: https://github.com/bobs-org/bob-cli/blob/1ff3e23bc153a41001c4547fa7961dc2c247b1e4/docs/projects.md#L249-L328
[epic]: https://github.com/sase-org/sase/blob/14c543784c983e6ab5607f9af4e8a2f531331fff/docs/reference/work-units/bead-work.md#L10-L20
[goal]: https://github.com/sase-org/sase/blob/14c543784c983e6ab5607f9af4e8a2f531331fff/docs/reference/work-units/goals.md#L8-L21
[update]: https://github.com/sase-org/sase-core/blob/c24b2d22a2b054374178f57eaa55f63faf1b6079/crates/sase_core/src/bead/events/wire.rs#L626-L650
[reread]: https://github.com/sase-org/sase-core/blob/c24b2d22a2b054374178f57eaa55f63faf1b6079/crates/sase_core/src/bead/changes/unread.rs#L191-L211
[search]: https://github.com/sase-org/sase-core/blob/c24b2d22a2b054374178f57eaa55f63faf1b6079/crates/sase_core/src/bead/search.rs#L303-L328
[tui]: https://github.com/sase-org/sase/blob/14c543784c983e6ab5607f9af4e8a2f531331fff/src/sase/ace/tui/modals/_bead_preview_related.py#L59-L72
[cancel]: https://github.com/bobs-org/bob-cli/blob/1ff3e23bc153a41001c4547fa7961dc2c247b1e4/docs/projects.md#L1484-L1501
[stop]: https://github.com/bobs-org/sase-bob/blob/957d0c5218ea0c677f8d5e24a754de962ed4cae6/docs/dispatch.md#L603-L655
