# Merging "Future Work" into "How I Use SASE"

**Researcher:** cld · **Date:** 2026-12-13 · **Task:** `sase_blog_v1_draft#^merge-future-into-how-i-use`

## Short answer

**Yes, do it, and do it before the Prose Albums epic (`bob-cli-xs`) reaches its live
migration.** It is a ten-minute job today, because neither section has any prose yet.

I would change four things about the task as written:

1. **Move one beat, not a section.** _Bob Task Events_ stays an anchor and brings its
   three folds. It goes last in §2, right after the worked example.
2. **Write it as ordinary closing paragraphs. Make the callout optional, and never use
   more than one.** The task imagines callouts for "these" (plural).
3. **Don't ship any callout until `sase-1xw` is fixed.** I found that the publish tool
   currently turns every callout into raw `!!! note "…"` text and reports success.
4. **Tell the epic.** The merge renumbers §6 and §7, and the epic's plan refers to those
   sections by number.

I tested the record, schema and post steps on a throwaway copy of the vault. The real
vault is untouched.

## Is it a good idea?

Yes, for four reasons. The first is the strongest.

**The four records already describe your workflow.** Each is a missing link between
Obsidian and SASE:

| Record | What's missing |
| --- | --- |
| Bob Task Events | A task in your notes can't start an agent |
| Bead Lifecycle | No rule says which tasks may start one without your click |
| Files Not Tracked by a VCS | No record is kept of which of your notes an agent read mid-run |
| Goals | Agents can't attach to the goals you keep in Obsidian |

That is "how I use SASE, and the part I still do by hand", not a general roadmap.

**The worked example sets it up.** The project-cancel epic began with a prompt you typed
at 07:18 on December 6: "See the `^fix-project-cancel` task in the `~/bob/bob.md` file
for context." So the example ends and the next sentence writes itself: the first step
was still me.

**The habit is real and growing.** I counted launches on apollo that name both a `~/bob`
note and a `^task`, leaving out prompts that SASE generates for beads:

| Period | Launches naming a Bob task | Share |
| --- | ---: | ---: |
| October | 2 of 484 | 0% |
| November | 38 of 418 | 9% |
| December 1–13 | 40 of 147 | 27% |
| Last 7 days (Dec 7–13) | 22 of 54 | 41% |

This is one machine's prompt history and a simple text match, so treat it as a trend.
Re-measure it, with athena included, before quoting it.

**The ending gets better.** Today a roadmap sits between "Why SASE is still NOT ready?"
and two finished sections, the last of which says you're running low on time, money and
tokens. Promising features just before that undercuts it. Without §5, "not ready" leads
straight into "What's left for Software Engineers?"

It also finishes a pattern. At least five other records that were once in `future` are
now short folds inside the beat they relate to (evals, remote machines, agents launching
agents, delete stuff, memory and docs).

## What could go wrong

- **§2 comes before the reader knows SASE's words.** Beads, gates and artifacts arrive in
  §3. Write this beat with "task", "issue" and "my click". If you need "bead", use it
  once and define it in the same sentence.
- **Wishes can blur into facts.** A section about how you use SASE should be true. The
  beat needs one plain sentence saying this part doesn't exist yet.
- **Goals fits worst.** `sase goal list -s all -a` shows zero goals in all 10 projects, so
  it's a feature you _don't_ use. Give it one clause at most, and cut it first.
- **This is the third move for these records.** A merge task closed on November 22, and
  on December 8 you promoted Bob Task Events to its own Future Work beat. This move
  doesn't reverse that: you rejected _Research Swarms_ as the host, and the beat still
  stands alone. But make it the last move until you read the whole draft.

## Alternatives I considered

| Option | Verdict | Why |
| --- | --- | --- |
| **Move the beat to the end of §2** | **Recommended** | Follows from the example. No status or host changes. |
| Keep §5 | No | One thin beat with its own heading, just before the wind-down |
| Scatter the four records to their topics (Gates, Artifacts, …) | Runner-up | Avoids early jargon, but splits one idea four ways. You also asked for the files record to sit beside Bob Task Events. |
| Put it in §4, "not ready" | No | The §4 blueprint says a limitation is not a roadmap, and has its two beats set |
| Put it in the Conclusion | No | Already drafted, with its own arc |
| Make Bob Task Events a fold of the example | No | Its three folds would all need new hosts, because a fold can't host a fold |
| Cut all four | No | You called this "a very important future direction" |

## Callout or prose?

**Prose by default.** The main idea is the moral of the story just told, and a box would
cut it off from that story. You also called it very important, and boxes are for things a
reader can skip:

- Google's style guide cites
  [evidence that readers skip notices](https://developers.google.com/style/notices)
  outside their focus, and says several on one page stop standing out.
- Material for MkDocs describes them as
  [a place for side content](https://squidfunk.github.io/mkdocs-material/reference/admonitions/).
- In an [NN/g eye-tracking study](https://www.nngroup.com/articles/how-people-read-online/),
  pull quotes did draw the eye. But several people who had been reading straight through
  stopped at one, or at an inline ad, and only skimmed from there. A callout isn't a pull
  quote, but §2 is early to risk that.

If you want the box anyway, these rules come from testing one:

- **Use one, always open, and title it with the claim**, not "Future work".
- **Use `[!note]`.** `[!todo]` isn't on Material's supported list, and an invented type
  such as `[!future]` blocks publishing.
- **Keep footnote definitions and `→ [[…]]` lines outside it.** The importer doesn't see
  a footnote defined inside a callout, and only strips `→` lines that stand alone.
- **Fix `sase-1xw` first.** The importer puts no blank line after the `!!! note` header,
  so Prettier folds the header and body into one paragraph. The tests all turn Prettier
  off, so they pass. Adding the blank line fixes it; I checked the rendered result.

Callouts already look right in your PDF proofs, so a proof won't reveal this bug.

## How this interacts with `bob-cli-xs`

The epic will bind the album to the post, copy each fold's host and order from the post's
`→` lines, and later delete those lines. No `prose:` binding existed in the album when I
checked at about 19:03 EST.

**Why the merge should go first.** The migration then simply reads the new layout. My
rehearsal left its expected totals alone: 75 records, 20 anchors, 51 folds, 3 cut, 1 seed
and 71 `→` lines.

| What changes | Why the epic cares |
| --- | --- |
| §6 becomes §5, and §7 becomes §6 | Its plan says to move "the three §6 records" and mark "the two §7 records" placed. After the merge, §6 is the Conclusion. |
| The `future` choice is gone | The plan expects 15 section choices. There will be 14, then 15 again once it adds the Software Engineers one. |
| Four records get new notes | It writes each record's one-line cue from its accepted verdict. Today's verdicts still say "the Future Work beat". |

**Don't run the two at once.** The migration saves a baseline and then checks that the
post and every record's notes are byte-identical. An edit in the middle would fail that
check and trigger a rollback. Bead status won't warn you, because every phase has shown
`IN_PROGRESS` since launch. Check the album for a `prose:` block and check that no
`bob-cli-xs.12` agent is running.

**If the migration wins the race,** the merge is still easy. Move the anchor and its folds
together: press `m` in the Beats sheet once it ships, or send one batch update. The new
rules refuse to move them one at a time.

## Other things this makes stale

- **The privacy hedge on _Files Not Tracked by a VCS_.** It says `@file:` captures can
  leak private notes into a public repo. That bug (`sase-1wz`) was fixed on master on
  December 12 (`4420f8a9ff`). The fix isn't in a tagged release yet, and one follow-up
  (`sase-1xj`) is open. Re-check before publishing.
- **A `sase_pre_blog` task**, "Review all post-blog tasks for the Future Work section of
  the blog". Cancel it. The section is gone, and the review would invite new wishes.
- **The §4 blueprint** (`research:202612/sase_blog_why_not_ready`) says "§5 owns futures".
  That job now belongs to the end of §2. §4 should still make no promises.
- **The §2 description in the album** still mentions "the kinds of tokens I spend", a
  record you cut.

## Changes to your requirements

| You wrote | I recommend | Why |
| --- | --- | --- |
| Merge the section | Move its one beat and drop the heading | Keeps the idea whole, and §2 keeps one story |
| A callout for "these" | Closing prose, or at most one callout | It's the point of the example, not an aside |
| "When I eventually write that section" | Move the structure now, write later | Moving is cheap only while both sections are empty |
| Add notes to the bead "if necessary" | It is necessary | Section numbers and cues would mislead the migration |
| _(not mentioned)_ | Cap it at about 150 words, with Goals cut first | §2 would hold three anchors and six folds |

## Evidence

**Checked in this run**

- The task, post, album, twelve records and launch plan in `~/bob`, all on 2026-12-13.
- Rehearsal in a scratch vault with `bob` 0.8.0: four record moves, the schema envelope,
  the post edit, the sync and the checks. A sample callout went through a PDF proof and
  `tools/blog_import`.
- `sase-1xw`: reproduced on sase master `c341e1a305` with the repo's own fixture note.
- "Obsidian" appears in no file under `src/` or `docs/`.
- Launch counts: apollo's `~/.sase/prompt_history`, counted by script.

**Read**

- `plan:202612/prose_albums.md` and beads `bob-cli-xs`, `.12` and `.13` (bob-cli)
- `plan:202612/sase_blog_anchor_fold_cut.md`, decision `future_work_shape`
- `research:202612/how_i_use_sase_epic_pick`, `sase_blog_next_steps`,
  `sase_blog_from_album_to_v1`, `sase_blog_why_not_ready`,
  `sase_blog_friend_review_adjudication`
- Your December 8 annotations, `ref/notes/sase_blog_zettel_261208`
- sase `roster:decisions` (nothing there governs this choice)

**Not checked**

- athena's prompt history, and whether the epic's agents had started work there.
- The "15 minute" mirror interval and the Launch-click rule. I relied on the December 8
  fact-check. The mirror code and both features' docs haven't changed since.

## Recommended solution

### 1. Check that the way is clear

Continue only if `grep '^prose:' ~/bob/sase_blog_zettel.md` prints nothing, no
`bob-cli-xs.12` agent is running, and no other agent is editing the post.

### 2. Tell the epic

Add this note to `bob-cli-xs`, `bob-cli-xs.12` and `bob-cli-xs.13`:

> The post's "Future work" section was merged into "How I use SASE" on <date>. The plan's
> "§6 records" now sit under §5 (What's left for Software Engineers?) and its "§7 records"
> under §6 (Conclusion), so match by record name, not number. The `future` section choice
> is gone. `bob_task_events`, `bead_lifecycle`, `files_not_tracked_by_a_vcs` and `goals`
> are now in `how_i_use_sase`, with the same roles and hosts. Build their cues from the
> newest dated note. Total counts are unchanged, except for three extra fold verdicts.

### 3. Move the records, then the schema, then the post

The order matters: bob won't remove a section choice that records still use.

1. For each of the four records, run `bob records update` with
   `-s section=how_i_use_sase` and `-n` with its cue card from step 4.
2. Send one `bob albums update` envelope that removes the `future` choice and rewrites
   the `how_i_use_sase` description: "My own workflow: research swarms, one real epic,
   and the step I still do by hand."
3. In `sase_blog_contents.md`, move the four `→` lines, indentation intact, to below the
   worked example's line. Delete the `## 5. Future work` heading and its TODO.
4. Run `bob prose format sase_blog_contents`, then `bob albums sync`.

**Done when:**

- `bob albums check` and `bob records check` report no errors or warnings.
- `bob prose outline sase_blog_contents` shows 14 sections.
- The post's diff shows only the moved lines, the removed heading and two new numbers.

In the rehearsal, the sync updated five track pages and deleted the `future` one.

### 4. Leave yourself cue cards, not prose

These are prompts for your own words. Link each fold's host the way the older verdicts
do, so the migration can read it:

```text
bob_task_events
⚓ Anchor · How I use SASE, closing beat, right after the worked example · Carries: Bead Lifecycle, Files Not Tracked by a VCS, Goals — **Job:** show the one step of my workflow that is still me. **Say:** the example began with me pointing a prompt at a task in my notes; most weeks now, many launches do; SASE already copies GitHub issues into its own task list, but it doesn't know my notes exist. This part isn't built. **Skip:** "bead" unless defined on the spot; dates; promises. ~150 words, folds included.

bead_lifecycle
📎 Fold → Bob Task Events · 1–2 sentences — **Job:** name the hard half: not the connection, but the rule for which tasks may start an agent without my click.

files_not_tracked_by_a_vcs
📎 Fold → Bob Task Events · 1 sentence — **Job:** say what I'd want before trusting it: a private record of which notes the agent read. [VERIFY on publish: sase-1wz shipped, sase-1xj closed]

goals
📎 Fold → Bob Task Events · 1 clause, first to cut — **Job:** the same wish one level up: agents tied to the goals I already keep in Obsidian. Admit I don't use SASE's own goals.
```

Suggested claim for the anchor, for you to argue with or rewrite:

> Many of my SASE launches are just me pointing an agent at a task in my notes. What's
> missing isn't a smarter agent. It's a rule for which tasks may start one without me.

### 5. Clean up

Cancel the `sase_pre_blog` review task. If you decide on a callout, get `sase-1xw` fixed
before the first `just blog-preview`.

### Your call

- **Callout or prose?** Default: prose. Reconsider when you read the whole draft.
- **Keep Goals?** Default: keep it as one clause for now, and cut it first if §2 runs
  long.
