# SASE blog Conclusion: the master-factory draft, consolidated

> **Research query:** Write the full "Conclusion" section of
> `~/bob/sase_blog_contents.md`, given an introduction that will define a "master
> factory": an idealistic software factory, inspired by Pedro Domingos's *The Master
> Algorithm*, that plugs into any domain or company, with plugins injecting each
> business's market and domain knowledge. Should the "Recursive SASE Improvement"
> record move to the "Introduction" or "What is SASE?" section? The draft need not
> follow the section's record notes, but must justify any it does not use.

![Infographic of the Conclusion's argument: build the software factory now, SASE builds the next SASE, a hypothetical master factory with users, product, and market plugins, where each idea lives in the post, and a closing job ask](sase_blog_master_factory_conclusion_infographic.png)

## Bottom line

1. **The full drop-in draft is [below](#the-consolidated-draft)** (~620 words plus
   footnotes, with a [trim ladder](#if-it-runs-long) to ~500). It keeps your two
   existing §6 paragraphs nearly verbatim and runs the argument as a [single chain](#why-this-shape):
   building the factory is the only engineering job left → factories outgrow you, so
   build them pluggable → nobody designs the master factory, factories bootstrap it →
   once it exists, only what goes into the plugins holds value → that's product work,
   and "Product Engineer" is the honest title in between → tree shaker → out of
   tokens → job ask. The pride arc closes: the post opens on "proud to call myself a
   Software Engineer" and "take back some control," and the last paragraph answers
   both.
2. **Keep "Recursive SASE Improvement" in the Conclusion.** Three of four researchers
   (cld, grk, mus) independently landed here, and it matches the record's [accepted
   triage](#record-by-record-accounting) (2026-12-08/09: fold into beat 1, its last sentence). The aphorism is the
   only step that explains *how* "building factories is the only job now" becomes
   "the master factory is eventually completed" — remove it and a careful reader asks
   "who builds the master factory, then?" Do **not** move it to the Introduction
   (already the most crowded part of the post) or relocate it wholesale to "What is
   SASE?" (that section describes what SASE *is*; this record says what it's *for*,
   which only lands after the reader has seen the year of work). One optional,
   cheap plant: a single descriptive sentence in §1 — *"SASE is self-hosting: nearly
   every commit since late June was made by an agent SASE launched"* — which explains
   the intro's commit counts and gives the Conclusion's kicker a receipt. Details
   [below](#where-recursive-sase-improvement-lives).
3. **The Conclusion must not redefine the master factory.** All four reports agree
   the intro owns the definition (the 12-09 cue card says so explicitly), and the
   definition must mention **plugins**, because the Conclusion's hinge phrase —
   "whatever goes into the plugins" — pays it off without re-explaining anything.
   A merged [intro suggestion](#what-the-intro-needs) is below.
4. **Self-hosting stat, [verified fresh](#verify-before-publishing) (2026-12-11, this report):** 7,906 of 8,228
   commits on sase master since 2026-06-27 carry a `SASE_AGENT=` marker, and 697 of
   700 since 2026-11-01; the unmarked recent ones are Release Please bot commits.
   This corrects cld's slightly different counts (7,991/8,291; "all 700") — same
   story, different measurement moment. Re-derive on publish day.

## The consolidated draft

Paste-ready replacement for the `## 6. Conclusion` body of `sase_blog_contents.md`.
Footnote labels follow the post's existing `[^x]` style; two carry `TODO` reminders in
the same style as `[^b]`.

```markdown
## 6. Conclusion

I opened this post by admitting that SASE may have been my attempt to take back some control. What I got instead, about a year later, is a somewhat depressing conclusion. It is not enough to say that understanding how to build software factories is crucial for modern Software Engineers. I think it's more than that: building the software factory is the ONLY job we have left.

Let me clarify what I mean by "only". I mean the jobs a Software Engineer was once uniquely needed for — the jobs a Product Manager was traditionally never assigned. Writing the code. Reviewing it. Debugging it. Shepherding it into production. Talking to users was never one of those jobs (a good PM was always doing it too), and knowing your market still matters as much as it ever did. But the work that used to need *us* is turning into parts of the factory. Code review, for example, is already drifting away from reading diffs line by line and towards checking plans and outputs.[^gill] Somebody still has to build those checks, wire them together, and fix them when something slips through. That's the job. It's an interesting one. It just isn't the one I was so proud of.

The first thing building a factory taught me is how fast it outgrows you. The commit and line counts in the introduction came from a project with roughly one user. When agents write the code, even a one-person project reaches monorepo scale in months. If I were starting over, I'd plan for that scale from day one and keep the factory agnostic about everything it plugs into: the model, the VCS, the code host. A factory that only works with one of each can't be carried into a second company, let alone every company.

So where does this end? I don't think anyone sits down and designs the master factory. I think it gets bootstrapped, the way a compiler eventually compiles itself, with each factory's most important product being a slightly better factory. SASE already works this way: nearly every commit it has received since last summer was made by an agent that SASE launched.[^self] If I'm honest about what SASE is for, it's this: SASE's purpose is to build the next SASE.

Follow that chain far enough and you reach the master factory. Once it exists, the only expertise that keeps its value may be whatever goes into the plugins: knowing your users, your product, and your market. That sounds a lot more like product management than engineering to me. But we're not there yet. Until then, the industry seems to have taken a liking to the title "Product Engineer". That seems honest enough from my perspective, while keeping my ego intact (I'm still an engineer! 🎉). I bet it sticks.

Kent Beck likes to describe himself with a line he borrowed from the Reverend Jesse Jackson: "I'm a tree shaker, not a jelly maker."[^jackson] Some people knock the fruit loose; others turn it into something that keeps. I've spent the last year shaking this tree, and this post was my attempt at some jelly anyway. I hope it tasted good but, if not, I'm okay with that. This post was never about SASE being ready. It was about the interesting things that fell out of the tree. Take whichever ones you like. You don't need SASE to use them.

I'm running too low on time, money, and tokens to keep working on SASE at the pace I have been. To be clear, I'm not winding it down — it's still how I write software every day — but a week or two after this post goes up, most of my time will shift towards my job search. If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose).

I'm still proud to call myself a Software Engineer, even if the job turned out to be building the factory. So if this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on my GitHub profile).

[^gill]: Harjot Gill on The Pragmatic Engineer: [Software factories and code reviews](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews). TODO: Confirm the "review plans and outputs, not every line" framing against the episode transcript before publishing!
[^self]: TODO: Re-derive on publish day! Last measured 2026-12-11: 7,906 of the 8,228 commits to the sase repo since 2026-06-27 carry a `SASE_AGENT=` marker, including 697 of the 700 since 2026-11-01; the rest are release-automation commits.
[^jackson]: Jackson used the line to describe himself by 1987. Beck credits him whenever he repeats it, including on [The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software) (around 2:22:33).
```

### Why this shape

- **The two "only"s are two stages, not a contradiction** (cld's structural insight,
  adopted unanimously in spirit by grk/mus). *Now*: the only engineering job is
  building factories. *Later*: once the factories have bootstrapped the master
  factory, even that job ends and only plugin knowledge remains. The compiler
  paragraph (¶4) is the bridge between the stages — which is also the honest reason
  the conclusion is "somewhat depressing": the job that's left has an expiration
  date. Don't cut ¶4.
- **The categorical thesis stays.** cdx proposed hedging it ("may become the only
  distinctively engineering job left… my bet"). Not taken: the record's claim, your
  current draft, and your 2026-12-11 clarification are all categorical, and the
  scope paragraph (¶2) already does the honest work the hedge was for. If the strong
  claim ever feels too hot, cdx's hedged formulation is the fallback, not a softer
  adjective.
- **"Whatever goes into the plugins" is the hinge** (cld). It pays off the intro's
  definition in five words and is the only place §6 touches the master factory's
  mechanics. It works only if the intro definition mentions plugins.
- **The job ask closes** (12-11 cue: "job ask as closer", one setup sentence tied to
  "proud to call myself a Software Engineer"). grk's "The job just moved." coda is a
  strong alternative final line, but it puts pride *after* the ask; the cue puts the
  ask last.

### If it runs long

Cut in this order (gets ~620 → ~500):

1. ¶2's review example and `[^gill]` (~25 words) — the scope paragraph still works.
2. ¶1's first two sentences, opening on "It is not enough to say…" as the record
   claim does (~25 words) — loses the "control" callback.
3. ¶3's last sentence ("A factory that only works with one of each…", ~15 words) —
   weakens the master-factory setup slightly.
4. Merge ¶4 into ¶5: drop "So where does this end?" and the compiler clause (~30
   words). Do this last; never drop ¶4's kicker sentence itself.
5. ¶6's "Some people knock the fruit loose; others turn it into something that
   keeps." (~15 words) — only if the gloss moves elsewhere; the idiom isn't common.

## Where Recursive SASE Improvement lives

| Option | Verdict | Why |
| --- | --- | --- |
| Introduction | ✂️ No (4/4) | The intro already carries pride, the SASE definition, meta-harness footnote, stats, the paper namesake, and now the master factory. Cold, "SASE's purpose is to build the next SASE" reads as navel-gazing or an AI-takeoff claim before the reader knows what SASE is. |
| "What is SASE?" (whole record) | ✂️ No (3/4; cdx dissented) | §1 is ontology (meta-harness, Mayor vs Cockpit); this record is teleology. Moving it also guts beat 1's kicker and leaves ¶4 with nothing bridging "only job" to "master factory completed". |
| Conclusion (where it is) | ✅ Keep | Matches the accepted 12-08/09 triage. After the factory argument it reads as engineering (a self-hosting compiler), not a singularity claim, and the `[^self]` receipt gives the aphorism the "outward outcome" the 12-07 triage demanded on pain of ✂️ Cut. |
| Optional §1 plant (one sentence) | 👍 Cheap win | *"SASE is self-hosting: nearly every commit since late June was made by an agent SASE launched."* Descriptive, so it fits §1's job; explains how ~1 user produced ~19K commits; moves `[^self]` to §1, and ¶4 then says "Remember that SASE is mostly built by SASE" instead of restating the stat. |

grk's alternative plant — folding the recursive property into the intro's
master-factory definition ("one of its products is the next factory") — is a
reasonable substitute for the §1 sentence, but don't do both: the claim should appear
at most twice (one plant, one payoff). The rename tease (your open 2026-11-22
question) stays in §4's opener ("…in its current form and name") and appears nowhere
in §6; the kicker says "the next SASE" and nothing more. Never write the phrase
"recursive self-improvement" (12-09 cue; all four reports concur — readers hear FOOM).

## What the intro needs

The Conclusion assumes the intro (a) names the master factory, (b) says domain
knowledge arrives through **plugins**, and (c) admits nobody has built one. Merged
suggestion (the real wording belongs to the intro task `^define-master-factory` in
`sase_blog_v1_draft.md`):

> By "software factory" I mean the whole apparatus that turns intent into running
> software. By "master factory" — a name I'm borrowing from Pedro Domingos's *The
> Master Algorithm* — I mean the idealized version of it: one factory you could plug
> into any company or domain, where the only thing you inject is that company's
> market and domain knowledge, as plugins, config, and memory. Nobody has built one,
> and SASE certainly isn't one.

Cautions, agreed across reports:

- **Verify the Domingos wording against the book** before quoting; secondary sources
  render his hypothesis as one learner deriving "all knowledge… from data." The book
  is *not* in your Bob `ref/` library, so don't write as if the vault has notes on it.
  Name it as inspiration, not as a prediction that aged well (connectionism ate the
  field; the unification didn't arrive as advertised).
- **Avoid his "last thing we'll ever have to invent" echo** (cld): it reads as I.J.
  Good's ultraintelligent machine and pushes the AI-takeoff reading. ¶4–5 get the
  same effect quietly.
- One clause distinguishing the master factory from the crowded 2026 "software
  factory" field is worth having in the intro, not §6: a *dark factory* (Shapiro) is
  about autonomy; the *master factory* is about generality — one factory, any
  company, domain knowledge via plugins (the same move Domingos makes with data).
  Hua's *Beyond the Agent Harness* (arXiv:2611.06946) separating factory harness
  from a pluggable domain layer is private calibration; its citation home, if any,
  is §1.

## Record-by-record accounting

| Record | Used? | How, and departures from its notes |
| --- | --- | --- |
| **SWEs Only Build Factories Now** (⚓ beat 1) | ✅ | Claim nearly verbatim in ¶1; ¶2 applies the 2026-12-11 scope note (only = SWE-exclusive work; user-talk never counted) *instead of* the older 12-09 cue's "talking to users becomes part of the factory" — the newer note supersedes it. Beat 1 runs ~430 words vs the cue's 200–280 because the master-factory and Product Engineer paragraphs postdate the cue and are the best part of the beat (all four reports broke this budget knowingly). "Skip redefining the factory" honored: ¶5 uses the intro's definition. |
| **Monorepo Tools are Trending** (📎 fold) | ✅ as cost | ¶3 is the reworded 12-08/09 claim: first-person scale lesson, pointing back to the intro's counts, VCS-agnostic generalized to model/VCS/code-host so it sets up "any company". **Not used:** the tools-market forecast (original Rec was ✂️ Cut; your annotation rescued the *lesson*, not the prediction — 3/4 researchers cut it) and the **cyan link** the 12-09 cue requested (sase-org/cyan is a blocked, unbuilt idea; linking it from a launch post's close makes a promise the time budget contradicts — 3/4 dropped it). The Gill link moved from ¶3 to ¶2's review sentence, where it earns its footnote. |
| **Recursive SASE Improvement** (📎 fold) | ✅ as kicker | ¶4, claim verbatim, tied to an outward outcome (the bootstrap chain that produces the master factory) and a receipt (`[^self]`). Position departs from "beat 1's last sentence": the Product Engineer paragraph is a better beat-1 ending, so the kicker became the bridge *into* the master-factory payoff. Rename question resolved in §4's favor. |
| **Tree Shaker Not a Jelly Maker** (⚓ beat 2) | ✅ | ¶6: Jackson-via-Beck credit per the 12-11 note, half-sentence gloss, past tense, "(or even individual use)" removed per the 12-08 fix. **Not used:** "I never claimed… To the contrary, it likely never will be" — §4's opener owns "might never be," and the cue warns against a second apology. Added "You don't need SASE to use them" to make the borrowing permission explicit. |
| **Out of Tokens** (⚓ beat 3) | ✅ | ¶7–8 follow the 2026-12-11 15:43 rewrite: status → proof of life → issue-chooser link → conditional job ask as closer, with the pride setup sentence. Split into two paragraphs so the ask gets its own line. "Email on my GitHub profile" added as plain text (a job ask with no route is a dead end; the 12-11 note says contact = profile email, never a GitHub issue). **Not used, per the rewrite:** polls, "break it / steal it / shape v2" (beat 2 owns borrowing; "shape v2" implies a roadmap the time budget contradicts), dollar figures, Future Work recap. |

## Verify before publishing

| Item | Status |
| --- | --- |
| `[^self]` agent-commit counts | ✅ Measured 2026-12-11 by this report (7,906/8,228 since 06-27; 697/700 since 11-01; stragglers are Release Please). Re-derive on publish day. |
| Issue chooser at `/issues/new/choose` | ⚠️ Templates landed on master (`2cd570c338`); logged-out fetch 302s to login (grk). Verify from a non-collaborator account. |
| Email on GitHub profile | ⚠️ Confirm the address is actually public there (12-11 cue). |
| Gill "plans and outputs" framing | ⚠️ From episode description only; check the transcript (episode is finished in `ref/`, no annotations). |
| Jackson/Beck attribution | ✅ Prior consolidated research `research:202612/tree_shaker_quote_attribution/…` (press by 1987; Beck at ~2:22:33). |
| Domingos hypothesis wording (intro) | ⚠️ Secondary sources only; check against the book. Not in `ref/`. |
| Intro `[^b]` counts | Existing TODO stands; use a real LOC tool, not `wc -l`. |

## About this report

Lead researcher, consolidating four independent reports (`__cdx`, `__cld`, `__grk`,
`__mus`, all in this directory) plus my own verification of the vault records and the
sase repo's git history.

The request as the lead restated it:

> **Research query:** Help me finish the "Conclusion" section of
> `~/bob/sase_blog_contents.md` by writing the full section (in a code block). The
> introduction will define a "master factory": an idealistic software factory that can
> be plugged into any domain or company, with plugins supplying the market and domain
> knowledge each business needs (inspired by Pedro Domingos's *The Master Algorithm*).
> I might also move the "Recursive SASE Improvement" record to the Introduction or
> "What is SASE?" section. Read the section's record notes, and if you don't use one,
> say why.

## Sources

- The four suffix reports in this directory (cdx, cld, grk, mus). grk's placement
  figure (`recursive_sase_improvement_placement__grk.{mmd,png,svg}`) moved here with
  its report; note its recommendation (intro plant) differs from this report's
  primary one ([§1 plant or none](#where-recursive-sase-improvement-lives)).
- `~/bob/sase_blog_contents.md` — current §6 draft, intro, pride opening (read directly).
- `~/bob/sase_blog_zettel/{swes_only_build_factories_now,monorepo_tools_are_trending,recursive_sase_improvement,tree_shaker_not_a_jelly_maker,out_of_tokens,swes_build_the_software_factory}.md`
  — all record notes re-read directly, including the 2026-12-09 cue cards and
  2026-12-11 updates the reports cite.
- sase repo `git log` on master (my own measurement of the `SASE_AGENT=` marker).
- SASE decisions roster (audited read) — no accepted decision governs blog prose;
  `corpus-before-mechanism` and `plugin-commands` were used by cdx/grk as editorial
  calibration only.
- Prior consolidated research cited by the suffix reports:
  `research:202612/sase_blog_conclusion_cue_cards/…`,
  `research:202612/tree_shaker_quote_attribution/…`,
  `research:202612/beyond_the_agent_harness_paper_brief/…`,
  `research:202612/out_of_tokens_issue_intake_and_job_ask/…`.
- External: The Pragmatic Engineer (Gill episode; Beck episode); Domingos, *The
  Master Algorithm* (2015, via secondary sources — not in `ref/`); Hua,
  arXiv:2611.06946 (queued in `ref/`; calibration only).
