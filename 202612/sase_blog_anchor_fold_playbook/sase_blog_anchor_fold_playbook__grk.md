# What you do with an Anchor zettel, and what you do with a Fold

> **Research query:** The album-to-v1 report asks that every `sase_blog_zettel` record be marked **anchor**, **fold**, **later**, or **cut**. Bryan was planning to relabel the unused **Ready** choice to **Fold** and the unused **Draft** choice to **Anchor**, and is no longer sure why. What will he actually *do* with an Anchor record, what will he *do* with a Fold record, and how do those actions produce a completed blog post?

**Date:** 2026-12-06 · **Researcher:** grk · Independent pass against the live album (70 records), the album schema, `sase_blog_contents.md`, `sase_blog.md`, the album-to-v1 consolidation and its source reports, Bob Doto's *A System for Writing* (finished in the library), Bryan's Ahrens notes, and bob-cli's album-update contract.

## Bottom line

Anchor and Fold are **writing jobs for one sitting**, not quality rungs on the old Seed → Draft → Ready ladder. An **Anchor** earns a 100–300 word beat you speak into `sase_blog_contents.md`. A **Fold** earns 1–3 sentences inside a sibling's beat. Both become `placed` once those sentences exist in the spine. **Later** and **Cut** leave this post. That is how 70 equal seeds become a manuscript: you stop owing every card 150 words of its own, and you owe each *section* a handful of beats.

The Ready → Fold / Draft → Anchor remap is **optional bookkeeping** so the album UI can show remaining work. The album-to-v1 report asked you to sort cards into those four roles using the existing `status` field; it did not name that pairing. Draft → Anchor is the less-wrong pairing of the two unused rungs, because Draft was already "write about 150 words" and Ready was already "usable material, not promised a slot." The trap is treating Fold as "more done" than Anchor. They are siblings. Both go to Placed. Rewrite the field description from a climb to a fork. Prefer replacing the unused keys `draft` and `ready` with `anchor` and `fold` (both have count 0 today) so YAML matches the UI.

You can skip the schema edit entirely and still finish the post: mark letters in Highlights, set `later`/`cut` immediately, leave surviving cards as `seed` until they are `placed`. The writing jobs are the same either way.

![Triage fork from an untriaged seed into later, cut, anchor, or fold, with anchor and fold both becoming placed after dictation](figure_triage.png)

**Caption.** An untriaged seed forks. Cards this post will use become Anchor (a subsection beat) or Fold (a mention). The rest become Later or Cut. Anchor and Fold both become Placed after their sentences live in `sase_blog_contents.md`. Converging arrows mean either path.

Rendered size: 684.8 × 826 px; fit 95.3%. Mermaid CLI `@mermaid-js/mermaid-cli@12.0.0`.

![One section sitting: open the spine, dictate anchors, weave folds, mark placed](figure_sitting.png)

**Caption.** Open one section of the spine beside its track page. Dictate each Anchor as a beat. Weave each Fold into the nearest beat. Mark covered cards Placed. The section now exists in the manuscript.

Rendered size: 450.8 × 590 px; fit 100%. Mermaid CLI `@mermaid-js/mermaid-cli@12.0.0`.

## Verified desk (2026-12-06)

Re-derived from the live vault this morning. The December 4 album-to-v1 snapshot was 65 seeds; the album has grown.

| Item | Value | Consequence |
| --- | ---: | --- |
| Album records | **70** `type: record` files | Last-call's five-capture target landed |
| `status: seed` | **70 / 70** | `draft`, `ready`, `placed`, `later`, `cut` still empty |
| Records with `## Draft` | **1** (`skills_should_be_procedural_memories`) | Concatenate-the-notes still has nothing to concatenate |
| Claim-words if concatenated | **2,150** (median 28) | Coverage for a short post; no scenes or transitions |
| Added 2026-12-05 or later | **4** (`a_gate_is_an_or_of_ands`, `plan_gates_have_five_outcomes`, `gate_answers_carry_inputs`, `areas_of_responsibility`) | New cards need the same triage, not a new pipeline |
| `sase_blog_contents.md` | **622** words, **17** `TODO`s, **13** headings, **66** zettel arrows | Four of 70 cards still unlinked |
| Schema field description | "Climb Seed → Draft → Ready → Placed as it earns it; Later and Cut are parking." | This sentence is the source of the confusion |
| `sase_blog_drafts` | **35** blocked "draft or cut" tasks | Still the old per-card 150-word machine |
| Cancelled today | `^highlight-records` ("note them as anchor/fold/cut/edit") | Superseded by re-reading the v1 research — this report |

