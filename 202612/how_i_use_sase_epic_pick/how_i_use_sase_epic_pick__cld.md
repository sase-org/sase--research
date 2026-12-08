# Which bob-cli Epic Should Carry the "How I use SASE" Worked Example? (cld)

> **Research query:** Help me add a new record to the `how_i_use_sase` section of the
> `~/bob/sase_blog_zettel.md` album. See the `^tracks-subtracks` task in
> `~/bob/sase_blog.md` (I am very unconfident in tracks/subtracks as the project), use the
> bob-cli glossary web for albums and records, focus on finding the best bob-cli epic(s)
> to use as the example, review a previous related research file or two, and end with a
> recommended claim.

## Bottom line

**Your instinct is right, but narrow it to one epic and one day.** The best example is
**`bob-cli-uj`, *Album subtracks*** (Saturday 2026-12-05). The tracks epic
(**`bob-cli-tz`**, Dec 3–4) should be its one-clause prequel, not a co-lead.

Three things put `bob-cli-uj` ahead of every other bob-cli epic I checked (367 epics,
across `bob-cli`, `bob-plugins`, and `bob-mac-capture`):

1. **It was built for this post, and readers can see the result.** Your task's fifth
   bullet says the first use is *"the [[sase_blog_zettel]] album's `section` field."* The
   plan's motivation quotes your own zettel *SASE is many abstractions* ("The
   sub-sections below each describe one of these abstractions") and says the album's data
   model "cannot nest them." The pilot phase nested them. The `## 1. What is SASE?` →
   `### 1.1 … 1.8` outline in `sase_blog_contents.md` is that structure. A reader who
   reaches this record is reading the epic's output.
2. **It shows the whole chain in about ten hours of wall clock, all recorded:**
   - task;
   - five-provider research swarm;
   - plan approved in the TUI with four `decisions:`;
   - twelve-phase dependency graph run by thirteen agents from four providers;
   - three repos in three languages (Rust, JavaScript, Swift);
   - landing agent, follow-up beads, real-Obsidian acceptance;
   - a glossary strand and a decision record left behind for the next agent.

   All 48 commits that landed in the three repos between 06:00 and 19:00 ET that day
   carry an agent trailer.
3. **It has honest warts, documented by the agents themselves.** Every phase passed its
   own checks. The landing agent then ran the real-Obsidian acceptance and it **failed**
   in light and dark themes on every parent chapter page. A researcher from the *next*
   swarm caught a Mac breadcrumb that one phase "shipped" but nobody could see. The
   landing triage filed four new task beads and declined five follow-ups with reasons.
   That is the "deterministic coordination ≠ deterministic correctness" paragraph the
   triage swarm wanted attached to the worked example. Here it comes from a real run
   rather than an abstract caveat.

**Runner-up:** `bob-cli-ux` (*Project cancel takes its work*), the earlier triage swarm's
pick. It is real, finished, and tied to the blog: it retired `sase_blog_drafts`, now
`status: canceled`. But the tie is housekeeping, readers can't see its result, and it is
smaller (9 phases, 2 repos). Use it as a fold, not the anchor.

