# Page 9 of the not-ready report: the master-factory heading and the quality contradiction

> **Research query:** What is the best plan to address the actionable annotations (Bryan
> thinks only page 9) on the `sase_blog_why_not_ready.md` research report? The plan should
> update the `not_ready` records as necessary, for example by updating the claim or by
> adding or modifying note bullets.

![Infographic of the proposed plan: rename the section-four heading but keep the warning, resolve the quality contradiction, update the records, and apply only when the album is stable](sase_blog_page9_heading_and_contradiction_infographic.png)

## Bottom line

**Verdict: build.** Bryan is right: page 9 holds
[the only two actionable annotations](#what-the-annotations-say), and one pass in the
vault addresses both. All five researchers converged on the same annotation inventory,
the same mechanics, and the same two-sided fix for the quality contradiction;
[the lead re-verified](#what-the-lead-verified) the annotations, the live records, and
the migration timing against the vault on 2026-12-13/14.

1. **[Heading (annotation 1)](#how-to-fix-the-heading): adopt Bryan's proposal, drop the
   "?".** §4 becomes **"Why SASE falls short of the master factory"** — in
   `sase_blog_contents.md` line 139 and the album's `not_ready` section label together.
   Three guards: the intro must define "master factory" first (Bryan's own
   `^define-master-factory` task already says intro), §4's opener must still say "isn't
   ready" in those words (the Conclusion's "this post was never about SASE being ready"
   points at them), and the full alpha warning stays the opener's job.
2. **[Contradiction (annotation 2)](#how-to-fix-the-contradiction): fix both sides, and
   reject the "other projects" escape hatch.** §1's
   `optimal_experience_not_optimal_performance` claim narrows to a
   priority-not-a-guarantee; §4's [`ai_slop` card](#ai-slop-card) opens with the
   resolution: SASE's rigor is **per-change**, and slop accumulates **between changes**
   — every copy of `is_relative_to` arrived in its own commit and passed checks on the
   day it landed. "Quality is for *other* projects" dies on §5's 96% self-hosting
   receipt.
3. **[The pass](#the-pass):** 7 `claim:` updates, 8 replacement cue cards, 11 ` #hide`
   tags, 2 companion heading/label edits, one `bob albums sync` + checks. End state: one
   visible card per touched record, zero check errors.
4. **[The one operational guard](#mechanics-and-ordering-for-the-applying-agent):** the
   live album is mid-migration (`bob-cli-xs.12`, IN_PROGRESS, waiting on `.3`/`.5` as of
   2026-12-13 21:45). Check it immediately before applying; never edit while the
   migration is actively mutating the album.

## What the annotations say

Lead-verified: read directly from `~/bob/ref/chat/sase_blog_why_not_ready.md` (5
highlights, synced `2026-12-14T00:41:12Z`); cdx additionally confirmed the comments
against the PDF's raw `/Annots` objects. The annotated document is the Dec-12
consolidated research report, not the blog post itself.

| Page | Annotation | Disposition |
| --- | --- | --- |
| 7 (`^h-80a10db41775`) | "#task Address actionable annotations in this section!" | The task wrapper itself (`^address-actionable`, `[/]` in `sase_blog_v1_draft.md`). Mark `[x]` after the pass. |
| 8 (`^h-a4a584551a18`) | Highlight on the file-size-policy / "not a missing weekend" passage, no comment | Emphasis. Follow-through: keep the objection-answer cue on the Too Complex card (the Dec-12 card dropped it). |
| 8 (`^h-f7776dd565d2`) | Highlight on "give each downbeat one forward-facing element", no comment (the sidecar `<` is an artifact) | Emphasis. Follow-through: make Fighting Slop's card name its toolkit as **stealable**. |
| **9** (`^h-9b1e1077e865`) | "Use 'Why SASE falls short of the master factory?' heading instead? I intend to reference the 'Master Algorithm' book in the intro or 'What is SASE' section I think." | **Actionable #1.** |
| **9** (`^h-455c4955415b`) | On the §1-tension bullet: "Yeah, we need to figure something out to fix/address this contradiction." | **Actionable #2.** |

Nearby but **not** this pass: the zettel-snapshot (`…_not_ready_261212__v2`, p.5)
carries two Bryan `#task` comments. "Run exhaustive security audit…" is an engineering
task (`^exhaustive-security`), not a zettel write. "Move line/commit counts here!" is
already an **open sub-item of `^v1-why-sase-not-ready`** — so the new
[Too Complex card](#too-complex-card) must stop saying "skip the intro's commit and line
totals" (it currently contradicts Bryan's instruction) and carry the counts-move cue
instead. The contents-PDF marks on §5 belong to a different sitting.

## How to fix the heading

**Annotation 1: adopt "Why SASE falls short of the master factory" (no "?").** Three of
five researchers (cdx, cld, grk) adopt it; it is Bryan's own proposal; and it gives the
master factory a job in the post's middle — the intro names it, §4 measures SASE against
it, §5 asks how anyone builds it. The trailing "?" on Bryan's comment reads as a
proposal marker; the declarative heading matches the house style ("Why I built SASE",
"How I use SASE" — both declarative, no "?").

The two dissents (gem: "Why SASE still isn't ready"; mus: keep a plain question and
put a factory callback in the closer) share one worry worth keeping, not as a
different heading but as **guards on the
[Too Complex card](#too-complex-card)**:

1. **The term must be defined before §4.** The TOC renders beside the post on
   sase.sh, so a reader can meet this heading cold. `^define-master-factory` (intro)
   is now a publish blocker for the heading; leave a dependency note on that task.
2. **The opener still answers the practical question.** First beat: a one-line gloss
   of the master factory, then the pivot — SASE isn't it, and more to the point, SASE
   **"isn't ready"** (those words, verbatim: the Conclusion's "this post was never
   about SASE being ready" and the post's `summary:` line both point at them) — then
   the warning: alpha, ~1 user, no security audit, permission prompts off, may never
   be ready. The grander heading must not soften this; gem's "deflation" and grk's
   "only hedge" rules agree here.
3. **The book stays out of §4.** Credit Pedro Domingos's *The Master Algorithm* as
   inspiration in the intro (on
   [`swes_build_the_software_factory`](#software-factory-card)); don't quote it
   until it's captured (`bob ref create`) and the wording checked against a copy.
   The definition needs three ingredients (gem): any company can plug in, what you
   bring arrives as **plugins** (§5's payoff hinges on this), and nobody has built
   one — SASE included.

[The heading-publication diagram](#figure-heading-publication) traces which heading can
publish for each state of the intro definition, and what stays the same if the fallback is
used.

<div id="figure-heading-publication">

```mermaid
---
title: "Proposed: which section-four heading can publish?"
accTitle: "The intro definition controls the proposed heading"
accDescr: "If the master-factory definition has landed in the intro, use the proposed master-factory heading. If it is pending, hold the new heading. If it is cut, use the plain not-ready fallback. Keep the contents heading and album label aligned and preserve the opener's warning."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 14
    wrappingWidth: 190
---
flowchart TD
  DEF{{"`**Intro definition status?**<br/>Master factory`"}}
  MASTER["`**Use proposed heading**<br/>Why SASE falls short<br/>of the master factory`"]
  HOLD["`**Hold new heading**<br/>Definition must land first`"]
  PLAIN["`**Use fallback heading**<br/>Why SASE still<br/>isn't ready`"]
  PAIR["`**Change both together**<br/>Contents heading + album label`"]
  WARN["`**Keep opener warning**<br/>SASE isn't ready;<br/>full alpha warning`"]
  DEF -.->|Landed| MASTER
  DEF -.->|Pending| HOLD
  DEF -.->|Cut| PLAIN
  MASTER -.->|If selected| PAIR
  PLAIN -.->|If selected| PAIR
  PAIR -.->|Preserve in either case| WARN
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class DEF,HOLD decision
  class MASTER,PLAIN focus
  class PAIR,WARN outcome
  class MASTER,HOLD,PLAIN,PAIR,WARN proposed
```

_The master-factory heading waits for the intro definition; if that definition is cut, use the plain fallback and keep labels aligned._

</div>

**Fallback:** if the intro definition is ever cut, revert to **"Why SASE still isn't
ready"** (still no "?"). Change
[the contents heading and the album label](#companion-edits) **together**
— the migration matches labels to headings by their words (cld), so changing one
alone adds a missing-heading finding.

## How to fix the contradiction

**Annotation 2.** §1's record says "SASE explicitly chooses code quality, scalability,
and token efficiency over speed"; §4 says SASE's own code has every kind of slop. Four
of five researchers independently reject the Dec-12 report's deferred one-clause fix
("what SASE is built to give *other* projects"), and cld — whose own earlier suggestion
it was — measured why: **9,461 of 9,893 commits since June 2026 (96%) carry an agent
marker.** SASE is the flagship project built with SASE; an "other projects" clause is
special pleading that §5 itself refutes.

The real resolution (cld's evidence, gem's framing): both statements are true
[**at different scales**](#figure-two-scales). Quality work in SASE — plans, gates,
checks, file caps — runs **one change at a time**. Slop accumulates **between changes**.
The proof is Bryan's own best exhibit: the 13 copies of `is_relative_to` arrived in **13
separate commits, one copy each** (2026-05-23 → 2026-10-11, verified by cld at sase
`cbbcdae59a`); no commit ever added two, and every one passed lint and tests the day it
landed. Beat 1 has the same shape: every file stayed small under the cap while the
feature list grew. One sentence carries the whole section: *SASE takes care of each
piece and loses track of the whole.*

<div id="figure-two-scales">

```mermaid
---
title: "Why don't §1 rigor, §5 self-hosting, and §4 slop contradict?"
accTitle: "Two scales of code quality across sections 1, 4, and 5"
accDescr: "Section 1 enforces per-change rigor so each commit passes checks; Section 5 repeats that across 96 percent self-hosted commits in the same repo; Section 4 shows feature sprawl and four AI slop kinds accumulating between clean commits."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TB
  subgraph LOCAL["§1: Per-change scale (enforced per diff)"]
    direction TB
    BET["`**Cockpit trade**<br/>Operator control, gates, deterministic checks`"]
    CLEAN["`**Locally clean commits**<br/>Small files, passing lint and tests`"]
    BET -->|enforces per diff| CLEAN
  end

  SELF["`**§5: 96% self-hosting**<br/>SASE agents author SASE in the same repo`"]
  CLEAN -->|repeats across ~10K commits| SELF

  subgraph GLOBAL["§4: Codebase scale (slips between clean commits)"]
    direction TB
    SPRAWL["`**No feature policy**<br/>239 of 3,755 catalog surfaces used`"]
    SLOP["`**Four AI slop kinds**<br/>Cruft, unused features, duplicates, prompt debt`"]
  end

  SELF -->|no system-level pruning| SPRAWL
  SELF -->|each instance passed CI| SLOP

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class BET,SELF focus
  class CLEAN outcome
  class SPRAWL,SLOP risk
  style LOCAL fill:none,stroke:#3B78C2
  style GLOBAL fill:none,stroke:#C0392B
```

_SASE's cockpit trade enforces per-change rigor on every commit, and 96%
self-hosting repeats that across ~10K commits in the same repository — while feature
sprawl and the four AI slop kinds accumulate at codebase scale, between the clean
commits, where no check looks._

</div>

**The fix, on both sides:** [§1's claim](#claims-to-set) becomes a priority with an
admission clause (so §4 reads as the answer the reader was waiting for, not a gotcha),
and §4's [`ai_slop` card](#ai-slop-card) opens with the between-changes mechanism before
showing the four kinds. Admitting it in §1 matters; fixing only §4 leaves the §1 claim
overpromising.

## Live state of the vault

Lead-verified 2026-12-13/14.

- **No target record changed after 2026-12-13 19:46** (file mtimes), so all five
  researchers' reads remain current and no re-absorption is needed unless something lands
  before applying.
- **All seven live `claim:` fields still carry the old wording** (quoted from
  frontmatter), including `"up-front"`, `"agent hijacking"`, the `"slop categories"` typo
  claim, and the unqualified `"explicitly chooses code quality"`. The Dec-12 cards'
  recommended rewrites were deliberately deferred "to dictation". This request names
  claim updates as in scope, which reopens that default.
- `sase_blog_contents.md:139` is still `## 4. Why SASE is still NOT ready?`; the album
  label (`sase_blog_zettel.md:89`) is still `🛑 Why SASE is still NOT ready?`, and the
  album label and description (`sase_blog_zettel.md:88–90`) are unchanged.
- **Exact visible roots on the cross-section records:**
  `optimal_experience_not_optimal_performance` has exactly **two** (Dec-8 19:17 fold
  verdict + Dec-8 19:17 PROPOSED CLAIM — gem's one-root hide list was incomplete);
  `swes_build_the_software_factory` has **one** (Dec-8 19:17 intro-frame verdict).
- `sase_is_too_complex` and `fighting_slop` each carry a visible Dec-13 19:46
  section-renumbering one-liner beside their Dec-12 card; the other four `not_ready`
  records have one visible Dec-12 card each.
- **`bob-cli-xs.12` ("Migrate sase_blog_zettel on the live vault") is IN_PROGRESS**,
  depending on `.3` and `.5` (both IN_PROGRESS) and blocking `.13` ("Retire the arrow
  lines, settle memory, accept on the live vault"). Its description: previewed typed
  operations with saved inverses and zero lost notes — mid-migration edits would fight
  its note-for-note comparison. cld's
  [timing guard](#mechanics-and-ordering-for-the-applying-agent) is live, not
  hypothetical.
- **Bryan's own tasks settle two disagreements.** The `^define-master-factory` task text
  says **"to intro section"** — settling the intro-vs-§1 placement question in favor of
  the intro. "Move line/commit counts to 'SASE is too Complex' beat" is an open sub-item
  under `^v1-why-sase-not-ready` (the counts move wins over grk's objection).
- *The Master Algorithm* is **not** in the Bob ref library (`bob ref find`: not found;
  says nothing about whether Bryan has read it).
- **Decisions roster re-read:** none of the 33 decisions governs blog prose.
  `decisions:corpus-before-mechanism` (deletion arc) and
  `decisions:agents-sync-publish-only` remain the receipts behind Delete Stuff and the
  compat-cruft exhibit.

## The pass

### Mechanics and ordering for the applying agent

1. **Timing check first.** `sase bead read bob-cli-xs.12` and `sase agent list`. The
   migration phase was IN_PROGRESS but waiting on `.3`/`.5` at 2026-12-13 21:45. If
   an agent is actively migrating the album, **wait for `bob-cli-xs.12` and `.13` to
   close** before touching it; if the migration has finished, also set each touched
   record's `placement` from its new card's **Job:** line (all under the
   140-character limit per cld).
2. **Re-read the eight record files** plus `sase_blog_contents.md`. If any note
   landed after 2026-12-13 19:46, absorb it before hiding anything.
3. **[Companion writes](#companion-edits)** (album label envelope with `-d` preview,
   contents H2), then per record: `bob records update sase_blog_zettel <stem> -s
   'claim=…' -n '<card>'
   -d`, inspect, then apply without `-d`. Signed notes must go through the CLI (`obsidian.md`
   memory); pass card text as single structured arguments from a script.
4. **Raw-edit the 11 ` #hide` tags** per [the manifest](#hide-manifest). Tagging an
   existing root is not adding a note, so no CLI verb is needed (close-pass precedent).
   Do not touch `status:`, `section:`, children, or the generated track files.
5. **`bob albums sync`** (preview with `-d` first), then `bob records check` and
   `bob albums check` — zero errors expected; cld ran the near-identical pass on a
   throwaway vault copy cleanly. Confirm one visible card per touched record in
   `tracks/section/not_ready.md` and the updated Optimal Experience entry in the
   `what` track.
6. **No manual git push** — `bob-vault-sync.service` owns sync; `git -C ~/bob
   status` should show no surprises.

### Claims to set

7 records, `bob records update … -s 'claim=…'`, preview with `-d`.

1. **`sase_is_too_complex`** (the live "up-front" wording is attackable — the
   file-size cap existed early; the missing policy was feature-level):

   ```text
   My biggest failure in building SASE was never designing a policy for saying no to a feature. The `toobig_split` routine keeps my files small, but nothing kept the number of features small.
   ```

2. **`breadth_and_depth`** (the card's two recommended fixes: "and", "a long way"):

   ```text
   I have taken a breadth-first approach with SASE, exploring whichever areas of agentic development that I had use for at the time, and a little attention goes a long way nowadays.
   ```

3. **`delete_stuff`** (the live claim still names agent hijacking, which §3 keeps as
   a feature; reasoning: `decisions:corpus-before-mechanism`):

   ```text
   I should delete before I build: SASE already built and then removed two ways for agents to recall old context once it was clear nothing needed them, and more features deserve the same fate.
   ```

4. **`ai_slop`** (the four kinds move into the topic sentence; typo fixed):

   ```text
   I've noticed four kinds of AI slop (backward-compatibility cruft, unused features, duplicated logic, and prompt debt), and SASE has fallen victim to every one of them.
   ```

5. **`fighting_slop`** (`toobig_split` belongs to beat 1; bead triage — Bryan's
   2026-12-04 "Mention bead triage!" note — takes its slot):

   ```text
   Feature flags, custom linters (e.g. `symvision`), bead triage, and feature usage tracking (e.g. `sase footprint`) are useful tools in our "slop fighting" arsenal.
   ```

6. **`mentors`** (the live claim reads like an ad; the warning is the content):

   ```text
   Mentors are SASE's automated code reviewers: background agents that review a commit and leave comments for me to accept or reject one by one. They are fully built, and I don't recommend them.
   ```

7. **`optimal_experience_not_optimal_performance`** (section `what`; the §1 half of
   the contradiction — keeps Bryan's "code quality" vocabulary, adds the
   priority-not-guarantee admission):

   ```text
   SASE deliberately trades speed, both of implementation and of response, for code quality, scalability, and token efficiency — and I pay for that trade in waiting. That's a priority, not a guarantee: SASE's own code still has slop in it.
   ```

   *Alternative* (gem), if Bryan prefers zero word-level tension with §4: swap
   "code quality" for "operator control and per-change rigor", which also matches
   the record's own title. *Fallback* if §1 runs long: cut the record — its triage
   vote was a borderline `2F 2C 1L` — leaving `Mayor vs Cockpit` intact.

### Cards to append

8 cards, `bob records update … -n '<card>'`.

Pass each block as **one** structured subprocess argument (backticks, apostrophes);
preview with `-d`. Bob signs and dates the lead; no leading `- ` or timestamp. Refer
to sections by name or "earlier" where the prose will quote it — `tools/blog_import`
strips section numbers at publish (cld).

#### Too Complex card

`sase_is_too_complex` (⚓, beat 1 of 2):

```text
⚓ Anchor · Not-ready beat 1 of 2, the opener and the diagnosis · Carries: [[sase_blog_zettel/breadth_and_depth|Breadth and Depth]], [[sase_blog_zettel/delete_stuff|Delete Stuff]]. — **Job:** answer the heading "Why SASE falls short of the master factory" for someone deciding whether to depend on SASE, then own the one failure that explains the rest.
  - **Open with:** a one-line gloss of the master factory (the intro owns the real definition — [[sase_blog_v1_draft#^define-master-factory]] must land before this heading publishes), then the pivot: SASE isn't it, and more to the point SASE **isn't ready** — use those words; the Conclusion's "this post was never about SASE being ready" and the post's summary line point back to them. Then the warning, said once (the section's only hedge): alpha software with ~1 user, nobody has audited its security, it launches agents with their permission prompts turned off, and it may never be ready.
  - **Counts:** the commit and line totals move here from the intro, next to "~1 user", footnote included (your open sub-item under [[sase_blog_v1_draft#^v1-why-sase-not-ready]]). This also frees intro space for the master-factory definition.
  - **Say:** name the obvious objection and answer it — of course a year-old solo tool is messy; the failure is the missing _feature_ policy, not a missing weekend. You capped file size early (19 days after the first prototype commit), and `toobig_split` still enforces that cap — the files stayed small while the feature list kept growing. One sentence on the earlier quality trade: you chose per-change quality, and the missing feature policy is where that choice broke; SASE takes care of each piece and loses track of the whole ([[sase_blog_zettel/ai_slop|AI Slop]] picks the thread up). Give one dated number: you used about 239 of the 3,755 features in SASE's own catalog from Oct 27 to Dec 12. Then Breadth and Depth as the cause, and Delete Stuff as the fix already under way.
  - **If you want a number that's harder to argue with:** SASE has 570 commands, and 241 of them were never run in those 46 days, by you or by any agent.
  - **Skip:** The Master Algorithm (the intro owns that citation), the master-factory thesis and monorepos (What's left for Software Engineers? owns both), whether Fable 5.2 could be the architect, and any promise to clean up.
  - **Length:** ~200–280 words with both folds. **[VERIFY on publish]:** the intro defines "master factory" before this heading; both usage numbers (research:202612/sase_footprint_two_machines); still no security audit; the moved commit/line totals; and the cap's history (first prototype commit 2025-10-20, `pylimit` added 2025-11-08, both in the dotfiles repo; the standalone sase repo enforced it from day 2, `8b16865255`, 2026-02-15).
```

#### Breadth and Depth card

`breadth_and_depth` (📎 → Too Complex):

```text
📎 Fold → [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] · Not-ready beat 1 of 2, 1–2 sentences right after the failure — **Job:** explain how one person ends up with this much software, without apologizing for exploring.
  - **Say:** you went breadth-first, building in whichever areas you had a use for at the time, and with agents a little attention is enough to grow a whole subsystem.
  - **Claim:** already updated ("and a little attention", "a long way").
  - **Skip:** a second tour of those areas (SASE's Abstractions owns it), bragging about output, and the stale 824/3,732 census in the hidden 2026-12-07 Rec — the anchor carries the current number.
```

#### Delete Stuff card

`delete_stuff` (📎 → Too Complex):

```text
📎 Fold → [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] · Not-ready beat 1 of 2, its last 2–3 sentences — **Job:** end the complexity beat on something you already did, not a promise. This is beat 1's stealable takeaway.
  - **Say:** delete before you build. You built two ways for agents to recall old context, then removed both because nothing you had needed them. Notes loaded by keyword lasted about seven weeks; episode recall lasted about three, and removing it took out about 20,000 lines. The part readers can steal: wait until you have the material before you build the machinery that searches it.
  - **Claim:** already updated; do not name agent hijacking (it stays a feature on [[sase_blog_zettel/agents_are_single_turn|Agents Are Single-Turn]]).
  - **Skip:** the terms "corpus" and "dynamic memory", and naming what you'll delete next. Tell this story only here: the abstractions section's "every wrong way possible" joke sets it up.
  - **[VERIFY on publish]:** `e8c2f14bb6` (keyword notes) and `37973b8b3f` (episode recall; 20,653 lines deleted, tests included). Reasoning: decisions:corpus-before-mechanism.
```

#### AI Slop card

`ai_slop` (⚓, beat 2 of 2):

```text
⚓ Anchor · Not-ready beat 2 of 2, the evidence · Carries: [[sase_blog_zettel/fighting_slop|Fighting Slop]], [[sase_blog_zettel/mentors|Mentors]]. — **Job:** answer "if SASE picks quality over speed, why is its own code sloppy?", then show four kinds of slop, each with one caught example.
  - **Open with:** the contradiction, before a reader finds it. Earlier you said SASE picks quality over speed — and it does, one change at a time. Slop builds up _between_ changes, where few of SASE's checks look. Define AI slop in the same breath. Point back with "earlier", not a section number (publishing strips the numbers).
  - **Say:** the four kinds from your 2026-12-04 note, one example each. Start with the one that proves the mechanism:
    - **Duplicated logic:** 13 copies of one small helper, `is_relative_to`, which Python's standard library already has. They arrived one at a time, in 13 separate commits from May to October 2026 — no commit ever added two, and every one passed checks the day it landed.
    - **Backward-compatibility cruft:** the import half of agent syncing. Two generations of it were kept working for no remaining users until you deleted it on 2026-09-05 (about 15,000 lines; decisions:agents-sync-publish-only).
    - **Prompt debt:** explain the term first (stale instructions that agents keep obeying). Your best example is this post: one task you finished by dictating in June became a "dictation is non-negotiable" rule that research agents kept repeating for months ([[ref/chat/why_agents_say_dictate|Why research agents keep telling you to dictate]]).
    - **Unused features:** Mentors, saved for last.
    One sentence after the four: you chose quality and still shipped slop.
  - **Skip:** "SASE's quality is for _other_ projects" — nearly every recent commit to SASE was made by an agent SASE launched, so that line makes the contradiction worse. Also skip arguing complexity again (beat 1 owns it), other people's slop, and how any tool works (SASE's Abstractions owns that).
  - **Pairs with:** [[sase_blog_zettel/optimal_experience_not_optimal_performance|Optimal Experience, Not Optimal Performance]], which now admits the slop in one clause so this beat reads as the answer.
  - **Length:** ~200–280 words with both folds. **[VERIFY on publish]:** the importer deletion (`b5b3a984f2`; 15,439 lines, tests included), the 13 copies (`git grep -nE 'def _?is_relative_to\(' -- src`), and their one-per-commit history (`git log -G'def _?is_relative_to\(' -- src`).
```

#### Fighting Slop card

`fighting_slop` (📎 → AI Slop):

```text
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, 2–4 sentences woven into the examples, before Mentors — **Job:** answer "so what are you doing about it?" without sounding like it's handled. This is beat 2's stealable takeaway.
  - **Say:** these tools look at the whole codebase instead of one change, which is where the slop builds up — that's the part readers can steal: check the whole, not just the diff. Pair each tool with the slop it catches, then admit the gap:
    - **Feature flags → compatibility cruft.** Every flag comes with a task to delete the old path. 72 of 79 are closed, including the one behind the old importer.
    - **Bead triage → prompt debt.** Agents have filed 63 reports of out-of-date instructions, and about half are closed. (Your 2026-12-04 "Mention bead triage!" note.)
    - **`symvision` → unused code.** It fails the check when nothing uses a public function. One pass in September flagged 26.
    - **`sase footprint` → unused features.** So far it only tracks them; its first deletion list is due Dec 26. Claim tracking, not results.
    - **The gap:** nothing you've built looks across the codebase for duplicated logic, which is how 13 copies got in.
  - **Claim:** already updated (`toobig_split` belongs to beat 1; bead triage is here).
  - **Skip:** a list of tools with no catches, and how beads work (How I use SASE and SASE's Abstractions own that).
  - **[VERIFY on publish]:** flag and report counts (`sase bead list -T flag -s all -n 0`, then `-T memory`), `47e281b7a0` for the 26, and whether Footprint has led to a deletion by then.
```

#### Mentors card

`mentors` (📎 → AI Slop, ends the section):

```text
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, the 2–3 sentences that end the section — **Job:** the post's one "don't use this": a feature you finished, stopped using, and don't recommend. The warning is the point (your 2026-12-08 annotation).
  - **Say:** what mentors are, in half a sentence (background agents that review a commit and leave comments for you to accept or reject one by one). Then that they're fully built, that you deleted your last mentor profiles in August 2026, and that you don't recommend them. The reason is noise: an agent fixes every nit a reviewer raises, and each fix means another commit and another review.
  - **Credit:** the noise argument is Addy Osmani's — quote or footnote [[ref/blogs/solving_code_review_at_anthropic#^h-dcac62073a6d|How the Claude Code team does code review]]. Your part is your 2026-10-23 comment on it: "This feels like the problem I was having with mentors."
  - **Claim:** already updated; it no longer reads like an ad.
  - **Skip:** the usage receipts (kept hidden above; re-measure on publish), calling mentors a plugin (they're core code), and Anthropic's fixes for the noise, which SASE doesn't have.
  - **Before the post goes up:** `docs/guides/get-automated-code-review.md` still recommends mentors with no warning — a sase-docs follow-up, not a zettel write.
  - **[VERIFY on publish]:** still no mentor profiles in your config, and `21da671e2b` (2026-08-09) is still the commit that removed the last two.
```

#### Optimal Experience card

`optimal_experience_not_optimal_performance` (📎, section `what`):

```text
📎 Fold → [[sase_blog_zettel/mayor_vs_cockpit|Mayor vs Cockpit]] · one named design trade — **Job:** state the speed-for-quality trade without contradicting the not-ready section's slop confession or the 96% self-hosting receipt.
  - **Why this changed:** "SASE explicitly chooses code quality" contradicted [[sase_blog_zettel/ai_slop|AI Slop]] (your 2026-12-13 comment on the not-ready report: "we need to figure something out to fix/address this contradiction"). The claim now says what SASE picks when it has to choose, what that costs, and that picking quality isn't the same as always getting it.
  - **Say:** the trade, the waiting, and one admission clause — SASE's own code still has slop; the not-ready section explains why (rigor is per-change; slop builds up between changes). Stop there.
  - **Skip:** "what SASE gives _other_ projects" — SASE is mostly built by SASE, so that escape hatch collapses on contact with the self-hosting receipt.
  - **Fallback:** if the What-is-SASE section runs long, cutting this record is clean (its triage vote was a borderline 2F 2C 1L) and leaves Mayor vs Cockpit intact.
```

#### Software Factory card

`swes_build_the_software_factory` (📎, section `intro`):

```text
📎 Fold → intro frame of [[sase_blog_contents]] · the factory definitions, stated once — **Job:** define "software factory" and now also "master factory" before the not-ready heading uses the term; the Alt home stays the opening bridge of [[sase_blog_zettel/sase_is_a_meta_harness|SASE Is a Meta-Harness]].
  - **Say:** a software factory takes intent and domain knowledge as inputs. Then the master factory, crediting Pedro Domingos's _The Master Algorithm_ as the inspiration for the idea of a universal one: a factory any company could plug into, where what you bring — your users, your product, your market — arrives as **plugins** (What's left for Software Engineers? pays this off), and nobody has built it; SASE isn't it either.
  - **Depends:** the new §4 heading "Why SASE falls short of the master factory" publishes only after this definition lands ([[sase_blog_v1_draft#^define-master-factory]], intro). Moving the intro's commit/line totals into the Too Complex beat frees the space.
  - **Skip:** a book summary, quoting the book before it's captured in ref/ (`bob ref create` first; it isn't in the library), presenting the prediction as fact, and defining the master factory as "every feature" or "no people involved".
```

### Hide manifest

11 roots — match by date + lead text, never by position.

After the new cards land and are checked, append exact lowercase ` #hide` to the end
of each root lead line (children ride along). Never alter signed note text.

| Record | Roots to hide | Count |
| --- | --- | ---: |
| `sase_is_too_complex` | Dec-12 13:00 card; Dec-13 19:46 renumbering note | 2 |
| `breadth_and_depth` | Dec-12 13:00 card | 1 |
| `delete_stuff` | Dec-12 13:00 card | 1 |
| `ai_slop` | Dec-12 13:00 card | 1 |
| `fighting_slop` | Dec-12 13:00 card; Dec-13 19:46 renumbering note | 2 |
| `mentors` | Dec-12 13:00 card | 1 |
| `optimal_experience_not_optimal_performance` | Dec-8 19:17 fold verdict; Dec-8 19:17 PROPOSED CLAIM | 2 |
| `swes_build_the_software_factory` | Dec-8 19:17 intro-frame verdict | 1 |
| **Total** | | **11** |

Do not pre-commit to a hidden-note total: cld's throwaway-vault trial reported 28
with a smaller scope and grk projected 31 for the `not_ready` track alone — the
counts differ by scope and track. Verify by the invariant instead: **exactly one
visible card per touched record** and zero check errors.

### Companion edits

Same sitting — the heading and label must not drift.

| Target | Write |
| --- | --- |
| `~/bob/sase_blog_contents.md:139` | `## 4. Why SASE falls short of the master factory` (direct edit; the file is prose, so the signed-note rule does not apply; keep the six `→ [[…]]` link lines). |
| Album `not_ready` label (`~/bob/sase_blog_zettel.md`) | `bob albums update sase_blog_zettel` with `{"op":"choice.set","field":"section","value":"not_ready","set":{"label":"Why SASE falls short of the master factory"}}` — omit `emoji` so 🛑 stays; keep the key `not_ready` and update the description to `Honest limits: complexity and slop are why this factory falls short of the master factory.` |
| `~/bob/sase_blog_v1_draft.md` | Mark `^address-actionable` `[x]`; add a dependency note under `^define-master-factory` (the §4 heading now depends on it, plus the three definition ingredients). The counts sub-item under `^v1-why-sase-not-ready` stays open — the card carries the cue; the prose move happens at drafting. |

### Out of scope

Drafting §4 prose, marking anything `placed` (§4 is still TODO),
capturing *The Master Algorithm* (`bob ref create` happens before the intro sitting
that quotes it), the security-audit task, the mentors docs-guide warning (follow-up
when the post lands), and the contents-PDF §5 marks (separate sitting).

## Open questions with recommended defaults

| Question | Recommended default |
| --- | --- |
| Run before or after the `bob-cli-xs` migration? | Check `bob-cli-xs.12`/`.13` immediately before applying. If the album isn't being actively migrated, run now (the pass is reversible — hides, not deletions); if it is, wait for both to close and then also set `placement` from the Job: lines. Never during. |
| Who applies? | One agent, one sitting, via the `bob` CLI (the vault is not a SASE-linked repo; no `/sase_repo`). |
| Adopt the heading in the post `summary:` line too? | No — "why it still isn't ready" stays; it keeps the plain warning in link previews (cld). |
| Mark anything `placed`? | No — §4 prose doesn't exist yet. |
| Capture *The Master Algorithm* now? | No — `bob ref create` before the intro sitting that cites it; never quote it from memory (cld sourced the famous sentence from a review, not the book). |
| Embed this report's figure anywhere in the vault? | No — the cards carry the same content as text; the figure stays with the research. |
| Hidden-note count target? | None — verify by the one-visible-card-per-record invariant and zero check errors. |

## Disagreements resolved

cdx, cld, grk, mus, gem are the five swarm reports in this directory.

| Question | Split | Resolution (recommended default) |
| --- | --- | --- |
| §4 heading | cdx/cld/grk: adopt Bryan's "falls short of the master factory"; gem: "Why SASE still isn't ready"; mus: keep a plain question, factory callback in the closer | **Adopt Bryan's heading, no "?"** — it's his proposal and it gives the metaphor a mid-post job. Keep the dissenters' substance as card guards: "isn't ready" verbatim in the opener, full warning intact, definition lands in the intro first. Fallback if the definition is cut: "Why SASE still isn't ready". |
| "Other projects" clause | mus keeps a confess-flavored variant; cdx/cld/grk/gem reject | **Reject.** 96% self-hosting (cld re-measured: 9,461/9,893) makes it special pleading. The two-scales resolution replaces it. |
| Claim-edit scope | mus: none (notes only); cld: 3; cdx: 4 + 3 optional; grk/gem: all 7 | **All 7 now.** The request names claim updates as in scope, the cards already hold the wording, and stale claims make the track lie at dictation. |
| `ai_slop` claim wording | cld: two-sentence claim embedding the between-changes mechanism; grk/gem: four-kinds sentence | **Four-kinds claim**; the mechanism lives in the card's opener and in the §1 record's admission clause. cld's variant is the alternative if Bryan wants the mechanism quotable. |
| `optimal_experience` vocabulary | gem: replace "code quality" with "operator control, per-change rigor"; cdx: maintainability rewrite; cld/grk: keep "code quality", qualified | **Keep "code quality" + priority-not-guarantee clause** (it's Bryan's phrase and the intro uses it too); gem's variant noted on the record as the alternative. |
| Move intro commit/line counts into §4? | grk: no (re-quoting isn't new information); cld/gem: yes | **Yes** — it's Bryan's own open task sub-item (`^v1-why-sase-not-ready`), it fixes the card's contradicting "skip" line, and it frees intro space for the definition. |
| Cards replaced | mus: 2; cdx/cld: 3–5; gem: 4 + tidy-up; grk: all 6 | **All six `not_ready` cards + the two cross-section cards** — every visible card then matches its live claim, and the Dec-13 renumbering one-liners get absorbed. |
| Touch `swes_build_the_software_factory` now? | cdx: full card; gem: optional pointer; grk: defer until book captured | **Full card now, hide the Dec-8 verdict** — the heading creates a real dependency that should be visible on the intro track; only the book *capture* defers. |
| File-cap chronology | the Dec-12 report said "day 2"; the live card says 19 days after the first prototype commit | **Use the live card's dotfiles timeline** (2025-10-20 → `pylimit` 2025-11-08); gem verified day-2 is true of the standalone repo (`8b16865255`, 2026-02-15) — both true, name the repo if used. |
| Heading needs Bryan's explicit nod first? | mus: yes (he phrased it as a question); others: proceed | **Proceed via the plan.** Bryan reviews the implementation plan anyway — that is the nod; a separate confirmation round blocks the pass for no added safety. |

## What the lead verified

All checks dated 2026-12-13/14 unless noted.

- **The annotations are exactly the five described**, read from
  `~/bob/ref/chat/sase_blog_why_not_ready.md` (synced `2026-12-14T00:41:12Z`): the
  two page-9 comments are verbatim as
  [quoted above](#what-the-annotations-say); pages 7–8 carry the meta-task
  and two uncommented emphasis highlights.
- **The record, claim, heading, label, migration, visible-root, task, and decisions-roster
  checks** are listed under [Live state of the vault](#live-state-of-the-vault).
- **Figure carried over from gem** ([the two-scales figure](#figure-two-scales))
  re-rendered with the PDF-mirroring config (mermaid-cli 12.0.0): 698×928 px, fit 93.5%,
  inspected as PNG (`figure_two_scales.png` beside this report).

**Inherited, not re-verified by the lead** (each flagged `[VERIFY on publish]` on
its card): the 13 `is_relative_to` copies and their one-per-commit history (cld, at
sase `cbbcdae59a`), the 96% self-hosting re-measurement (cld), flag counts 72/79
(cld), the 63 bead-triage reports, the September symvision 26 (`47e281b7a0`), the
239/3,755 and 570/241 usage numbers (`research:202612/sase_footprint_two_machines`),
the importer deletion `b5b3a984f2` line counts, the mentors deletions `21da671e2b`,
and the file-cap dotfiles chronology. cld's throwaway-vault trial of the
near-identical pass (0 errors, 0 warnings) is reported, not re-run.

## Question and sources

- status: consolidated research (lead synthesis of `__cdx`, `__cld`, `__grk`,
  `__mus`, `__gem` plus the lead's own verification)
- date: 2026-12-13
- question: Best plan to address the actionable annotations (page 9) on the Dec-12
  not-ready consolidated report, updating the `not_ready` records' claims and note
  bullets as necessary.

Sources:

- The five swarm reports in this directory (`__cdx`, `__cld`, `__grk`, `__mus`,
  `__gem`), each read through its registered artifact reference.
- The annotated context report, audited read:
  `research:202612/sase_blog_why_not_ready/sase_blog_why_not_ready.md`.
- Lead verification against the live vault: `~/bob/ref/chat/sase_blog_why_not_ready.md`
  (the five highlights), the eight target record files, `~/bob/sase_blog_contents.md`,
  `~/bob/sase_blog_zettel.md`, `~/bob/sase_blog_v1_draft.md` (task states), and
  `~/bob/ref/notes/sase_blog_zettel_section_not_ready_261212__v2.md` (the two
  adjacent `#task` comments).
- `sase bead read bob-cli-xs.12` (migration phase state, 2026-12-13 ~21:45 EST).
- SASE memory, audited: `obsidian.md` (signed-note rule, vault sync),
  `roster:decisions`. The two receipt decisions were re-read by multiple
  researchers this swarm with matching content, so the lead did not re-read them.
- Attribution checks inherited from researchers: Pedro Domingos's *The Master
  Algorithm* author-hosted prologue (cdx), Ernest Davis's review for the book's
  central-claim wording (cld) — the book itself is uncaptured in `ref/`.
