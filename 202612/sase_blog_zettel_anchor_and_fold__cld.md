# Anchor and Fold: what each verdict makes you do, and how it finishes the SASE post

> **Research query:** I plan to change the `sase_blog_zettel` album's `status` choices,
> "Ready" → "Fold" and "Draft" → "Anchor", following the recommendation in
> `sase_blog_from_album_to_v1.md` to mark every card as anchor, fold, later, or cut.
> What will I actually do with an anchor record, what will I do with a fold record, and
> how do those actions bring me closer to a finished blog post?

## Bottom line

- **An anchor is a card that gets its own beat in the post.** That beat is about 100–300
  words, spoken straight into `sase_blog_contents.md` during the sitting for its
  section. It covers the pain, the SASE answer, one concrete episode, and one honest
  trade-off. Anchors are where your writing time goes.
- **A fold is a card that gets one to three sentences inside an anchor's beat.** That
  anchor is its *host*. A fold never gets a beat or a heading of its own, and it never
  gets its own writing session. You name its host during triage, and its sentence goes
  in while you dictate the host.
- **Neither one ever gets prose in the zettel.** Both end up `placed` once the spine
  covers them. The zettel is a talking point, not a manuscript.
- **Why this gets you to a finished post.** Triage turns a pile of 70 cards into a fixed
  amount of work: N anchor beats plus M fold sentences. That sets the post's length and
  the number of sittings. It also gives you a mechanical test for "v1 draft done": no
  card is still `seed`, `anchor`, or `fold`. The album's generated `[!records]` tally
  becomes your progress meter, with no new tooling.
- **Why you're renaming rather than adding.** Under the plan you adopted, `draft` and
  `ready` can never be used. They measured progress on prose written *inside the
  zettel*, and that drafting has moved to the spine. Renaming them changes what
  `status` answers. It used to answer "how mature is this card's own prose?" It will now
  answer "what is this card's job in the post, and is that job done?" That is the only
  question about a card that is still open. This is a sound design choice. Note, though,
  that the v1 report didn't prescribe it (see
  [what the report did and didn't say](#what-the-v1-report-did-and-didnt-say)).

## Why the rename is a real change, not a relabel

The album's status ladder came from the November "drafting in records" research. It made
`status` track **material maturity**, explicitly *not* inclusion: "maturity (`ready`) ≠
inclusion; cutting a ready record is fine." The ladder was:

| Status (today) | Exit criterion as written in the album schema | Where the work happened |
| --- | --- | --- |
| 🌱 Seed | "A title and a real one-sentence claim; no prose yet." | Capture |
| ✍️ Draft | "At least 150 unedited words in its Draft section." | **Inside the zettel** |
| ✅ Ready | "Revised, fact-checked against current SASE, and links resolved." | **Inside the zettel** |
| 📌 Placed | "Pasted into the article spine; from now on, edit the article." | Copy to spine |
| ⏭️ Later / ✂️ Cut | Parking. | — |

The December plan moves drafting from the card to the section: "draft directly in
`sase_blog_contents.md`, one section per sitting, by dictation, with the claims as
talking points." From then on, nothing will ever meet the Draft criterion (150 words in
the card) or the Ready criterion (a revised card). Those two values become dead states.
The record already shows how they got stuck. All 70 cards are still `seed`. Only one
card, `skills_should_be_procedural_memories` (~70 words), has a `## Draft` section. The
Wave 1 "draft or cut" tasks have rotted in Next/Ready since Nov 23.

That leaves one question per card that the album can still answer: **how much of the
post does this claim get?** Anchor, fold, later, and cut are the four answers. Placed
then means "that answer is now carried out in the spine." Reusing the two dead slots
keeps `status` as a single-question field with a forward path, so it doesn't turn into a
second field that sits beside a dead ladder.

What you give up, and why it's fine:

- **The per-card "fact-checked against HEAD" gate (old Ready).** Fact-checking moves to
  the section and the whole post. You drop `[VERIFY: …]` tags while dictating, and the
  agent lane checks terminology and mechanics against HEAD (v1 plan, Phase 5).