The recommended claim is in the [Recommendation](#recommendation) section at the end.

---

## 1. What this record has to do

The album glossary sets the form. A record's schema fields hold facts, and
`sase_blog_zettel` requires `status`, `claim`, and `section`. The album's own field rule
says the claim is "the one sentence this zettel argues, stated as an assertion a reader
could dispute." The section description for `how_i_use_sase` is "My own workflow, from
research swarms to the kinds of tokens I spend."

Three earlier swarms already said what this particular record is for:

- **Claims review** (`sase_blog_zettel_claims_review`, Dec 4). "The worked example is the
  missing centerpiece. 'How I use SASE' … is the section that earns every abstraction."
  Walk one feature end to end: "research swarm → validated plan gate with `decisions:` →
  epic clan → mentor review → host-owned commit. Introduce each coined term only when the
  story reaches it."
- **From album to v1** (`sase_blog_from_album_to_v1`). "It is a story, not a 66th seed:
  pick the one bob-cli feature (`^one-bob-e2e-feature`), tell it end-to-end with timings
  and warts, never staged." mus's caution also applies: honest timing avoids speedup
  claims that METR-style evidence makes unwinnable. The swarm also recommended moving
  this section early, "concrete before abstract."
- **Anchor/fold triage** (`sase_blog_zettel_anchor_fold_triage`, Dec 6). This is the only
  new record that pass added. Create it at `status: anchor`, and it closes
  `^one-bob-e2e-feature`. It is the natural host for the
  `areas_of_responsibility` fold, and the "schema-valid ≠ well-designed" caution
  attaches to it. Your highlight comment on that recommendation is what became
  `^tracks-subtracks`.

From those, I scored candidates on six criteria:

| # | Criterion | Why it matters here |
| --- | --- | --- |
| C1 | **Full chain on the record:** task → swarm → plan with decisions → epic phases → land → follow-ups | The section exists to show the workflow, not one feature |
| C2 | **Reader can see the result** | Concrete before abstract; nothing staged |
| C3 | **Motivation needs no Bob tutorial** | Blog readers don't know Bob |
| C4 | **Fits one beat:** one day, 100–300 words | An anchor gets one beat |
| C5 | **Documented warts** | "Timings and warts, never staged" |
| C6 | **Shows what's distinct about SASE:** multi-provider, parallel phases, cross-repo, gates, memory | Otherwise it is just "an agent wrote code" |

It also has to divide labor with `research_swarms`, the section's other anchor. That
record holds the *ladder* (manual permissions → … → multi-provider swarms). This one is
the *instance*: one real climb to the top rung.

## 2. Candidates

All numbers are from the bead pages in `bob-cli--beads`, plan frontmatter in
`bob-cli--plans`, and `SASE_BEAD` / `SASE_MODEL` trailers counted across all three repos.

| Epic | When (ET) | Phases | Commits / repos | Providers (implementation) | Origin | Tie to the post | C1–C6 | Verdict |
| --- | --- | ---: | --- | --- | --- | --- | --- | --- |
| **`bob-cli-uj` Album subtracks** | Sat Dec 5, 07:53 → 16:51 | 12 | 18 / 3 (Rust, JS, Swift) | muse 6, codex 7, grok 4, claude 1 | Research swarm `7r` (5 researchers + lead) | **The post's nested outline was its pilot** | ●●●●●● | **Lead** |
| `bob-cli-tz` Album tracks | Thu Dec 3 16:29 → Fri 02:29 | 10 | 15 / 2 | codex 8, muse 6, claude 1 | Research swarm `7g` | Gave each post section its own page; general-purpose (eat, tv, subscriptions, podcasts) | ●●◐●◐◐ | Prequel clause |
| Tracks arc: `tz` → `uc` → `uj` → `v5` → `va` | Dec 3 → Dec 7 | 42 | 73 / 3 | all four | Four of five began as research | Built the album as you now use it | ●●◐○●● | A Notes stat, not the story |
| `bob-cli-ux` Project cancel | Sun Dec 6, 09:02 → 16:19 | 9 | 11 / 2 | codex, muse, grok, claude | Plan by `athena.1kg` implementing a consolidated research report | Retired the stalled `sase_blog_drafts` project | ●○●●●◐ | Runner-up / fold |
| `bob-cli-s8` Gap Time | Nov 30 → Dec 1 | 12 | 31 / 3 | all four | Research swarm `6u` | None, though it relates to everyday life | ●○●●◐● | Later post |
| `bob-cli-s9` Fast Obsidian on the 8 GB MacBook | from Nov 30 | 18 | 136 / 3 | all four | Not research-originated | None | ◐○◐○●◐ | No (too big for one beat) |

Notes on the table:

- **"Origin"** comes from each plan's `proposed_by`. `bob-cli-uj` was proposed by
  `apollo.research.7r.final.w0` with `claude/opus` and `decided_by: reviewer` via the
  TUI. `bob-cli-tz` was proposed by `research.7g.final.w0`. `bob-cli-ux` was proposed by a
  plain agent (`athena.1kg`) whose plan cites a research report.
- **Why not lead with tracks?** `bob-cli-tz` designed tracks generally: day one narrowed
  `tv`, `subscriptions`, `eat`, and `podcasts`. Your task asked for "status, category,
  section" pages, and the blog was one of several albums. The *subtracks* task is the one
  whose stated first use case is this post. Tracks are also a precondition story
  ("first, every section got its own page"). Two days and two epics double the beat
  without adding a new step to the chain.
- **Why not the whole five-epic arc?** "Five epics, 42 phases, and 73 commits in five
  days to build the tool I'm writing this post in" is a striking number. It is a
  *pace* claim, though, and pace is the claim METR-style readers will attack. It also
  loses the single-day, one-task-to-one-landing shape that makes a worked example
  followable. Put it in the record's Notes as a footnote.
- **Why not a non-blog epic** like Gap Time? It is more relatable ("see the untracked
  time inside each day") but fails C2 entirely. The reader has to trust a screenshot
  instead of looking at the outline in front of them.

## 3. The subtracks day, verified

Times are ET on Saturday 2026-12-05. Commit times were converted from UTC.

| Time | What happened | Evidence |
| --- | --- | --- |
| 06:55 | You wrote `^album-subtracks`: six bullets, the fifth naming `sase_blog_zettel`'s `section` field as the first use case. Research launched from apollo. | `~/bob/bob.md` task + work log |
| 07:48 | Consolidated report captured as a ref: five researchers (cdx, cld, gem, grk, mus) and a lead. "**Build it.** All five researchers independently said yes." The lead **rejected mus's two central claims on verified evidence.** | `ref/chat/album_subtrack_hierarchy` (`status: read`) |
| 07:53 | Plan `202612/album_subtracks.md` approved in the TUI with four decisions: `slop_nesting` (answered `nest`), the glossary strand, glossary corrections, and a decision record. This became epic `bob-cli-uj` with a 12-phase dependency graph. | plan frontmatter; bead page |
| 09:35 | First phase lands (`uj.1` choice outline, muse). | `475d3ca2` |
| 10:15–10:55 | Four phases run **in parallel from three providers**: `uj.5` (codex), `uj.2` (grok), `uj.7` (muse; bob-cli and the Swift Mac app), `uj.3` (muse). | `3bc5da90`, `d1741d25`, `a36d67a6` + `52cc0e3`, `00cf41b1` |
| 11:47 | A researcher in the **next** swarm (`research.7y.cld`, for *described album choices*) notes that `uj.7`'s breadcrumbs never appear in the Mac Record Card. The fix is routed to the follow-on epic (`uk.6`). | `bob-cli-uj` bead note |
| 14:23 | Pilot phase `uj.12` nests the blog's sections in the live vault and writes `glossary:album-subtrack`, strand corrections, and the decision record `album-subtracks-nest-by-choice-parent`. | `0343abcc` |
| 15:12 | **Land triage:** four follow-ups become new task beads (`bob-cli-ul`, `um`, `un`, and later `uo`) and five are declined with reasons. A clippy break caused by `uj.6` is fixed. The real-Obsidian acceptance run on athena **fails in light and dark** on parent chapter pages: the header parser rejected the writer's new "nested under" clause. | bead note 20:12Z; `0ed29232` |
| 16:51 | Lander tale (`uj_land_parent_track_headers`) implemented. Acceptance passes **72/72 in light and dark** on athena, plugins sync to `~/bob`, and the epic closes. | bead note 21:51Z; `e687ed8d`; close time |

Totals: **18 commits** (bob-cli 12, bob-plugins 5, bob-mac-capture 1) by **13 agents**
(12 phase agents plus the lander). Implementation models came from four providers:
muse 6, codex 7, grok 4, claude 1. The research added a fifth (Gemini).

The phase graph shows the parallelism. Four phases fan out from `choice_outline`. The
critical path is seven deep (`choice_outline` → `subtrack_pages` → `chapter_pages` /
`card_paths` → `card_outline` → `index_card_outline` → `choice_pickers` → `pilot`).

Concurrency is the factory part. That same Saturday the described-choices epic
(`bob-cli-uk`, 12:34 → next morning) and the printed-outlines epic (`bob-cli-up`, from
18:29) were also running. The 48 trailer-carrying commits that day are all three epics
together.

What the vault shows now:

- `sase_blog_zettel.md` has nine choices with `parent: what`. The pilot nested eight;
  🎮 TUI was added on Dec 6.
- `tracks/section/what.md` reads "50 zettels · 6 here, 44 in subtracks."
- `sase_blog_contents.md` is numbered `1. What is SASE?` → `1.1 … 1.8`. That numbering
  came from the follow-on epics: `bob-cli-va` (numbered sections) and the
  `enable_zettel_section_numbers` tale. Today's stitch `a5d41b83` ("number a numbered
  parent track's own records") is still refining it.

## 4. The warts, worth keeping in the beat

These answer the "never staged" requirement, and each one argues something:

1. **Green phases, red product.** Every phase passed its own gate. The real-Obsidian
   acceptance on athena still failed on every parent page, because two phases written
   by different models disagreed on the wording of one header clause. The landing agent
   caught it, not you. This is the concrete instance of *deterministic coordination ≠
   deterministic correctness*.
2. **A wrong researcher, caught.** One of five researchers made two central claims the
   lead rejected on verified evidence. This shows what the critique step in
   `research_swarms` buys you.
3. **The next swarm audits the last epic.** A researcher designing the *next* feature
   noticed that `uj.7`'s Mac breadcrumb was invisible, and the follow-on epic owned the
   fix. Discovered work goes to beads rather than getting lost in chat.
4. **The triage is a ledger, not a vibe.** The landing agent wrote down each follow-up's
   fate: four new beads, five declined with reasons (a pandoc version, a flake on clean
   master, already-fixed drift, and others).
5. **What you did** (verifiable): you wrote the six-bullet task, read the research (the
   ref is `status: read`), and approved the plan and its decisions in the TUI. No commit
   that day lacks an agent trailer. **What I could not verify:** how many minutes of
   attention the day cost you, and whether the lander tale's approval was yours or an
   auto-policy. Don't print a minutes number or "two approvals" unless you know it.

## 5. Risks, and how the record should handle them

- **Jargon.** "Album," "choice," "track," and "subtrack" are Bob words. In the claim, say
  what the reader needs: *my notes app*, *this post's sections*, *nest*. Introduce
  "album" in the beat only if the post's taxonomy diagram already has it.
- **The recursion can read as navel-gazing.** It is the opposite of `recursive_sase_improvement`.
  This isn't SASE improving SASE. It is SASE shipping a different product (a Rust CLI,
  JavaScript Obsidian plugins, and a Swift Mac app) for a non-coding goal, writing this
  post. Say so in one clause; it pre-empts the "it only builds itself" objection.
- **Speedup bait.** Use clock times ("before 8," "by 5 p.m.") and never a multiplier.
  The 10-hour span includes a ~1h40m wait before the first phase started and the
  overlapping epics.
- **Count drift.** The pilot nested eight sections and there are now nine. Avoid the
  number in the claim; if the beat needs one, say "eight (now nine)."
- **Overlap with `research_swarms`.** Keep the 0→4 ladder there and let this record be
  the worked rung-4 instance. `areas_of_responsibility` (+body, +dev, …) can fold here
  as "a task in the `bob` project," which shows projects without listing them.

## 6. Suggested record

- **File:** `~/bob/sase_blog_zettel/this_posts_outline_was_an_epic.md`
- **Title:** *This Post's Outline Was an Epic*. Alternatives: *One Task, One Saturday*;
  *A Day in the Factory*; *Subtracks, End to End*.
- **`section`:** `how_i_use_sase`
- **`status`:** `seed` to match the untriaged album, or `anchor` if you accept the Dec 6
  triage's recommendation now.
- **Dated `## Notes` seeds** (evidence, so the beat dictates without lookups):
  - The timeline in [§3](#3-the-subtracks-day-verified), with bead `bob-cli-uj`, plan
    `plan:202612/album_subtracks.md`, research
    `research:202612/album_subtrack_hierarchy/album_subtrack_hierarchy__final.md` (bob-cli
    project), and commits `475d3ca2` (first), `0343abcc` (pilot), `e687ed8d` (lander fix).
  - Prequel: `bob-cli-tz` (Dec 3–4) gave each section its own generated page first.
  - Coda: `bob-cli-v5` (subtrack authoring in the Schema Card) and `bob-cli-va` (numbered
    sections), both Dec 6–7. The arc is five epics, 42 phases, and 73 commits in five
    days. Footnote at most.
  - Warts 1–4 from [§4](#4-the-warts-worth-keeping-in-the-beat). Wart 1 is the
    "coordination ≠ correctness" host.
  - Memory left behind: `glossary:album-subtrack` and
    `decisions:album-subtracks-nest-by-choice-parent`. This links to
    `glossary_and_decisions_memory_webs`.
  - Fold candidates for this host: `areas_of_responsibility` and the `bob-cli-ux`
    project-cancel episode (one sentence: "the next day, the same factory retired the
    stalled draft project this post replaced").
  - Bookkeeping: this record answers `^one-bob-e2e-feature` and `^tracks-subtracks`.

## Recommendation

Lead with **`bob-cli-uj` (Album subtracks)**. Mention tracks (`bob-cli-tz`) as its
prequel and the rest of the arc in Notes. Keep `bob-cli-ux` (project cancel) as a fold
sentence.

**Recommended claim:**

```text
The nested outline of this post was itself a SASE epic. One Saturday at 7 a.m., I wrote a six-bullet task asking my notes app to let this post's sections nest; a five-model research swarm had a design waiting before 8, I approved its plan, and by 5 p.m. thirteen agents from four providers had landed twelve phases across a Rust CLI, its Obsidian plugins, and a Swift Mac app, including a fix for the acceptance test the landing agent caught failing. I supplied the intent and answered the gates; I didn't write a line of the code.
```

Three sentences, about 520 characters, in the order hook, chain, thesis. The disputable
assertion is the last sentence. It is also the bridge to `swes_build_the_software_factory`
("intent serves as input to this factory"). Every clause was checked: 06:55 task, 07:48
research, 07:53 plan approval, 16:51 close, 13 agents, 4 implementation providers, 12
phases, 3 repos/languages, the failed-then-fixed acceptance, and 0 of 48 commits that day
without an agent trailer.

**If you want tracks and subtracks as co-subjects** (closer to your task's wording):

```text
In the week I started writing this post, SASE rebuilt the notes app I write it in: one epic gave each of the post's sections its own page, and two days later another let those sections nest, landing twelve phases from four model providers across three repos between breakfast and dinner. I wrote the tasks and answered the gates; the agents did the research, the code, and the acceptance test that caught their own mistake.
```

**If you stay with the earlier triage's pick** (project cancel):

```text
SASE unblocked the post you're reading: a stalled draft project needed "cancel takes its work," so a research swarm designed it, I approved a plan with its decisions, and nine phases from four model providers shipped it the same day — and canceling the project for real retired its 35 open tasks.
```

## Sources

- **Vault:**
  - `~/bob/sase_blog_zettel.md` (schema, `section` descriptions, live `parent: what`
    choices) and the existing `how_i_use_sase` records;
  - `~/bob/sase_blog_zettel/tracks/section/what.md` and `~/bob/sase_blog_contents.md`;
  - `~/bob/sase_blog.md` (`^tracks-subtracks`, `^one-bob-e2e-feature`);
  - `~/bob/bob.md` (`^album-subtracks`, `^number-track-sections`,
    `^specifying-parent-subtrack`) and `~/bob/done/bob_done.md` (`^album-tracks`,
    `^fix-project-cancel`, `^cancel-sase-blog`);
  - `~/bob/sase_blog_drafts.md` (`status: canceled`);
  - refs `ref/chat/sase_blog_zettel_anchor_fold_triage` (and its source markdown) and
    `ref/chat/album_subtrack_hierarchy` (source markdown).
- **Prior research (sase research repo):**
  `202612/sase_blog_zettel_claims_review/sase_blog_zettel_claims_review.md`,
  `202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`,
  `202612/alternations_vibe_evals_record/alternations_vibe_evals_record__cld.md` (format
  precedent).
- **bob-cli memory:** glossary strands *Album Note*, *Album Track*, *Album Subtrack*,
  *Record Note*, and *Track Card*; the decisions roster (`album-subtracks-nest-by-choice-parent`,
  `album-tracks-are-stored-projections`). The sase decisions roster has no decision
  governing this choice.
- **bob-cli plans sidecar:** `202612/album_subtracks.md` (frontmatter, decisions, phase
  graph, motivation), `202612/album_tracks.md`, `202612/uj_land_parent_track_headers.md`,
  `202612/project_cancel_takes_its_work.md`, `202612/track_section_numbering.md`,
  `202612/subtrack_schema_card.md`, and the blog tales `202611/sase_blog_zettel_album.md`,
  `202612/sase_blog_zettel_rec_notes.md`, `202612/enable_zettel_section_numbers.md`.
- **bob-cli beads (`gh:bobs-org/bob-cli--beads`):** epic pages for `bob-cli-uj`,
  `bob-cli-tz`, and `bob-cli-ux`, and an epic census of all 367 epic README pages.
- **Git history (`SASE_BEAD` / `SASE_MODEL` / `SASE_AGENT` trailers):** `bob-cli`,
  `gh:bobs-org/bob-plugins`, `gh:bobs-org/bob-mac-capture`. Key commits: `475d3ca2`,
  `3bc5da90`, `d1741d25`, `a36d67a6`, `52cc0e3`, `00cf41b1`, `0343abcc`, `0ed29232`,
  `e687ed8d`, `a5d41b83`.
