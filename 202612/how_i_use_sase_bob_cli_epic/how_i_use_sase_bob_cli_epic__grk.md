# Which bob-cli epic should the new How I use SASE record use?

**Date:** 2026-12-08
**Researcher:** grk
**Question:** Which bob-cli epic(s) should the new `how_i_use_sase` zettel use as its worked example, and what one-sentence claim should that record carry?
**Tasks:** `sase_blog#^tracks-subtracks` (*Use tracks and subtracks epics to create new how_i_use_sase record*) and the still-open `sase_blog#^one-bob-e2e-feature` (*Select one bob-cli feature to showcase in "How I Use SASE?"*). Bryan is unconfident in tracks/subtracks as "the selected project."

---

## Bottom line

Use **two stacked bob-cli epics as the example, and write the claim about the SASE factory loop.**

- **Primary example:** `bob-cli-tz` (album tracks, `plan:202612/album_tracks.md`) then `bob-cli-uj` (album subtracks, `plan:202612/album_subtracks.md`).
- **Fold, not a second record:** `bob-cli-ux` (project cancel takes its work, `plan:202612/project_cancel_takes_its_work.md`, `status: done`).
- **Do not write a Bob-feature tour titled "Tracks and Subtracks."** That is the unconfidence. The pages are the proof; the sentence is how those pages got there.

The live vault already holds the proof. `sase_blog_zettel/tracks/section/how_i_use_sase.md` is a generated chapter of this section. `sase_blog_zettel/tracks/section/what.md` is a parent chapter: *50 zettels · 6 here, 44 in subtracks*, with nine nested files under `what/` (`macros`, `the_agent_cli`, `memory`, `turn`, `gate`, `plan`, `project`, `tui`, `automation`). Both epics named this album as the first use case. Tagged commits on master are multi-provider: tz is Codex (7) / Muse (2) / Claude (1); uj is Codex (5) / Muse (4) / Grok (2) / Claude (1).

The Track Card on parent chapters still fails to absorb its stored header (`plan:202612/uj_land_parent_track_headers.md`). Keep beauty-of-the-card out of the claim. The stored Markdown chapters, the outline, and the epic trailers are enough.

**Recommended `section`:** `how_i_use_sase`

**Recommended `title`:** The Factory Writes the Chapters

**Recommended `claim`:**

```
I used SASE to ship the reading surface of this post: a research swarm, a plan with decisions, then multi-provider epics for album tracks and nested subtracks, so I write the zettels and `bob albums sync` writes the chapters.
```

39 words. Inside the December index-blurb band (working claims 26–41; album median ~28).

---

## What this section is for

The parent album `~/bob/sase_blog_zettel.md` is a Bob `[[album]]`. `glossary:album-note` (bob-cli, audited read 2026-12-08): a root vault note that owns one record-note schema and its folder; `bob albums sync` maintains the generated index. `glossary:record-note`: a durable item in that folder, `type: "[[record]]"`, schema fields as facts, optional dated `## Notes`. The album summary is the contract: *Topic-sized pieces of my SASE posts, one claim per record, in my own voice.* `claim` is required free text and an index facet. `section` is required choices. `walk_by` and `index_group_by` are both `section`.

`how_i_use_sase` (🔍 How I use SASE) is described as *My own workflow, from research swarms to the kinds of tokens I spend.* It is a **root** section, sibling of Intro / What is SASE? / Not ready / Future / Close. It is not a nested subtrack. Live records (all `seed`):

| Record | Claim (abridged) | Triage note (2026-12-07) |
| --- | --- | --- |
| Areas of Responsibility | I use projects like +body, +dev, +tailnet, +job, and +love… | Fold → Research Swarms. Alt: *plain-text tracks/subtracks example until record exists.* |
| Research Swarms | Progression (0) manual permissions … (4) multi-provider research swarms with critiques | **Anchor.** Personal swarm ladder; strongest workflow evidence. |
| Types of Tokens | research, build, fix, refactor | Fold → Research Swarms, if per-type difference is real. |

The section is thin on purpose until the worked example exists. Research Swarms is the **ladder**. The new record is the **instance** of steps 3–4 (multi-agent epics, then swarms) applied to a real bob-cli change the reader can open.

`glossary:album-track`: a stored, Bob-owned, read-only Markdown page at `<album>/tracks/<field>/<ancestors…>/<key>.md`, written only by `bob albums sync`. `glossary:album-subtrack`: a choice of a single-value Choices field that names another choice of the same field as `parent`; the parent track reads as a chapter (own records, then each child under `↓ <Field>`). Records keep a flat key (`section: macros`), so reparenting edits no zettel.