The album schema still defines six status choices. Quoted from `~/bob/sase_blog_zettel.md`:

| Key | Label | Original job |
| --- | --- | --- |
| `seed` | 🌱 Seed | A title and a real one-sentence claim; no prose yet |
| `draft` | ✍️ Draft | At least 150 unedited words in its Draft section |
| `ready` | ✅ Ready | Revised, fact-checked; "usable, not promised" |
| `placed` | 📌 Placed | Pasted into the article spine; edit the article from now on |
| `later` | ⏭️ Later | Kept for a future post, not this one |
| `cut` | ✂️ Cut | Dropped from this post, kept on record |

`bob records show sase_blog_zettel` confirms every choice's live count: 70 on `seed`, 0 on the rest. The 🧭 By section Base view already filters `later` and `cut`. Section track pages (`sase_blog_zettel/tracks/section/<sec>.md`) already list every claim in one scroll — that is the teleprompter for a sitting.

## What you do with an Anchor

An Anchor is a **subsection beat**: one claim that this post will actually argue, at enough length that a reader could quote it.

**At triage (one 🍅, all 70 cards):**

1. Ask: if I cut this card, does the section still make its point? If no, it is an Anchor.
2. Name the sibling it sits next to, so you know which heading it lives under.
3. Set its status to the Anchor choice (see [the remap](#why-draft-anchor-and-ready-fold)). Optionally write one `## Notes` bullet: the episode, screenshot, or trade-off you will speak.
4. Do **not** open `## Draft` on the zettel. The spine is the manuscript.

**At the writing sitting (one section, 1–2 🍅):**

1. Open `sase_blog_contents.md` at that heading, with the section's track page in a split pane.
2. Speak the beat to the agreed reader — an engineer who uses a coding-agent CLI daily and has never heard of SASE — covering four things:
   - the lived pain
   - the SASE answer
   - one concrete episode, number, or screenshot
   - one honest trade-off
3. Drop `[VERIFY: …]` tags rather than stopping to look up a count.
4. Target **100–300 words** of spoken prose in the spine. The old "≥150 unedited words in `## Draft`" bar is the same amount of writing, aimed at a different file.

**When the sitting ends:**

- The beat exists as continuous prose under that heading.
- `bob records update zettel <stem> --set status=placed`.
- From now on you edit the article, matching the original Placed description.

Starter Anchors where cdx, cld, and gem already agree (from the album-to-v1 consolidation, which you highlighted on 2026-12-06): `sase_is_a_meta_harness`, `mayor_vs_cockpit`, `why_a_tui`, `research_swarms`, `sase_is_too_complex`, `ai_slop`, `tree_shaker_not_a_jelly_maker`, `out_of_tokens`, `swes_only_build_factories_now`. Mark those first. Everything else is reacting, not deciding cold.

Budget: **start lean, about 15–20 Anchors**. cdx argued 12–18; gem's cheat sheet listed 28. Promoting later is cheaper than cutting attached prose. At ~150–250 words each, 15–20 Anchors are 2,250–5,000 words of real beats — the body of a 4,000–6,000 word post after folds and a rewrite cut.

## What you do with a Fold

A Fold is a **mention**: a true claim that this post will use, which does not earn its own heading or 150-word box.

**At triage:**

1. Ask: can this claim live as 1–3 sentences inside a sibling Anchor's paragraph without the reader needing a new subheading? If yes, it is a Fold.
2. **Name the host Anchor** in a dated `## Notes` bullet (`fold into sase_is_a_meta_harness`). A Fold without a host is an Anchor you have not admitted yet, or a Later you have not parked.
3. Set its status to the Fold choice.
4. Leave the one-sentence `claim:` alone. That sentence *is* the material. Ready's original gloss — "usable, not promised" — was describing this object.

**At the writing sitting:**

1. After (or while) you speak the host Anchor, drop the Fold as 1–3 sentences: a quote, a caption, a "this is also why…", a single example.
2. Do not start a new heading for it.
3. Do not stop the sitting to draft the Fold as its own card.

**When the sitting ends:**

- The mention exists inside the host beat.
- Mark the Fold `placed` too.
- Delete the corresponding `→ [[zettel]]` line from the spine once the claim is consumed, or leave it as a source pointer until the rewrite pass. Either is fine; the prose is the record of inclusion.

Typical Folds from the starter maps: a Nadella quote inside `sase_is_a_meta_harness`; `%wait` as an example inside `agent_control_flow`; `fighting_slop` as the toolkit paragraph after `ai_slop`; `beads_and_birds` as an opener; `commit_tags` as a proof-stat inside `host_owned_completion`. Gem counted 21 of these against 65 cards; cld's C-tier is the same job under a different letter.

A Fold is **not** a consolation prize for a weak Anchor. Some of the best sentences in the post will be Folds. The distinction is *how much of the reader's time* the claim is allowed to take in *this* essay.

## Later and Cut, briefly

They are the other two forks, and they are already first-class in the schema.

- **Later:** this post will not argue it; a follow-up might. Set `status: later`. Point at a home in `sase_blog.md ## Later Posts` (Beads and SDD, Memory, Mobile, Evals, ChangeSpec, Architecture) or at one of the nine May `draft: true` posts. The 🧭 By section view drops it. gem's list of 14 is a starting park, not a law.
- **Cut:** this post will not use it, and you are not saving it for a sequel. Set `status: cut`. Keep the file. `sase_is_many_abstractions` is the consensus cut (a signpost, not a claim).

The cancelled `^highlight-records` task also named an **edit** bucket. That is claim hygiene, not a fifth status. If the `claim:` is still an instruction ("Quote the Microsoft CEO… Link to podcast!"), rewrite it into an assertion in the same sitting, then triage. Do not add an `edit` choice.

## Worked example: "Why SASE is still NOT ready?"

Three cards, already linked under `## 3` of the spine. The track page `sase_blog_zettel/tracks/section/not_ready.md` is the teleprompter.

| Card | Role | What you do in the sitting |
| --- | --- | --- |
| `sase_is_too_complex` | **Anchor** | Speak the confession: no complexity policy up front, `toobig_split` as partial progress, what that cost. ~200 words. |
| `ai_slop` | **Anchor** | Speak the four slop categories with a SASE example each (the 2026-12-04 note already lists them: backward compatibility, unused features, duplicated logic, prompt debt). ~200 words. |
| `fighting_slop` | **Fold into `ai_slop`** | Two or three sentences naming the arsenal — feature flags, `symvision`, `toobig_split`, `sase footprint` — with the honesty note that footprint is still unverified. No new heading. |

Close the sitting by marking all three `placed` and leaving a `NEXT:` line. Section 3 now exists as continuous prose in `sase_blog_contents.md`. The zettels go quiet. That is the whole move, scaled across ~10–12 section sittings.

## How these actions produce a completed post

The old done-check was "cut or draft all records" (`sase_blog_drafts#^prj`): 70 cards × ≥150 words ≈ **10,500 words of disconnected mini-essays**, then a paste-and-rewrite into the spine. Wave 1 of that chain sat in Next/Ready for two weeks and produced zero drafts. One record ever grew a `## Draft` box.

The new done-check, from the album-to-v1 consolidation, is: **every card is `placed`, `later`, or `cut`**, and the spine has continuous prose with the TODO stubs gone.

Triage is the work-budget. It turns 70 equal seeds into roughly:

| Role | Count to aim for | Words they produce |
| --- | ---: | ---: |
| Anchor | 15–20 | 2,250–5,000 of spoken beats |
| Fold | ~20–25 | 600–1,000 of woven sentences |
| Later + Cut | the rest (~25–35) | zero in this post |
| **Raw draft** | | **~3,000–6,000** before a 15–20% rewrite cut |

That is a 4,000–6,000 word personal essay, which is the length window the consolidation already recommended. The post gets closer to done every time a section sitting converts that section's Anchors and Folds into spine prose and those cards leave the "to write" pile. Progress is visible in two places: `TODO` lines disappearing from `sase_blog_contents.md`, and the album counter climbing `📌 placed` / `⏭️ later` / `✂️ cut` while `🌱 seed` falls.

This is also the Zettelkasten move the album was built for, which the Draft/Ready ladder accidentally inverted:

- Bob Doto's formula, from the copy you finished, ends with "Turn these trains of thought into writing." The album is capture, main notes, and structure notes. The blog post is step 5. Triage is how an idea **earns its place** in *this* piece (Doto, p. 146 in your notes: "Ideas need to earn their place. Choose only those that enhance the piece.").
- Ahrens, in your own notes: "The slipbox is the medium we think in not something we think about." You do not concatenate zettels. You translate a selected sequence into new prose. The optional claim-skeleton paste (Phase 2 of album-to-v1) is scaffolding you delete as each section covers it.
- The four note types in your smart-notes recap — fleeting, literature, permanent, project — map cleanly: the zettel is the permanent note; `sase_blog_contents.md` is the project note. Anchor vs Fold is how much of the project note each permanent note is allowed to occupy.
- Your October writers-block report already measured the failure mode: 520 minutes of BLOG/WRITE Pomodoros with 45 minutes on the writing task. Per-card Draft boxes recreate that. Section sittings are the task shape that has actually finished work in this project (WisprFlow dumps, Highlights annotation, mechanical restructures).

`placed` is the only status that means "this card has done its job for v1." Anchor and Fold are promises about the *next* sitting. Later and Cut are promises that there will not be one for this post.

## Why Draft → Anchor and Ready → Fold

### The report did not name the pairing

Album-to-v1 said: sort all cards into **anchor / fold / later / cut** "using the album's existing statuses"; "`placed` is set as prose lands, not before." Later and Cut already exist. Placed already exists. Seed is the untriaged pile. That leaves **Draft and Ready** as the two unused "this post will use it" slots.

cdx said it most explicitly: give each record one destination — "central evidence, supporting mention, later, or cut. **The first two can use the existing drafting statuses; the last two already exist.** Do not add a new album schema."

gem's plan never remapped those labels. It marked **A / F / L / C** as Highlights letters, set `later`/`cut` immediately, and left surviving cards as `seed` until `placed`. That also works.

Your plan — change the Ready *choice* to Fold and the Draft *choice* to Anchor — is a reasonable inference from cdx plus the freeze ("No new schema fields"). It is not a specified pairing. That is why it feels unmotivated: you invented a mapping the report left open.

### Why that pairing is the less-wrong one

If you keep the keys `draft` and `ready` and only change labels:

| Unused rung | Original job | New job | Why they fit |
| --- | --- | --- | --- |
| ✍️ **Draft** → **Anchor** | Write ≥150 unedited words | Speak a 100–300 word beat into the spine | Same amount of writing; different file |
| ✅ **Ready** → **Fold** | "Usable material, not a promise to include it" | The claim sentence is usable as 1–3 sentences; no subsection is promised | Ready's gloss was already Fold |

The reverse pairing (Ready → Anchor, Draft → Fold) fights both original meanings: it would mark the *largest* remaining writing jobs as "Ready," which in this vault also names the GTD Ready lane. Fold-as-Draft is a smaller mismatch, but it still implies a Fold needs a `## Draft` box.

### The trap that made you unsure

The field description still says **climb** Seed → Draft → Ready → Placed. On a ladder, Ready is further along than Draft. After a relabel, Fold would look more done than Anchor. That is backwards. You never promote an Anchor to a Fold as you polish. They are parallel roles. Both graduate to Placed.

That sequential metaphor is why the remap feels like a trick. It *is* a trick if you leave the climb sentence in place.

### Label-only vs replacing the keys

`bob albums update` can do either, and both stay inside the existing `status` field (the freeze forbade *new fields*, not new choice labels).

- **`choice.set` on `draft` and `ready`** (what "change the Ready choice to Fold" means in the Schema Card): the UI shows Anchor/Fold; YAML still says `status: draft` and `status: ready`. Grep, `bob records update --set status=draft`, and any future agent will lie in a quiet way.
- **`choice.remove` + `choice.add`** (allowed today because both unused choices have count 0, no children): stored keys become `anchor` and `fold`. YAML matches the UI. This is the CLI-supported substitute for a key rename, which `docs/records.md` otherwise parks behind `edit in YAML (y)`.

Also rewrite the field description, for example: "Seed is untriaged. Anchor and Fold are this-post roles. Placed means the sentences live in the spine. Later and Cut leave this post." `field.set` can change that description; it cannot change the keys.

Do **not** change `walk_by`. Section tracks are the teleprompter. Status tracks would be a new shape.

A 5-minute dry-run (`bob albums update sase_blog_zettel -d -i envelope.json`) is the whole schema job. Then `bob albums sync` refreshes the `[!records]` counter and the track pages (`decisions:album-tracks-are-stored-projections`: sync is their one writer).

### You can skip the remap

If the Schema Card edit would become another planning sitting, skip it. Mark A/F/L/C in Highlights on the Album Reading Edition (`bob ref create sase_blog_zettel`), set `later`/`cut` the same day, and jump `seed` → `placed` as each section lands. The album counter will not distinguish remaining Anchors from remaining Folds; the track page plus your Highlights letters will. Finishing the post does not depend on the labels.

## Recommendation

1. **Treat Anchor and Fold as jobs, not as a ladder.** One triage 🍅, then section sittings that consume that section's jobs into `sase_blog_contents.md`.
2. **If the album should display remaining work, replace the unused keys** `draft`/`ready` with `anchor`/`fold`, rewrite the field description as a fork, and sync. That is the honest version of "change Ready to Fold and Draft to Anchor."
3. **If that edit would stall you, skip it.** Highlights letters plus `later`/`cut`/`placed` already implement the four-way sort.
4. **Start the triage from the nine agreed Anchors**, then react. Host every Fold on a named Anchor. Park Future Work aggressively.
5. **Change `^v1-draft`'s done-check** to: every card is `placed` / `later` / `cut`, and the spine's TODO stubs are gone. Delete or archive the 35-task drafts chain rather than honoring it.
6. **Leave `## Draft` on zettels alone**, including the one card that has it. Lift any sentence worth keeping into the spine when that section is dictated.

The freeze still holds: no exporter, no new fields, no more capture swarms. Open Next tasks `^tui-section` and `^interfaces-record-future` are freeze exceptions; if they mint cards, run them through the same fork the same day.

## Sources

- Live vault, 2026-12-06: `~/bob/sase_blog_zettel.md` (schema), `sase_blog_zettel.base`, 70 record files, `sase_blog_zettel/tracks/section/not_ready.md`, `sase_blog_contents.md`, `sase_blog.md` (including cancelled `^highlight-records` and the nine agreed Anchors), `sase_blog_drafts.md`. `bob query` status counts; `bob records show sase_blog_zettel`.
- `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md` (audited read) and its `__cdx.md` / `__cld.md` / `__gem.md` / `__grk.md` source reports. Highlights sidecar `lib/chat/sase_blog_from_album_to_v1.md` (three live highlights, including the Anchor/Fold definition and the nine agreed Anchors).
- Album schema original gloss, as you highlighted in `ref/chat/sase_blog_zettel_album_guide`.
- bob-cli `docs/records.md` (opened via `sase repo open bob-cli`): `choice.set`, `choice.remove` (count = 0), `choice.add`, `field.set`; key rename is YAML-only. `decisions:album-tracks-are-stored-projections`.
- Doto, *A System for Writing* — your finished library copy and `lit/system_for_writing.md` (capture → main notes → connections → structure notes → writing; "Ideas need to earn their place").
- Ahrens notes: `lit/how_to_take_smart_notes.md`, `lit/smart_notes_recap_article.md` (slip-box as thinking medium; fleeting / literature / permanent / project notes).
- October writers-block consolidation: `research:202610/sase_blog_writers_block_task_plan/sase_blog_writers_block_task_plan.md`.
- Governing SASE decision already cited by album-to-v1: `decisions:corpus-before-mechanism` (stop building mechanism ahead of a corpus — here, stop building album machinery ahead of a manuscript).

Library check: 1 of 9 method-source candidates already in your library (1 finished: Doto, *A System for Writing*, legacy `ref/zorg/system_for_writing`, 10/10 chapters). Ahrens, Tietze, Matuschak, Graham, reverse outlining, and Diátaxis are absent from `ref/` (Ahrens exists as zorg-era `lit/` notes). No new reading is required before triage or v1.
