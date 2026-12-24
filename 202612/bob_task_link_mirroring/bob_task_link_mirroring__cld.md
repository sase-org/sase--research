# Mirroring a Bob task's links onto its bead

> **Question:** What is the best way to carry the task links on a Bob task onto its
> `bob` bead, as bead links or attached snapshots? Is the plan a good idea at all?
>
> **Bead:** `sase-24k` · **Researcher:** `research.sase-24k.cld` (claude/opus), 2026-12-24
>
> **Read at:** sase `fca90e5a91`, sase-core `1f8ebdab`, sase-bob `f4851c6`, bob-cli
> `f4ceee3f8`. Vault facts come from read-only `bob` commands and the vault's git history.

## Short answer

**Build it, but change three things.**

1. **Fix what exists first.** sase-bob already tries to write these bead links. A one-line
   bug means it has never written one.
2. **Keep mirroring after dispatch.** Of the 24 links I could date, 17 were added to the
   task after its agent was dispatched. A mirror that runs only at draft time misses them.
3. **Attach a file only when there is more to read than a title.** 13 of the 18 linked
   tasks without a bead are a bare title. One line in the bead holds all of it.

For relation labels, keep SASE's relation list closed. Add an optional **label** to a link
for Bob's own words, such as "extended by" and its sentence. This is worth doing, but the
rest works without it, so it goes last.

## What the request means

Requirement 1 says SASE should "support bob (bead:bob-cli-15m)". In the vault that is a
link to `bob.md#^relation-label-descs`, titled "Start requiring that all task relation
labels have a description!". So the requirement is about Bob's relation labels and their
new one-sentence descriptions.

That sentence is also the best example of the problem. Bob sent the linked task's title
and its bead ID. The mirror dropped the title and printed the note's name, "bob". The bead
got no link either: `links` on `sase-24k` is empty.

## What happens today

| Step | Today | Problem |
| --- | --- | --- |
| Bob reports a relation | `kind`, `origin`, and targets | **The label is never sent**, nor its sentence |
| Bob resolves the target | Live notes only | A task archived under `done/` comes back as `missing` |
| sase-bob names the target | Alias, else the note's name | The title is available but deliberately kept off beads |
| sase-bob finds the target's bead | This machine's dispatch ledger only | A bead drafted on another machine is not found |
| sase-bob writes the bead link | `related`, with the reason `Bob <kind>` | **Never succeeds** (below) |
| Links inside a requirement or note | Text only | No bead link is attempted |
| Target has no bead | Line dropped from `Related:` | No snapshot, and no sign that anything is missing |

**The bug.** `_draft_links` passes `bead:<id>` as the target. `_ensure_related_link` hands
that to `project.show`, which accepts only a bare ID. The lookup fails, and the code treats
the failure as "that bead is in another project" and skips it. The contract test passes a
bare ID, so it stays green.

I ran both shapes against a scratch store. `bead:<id>` wrote nothing; the bare ID wrote the
link. None of the 38 `bob` beads in the sase store has a link written by the bridge. The
code dates from 2026-12-20.

Even with that fixed, links to other projects would still be skipped. sase-core itself
accepts them: an ID it cannot resolve is stored as written.

## What real tasks look like

There are 115 agent notes, and Bob could still read the task behind 73 of them. Of the
other 42, 29 are archived tasks, which Bob cannot read this way, and 13 point at one old
test anchor.

| Measure | Result |
| --- | --- |
| Tasks with at least one task link | 20 of 73 |
| Task links with no alias, so shown as a bare note name | 26 of 26 |
| Links whose target has a bead | 6 of 26 |
| Most linked tasks without a bead on one task | 2 |
| Size of the 18 linked tasks without a bead | 66 to 412 characters, no media |
| Of those 18, title only | 13 |
| Relation targets reported `missing` | 9 of 31; all are archived tasks that exist |

**When the links appeared**, compared with the task's agent link in vault history:

| Link type | Before dispatch | After dispatch |
| --- | --- | --- |
| Depends on | 2 | 0 |
| Inside a requirement or note | 2 | 0 |
| Blocks | 3 | 3 |
| Linked from | 0 | 14 |

The late ones arrived 0.7 to 22 hours after dispatch. Nearly all the linked-from entries
are labelled "implemented by" or "extended by": Bryan closing an older idea by pointing it
at the dispatched task.

So there are two audiences:

- **The worker** needs the few links that exist at draft time.
- **Later agents and audits** need the links that arrive afterwards.

This is a small sample from one vault over about two weeks. The direction is clear, but the
exact shares will move.

## Critique

**The goal is right.** A worker that reads "support bob (bead:bob-cli-15m)" has to guess
what "bob" means. The cost is also low, because a task has at most a couple of links.

**The plan as written has four weak spots.**

- **It describes a moment, not a lifetime.** See the timing table.
- **A file for every linked task is too much.** Each file needs an upload, a remote check,
  and another command by the worker, usually to deliver one sentence.