---

## Prior research this pass used

Two consolidated SASE reports, plus the format of an earlier zettel-claim swarm, all via `sase artifact read`. Independent of this swarm's peers.

1. **`research:202612/sase_blog_zettel_claims_review/sase_blog_zettel_claims_review.md`** (2026-12-04). All five reviewers: *the worked example is the missing centerpiece.* "How I use SASE" then had 2 of 65 records, yet it is the section that earns every abstraction. Unblock `^one-bob-e2e-feature` and walk one feature: research swarm → plan gate with `decisions:` → epic clan → (optional) mentor review → host-owned commit. Draft the spine *how_i_use → not_ready → what → close*.

2. **`research:202612/sase_blog_zettel_album_last_call/sase_blog_zettel_album_last_call.md`** (2026-12-04). Ranked `Swarms Research, I Write` into `how_i_use_sase`, and said: if `^one-bob-e2e-feature` picks **album/tracks**, that record *is* the showcase — don't mint two. That coordination is **stale**. Last-call was written before tz/uj landed in the live vault. `Swarms Research, I Write` (not captured as of today) is an editorial-method claim about how *this post's zettels* were chosen. Tracks/subtracks are a **bob-cli shipping** claim about how a feature in another project became the pages the reader is on. Keep them as two sentences in two records, or fold the editorial-method sentence into Research Swarms and keep this record as the factory instance.

The 2026-12-06 triage highlight `^h-77736fa39e33` on `ref/chat/sase_blog_zettel_anchor_fold_triage` recommended a different instance: the **project-cancel chain** (stalled `sase_blog_drafts` → swarm → plan + decision → two-provider epic → tagged commits → `bob projects cancel` retiring ~35 stale tasks), at `status: anchor`, closing `^one-bob-e2e-feature`. Bryan's comment on that highlight *created* `^tracks-subtracks`. The override is real; the later unconfidence is also real. Both inputs go into the pick below.

---

## The candidates, with evidence

**Reader question:** Which bob-cli epic should the How I use SASE record use?

**Caption:** Use album tracks then nested subtracks as the visible example of a SASE epic loop. Project-cancel is the closed punchline the reader cannot see. A product tour of tracks feeds the unconfidence.

Rendered size: 768.17 × 784 px; fit scale 85.0%. Mermaid CLI 12.0.0, PDF-mirroring config.

![Which bob-cli epic should the How I use SASE record use?](how_i_use_sase_bob_cli_epic__grk.png)

```mermaid
---
title: "Which bob-cli epic should the How I use SASE record use?"
accTitle: "Epic selection for the How I use SASE zettel"
accDescr: "Use album tracks then nested subtracks as the visible example of a SASE epic loop. Project-cancel is the closed punchline the reader cannot see. A product tour of tracks feeds the unconfidence."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Can the reader see the pages?**`"}}
  Q2{{"`**Did an epic clan land them?**`"}}
  Q3{{"`**Is the claim the factory loop?**`"}}
  UX["`**project-cancel**<br/>Closed, invisible punchline`"]
  TOUR["`**Tracks as a Bob feature**<br/>Feeds the unconfidence`"]
  WIN["`**tracks then subtracks**<br/>Visible factory output`"]
  Q1 -->|No| UX
  Q1 -->|Yes| Q2
  Q2 -->|No| TOUR
  Q2 -->|Yes| Q3
  Q3 -.->|No, product tour| TOUR
  Q3 ==>|Yes| WIN
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class Q1,Q2,Q3 decision
  class WIN outcome
  class UX,TOUR muted
