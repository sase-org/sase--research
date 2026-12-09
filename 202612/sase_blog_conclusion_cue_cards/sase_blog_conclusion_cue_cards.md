# Conclusion cue cards: one visible bullet per close record, and how to write the section

> **Research query:** The generated `close.md` track for the blog post's "Conclusion" section is useful but cluttered with unhelpful agent notes. What is the best way to implement an epic, with all `xlarge` phases, that adds `#hide` to every old note bullet except the fold/anchor lines, moves carry links onto the anchor line, and leaves each close record exactly one visible fold/anchor bullet holding its links and solid guidance on how the record fits the Conclusion, with the research report itself giving deeper guidance on writing the section? Critique the plan (is it a good idea, would a different approach be better), clearly call out any justified requirement changes, and end with a recommended solution.

![Infographic summarizing the recommendation to build: clear the close track from 16 visible notes to 5 cue cards with 21 notes hidden rather than deleted, absorb the author's notes and proposed wording first, land the Conclusion in three beats (factories, tree shaker, out of tokens) in about 350-550 words, and run two medium phases on @xlarge models (guidance, then review on a different provider)](sase_blog_conclusion_cue_cards_infographic.png)

## Bottom line

**Verdict: BUILD — with two load-bearing adjustments.**

All four researchers and the lead agree the cleanup is right and should happen now,
before the Conclusion dictation sitting that the next-steps plan schedules for
**Thu Dec 10**. The track is Bryan's teleprompter for that sitting, and today it reads
like an audit log written for other agents ("Per the accepted 2026-12-07 Rec",
"stale carry", "integration phase"). One visible cue card per record, history hidden
rather than deleted, is the correct fix.

Two parts of the request as written should change, and all four reports (including
the one that nominally complied) support the change:

1. **Interpret "all xlarge phases" as the model, not the size.** In SASE,
   `size: xlarge` means the worker is expected to author its own epic plan
   (`sase_sizes.md`, verified by the lead; only `large`/`xlarge` receive `#plan`).
   Literal all-`xlarge` phases on a five-file note edit means nested planning gates
   that will very likely miss the Dec 10 sitting. The Dec 8 anchor-fold-cut epic
   (`plan:202612/sase_blog_anchor_fold_cut.md`) already set this precedent: it met the
   same "xlarge" wording with `size: medium` + `model: '@xlarge'`. Recommend the same
   here: **a [two-phase epic](#implementation-spec-for-the-planner), both
   `size: medium`, both `model: '@xlarge'`**, which buys the strongest model thinking
   hard without nested plan gates. Governing decisions for the planner to cite:
   `decisions:size-alias-effort-ladder`, `decisions:corpus-before-mechanism`.
2. **"Hide all old bullets" must not silently bury Bryan's own notes or undecided
   choices.** Two of the sixteen visible roots are Bryan's (the 2026-11-21 monorepo
   link pointer and the 2026-11-22 "With a different name than SASE?" question), and
   three records carry `PROPOSED CLAIM` bullets that are decisions, not history. The
   cue card must absorb their content before the originals are hidden (details in
   [adjustments A2 and A3](#adjusted-requirements)).

## Adjusted requirements

Each change to the request is called out below.

| # | Requested | Adjusted to | Why |
| --- | --- | --- | --- |
| A1 | Epic with all `xlarge` phases | Epic with **two `medium` phases on `model: '@xlarge'`** (guidance → review, serial; review on a different provider) | `size: xlarge` nests planning gates and misses the Dec 10 sitting; `@xlarge` is what "xlarge" actually buys. Dec 8 precedent. |
| A2 | `#hide` all old bullets except fold/anchor lines | Same end state, but **absorb Bryan's two notes and each PROPOSED CLAIM's operative wording into the cue card first**, then hide the originals | Agents must not bury the author's voice or an undecided choice; the card must be self-sufficient for drafting |
| A3 | Reduce the fold/anchor line to mark + links + guidance | **Append a new dated cue card bullet via `bob records update -n`, then `#hide` the old verdict bullet** (raw edits = appending ` #hide` tokens only) | No CLI can edit an existing bullet; appending keeps honest timestamps and the rationale trail |
| A4 | Carry links move to the anchor line | Same; carry-less anchors say "Carries: none." explicitly | Prevents future reconcile passes from re-adding separate carry bullets |
| A5 | "Solid guidance" per record | Guidance = **job in the arc, the 2–3 moves to make, what to skip because another section owns it, any decision to make first, and the operative spoken wording — ≤ 120 words, no agent-provenance jargon** | Fit is relational; overlap with the intro, §4, and §5 is the main risk; a long bullet is clutter again |
| A6 | (implicit: hide every bullet) | `#hide` goes on the **root** only; subtrees ride along. Exact lowercase token on the marker line. Expected end state is checkable ([see acceptance](#acceptance)) | That is bob's actual contract; tagging children is wasted diff |
| A7 | (none) | **Pilot, then decide rollout.** After the Dec 10 sitting, decide whether to apply the format to the other section tracks and add a "one live agent bullet per record; hide what you supersede" rule to the album note | `decisions:corpus-before-mechanism`: prove the format on the section written first. The clutter came from an append-only habit; without the rule, the fact-check pass re-clutters the tracks |
| A8 | (none) | **Out of scope, stated in the plan:** no `status`/`section`/`claim:` edits, no spine edits, no article prose, no hand edits to `tracks/section/close.md`, no bob-cli feature work, no other sections | This is a teleprompter pass, not a re-triage; verdicts are inputs, not questions |

## Facts verified

The lead re-checked the starred (★) items on 2026-12-09.

| Fact | Evidence |
| --- | --- |
| ★ Close section = 5 records: 3 anchors (`swes_only_build_factories_now`, `tree_shaker_not_a_jelly_maker`, `out_of_tokens`), 2 folds into the factory anchor (`monorepo_tools_are_trending`, `recursive_sase_improvement`) | `tracks/section/close.md` |
| ★ 21 note roots: 16 visible, 5 hidden (the Dec 7 🤖 Recs). Two visible roots are Bryan's own notes. | track + record files |
| ★ Spine `## 6. Conclusion` is `TODO`; its link tree already orders factories (+ both folds) → tree shaker → out of tokens | `sase_blog_contents.md` |
| ★ Live task `^enrich-conclusion` (`[/]`, "Enrich conclusion records with a single non-hidden bullet!") is the home for this work | `sase_blog_v1_draft.md:19` |
| ★ `xlarge` = "rare; worker will author an epic plan"; only `large`/`xlarge` get `#plan`; tales must be ≤ `medium` | `sase_sizes.md` (memory) |
| `#hide` is exact lowercase, on the bullet's marker line, hides the whole indented subtree, one root = one hidden-note count; checkboxes/`#task` lines are protected | bob-cli `docs/records.md`, renderer + tests (cdx, grk, mus) |
| `bob records update -n` can only **append** notes; no CLI exists to tag an existing bullet with `#hide`, and `bob capture` refuses `#hide` | all four reports |
| The close track is a generated projection; `bob albums sync` owns it; never hand-edit it | all four; bob's `decisions:album-tracks-are-stored-projections` (cdx) |
| Polls conflict: the `out_of_tokens` claim still promises `type:poll` issues; the accepted Rec says no polls; `sase_blog_launch.md` still has a "create polls" rider; GitHub has no poll issue type and **Discussions is off** on sase-org/sase | cld (verified via `gh repo view`), grk, mus |
| The monorepo receipts are `wc -l` counts (~19.2K commits, ~4.4M + 0.75M lines) and self-flagged `[VERIFY on publish]` | record file; mus |
| Dec 8 precedent: the anchor-fold-cut epic ran `medium` + `@xlarge` against the same "xlarge" wording, explicitly to avoid ~10 nested planning gates | `plan:202612/sase_blog_anchor_fold_cut.md` (cld, grk, mus) |

No researcher found a fact that contradicts another's; the
[disagreements below](#where-the-researchers-disagreed-and-the-resolutions) are
judgment calls, resolved by the lead.

## Where the researchers disagreed and the resolutions

1. **Vehicle and size.** cdx kept three literal `xlarge` phases "honoring the
   request"; cld proposed two `medium` phases on `@xlarge`; grk preferred one `medium`
   tale on `@xlarge` (epic only if a review gate is wanted); mus proposed one `small`
   task or an epic of `small` phases. **Resolution:** the user asked for an epic, so
   propose an epic — **two serial phases (`guidance`, then `review`), both
   `size: medium`, `model: '@xlarge'`**, with the review phase pinned to a different
   `@xlarge` provider than the one phase 1 actually ran on, so the reviewer is not
   anchored on the author. This keeps cld's independent review (the review is what
   catches agent-speak, which is the reported problem) while honoring grk/mus's
   one-work-unit rule: the five records share one sitting and one arc, so one author
   writes all five cue cards. Do **not** run one phase per record — five independent
   writers each produce "this is the emotional climax."
2. **Beat order.** cld recommends Tree Shaker first (look back → thesis → ask);
   cdx, grk, and mus keep the spine's order (thesis → tree shaker → ask). mus's
   counterargument is decisive: opening with self-deprecation spends the reader's
   last-attention dip on apology instead of the one idea the post wants remembered.
   **Resolution: keep the spine order as the default** (it is also already accepted
   in `sase_blog_contents.md`, so it causes no churn). The recursive fold ends beat 1
   and hands off to beat 3; tree shaker sits between as the palate cleanser. Expose
   the choice as a [plan decision](#plan-decisions-to-expose) (`close_order`, default
   `spine_order`).
3. **Bryan's two notes.** cld: keep them visible and let the guidance answer them;
   grk/mus: absorb their content into the cue card, then hide; cdx: hide per request.
   **Resolution: absorb-and-hide** — it is the only option that both reaches the
   requested end state (exactly one visible note per record) and preserves Bryan's
   voice and open questions on the page he writes from. Expose as plan decision
   (`human_notes`, default `absorb_and_hide`, alternative `keep_visible`).
4. **Edit mechanics.** cld: append a fresh dated cue card with
   `bob records update -n`, then raw-edit only to add ` #hide` tokens to old roots;
   grk/cdx: a guarded surgical rewrite of the five `## Notes` sections is acceptable.
   **Resolution: append-and-hide as the default** — honest timestamps (no Dec 8 date
   on Dec 10 text), the new content goes through the guarded CLI write, and raw vault
   edits are limited to appending one token per old root. Plan decision
   (`rewrite_mode`, default `append_and_hide`).
5. **`claim:` fields.** cdx wanted claim reconciliation inside this cleanup; cld,
   grk, and mus all say don't touch `claim:` (the marking epic's "PROPOSED CLAIM,
   don't overwrite" convention). **Resolution: no `claim:` edits in this pass.**
   cdx's underlying concern is real — the track still quotes the stale polls promise
   above a cue card that says no polls — so every cue card whose record has a
   PROPOSED CLAIM must embed the operative spoken wording and the reader instruction
   is "speak the card, not the quoted claim." Claim rewrites happen when Bryan
   dictates (or in a later explicit pass), never silently by an agent.
6. **"Carries: none" on carry-less anchors.** cdx: omit (process noise); cld: state
   it explicitly. **Resolution: state it** — two words of insurance. The vault's own
   history shows reconcile passes re-add separate "Carries:" bullets when the anchor
   line is silent (the 2026-12-09 tree-shaker note is the proof).

[The claim-and-cue-card diagram](#figure-claim-and-cue-card) traces how the track can
show an untouched, possibly stale claim alongside the dictation-guiding cue card, with
claim rewrites deferred to dictation or a later explicit pass.

<div id="figure-claim-and-cue-card">

```mermaid
---
title: "Proposed cleanup: why does the old claim remain?"
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 16
    wrappingWidth: 190
---
flowchart TB
  subgraph RECORD["Source record: proposed cleanup"]
    CLAIM["`**Claim field**<br/>Preserved during cleanup`"]
    CARD["`**New cue card**<br/>Operative spoken wording`"]
  end
  subgraph TRACK["Generated section track"]
    QUOTE["`**Quoted claim**<br/>May remain stale`"]
    GUIDE["`**Visible cue card**<br/>Guides the author's words`"]
  end
  AUTHOR["`**Author dictates**<br/>Claim may change then or later`"]
  CLAIM -->|"appears as"| QUOTE
  CARD -.->|"would appear as"| GUIDE
  GUIDE -.->|"would guide"| AUTHOR
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class CLAIM,QUOTE muted
  class CARD,GUIDE focus
  class AUTHOR outcome
  class CARD,GUIDE,AUTHOR proposed
  style RECORD fill:none,stroke:#6B7280
  style TRACK fill:none,stroke:#3B78C2
```

_The cleanup leaves claim fields untouched; the cue card guides dictation, and claim rewrites wait for dictation or a later explicit pass._

</div>

## Implementation spec for the planner

**Scope.** The five record files
`~/bob/sase_blog_zettel/{swes_only_build_factories_now,monorepo_tools_are_trending,recursive_sase_improvement,tree_shaker_not_a_jelly_maker,out_of_tokens}.md`,
then one `bob albums sync`. Home the work under the live `^enrich-conclusion` task in
`sase_blog_v1_draft.md` rather than opening a competing thread.

**Phase 1 — `guidance` (`size: medium`, `model: '@xlarge'`).** Per record:

1. Draft the cue card starting from the [five drafts below](#the-five-cue-cards);
   verify every fact it cites (Discussions off, decision-record count, intro stats,
   launch-task text) before writing it.
2. Append it with `bob records update sase_blog_zettel <stem> -n '<bullet>' -d`,
   review the dry run, then write. Do the CLI appends **before** the raw edits, and
   read bob's `docs/records.md` lock/commit behavior before mixing the two.
3. Raw-edit each old root bullet to append ` #hide` (exact lowercase token on the
   marker line): the old ⚓/📎 verdict, PROPOSED CLAIMs (after their wording is on
   the card), receipts, VCS audits, stale-carry essays, separate "Carries:" bullets,
   and — per the `human_notes` decision — Bryan's two notes once absorbed. Never tag
   a checkbox or `#task` line. Keep receipts on disk, hidden: they are `[VERIFY on
   publish]` material for the fact-check pass, not sitting material.
4. Run `bob albums sync -d`, review the diff (5 records + regenerated projections,
   nothing else), then `bob albums sync`, `bob albums check`, `bob records check`.
   Confirm `git -C ~/bob status` is clean afterwards.

**Phase 2 — `review` (`size: medium`, `model: '@xlarge'` pinned to a different
provider than phase 1's actual model).** Read **only the regenerated track**, the way
Bryan will at the sitting. Rubric per card: (1) states its beat position; (2) links
correct (fold → host; anchor carries match the folds' own verdicts); (3) "skip"
clause prevents [overlap with the intro, §4, and §5](#section-ownership); (4) any open
decision is stated, not resolved; (5) ≤ 120 words; (6) no agent-provenance jargon —
banned: "Per the accepted Rec", plan-decision IDs, "whole-read", "demotion dial",
"survives dictation", "integration phase", "stale carry"; (7) every cited fact checks
out. Fix in place (same-day agent text), re-sync.

### Plan decisions to expose

With their defaults:

- `close_order` = `spine_order` (default) | `shaker_first`
- `human_notes` = `absorb_and_hide` (default) | `keep_visible`
- `rewrite_mode` = `append_and_hide` (default) | `edit_in_place`

### Acceptance

Each close record renders exactly one visible agent bullet (the new
cue card) and zero visible children; with `absorb_and_hide`, the track lede reports
**21 hidden notes** (16 new roots + the 5 already-hidden Recs) and 5 visible bullets;
with `keep_visible`, 19 hidden / 7 visible. Fold → host and anchor-carry edges agree
in both directions. No `#task`/checkbox line hidden. No other section's track changed
beyond expected projections. `bob albums check` / `bob records check` clean. A repeat
sync produces no further changes. History recoverable: nothing deleted, only hidden.

### Follow-ups for the plan

These are not separate beads from this swarm:

1. Update or cancel the `^polls-preview` rider in `sase_blog_launch.md` ("Create the
   conclusion's polls as type:poll GitHub issues") so the launch plan and the post
   agree — the cue card surfaces the decision; Bryan makes it.
2. After the sitting: decide rollout to the other section tracks (`not_ready.md` is
   sitting 2 and shows the same disease) and the album-note rule (A7).
3. Only if rollout happens: consider a `bob records update --hide-note <timestamp>`
   verb so the next pass needs no raw edits. Fourteen tokens today do not justify new
   CLI surface (`decisions:corpus-before-mechanism`).

## The five cue cards

These are the drafts the epic starts from. Spine order assumed. Dates will be the
worker's write-minute. Each is one bullet; the bold labels are inline text, not child
bullets.

### `swes_only_build_factories_now` (⚓, beat 1 — the landing)

> ⚓ Anchor · Conclusion beat 1 of 3, the landing · Carries:
> [[sase_blog_zettel/monorepo_tools_are_trending|Monorepo Tools are Trending]],
> [[sase_blog_zettel/recursive_sase_improvement|Recursive SASE Improvement]] —
> **Job:** the post's thesis and the answer to the intro's pride paragraph: the job
> you were proud of has narrowed to building the factory. **Say:** the strong claim
> once ("Building the software factory is the ONLY job left for us"), its honest cost
> immediately, one sentence answering the obvious objection (someone still reviews,
> debugs, and talks to users — those become parts of the factory), then the monorepo
> fold as lived cost and the recursive fold as the kicker. **Skip:** redefining the
> factory (the intro owns it), feature lists, speedup multipliers, any Not-ready
> recap. ~200–280 words, folds included.

### `monorepo_tools_are_trending` (📎 → factories, inside beat 1)

> 📎 Fold → [[sase_blog_zettel/swes_only_build_factories_now|SWEs Only Build
> Factories Now]] · 2–3 sentences right after the thesis — **Job:** give the thesis
> its cost with first-person proof, not a tools forecast. **Say:** agent-written code
> took a one-person project to monorepo scale in under a year, so build VCS-agnostic
> and plan for scale from day one (your 2026-12-08 annotation). Point back to the
> intro's commit/line counts instead of re-quoting figures; receipts are hidden below
> (`wc -l` — re-measure with a real LOC tool before quoting any number). References
> your 2026-11-21 note asks to link:
> [[done/sase_blog_done#^monorepo-tools-zettel]]. **Skip:** the market forecast and
> §4's complexity confession.

### `recursive_sase_improvement` (📎 → factories, the kicker ending beat 1)

> 📎 Fold → [[sase_blog_zettel/swes_only_build_factories_now|SWEs Only Build
> Factories Now]] · the last sentence of beat 1, handing off to the closing ask —
> **Job:** one aphorism tied to an outward outcome. **Say:** "SASE's purpose is to
> build the next SASE." Cut it while dictating if no outward outcome survives.
> **Decide first:** your open 2026-11-22 question — if you tease a rename or rewrite,
> do it here or in §4's opener, not both. **Skip:** the phrase "recursive
> self-improvement" (readers will hear an AI-takeoff claim).

### `tree_shaker_not_a_jelly_maker` (⚓, beat 2 — the tone card)

> ⚓ Anchor · Conclusion beat 2 of 3, the palate cleanser between thesis and ask ·
> Carries: none. — **Job:** permission to borrow: a year of tree-shaking, here's some
> jelly, take the ideas without adopting the tool. **Say:** the jelly metaphor in
> your voice with a half-sentence gloss (it isn't a common idiom), in the past tense
> — the reader has just eaten it. Use the proposed wording that drops "(or even
> individual use)": you use SASE daily and the intro says "~1 user". **Skip:**
> re-arguing readiness (§4 owns "might never be ready") and any second apology — be
> humble about the product, confident about the ideas. ~80–150 words.

### `out_of_tokens` (⚓, beat 3 — the last words)

> ⚓ Anchor · Conclusion beat 3 of 3, the post's last words · Carries: none. —
> **Job:** one ask a reader can act on in a minute, then a final line that answers
> the intro. **Decide first:** the ask's venue — `type:poll` issues are not a GitHub
> feature and Discussions is off on sase-org/sase; recommended: one GitHub issue
> naming the design decision you think I got most wrong (consider aiming it at the 32
> public decision records). **Say:** what "out of time, money, and tokens" means now
> (paused? maintenance-only? still your daily driver?) so the post doesn't read as
> abandoned; keep break / steal the ideas / shape v2 as color. **Skip:** dollar
> figures and re-listing Future Work. [VERIFY on publish: repo public, issues on;
> update `^polls-preview` in sase_blog_launch so plan and post agree.]

## Section-level brief for writing the Conclusion

The cue cards are per-record. What makes the section good is mostly section-level.

### Write it for the reader who skipped to the end

A long tour (20 anchors, 51 folds) gets skimmed; the HN thread will start from
whatever the ending claims. The Conclusion must stand alone: no SASE vocabulary
(gates, clans, beads, folds, macros), and synthesis over summary — answer "so what?"
and "now what?" rather than recapping sections (Harvard Writing Center; UNC). One
sentence of "here's what all of that adds up to" beats a paragraph listing the
sections. Never open with "In conclusion" — the factory sentence *is* the landing.

### Make it the other half of the intro

The intro opens with identity: proud to be a Software Engineer, trying to take back
control from the thing coming for it. The factory claim is the payoff that paragraph
is waiting for: you built the control, and what it taught you is that the job
narrowed to building the factory. The intro's own fold calls the factory "our next
task"; the Conclusion escalates to "the ONLY job left." Make the change of mind
visible ("I used to say X; now I think Y") instead of restating the definition.
Practical consequence: **write the Conclusion's last line first** — the plan already
has you write the intro last, so let the ending set the intro's promise sentence
(`^intro-v1`).

### Three beats in descending length

Thesis long (~200–280 w, folds inside), tone medium (~80–150 w), ask short
(~80–120 w): **~350–550 words total**, roughly 7–12% of a 4,500–6,000-word post.
Three anchors at the playbook's full 100–300-word band would be 300–900 words and
read like a second article. If it runs long, shorten the tree-shaker beat first (its
"steal the ideas" overlaps the ask); if needed, demote it to a one-sentence opener of
beat 3 before cutting anything from the thesis.

### Section ownership

Don't say it twice — section ownership:

| Topic | Owner | The Conclusion… |
| --- | --- | --- |
| Commit/line counts, "~1 user" | Intro | points back, never re-quotes |
| What a software factory is | Intro fold | escalates ("next task" → "only job") |
| "Not ready, might never be" | §4 | one clause at most, in tree shaker |
| Complexity confession | §4 | turns it outward via the monorepo lesson, no re-confessing |
| Future work items | §5 | nothing — the ask is not a roadmap |
| Rename/rewrite tease | open | said in exactly one place |

### Make "the ONLY job" survive contact with readers

It is the most quotable and most disputable sentence in the post. Name the obvious
objection and answer it in one sentence (review, debugging, and user conversations
become parts of the factory — or "only" means "only job that compounds"). Separate
the claims the notes blur: personal account ("my work narrowed") vs. universal
prediction ("the profession's only job"); the body supports the first. "Software
factory" is a crowded term by late 2026 — skim the queued arXiv paper (*Beyond the
Agent Harness*, arXiv:2611.06946) before the sitting; it classifies factory mechanisms
and makes no claims about engineers' jobs, which is a usable contrast. No speedup
multipliers; volume is not productivity.

### Tone

The section stacks three downbeats ("somewhat depressing", "not a jelly maker", "out
of tokens"). Give each beat one forward-facing element: the ideas are good enough to
steal; it's still engineering, one level up; v2 is open to the reader. One hedge in
the section, total. End on the reader's agency, not the author's exhaustion.

### Mechanics

Consider "Where I land" (the track's own summary) over the placeholder heading
"Conclusion". At most one outward link per beat (the Harjot Gill episode in beat 1,
the decisions link in beat 3). Keep the two folds at fold length — 1–3 sentences each
— so these late new ideas never become new arguments. Leave `[VERIFY]` tags in the
manuscript for the fact-check lane; agents still do not dictate prose, and the spine
stays `TODO` until Bryan speaks.

### Five decisions to settle before the sitting

Settle these before (or at the start of) the sitting:

1. Order: spine order (recommended) or tree-shaker first?
2. The ask: one GitHub issue aimed at the decision records (recommended), Discussions
   polls (requires enabling Discussions), or something else? Then update
   `^polls-preview`.
3. Rename/rewrite tease: recursive fold, §4's opener, or nowhere?
4. What "out of tokens" means: paused, maintenance-only, or daily driver?
5. The last line — write it first; it sets the intro's promise sentence.

## Open questions with recommended defaults

| Question | Recommended default |
| --- | --- |
| Epic vs. tale? | Epic, two `medium` phases on `@xlarge` (user asked for an epic; the review phase earns its cost by catching agent-speak). Fallback if it can't land before the sitting: the lead applies the five cards as one `medium` tale. |
| Beat order? | Spine order (factories → tree shaker → out of tokens). |
| Bryan's two notes? | Absorb into the cue cards, then hide. |
| Edit mechanics? | Append new dated cue card via `bob records update -n`; raw edits limited to appending ` #hide` tokens. |
| Touch `claim:` fields? | No. Cards embed the operative wording; claim rewrites happen when Bryan dictates. |
| "Carries: none" on carry-less anchors? | Yes, explicitly. |
| Polls? | Not an epic decision — Bryan's, [at the sitting](#five-decisions-to-settle-before-the-sitting). Default if undecided: no polls; one issue naming the most-wrong design decision; fix `^polls-preview` either way. |
| Rollout to other tracks / album-note rule / `--hide-note` CLI verb? | Not yet — decide after the Dec 10 sitting proves the format ([A7](#adjusted-requirements)). |

## Risks

- **Timing.** The sitting is Dec 10. Any vehicle with nested planning gates
  (literal `xlarge`) likely misses it; the two-phase medium epic or the tale fallback
  fits tonight.
- **Numbers.** The monorepo receipts are the section's most quotable and most fragile
  asset (`wc -l`, fixtures included). Keep them hidden and unquoted until re-measured.
- **Scope creep.** The verdicts (anchor/fold/cut, sections, statuses) are accepted
  inputs. Disagreements become notes for Bryan, never re-triage.
- **Recurrence.** Without the "one live agent bullet; hide what you supersede" rule
  (adopted after the pilot), the Dec 20–23 fact-check pass re-clutters the tracks.
- **Vault safety.** Raw edits and CLI writes mix in one pass; the worker must read
  bob's lock/commit behavior first and verify a clean `git -C ~/bob status` after.

## About this report

**Consolidated report** · lead researcher, 2026-12-09 · merges independent reports by
`cdx`, `cld`, `grk`, and `mus` (filed alongside this report as
`sase_blog_conclusion_cue_cards__{cdx,cld,grk,mus}.md`) plus the lead's own
verification pass against the live vault, SASE memory, and the spine.

> **Request (paraphrased):** The generated
> `~/bob/sase_blog_zettel/tracks/section/close.md` track was useful but cluttered with
> agent process notes. Launch an epic, all `xlarge` phases, that (a) adds `#hide` to
> all old note bullets except the fold/anchor lines, (b) moves carry links onto the
> anchor line, (c) reduces each fold/anchor line to its mark, its links, and solid
> guidance on how the record fits the Conclusion, so each record shows exactly one
> visible agent note; and (d) have the research report give deeper guidance on writing
> the section. Critique the plan, adjust requirements where justified, recommend a
> solution.

## Sources

- Independent researcher reports, filed alongside:
  `sase_blog_conclusion_cue_cards__{cdx,cld,grk,mus}.md` (grk's and cld's rendered
  Mermaid figures accompany them in this directory).
- Lead verification, 2026-12-09: `~/bob/sase_blog_zettel/tracks/section/close.md` and
  the five record files; `~/bob/sase_blog_contents.md` §6;
  `~/bob/sase_blog_v1_draft.md` (`^enrich-conclusion`); SASE memory via audited reads
  (`sase_sizes.md`, `roster:decisions`, `decisions:size-alias-effort-ladder`,
  `decisions:corpus-before-mechanism`, `obsidian.md`).
- Via the researchers (not independently re-verified by the lead): bob-cli
  `docs/records.md` hidden-note and track contracts plus renderer tests (cdx, grk);
  `plan:202612/sase_blog_anchor_fold_cut.md` precedent (cld, grk, mus);
  `gh repo view sase-org/sase` Discussions/issues state (cld);
  `research:202612/sase_blog_next_steps/sase_blog_next_steps.md` sitting schedule
  (cld, grk); Harvard/UNC conclusion-writing guidance; arXiv:2611.06946.
