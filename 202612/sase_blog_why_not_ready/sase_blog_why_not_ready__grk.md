# Not-ready cue cards: one visible bullet per record, and how to write the section

> **Research query:** Add one or more new record-note bullets to each
> `~/bob/sase_blog_zettel.md` album record in the `not_ready` section that
> summarize and consolidate the guidance of the other notes on that record,
> then hide those other notes with `#hide`. The new bullet(s) should include
> the fold/anchor heading, links to carries/folds, recommended changes, and
> anything else useful. Use the `close` (Conclusion) records as the pattern.
> Also give general guidance on writing the "Why SASE is still NOT ready?"
> section.

**Date:** 2026-12-12 · **Researcher:** grk · Independent pass. I did not read
the peer swarm reports (`__cdx`, `__cld`, `__mus`).

## Bottom line

**Do the close-section move again, on these six records, before dictating
§4.** The generated track
`~/bob/sase_blog_zettel/tracks/section/not_ready.md` is the teleprompter for
the in-progress task `sase_blog_v1_draft#^v1-why-sase-not-ready`, and today it
reads like an audit log: "Per the accepted 2026-12-07 Rec", "integration
phase", "overrides Rec", receipts, stale census. The Conclusion sitting
already proved the fix. Each close record now shows a Job / Say / Skip cue
card; the lab notes are still on disk behind `#hide`; `bob albums sync`
projects the clean track. Repeat that here.

One visible agent bullet per record is enough. A second visible bullet is
how the close track re-cluttered after dictation (quote credit, "ONLY job"
gloss, claim-rewrite recap). Put those extras on the cue card now, or keep
them for after you speak.

This swarm should **write the six cards**, not launch four epics against the
same six files. The lead copies. One agent appends with
`bob records update -n`, tags older roots `#hide`, and runs
`bob albums sync`. Agents still do not dictate the section.

The writing problem is larger than the track noise. §4 has to **earn** the
line the Conclusion already spends: this post was never about SASE being
ready. Two beats, diagnosis then exhibits, about **400–600 words**. Complexity
first, slop second, matching the spine's link tree. Mentors stay a fold
inside AI Slop, never a third heading.

![How the six not-ready zettels sit: Too Complex carries Breadth and Delete; AI Slop carries Fighting Slop and Mentors](figure_two_beats.png)

**Caption.** Beat 1 is the diagnosis: SASE is Too Complex, with Breadth as
the cause and Delete Stuff as the remedy. Beat 2 is the exhibits: AI Slop,
with one caught example per tool and Mentors as the unused-feature warning.
Rendered with Mermaid CLI 12.0.0 under the Highlights PDF config
(SVG 823.0 × 494 px, fit 79.3%).

## Verified desk (2026-12-12)

Re-derived from the live vault, the generated not-ready track, the cleaned
close track, bob-cli's hidden-note contract in the opened checkout, and the
2026-12-12 Footprint report.

| Item | Value | Consequence |
| --- | ---: | --- |
| Album records | **75** (`20` ⚓ · `51` 📎 · `3` ✂️ · `1` 🌱) | Triage is done. This pass must not re-triage. |
| Not-ready records | **6** (`2` ⚓ · `4` 📎) | Two hosts, four named folds. Small enough for one sitting. |
| Not-ready note roots | **23** (`17` visible · `6` already `#hide`) | The six hidden roots are the Dec 7 🤖 Recs. The noise is the other seventeen. |
| Not-ready track | `tracks/section/not_ready.md`, 101 lines, `6 hidden notes` | Recs are already stripped. Process notes, receipts, carry lists, and PROPOSED CLAIMs still print. |
| Close track (pattern) | `tracks/section/close.md`, `22 hidden notes`, one cue card per record | Later sittings added a second visible bullet on three of five records. Aim for one *before* dictation. |
| Spine heading | `## 4. Why SASE is still NOT ready?` is still `TODO` | The link tree is already right: Too Complex (Breadth, Delete) → AI Slop (Fighting Slop, Mentors). |
| Live task | `sase_blog_v1_draft#^v1-why-sase-not-ready` is `[*]` | This swarm is research for that sitting, not a second marking epic. |
| Highlights capture | `ref/notes/sase_blog_zettel_section_not_ready_261212`, 0 annotations | The cluttered track was captured today as a reading task. Clean it before you sit. |
| `bob records update` | Appends `-n` notes; no CLI to tag an existing bullet `#hide` | Append the cue card, then raw-edit ` #hide` onto older roots. |
| Footprint (2026-12-12) | **239 of 3,755** catalog features used by you, union of athena + apollo | The Rec's "824/3,732 surfaces used (Dec 6)" is stale and likely mixes agent use. Quote the 239/3,755 human-use number, dated, with `[VERIFY on publish]`. |

