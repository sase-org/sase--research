# SASE blog Conclusion, second proofread: consolidated edit list

> **Research query:** A friend has just finished proofreading the "Conclusion" section
> of the SASE blog post (notes in `~/bob/ref/notes/sase_blog_contents_261212.md`). In a
> second proofread, which edits should be made? The planner agent should execute them in
> `~/bob/sase_blog_contents.md`, using plan decisions to let the author control the
> riskiest ones.

![Infographic summarizing the second proofread: 15 routine edits to apply, 5 author decisions with recommended defaults (closing line, thesis strength, section split, self-hosting, jelly metaphor), the author's voice to keep, and checks to make before publication](sase_blog_conclusion_proofread_round2_infographic.png)

## Bottom line

**Verdict: build. Apply the edits.** All five researchers and my own read agree the
friend's 15 annotations are a genuine, mostly correct pass; nothing argues for leaving
the Conclusion as is.

The planner should write **one small tale** against `~/bob/sase_blog_contents.md` that:

- executes the [15 auto-apply edits](#auto-apply-edits) (A1–A15) unconditionally. The
  softest of them is the [silver-lining bridge](#silver-lining-bridge), and the plan
  body should name it so Bryan can strike it at review;
- gates the riskiest changes behind **exactly five**
  [plan decisions](#plan-decisions), in order of importance:
  - [`closing_line`](#closing-line) — what the post's last line should be. Default
    `next_title`.
  - [`thesis_strength`](#thesis-strength) — whether the bold thesis says "is" or "may
    be" the ONLY job. Default `hedge`.
  - [`section_split`](#section-split) — whether the factory argument gets its own H2
    before a shorter Conclusion. Default `question_heading`.
  - [`self_hosting`](#self-hosting) — how to handle "SASE already works this way" and
    its commit stat. Default `reframe`.
  - [`jelly_metaphor`](#jelly-metaphor) — what the jelly stands for. Default
    `reader_jelly`.

The sixth-riskiest edit, moving the [job ask](#job-ask), is applied automatically; the
plan body must present its two credible alternates so Bryan can redirect at review.
Five further items are reported to Bryan rather than edited; they are in the
[pre-publish checklist](#pre-publish-checklist).

## Target file and limits

**Target:** `/home/bryan/bob/sase_blog_contents.md`, section `## 6. Conclusion`
(lines 155–186). SHA-256 at research time:
`ae6b5530d1fd481b02c4c2734d68b671dcd1840bae85218eeccf5086f378826d` — identical to the
snapshot all five researchers and the friend reviewed (I re-hashed it myself).

If the hash has drifted when the plan executes, anchor edits by surrounding text, not
line numbers, and preserve any newer author changes. Bryan edits this file from other
machines.

The vault's usual "never write" rule yields here because the request names this file and
this write.

### Do not edit

- The annotation note `~/bob/ref/notes/sase_blog_contents_261212.md`.
- The zettel files under `~/bob/sase_blog_zettel/`.
- Sections 0–5, and everything else outside section 6 (except the one optional TODO
  comment noted in the [pre-publish checklist](#pre-publish-checklist)).
- The `[^self]` numbers and their publish-day TODO, `TODO: Re-derive on publish day!`
  (cld recounted 7,989/8,341 at a newer revision — proof the number drifts; that is what
  the TODO is for).

### Leave alone inside the Conclusion

- "a week or two after this post goes up" — author-owned timing; flag at publish, don't
  silently edit (mus wanted it cut; cdx is right that it's Bryan's call).
- Quote style (straight quotes + logical punctuation is consistent; mus's curly-quote
  pass rejected).
- The fragment run ("Writing the code. Reviewing it.…").
- "I bet it sticks."
- The ego joke and both emojis.
- The "I'm not winding it down" sentence.
- Both Gill quotes and the Anthropic sentence content.
- All URLs.

## Auto-apply edits

Execute these unconditionally (exact old text → new text; each old string is unique in
the file). Where a [decision](#plan-decisions) changes the same sentence, the decision's
branch text wins.

### Opening sentence

**A1** (note 2).

- **Old:** `In my search for control and meaning, what I got after about a year of building SASE is a somewhat depressing conclusion.`
- **New:** `After about a year of building SASE, I've come to a somewhat depressing conclusion.`

Do not just delete the seven words — the leftover "what I got" dangles. "Come to a
somewhat depressing conclusion" is Bryan's own zettel wording.

_Context for the plan body:_ Bryan personally added this clause on 2026-12-12 ~08:26;
the friend's "Remove again?" and 4 of 5 reviewers say cut it (the intro already owns
pride/control/identity, and "meaning" misquotes the intro).

### Scope definition

**A2** (note 4 + word echoes).

- **Old:** `Let me clarify what I mean by "only". I mean the jobs a Software Engineer was once uniquely needed for — the jobs a Product Manager was traditionally never assigned.`
- **New:** `By "only", I mean the jobs a Software Engineer was once uniquely needed for — the ones a Product Manager was traditionally never assigned.`

A bare delete ("Let me clarify. I mean the jobs…") makes "the jobs" momentarily read as
defining *building the factory*; this form keeps the referent unambiguous and kills both
the `mean…mean` and `the jobs…the jobs` echoes (gem).

### Market clause

**A3** (note 5). Delete
`, and knowing your market still matters as much as it ever did` so the sentence ends
`(a good PM was always doing it too).`

The users/product/market triad survives in the master-factory paragraph via
[A8](#plugins-sentence), so nothing is lost (4 of 5 agree; mus dissented).

### De-emphasize us

**A4** (note 6). `_us_` → `us`. Unanimous.

### Silver-lining bridge

**A5** (notes 7, 8): silver-lining bridge + outgrow hedge.

- **Old:** `The first thing building a factory taught me is how fast it outgrows you.`
- **New:** `There's a silver lining, though: the one job we have left is a big one. The first thing building a factory taught me is how fast it can outgrow you.`

Do **not** move the paragraph down — all five agree moving it severs "that chain" in the
next paragraph. The bare phrase "but there's a silver lining" directly before "outgrows
you" is jarring (being outgrown is not good news), so the bridge must say what the good
news is; cld's clause ties it to the thesis.

_Softest auto call:_ grk and mus preferred no bridge, and Bryan once reverted "can
outgrow" on 2026-12-11 — but the friend re-asked and 3 of 5 adopt both. The plan body
should name this edit so Bryan can strike it at review.

### Team agreement and loaded verb

**A6** (new; cdx, cld, mus).

- **Old:** `The team of seven that [built Anthropic's in-house replacement for git](https://www.anthropic.com/research/redesigning-source-control) in five months admits that Claude writes better code than they do, but it was still their job`
- **New:** `The seven people who [built Anthropic's in-house replacement for git](https://www.anthropic.com/research/redesigning-source-control) in five months say that Claude writes better code than they do, but it was still their job`

Fixes the singular-team/plural-they mismatch and replaces "admits", which editorializes
reluctance the source doesn't show.

### RSI lead-in

**A7** (note 10). The new text depends on the [`self_hosting`](#self-hosting) decision.

- **Old:** `If I'm honest about what SASE is for, it's this: SASE's purpose is to build the next SASE (RSI = Recursive SASE Improvement 😄).`
- **New** (when `self_hosting = reframe`, the default): `Taken further, that's really what SASE is for: building the next SASE (RSI = Recursive SASE Improvement 😄).`
- **New** (other branches): `That's really what SASE is for: building the next SASE (RSI = Recursive SASE Improvement 😄).`

Cuts the confessional windup and the "what SASE is for"/"SASE's purpose" duplication.
Keep the RSI parenthetical and emoji — Bryan explicitly requested them in a previous
pass (grk's cut-it view loses 1–4).

### Plugins sentence

**A8** (note 11, synthesis).

- **Old:** `the only expertise that keeps its value may be whatever goes into the plugins: knowing your users, your product, and your market.`
- **New:** `the only expertise that keeps its value may be the domain knowledge encoded in the plugins that hook into it: knowing your users, your product, and your market.`

Adopts the friend's "domain knowledge" but avoids two traps in his literal wording:
"implemented" sounds like engineering (colliding with the very next sentence), and
dropping the triad severs the bridge to "product management" (gem; cdx/cld/mus all kept
the triad too).

### Seems echo

**A9** (new; gem). `That seems honest enough` → `That feels honest enough`
(back-to-back "seems … seems" with the previous sentence).

### Job ask

**A10** (note 14): merge the job ask into the status paragraph.

- **Delete** the standalone paragraph
  `If this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on [my GitHub profile](https://github.com/bbugyi200)).`
- **Append** to the status paragraph, after
  `[open an issue](https://github.com/sase-org/sase/issues/new/choose).`:
  `And if this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on [my GitHub profile](https://github.com/bbugyi200)).`

All five researchers reject the friend's footnote idea: the ask is the one conversion
this section needs, few readers open footnotes, and mkdocs renders footnotes at the very
bottom of the page (gem checked `mkdocs.yml`). Body-merge is the majority default (cld,
grk, mus).

The plan body must present the two credible alternates so Bryan can redirect at review:

- **(a)** gem's italicized `P.S.` placed after the closing line (highest visibility,
  keeps the close uninterrupted);
- **(b)** the friend's footnote on "job search".

This was the sixth-riskiest edit; it lost the decision slot to the
[five plan decisions](#plan-decisions).

### The late Reverend

**A11** (new; cld, [verified](#facts-verified-by-the-lead)).
`the Reverend Jesse Jackson` → `the late Reverend Jesse Jackson` (Jackson died
2026-02-17; Beck says "the late" in the cited episode).

### Jackson footnote overclaim

**A12** (new; cld, cdx). In `[^jackson]`:

- **Old:** `Beck credits Jackson whenever he repeats the line`
- **New:** `Beck credits Jackson when he repeats the line`

Two examples don't prove "whenever".

### Scale footnote link

**A13** (new; cld, gem). In `[^scale]`:

- **Old:** `Anthropic's source control team agrees:`
- **New:** `[Anthropic's source control team](https://www.anthropic.com/research/redesigning-source-control) agrees:`

The footnote quotes them with no link, and `[^scale]` fires before the body introduces
Anthropic.

### Gill disclosure and italics

**A14** (new; cld, gem). In `[^gill]`:

- **Old:** `Harjot Gill on The Pragmatic Engineer:`
- **New:** `Harjot Gill, CEO of CodeRabbit (an AI code-review company), on _The Pragmatic Engineer_:`

Readers should know Gill profits from "human code review is dead". Also italicize
`The Pragmatic Engineer` in `[^jackson]` to match `_Still Burning_`.

### Date rot

**A15** (new; gem). Only when [`self_hosting`](#self-hosting) keeps the sentence
(`reframe`/`keep_as_is`): `since last summer` → `since June 2026` in the body (matches
`[^self]`'s measurement window; the post targets a January 2027 launch, after which
"last summer" is ambiguous).

## Plan decisions

There are **exactly five**, and five is a hard cap:
`docs/reference/work-units/plan-format.md` says "Declare up to five decisions" (I
verified this; cld asserted it, grk proposed 6 and gem 7, which would not validate). The
plan body must mention each decision id or `sase plan validate` warns.

### Frontmatter to paste

Paste into the plan frontmatter; mention each id in the plan body. Ordered by
importance. Full alternate texts the branches need are in the subsections after the
YAML.

```yaml
decisions:
  closing_line:
    ask: What should the post's last line be?
    choices:
      next_title: '"I''m still proud to call myself a Software Engineer, and I''ll be just as proud of whatever they call us next."'
      build_factory: '"I''m still proud to call myself a Software Engineer, even if the title doesn''t last. Whatever we call it next, someone still has to build the factory."'
      not_done: '"The title may change. I''m not done building."'
      minimal: '"I''m still proud to call myself a Software Engineer."'
    default: next_title
    why: It mirrors the post's opening pride line, accepts the title change (fixing the contradiction the friend flagged), and ends looking forward; "one of the last" is an extinction forecast the post itself argues against.
  thesis_strength:
    ask: Should the bold thesis hedge from "is the ONLY job" to "may be the ONLY job"?
    choices:
      hedge: Replace "is the" with "may be the" inside the bold sentence, as annotated
      keep_strong: Keep "is the ONLY job we have left" — already framed by "I think" and scoped by the next paragraph
      hedge_clean: Use "may be" and also drop "I think it's more than that:" so the hedge reads intentionally rather than doubled
    default: hedge
    why: The friend asked for it and the section's own evidence is in-progress ("is turning into", "already drifting", "we're not there yet"); two reviewers warn "I think" + "may be" double-hedges, which hedge_clean repairs if that grates.
  section_split:
    ask: Should the factory argument split into its own H2 before a shorter Conclusion, and under what name?
    choices:
      question_heading: Rename to "## 6. What's left for Software Engineers?" and insert "## 7. Conclusion" before the Kent Beck paragraph
      final_thoughts: The annotation's literal proposal — "## 6. Final Thoughts" then "## 7. Conclusion"
      no_split: Keep one "## 6. Conclusion"
    default: question_heading
    why: The split boundary matches the friend's screenshot and 4 of 5 reviewers want it, but "Final Thoughts" directly before "Conclusion" reads as the same heading twice; the question form matches "## 1. What is SASE?" and "## 4. Why SASE is still NOT ready?".
  self_hosting:
    ask: How should "SASE already works this way" and the [^self] commit stat be handled?
    choices:
      reframe: '"SASE already does a small version of this: nearly every commit it has received since June 2026 was made by an agent that SASE launched." — keep [^self] and its publish-day TODO'
      remove: Delete the sentence and the [^self] definition; park the stat as a TODO under "## 1. What is SASE?" where it describes how SASE gets built
      keep_as_is: Leave the sentence unchanged and refresh the numbers on publish day
    default: reframe
    why: The friend is right that SASE never built a v2 from scratch, but the 96% agent-commit stat is the post's strongest empirical receipt and self-hosting compilers also improve commit-by-commit; "a small version of this" keeps the receipt honest. 4 of 5 reviewers keep the stat.
  jelly_metaphor:
    ask: What should the jelly stand for in the tree-shaker paragraph?
    choices:
      reader_jelly: The ideas are the fruit; any jelly is the reader's to make (keeps an implicit invitation to borrow, satisfying note 13's deletion)
      tree_shaker: Own the role — "I'm okay with not being the one who makes the jelly" — and end on the fruit
      post_jelly: Keep the post as the jelly but fix the referent — "This post is the closest I've come to making some, so I hope it tasted good"
    default: reader_jelly
    why: It fixes the contradiction (SASE isn't jelly; the post shouldn't both be jelly and be "about the things that fell out"), honors the friend's request to cut the "Take whichever ones you like" sentences, and still hands readers the fruit.
```

### Closing line

`closing_line`: replace the whole line
`I'm still proud to call myself a Software Engineer, even if I'm one of the last.` with
the chosen text. Do not invent a new universal guarantee that engineers will always be
needed — the strength of all four candidates is that Bryan speaks for no one else.

### Thesis strength

- `thesis_strength = hedge`: in the bold sentence only, `is the ONLY job` →
  `may be the ONLY job`.
- `hedge_clean`: also change the lead-in `I think it's more than that:` →
  `It's more than that:` (keep the bold span otherwise).
- `keep_strong`: no change.

### Section split

`section_split` mechanics (either split branch): insert the new `## 7. Conclusion`
immediately before the Kent Beck paragraph. Move footnote definitions and zettel links
with their sections, matching how sections 1–5 place them: `[^gill]`, `[^scale]`,
`[^self]` (if kept) plus the `SWEs Only Build Factories Now` /
`Monorepo Tools are Trending` / `Recursive SASE Improvement` zettel block go at the end
of section 6; `[^jackson]` plus the `Tree Shaker Not a Jelly Maker` and `Out of Tokens`
zettel links stay under section 7.
[The split-support diagram](#figure-section-split-support) groups each footnote and
zettel link by destination under either split branch: the factory argument's support in
section 6, the closing support in section 7.

<div id="figure-section-split-support">

```mermaid
---
title: "Proposed split: which notes belong together?"
accTitle: "Supporting material under either proposed section split"
accDescr: "Section 6 keeps the factory argument's footnotes and three zettel links. Section 7 keeps the Jackson footnote and two concluding zettel links. The self footnote is kept only if its decision retains it."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 18
    wrappingWidth: 220
---
flowchart TB
  subgraph S7["Section 7 · Conclusion (proposed)"]
    direction TB
    F7["`**Footnote definition**<br/>jackson`"]
    Z71["`**Tree Shaker Not a Jelly Maker**<br/>Note link`"]
    Z72["`**Out of Tokens**<br/>Note link`"]
    F7 ~~~ Z71 ~~~ Z72
  end
  subgraph S6["Section 6 · factory argument (proposed)"]
    direction TB
    F6["`**Footnote definitions**<br/>gill · scale · self (if kept)`"]
    Z61["`**SWEs Only Build Factories Now**<br/>Note link`"]
    Z62["`**Monorepo Tools are Trending**<br/>Note link`"]
    Z63["`**Recursive SASE Improvement**<br/>Note link`"]
    F6 ~~~ Z61 ~~~ Z62 ~~~ Z63
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class F6,Z61,Z62,Z63 focus
  class F7,Z71,Z72 outcome
  class F6,Z61,Z62,Z63 proposed
  class F7,Z71,Z72 proposed
  style S6 fill:none,stroke:#3B78C2,stroke-dasharray:5 3
  style S7 fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

_Under either split option, footnotes and linked notes stay with their section; SWEs means software engineers._

</div>

`no_split`: leave footnotes and links in their current order; note that
`## 6. Conclusion` directly above "a somewhat depressing conclusion" is a minor heading
echo Bryan may accept.

### Self-hosting

`self_hosting = reframe`:

- **Replace:** `SASE already works this way: nearly every commit it has received since last summer was made by an agent that SASE launched.[^self]`
- **With:** `SASE already does a small version of this: nearly every commit it has received since June 2026 was made by an agent that SASE launched.[^self]`

Keep the compiler analogy sentence before it unchanged — self-hosting compilers improve
incrementally, so the analogy holds once "already works this way" stops implying a
finished loop.

`remove`: delete the sentence and the `[^self]` definition (no orphan), and add under
`## 1. What is SASE?` a comment
`<!-- TODO: consider citing the agent-commit stat here (96% of commits since 2026-06-27 carry SASE_AGENT=; see git history of this note for the old [^self] footnote) -->`.

`keep_as_is`: body unchanged apart from [A15](#date-rot)'s date fix.

Whichever branch is chosen also selects the wording of the
[RSI lead-in](#rsi-lead-in) (A7).

### Jelly metaphor

The current paragraph (for anchoring):

`Kent Beck likes to describe himself with a line he borrowed from the Reverend Jesse Jackson: "I'm a tree shaker, not a jelly maker."[^jackson] Some people knock the fruit loose; others turn it into something that keeps. I've spent the last year shaking this tree, and this post was my attempt at making some jelly anyway. I hope it tasted good but, if not, I'm okay with that. This post was never about SASE being ready. It was about the interesting things that fell out of the tree. Take whichever ones you like. You don't need SASE to use them.`

Every `jelly_metaphor` branch keeps the first two sentences (with
[A11](#the-late-reverend)'s "late") and replaces everything from
`I've spent the last year` to the end of the paragraph:

- `reader_jelly`: `I've spent the last year shaking this tree, and SASE still isn't jelly. But this post was never about SASE being ready. It was about the interesting things that fell out of the tree. I hope you found a few worth making jelly out of.`
- `tree_shaker`: `I've spent the last year shaking this tree, and I'm okay with not being the one who makes the jelly. This post was never about SASE being ready. It was about the interesting things that fell out of the tree.`
- `post_jelly`: `I've spent the last year shaking this tree, and SASE still isn't jelly. This post is the closest I've come to making some, so I hope it tasted good. It was never about SASE being ready. It was about the interesting things that fell out of the tree.`

The highlight for note 12 stops mid-sentence; whichever branch is chosen must consume
the whole `I hope it tasted good but, if not, I'm okay with that.` sentence so no
fragment is stranded.

## Planner verification steps

After editing:

- Re-read `## 6.` through the final zettel link and confirm every auto-apply landed and
  each decision branch matches its chosen key.
- Check every footnote reference has exactly one definition and no orphan definitions
  remain (especially `[^self]` under `self_hosting = remove`).
- Confirm headings number sequentially (`bob prose outline` is a quick check).
- Show Bryan a focused diff.

Expect roughly 650 → ~600 words of prose. No test suite applies; a Markdown/Obsidian
preview is the relevant check.

Word-for-word result previews with all defaults applied are in the cld and gem reports
alongside this file (`sase_blog_conclusion_proofread_round2__cld.md`, `…__gem.md`); they
differ from this report only where the [decision defaults](#plan-decisions) supersede
them.

## Pre-publish checklist

Report these to Bryan; they are not edits.

1. **Email reachability:** GitHub hides profile email from logged-out visitors
   ([verified](#facts-verified-by-the-lead) by unauthenticated fetch). Before publish:
   expose the email in the GitHub bio/profile README, or change the parenthetical to
   point at a route that works logged-out (LinkedIn / a contact line on sase.sh).
   Optionally the planner may add
   `<!-- TODO: expose email publicly; GitHub hides profile email when logged out -->`
   next to the [ask](#job-ask).
2. **Publish day:** re-derive `[^self]` (if kept), re-check the issue chooser from a
   non-collaborator account, confirm "a week or two" still holds.
3. **Intro dependency:** the Conclusion uses "the master factory" and "plugins" with
   definite articles; keep `^define-master-factory` in the intro draft aligned (gem's
   S6).
4. **Outside this section:** heading `## 4. Why SASE is still NOT ready?` needs either
   "Why is SASE still NOT ready?" or no question mark (cld; out of scope here).
5. Beck's second attribution timestamp (2:22:33, Pragmatic Engineer) remains unverified
   by any researcher.

## How the five reports line up

Lead researcher · 2026-12-12 · merges reports cdx, cld, grk, mus, gem plus my own pass.

All five adjudicated the same 15 annotations against the same file snapshot and reached
consensus on roughly two-thirds of them. Where they split, I resolved as follows (detail
in [the auto-apply edits](#auto-apply-edits) and [the plan decisions](#plan-decisions)):

| Contested point | Split | Resolution |
| --- | --- | --- |
| Section split + heading name | split w/ question heading (cld, gem) vs. literal "Final Thoughts" (cdx) vs. coda/no-split (grk, mus) | Decision `section_split`, default `question_heading` |
| Thesis "is" → "may be" | hedge (cdx, cld, mus) vs. keep strong (grk, gem) | Decision `thesis_strength`, default `hedge` |
| "SASE already works this way" + `[^self]` | keep stat reframed (cdx, grk, mus, gem) vs. delete (cld) | Decision `self_hosting`, default `reframe` |
| Jelly metaphor referent | readers' jelly (cld) vs. own-the-tree-shaker (gem) vs. post-is-jelly (grk, mus) vs. fruit-only (cdx) | Decision `jelly_metaphor`, default `reader_jelly` |
| Last line | five different candidates | Decision `closing_line`, default `next_title` |
| Job ask placement | body-merge (cld, grk, mus) vs. shortened standalone (cdx) vs. P.S. (gem); **all 5 reject the friend's footnote** | Auto-apply body-merge (A10); alternates described in plan body |
| Silver-lining bridge | add one (cdx, cld, gem) vs. leave alone (grk, mus) | Auto-apply cld's wording (A5); flagged as the softest auto call |
| RSI parenthetical | keep (cdx, cld, mus, gem) vs. cut (grk) | Keep — Bryan requested it in a previous pass |
| Curly quotes / emoji trims / "My bet:" (mus only) | 1 vs. rest | Rejected; quote style and voice jokes stay |

### Facts verified by the lead

I verified these beyond the researchers' own checks:

- **Jesse Jackson died 2026-02-17, age 84** (NPR, PBS/AP, Axios). Only cld caught this;
  it is real, so "the late Reverend Jesse Jackson" is correct (and matches how Beck says
  it in the cited transcript, per cld's transcript check). → [A11](#the-late-reverend).
- **Five-decision plan cap is real** (`docs/reference/work-units/plan-format.md`).
- **Annotations and live text re-read first-hand**: the 15 notes and current Conclusion
  match every report's quotations; no drift.
- **GitHub profile email invisibility** to logged-out visitors was verified by gem via
  unauthenticated fetch and independently reported by an earlier research pass (cited by
  cld). Treated as confirmed. → [pre-publish note](#pre-publish-checklist).

### Facts already verified by the researchers

These were checked against primary sources, so there is no need to re-check them during
implementation:

- Gill's 18:44 and 25:15 quotes (local transcript).
- The Anthropic Scion post's team-of-seven / five-months / "tell Claude no" /
  six-to-12-months claims (local PDF + live URL).
- Beck's 37:14–37:20 attribution (publisher transcript).
- All five external URLs live.

Beck's second timestamp (2:22:33) remains unverified — leave it; it is already in the
draft.