```

### 1. Album tracks — `bob-cli-tz` (primary, first of the pair)

Plan `plan:202612/album_tracks.md`, tier epic. Goal: every declared value of an album's Choices fields gets a Bob-owned, read-only page at `<album>/tracks/<field>/<value>.md`. `bob albums sync` is the only writer. First-use-case examples in the plan are literally `sase_blog_zettel/tracks/section/memory.md` and `sase_blog_zettel/tracks/status/seed.md`.

Accepted decision `decisions:album-tracks-are-stored-projections`: stored projections, one writer, plugins frame and lazily refresh. Rejected render-time hydration, membership-callout-only files, native embeds, CLI/PDF-only, Dataview/Bases, and writing tracks from capture.

Landing tale `plan:202612/album_tracks_landing.md` states the bob-cli side is fully implemented; remaining work is plugin polish (Track Card hue, Reading/Live Preview section styling, chip anchors) plus real-Obsidian e2e, then close the epic. The *engine* the claim needs has landed.

Master trailers matching `bob-cli-tz`: **10** commits. `SASE_MODEL` split: Codex/gpt-6-luna **7**, Muse/muse-spark-1.3-contributor **2**, Claude/opus **1**. Example: `410ab898` *feat(albums): sync stored track projections and reporting*, `SASE_BEAD=bob-cli-tz.6`, `SASE_MODEL=codex/gpt-6-luna`.

### 2. Album subtracks — `bob-cli-uj` (primary, second of the pair)

Plan `plan:202612/album_subtracks.md`, tier epic. Goal: a choice may name a same-field `parent`; subtracks live at `<album>/tracks/<field>/<ancestors…>/<key>.md`; a parent track is a chapter. **First use case is this album's `section` field.** Decision `slop_nesting` answered `nest`. Pilot: nest the abstraction sections under 🧱 What is SASE?.

Accepted decision `decisions:album-subtracks-nest-by-choice-parent`: parent lives on the choice; records stay flat; parent chapters assemble from source records; invalid outlines hold. Evidence cites `475d3ca2` (outline), `00cf41b1` (nested pages), `25180b1d` (chapter pages), `3bc5da90` (walk and index order).

Landing tale `plan:202612/uj_land_parent_track_headers.md` (2026-12-08): all twelve phases closed; bob-cli verified on master `0343abcc`; *the live pilot holds 8 subtracks under `sase_blog_zettel`'s `what`.* The live tree today has **nine** children under `what/` (`tui` replaced the old `tools` key after the Agent Workbench merge). Parent Track Cards on athena still fail to absorb the stored walk line and `[!track]` callout, including live `what.md`. That is plugin framing. The stored chapter is already the document Source mode, GitHub, and PDF readers see — which is the architecture the tracks decision preferred.

Master trailers matching `bob-cli-uj`: **12** commits. `SASE_MODEL` split: Codex **5**, Muse **4**, Grok/grok-4.6 **2**, Claude **1**. Example: `00cf41b1` *feat(albums): write subtracks at nested paths…*, `SASE_BEAD=bob-cli-uj.3`, `SASE_MODEL=muse/muse-spark-1.3-contributor`.

The stack is the story: tracks made one page per section; subtracks made What is SASE? a book-in-a-book. Two epics, one visible surface. `how_i_use_sase` itself stays a **root** track (walk line on `what.md` is `‹ Intro · ↑ album · How I use SASE ›`). Do not claim this section is nested.

### 3. Project cancel — `bob-cli-ux` (runner-up fold)

Plan `plan:202612/project_cancel_takes_its_work.md`, **`status: done`**. Goal: canceling a project's `^prj` cancels every open task and open sub-project in the same gesture; reopening restores untouched cascade entries. Decision `live_cancel` answered `bryan` (Bryan drives the live `sase_blog_drafts` cancel). Decision `decision_record` answered true: `decisions:project-cancel-takes-its-work`.

This is the highlight's centerpiece, and the trailers match the highlight's two-provider claim and then some. Master trailers matching `bob-cli-ux`: **7** commits. Models: Codex **3**, Muse **2**, Grok **1**, Claude/opus **1** (the land commit). Directly verified:

- `e2e9705a` *feat(projects)!: cancel a project's open work with it* — Muse, `bob-cli-ux.2`, athena
- `55c2f49f` *feat!: make project cancellation take its work* — Codex, `bob-cli-ux.5`, athena (the SHA the triage report re-verified)
- `01e231ad` *fix(projects): land project-cancel epic* — Claude/opus, `bob-cli-ux.land`

It is the cleanest **closed** SASE loop in this set, and it unblocked the post (retired the stalled drafts project). The reader cannot open a generated page and see it. It is a punchline in a Work Log, not a screenshot. Put it in `## Notes` on the new record: the same factory also canceled `sase_blog_drafts` and took its open tasks with it.

### 4. Other epics considered and set aside