Visible noise on the six records, counted from the source notes (the track is
a projection of these):

| Record | Status | Visible | What the extras are |
| --- | --- | ---: | --- |
| `sase_is_too_complex` | ⚓ | 3 | Bryan's 2026-11-18 Fable 5.2 architect question; anchor verdict; separate Carries list |
| `breadth_and_depth` | 📎 | 1 | Fold verdict (process-speak) |
| `delete_stuff` | 📎 | 2 | Fold verdict; PROPOSED CLAIM |
| `ai_slop` | ⚓ | 4 | 2026-12-04 four categories (typo "compatability"); anchor verdict; PROPOSED CLAIM; Carries list |
| `fighting_slop` | 📎 | 2 | Bryan's 2026-12-04 "Mention bead triage!"; fold verdict |
| `mentors` | 📎 | 5 | Fold verdict; receipts; Osmani diagnosis; PROPOSED CLAIM; plugin-host alternative rejected |

Three visible roots are Bryan's own voice and must be absorbed before they
are hidden: the Fable 5.2 question, the four slop categories, and "Mention
bead triage!". Three PROPOSED CLAIM bullets are the best spoken English on
the cards; merge them into the cue, then hide the originals. Do not edit
`claim:` in this pass.

Fable 5.2 is a Claude Code model (Anthropic's 2026-11-10 launch mail in the
vault), not an architecture subsystem. The 2026-11-18 note asks whether a
stronger model can play "the architect." A stronger model is not a
complexity policy. Skip naming Fable in the prose.

## Why copy the close pattern

The close records are the working spec, not a metaphor.

1. **One unhidden ⚓ / 📎 line** holding status mark, beat number, host or
   carry wikilinks, and Job / Say / Skip dictation guidance.
2. **History stays on disk.** `#hide` on the root marker line hides the
   indented subtree from tracks and reading editions. Bob-cli
   `docs/records.md` (Hidden notes): exact lowercase whole-token `#hide`;
   count one per hidden root; checkbox / `#task` lines stay visible. Rec
   notes already use this tag. Extending it is using the corpus you already
   have (`decisions:corpus-before-mechanism`).
3. **Append, then hide.** `bob records update -n` can only append. There is
   no `--hide-note` verb. The close pass appended a dated cue card dated
   2026-12-09 17:01, then tagged older roots. Do the same.
4. **Never hand-edit the track.** `tracks/section/not_ready.md` is a stored
   projection. `bob albums sync` owns it. The album note itself says so.
5. **Carry lists live on the host line.** Carry-less records say
   "Carries: none." explicitly so a later reconcile pass does not re-add a
   separate bullet. Both not-ready anchors *have* carries.
6. **The research report holds the section brief.** Cue cards are per-record
   and stay ≤ ~150 words. Overlap, tone, word budget, and "what another
   section owns" live here.

![Append a cue card, hide older roots, sync the album](figure_hide_workflow.png)

**Caption.** Absorb Bryan's notes into the new bullet, append it with
`bob records update -n`, tag every older root with exact lowercase `#hide`,
then `bob albums sync` so the not-ready track shows six cue cards. Rendered
with Mermaid CLI 12.0.0 (SVG 409.8 × 812 px, fit 100.0%).

## The six cue cards

Paste each as **one** `-n` argument. After they land, tag every older root
on that file `#hide`, including the Dec 7 Recs that already have it.

### `sase_is_too_complex` (⚓, beat 1 of 2 — the diagnosis)

