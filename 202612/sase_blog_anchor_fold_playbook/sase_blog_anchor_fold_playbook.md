# Anchor and Fold: what each verdict makes you do, and why it finishes the post

> **Research query:** The `sase_blog_from_album_to_v1` research report recommends
> marking each `sase_blog_zettel` album record as anchor, fold, later, or cut, and I
> planned to change the album `status` field's "Ready" choice to "Fold" and its "Draft"
> choice to "Anchor" without being sure why. What will I do with an anchor record, what
> will I do with a fold record, and how do these actions bring me closer to a completed
> blog post?

![Infographic summarizing what anchor and fold records make you do and how those actions lead to a finished blog post](sase_blog_anchor_fold_playbook_infographic.png)

## Bottom line

**You lost the "why" because the rename is the visible 10% of an invisible workflow
change.** The album-to-v1 report retired per-record drafting (dictate sections into
`sase_blog_contents.md` instead of writing 150 words inside each zettel), which makes
`draft` and `ready` dead states that nothing can ever reach again. It then said to
triage every card into anchor/fold/later/cut "using the album's existing statuses" —
but it **never specified the Draft → Anchor / Ready → Fold pairing**. That mapping was
your own inference (a sound one), which is exactly why it feels unmotivated: you
invented a mechanism the report left open. All five researchers independently endorse
the repurposing, with one shared correction and one shared catch:

