# Finishing the SASE blog post: from a full album to a v1 draft

> **Research query:** What is the best approach for finishing the SASE blog post now that
> the `~/bob/sase_blog_zettel/` album is close to full and I'm running out of things to add
> to it?

![Infographic summarizing how to finish the SASE blog post now that the zettel album is close to full](sase_blog_from_album_to_v1_infographic.png)

## Bottom line

All five researchers reached the same core verdict independently: **"running out of
things to add" is the finish signal, not a problem.** The album did its job — 65
claims, in your voice, covering every section. The bottleneck is now entirely on the
writing side, and the fix is a mode switch, not more capture:

1. **Freeze the album today.** New ideas become dated `## Notes` bullets on existing
   cards or go to Later Posts; no new seeds, no new capture swarms, no new album
   tooling (`decisions:corpus-before-mechanism` is the standing license to stop).
2. **Change the drafting unit from the zettel to the section.** Four of five reports
   (cdx, cld, grk, gem) say to retire the per-record pipeline: delete the 35-task,
   7-wave `sase_blog_drafts` chain and draft directly in `sase_blog_contents.md`, one
   section per sitting, by dictation, with the claims as talking points. The dissent
   (mus) is [addressed below](#the-one-real-disagreement) — its warning against
   re-planning is honored by making the replacement one bounded edit, not a redesign
   project.
3. **[One triage pass](#triage-all-65-cards) first (about one 🍅):** sort all 65 cards
   into **anchor / fold / later / cut** using the album's existing statuses. Not every
   card deserves 150 words; roughly a third can ship as a single edited sentence.
4. **You write (or speak) every sentence; agents never draft prose.** All five reports
   agree, backed by the July ghost-draft failure and gem's behavioral ledger.
   [Agents fact-check](#machine-checks), re-derive stats, verify terminology against
   HEAD, and convert markup.
5. **Shrink the launch gate.** All five reports agree `sase_pre_blog`'s 20 blocked
   tasks are mostly product work that contradicts the post's own thesis ("SASE isn't
   ready; steal the ideas"). [Keep ~3–5 launch riders](#slim-the-launch-gate-and-ship);
   move the rest post-launch.
6. **Write the intro last** (already your plan via `^intro-v1`) and **publish the new
   essay alongside the July post, not as a replacement** (cdx, cld, gem all converge
   on ["accompany"](#post-structure-and-positioning)).

![Consensus pipeline from a full album to a published post](final_figure.png)

**Caption.** Freeze the album, triage all 65 cards in one sitting, and dictate one
section per sitting into `sase_blog_contents.md`; a whole-read checkpoint sends weak
headings back through triage or accepts the v1 draft, with the intro written last and
a slim launch gate at the end. The stalled 35-task wave chain is deleted into the
triage pass, and most of the 20-task pre-blog list moves to after launch.
Rendered size: 585.3 × 724 px; fit 100%. Mermaid CLI `@mermaid-js/mermaid-cli@12.0.0`.

## Verified state

*Lead re-checked 2026-12-04.* The five reports' factual pictures agree almost
perfectly. I re-ran the counts myself; where reports differed, the corrected figure is
marked.

| Fact | Value | Notes |
| --- | --- | --- |
| Album records | **65**, all `status: seed` | 15 section keys all populated; `draft`/`ready`/`placed`/`later`/`cut` tracks all empty |
| Records with `## Draft` prose | **1** (`skills_should_be_procedural_memories`, ~70 words) | Nothing to concatenate |
| Total claim text | ~1,940–1,990 words | A ready-made ~2,000-word skeleton of the argument |
| Created Dec 3–4 | **31 of 65** | Half the album is two days old — capture was accelerating, not converging |
| Spine (`sase_blog_contents.md`) | 620 words, 20 `TODO`s, links **61 of 65** cards | Missing: `agent_hijack`, `alternations`, `mentors`, `the_wait_directive` (all Dec 4); still splits `1.9 Services` / `1.10 Plugins` despite the album's merged `automation` section |
| `sase_blog_drafts.md` | **35 blocked tasks** (28 draft-or-cut + 7 wave reviews) covering **exactly 28 of 65** cards | Verified: 28, not ~31 as one report estimated. 37 cards have no task at all; Wave 1 rotted (kept twice, decayed to Ready) with zero drafts ever produced |
| `sase_pre_blog.md` | **20 blocked tasks** directly; **33** counting the `sase_better_plans` (10) and `sase_projects` (3) subprojects | Both counts are right at different scopes |
| Published already | July launch post (~2,880 words, live since 2026-07-08) + **9 `draft: true` May series posts** (~16.6K words, stale names) | A second installation-heavy overview would duplicate it |
| Open PLAN tasks | `^merge-service-plugins`, `^reconcile-sase-blog-contents` (in progress), `^plan-sase-blog-drafts`, `^one-bob-e2e-feature` (scheduled Dec 10) | The [recommendation below](#recommended-execution-plan) answers all four |

### Diagnostic findings

Two diagnostic findings worth keeping from individual reports:

- **gem's behavioral evidence:** across 47 `sase_blog` Pomodoros (Oct 1–Dec 4), zero
  completed any "zero-draft" or "draft or cut" task, while Highlights annotation and
  claim capture flew (31 zettels in 48 hours). The friction is the blank per-card
  `## Draft` box, not ideas or effort.
- **grk's framing:** this is the collector's fallacy flipping over — the November
  research named "productive procrastination" as the plan's biggest risk, and the
  December round-2 report already said the danger had flipped from under-capture to
  album bloat. This consolidation should be the last planning artifact before writing.

## The one real disagreement

*Resolved: delete the wave chain.*

**mus** argued the opposite of the other four on process: keep the existing 7-wave
draft-or-cut pipeline and just *start* it — "re-wiring an unstarted queue before Wave 1
is motion." That warning deserves respect: the failure mode of this project has been
planning and capture instead of writing, and fifteen-plus blog reports prove it.

But the verified facts break against running the waves as designed:

- The chain covers **28 of 65** cards; entire sections (`gate`, `tools`, `automation`,
  `how_i_use_sase`, `close`) have zero coverage. Honoring it means inventing ~40 more
  tasks — more scaffolding before any writing.
- Per-card drafting at the "≥150 unedited words" bar means **~9,750+ words of
  zero-draft before the first whole read**, triple-handling every word (write in card,
  paste to spine, rewrite for flow), when Ahrens' own advice is translate-don't-copy.
- Many claims only make sense together (the four turn-mechanics cards, the
  control-flow trio, the memory cluster) — drafting them separately writes the shared
  context four times and cuts it three times.
- The behavioral record: Wave 1 sat in Next/Ready for two weeks and rotted; the one
  modality that reliably produces finished writing in this project's six-month ledger
  is dictation into a single document.

**Resolution:** replace the chain, but make the replacement what mus feared it
wouldn't be — a single bounded edit, done in one short sitting, not a redesign. Delete
the 35 tasks; add ~10–12 flat section tasks plus one whole-read checkpoint; change the
project outcome from "cut or draft all records" to "place, later, or cut every card";
repoint `^v1-draft`. Keep two good mus ideas inside the new shape: each review retains
a **capture door** (at most one genuinely new card may be promoted per checkpoint,
defaulting to `later`), and its **cut-rate sanity heuristic** (if under ~10% of cards
end in `cut`/`later`, the bar is too soft; if over ~50%, triage was too harsh —
revisit at the checkpoint, not mid-sitting).

## Recommended execution plan

*Merged plan, Phases 0–6.*

### Freeze the album and rewire the plan

*Phase 0 — freeze, reconcile, rewire (one sitting).*

- Declare the freeze on `sase_blog#^prj`: one-in, one-out at most; new thoughts become
  `## Notes` bullets or Later Posts entries. No new schema fields, no exporter, no
  more shape research (this answers `^plan-sase-blog-drafts` and closes the planning
  loop).
- Reconcile the spine (`^reconcile-sase-blog-contents` + `^merge-service-plugins` in
  one edit): merge Services/Plugins to match the album's `automation` section, and add
  the four missing `→` links only if those cards survive triage.
- Delete the 35-task chain; create the ~10–12 flat section tasks (no dependencies
  between sections) blocking `^v1-draft`.

### Triage all 65 cards

*Phase 1 — about one 🍅.* One pass, one decision per card: **anchor** (a real
sub-section beat, ~100–300 words), **fold** (1–3 sentences inside a sibling's
paragraph), **later** (seed of a follow-up post — the Later Posts list and the nine May
drafts are natural homes), or **cut**. Use the existing statuses; `placed` is set as
prose lands, not before. gem's Highlights route (generate the Album Reading Edition PDF
with `bob ref create sase_blog_zettel` and mark one letter per card) matches your
highest-velocity loop and is the recommended mechanism.

Three starter maps exist — cld's A/B/C tier table, grk's spine/mention list, and
gem's 28/21/14/2 cheat sheet — so triage is reacting, not deciding cold. Where all
three agree, trust it: `sase_is_a_meta_harness`, `mayor_vs_cockpit`, `why_a_tui`,
`research_swarms`, `sase_is_too_complex`, `ai_slop`, `tree_shaker_not_a_jelly_maker`,
`out_of_tokens`, and `swes_only_build_factories_now` are anchors; most `turn`
vocabulary, most artifact/VCS detail cards, and most of the nine `future` cards are
fold-or-later; `sase_is_many_abstractions` is a signpost, not a claim. The anchor
count is the open dial: cdx argues ~12–18, gem ~28. Start lean (~15–20) and let the
[whole-read checkpoint](#dictate-one-section-per-sitting) promote, since promoting is
cheaper than cutting attached prose.

### Optional claim skeleton

*Phase 2 — agent work, zero model prose.* cld's mechanical trick, worth taking: have a
script paste each surviving card's `claim:` under its `→` line in the spine. The whole
post then exists on day one as an ugly ~2,000-word skeleton you never typed, and a
ten-minute top-to-bottom read exposes gaps and repetition when they're cheapest to
fix. No model writes anything; claims are deleted as each section covers them (which
also answers the Ahrens translate-don't-copy objection — the paste is scaffolding, not
manuscript).

### Dictate one section per sitting

*Phase 3 — the core work, ~8–12 sittings.* The merged session recipe (cld's structure,
gem's ritual, grk's destination):

1. Open the spine at one section (or `bob prose extract` for a single-section tab),
   with the section's track page in a split pane. 1–2 🍅 cap; split anything bigger.
2. Dictate straight through with WisprFlow to the agreed reader — an engineer who uses
   a coding-agent CLI daily and has never heard of SASE. Per anchor: the lived pain,
   the SASE answer, one concrete episode or screenshot, one honest trade-off. Per
   fold: a few sentences. Anti-stall questions: what broke last time? why didn't the
   native CLI feature cut it? what's still janky?
3. Never stop mid-sitting to look up a number — drop `[VERIFY: …]` tags for the agent
   lane.
4. Close by marking covered cards `placed`/`later`/`cut` and leaving a `NEXT:` line.

**Order by energy, not outline order** (cld and gem converge): start with the
Conclusion and "Why SASE is still NOT ready" — the most personal sections, which set
the thesis and calibrate tone — then "What is SASE?", then the big tour sections, then
the fast B/C sections, then "How I use SASE", with the intro last. After roughly four
sittings, run the **whole-read checkpoint**: read everything written plus the
remaining skeleton and decide, with real word counts, which remaining headings earn
full sections versus a paragraph or a cut (this is where the 15-heading vs 8-chapter
question actually gets settled — [see below](#post-structure-and-positioning)).

"How I use SASE" is the one place more *material* is still needed, and it is a story,
not a 66th seed: pick the one bob-cli feature (`^one-bob-e2e-feature`), tell it
end-to-end with timings and warts, never staged. mus adds a useful caution: honest
timing sidesteps speedup claims that the METR-style literature makes unwinnable.

### Rewrite pass

*Phase 4 — 2–3 sittings.* Read the whole draft **aloud** and fix what doesn't sound like
you (Graham's method; also the practical answer to voice drift — cld cites controlled
evidence that LLM-co-written prose measurably homogenizes, which is why the
janitor-style cleanup, if used at all, must be strictly constrained and re-read
immediately). Then a reverse outline (cdx): one sentence per paragraph, inspect the
sequence, cut repetition. Cut tour sections before personal ones.

### Machine checks

*Phase 5 — the agent lane, no sentences.*

- **Terminology and mechanics vs HEAD:** several claims predate
  `decisions:handoffs-end-through-host-completion` — gate/turn/completion prose must
  describe staged handoff + host adoption, not the old kill-era path. Also Macros not
  xprompts, Patches not ChangeSpec.
- **Factual drift found by gem:** `goals` is not purely future (the Rust `goal-ledger`
  shipped; only host-binding UX remains); `files_not_tracked_by_a_vcs` partially
  shipped via explicit `sase artifact create`; the preamble's provider list is
  incomplete; resolve the `agent_hijack`-vs-`delete_stuff` contradiction explicitly.
- **Stats:** re-derive commit/line counts on publish day (footnote `[b]`); verify the
  footprint claim before `fighting_slop` brags.
- **Publishing mechanics (cld):** `mkdocs.yml` does not enable the `footnotes`
  extension — add it or convert the spine's footnote markers before
  `mkdocs build --strict`; convert wikilinks/embeds; reuse existing screenshots (gem
  lists five candidates) rather than recording new tapes.
- **One bounded reader-panel critique** of the assembled draft (confusion points,
  repetition, unsupported claims — no rewrites, no new sections, one round). It
  doubles as live material for the Research Swarms section.

### Slim the launch gate and ship

*Phase 6 — slim launch gate, then ship.* Split `sase_pre_blog` once: **riders**
(security sanity-check plus an explicit "unaudited prototype" caveat in the not-ready
section; stats/link/screenshot freshness; a working install path;
`mkdocs build --strict`; the `type:poll` issues wired into the conclusion) versus
**post-launch** (pi/hermes providers, docs redesign, eval framework, ETAs, ADR reading,
and both subprojects). cdx's distinction is the test: a task blocks launch only if it
changes a sentence a reader will rely on. A limitation can be publishable subject
matter without being fixed.

## Post structure and positioning

*Structure, length, and positioning.* The reports diverge on how radical the
restructure should be — cdx wants a ~3,800-word six-part personal essay, gem an
8-chapter 3,800–4,800-word flagship, cld keeps all 15 sections under a ~6,000-word cap,
grk shrinks the tour via the cut pass. The common ground, and the recommendation:

- **Don't decide the final heading count now.** Merge Services/Plugins immediately
  (already tasked), then let the whole-read checkpoint collapse further with word
  counts in hand. Expect to land nearer 8–10 sections than 16.
- **Target ~4,000–6,000 words.** Below cld's everything-in 7,400; genre-normal for
  personal agent-tooling essays. The narrative spine (intro, what, how-I-use,
  not-ready, conclusion) must carry readers who skip the tour; collapsible
  `pymdownx.details` deep-dives are available to make it *feel* shorter.
- **Move "How I use SASE" early** (gem's chapter-2 move; cdx independently puts the
  worked example third). Concrete before abstract: one real workflow early gives every
  later abstraction a purpose.
- **Accompany the July post, don't replace it.** Link to it for installation and the
  tmux story; feature the new essay as the personal flagship. The nine stale May
  drafts are a Bryan decision (keep as homes for `later` cards, or delete) and don't
  block v1.
- **cdx's definition of done** is worth adopting verbatim: promise matches delivery
  for a named reader; one concrete workflow; current behavior vs opinion vs proposal
  distinguishable; limitations specific; prose continuous and author-approved; every
  remaining card can sit in `later`/`cut` without blocking publication.

## Cadence and dates

cld proposes evenly spaced milestones (triage done ~Dec 6; first four sections +
checkpoint ~Dec 11; all sections ~Dec 19; rewrite + checks ~Dec 26; publish the first
full week of January) with an explicit **fallback at the third milestone**: if tour
sections are still open, ship the core cut (intro, what, how-I-use, not-ready,
future-work list, conclusion, anchor-tier tour only) and move the rest to `later`.
grk's 7-sitting sequence and gem's 20–28-🍅 estimate are consistent with that window.
Dates are a nudge, not a law — but the fallback rule is the real insurance: publishing
beats a perfect tour, and the fallback only triggers on its date so the plan doesn't
quietly become it. [The tour-fallback diagram](#figure-dated-tour-fallback) traces the
third-milestone branch: drafting continues until that date, and only then do open tour
sections trigger the core cut and move the rest to `later`.

<div id="figure-dated-tour-fallback">

```mermaid
---
title: "Proposed SASE essay: when should the tour be cut?"
accTitle: "The proposed third-milestone fallback"
accDescr: "Continue section drafting before the proposed third milestone, around December 19. At that checkpoint, unfinished tour sections trigger a core cut and deferral of the rest. Either draft proceeds to rewrite and checks around December 26."
config:
  flowchart:
    rankSpacing: 30
    nodeSpacing: 24
    wrappingWidth: 230
---
flowchart TD
  DRAFT["`**Before the third milestone**<br/>Continue section drafting`"]
  CHECK{{"`**Tour still unfinished?**`"}}
  FULL["`**Keep planned scope**<br/>Tour sections are complete`"]
  CORE["`**Core cut; defer the rest**<br/>Narrative, future work, anchor-tier tour`"]
  REWRITE["`**Either draft: rewrite + checks**<br/>~Dec 26 proposed`"]
  DRAFT -.->|"Only at the third milestone<br/>~Dec 19 proposed"| CHECK
  CHECK -.->|"No"| FULL
  CHECK -.->|"Yes"| CORE
  FULL -.->|"Then"| REWRITE
  CORE -.->|"Then"| REWRITE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class DRAFT focus
  class CHECK decision
  class FULL,CORE,REWRITE outcome
  class DRAFT,CHECK,FULL,CORE,REWRITE proposed
```

_At the proposed third milestone, unfinished tour sections trigger a core cut and deferral; either draft proceeds to rewrite and checks._

</div>

## Open decisions for Bryan

1. **Publish window:** first full week of January (default), or compress to
   pre-holidays? ([Cadence and dates](#cadence-and-dates))
2. **Anchor budget / length:** lean essay (~15–20 anchors, ~4,000 words) or fuller
   field report (~25–28 anchors, ~5,500–6,000)? ([Triage](#triage-all-65-cards))
3. **"How I use SASE" position:** pulled up to chapter 2 (recommended) or kept late?
   ([Post structure](#post-structure-and-positioning))
4. **`agent_hijack` vs `delete_stuff`:** keep hijack as a real primitive and soften
   `delete_stuff`, or cut hijack from v1? ([Machine checks](#machine-checks))
5. **Collapsible deep-dives** or a flat post?
6. **The nine May `draft: true` posts:** homes for `later` cards, or delete (doesn't
   block v1).

## Sources

**Date:** 2026-12-04 · **Lead consolidation** of five independent swarm reports (cdx,
cld, grk, mus, gem — all in this directory) plus the lead's own verification pass
against the live vault, `sase_blog_drafts.md`, `sase_pre_blog.md`, and the audited
`decisions` roster. The lead framed the question as: decide the best approach for
finishing the SASE blog post now that the `~/bob/sase_blog_zettel/` album is close to
full (Bryan is running out of things to add to it).

- **Swarm reports (this directory):** `sase_blog_from_album_to_v1__cdx.md` (essay
  brief, anchor selection, accuracy table, definition of done),
  `__cld.md` (tier system, claim skeleton, word budgets, milestones, mkdocs footnotes
  gap, voice-homogenization evidence), `__grk.md` (freeze/cut/dictate pipeline,
  collector's-fallacy diagnosis, prior-research lineage, figure),
  `__mus.md` (dissent on re-planning, capture door, cut-rate heuristics, pre-blog
  bucket split), `__gem.md` (behavioral Pomodoro evidence, 65-card triage map,
  8-chapter spine, contradiction/drift catches, Highlights workflow).
- **Lead verification (2026-12-04):** record/status/created counts, `## Draft` scan,
  drafts-chain coverage (28 unique cards; 28+7 tasks), spine link diff (61/65, four
  named), spine word/TODO counts, Services/Plugins headings, `sase_pre_blog` task
  count, `sase_blog.md` open PLAN tasks — all against the live vault.
- **SASE memory (audited):** `roster:decisions`; governing record
  `decisions:corpus-before-mechanism`; `obsidian.md` (vault conventions).
- **External method sources** are cited inside the individual reports (Ahrens;
  Matuschak's executable strategy; Tietze's collector's fallacy; Graham's "Write Like
  You Talk"; Padmakumar & He on LLM co-writing homogenization; Diátaxis; reverse
  outlining; deadline/implementation-intention literature). No new reading is required
  before v1 — the method evidence is already converged.