- **It does not mention privacy.** The bead store can be public. Today's contract says a
  linked task's title never reaches the bead. This feature reverses that, so it needs a
  rule of its own.
- **It can block dispatch.** Today any attachment problem holds the whole draft. A problem
  with a *linked* task should never stop the task itself.

## Changes to the requirements

| # | You asked for | I recommend | Why |
| --- | --- | --- | --- |
| 1 | A snapshot file for every linked task without a bead | A line for every linked task, plus a file when it has rows or media | 13 of 18 are title only |
| 2 | (not stated) | Keep adding links until 7 days after the run ends | 17 of 24 came after dispatch |
| 3 | "Appropriate" SASE relation labels | Use a SASE relation when the names match; otherwise `related` plus Bob's label | Keeps SASE's list closed |
| 4 | (not stated) | Include links written inside requirements and notes | Requirement 1 is one |
| 5 | (not stated) | Hide a linked task that is more private than the bead | Prevents a leak into a public store |
| 6 | (not stated) | A linked task never holds or fails a dispatch | It is context, not scope |
| 7 | (not stated) | Follow links one step only | A snapshot lists its own links by title |

**Out of scope:** links to ordinary notes. 5 of the 73 tasks have one, and the bead shows
only the note's name. That deserves its own task.

## Recommended design

### 1. A "Linked Tasks" section on the bead

This replaces the `Related:` block. It is a fourth section field on the `bob` task type,
next to Bob Task, Feedback, and Instructions, so every bead surface already knows how to
show it.

```text
LINKED TASKS
  Context only. These are other tasks, not part of this one.

  this task — mentions → “Start requiring that all task relation labels have a description!”
    in progress · bead:bob-cli-15m

  “Show label sentences on hover” — implemented by → this task
    The other task does everything it asked for.
    done

  “Group links by label” — extended by → this task
    Its own work is done; the other task takes it further.
    ready · snapshot: linked-group-links.md

  1 more linked task is private and is not shown.
```

- **It reads the way Bob does.** The task holding the link is on the left, so "it" in the
  label's sentence always means the task on the left. No wording has to be inverted.
- **Titles replace note names**, here and in the task text. An alias still wins.
- **Nothing disappears silently.** Hidden, unreadable, and over-limit tasks are counted.
- **It stays out of the mirror digest**, as Instructions does. Editing a linked task never
  makes this one look changed.

### 2. Bead links

Match a target to its bead by the agent link on its task line, then by the local ledger.
Both are needed: the line works across machines, and the ledger covers two tasks drafted in
the same tick. All 99 agent notes created by dispatch are named after their bead. The 16
others have no bead, so check the note's `bead` field instead of assuming.

Choose the relation by name, with no mapping table:

> Write the label with hyphens. If that is the name or inverse of `implements`,
> `supersedes`, or `related`, use that relation in the matching direction. Otherwise use
> `related` and keep the label.

| Bob says | SASE stores |
| --- | --- |
| A — implemented by → B | `B implements A` |
| A — superseded by → B | `B supersedes A` |
| A — extended by → B | `A related B`, label "extended by" |
| A — depends on → B, or A blocks B | `related`, with that label |
| A mentions B in its text | `related`, label "mentions" |

"Implemented by" and "superseded by" cover 397 of the 520 labelled links in Bob's label
list (76%).

Two relations must stay off limits:

- **`derives-from`** records redo history on `bob` beads. The bridge refuses a bead whose
  outgoing `derives-from` link points anywhere else, so using it here would break redos.
- **`blocks` and `depends-on`** are reserved for `sase bead dep`. Bob already decides when a
  task is blocked, and a second scheduler could disagree with it.

### 3. Snapshots

- **When:** the linked task has no bead, and has rows or media.
- **What:** one Markdown file per task, named for its block ID, such as
  `linked-group-links.md`. It holds the title, where the task lives, its lane, how it
  relates, and its requirements and notes. The existing bead renderer produces the body.
- **Header:** "Context only. This is a copy of another task and may be out of date."
- **No timestamp inside.** A retry after a crash must produce the same bytes. The bead note
  already records the time.
- **Media in a linked task** is named, not copied.
- **Limits:** 8 files of 32 KB each and 20 lines per bead. The most I saw was 2 files.

Attach the files in a **second note**, separate from the task's own attachments.
`draft_manifest_matches` must then compare only the first note. Today a bead whose task has
no attachments fails that check as soon as any attachment appears.

### 4. Links that arrive later

Add an hourly step to harvest. It re-reads each tracked task, from launch until 7 days after
its run ends, and adds what is missing. It never removes or rewrites anything. Reading is
cheap: all 115 took 1.5 seconds with six at a time.

| Found | While an agent is running | After the run ends |
| --- | --- | --- |
| Target has a bead | Add the link | Add the link |
| Target has no bead | Wait | Add one "Linked since dispatch" note, with any files |

The split matters. SASE makes a running agent read every new note before it can finish
(`decisions:live-bead-not-snapshot`), but bead links are explicitly exempt. So links can
land quietly, while a note would cost the agent an extra turn.

### 5. Privacy

