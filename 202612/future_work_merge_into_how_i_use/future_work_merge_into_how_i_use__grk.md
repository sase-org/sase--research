# Merge Future Work into How I use SASE?

**Date:** 2026-12-13
**Researcher:** grk
**Question:** How should `sase_blog_v1_draft#^merge-future-into-how-i-use` be implemented? Is the merge a good idea? What should change in the requirements?
**Task:** `sase_blog_v1_draft#^merge-future-into-how-i-use` (*Merge "Future Work" section into "How I Use SASE" section*), created 2026-12-13, in progress. Notes: use a callout/admonition; run in parallel with epic `bob-cli-xs`.

---

## Bottom line

**Yes, merge it. Kill `## 5. Future work` as a heading.** Keep the wish. Put it in **one visible `note` callout at the end of §2 How I use SASE**, after the `bob-cli-ux` project-cancel example, titled something you would actually say: *The loop I still do by hand.*

This is a good idea. A standalone Future Work section is the wrong genre for this essay, it sits in the worst slot in the spine, and both sections are still `TODO`, so the merge is cheap. It does **not** mean folding the wish into the Research Swarms ladder. That is the move you rejected on 2026-12-08, and it is still wrong.

The callout is the compromise that honors both of your 2026-12-08 notes: the Bob ↔ beads loop is important enough to see, and it is not a swarm-ladder sentence.

**Do the album and spine work as a placement change that `bob-cli-xs` (Prose Albums, in progress) can follow, not as a hand-edit of record files.** That epic's migrate_pilot phase treats today's `→` arrow lines as the source of truth for host and order, forbids hand-editing records, and identifies the drafted factory/conclusion beats as "§6" and "§7". Renumbering those headings before that check runs will make the epic mis-identify finished prose. Dictate the aside into §2 immediately. The post never waits on the epic.

---

## Recommended solution

1. **Prose (now).** When you dictate §2, end it with one Obsidian callout of type `note` (not collapsed). ~120–180 words. One wish, two hedges. No third How I use SASE anchor, no sitting 9 on 2026-12-19.
2. **Album (via `bob-cli-xs`, not by hand).** Re-host `bob_task_events`, `bead_lifecycle`, `files_not_tracked_by_a_vcs`, and `goals` under `how_i_use_sase`. Fold `bob_task_events` into `example_bob_project_cancellation_fix`. Flatten the other three onto that same host. Prune the emptied `future` section choice. Do not mint a new record.
3. **Spine arrows (only if migrate_pilot has not inventoried them).** Move the four Future Work `→` lines under §2, indented under the example. Leave `## 6` and `## 7` numbered until `bob-cli-xs.12` confirms those sections still hold finished prose. Then delete `## 5. Future work` and renumber.
4. **Note on `bob-cli-xs` / `bob-cli-xs.12`.** Hosts for those four records follow How I use SASE. Identify the drafted close beats by record id (`swes_only_build_factories_now`, `monorepo_tools_are_trending`, `recursive_sase_improvement`, `tree_shaker_not_a_jelly_maker`, `out_of_tokens`), not by heading number, once §5 is gone.
5. **Supersede `future_work_shape = promote_in_future`.** That accepted plan decision is why the album still has a Future Work section. A merge that leaves it standing will fight the next `bob albums sync`. Write a one-decision tale, or a dated note on the four records pointing at this report. Do not silently violate it.

Paste-ready callout for the spine, to dictate in your own words:

```markdown
> [!note] The loop I still do by hand
>
> Most of my launches lately are still "go work this Obsidian task." SASE
> already mirrors GitHub issues into beads, and a GTD list is just another
> tracker, so the next step is to tag a Bob task `#sase` and have it become
> a bead — evidence back as a sub-bullet, flagged for me. Every bead still
> waits for my Launch click; there is no policy for which ones may start
> an agent on their own. I also want agents to snapshot the private notes
> they read outside the repo, with access control, and to bind to the
> goals I already keep in Obsidian rather than a second goal store I have
> never used.
```

`tools/blog_import` converts `> [!note] Title` to `!!! note "Title"`. The RSS/portable path further rewrites that to a blockquote. Type `note` is in the allowed Material set. Type `summary` is a structural publish blocker. Collapsible `???` would hide the wish you called important. Do not use either.

---

## Is this a good idea?

Yes, with the adjustments above. The 2026-12-08 promotion of Future Work to its own lean beat solved a real problem (do not bury the wish in Research Swarms) by putting it in the wrong container (a top-level section named like a paper appendix, parked between "SASE is not ready" and the factory thesis).

### What the spine actually is today

`~/bob/sase_blog_contents.md`, counted 2026-12-13:

| Section | Words | State |
| --- | ---: | --- |
| Intro (preamble) | 258 | Drafted |
| 1. What is SASE? | 55 | `TODO` + arrows |
| 2. How I use SASE | 26 | `TODO` + arrows |
| 3. SASE's Abstractions | 226 | `TODO` + arrows |
| 4. Why SASE is still NOT ready? | 28 | `TODO` + arrows |
| 5. Future work | 20 | `TODO` + arrows |
| 6. What's left for Software Engineers? | 620 | Drafted |
| 7. Conclusion | 267 | Drafted |

~1,500 words on the page, 19 `TODO` tokens. `just blog-preview` treats `\bTODO\b` as a publish blocker (`tools/blog_import`, `TODO_RE`). Arrow lines are stripped at convert time (`ZETTEL_RE`) and never ship. An empty `## 5. Future work` therefore costs a heading a skimmer hits, a TODO the meter will refuse, and a dictation sitting (`research:202612/sase_blog_next_steps`, sitting 9, originally 2026-12-19) for a beat that is one wish.

`rebuild_sase_blog_spine` already moved How I use SASE to §2 (*concrete before abstract*). Future Work stayed §5 because `plan:202612/sase_blog_anchor_fold_cut.md` had accepted `future_work_shape = promote_in_future`. That decision's *why* was sound on 2026-12-08: a container record has no disputable claim, and the Conclusion's 3-beat arc should stay clean. Its *where* is what this task should change.

### The beat is the hole in the workflow you are about to describe

How I use SASE, live album (`sase_blog_zettel/tracks/section/how_i_use_sase.md`):

- ⚓ `research_swarms` — personal ladder, carries areas of responsibility, multi-provider swarms, what came before
- ⚓ `example_bob_project_cancellation_fix` — `bob-cli-ux`, the one real epic (`research:202612/how_i_use_sase_epic_pick`)

Future Work (`tracks/section/future.md`):

- ⚓ `bob_task_events` — Bob tasks become beads; evidence comes back as sub-bullets
- 📎 `bead_lifecycle` — triage shipped; auto-launch did not
- 📎 `files_not_tracked_by_a_vcs` — automatic read-time snapshots of non-VCS files, with access control
- 📎 `goals` — goal ledger shipped 2026-09-28 (`decisions:goal-ledger`); 0 goals in any enabled project on 2026-12-08; host binding (`decisions:goals-host-binds`) accepted and not wired; the wish is Obsidian goals, not a second store

The example you will dictate is: a Bob project with 35 stalled tasks, a swarm, a plan gate, a multi-provider epic, a landing agent, a live cancel. The honest next sentence is: *I still start that loop by hand.* That is Future Work. It is not a new chapter after "SASE is not ready."

### Genre

This post is a personal essay with a factory thesis, not an IMRaD paper. Academic "Future Work" sections exist so the next paper has a claim. Blog and personal-essay guidance (Hamilton College's academic-blog note; the usual academic-vs-blog contrast that evidence in a post is the writer's experience) points the other way: one concrete workflow, then what that workflow still cannot do, in the same breath. Paul Graham's *Write Like You Talk* (October 2015) is the read-aloud test this project already adopted in `research:202612/sase_blog_from_album_to_v1`. You would not say to a friend, "and now, section five, future work." You would say, "the annoying part is I still click Launch."

The Conclusion already forbids re-listing Future Work. `out_of_tokens` (2026-12-09): **Skip:** dollar figures and re-listing Future Work. A §5 that the close then refuses to mention is a section that should not exist.

### Why the 2026-12-08 "not Swarms" note still holds

The 2026-12-07 Rec folded `bob_task_events` into `research_swarms` (*one sentence inside Research Swarms; move future → how_i_use_sase*). Every research pass agreed. You annotated: this is an important future direction; folding into Research Swarms is not appropriate; maybe a Future Work anchor in the Conclusion. The plan then promoted the record in `future` rather than `close`, because the Conclusion already has three beats (tree-shaker, factory, out of tokens).

A callout at the end of How I use SASE is not that Rec. It is visually separate from the swarm ladder, it sits on the lived example rather than the taxonomy, and it does not steal a Conclusion beat. That is the adjustment this task is reaching for. Do not implement the 2026-12-07 Rec under a new name.