- **Telling anchors from folds after they're placed.** Once a card is `placed`, the
  album no longer remembers which kind it was. The spine still shows it, and the
  whole-read checkpoint judges prose anyway, not labels.

## What happens to each card

```mermaid
---
title: "What happens to a zettel after the rename?"
accTitle: "Zettel lifecycle with Anchor and Fold statuses"
accDescr: "A seed receives one triage verdict: anchor, fold, later, or cut. Anchors and folds both become placed during the section sitting that dictates their section. Later and cut park the card outside this post."
config:
  flowchart:
    rankSpacing: 30
    nodeSpacing: 14
    wrappingWidth: 200
---
flowchart TD
  SEED["`**Seed**<br/>Title plus one claim`"]
  TRIAGE{{"`**Triage verdict?**`"}}
  ANCHOR["`**Anchor**<br/>Own beat, 100–300 words`"]
  FOLD["`**Fold**<br/>1–3 sentences in a host`"]
  PARK["`**Later or Cut**<br/>Parked; leaves this post`"]
  PLACED["`**Placed**<br/>Prose lives in the spine`"]
  SEED -->|"one triage pass"| TRIAGE
  TRIAGE -->|"anchor"| ANCHOR
  TRIAGE -->|"fold"| FOLD
  TRIAGE -->|"later / cut"| PARK
  ANCHOR ==>|"section sitting<br/>dictates the beat"| PLACED
  FOLD -->|"same sitting,<br/>inside its host"| PLACED
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class ANCHOR,FOLD focus
  class PLACED outcome
  class PARK muted
```

_Each seed gets one verdict, made once. Anchors and folds are finished in the **same**
section sitting and both become Placed, while Later and Cut leave this post. The v1
draft exists when no card is Seed, Anchor, or Fold. The whole-read checkpoint may still
promote a fold or demote an anchor._
Rendered size: 771.3 × 740 px; fit 84.6%. Mermaid CLI `@mermaid-js/mermaid-cli@12.0.0`.

### Side by side

| | ⚓ Anchor | 📎 Fold | ⏭️ Later | ✂️ Cut |
| --- | --- | --- | --- | --- |
| **Space in the post** | Its own beat, ~100–300 words | 1–3 sentences (~15–50 words) in a host's beat, or a caption, aside, or docs link | 0 (a future post) | 0 |
| **Prep at triage** | Optionally note the one episode or screenshot you'll tell | **Name the host** (a dated Note) | Optionally name the future post | None |
| **When it's written** | Its own slot in its section's sitting | During the host's slot, in the same sitting | Never, in this post | Never |
| **Where prose lives** | The spine, never `## Draft` | The spine, never `## Draft` | — | — |
| **Done when** | Its beat exists in the spine → `placed` | Its sentence exists in the host's beat → `placed` | Already done | Already done |
| **Cost per card** | ~200 words, ~10 min of talking | ~35 words, ~1 min | 0 | 0 |

## What you do with an anchor record

**Deciding it (at triage).** Make a card an anchor when at least two of these are true:

1. **Only you could say it.** There's a specific episode, incident, number, or
   screenshot behind it. (This is the earlier cld report's tier-A test.)
2. **A skeptical reader would push back.** The claim needs an argument, not just a
   statement. The album's own `claim` field asks for "an assertion a reader could
   dispute," and anchors are the cards where that dispute gets answered.
3. **The post's promise rests on it.** Your intro summary promises "why I built SASE,
   … what it can do, and why it still isn't ready." Take the card out, and does a
   section lose its reason to exist?
4. **Other cards lean on it.** If two or three cards would naturally fold into it, it is
   a host, and hosts are anchors.

The v1 report's nine consensus anchors are a pre-decided starting set. You highlighted
them, and your cancelled `^highlight-records` task listed them under "mark … as anchors
right away": `sase_is_a_meta_harness`, `mayor_vs_cockpit`, `why_a_tui`,
`research_swarms`, `sase_is_too_complex`, `ai_slop`, `tree_shaker_not_a_jelly_maker`,
`out_of_tokens`, and `swes_only_build_factories_now`.

**Before the sitting (optional, ~1 min per anchor).** Add a dated Note with the proof
you plan to tell. Some already exist in `sase_blog.md` `## Notes` / `## Screenshots`:
the Claude-outage retries shot (`20260616_140429.png`), the `%wait` example
(`20260616_115015.png`), the alternations example (`20260619_214831.png`), the stash
examples, and the agent that read four plans through `sase artifact read`. If you can't
name *any* proof for an anchor, that's a strong hint it should be a fold.

**During the sitting.** Open the spine at the section, with the section's track page in a
split pane as a teleprompter (each `tracks/section/<sec>.md` already renders every claim
in that section). For each anchor, speak one beat:

1. the lived pain;
2. the SASE answer, which is the claim;
3. the one concrete episode or screenshot;
4. one honest trade-off or sharp edge.

Weave in the anchor's folds as you go (next section). Don't stop to look things up;
drop `[VERIFY: …]` tags instead.

**After.** Set `status: placed`. From then on the article is the authority for that
wording, and you never go back to edit the zettel. (The current Placed description
already says this.)

**What an anchor is *not*:** it is not an invitation to open the zettel and write a
`## Draft`. That move is exactly what the old Draft status asked for, and it produced
almost nothing in three weeks.

## What you do with a fold record

**Deciding it (at triage).** Make a card a fold when:

- you can say it in one breath;
- it *strengthens a sibling* claim: a mechanism, an example, a detail, or a consequence
  of a bigger idea;
- **there is an obvious host.** If you can't name a host, the card is really an anchor
  (it stands alone), `later` (it needs its own post), or `cut`.

The album already contains hints about hosts. For example,
`plan_gates_have_five_outcomes` has a Note reading "Builds off of
[[a_gate_is_an_or_of_ands]]!", and `subagents_are_not_enough` reads as a sub-point of
the turn/session vocabulary.

**The one piece of bookkeeping a fold needs: its host.** Record it in the same command
that sets the verdict. Once the rename lands, the shape is:

```bash
bob records update zettel plan_gates_have_five_outcomes \
  --set status=fold \
  --note "Folds into [[sase_blog_zettel/a_gate_is_an_or_of_ands]]"
```

(I dry-ran this command shape with an existing value, `status=later`. It edits the
field, appends the dated Note, and refreshes the `[!records]` tally. I wrote nothing to
the vault.)

Then, in the spine, **move the fold's `→` line directly under its host's `→` line.** The
spine owns order. The fold's position follows its host, not its own `section` value. If
the host lives in a *different* section, also change the fold's `section` to match the
host. Otherwise the fold won't show up on the track page you use as a teleprompter in
the host's sitting.

**During the sitting.** When you speak the host's beat, say the fold's claim as a
sentence or clause. Other good containers for a fold are a list item, a parenthetical,
a screenshot caption, a footnote, or a link to the sase.sh concept page. Linking out is
legitimate because the essay accompanies the July post and the docs instead of
replacing them. A fold never gets its own heading or its own beat.

**After.** Set `status: placed` in the same close-out step as its host.

**Why folds matter so much.** They let a card *ship* without costing a beat. About a
third to half of the album can land as edited sentences. The v1 report says "roughly a
third"; gem's earlier triage map had 21 folds out of 65. That makes folding the main
lever for keeping 70 cards inside a 4,000–6,000-word post without cutting ideas you
like.

## Worked example: the Gates section

This is one plausible triage, to show the mechanics; the verdicts are yours to make. The
section has five cards. Three were added on Dec 5 and **aren't linked from the spine
yet**: `a_gate_is_an_or_of_ands`, `gate_answers_carry_inputs`, and
`plan_gates_have_five_outcomes`. (`areas_of_responsibility`, from Dec 6, is the fourth
card the spine doesn't link.)

| Card | Verdict | Why |
| --- | --- | --- |
| `plan_mode_is_a_gate` | ⚓ anchor | Every reader knows plan mode, which makes it the hook. The claim, "one instance of a deeper primitive," is disputable and only you have lived it. |
| `a_gate_never_blocks_an_agent` | 📎 fold → `plan_mode_is_a_gate` | One sentence: creating a gate ends the turn, and the host owns the wait. The wording needs a check against current handoff semantics (the v1 report's Phase 5 note on `decisions:handoffs-end-through-host-completion`). |
| `a_gate_is_an_or_of_ands` | 📎 fold → `plan_mode_is_a_gate` | One sentence of anatomy. |
| `plan_gates_have_five_outcomes` | 📎 fold → `plan_mode_is_a_gate` | The formula `(accept AND commit) OR reject OR feedback` as an inline example. |
| `gate_answers_carry_inputs` | 📎 fold → `plan_mode_is_a_gate` | One clause ("…and answers can carry inputs, like a plan's coder options"). |

After triage, the spine lists the anchor followed by its four folds. When you open the
sitting, the outline you speak from looks like this. It is a prompt for talking, not
prose to paste:

```text
### 1.5 Gates                              (target ≈ 200 + 4×35 ≈ 340 words)
⚓ plan_mode_is_a_gate
   pain ........ what plan mode in a single CLI couldn't do for me
   claim ....... plan mode is one instance of a deeper primitive
   📎 one sentence: a gate ends the turn; the host owns the wait
   📎 one sentence + formula: OR of ANDs → a plan gate's five answers
   📎 one clause: answers carry inputs (coder options, decisions)
   proof ....... one real plan-gate screenshot or episode
   trade-off ... what is still janky about gates
```

That is a single small slot in one sitting. Without the verdicts, the same five cards
look like five mini-essays (5 × 150+ words at the old Draft bar). With them, it's one
beat and four sentences. The anchor-to-fold ratio also tells you something about
structure: a section with one anchor probably reads best as a single paragraph or two,
not as a sub-heading with its own sub-sub-headings.

## How the verdicts get you to a finished post

### 1. A pile becomes a budget

Here's what the 70 cards produce at representative mixes. Assumptions: an anchor beat is
~200 words; a fold is ~35 words; connective tissue is ~14 section openers and
transitions at ~40 words each plus a ~300-word intro (≈ 860). Reading time uses ~238
words per minute, a meta-analytic average for silent reading of non-fiction (Brysbaert,
2019).

| Mix (of 70) | ⚓ | 📎 | ⏭️/✂️ | Card prose | + glue | ≈ Total | ≈ Read time |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Lean essay | 15 | 30 | 25 | 4,050 | 860 | **~4,900** | ~21 min |
| Middle | 20 | 30 | 20 | 5,050 | 860 | **~5,900** | ~25 min |
| Everything-as-anchor-ish | 28 | 25 | 17 | 6,475 | 860 | **~7,300** | ~31 min |

The **anchor count is the length dial**: each anchor costs about as much as six folds.
The v1 report's 4,000–6,000-word target means roughly **11–21 anchors** (with 25–30
folds), so about 50 cards must end up as folds, later, or cut. That's why "start lean (~15–20) and let the
checkpoint promote" is the right default: promoting a fold later costs one more beat,
while demoting an anchor costs cutting prose you've already written.

### 2. A budget becomes a fixed number of sittings

My rough estimate is that a 25-minute 🍅 of dictation covers 2–3 anchor beats plus their
folds. At 15–20 anchors, that's about **6–9 🍅 of drafting**, which fits inside the v1
report's 8–12 sittings once the whole-read checkpoint and "How I use SASE" are added.
Before triage the job has no size. After triage it is a count you can schedule.

### 3. Each sitting gets a ready-made agenda

The album's **"🧭 By section"** Base view already hides `cut` and `later` and groups by
section. Once statuses are anchor/fold, that view *is* the drafting agenda: per section,
the beats to speak and the sentences to weave in. (Optionally, add
`note.status != "placed"` to that view's filter so it shows only the work that remains.)
The track page for the section is the teleprompter.

### 4. "Done" becomes mechanical

The v1 draft is complete when every card is `placed`, `later`, or `cut`. That is the
project outcome the v1 report recommended ("place, later, or cut every card"). The
generated tally on `sase_blog_zettel.md` reads `70 zettels · 🌱 70 seed` today. After
triage it will read something like `⚓ 18 anchor · 📎 30 fold · ⏭️ 15 later · ✂️ 7 cut`.
Over the sittings it drains into `📌 placed`. You can see progress at a glance without
opening the spine.

### 5. The post's shape falls out of triage

Count anchors per section, and the heading question (15 headings versus about 8
chapters) settles itself with data:

- **zero anchors:** the section becomes a paragraph inside its parent, or merges into a
  sibling. Agent CLIs (4 cards) and Memory (3 cards) are likely candidates, depending on
  your verdicts.
- **one anchor:** one or two paragraphs under a plain heading;
- **three or more anchors:** the section earns sub-structure, but check it against the
  length dial.

### 6. Both known failure loops get closed

- **Per-card drafting.** The Draft status set a 150-word bar inside the card, and that
  bar is what sat empty. The v1 report cites 47 `sase_blog` Pomodoros and zero completed
  "draft or cut" tasks. Removing the status removes the temptation.
- **Capture creep.** The album grew from 65 to 70 cards *after* the "freeze" report, and
  open tasks add more: the TUI section, "Decks, Cards, and Blocks", "Interfaces", and the
  managed-agent record. With verdicts in place, every new idea must arrive with one, and
  the default is **fold**. In other words, it becomes a dated Note on an existing host,
  so it doesn't grow the post. Only an idea that beats an existing anchor gets a new
  record (the v1 plan's one-in, one-out freeze and its "capture door").

## What the v1 report did and didn't say

The consolidated report defined the four verdicts and then said "Use the existing
statuses; `placed` is set as prose lands, not before." That sentence clearly covers
`later`, `cut`, and `placed`. It **didn't say where anchor and fold should be
recorded**, and the earlier swarm reports it consolidated disagreed:

- the earlier **cld** report: mark tiers on the spine's `→` lines and "don't add a `tier`
  field to the album schema";
- **gem**: mark letters in Highlights and update only `later`/`cut` in the album;
- **grk**: keep a scratch list. It called the existing status vocabulary "the right
  bookkeeping **after** prose exists."

Your rename is a fourth option, and in my view the best of them:

- **It adds nothing.** No new field; two values that can no longer be used get replaced.
  That answers the earlier "don't add a tier field" concern, which was about adding
  schema before writing.
- **It's durable.** Spine marks and Highlights letters aren't counted, queried, or shown
  in the tally or Base views. Statuses are.
- **It's free to migrate.** All 70 cards are `seed`, so renaming the *keys* (`draft` →
  `anchor`, `ready` → `fold`) touches zero records.
- **It preserves the November division of labour.** The spine still owns order,
  transitions, and the anchor/fold nesting. The album owns each card's fate.

## Making the rename

The value block might look like this (the labels and descriptions are suggestions):

```yaml
status:
  required: true
  values:
    seed:
      label: 🌱 Seed
      description: A title and a real one-sentence claim; not yet triaged.
    anchor:
      label: ⚓ Anchor
      description: Earns its own beat (~100–300 words) in the post; dictated into the spine, never drafted here.
    fold:
      label: 📎 Fold
      description: Earns 1–3 sentences inside a host anchor's beat; name the host in a Note.
    placed:
      label: 📌 Placed
      description: Covered by prose in the spine; from now on, edit the article, not this zettel.
    later:
      label: ⏭️ Later
      description: Kept for a future post, not this one.
    cut:
      label: ✂️ Cut
      description: Dropped from this post, but kept on record.
  description: Triage each seed once into Anchor, Fold, Later, or Cut; Anchor and Fold become Placed when a section sitting covers them. The v1 draft is done when no zettel is Seed, Anchor, or Fold.
```

Notes:

- **Rename the keys, not just the labels.** If you keep `draft`/`ready` as keys, then
  `--set status=draft` would mean "anchor", along with every Dataview query and `bob`
  command. Since no record uses those keys, renaming costs nothing.
- **Keep the value order** `seed, anchor, fold, placed, later, cut`. The generated track
  pages chain prev/next in declaration order.
- **Make the edit through the guarded path** (`bob albums update sase_blog_zettel -d -i
  <envelope>` to preview, then apply) or edit by hand and then run `bob albums sync`.
  Afterwards, check that `tracks/status/draft.md` and `tracks/status/ready.md` don't
  linger as orphans. I didn't verify whether sync prunes stale track pages, because that
  would have meant writing to the vault.
- **Update the words that encode the old model.** The `sase_blog_drafts#^prj` outcome
  reads "Cut or draft all records", which names a status that will no longer exist; the
  v1 report's replacement is "Place, later, or cut every card." The `^v1-draft` task's
  dependency should point at whatever carries that outcome. (`^plan-sase-blog-drafts` is
  already cancelled and waiting on `bob#^fix-project-cancel` to remove the 35-task
  chain.)
- **There's no "edit" verdict.** Your cancelled `^highlight-records` task said
  "anchor/fold/cut/edit". If a claim's wording is wrong, fix the `claim` during triage.
  That's an edit, not a status.

## Pitfalls to watch

1. **Anchor inflation.** If everything is an anchor, you're back to 70 mini-essays.
   Start at about 15–20. Use the v1 report's cut-rate check: under ~10% `later`/`cut`
   means the bar is too soft, and over ~50% means it's too harsh.
2. **Homeless folds.** A fold with no named host has nowhere to go during a sitting and
   gets silently dropped. Name the host at triage, or change the verdict.
3. **A fold filed in a different section from its host.** It won't appear on the host's
   track page. Move its `section` to match the host.
4. **Placing too early.** `placed` means prose in the spine covers the card. It doesn't
   mean "I put its link under a heading."
5. **Treating verdicts as final.** The whole-read checkpoint, after about four sittings,
   is the planned moment to promote folds or demote anchors with real word counts
   (`bob prose outline sase_blog_contents` already prints per-section word counts). Don't
   re-triage mid-sitting.

## Sources

**Date:** 2026-12-06. Read-only inspection of the Bob vault. The only command run
against it was a `bob records update … -d` dry run, and `git status` confirmed nothing
was written.

- **The v1 research (research sidecar):**
  `202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md` (canonical: the
  anchor/fold/later/cut definitions, the "use the existing statuses" sentence, the
  section-sitting recipe, the cut-rate heuristic, the 4,000–6,000-word target), plus the
  earlier swarm's per-researcher reports in that directory, read for how they proposed
  recording tiers (cld: spine marks, no tier field; gem: Highlights letters; grk:
  scratch list).
- **The November status design:** `ref/chat/sase_blog_drafting_in_records` (vault
  source markdown). It is the origin of the seed → draft → ready → placed ladder and of
  "status tracks material maturity … maturity (`ready`) ≠ inclusion."
- **Live vault, 2026-12-06:** `sase_blog_zettel.md` (the schema and its 70-record tally,
  all `seed`); `sase_blog_zettel.base` (the "🧭 By section" view filters); track pages
  under `sase_blog_zettel/tracks/`; per-section counts and `created` dates from record
  frontmatter (5 cards created after the v1 report); the `## Draft` scan (1 record); the
  spine link diff (66 of 70 linked; missing `a_gate_is_an_or_of_ands`,
  `gate_answers_carry_inputs`, `plan_gates_have_five_outcomes`,
  `areas_of_responsibility`); `sase_blog_contents.md` (`bob prose outline`: 593 words);
  `sase_blog.md` (the cancelled `^highlight-records` task with its nine-anchor list, the
  new record tasks, and screenshot notes); and `sase_blog_drafts.md` (35 blocked tasks,
  outcome "Cut or draft all records").
- **Your highlights** on `ref/chat/sase_blog_from_album_to_v1`: the anchor/fold
  definition, the nine consensus anchors, and the energy-first section order.
- **CLI help:** `bob records update --help`, `bob albums update --help`, and
  `bob prose --help`.
- **Reading rate:** Brysbaert, M. (2019). "How many words do we read per minute? A
  review and meta-analysis of reading rate." *Journal of Memory and Language*, 109,
  104047. About 238 wpm for silent reading of non-fiction.
- **SASE memory (audited reads):** `obsidian.md` (vault conventions) and
  `roster:decisions`. No decision governs blog-album schema;
  `decisions:corpus-before-mechanism` is the background licence for "no new tooling
  before the corpus needs it," which the rename respects.
