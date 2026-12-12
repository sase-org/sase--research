# SASE blog Conclusion: consolidated annotation-pass revision

> **Research query:** Having reviewed and annotated the "Conclusion" section recommended
> in `sase_blog_master_factory_conclusion.md`, with much of it liked but multiple
> modifications and enhancements needed, how should the "Conclusion" section of
> `~/bob/sase_blog_contents.md` be updated to reflect the intent of those annotations?
> Make sure you fully agree with the annotations; disobey one only for a strong reason,
> and justify that decision in the report.

![Infographic of the recommended Conclusion revision: all ten annotations accepted, engineering work moving into the software factory, SASE building the next SASE, the "even if I'm one of the last" pride line followed by the job ask as the last sentence, and four checks to make before publication](sase_blog_conclusion_annotation_merge_infographic.png)

## Bottom line

**Verdict: build.** The [consolidated draft below](#the-consolidated-draft) is the
paste-ready replacement for the `## 6. Conclusion` prose of
`~/bob/sase_blog_contents.md`. The vault file is unchanged since all four researchers
read it (SHA-256 `4e84642a…`, re-verified 2026-12-12 by this report), so the
[application notes](#application-notes-for-the-planner) apply as written.

- **All ten annotations are accepted.** The
  [annotation table](#annotation-by-annotation-resolution) shows how each one was
  handled. Three of the four researchers (cdx, cld, grk, named by their
  [report suffixes](#sources)) accepted all ten; the fourth, mus, disobeyed two (the RSI
  parenthetical and the "one of the last" closer). This report **rejects both of mus's
  disobediences** — reasoning in [Resolved disagreements](#resolved-disagreements).
- **Three annotations force small collateral repairs:** an
  [orphaned "instead"](#the-opening-repair), an
  [orphaned "So"](#the-closing-paragraph), and a
  [paragraph whose job changed](#the-monorepo-paragraph). Each repair is the minimum the
  annotation's own intent requires.
- **The closing line is Bryan's candidate, in the second-to-last slot:** "I'm still
  proud to call myself a Software Engineer, even if I'm one of the last." followed by
  the job ask as the final sentence. This keeps the 2026-12-11 "ask as closer" cue
  (cdx/grk) over cld's variant that ends the post on the pride line.
- **The monorepo paragraph keeps its two unannotated lead sentences** (with one
  defensibility fix: "runs into monorepo problems", not "reaches monorepo scale")
  **and cites both of Bryan's suggested sources**, each for the half it actually
  supports: Harjot Gill's Pragmatic Engineer episode at 18:44 for "small teams will need
  big-company tooling", and the Anthropic post on Scion, its in-house replacement for
  git, for "building it still takes engineers". Do not cite Gill for the second claim —
  at 43:00 he argues close to the opposite (cld's catch).
- **Two factual corrections survive into the draft.** First, the canonical Scion URL is
  `https://www.anthropic.com/research/redesigning-source-control` (the `/engineering/`
  URL used by cld and grk returns a 308 redirect to it; re-verified by this report).
  Second, the `[^self]` footnote must not claim the unmarked commits are release
  automation (true only since November; 316 of the ~350 unmarked since June are ordinary
  commits — cld's correction, consistent with this report's re-measurement).

## The consolidated draft

Replace the two prose paragraphs under `## 6. Conclusion` (currently lines 157 and
159) with the prose and footnotes below. Keep the heading and the five
`→ [[sase_blog_zettel/…]]` link lines (currently lines 161–167) exactly as they are;
footnotes go after the prose and before the links, matching the intro's convention
(footnotes at lines 14–17, links at 19–20).

```markdown
What I got, after about a year of building SASE, is a somewhat depressing conclusion. It is not enough to say that understanding how to build software factories is crucial for modern Software Engineers. I think it's more than that: **Building the software factory is the ONLY job we have left.**

Let me clarify what I mean by "only". I mean the jobs a Software Engineer was once uniquely needed for — the jobs a Product Manager was traditionally never assigned. Writing the code. Reviewing it. Debugging it. Shepherding it into production. Talking to users was never one of those jobs (a good PM was always doing it too), and knowing your market still matters as much as it ever did. But the work that used to need *us* is turning into parts of the factory. Code review, for example, is already drifting away from reading diffs line by line and towards checking plans and outputs.[^gill]

The first thing building a factory taught me is how fast it outgrows you. When agents write the code, even a one-person project runs into monorepo problems in months. Small teams are about to need the kind of tooling that companies like Netflix and Facebook once built for thousands of engineers,[^scale] and building it still takes Software Engineers. The team of seven that [built Anthropic's in-house replacement for git](https://www.anthropic.com/research/redesigning-source-control) in five months admits that Claude writes better code than they do, but it was still their job to understand the whole system and, very often, to tell Claude "no".

So where does this end? I don't think anyone sits down and designs the master factory. I think it gets bootstrapped, the way a compiler eventually compiles itself, with each factory's most important product being a slightly better factory. SASE already works this way: nearly every commit it has received since last summer was made by an agent that SASE launched.[^self] If I'm honest about what SASE is for, it's this: SASE's purpose is to build the next SASE (RSI = Recursive SASE Improvement 😂).

Follow that chain far enough and you reach the master factory. Once it exists, the only expertise that keeps its value may be whatever goes into the plugins: knowing your users, your product, and your market. That sounds a lot more like product management than engineering to me. But we're not there yet. Until then, the industry seems to have taken a liking to the title "Product Engineer". That seems honest enough from my perspective, while keeping my ego intact (I'm still an engineer! 🎉). I bet it sticks.

Kent Beck likes to describe himself with a line he borrowed from the Reverend Jesse Jackson: "I'm a tree shaker, not a jelly maker."[^jackson] Some people knock the fruit loose; others turn it into something that keeps. I've spent the last year shaking this tree, and this post was my attempt at making some jelly anyway. I hope it tasted good but, if not, I'm okay with that. This post was never about SASE being ready. It was about the interesting things that fell out of the tree. Take whichever ones you like. You don't need SASE to use them.

I'm running too low on time, money, and tokens to keep working on SASE at the pace I have been. To be clear, I'm not winding it down — it's still how I write software every day — but a week or two after this post goes up, most of my time will shift towards my job search. If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose).

I'm still proud to call myself a Software Engineer, even if I'm one of the last. If this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on [my GitHub profile](https://github.com/bbugyi200)).

[^gill]: Harjot Gill on The Pragmatic Engineer: [Software factories and code reviews](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews) (2026-11-18). His short version (around 25:15): "human code review is dead, but the human review is not dead."
[^scale]: Harjot Gill again, around 18:44 in the same episode: the tooling Netflix and Facebook needed to ship at scale "is something that small teams are going to need now with AI." Anthropic's source control team agrees: "we anticipate that this class of problems will become more commonplace over the next six to 12 months."
[^self]: TODO: Re-derive on publish day! Last measured 2026-12-12 at sase revision `bb33511081`: 7,980 of the 8,308 commits since 2026-06-27 (96%) carry a `SASE_AGENT=` marker, including 725 of the 728 since 2026-11-01. The markers record agent provenance, not the absence of human direction.
[^jackson]: Beck credits Jackson whenever he repeats the line: at 37:14–37:20 of [*Still Burning* S1E1 "Nobody Knows"](https://stillburningpodcast.com/episodes/nobody-knows.html) ([publisher transcript](https://share.transistor.fm/s/32f34c78/transcript.txt)) and around 2:22:33 of [The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software).
```

Prose word count ≈ 600 (footnotes excluded). The Gill `[^gill]` TODO from the master
draft is resolved: cld read the transcript and the newsletter's own takeaway 6
("spend more time reviewing the planning and final asset") supports "checking plans
and outputs", so the footnote now states the verified wording instead of a TODO.

## Annotation-by-annotation resolution

All ten annotations (snapshot 2026-12-12T12:34:35Z, re-read by this report via
`bob ref show`) are accepted. The "Adopted from" column notes whose treatment the draft
uses.

| # | Annotation | Resolution | Adopted from |
| --- | --- | --- | --- |
| 1 | "I opened this post by admitting…" isn't great | Dropped. It narrates the post's structure instead of advancing the ending, and spends the intro's pride callback early; the new last line does that job. | unanimous |
| 2 | "What I got instead… is okay" | Kept, with the orphaned "instead" removed: "What I got, after about a year of building SASE, is a somewhat depressing conclusion." Closest surviving form of the exact line Bryan approved. | cld |
| 3 | Bold the ONLY-job thesis | Bolded with the capital "B" the live file already uses after the colon. | cld/mus |
| 4 | Keep the "only" paragraph through the Gill sentence; drop the rest | Cut after "plans and outputs." The dropped "It just isn't the one I was so proud of" also contradicted the new closer's "I'm still proud." | unanimous |
| 5 | Drop the "roughly one user" line | Dropped. The intro owns those stats; requoting forces a second publish-day re-derivation. | unanimous |
| 6 | Drop the starting-over/agnostic sentences; add 1–2 sentences citing Scion or the buried podcast; paragraph is about SWE expertise still being needed for monorepo/scalable tools | Replaced with two sourced sentences (Gill 18:44 + Scion), keeping the paragraph's two unannotated lead sentences. See [the monorepo paragraph](#the-monorepo-paragraph). | cld, URL from cdx |
| 7 | Append " (RSI = Recursive SASE Improvement \<laugh_emoji\>)" | Appended before the period, with 😂. See [RSI](#the-rsi-parenthetical). | cdx/cld/grk |
| 8 | "attempt at some" → "attempt at making some" | Accepted verbatim; completes the idiom. | unanimous |
| 9 | Replace "the job turned out to be building the factory"; candidate: "even if I'm one of the last." Think hard | Bryan's candidate adopted, placed before the ask. See [the close](#the-closing-paragraph). | cdx/grk |
| 10 | Link "my GitHub profile" | Linked to `https://github.com/bbugyi200`. The parenthetical form Bryan annotated is kept; only the link is added. Email-visibility caveat in the [pre-publish checklist](#verify-before-publishing). | unanimous |

## Resolved disagreements

### The opening repair

This repair covers annotations 1 and 2. Dropping sentence 1 orphans "instead" in the
sentence Bryan explicitly marked okay. Four repairs were proposed; cld's wins because it
changes the fewest of Bryan's approved words: it keeps "What I got", keeps "about a
year", and removes only the word that lost its antecedent. The other three:

- cdx's "After about a year of building SASE, I've come to…" and grk's "A year later,
  I've come to…" both discard the "What I got" framing.
- grk's also dangles ("a year later" than what?) for a reader who skims.
- mus kept "instead" verbatim, which leaves a visible seam — rejected.

### The monorepo paragraph

This paragraph answers annotation 6. Its sub-decisions:

- **Keep the two unannotated lead sentences.** Bryan highlighted only the
  starting-over/agnostic sentences for deletion. cdx and grk deleted the lead
  sentences too, reading annotation 6's "purpose" comment as a license to rewrite
  the whole paragraph; but the lead sentences carry the first-person cost ("how fast
  it outgrows you") that connects the thesis to the citations, and mus is right that
  without them the Scion sentence hangs. Minimal intervention keeps them.
- **"Runs into monorepo problems", not "reaches monorepo scale"** (cld). The Scion
  post says its design "only make[s] sense for truly enormous monorepos"; prior
  research (`202610/agent_factory_merge_discipline_reading_list`) measured SASE at
  ~43 merges/day, nowhere near that regime. With the Anthropic link one sentence
  away, "scale" invites an easy correction; "problems" is defensible from
  experience.
- **Cite both sources, each for its own claim** (cld). Gill 18:44 supports
  "small teams are about to need big-company tooling"; the Scion post supports
  "building it still takes engineers" ("the role of the engineers was to tell Claude
  'no'", and engineers "still supplied the invaluable understanding of the
  high-level inter-system components and the design-level tradeoffs"). Gill must not
  carry the second claim: at 43:00 he says distributed systems are "now far easier
  to build" and "super cheap now". The Scion post also concedes Bryan's thesis
  first (its engineers "would now rate Claude as better at writing code than
  them"), which is why it fits this paragraph.
- **Don't name "Scion" in the body.** "Anthropic's in-house replacement for git" is
  more informative to readers than the codename, and it sidesteps cld's (unverified,
  search-summary-only) report of a different Google "Scion" agent testbed from April
  2026. If Bryan wants the name, use "Anthropic's Scion, its in-house replacement
  for git". Default: leave it out.
- **URL:** `/research/redesigning-source-control` (200); the `/engineering/` form
  cld and grk used 308-redirects to it. Re-verified 2026-12-12 by this report.

### The RSI parenthetical

This is the first of mus's two rejected disobediences (annotation 7). mus dropped the
parenthetical, arguing it pops the paragraph's solemnity, that "RSI" collides with
repetitive strain injury, and that it invites the FOOM reading. Rejected:

- The annotation is explicit and the expansion is Bryan's own joke; "Recursive
  *SASE* Improvement" never writes the banned phrase "recursive self-improvement"
  (the 2026-12-09 cue bans the phrase, not jokes about it), and naming SASE in the
  expansion defuses the takeoff reading rather than inviting it (grk).
- The collision concern is moot because the expansion is given inside the
  parenthetical itself.
- Showing that he knows how the line sounds is the point of the joke; the laugh
  emoji marks it (cld). It is also on-brand with the post's existing 🤑 and 🎉.

Emoji: **😂** (cdx/cld). Bryan wrote `<laugh_emoji>`; 😂 is the literal laugh, while
grk's 😄 is a smile. If a whole-read makes the joke feel cheap, grk's fallback —
moving the parenthetical to a footnote — beats deleting it.

### The closing paragraph

This is the second of mus's two rejected disobediences (annotation 9). mus kept the old
factory clause, arguing "one of the last" is elegy that undercuts the ask. Rejected:

- Bryan proposed the line himself.
- "Even if" makes it a feeling, not a forecast (cdx).
- The old clause restates the bold thesis at the moment the reader should feel its cost
  (grk).
- The line completes the post's first sentence — the post opens "I've always been proud
  to call myself a Software Engineer" (verified at line 10 of the live file) and now
  closes "I'm still proud to call myself a Software Engineer, even if I'm one of the
  last."

Order: cld moved the pride line to the very end (after the ask); cdx/grk kept the
ask last. **Ask last wins**: Bryan replaced a clause, he did not ask to reorder; the
2026-12-11 Out of Tokens rewrite cue explicitly made the job ask the closer; and a
new slogan placed after the request would weaken it (cdx). The orphaned "So" in "So
if this post rang true…" is dropped (it followed from the deleted factory clause).

Two cld additions are **not** adopted by default, recorded as options:

- *"The good news is that there are plenty of factories left to build."* before the
  ask. Good bridge, but unrequested, and extra cheer right before "one of the last"
  dilutes it. Include only if the paragraph reads too bleak on a whole-read.
- Ending the post on the pride line. Use only if Bryan says he wants his line to be
  the literal last sentence; then restructure the ask so the post doesn't end on a
  parenthetical.

### Smaller resolutions

- **Commit counts.** All researchers measured 7,980 marked since 06-27 and 725/728
  since 11-01 at revision `bb33511081`; totals varied (8,308 in this report, 8,311 grk,
  8,331 cdx/cld) with counting method — immaterial, since the footnote carries a
  publish-day TODO. The footnote must **not** say the unmarked remainder is release
  automation: cld verified that holds only for the 3 unmarked commits since
  November; 316 of the ~350 unmarked since June are ordinary commits.
- **Self-hosting body sentence.** The master draft's "nearly every commit it has
  received since last summer was made by an agent that SASE launched" stays
  verbatim (unannotated; cdx's rewording was unnecessary).
- **Jackson footnote.** Dual cite (grk): the Still Burning publisher transcript
  (37:14–37:20, the direct Beck-to-Jackson credit) plus the Pragmatic Engineer Beck
  episode (~2:22:33, where Bryan likely heard it). The "Jackson used it by 1987"
  first-use claim is dropped (cdx): the blog credits Jackson through Beck and needs
  no dating assertion.
- **Wiki-links stay.** cdx said to drop the five `→ [[sase_blog_zettel/…]]` lines;
  wrong for this file: every section of `sase_blog_contents.md` carries them as
  album navigation (verified across the live file), and they are stripped at publish
  time, not in the vault. Keep lines 161–167 untouched, including
  `out_of_tokens` at line 167.

## Open questions and recommended defaults

| Question | Default |
| --- | --- |
| Name "Scion" in the body? | No — "Anthropic's in-house replacement for git". Variant available if Bryan wants the codename. |
| Laugh emoji | 😂 |
| cld's "good news" bridge sentence | Omit; optional if the close reads too bleak. |
| Pride line vs ask as the literal last sentence | Ask last (pride line second-to-last), per the 2026-12-11 cue. |
| Em dash vs parenthetical for the email clause | Keep the parenthetical Bryan annotated; only the link is new. |
| Trim ladder if the section runs long | Cut "Some people knock the fruit loose; others turn it into something that keeps." first (cld); never cut "even if I'm one of the last", the RSI parenthetical, or the Anthropic sentence. |

## Application notes for the planner

- **Target:** `~/bob/sase_blog_contents.md`, section `## 6. Conclusion`. At
  SHA-256 `4e84642ac8a57addb3a4ade55dc98202ea6d693880da7a7d8c5012ebc40db54f`
  (2026-12-12), the prose is lines 157 and 159; links are lines 161–167 and the file
  ends there. Re-locate the heading rather than trusting line numbers if the SHA has
  drifted.
- **Replace prose only; insert footnotes between prose and links**, as described
  [above the draft](#the-consolidated-draft). Heading stays.
- **Edit path:** this is a `type: prose` note, not an album record, so the
  bob-records signing rule (never hand-edit record files) does not apply; a direct
  edit is acceptable. cdx used `bob prose extract … -s Conclusion` as a read-only
  preview; if `bob prose` offers a section `--write` mode, prefer it. The vault
  git-syncs via `bob-vault-sync.service`; no manual sync needed.
- **Footnote labels** `[^gill]`, `[^scale]`, `[^self]`, `[^jackson]` do not collide
  with the existing `[^1]`, `[^2]`, `[^a]`, `[^b]` (cld verified; re-confirmed
  against the live file).
- **Do not** link `sase-org/cyan` (blocked, unbuilt idea; calibration:
  `decisions:corpus-before-mechanism`), add a Scion-vs-git explainer, or redefine
  the master factory here — the intro owns that definition
  (`^define-master-factory`) and must mention **plugins**, or ¶5's "whatever goes
  into the plugins" hinge does not pay off.

## Verify before publishing

| Item | Status / action |
| --- | --- |
| `[^self]` counts | Re-derive on publish day (TODO is in the footnote). Marked counts are stable across measurements; totals vary ±25 by method. |
| GitHub profile email | ⚠️ Public via the API (grk, authenticated), but **not visible on the logged-out profile page** (cld and cdx both checked). A recruiter without a GitHub login won't see it. Before publish: surface the address (profile README or website field) or add a second contact route. Do not route job inquiries to the issue tracker. |
| Podcast timestamps (18:44, 25:15, 43:00) | From the machine-generated Spotify transcript in the vault; spot-check the audio once. Only paraphrases depend on them. |
| Intro dependencies | Keep the "I've always been proud…" opening line (the closer depends on it) and land `^define-master-factory` **with plugins**. |
| Issue chooser | Templates are live on master; logged-out fetch 302s to login (expected). Verify the three-card chooser from a non-collaborator account. |
| Scion facts | "Seven people", "five months", "tell Claude 'no'", "better at writing code than them", "six to 12 months" all verified against Bryan's finished `ref/blogs/redesigning_source_control.md` and the live page. |
| Emoji rendering | 🎉/😂 render in Markdown; Bryan's PDF export pipeline dropped 🎉 once (cld). Check the final publish target. |

## Sources

- The four suffix reports in this directory (`__cdx`, `__cld`, `__grk`, `__mus`),
  read through their registered artifact references. grk's figure
  (`argument_rewrite__grk.{mmd,png,svg}`, `figure.mmd`) moved here with its report.
- `research:202612/sase_blog_master_factory_conclusion/sase_blog_master_factory_conclusion.md`
  — the draft Bryan annotated (audited read).
- `~/bob/ref/chat/sase_blog_master_factory_conclusion.md` — the ten annotations,
  re-read via `bob ref show … -c` (snapshot 2026-12-12T12:34:35Z).
- `~/bob/sase_blog_contents.md` — live §6, intro pride line, wiki-link and footnote
  conventions, SHA re-verified.
- sase repo `git log` at `bb33511081` — this report's own `SASE_AGENT=` re-measurement.
- `curl -I` on both Anthropic URLs — canonical URL resolution.
- SASE decisions roster (audited read): no accepted decision governs blog prose;
  `corpus-before-mechanism` used as calibration for omitting cyan only.
- SASE memory `obsidian.md` (audited read) — vault edit and sync conventions behind
  the application notes.