```text
⚓ Anchor · Not-ready beat 1 of 2, the diagnosis · Carries: [[sase_blog_zettel/breadth_and_depth|Breadth and Depth]], [[sase_blog_zettel/delete_stuff|Delete Stuff]]. — **Job:** name the structural failure that makes SASE unready: no up-front complexity policy, so the surface grew faster than any later routine could cut it. **Say:** "My biggest failure was not designing a policy for managing code complexity." Then the Breadth fold as the cause, and the Delete fold as the remedy you still owe. One Footprint number, dated: you used 239 of 3,755 catalog features (2026-12-12; [VERIFY on publish]). `toobig_split` is the policy that wasn't enough — name it here. Add the unaudited-prototype sentence once. **Skip:** Fable 5.2 as the missing architect (a stronger model is not a complexity policy); recapping the Abstractions tour; Future Work; quoting intro commit/LOC stats. ~200–280 words, folds included.
```

**Absorbs:** the 2026-11-18 Fable question (as a Skip); the 2026-12-08
anchor verdict; the 2026-12-09 carry list. **Recommended change:** leave
`claim:` as-is for this pass. Speak the first sentence of the claim; drop
the `toobig_split` clause into the beat rather than restating the whole
YAML string. Replace the Rec's 824/3,732 census with the 2026-12-12
Footprint figure.

### `breadth_and_depth` (📎 into beat 1)

```text
📎 Fold → [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] · Not-ready beat 1 of 2, 1–2 sentences after the failure sentence — **Job:** the cause of the surface area, in first person. **Say:** you took a breadth-first approach, exploring whichever agentic areas you had use for at the time, and a little attention goes a long way now. **Skip:** turning this into a tour of those areas (the Abstractions section already did that) or a productivity brag.
```

**Absorbs:** the 2026-12-08 fold verdict. No claim rewrite.

### `delete_stuff` (📎 into beat 1)

```text
📎 Fold → [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] · Not-ready beat 1 of 2, 2–3 sentences as the remedy — **Job:** show you already deleted, and still need to delete more. **Say:** the proposed claim: delete before you build; SASE built and then removed keyword-triggered dynamic memory and episode recall once no real corpus needed them (`decisions:corpus-before-mechanism`). More features deserve the same fate. **Skip:** agent hijack as the example (it folds into [[sase_blog_zettel/agents_are_single_turn|Agents Are Single-Turn]] as a live feature). Re-verify the deletion commits before print (`e8c2f14bb`, `37973b8b3`, `21e1640ee`).
```

**Absorbs:** the fold verdict and the PROPOSED CLAIM. **Recommended
change:** speak the proposed claim. Leave `claim:` (which still names
hijacking) until dictation, then lift the proposed wording if the spoken
sentence sticks.

### `ai_slop` (⚓, beat 2 of 2 — the exhibits)

```text
⚓ Anchor · Not-ready beat 2 of 2, the exhibits · Carries: [[sase_blog_zettel/fighting_slop|Fighting Slop]], [[sase_blog_zettel/mentors|Mentors]]. — **Job:** make "not ready" concrete: four named slop kinds, each with one caught example, so the confession is evidence, not mood. **Say:** the proposed claim (fix the "compatability" typo): backward-compatibility cruft, unused features, duplicated logic, and prompt debt — SASE has fallen victim to every one. Weave Fighting Slop as the toolkit, then Mentors as the unused-feature exhibit and the section's major warning. **Skip:** listing tools without catches; presenting mentors as usable; a third heading; re-arguing complexity (beat 1 owns it). ~200–280 words, folds included.
```

