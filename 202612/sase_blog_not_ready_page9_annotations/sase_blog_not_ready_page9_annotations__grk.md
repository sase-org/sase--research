# Why SASE is still not ready: plan for the page-9 annotations

> **Research query:** What is the best plan to address the actionable annotations on
> the "Why SASE is still NOT ready?" research PDF (Bryan thinks only page 9), by
> updating the six `not_ready` album records as needed — rewriting `claim:` and
> adding or replacing note bullets — using
> `research:202612/sase_blog_why_not_ready/sase_blog_why_not_ready.md` as context?

![Flowchart of the research PDF's highlights: the page 7 comment is this swarm, the page 8 highlights are emphasis, and the two page 9 comments update the Too Complex, AI Slop, and Fighting Slop cards plus the album heading and the Optimal Experience sibling.](figure_disposition.png)

## Bottom line

**Verdict: build.** Bryan's guess is right: on the research PDF, the only comments
that change the `not_ready` records are the two on page 9. One applying agent, one
sitting, after a dry-run of every CLI write.

- **Accept both page-9 comments.** The heading becomes **Why SASE falls short of the
  master factory** (drop the `?`). The quality-versus-slop tension is named in §4
  rather than parenthesized away in §1.
- **Replace three cue cards** (`sase_is_too_complex`, `ai_slop`, `fighting_slop`)
  and **apply all six live `claim:` rewrites** the 2026-12-12 cards already
  recommended. Hide the superseded Dec 12 cards and the two Dec 13 section-number
  one-liners. End state: **one visible card per record**.
- **Required companions, not `not_ready` records:** album section label, contents
  `## 4` heading, and a narrowed `optimal_experience_not_optimal_performance` claim.
  The Master Algorithm citation stays out of §4.
- **Leave the other highlights alone.** Page 7 is this swarm. Page 8 is emphasis of
  arguments the cards already carry. The zettel-snapshot `#task` comments and the
  contents-PDF marks are other documents.

The 2026-12-12 cue-card pass is already on disk (23 hidden notes, live cards dated
13:00). This pass amends that pass for the annotations; it does not rerun it.

## What Bryan annotated

Source of truth for this swarm: Highlights on
`~/bob/lib/chat/sase_blog_why_not_ready.pdf` (12 pages, snapshot of the
consolidated research report), synced into
`~/bob/ref/chat/sase_blog_why_not_ready.md` (5 highlights, synced
2026-12-14T00:41:12Z). Page numbers below are that PDF's pages.

| Page | Mark | Comment | Disposition |
| --- | --- | --- | --- |
| 7 | Highlight on "5 How to write the section" | `#task Address actionable annotations in this section!` | Meta-task. This report. No record write. |
| 8 | Highlight on the file-size / `toobig_split` sentence | none | Emphasis. Keep that argument in beat 1. |
| 8 | Highlight on "5.4 Give each downbeat one forward-facing element" and "confession without a takeaway is throat-clearing" | a lone `<` (continuation marker) | Emphasis. Keep the stealable takeaway in each beat. |
| **9** | Highlight on `"Why isn't SASE ready yet?"` | `Use "Why SASE falls short of the master factory?" heading instead?` plus `I intend to reference the "Master Algorithm" book in the intro or "What is SASE" section I think.` | **Actionable.** Heading + Too Complex card. Book citation is a companion, not a `not_ready` write. |
| **9** | Highlight on the §1 tension bullet | `Yeah, we need to figure something out to fix/address this contradiction.` | **Actionable.** Too Complex, AI Slop, Fighting Slop cards, plus the Optimal Experience sibling. |

Page 9 of the PDF is section **5.7 Optional small fixes** — the items the 2026-12-12
report deferred to Bryan. These two comments are him answering that deferral.

### Related marks on other PDFs (out of this pass)

The v2 zettel-track snapshot
(`~/bob/ref/notes/sase_blog_zettel_section_not_ready_261212__v2.md`, 6 pages) has
two `#task` comments on its page 5, both on the Too Complex opener:

- `Move line/commit counts here!` on `~1 user`
- `Run exhaustive security audit (run until no security threats are found)!` on
  `nobody has audited its security`

The contents snapshots (`sase_blog_contents_261213` and `__v2`) carry many marks on
§5. Those belong to the factory-section sitting, not this one.

## Accept the heading, with three guards

Bryan's heading is a proposal (`instead?`). Accept it. "Falls short of the master
factory" is the post's own vocabulary: live §5 already says the master factory is
bootstrapped, "each factory's most important product being a slightly better
factory," and SASE's purpose is building the next SASE. Putting that phrase on §4
makes the section a hinge into §5 instead of a free-floating product warning.

**Guards, all on the Too Complex card:**

1. **Drop the `?`.** The current album label `Why SASE is still NOT ready?` is not a
   question; cld already flagged that. Bryan's proposed string used `?` as a
   proposal marker. The heading to write is `Why SASE falls short of the master
   factory`.
2. **Gloss in the opener, then the alpha warning.** Readers who jump to §4 from the
   TOC will not have §5 yet. First sentence: a factory whose product is a better
   factory. Second beat of the opener: unaudited alpha, ~1 user, permission prompts
   off, may never be ready. That warning stays the section's only hedge. The heading
   change does not bury it.
3. **Skip the book and skip §5's thesis.** The Master Algorithm citation belongs in
   the intro or in §1, exactly as Bryan wrote. `inspired_by_the_sase_paper` already
   owns Hassan et al.; the book is a second, different analogy and should land on
   `swes_build_the_software_factory` (the intro factory definition), not on the
   namesake-paper fold and not in §4.

`The Master Algorithm` (Pedro Domingos, 2015) is **not** in the Bob reference
library (`bob ref find` on the title, the author, and "master factory" all returned
`not_found`). Absence from `ref/` is not proof unread. If the intro cites it,
capture the book first (`bob ref create`) so the Highlights pipeline can own the
page.

## Address the contradiction by using it

cld's deferred fix was one clause in §1: "what SASE is built to give *other*
projects." Bryan's comment is stronger: the contradiction needs a real address.

The live claims, read together, are what a skeptical reader will quote:

- `optimal_experience_not_optimal_performance` (section `what`): "SASE explicitly
  chooses code quality, scalability, and token efficiency over speed of
  implementation and/or response."
- `ai_slop` (section `not_ready`): SASE has fallen victim to every slop category.

Those can both be true if the quality choice is a **policy for the work SASE
produces** (agent output, file-size and symbol linters, waiting for a better
patch) and SASE's own tree is the **first exhibit that the policy did not hold** —
because, as beat 1 already says, there was a file-size policy and no feature
policy. That is the confession §4 is for. Hiding it in a §1 parenthetical wastes
it.

**Split the work:**

| Place | Job |
| --- | --- |
| `optimal_experience_not_optimal_performance` | Narrow the claim to the trade in the work SASE produces, paid for in waiting. |
| Too Complex card | One sentence after the failure: that quality trade is what I chose; the missing feature policy is where I broke it. |
| AI Slop card | The four kinds are the exhibit. One sentence: I chose quality and still shipped slop. |
| Fighting Slop card | These tools are how the quality choice is supposed to work; the remaining gap is part of falling short. Keep the stealable-toolkit takeaway (page 8). |

Do not add a fifth hedge. The 2026-12-04 claims review already asked for at most
one self-deprecation per section; the opener still owns it.

## Per-record plan

Live state, re-read 2026-12-13: each record already has a 2026-12-12 cue card.
`claim:` is still the old wording. Two Dec 13 one-liners (Too Complex: monorepos
now live in §5; Fighting Slop: bead how-to now lives in §3 and §2) sit visible
beside those cards and should be absorbed.

Apply `claim:` on all six. Replace the three cards the annotations touch. For
Breadth, Delete Stuff, and Mentors, a short "claim applied" note is extra clutter;
set `claim:` and leave their Dec 12 cards in place, then edit each card's
**Recommended change** line only if the applying agent is already rewriting that
file's visible bullet. Cleaner: replace all six cards so every visible bullet
matches the live claim. That is the default below.

### Claims to set (`bob records update … -s`)

Preview every `-s` with `-d`.

**`sase_is_too_complex`**

```text
My biggest failure in building SASE was never designing a policy for saying no to a feature. The `toobig_split` routine keeps my files small, but nothing kept the number of features small.
```

**`breadth_and_depth`**

```text
I have taken a breadth-first approach with SASE, exploring whichever areas of agentic development that I had use for at the time, and a little attention goes a long way nowadays.
```

**`delete_stuff`**

```text
I should delete before I build: SASE already built and then removed two ways for agents to recall old context once it was clear nothing needed them, and more features deserve the same fate.
```

Reasoning for that deletion arc is `decisions:corpus-before-mechanism`. Do not
name agent hijacking; that feature stays on
`agents_are_single_turn`.

**`ai_slop`**

```text
I've noticed four kinds of AI slop (backward-compatibility cruft, unused features, duplicated logic, and prompt debt), and SASE has fallen victim to every one of them.
```

The backward-compat example remains the deleted agents-sync import leg
(`decisions:agents-sync-publish-only`).

**`fighting_slop`**

```text
Feature flags, custom linters (e.g. `symvision`), bead triage, and feature usage tracking (e.g. `sase footprint`) are useful tools in our "slop fighting" arsenal.
```

**`mentors`**

```text
Mentors are SASE's automated code reviewers: background agents that review a commit and leave comments for me to accept or reject one by one. They are fully built, and I don't recommend them.
```

### Cards to append (`-n`), then hide the old visible roots

Pass each card as one structured argument. Bob signs the lead; do not include a
leading `- ` or a timestamp. After the six appends land, raw-edit ` #hide` onto
the Dec 12 13:00 roots and the two Dec 13 19:46 one-liners. Match by date and
lead text.

#### Too Complex (anchor, beat 1 of 2)

```text
⚓ Anchor · Not-ready beat 1 of 2, the opener and the diagnosis · Carries: [[sase_blog_zettel/breadth_and_depth|Breadth and Depth]], [[sase_blog_zettel/delete_stuff|Delete Stuff]]. — **Job:** answer the heading "Why SASE falls short of the master factory" for someone deciding whether to depend on SASE, then own the one failure that explains the rest.
- **Open with:** a five-word gloss of master factory ("a factory whose product is a better factory"), then the warning, said once: SASE is alpha software with ~1 user, nobody has audited its security, it launches agents with their permission prompts turned off, and it may never be ready. That is the only hedge the section needs.
- **Say:** you capped file size early (19 days after the first prototype commit), and `toobig_split` still enforces that cap. But you never had a policy for saying no to a _feature_, so the files stayed small while the feature list kept growing. One sentence on the §1 trade: you chose quality in the work SASE produces, and the missing feature policy is where that trade broke for SASE itself. Give one dated number: you used about 239 of the 3,755 features in SASE's own catalog from Oct 27 to Dec 12. Then Breadth and Depth as the cause, and Delete Stuff as the fix already under way.
- **Claim:** already updated; do not reopen "up-front".
- **Skip:** The Master Algorithm (intro / §1 own that citation), defining the master factory or repeating §5's thesis, whether Fable 5.2 could be the architect, the intro's commit and line totals, monorepos (§5 owns them), and any promise to clean up.
- **Length:** ~200–280 words with both folds. **[VERIFY on publish]:** both usage numbers (research:202612/sase_footprint_two_machines), still no security audit, and the cap's history (first prototype commit 2025-10-20, `pylimit` added 2025-11-08, both in the dotfiles repo).
```

#### Breadth (fold → Too Complex)

Keep the Dec 12 job and say-block. The live card's recommended wording is now the
claim. New card:

```text
📎 Fold → [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] · Not-ready beat 1 of 2, 1–2 sentences right after the failure — **Job:** explain how one person ends up with this much software, without apologizing for exploring.
- **Say:** you went breadth-first, building in whichever areas you had a use for at the time, and with agents a little attention is enough to grow a whole subsystem.
- **Claim:** already updated (`and a little attention`, `a long way`).
- **Skip:** a second tour of those areas (§3 owns it), bragging about output, and the 824 of 3,732 figure in the hidden 2026-12-07 Rec. It's out of date; the anchor has the current number.
```

#### Delete Stuff (fold → Too Complex)

```text
📎 Fold → [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] · Not-ready beat 1 of 2, its last 2–3 sentences — **Job:** end the complexity beat on something you already did, not a promise. This is beat 1's stealable takeaway.
- **Say:** delete before you build. You built two ways for agents to recall old context, then removed both because nothing you had needed them. Notes loaded by keyword lasted about seven weeks; episode recall lasted about three, and removing it took out about 20,000 lines. The part readers can steal: wait until you have the material before you build the machinery that searches it.
- **Claim:** already updated. Do not name agent hijacking.
- **Skip:** the terms "corpus" and "dynamic memory", and naming what you'll delete next. Tell this story only here: §3's "every wrong way possible" joke ([[sase_blog_zettel/memory|AGENTS.md Files are Not Enough]]) sets it up.
- **[VERIFY on publish]:** `e8c2f14bb6` (keyword notes, 2026-04-12 to 05-31) and `37973b8b3f` (episode recall, 2026-05-26 to 06-15; 20,653 lines deleted, tests included). The reasoning is in decisions:corpus-before-mechanism.
```

#### AI Slop (anchor, beat 2 of 2)

```text
⚓ Anchor · Not-ready beat 2 of 2, the evidence · Carries: [[sase_blog_zettel/fighting_slop|Fighting Slop]], [[sase_blog_zettel/mentors|Mentors]]. — **Job:** make "falls short" concrete: define AI slop in one sentence, then name four kinds, each with one example you caught in SASE. This beat is the exhibit that the §1 quality trade did not hold for SASE's own tree.
- **Say:** the four kinds from your 2026-12-04 note, one example each:
  - **Backward-compatibility cruft:** the import half of agent syncing. Two generations of it were kept working for no remaining users until you deleted it on 2026-09-05 (about 15,000 lines).
  - **Duplicated logic:** 13 copies of one small helper, `is_relative_to`, which Python's standard library already has.
  - **Prompt debt:** explain the term first (stale instructions that agents keep obeying). Your best example is this post: one task you finished by dictating in June became a "dictation is non-negotiable" rule that research agents kept repeating for months ([[ref/chat/why_agents_say_dictate|Why research agents keep telling you to dictate]]).
  - **Unused features:** Mentors, saved for last.
  One sentence after the four: you chose quality and still shipped slop.
- **Claim:** already updated; the four kinds live in the topic sentence.
- **Skip:** arguing complexity again (beat 1 owns the missing feature policy), other people's slop, how any tool works (§3 owns that), and disarming the contradiction only in §1.
- **Length:** ~200–280 words with both folds. **[VERIFY on publish]:** the importer deletion (`b5b3a984f2`; 15,439 lines, tests included) and the 13 copies (`git grep -nE 'def _?is_relative_to\(' -- src` in sase).
```

#### Fighting Slop (fold → AI Slop)

```text
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, 2–4 sentences woven into the examples, before Mentors — **Job:** answer "so what are you doing about it?" without sounding like it's handled. These tools are how the quality choice is supposed to work; the remaining gap is part of falling short. This is beat 2's stealable takeaway.
- **Say:** pair each tool with the slop it catches, then admit the gap:
  - **Feature flags → compatibility cruft.** Every flag comes with a task to delete the old path. 72 of 79 are closed, including the one behind the old importer.
  - **Bead triage → prompt debt.** Agents have filed 63 reports of out-of-date instructions, and about half are closed.
  - **`symvision` → unused code.** It fails the check when nothing uses a public function. One pass in September flagged 26.
  - **`sase footprint` → unused features.** So far it only tracks them; its first deletion list is due Dec 26. Claim tracking, not results.
  - **The gap:** nothing you've built catches duplicated logic.
- **Claim:** already updated (`toobig_split` belongs to beat 1; bead triage is here).
- **Skip:** a list of tools with no catches, and how beads work (§3 and §2 own that).
- **[VERIFY on publish]:** flag and report counts (`sase bead list -T flag -s all -n 0`, then `-T memory`), `47e281b7a0` for the 26, and whether Footprint has led to a deletion by then.
```

#### Mentors (fold → AI Slop)

```text
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, the 2–3 sentences that end the section — **Job:** the post's one "don't use this": a feature you finished, stopped using, and don't recommend. The warning is the point (your 2026-12-08 annotation).
- **Say:** what mentors are, in half a sentence (background agents that review a commit and leave comments for you to accept or reject one by one). Then that they're fully built, that you deleted your last mentor profiles in August 2026, and that you don't recommend them. The reason is noise: an agent fixes every nit a reviewer raises, and each fix means another commit and another review.
- **Credit:** the noise argument is Addy Osmani's, so quote or footnote [[ref/blogs/solving_code_review_at_anthropic#^h-dcac62073a6d|How the Claude Code team does code review]]. Your part is your 2026-10-23 comment on it: "This feels like the problem I was having with mentors."
- **Claim:** already updated; the live claim no longer reads like an ad.
- **Skip:** the usage receipts (kept in a hidden note above), calling mentors a plugin (they're core code), and Anthropic's fixes for the noise, which SASE doesn't have.
- **Before the post goes up:** `docs/guides/get-automated-code-review.md` still recommends mentors with no warning. Add one. That is a sase-docs follow-up, not a zettel write.
- **[VERIFY on publish]:** there are still no mentor profiles in your config, and `21da671e2b` (2026-08-09) is still the commit that removed the last two.
```

## Required companions

These are not `not_ready` records. Do them in the same sitting so the heading and
the contradiction do not drift.

| Target | Write | How |
| --- | --- | --- |
| Album schema `not_ready` choice | Label `🛑 Why SASE falls short of the master factory`. Description: `Honest limits: complexity and slop are why this factory falls short of the master factory.` | `bob albums update sase_blog_zettel` with a guarded envelope, preview `-d`. Then `bob albums sync` so the generated track title follows. Do not hand-edit `tracks/section/not_ready.md`. |
| `~/bob/sase_blog_contents.md` | `## 4. Why SASE falls short of the master factory` | Direct edit. This file is `type: prose`; the signed-note rule does not apply. Keep the six `→ [[sase_blog_zettel/…]]` lines. |
| `optimal_experience_not_optimal_performance` | Claim: `SASE trades speed of implementation and of response for code quality, scalability, and token efficiency in the work it produces, and I pay for that trade in waiting.` Plus a signed note that §4 owns the confession that SASE's own tree has slop. | `bob records update sase_blog_zettel optimal_experience_not_optimal_performance -s 'claim=…' -n '…'` |
| Intro factory fold, later | One-line Master Algorithm analogy on `swes_build_the_software_factory`, after the book is in `ref/`. | Out of this sitting. |

## What to leave alone, and why

**Page 8 highlights.** They underline arguments the cards already make (file-size
policy was not enough; each downbeat needs a stealable takeaway). No extra bullet.

**Zettel-snapshot `#task Move line/commit counts here!`.** The intro already spends
the 19K-commit / 4.2M-line totals, with a publish-day `[VERIFY]`. Re-quoting them
beside `~1 user` is not new information; the 2026-12-12 report said so, and the
Too Complex skip list already says so. Keep `~1 user` in the opener. Keep the
breakdown in the intro.

**Zettel-snapshot `#task Run exhaustive security audit…`.** That is an engineering
task, not a zettel update. The opener still says nobody has audited SASE, and the
Too Complex card still `[VERIFY]`s that. Do not file a fake close in the album.

**Contents-PDF marks on §5.** Separate sitting. The RSI wording comment there
("SASE was built to support RSI") is compatible with this heading; it does not
need a `not_ready` write.

**`placed`.** Still reserved for claims covered in article prose. §4 is `TODO`.

**Spine prose.** Cue cards stay the dictation surface. Do not draft §4 in
`sase_blog_contents.md` in this pass.

**Mentors guide warning.** Still a sase-docs follow-up when the post lands, as the
Mentors card already says.

## Mechanics for the applying agent

1. Re-read the six record files. If any note landed after this report, absorb it
   before hiding anything.
2. Companion writes first: album envelope (`-d`, then apply), contents H2, Optimal
   Experience claim + note.
3. For each of the six stems: `bob records update sase_blog_zettel <stem> -s 'claim=…' -d`,
   then without `-d`. Then `-n` the new card, preview `-d`, then apply. Cards
   contain backticks and apostrophes; pass them as structured arguments from a
   script.
4. Raw-edit ` #hide` onto the six Dec 12 13:00 roots and the two Dec 13 19:46
   one-liners. Only note *additions* must go through the signed CLI
   (`obsidian.md`); tagging an existing root is not adding a note. Do not touch
   `status:` or `section:` on the six records. Do not hand-edit the track file.
5. `bob albums sync`, then `bob records check` and `bob albums check`. The
   not-ready track should show exactly one visible bullet per record. Hidden-note
   count becomes 23 + 8 = **31** (the six Dec 12 cards and two Dec 13 one-liners
   join the existing 23).
6. Vault sync is automatic (`bob-vault-sync.service`).

## Alternatives considered

| Option | Why not the default |
| --- | --- |
| Keep `Why SASE is still NOT ready?` and treat the heading comment as a maybe | Bryan answered the deferred heading question. The install-warning still lives in the opener. |
| Hybrid heading `Why SASE is still not the master factory` | Adds nothing the gloss does not already do, and keeps "not ready" in the H2 after Bryan replaced it. |
| Disarm the contradiction only in §1 (cld's one clause) | Bryan asked to figure something out. The confession is §4's job. Narrowing Optimal Experience is the §1 half; naming the break is the §4 half. |
| Claim edits after dictation only (2026-12-12 default) | This request names `claim:` updates as in-scope, the spoken sentences do not exist yet, and the cards already hold the wording. |
| Delta notes beside the Dec 12 cards | Breaks the one-visible-card rule a second time (the Dec 13 one-liners already did). Replace, then hide. |
| Cite The Master Algorithm in the Too Complex opener | Bryan placed that citation in intro / §1. The book is also uncaptured in `ref/`. |

## Open questions with recommended defaults

| Question | Default |
| --- | --- |
| Heading punctuation | No `?`. |
| Touch Optimal Experience in the same sitting? | Yes. The contradiction is otherwise half-fixed. |
| Apply the six `claim:` rewrites in the same sitting? | Yes. |
| Capture The Master Algorithm now? | No. Follow-up on the intro factory fold, after `bob ref create`. |
| Move intro LOC totals into the opener? | No. |
| Mark anything `placed`? | No. |
| Draft §4 prose in this pass? | No. |

## Sources

- `research:202612/sase_blog_why_not_ready/sase_blog_why_not_ready.md` — cue-card
  pass and the deferred optional fixes (audited read).
- `~/bob/ref/chat/sase_blog_why_not_ready.md` and
  `~/bob/lib/chat/sase_blog_why_not_ready.pdf` — the five highlights; page 9 is
  section 5.7.
- `~/bob/ref/notes/sase_blog_zettel_section_not_ready_261212__v2.md` — the two
  page-5 `#task` comments on the zettel snapshot, listed so they are not lost.
- Live records in `~/bob/sase_blog_zettel/` for the six `not_ready` stems plus
  `optimal_experience_not_optimal_performance`, `swes_build_the_software_factory`,
  `swes_only_build_factories_now`, `recursive_sase_improvement`,
  `inspired_by_the_sase_paper`, `mayor_vs_cockpit`.
- `~/bob/sase_blog_contents.md` §4–§5 and `~/bob/sase_blog_zettel.md` (album
  `not_ready` label).
- `~/bob/sase_blog_zettel/tracks/section/not_ready.md` — 6 zettels, 23 hidden
  notes, heading still the old string.
- Prior research, audited:
  `research:202612/sase_blog_conclusion_annotation_merge/sase_blog_conclusion_annotation_merge.md`
  (accept annotations unless a strong reason; contents is prose; intro/§5 own the
  master-factory definition),
  `research:202612/sase_blog_zettel_claims_review/sase_blog_zettel_claims_review.md`
  (one self-deprecation per section; promote the four slop kinds into the claim;
  Optimal Experience belongs in design principles).
- SASE memory, audited: `obsidian.md`, `roster:decisions`,
  `decisions:corpus-before-mechanism`, `decisions:agents-sync-publish-only`.
- `bob ref find` on `The Master Algorithm`, `Pedro Domingos`, and `master factory`.

Library check: 0 of 3 candidates already in the library (0 finished).