| Epic / plan | Why it loses as *the* example |
| --- | --- |
| `album_and_record_notes` / `album_model` (202611) | The founding primitive. The reader already lives inside the album; the new beat is the **chapter layer** and the factory loop that shipped it. |
| `sase_blog_zettel_album` | Creating this album. Implied by every zettel. Too much "the post is about the post." |
| `record_card` / `track_card` | Title-slot chrome. Useful screenshot later; the claim would become a plugin tour. Parent-card bugs make Track Card a liability in v1. |
| `enable_zettel_section_numbers`, `sase_blog_contents_section_sync`, `sase_blog_zettel_rec_notes` | Dogfood tales on this album, too small to earn the centerpiece. |
| `refs_change_parent` | Recent, done, multi-phase. Invisible in the launch post. |
| `ship_bob_cli_release_train` | Process, not a feature the reader can point at. |
| Capture-panel latency / Keep-mark epics | Daily-driver Bob, not the SASE factory story this section is missing. |

---

## Why the unconfidence is right about the *subject* and wrong about the *example*

`^tracks-subtracks` picked a Bob product family as if it were "the selected project." That framing fails three tests this section actually has:

1. **Voice.** `how_i_use_sase` is first-person workflow (areas, swarm ladder, token types). A record whose title is *Tracks and Subtracks* reads as a bob-cli feature card and belongs in a Bob post, or as a fold under Artifacts / Agent Workbench.
2. **Closure.** tz still has a landing tale; uj's parent Track Card fails on the live `what.md` the screenshot would want. A claim that those pages are a *beautiful Obsidian card* can be fact-checked false this week. A claim that `bob albums sync` writes stored chapters, and that SASE epics landed that writer, stays true.
3. **Count.** Tracks then subtracks is two epics plus landing tales. As a "one bob-cli feature" showcase (`^one-bob-e2e-feature`) that is messy. As *one visible surface produced by a repeated factory loop*, it is the strongest exhibit in the vault: the reader is on a track page nested under an album that is itself the pilot.

Project-cancel wins every closure test and loses the visibility test. Last-call's "this post is an album" pitch wins the method test and does not name a bob-cli epic. The joint that satisfies claims-review's centerpiece, Bryan's `^tracks-subtracks` comment, and the unconfidence is: **claim the factory; exhibit tz then uj; note ux.**

---

## Claim craft

Live `how_i_use_sase` claims are present-tense and first-person. Research Swarms is a numbered ladder (the progression). Areas of Responsibility is a GTD-in-projects sentence. The new blurb has to add an **instance** without restating the ladder.

It must not steal:

- `research_swarms` — keeps the 0–4 progression and the SWE-journey mapping.
- `areas_of_responsibility` — keeps +body/+dev/+tailnet as launch context. Its own note already points at this record as the tracks/subtracks example.
- `types_of_tokens` — keeps the spending taxonomy, if it survives rewrite.
- `plans_that_scale` — keeps the `decisions:` block as an Artifacts card. This claim may *use* the word "decisions" in the factory sequence; it does not tour the schema.
- `multi_provider_swarms` — keeps the lab-access / provider-diversity argument. This claim only needs "multi-provider epics" as observed trailers.

File paths, bead ids, Track Card chords, and the parent-header bug belong in `## Notes`.

### Alternatives considered

**A. Product-tour claim, title *Tracks and Subtracks*.**

```
Any album Choices field can mint a generated chapter per value, and a choice can name a parent so those chapters nest — I write the zettels, `bob albums sync` writes the book.
```

True of Bob. Fails the unconfidence. Leaves SASE in the footnotes.

**B. Project-cancel as the claim (the 2026-12-06 highlight).**

```
The factory unblocked the post that describes it: a stalled drafts project went through a research swarm, a plan with decisions, and a three-provider epic, then `bob projects cancel` took the stale work with it.
```

The best closed-loop sentence in this research. No page the reader can open. Keep as a dated note, or as a one-clause fold inside Research Swarms if this record is cut for length.

**C. Mechanism-only, 26 words, no epic names.**

```
When I need a real bob-cli feature I run a research swarm, accept a plan with decisions, and let an epic clan land the commits.
```

Indistinguishable from Research Swarms step 3. Needs the album as the referent.

**D. Recommended (39 words).** Mechanism plus the visible pair, one breath, present tense, first person, `bob albums sync` as the deterministic writer (the mayor-vs-cockpit moral applied to this post).

---

## Paste-ready seed

Title *The Factory Writes the Chapters*, status `seed`, section `how_i_use_sase`. After capture, this is the sibling of Research Swarms in the How I use walk; Areas of Responsibility and Types of Tokens still fold into the ladder.