For each linked task, the first matching row decides:

| Linked task | Private bead | Public bead |
| --- | --- | --- |
| Links a saved email | Hidden and counted | Hidden and counted |
| Is under a note in `private_sources` | Shown | Hidden and counted |
| Has a bead in a private or unknown store | Shown | Hidden and counted |
| Would route to a private or unknown project | Shown | Hidden and counted |
| Anything else | Shown | Shown |

"Private" means every store the run writes to is private, as in today's exposure check.

This is looser than today in one place: private tasks can now see each other's links inside
a private project. It is stricter in another: today a public bead can print the ID of a bead
in a private store, unless its note is listed in `private_sources`.

### 6. Labels in SASE

Add one optional object to a link:

```json
{
  "relation": "related",
  "label": {
    "text": "extended by",
    "inverse": "extends",
    "description": "Its own work is done; the other task takes it further.",
    "from_ref": "bead:sase-abc"
  }
}
```

- **The relation is what SASE acts on. The label is what the person said.**
- **`from_ref` fixes the direction.** `related` has no direction, and core may store the
  link on either bead, so "source" and "target" cannot be trusted here.
- **Display:** show the label in place of `related`, and `inverse` from the other side. With
  no inverse, show the original label with a reversed arrow. This applies to
  `sase bead read`, bead pages, and the TUI's link rail.
- **Old versions keep working.** They ignore an unknown field, whereas a new relation name
  would make them reject the bead's history. An old version that rewrites a bead's history
  would drop the label, so upgrade every machine first.
- **No CLI flag for agents yet.** Only Bob has a vocabulary to store. The reasoning behind
  `decisions:corpus-before-mechanism` applies.

Until this ships, put the label and sentence in the link's existing `description`, which
allows 240 characters.

## Alternatives considered

| Option | Why not |
| --- | --- |
| Build it exactly as written | Misses most links and uploads files for single sentences |
| Put each linked task's full text in the bead | Its checkboxes sit beside the real requirements, which invites the agent to do them |
| A command that reads linked tasks live | Nothing is kept for audits, and it fails without the vault |
| Create a bead for every linked task | Fills the store with beads nobody asked to run |
| Let SASE accept any relation name | Older versions reject the store, and agents lose a clear list |
| Fix the bug and stop | Good value alone, but leaves titles, labels, late links, and snapshots unsolved |

## Order of work

| # | Repo | Work | Size |
| --- | --- | --- | --- |
| 1 | sase-bob | Fix the ID bug, allow links to other projects, show titles, apply the privacy table | medium |
| 2 | bob-cli | Send each relation's label, inverse, and sentence; resolve archived tasks | medium |
| 3 | sase-bob | Linked Tasks section, relation rule, snapshots, preview | large |
| 4 | sase-bob | Hourly step for late links, plus a `sase bob doctor` count | medium |
| 5 | sase-core, sase | Optional link label and its display | medium |

- **Phase 1 stands alone**, and its privacy rule must ship with it, because it is the first
  to put titles on beads.
- **Phase 2 only adds fields.** With an older bob, sase-bob uses `related` and no label.
- **Phase 4 needs phase 2's archive fix.** Otherwise a task archived soon after its run ends
  can no longer be read, and its late links are lost.
- **Phase 2 builds on `bob-cli-15m.1`**, which was still landing as I wrote this. Live
  labels had no sentences yet, so handle a missing one.
- **Phase 5 can be dropped** without breaking the others.
- **Add an off switch**, such as `bob_sase.linked_tasks.enabled`, as `evidence_links` has.
- **Record one decision:** "Relations stay closed; labels are display text." Writing it needs
  your approval in the plan.

## How to check it

1. `sase bob mirror 'sase_bob.md#^bob-task-link-mirroring'` shows the title "Start requiring
   that all task relation labels have a description!" instead of "bob".
2. A new bead for a task like this one links to `bead:bob-cli-15m`, in another project.
3. The contract test builds its links with `_draft_links`, so the test and production can no
   longer use different shapes.
4. A task linking to a private task produces a public bead with no title, ID, or file name
   from it, only the count.
5. A linked task that is missing, too large, or fails to upload still lets the bead dispatch.
6. A link added while an agent runs appears on the bead without costing it a turn.
7. A redo of a bead with "implemented by" links still works.

## Questions for Bryan

Each has a default, so none blocks the plan.

1. **May public beads show titles of linked tasks that are not private?** Default: yes. It is
   the point of the feature, but it reverses a written rule.
2. **Should a title-only task still get a file?** Default: no.
3. **Should a link added mid-run interrupt the agent?** Default: no. "Implemented by" can
   mean "also cover this", but usually it seems to be tidying up. A bead note already lets
   you interrupt on purpose.

## Recommended solution

Approve the five phases with the seven requirement changes above. **If you want only one
thing now, do phase 1**: it repairs a feature that looks finished but has never worked, and
it turns "bob" back into the name of the task. Phases 2 to 4 deliver the full goal, and
phase 5 makes the labels look right everywhere in SASE.