---

## Critique of the task as written

The task is one line plus two notes:

> Merge "Future Work" section into "How I Use SASE" section!
> Use a callout/admonition or something like that for these when I eventually write that section?
> This work should be performed in parallel … with the bob-cli-xs epic bead.

What is right:

- Merge the *section*, not the claim into Swarms.
- A callout is the right visual for "this is the hole in the workflow you just saw."
- Parallel with `bob-cli-xs` is load-bearing, not a courtesy. See the next section.

What is underspecified or slightly wrong:

- **"These"** could mean one box per future record. Four Material boxes in a personal essay read as a README. **Adjustment:** one box, four facts compressed.
- **"When I eventually write that section"** still talks as if Future Work remains a section. **Adjustment:** there is no Future Work section after this task. The aside is the last beat of §2.
- **No mention of `future_work_shape`.** The album and the spine will fight until that decision is superseded.
- **No mention of host flattening.** If `bob_task_events` stays a third How I use SASE anchor, sitting 4 grows a full four-part beat (pain, answer, episode, trade-off) that the callout is supposed to replace. **Adjustment:** fold it into the example.
- **No mention of §6/§7 numbering.** `bob-cli-xs` currently names those drafted sections by number.

Would I take a different approach? Only in the box-versus-paragraph choice. The more Graham-like version is a short `###` subheading, or no heading at all: two spoken sentences at the end of the example, then the two hedges. The pipeline will ship either. Honor the callout you asked for, then apply the read-aloud filter: if the fences clank, drop them and keep the paragraph. That is a dictation-time choice, not an album choice.

I would not keep a stub `## 5. Future work`. I would not collapse the box. I would not wait for Prose Albums to land before dictating §2. I would not describe `bob-cli-xs` itself as the Bob ↔ beads integration; it is writing machinery, not the wish.

---

## Parallel work with `bob-cli-xs`

`sase bead read bob-cli-xs -P bob-cli` (2026-12-13): **Prose Albums: bind an album to the post it feeds, and work its beats in story order.** Type plan, tier epic, status in progress, created 2026-12-13 18:15 EST. Thirteen phases, all in progress. Plan: `plan:202612/prose_albums.md` in the bob-cli plans sidecar.

This is not a Bob-task-events implementation. It is the machinery that will make `sase_blog_zettel` drive `sase_blog_contents` without 71 hand-kept arrow lines. Binding adds `role`, `host`, `order`, and `placement` on each record. Bob writes nothing into the prose note except, if `retire_arrow_lines = yes`, deleting those arrow lines at the end. The plan's last sentence: **The post never waits on this epic.**

Why the merge races it:

- migrate_pilot (`bob-cli-xs.12`) inventories statuses and arrow lines, then sets `host` from arrow indentation and `order` from top-to-bottom sequence.
- It adds a new section choice *before `close`* labelled `What's left for Software Engineers?` and moves the three current §6 records into it.
- Decision `sections_six_seven = split_and_place`: the three §6 records and the two §7 records are written as `placed` **after confirming each section still holds finished prose, not a TODO.**
- "Never edit a record file by hand."
- After bind, `sase_blog_contents.md` must be byte-identical (until `retire_arrow_lines`).
- `gb` / the Beats sheet then becomes the way to re-host, reorder, and place.

If you hand-reparent the four future records tonight, you are editing files the epic forbids editing, and you may collide with its batch envelope. If you renumber §6 → §5 and §7 → §6 before migrate_pilot's confirmation, `sections_six_seven` will look at the wrong headings. If you leave the arrows under §5, the epic will faithfully bind Future Work as its own section, and you will have to re-host later in the Beats sheet anyway.

![When should the album change relative to bob-cli-xs?](sase_blog_merge_future_into_how_i_use__grk_coord.png)

_Dictate the aside into How I use SASE now. Move the four arrows under §2 only if migrate_pilot has not inventoried them, and leave §6 and §7 numbered. Otherwise re-host in the Beats sheet after bind. Either path notes bob-cli-xs.12. Never hand-edit record files._

Rendered size: 600 × 772 px; fit scale: 100.0%. Mermaid CLI 12.0.0.

### Note to add on `bob-cli-xs` / `bob-cli-xs.12`

The task already says to add notes on that bead if necessary. Proposed text:

> DISCOVERED ISSUE (sase_blog_v1_draft#^merge-future-into-how-i-use): the four `future` records (`bob_task_events` plus folds `bead_lifecycle`, `files_not_tracked_by_a_vcs`, `goals`) should host under `how_i_use_sase`, as folds of `example_bob_project_cancellation_fix`, and the emptied `future` section choice should be pruned. Do not treat heading numbers "§6" and "§7" as stable once `## 5. Future work` is deleted: the drafted close beats are those five records by id. Arrow-line hosts, if still the source of truth at inventory, should already show the four under §2. Do not mark Future Work placed from a TODO heading.

Do not describe the epic as shipped in the post. Do not wait for it. Do not let it generate the aside.

---

## Where the beat should live

![Where should the Future Work beat live?](sase_blog_merge_future_into_how_i_use__grk.png)

_Keep a top-level Future Work section, bury the wish in Research Swarms, or park it in the Conclusion: all three lose. The taken path is one note callout at the end of How I use SASE._

Rendered size: 841.45 × 808 px; fit scale: 77.6%. Mermaid CLI 12.0.0.

| Option | Verdict | Why |
| --- | --- | --- |
| Keep `## 5. Future work` | Reject | Empty TODO; academic-appendix genre; sits between Not ready and the thesis; close already says skip re-listing; costs sitting 9 |
| Fold into `research_swarms` prose | Reject | Your 2026-12-08 annotation; the Rec every pass also rejected as a host |
| Move the beat into the Conclusion | Reject | Breaks the 3-beat close; `future_work_shape` already rejected `promote_in_close` / `mint_in_close` for this reason |
| One `note` callout at end of §2 | **Take** | Same section as the lived loop; visually distinct from the swarm ladder; one TODO gone; sitting 4 absorbs sitting 9 |
| Cut the four records | Reject | You called this an important direction; the example is incomplete without the hole |
| Collapsible `???` deep-dive | Reject | Hides the wish; `from_album_to_v1` offered collapsibles for *tour* material, not for this |
| Wait for `bob-cli-xs` then merge | Reject | The plan says the post never waits; §2 is unwritten and can take the aside today |

After the merge the numbered spine is six sections, which is the 8–10 heading band `from_album_to_v1` expected, and closer to the six-part essay that report's cdx brief wanted:

1. What is SASE?
2. How I use SASE *(ladder + example + one callout)*
3. SASE's Abstractions
4. Why SASE is still NOT ready?
5. What's left for Software Engineers?
6. Conclusion

---

## Justified adjustments (called out)

These change the task. They are requirements I would add or replace.

1. **One callout, not four.** "These" becomes one box. The three folds are hedges inside it, not sibling admonitions.
2. **Fold `bob_task_events` into the example; do not add a third §2 anchor.** How I use SASE already has its two-anchor contract (swarm ladder, then one epic). The callout is the example's honest edge.
3. **Flatten `bead_lifecycle`, `files_not_tracked_by_a_vcs`, and `goals` onto that same host.** Nested fold-of-fold is what Prose Albums is trying to make explicit and then keep shallow.
4. **Callout type `note` (or `important`), title in spoken language, never collapsed.** Allowed Material types include `note`, `important`, `tip`, `warning`, `abstract`, `tldr`. `summary` and unknown types are structural blockers. Portable markdown turns `!!!` into a blockquote, so HN/RSS readers still see the title.
5. **Do not hand-edit zettel files while `bob-cli-xs.12` is in flight.** Placement facts belong on the record after bind; until then, arrows and a bead note are the levers.
6. **Do not renumber §6/§7 until migrate_pilot confirms they still hold drafted prose.** Then delete `## 5` and renumber.
7. **Supersede `future_work_shape = promote_in_future` in a plan decision or dated notes.** The 2026-12-08 decision is why the section exists. Album freeze (`research:202612/sase_blog_next_steps`, and `decisions:corpus-before-mechanism` in spirit: no new records) still applies: this is a re-host, not a 75th zettel.
8. **Read-aloud escape hatch.** If the Material box sounds like docs, drop the fences and keep the paragraph. Do not drop the facts.
9. **Do not wait for, or narrate, `bob-cli-xs` as the Bob ↔ beads feature.** It is the Beats sheet. The wish remains unimplemented. Saying otherwise would be a present-tense lie the 2026-12-08 fact pack already warned against.
10. **Drop sitting 9.** `sase_blog_next_steps` scheduled Future Work for 2026-12-19. Sitting 4 (How I use SASE) absorbs it. The 2026-12-14 whole-read checkpoint is the planned moment to change verdicts; this task is that change one day early, which is justified because both sections are unwritten and the epic is about to freeze hosts from arrows.
11. **Privacy hedge stays one clause.** `files_not_tracked_by_a_vcs` recorded that launch-time `@file:` copies can publish into the public agents sidecar after a secret scan that does not check source path (follow-up on `sase-1wv.7`). Do not present `@file:` as the solution. Do not spend the aside on the bug.

---

## What to say in the callout

Use the 2026-12-08 PROPOSED CLAIMs, compressed. Do not use the original claims: several are half-stale.

**Say (the wish):** Many launches are "go work this Obsidian task." GitHub issues already mirror into beads. A GTD list is another tracker. Tag `#sase`, get a bead, get evidence back as a sub-bullet.

**Say (the SASE-side hole):** Beads have a real triage lifecycle. Every launch still waits for Launch. Mirrored beads are created `open`, never `ready`. There is no auto-launch policy. SASE still knows nothing about Obsidian (`obsidian` appeared nowhere in `src/` or `docs/` on 2026-12-08).

**Hedge (goals):** The Rust goal ledger shipped; I have zero goals; I want agents bound to Obsidian goals, not a second store. `decisions:goal-ledger` and `decisions:goals-host-binds` are the citations if a footnote is needed. Re-measure `sase goal list -s all -a` on publish day (`[VERIFY]`).

**Hedge (snapshots):** I want automatic snapshots of files agents read outside the repo, with access control. Explicit `sase artifact create` and launch-time `@file:` already exist; they are not this. One clause, not a second box.

**Do not say:**

- "Future work" as a heading
- Speedup or hour-saved claims (`research:202612/sase_speedup_claims_and_metr`)
- That goals are unused-because-unbuilt (they are built and unused)
- That snapshots do not exist (output snapshots do)
- Dollar figures
- A list of other v2 dreams (managed agent interface was already cancelled from this post)
- That `bob-cli-xs` will ship the loop

Word budget: the next-steps guide aimed at ~150 words per anchor. This aside should land in that band, not a fourth full beat.

---

## Implementation checklist (for the agent that does the task)

**Now, no epic wait**

- [ ] Dictate §2 including the callout. Mark `research_swarms` and `example_bob_project_cancellation_fix` placed when that sitting ends. Leave the four future records unplaced until they are re-hosted, so the Beats sheet does not show them as placed under a TODO heading.
- [ ] `sase bead note bob-cli-xs` and `sase bead note bob-cli-xs.12` with the DISCOVERED ISSUE text above (`-P bob-cli`).
- [ ] Dated notes on the four zettels: "2026-12-13 — merge into How I use SASE as a fold of the project-cancel example; see research:202612/sase_blog_merge_future_into_how_i_use/sase_blog_merge_future_into_how_i_use__grk.md." That is allowed under album freeze (notes on existing cards).
- [ ] Open a one-decision tale, or record on the four cards, that `future_work_shape` is superseded by `merge_into_how_i_use`.

**Spine arrows, only if `bob-cli-xs.12` has not taken its 2026-12-13 inventory**

- [ ] Under `## 2. How I use SASE`, after the example arrow, indent:

```markdown
→ [[sase_blog_zettel/example_bob_project_cancellation_fix|Example: Bob Project Cancellation Fix]]
  → [[sase_blog_zettel/bob_task_events|Bob Task Events]]
    → [[sase_blog_zettel/bead_lifecycle|Bead Lifecycle]]
    → [[sase_blog_zettel/files_not_tracked_by_a_vcs|Files Not Tracked by a VCS]]
    → [[sase_blog_zettel/goals|Goals]]
```

- [ ] Remove those four lines from `## 5. Future work`. Leave the heading in place until migrate_pilot's §6/§7 check, or replace the body with nothing (a leftover empty heading is better than a renumber). Then delete it and renumber.

**After bind, in the Beats sheet**

- [ ] `h` / `m` so the four records host under the example in `how_i_use_sase`.
- [ ] Prune the `future` section choice once it has no live records.
- [ ] Confirm `bob prose cues` lists the aside's records in §2, in story order, before `retire_arrow_lines` deletes the arrows.
- [ ] Run `just blog-preview ~/bob/sase_blog_contents.md`. Future Work should no longer contribute a TODO. Fenced mermaid in the post remains forbidden; this callout is not mermaid.

**Publish-day `[VERIFY]` still owed** (from the 2026-12-08 fact pack, unchanged):

- Goal count is still zero, or the sentence is updated.
- `@file:` privacy hedge still holds, or `sase-1wv.7` is fixed and the clause is rewritten.
- `obsidian` still absent from SASE's tree, or the "SASE knows nothing about Bob" clause is rewritten.

---

## What I would not do

- Replay `plan:202612/sase_blog_anchor_fold_cut.md` phase `future-work`. It already ran. This is a new verdict.
- Generate section files or let Bob write the aside (`prose_albums` rejected generated bodies; `decisions:prose-notes-are-owned-prose` on the bob-cli side).
- Put the aside in §4 Not ready. The hole is in the workflow, not in the complexity confession.
- Put snapshots under §3.5 Artifacts. You asked for them next to Bob Task Events on 2026-12-08. Keep them there, as a clause.
- Use GitHub `> [!NOTE]` (all caps) or a custom `> [!future]`. Unknown types fail convert.

---

## Sources

**Vault and album (2026-12-13)**

- `~/bob/sase_blog_v1_draft.md` — task `^merge-future-into-how-i-use`
- `~/bob/sase_blog_contents.md` — live spine; word counts above
- `~/bob/sase_blog_zettel/tracks/section/how_i_use_sase.md` and `future.md`
- Zettels: `research_swarms`, `example_bob_project_cancellation_fix`, `bob_task_events`, `bead_lifecycle`, `files_not_tracked_by_a_vcs`, `goals`, `out_of_tokens`

**Plans and beads**

- `plan:202612/sase_blog_anchor_fold_cut.md` — accepted `future_work_shape = promote_in_future`
- `plan:202612/rebuild_sase_blog_spine.md` — How I use SASE moved to §2
- `plan:202612/prose_albums.md` (bob-cli) — `bob-cli-xs`; `sections_six_seven = split_and_place`; `retire_arrow_lines = yes`
- `sase bead read bob-cli-xs -P bob-cli` — in progress, 13 phases, 2026-12-13 18:15 EST

**Prior research (audited reads)**

- `research:202612/how_i_use_sase_epic_pick/how_i_use_sase_epic_pick.md` — `bob-cli-ux` as the example
- `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md` — 4,000–6,000 words; How I use early; collapsibles for tour; Graham read-aloud
- `research:202612/sase_blog_next_steps/sase_blog_next_steps.md` — sitting 4 = How I use; sitting 9 = Future Work; album freeze; checkpoint is the verdict-change moment

**SASE memory (audited)**

- `roster:decisions`; `decisions:goal-ledger`; `decisions:goals-host-binds`; `decisions:corpus-before-mechanism`; `decisions:agents-sync-publish-only` (publish path for agent artifacts; the `@file:` hedge still lives on the zettel and `sase-1wv.7`)
- `docs_writing.md` — published posts are dated records; this post is not published yet
- `sase_artifacts.md`, `sase_beads.md`

**Publish pipeline**

- `tools/blog_import` — `_convert_callout`, `MATERIAL_ADMONITION_TYPES`, `TODO_RE`, `ZETTEL_RE`, `_portable_admonitions`
- `tests/test_blog_import_content.py` — `test_callout_and_collapsible_convert`, `test_unknown_and_summary_callouts_are_structural`
- `mkdocs.yml` — `admonition`, `pymdownx.details`, `footnotes` enabled

**Writing craft (not in the Bob library)**

- Paul Graham, *Write Like You Talk*, October 2015, https://paulgraham.com/talk.html — read-aloud / spoken-language filter already used in `from_album_to_v1`
- Hamilton College Writing Center, *Writing an Academic Blog* — personal experience plus analysis; blogs are not IMRaD papers

Library check: 0 of 5 writing-craft candidates already in your library (0 finished). Propose:

```text
bob ref create https://paulgraham.com/talk.html -L
bob ref create https://paulgraham.com/useful.html -L
```

No new reading is required before implementing the merge. The method evidence was already converged in the December album-to-v1 work.

**Governing decisions cited:** `decisions:goal-ledger`, `decisions:goals-host-binds`, `decisions:corpus-before-mechanism`. Bob-cli side, already accepted on `bob-cli-xs`: `sections_six_seven`, `retire_arrow_lines`, and the plan's pointer at `decisions:prose-notes-are-owned-prose`. The SASE plan decision this task supersedes is `future_work_shape` on `plan:202612/sase_blog_anchor_fold_cut.md`.