```yaml
title: "The Factory Writes the Chapters"
status: seed
section: how_i_use_sase
claim: "I used SASE to ship the reading surface of this post: a research swarm, a plan with decisions, then multi-provider epics for album tracks and nested subtracks, so I write the zettels and `bob albums sync` writes the chapters."
```

Suggested first `## Notes` bullets (not the claim):

- Example pair: epic `bob-cli-tz` (`plan:202612/album_tracks.md`) then `bob-cli-uj` (`plan:202612/album_subtracks.md`). Pilot album: this one. Live pages: `sase_blog_zettel/tracks/section/how_i_use_sase.md` (root chapter) and `…/what.md` (parent chapter, 50 zettels / 44 in subtracks) with nine children under `what/`.
- Trailer evidence on bob-cli master: tz 10 commits (Codex 7 / Muse 2 / Claude 1), uj 12 (Codex 5 / Muse 4 / Grok 2 / Claude 1). Cite `410ab898` and `00cf41b1`.
- Decisions: `album-tracks-are-stored-projections`, `album-subtracks-nest-by-choice-parent`.
- Honest leftover: uj landing tale — parent Track Cards on athena do not absorb the stored header, including live `what.md`. Screenshot Source mode or the GitHub/PDF chapter until that tale closes. Do not praise the card.
- Fold: `bob-cli-ux` project-cancel (`status: done`; Muse + Codex + Claude land; SHA `55c2f49f`). Same factory; retired `sase_blog_drafts`. The 2026-12-06 triage highlight wanted this as the centerpiece; it is the closed punchline, not the visible page.
- Closes `^tracks-subtracks` and supplies the pick for `^one-bob-e2e-feature`. Do not mint a second "one ordinary change" zettel.
- At triage: sibling **anchor** next to Research Swarms if the walk needs 100–300 words (claims-review centerpiece). Fold into Research Swarms only if the word budget collapses How I use to one beat.

---

## Governing decisions and sources

**bob-cli decisions (audited).** `decisions:album-tracks-are-stored-projections` · `decisions:album-subtracks-nest-by-choice-parent` · `decisions:project-cancel-takes-its-work`.

**bob-cli glossary (audited).** `glossary:album-note` · `glossary:record-note` · `glossary:album-track` · `glossary:album-subtrack` · `glossary:album-card` · `glossary:record-card` · `glossary:track-card`.

**Plans (audited or opened bob-cli--plans checkout).** `plan:202612/album_tracks.md` · `plan:202612/album_tracks_landing.md` · `plan:202612/album_subtracks.md` · `plan:202612/uj_land_parent_track_headers.md` · `plan:202612/project_cancel_takes_its_work.md`.

**Vault.** `sase_blog.md` (`^tracks-subtracks`, `^one-bob-e2e-feature`) · `sase_blog_zettel.md` · `sase_blog_zettel/{research_swarms,types_of_tokens,areas_of_responsibility}.md` · `sase_blog_zettel/tracks/section/{how_i_use_sase,what}.md` · `ref/chat/sase_blog_zettel_anchor_fold_triage` highlight `^h-77736fa39e33`.

**Prior research.** `research:202612/sase_blog_zettel_claims_review/sase_blog_zettel_claims_review.md` · `research:202612/sase_blog_zettel_album_last_call/sase_blog_zettel_album_last_call.md` · format reference `research:202612/mentors_zettel_record/mentors_zettel_record__grk.md`.

**Git (bob-cli checkout).** Trailer greps for `bob-cli-tz`, `bob-cli-uj`, `bob-cli-ux`; SHAs `410ab898`, `00cf41b1`, `e2e9705a`, `55c2f49f`, `01e231ad`.

This report did not read the other `research.8m.*` swarm members' writeups.

---

## Recommendation

| Field | Value |
| --- | --- |
| **title** | The Factory Writes the Chapters |
| **status** | seed |
| **section** | `how_i_use_sase` (🔍 How I use SASE) |
| **example epics** | `bob-cli-tz` (tracks) then `bob-cli-uj` (subtracks) |
| **fold** | `bob-cli-ux` (project-cancel), dated note |
| **claim** | I used SASE to ship the reading surface of this post: a research swarm, a plan with decisions, then multi-provider epics for album tracks and nested subtracks, so I write the zettels and `bob albums sync` writes the chapters. |

Runner-up if the card bugs make any tracks screenshot feel dishonest, and Bryan wants a fully closed loop this week: retitle to the project-cancel sentence (alternative B) and keep tz/uj as the screenshot once uj's parent-header tale lands.