**Absorbs:** the 2026-12-04 categories list; the anchor verdict; the
PROPOSED CLAIM; the 2026-12-08 carry list (Mentors joined after the Rec,
per Bryan's "major warning" annotation). **Recommended change:** lift the
four categories into the spoken claim; correct *compatibility*. Candidate
backward-compat catch: the Canonical-Only Cutover note
(`lib/chat/canonical_only_cutover.md`) — "SASE carries a large amount of
backward-compatibility code for legacy functionality." Confirm a specific
deletion before quoting it.

### `fighting_slop` (📎 into beat 2)

```text
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, 3–5 sentences of caught examples — **Job:** one catch per tool, not an arsenal list. **Say:** feature flags (sunset or hide a surface instead of leaving it live; `sase flag list` showed 7 flags on 2026-12-08, 6 already sunset); `symvision` (custom lint for unused symbols and private misuse — name one catch you remember, [VERIFY]); `sase footprint` (2026-12-12: you used 239 of 3,755 features; deletion candidates jump after Dec 26 — [VERIFY]); and bead triage (your 2026-12-04 note: ToolRuns labelled NEW/KNOWN/FLAKY/UNKNOWN). **Skip:** naming `toobig_split` again (beat 1 owns it as the insufficient complexity policy). If you have a distinct toobig_split catch, one clause.
```

**Absorbs:** "Mention bead triage!"; the fold verdict. **Recommended
change:** none to `claim:`. The claim lists four tools; the cue drops
`toobig_split` from this beat on purpose so the name appears once.

### `mentors` (📎 into beat 2)

```text
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, 2–3 sentences, the major warning — **Job:** unused-features exhibit; the warning is the content. **Say:** mentors are SASE's automated code reviewers — profile-matched background agents that leave comments to accept or reject one by one. They are fully built, and I don't recommend them. I deleted my last profiles in August 2026. The problem was noise: in an agentic loop, a person waves off a nit in seconds, but a noisy reviewer burns triage time or spins extra commits and fresh review. **Skip:** presenting them as a plugin or a usable feature (core code: `src/sase/ace/mentors/`, the `mentor_checks` axe job); quoting line counts in the body (hidden receipts, [VERIFY on publish]); "an agent fixes every nit" as the current mechanism (v2 requires human `Space`). Cite [[ref/blogs/solving_code_review_at_anthropic]] in a footnote, not in the spoken sentence.
```

**Absorbs:** Bryan's 2026-12-08 "major warning" annotation; the Osmani
diagnosis; the PROPOSED CLAIM; the rejected plugin-host alternative; the
receipts (as a pointer, not as spoken numbers). **Recommended change:**
speak the proposed claim's honesty ("I don't recommend them"). Leave
`claim:` until dictation. Do not claim v1 auto-apply behavior as current.

## Hide inventory

After the six appends, tag **every older root** `#hide`. Expected end
state: **6 visible notes, 23 hidden notes** (the original 23 roots, all
hidden, plus 6 new visible cards). `#hide` goes on the root marker line
only; children ride along.

| Record | Roots to hide (already tagged marked ★) |
| --- | --- |
| `sase_is_too_complex` | 2026-11-18 Fable question; ★ Rec; 2026-12-08 verdict; 2026-12-09 Carries |
| `breadth_and_depth` | ★ Rec; 2026-12-08 verdict |
| `delete_stuff` | ★ Rec; 2026-12-08 verdict; PROPOSED CLAIM |
| `ai_slop` | 2026-12-04 categories; ★ Rec; 2026-12-08 verdict; PROPOSED CLAIM; 2026-12-08 Carries |
| `fighting_slop` | 2026-12-04 bead triage; ★ Rec; 2026-12-08 verdict |
| `mentors` | ★ Rec; 2026-12-08 verdict; receipts subtree; Osmani diagnosis; PROPOSED CLAIM; plugin alternative |

Mentors' receipts stay on the record, hidden, the way the monorepo `wc -l`
counts stayed hidden on `monorepo_tools_are_trending`. Re-measure on
publish day. Do not quote 10.8K lines, 0 of 10,296 agents, or "14 surfaces"
until that re-measure.

## Mechanics for the applying agent

1. For each stem, preview then write:

   ```bash
   bob records update sase_blog_zettel sase_is_too_complex -n '…' -d
   bob records update sase_blog_zettel sase_is_too_complex -n '…'
   ```

   Repeat for `breadth_and_depth`, `delete_stuff`, `ai_slop`,
   `fighting_slop`, `mentors`.

2. Raw-edit each file: append ` #hide` to every older first-level note
   bullet that lacks it. Exact lowercase. Do not tag the new cue card. Do
   not retag children. Do not touch `claim:`, `status:`, or `section:`.

3. `bob albums sync`, then read
   `~/bob/sase_blog_zettel/tracks/section/not_ready.md`. Done when each of
   the six `### Notes` sections shows exactly one bullet, the cue card, and
   the `[!track]` line reports the hidden-note total.

4. `git -C ~/bob status` after. Vault sync is `bob-vault-sync.service`; no
   manual push.

Out of scope: spine prose, `claim:` rewrites, status changes, other
sections, a `--hide-note` CLI verb, hand-edits to the track file.

## How to write "Why SASE is still NOT ready?"

The cue cards are per-record. What makes the section good is mostly
section-level. The close-section brief still applies, with the polarity
flipped: the Conclusion lands; this section **confesses**, specifically
enough that "steal the ideas" in beat 2 of the Conclusion is earned rather
than modest.

### Write it for the reader who skipped the tour

A long Abstractions tour gets skimmed. HN will quote whatever sounds like a
limitation. The section has to stand alone: almost no SASE vocabulary
(no clans, hoods, stitches, macros), and **evidence over mood**. "SASE is
messy" is a blog-comment. "I used 239 of 3,755 catalog features" is a
sentence a skeptical engineer can argue with. Open on the failure, not on
"in this section I will discuss limitations."

The intro already called SASE "a prototype gone wild" at ~1 user. Pay that
off. Do not re-quote the commit and line counts (footnote `[^b]` owns
them). Do say, once, that this is an **unaudited prototype**: you use it
every day; you would not yet hand it to a team as their factory.

### Two beats, diagnosis then exhibits

Spine order is the right order. Complexity is *why* the product is unready.
Slop is *how that shows up*. Opening on slop reads as a complaint list.
Opening on complexity gives the diagnosis a place to land, then slop is
the proof.

| Beat | Host | Folds | Length |
| --- | --- | --- | ---: |
| 1. Diagnosis | `sase_is_too_complex` | breadth, delete | ~200–280 w |
| 2. Exhibits | `ai_slop` | fighting_slop, mentors | ~200–280 w |
| **Section** | | | **~400–600 w** |

Two anchors at the playbook's full 100–300 band, folds included, already
fill that range. A third heading (Mentors, Fighting Slop, or "What I would
delete") blows the budget and turns a confession into a catalog. If the
section runs long, shorten beat 2's tool list first (keep Mentors; keep
one Footprint catch). Never cut the failure sentence or the "I don't
recommend them" warning.

Each anchor still has the playbook's four parts, compressed: lived pain,
the SASE-shaped answer, one episode or number, one honest trade-off. Each
fold is 1–3 sentences inside its host, spoken as you go, not as a
subheading.

### Section ownership

Do not say it twice.

| Topic | Owner | This section… |
| --- | --- | --- |
| Commit / line counts, "~1 user" | Intro | pays off "prototype gone wild"; never re-quotes |
| What a software factory is | Intro fold | silent |
| "Might never be ready" | **This section** | says it once, plainly; tree-shaker points back |
| Complexity confession | **This section, beat 1** | owns `toobig_split` as insufficient policy |
| Slop categories + catches | **This section, beat 2** | owns flags, symvision, footprint, bead triage |
| Mentors warning | **This section, beat 2** | fold, not a heading |
| Monorepo scale / VCS-agnostic | Conclusion, beat 1 | silent; that is the outward turn of this confession |
| Tree-shaker / steal the ideas | Conclusion, beat 2 | silent; this section supplies the reason stealing is allowed |
| Future work (Bob tasks, goals, `@file`) | §5 | nothing — a limitation is not a roadmap |
| Rename / rewrite tease | open on `recursive_sase_improvement` | one clause at most, default skip (see below) |
| Hijack as a live feature | `agents_are_single_turn` | never a deletion example |

### Make "too complex" survive contact with readers

It is the most disputable sentence in the section after "I don't recommend
mentors." Name the obvious objection and answer it in one sentence: of
course a year-old solo tool is messy; the failure is the missing *policy*,
not the missing weekend. `toobig_split` is the exhibit of "I tried to
retrofit a policy and it was not enough." Breadth is the cause you can
admit without self-contempt: you built whatever you needed that week, and
a little attention goes a long way now.

The number has to be a number you would defend. Use **239 of 3,755
features you used**, measured 2026-12-12 across athena and apollo
(`research:202612/sase_footprint_two_machines/sase_footprint_two_machines.md`).
Drop the Rec's 824/3,732. Footprint's deletion-candidate cliff after
**Dec 26** is a Fighting Slop catch, not a Complexity catch: same tool,
different job. Re-derive both on publish day. The Footprint report also
flags measurement bugs (`sase-1x7`, `sase-1x8`, `sase-1x9`); if you quote
a "unused" count, hedge that copy-palette keys and plan-dialog keys are
undercounted.

### Make "AI slop" a definition, then four catches

Bryan's 2026-06-20 `sase_blog.md` note already named the four kinds:

1. Unnecessary backward compatibility
2. Features no longer used, or never used
3. Duplication of functionality and logic
4. Prompt debt — accumulated degradation from bad prompting and bad review

The 2026-12-04 zettel note is the same list with a typo. Speak that
definition in your voice, then give **one catch per kind**, not a tour of
the toolkit. Fighting Slop's job is to supply the catches. Mentors *is*
the unused-features catch, and the major warning Bryan asked for. Do not
also pitch mentors in Plugins.

Mentors wording hazards, already litigated in
`research:202612/mentors_zettel_record/mentors_zettel_record.md`:

- They are dormant: profiles `gotchas` and `complete` deleted 2026-08-09
  (`21da671e2b`); 0 configured profiles; `~/.sase/mentors/` absent.
- v2 is review-only. Comments apply only after you press `Space`. Do not
  say "an agent fixes every nit" as current behavior. Say the noise still
  costs triage time, and accepted batches re-trigger review.
- They are core code, not a plugin.
- The Osmani highlight is already in the vault
  (`ref/blogs/solving_code_review_at_anthropic`, 2026-10-23). Footnote it.
  Do not import Anthropic's mitigations (verifier voting, round caps) as
  if SASE had them.

### Tone

The section is allowed to be bleak. It is not allowed to be vague, and it
is not allowed to apologize twice. One hedge in the section, total: the
unaudited-prototype sentence. Give each beat one forward-facing element:

- Beat 1: the deletion lesson is stealable. `decisions:corpus-before-mechanism`
  is a policy other factories can copy without copying SASE.
- Beat 2: the slop-fighting tools are stealable. Feature flags, a custom
  linter, usage tracking, bead triage — none of them requires SASE.

End beat 2 on the Mentors warning or on one Footprint catch, then stop.
The Conclusion owns permission to borrow. Future Work owns what you might
build next. This section's last job is to have been specific.

### The rename tease

`recursive_sase_improvement` still carries Bryan's 2026-11-22 question,
"With a different name than SASE?", and the close cue card already said:
tease a rename here **or** in §4's opener ("in its current form and
name"), not both. **Default for §4: skip.** The complexity failure is
about policy, not branding. If a whole-read makes the current name feel
like part of the unreadiness, one clause in beat 1's opener is enough.
Do not spend a paragraph on it.

### Mechanics of the sitting

- Open `sase_blog_contents.md` at `## 4` with
  `sase_blog_zettel/tracks/section/not_ready.md` in a split pane *after*
  the cue-card pass, so the teleprompter is six cards long.
- Dictate. Drop `[VERIFY: …]` tags for the Footprint number, deletion
  SHAs, flag counts, and any named symvision catch. Do not stop to look
  them up.
- Mark covered cards `placed` on the way out. From then on the spine owns
  the wording.
- Leave the five `→ [[sase_blog_zettel/…]]` link lines under the heading.
  Every section of the spine carries them; they strip at publish time.

### Five decisions to settle before the sitting

1. **Census number.** Default: 239/3,755, dated 2026-12-12, VERIFY on
   publish. Do not revive 824/3,732.
2. **Rename tease.** Default: skip in §4; leave it on the recursive fold.
3. **Mentors depth.** Default: 2–3 sentences, warning-as-content. Do not
   promote to a heading.
4. **`toobig_split` ownership.** Default: name it once, in beat 1, as the
   insufficient policy. Beat 2 uses flags, symvision, footprint, bead
   triage.
5. **Hijack.** Default: not a deletion example. The live `claim:` on
   `delete_stuff` still names it; speak the proposed claim instead.

## Open questions with recommended defaults

| Question | Recommended default |
| --- | --- |
| One cue card or several? | One per record. Extra VERIFY receipts stay hidden. |
| Edit `claim:` now? | No. Cards embed the operative wording. Lift `ai_slop` and `delete_stuff` after dictation if the spoken sentence sticks. |
| Touch other sections? | No. |
| Quote Footprint's Dec 26 deletion cliff? | Yes, as a Fighting Slop catch, hedged for the known undercount bugs. |
| Name "Scion" / cyan / monorepo scale here? | No. Conclusion beat 1 owns the outward turn. |
| Launch an epic from this swarm? | No. Six cards, one applying agent, one `bob albums sync`. |
| Roll out the format to remaining section tracks? | Yes, after this sitting, now that close *and* not-ready will have proved it. Add "one live agent bullet per record; hide what you supersede" to the album note then. |

## Risks

- **Stale census.** Speaking 824/3,732 would overstate human use by mixing
  agent surfaces. The 239/3,755 figure is the one a reader can check
  against `sase footprint` on publish day.
- **Mentors as a third beat.** The record is vivid and the receipts are
  long. That is why they stay hidden and the cue card caps the fold at
  2–3 sentences.
- **Hijack clash.** The live `delete_stuff` claim still names hijacking.
  The cue card already redirects. If dictation follows the YAML claim
  instead of the cue, beat 1 contradicts the Turns section.
- **Recurrence.** Without the one-live-bullet rule on the album note, the
  fact-check pass will re-clutter this track the way 2026-12-11 re-cluttered
  close.
- **Vault safety.** CLI appends and raw `#hide` edits mix in one pass.
  Verify a clean `git -C ~/bob status` after, and never edit the track
  file.

## Sources

- Live vault, 2026-12-12: `~/bob/sase_blog_zettel.md` (album schema,
  `not_ready` / `close` choices); the six not-ready record files and the
  five close record files; `tracks/section/not_ready.md` and
  `tracks/section/close.md`; `~/bob/sase_blog_contents.md` §4 and intro;
  `~/bob/sase_blog_v1_draft.md` (`^v1-why-sase-not-ready`,
  `^ref-sase-blog-zettel-section-not-ready`); `~/bob/sase_blog.md` slop
  categories (2026-06-20).
- Pattern reports, audited reads:
  `research:202612/sase_blog_conclusion_cue_cards/sase_blog_conclusion_cue_cards.md`
  (Job / Say / Skip, hide-without-delete, absorb-author-notes);
  `research:202612/sase_blog_anchor_fold_playbook/sase_blog_anchor_fold_playbook.md`
  (anchor = 100–300 word beat, fold = 1–3 sentences in a named host);
  `research:202612/sase_blog_next_steps/sase_blog_next_steps.md` (energy
  order, unaudited-prototype rider, mentors-as-exhibit);
  `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`;
  `research:202612/sase_blog_anchor_fold_cut_verdicts/sase_blog_anchor_fold_cut_verdicts.md`
  (mentors → `ai_slop`, hijack clash);
  `research:202612/mentors_zettel_record/mentors_zettel_record.md` (v2
  approval loop, dormancy receipts);
  `research:202612/sase_footprint_two_machines/sase_footprint_two_machines.md`
  (239/3,755, Dec 26 cliff);
  `research:202612/sase_blog_conclusion_annotation_merge/sase_blog_conclusion_annotation_merge.md`
  (Conclusion already tells §4 to own unreadiness).
- bob-cli `docs/records.md` Hidden notes, in the opened `bob-cli`
  checkout: exact `#hide` token, subtree hiding, track projections.
- SASE memory, audited: `obsidian.md` (records updated through
  `bob records update -n`, never by unsigned direct note-lead edits);
  `roster:decisions`; `decisions:corpus-before-mechanism` (the deletion
  example and the hide-rather-than-invent rule).
- Vault corroboration: `ref/blogs/solving_code_review_at_anthropic`
  (Bryan's 2026-10-23 "This feels like the problem I was having with
  mentors."); `mail/2026/261110_what_s_new_in_claude_code_fable_5_2_…`
  (Fable 5.2 is a Claude Code model); `lib/chat/canonical_only_cutover.md`
  (backward-compat catch candidate).

Figures: `figure_two_beats.{mmd,svg,png}`, `figure_hide_workflow.{mmd,svg,png}`,
Mermaid CLI 12.0.0, Highlights PDF config.