- **The correction: anchor and fold are a fork, not ladder rungs.** The field's current
  description — "Climb Seed → Draft → Ready → Placed as it earns it" — describes a
  maturity ladder every card ascends. Anchor and fold are instead **two parallel triage
  verdicts**, two alternative exits from `seed` that both lead to `placed`:
  `seed → anchor → placed` *or* `seed → fold → placed`, with `later`/`cut` as the other
  two exits. A fold is not "more done" than an anchor, and no card ever moves between
  them as it ripens. If you swap the labels and keep [the climb sentence](#verified-state),
  the schema will lie about the process.
- **The catch: replace the stored keys, not just the labels.** Per the bob-cli album
  contract (`docs/records.md`, verified in the opened checkout), `choice.set` edits
  only label, emoji, description, and parent — it can never rename a stored choice key.
  A label-only edit leaves YAML saying `status: draft` under an "⚓ Anchor" badge.
  Because `draft` and `ready` both have **count = 0** today, `choice.remove` +
  `choice.add` (or a direct YAML edit followed by `bob albums sync`) cleanly
  [replaces the keys](#making-the-rename-and-what-must-change-beyond-labels), touching
  zero records.

The three questions, answered in one breath each:

1. **[An anchor record](#what-you-do-with-an-anchor-record)** is a claim that earns
   **its own beat in the post**: ~100–300 words you dictate straight into
   `sase_blog_contents.md` during its section's sitting — the lived pain, the SASE
   answer, one concrete episode or screenshot, one honest trade-off. You never draft
   inside the zettel.
2. **[A fold record](#what-you-do-with-a-fold-record)** is a claim that earns **1–3
   sentences inside a named host anchor's beat** — an example, a quote, a definition, a
   caveat, a transition. The one piece of bookkeeping a fold needs is its **host**,
   named at triage. It never gets its own heading or its own sitting.
3. **[They finish the post](#how-these-actions-finish-the-post)** by converting an
   unsized pile (70 equal cards ≈ a 10,500-word obligation at the old 150-word bar)
   into a fixed budget (~15–20 beats plus ~25–30 sentences ≈ a 4,000–6,000-word
   essay), by pre-computing the "how much room does this idea get?" decision so
   dictation sittings are pure speaking, and by making "v1 draft done" mechanical:
   **no card is still `seed`, `anchor`, or `fold`.** The album's generated tally
   becomes a burn-down meter at no extra cost.

```mermaid
---
title: "How do Anchor and Fold zettels become blog prose?"
accTitle: "From seed zettel through triage into manuscript prose"
accDescr: "A seed zettel enters one triage pass. Cards outside v1 go to Later or Cut. Surviving cards split into Fold, which weaves into a sibling anchor as 1 to 3 sentences (or drops to Later or Cut if it breaks flow), and Anchor, which gets a full beat during section dictation. Any covered Anchor or Fold moves to Placed in the manuscript."
config:
  layout: dagre
  flowchart:
    rankSpacing: 22
    nodeSpacing: 22
    wrappingWidth: 220
---
flowchart TD
  SEED["`**Seed zettel**<br/>One claim in album`"]
  Q1{{"`**In v1 essay?**`"}}
  PARK["`**Later or Cut**<br/>Parked outside v1`"]
  Q2{{"`**Carries own beat?**`"}}
  FOLD["`**Fold**<br/>1-3 sentences in sibling`"]
  ANCHOR["`**Anchor**<br/>Full beat, 100-300 words`"]
  DICTATE["`**Section dictation**<br/>Write in manuscript spine`"]
  PLACED["`**Placed**<br/>Covered; edit spine only`"]

  SEED ==> Q1
  Q1 -->|No| PARK
  Q1 ==>|Yes| Q2
  Q2 -->|"No, supports<br/>sibling"| FOLD
  Q2 ==>|Yes| ANCHOR
  FOLD -.->|"Breaks flow<br/>when spoken"| PARK
  FOLD -->|"Example, quote,<br/>or clause"| DICTATE
  ANCHOR ==>|"Pain, claim,<br/>proof, trade-off"| DICTATE
  DICTATE ==>|"Prose lands<br/>in spine"| PLACED

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class SEED,ANCHOR,FOLD,DICTATE focus
  class Q1,Q2 decision
  class PLACED outcome
```

*Figure (carried from the gem report; beat range aligned to the v1 report's 100–300).
One triage pass assigns each seed its pre-drafting work order — anchor for a full beat,
fold for 1–3 supporting sentences inside a sibling anchor, or later/cut to park outside
v1. During section dictation into `sase_blog_contents.md`, any covered anchor or fold
becomes placed (edit the manuscript from then on), while a fold that breaks flow when
spoken drops cleanly to later or cut. Original render verified with Mermaid CLI 12.0.0
under the Highlights PDF config (SVG 626.2 × 820 px, fit 100%).*

## What you do with an anchor record

An anchor is a **promise to spend one dictation beat on this claim**. It is where your
writing time goes.

**Deciding it (at triage).** Mark a card anchor when at least two of these hold:

1. **Only you could say it** — a specific episode, incident, number, or screenshot
   stands behind it.
2. **A skeptical senior engineer would push back**, so the claim needs 1–3 paragraphs
   of argument, not a passing assertion. (The album's own `claim` field asks for "an
   assertion a reader could dispute"; anchors are where that dispute gets answered.)
3. **The post's promise rests on it** — remove it and a section loses its reason to
   exist.
4. **Other cards lean on it** — if two or three siblings would naturally fold into it,
   it is a host, and hosts are anchors.

Nine cards passed every prior triage map unanimously and you already highlighted them
as the starting set: `sase_is_a_meta_harness`, `mayor_vs_cockpit`, `why_a_tui`,
`research_swarms`, `sase_is_too_complex`, `ai_slop`, `tree_shaker_not_a_jelly_maker`,
`out_of_tokens`, `swes_only_build_factories_now`. Mark those first; everything after is
reacting, not deciding cold. **Budget ~15–20 anchors** to start (the v1 report's
lean default; each anchor costs roughly six folds' worth of words, so the anchor count
is the post's length dial). The whole-read checkpoint after ~4 sittings promotes folds
with real word counts in hand — promotion is cheap, while demoting an anchor means
cutting prose you already wrote.

**Before the sitting (optional, ~1 min).** Add a dated `## Notes` bullet naming the
proof you plan to tell — several screenshots already exist in `sase_blog.md` (the
Claude-outage retries, the `%wait` example, the alternations example). If you can't
name *any* proof for an anchor, that is a strong hint it should be a fold.

**During the sitting.** Open the spine at the section, with the section's track page
(`sase_blog_zettel/tracks/section/<sec>.md`) in a split pane as the teleprompter.
Dictate the beat to the agreed reader — an engineer who uses a coding-agent CLI daily
and has never heard of SASE — in four parts: the lived pain, the SASE answer (the claim
translated into spoken English, never pasted verbatim), one concrete episode or
screenshot, one honest trade-off. Weave the anchor's folds in as you go. Never stop to
look things up — drop `[VERIFY: …]` tags for the agent lane.

**After.** Set `status: placed`. From then on the article owns that wording; you never
edit the zettel for prose again.

**What an anchor is *not*:** an invitation to open the zettel's `## Draft` section
(that is exactly the per-card move that produced
[one stub in three weeks](#verified-state)); a synonym for "good" (a two-sentence
limitation can be essential; a fascinating subsystem can still be Later); or a
guaranteed heading (several anchors may share one section, and one anchor may run
several paragraphs — the headings settle at the whole-read checkpoint, from
anchors-per-section counts and real word counts).

## What you do with a fold record

A fold is a **promise *not* to spend a sitting on this claim** — to spend 1–3 sentences
on it inside someone else's beat. Folds are the main lever that lets ~70 cards fit a
4,000–6,000-word post without discarding ideas you like: roughly a third to half of the
album should ship this way.

**Deciding it (at triage).** Mark a card fold when you can say it in one breath, it
strengthens a sibling's claim rather than standing alone, and **there is an obvious
host**. The indispensable bookkeeping, from four of five reports, is naming that host
at triage, in the same command that sets the verdict:

```bash
bob records update zettel plan_gates_have_five_outcomes \
  --set status=fold \
  --note "Folds into [[sase_blog_zettel/plan_mode_is_a_gate]]"
```

cdx's formula makes the note's job explicit: *"Fold into **[receiving passage]**, to do
**[specific job]**."* A fold you cannot name a host for is not triaged yet — it is an
anchor you haven't admitted, a Later that needs its own post, or a Cut. Do not invent
an anchor just to rescue an interesting detail. Two placement chores from cld: in the
spine, move the fold's `→` line directly under its host's line (the spine owns order),
and if the host lives in a different section, change the fold's `section` to match —
otherwise it won't appear on the track page you speak from during the host's sitting.

**During the sitting.** While speaking the host's beat, land the fold with one of gem's
five concrete moves:

| Fold move | How it lands | Live example |
| --- | --- | --- |
| **Example** | Host states the principle; fold supplies the instance after "For example…" | `the_wait_directive` inside `agent_control_flow` |
| **Proof / citation** | Host makes the bet; fold supplies the quote, metric, or receipt | the Nadella quote inside `sase_is_a_meta_harness`; `commit_tags` inside `host_owned_completion` |
| **Opener / aphorism** | Fold becomes the host paragraph's punchy first or last line | `beads_and_birds` opening `plans_that_scale` |
| **Compact list** | 3–4 low-drama sibling folds collapse into one tight paragraph or bullet list | the Agent-CLI chore cards |
| **Transition / bridge** | Fold carries the reader from anchor A to anchor B in 1–2 sentences | `finalizers` bridging `agents_are_single_turn` into `host_owned_completion` |

A screenshot caption, a parenthetical, a footnote, or a link to the sase.sh concept
page are equally legitimate containers — the essay accompanies the July post and the
docs rather than replacing them. A fold never gets its own `###` heading, and you never
re-explain the surrounding subsystem just to introduce it.

**After — and the escape hatch.** Mark it `placed` only when its contribution is
actually present in the host's prose; a `→` link under a heading is not placement. If
you forgot it while talking, or saying it felt like a detour, **do not force a sentence
onto the page to check a box** — flip it straight to `later` or `cut`. Folds are
permission to shed without guilt. A fold that keeps growing past three sentences is an
anchor candidate: promote it at the checkpoint or trim it back, but don't let it
quietly consume a sitting.

## Worked example: the Gates section

Five live cards (three added Dec 5, not yet linked from the spine). One plausible
triage — the verdicts are yours:

| Card | Verdict | In the sitting |
| --- | --- | --- |
| `plan_mode_is_a_gate` | ⚓ anchor | The hook: every reader knows plan mode; the claim — one instance of a deeper primitive — is disputable and only you have lived it. ~160 words. |
| `a_gate_never_blocks_an_agent` | ⚓ anchor (or fold) | The design rule: creating a gate ends the turn; the host owns the wait. Check wording against the current staged-handoff semantics (`decisions:handoffs-end-through-host-completion`), not the old kill-era path. |
| `a_gate_is_an_or_of_ands` | 📎 fold → `plan_mode_is_a_gate` | One sentence of anatomy. |
| `plan_gates_have_five_outcomes` | 📎 fold → same host | The formula `(accept AND commit) OR reject OR feedback` as an inline example. |
| `gate_answers_carry_inputs` | 📎 fold → same host | One clause ("…and answers carry typed inputs, like a plan's coder options") — or drop to Later if it feels spec-y aloud. |

Without verdicts, these five cards read as five ~150-word mini-essays (~800–1,000 words
re-explaining what a gate is five times). With them, the section is one or two beats
plus three sentences — ~300–350 words in a single Pomodoro — and reads like an
engineering insight instead of an API manual. At the end, all five cards flip to
`placed` (or four placed, one later) in one close-out step.

## How these actions finish the post

1. **A pile becomes a budget.** 70 cards at the old ≥150-word bar is ≥10,500 words of
   disconnected zero-draft before any connective tissue — triple the genre-normal
   length, triple-handling every word. At ~15–20 anchors (~200 words each) plus ~25–30
   folds (~35 words each) plus openers and transitions, the same album lands at
   roughly 4,900–5,900 words, a 21–25 minute read. The anchor count is the length
   dial; roughly 50 of the 70 cards must end as fold, later, or cut.
2. **Deciding separates from speaking.** Writing research (Kellogg's working-memory
   studies; Bereiter & Scardamalia's knowledge-telling vs knowledge-transforming) and
   this project's own ledger agree: deciding scope mid-sentence is what stalls
   dictation. Across 47 `sase_blog` Pomodoros, zero per-card drafting tasks completed
   while capture and Highlights annotation flew. Triage pre-computes every
   proportionality decision while all 70 cards are visible in one view, so a sitting
   is purely translating.
3. **Each sitting gets a ready-made agenda.** The album's "🧭 By section" Base view
   already hides `cut`/`later` and groups by section; once statuses are anchor/fold it
   *is* the drafting agenda, and the section track page is the teleprompter. A budget
   of 15–20 anchors is ~6–9 dictation Pomodoros — a schedulable count, where before
   triage the job had no size.
4. **"Done" becomes mechanical.** The v1 draft exists when **no card is `seed`,
   `anchor`, or `fold`** — matching the v1 report's rewritten outcome, "place, later,
   or cut every card." The generated tally on `sase_blog_zettel.md` (today:
   `70 zettels · 🌱 70 seed`) becomes a burn-down meter that drains into 📌 placed,
   with no new tooling.
5. **The post's shape falls out.** Count anchors per section: zero anchors → the
   section merges into a sibling or becomes a paragraph; one → a plain heading; three
   or more → earned sub-structure. That settles the 15-headings-vs-8-chapters question
   with data at the checkpoint instead of debate now.
6. **Both known failure loops close.** Per-card drafting dies with the Draft status.
   Capture creep (65 → 70 cards *after* the freeze report) gets a default: every new
   idea arrives with a verdict, and the default verdict is fold — a dated note on an
   existing host that doesn't grow the post.

## Verified state

**As of 2026-12-06.** All five researchers audited the live vault independently today
and agree; the lead re-checked the headline numbers directly.

| Fact | Value | Consequence |
| --- | --- | --- |
| Album records | **70**, all `status: seed`; `draft` and `ready` at **count 0** | The rename migrates zero records; it changes how you *will* use the field, not an existing queue |
| Records with `## Draft` prose | **1** (`skills_should_be_procedural_memories`, ~70 words) | Three weeks of the per-card pipeline produced one stub — the bar itself was the friction |
| Field description | "Climb Seed → Draft → Ready → Placed as it earns it; Later and Cut are parking." | The climb sentence is the source of the confusion; it must become a fork |
| Spine (`sase_blog_contents.md`) | **622** raw words, **17** `TODO` lines, 13 headings, **66 of 70** cards linked | Four Dec 5–6 cards unlinked: `a_gate_is_an_or_of_ands`, `gate_answers_carry_inputs`, `plan_gates_have_five_outcomes`, `areas_of_responsibility` |
| `sase_blog_drafts.md` | **35 blocked** draft-or-cut tasks; outcome "Cut or draft all records" | Still encodes the retired per-card model; Wave 1 rotted with zero drafts |
| Growth since the v1 report (Dec 4) | 65 → **70** cards | Capture still accelerating; triage, not collection, is the bottleneck |

One measurement note: `bob prose outline sase_blog_contents` reports 593 words and 0
TODOs, while the raw file holds 622 words and 17 `TODO` lines (lead-verified). The
outline tool counts differently and does not see the spine's TODO-stub format — don't
use its zero as a progress signal.

## Making the rename and what must change beyond labels

The rename is sound: it adds no fields (`decisions:corpus-before-mechanism` is
satisfied — though cdx rightly notes that decision literally governs SASE retrieval
machinery, so it licenses this by analogy, not by rule), it replaces two dead states
rather than parking them beside a live field, it is durable where spine marks and
Highlights letters are not (statuses are counted, queried, shown in tallies, Base
views, and track pages), and it migrates nothing. Your pairing is also the less-wrong
one: Draft's "~150 words" is the size ancestor of an anchor's beat (only the file
changes), and Ready's "usable, not promised" gloss was already describing a fold. The
reverse pairing would fight both original meanings.

Three mechanics to get right:

1. **Replace the stored keys.** `choice.remove` on `draft` and `ready` (both count 0,
   no children — allowed) plus `choice.add` for `anchor` and `fold`, via
   `bob albums update sase_blog_zettel -d -i <envelope>` to preview then apply — or
   edit the YAML by hand and run `bob albums sync`. A label-only `choice.set` leaves
   YAML keys that lie to every grep, query, and future agent.
2. **Order `anchor` before `fold`, and rewrite the climb description as a fork.**
   Keep declaration order `seed, anchor, fold, placed, later, cut` (track pages chain
   prev/next in declaration order, and tallies read left-to-right). Also soften
   `placed`'s "Pasted into the article spine" to "Covered in the article spine" — you
   are dictating, not pasting, and the exact source wording need not survive.
3. **Update the words that encode the old model.** `sase_blog_drafts#^prj`'s outcome
   "Cut or draft all records" names a status that will no longer exist; the
   replacement is "Place, later, or cut every card," and `^v1-draft`'s done-check
   should point at it. After sync, check that `tracks/status/draft.md` and
   `tracks/status/ready.md` don't linger as orphans. There is no "edit" verdict: if a
   claim's wording is wrong (some are still instructions, not assertions), fix the
   `claim:` during triage.

Drop-in `status:` block (descriptions follow the album lint rules):

```yaml
status:
  required: true
  values:
    seed:
      label: 🌱 Seed
      description: A title and a real one-sentence claim; not yet triaged for this post.
    anchor:
      label: ⚓ Anchor
      description: Earns its own 100–300 word beat in the post, dictated into the spine, never drafted here.
    fold:
      label: 📎 Fold
      description: Earns 1–3 sentences inside a host anchor's beat; name the host in a dated Note.
    placed:
      label: 📌 Placed
      description: Covered in the article spine; from now on, edit the article, not this zettel.
    later:
      label: ⏭️ Later
      description: Kept for a future post, not this one.
    cut:
      label: ✂️ Cut
      description: Dropped from this post, but kept on record.
  description: Triage each seed once into Anchor, Fold, Later, or Cut; Anchor and Fold become Placed as their prose lands in the spine.
```

**Guardrail:** the whole edit is ~15 lines of YAML plus a sync — cap it at 5 minutes
and go straight to triage. If even that would become another planning sitting, **skip
it**: mark A/F/L/C letters in Highlights on the Album Reading Edition
(`bob ref create sase_blog_zettel`), set `later`/`cut` the same day, and jump surviving
cards `seed → placed` as sections land. The writing jobs are identical either way; the
schema edit only buys visibility (live ⚓/📎 badges on track pages, a
`tracks/status/anchor.md` whole-essay spine view, the burn-down tally). Do not build
any further Bob features around it.
[The rename-or-skip diagram](#figure-optional-schema-setup) shows the branch on whether
setup would become another planning sitting: a capped rename then album triage, or
Highlights marks with seed jumping straight to placed.

<div id="figure-optional-schema-setup">

```mermaid
---
title: "Can the proposed workflow skip the rename?"
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 18
    wrappingWidth: 190
---
flowchart TD
  SETUP{{"`**Setup becoming another sitting?**`"}}
  RENAME["`**Rename + sync**<br/>Keys, labels, descriptions`"]
  ALBUM["`**Album triage**<br/>Anchor/Fold/Later/Cut`"]
  COVERED["`**Covered prose**<br/>Anchor/Fold → Placed`"]
  MARKS["`**Highlights triage**<br/>Anchor/Fold/Later/Cut`"]
  PARK["`**Album parking**<br/>Later/Cut same day`"]
  DIRECT["`**Covered prose**<br/>Seed → Placed`"]

  SETUP -->|"No: five-minute cap"| RENAME
  SETUP -.->|"Yes: skip rename"| MARKS
  RENAME -->|"then triage"| ALBUM
  ALBUM -->|"as sections land"| COVERED
  MARKS -->|"set parking statuses"| PARK
  MARKS -->|"as sections land"| DIRECT

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class SETUP decision
  class RENAME,ALBUM,MARKS focus
  class COVERED,PARK,DIRECT outcome
```

_A quick rename adds visible roles and tallies; if setup becomes another sitting, use Highlights marks and place cards as sections land._

</div>

One accepted loss: once a card is `placed`, the album forgets whether it was an anchor
or a fold. All five reports call this harmless or a feature — anchor/fold are
pre-drafting work orders, and once prose exists the manuscript is the authority for how
big each idea is. If revision later removes a placed contribution entirely, reclassify
the card rather than leaving `placed` as historical fiction.

## The smallest useful next sitting

1. **5 minutes:** [replace `draft`/`ready` with `anchor`/`fold`](#making-the-rename-and-what-must-change-beyond-labels)
   (keys, order, descriptions, climb → fork) and run `bob albums sync`. Hold new
   captures to the freeze (notes on existing cards; new ideas arrive with a verdict,
   defaulting to fold).
2. **One 🍅:** triage all 70 seeds — mark
   [the nine unanimous anchors](#what-you-do-with-an-anchor-record) first, then sweep
   section by section, naming a host for every fold, until `seed` hits 0.
3. **5 minutes:** read `tracks/status/anchor.md` top-to-bottom. If those ~15–20 claims
   were the whole essay, would it hang together? Demote the weakest if you're over ~25.
4. **Next 🍅:** open one section (energy order: Conclusion or "Why SASE is still NOT
   ready" first) beside its track page, dictate the anchors with their folds woven in,
   drop `[VERIFY]` tags, and mark covered cards `placed` on the way out.

Step 4 is also cdx's test of the whole system: read the result *without* the cards. If
the main point stands and the details help, the verdicts are producing prose — which is
the only thing the labels are for.

## Pitfalls

1. **Anchor inflation.** Everything-as-anchor is the old 70-mini-essay trap in new
   labels. Start ~15–20; the v1 cut-rate heuristic guards the dial (under ~10%
   later/cut → bar too soft; over ~50% → too harsh — revisit at the checkpoint, not
   mid-sitting).
2. **Homeless folds.** A fold with no named host silently drops during sittings.
   [Name the host at triage](#what-you-do-with-a-fold-record) or change the verdict.
3. **A fold filed in a different section from its host** won't appear on the host's
   teleprompter track page. Move its `section` to match.
4. **Placing too early.** `placed` means prose in the spine covers the card — not "I
   put its link under a heading," and not a pasted claim awaiting explanation. It still
   allows rough phrasing and `[VERIFY]` markers; it is not publication approval.
5. **Treating verdicts as final — or re-litigating them mid-sitting.** The whole-read
   checkpoint (~after four sittings) is the one planned moment to promote folds and
   demote anchors, with per-section word counts from `bob prose outline` in hand.
6. **Recreating the per-card gate.** No new `## Draft` boxes, no polishing folds into
   mini-essays, no nagging triaged cards to "advance." Removing Ready does not remove
   fact-checking — that moves to the manuscript and the agent lane, where claims are
   checked in the wording readers will actually see.

## Where the researchers disagreed

- **Is the schema edit required?** cld argues the rename is strictly the best of the
  four recording options (durable, counted, zero-migration); grk and gem each supply a
  no-schema fallback (Highlights letters / inline spine marks). **Resolution:** do the
  [5-minute key replacement](#making-the-rename-and-what-must-change-beyond-labels) — it
  is the only option the tallies and track pages can see — but treat it as optional
  scaffolding, never as a prerequisite for writing.
- **Anchor budget.** cdx resists fixed quotas (lengths are "pressure against
  over-expansion, not acceptance criteria"); cld/grk/mus say 15–20; gem allows up to
  25. **Resolution:** start ~15–20 and let the checkpoint promote; treat all word
  ranges as pressure, not pass/fail.
- **How formal is fold-host bookkeeping?** cdx/cld/grk want a written note naming the
  host; gem allows mentally attaching folds at the start of a sitting. **Resolution:**
  write the note — it costs one `--note` flag at triage, and the failure mode (a fold
  with nowhere to land, silently dropped) is exactly the one gem's escape hatch then
  has to paper over.
- **Spine metrics.** cdx/cld reported 593 words / 0 TODOs (via `bob prose outline`);
  grk/mus reported 622 / 17 (raw file). [Lead-verified](#verified-state): the raw file
  holds 622 words and 17 TODO lines; the outline tool counts differently. Minor, but
  don't read the tool's zero-TODO as progress.

## About this report

**Date:** 2026-12-06 · **Lead consolidation** of five independent swarm reports (cdx,
cld, grk, mus, gem — all in this directory) plus the lead's own verification pass.

The lead stated the question as follows:

> The `sase_blog_from_album_to_v1` report recommends marking each `sase_blog_zettel`
> album record as **anchor**, **fold**, **later**, or **cut**. I was planning to change
> the `status` field's "Ready" choice to "Fold" and its "Draft" choice to "Anchor" — and
> then realized I'm not entirely sure why. What will I actually *do* with an anchor
> record, what will I do with a fold record, and how do those actions bring me closer
> to a completed blog post?

## Sources

- **The five swarm reports in this directory** (`__cdx`, `__cld`, `__grk`, `__mus`,
  `__gem`), each an independent same-day audit of the live vault. Distinctive
  contributions: cdx — the destination formula, anchor ≠ heading/good, the
  one-section trial, the `corpus-before-mechanism` scope caveat; cld — the word-budget
  arithmetic, host bookkeeping command, section-match pitfall, value-order and
  orphan-track notes; grk — the pairing analysis (the v1 report never named the
  mapping), the ladder-vs-fork trap, the no-schema fallback, the Doto/Ahrens
  grounding; mus — the two-exits framing, the "rename hides a workflow change"
  diagnosis, the failure-mode list; gem — the five fold moves, the escape hatch, the
  three-option comparison, the Kellogg/Bereiter–Scardamalia evidence, the drop-in
  YAML, and the carried figure.
- **Lead verification (2026-12-06):** `bob records show sase_blog_zettel -f json`
  (70/70 seed; draft/ready count 0; climb description verbatim); raw spine counts (622
  words, 17 TODO lines); bob-cli `docs/records.md` in the opened `bob-cli` checkout
  (`choice.set` cannot rename stored keys; `choice.remove` requires count = 0);
  audited read of
  `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md` (the
  triage definitions, the "use the existing statuses" sentence that left the pairing
  open, the 4,000–6,000-word target, the cut-rate heuristic, the energy order, the
  checkpoint); audited `roster:decisions` (no decision governs the blog album schema;
  `corpus-before-mechanism` and `handoffs-end-through-host-completion` are context).
- **External method evidence** (cited inside the individual reports; no new reading
  needed before triage): Doto, *A System for Writing* (finished in your library);
  Ahrens' translate-don't-copy; Kellogg (1988, 1990) and Bereiter & Scardamalia (1987)
  on separating planning from translating; Harvard's claim/evidence/analysis paragraph
  anatomy; UW–Madison on reverse outlining; Brysbaert (2019) on reading rate.
