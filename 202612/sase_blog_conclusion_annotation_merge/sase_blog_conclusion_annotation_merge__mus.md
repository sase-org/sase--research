# SASE Blog Contents Conclusion Update — Research (mus)

**Research question:** Update the `## 6. Conclusion` section of `~/bob/sase_blog_contents.md`
to reflect the intent in Bryan's annotations on the recommended master-factory draft,
as captured in `ref/chat/sase_blog_master_factory_conclusion.md` (10 highlights,
2026-12-11/12). Agree with each annotation where it holds; disobey only with a
strong reason and say why.

**Inputs read directly (no peer reports consulted):**

- Recommended draft: `research:202612/sase_blog_master_factory_conclusion/sase_blog_master_factory_conclusion.md`
  (the consolidated draft, ~620 words plus footnotes).
- Annotations: `~/bob/ref/chat/sase_blog_master_factory_conclusion.md` plus the fuller
  highlight sidecar `~/bob/lib/chat/sase_blog_master_factory_conclusion.md`.
- Current target: `~/bob/sase_blog_contents.md`, `## 6. Conclusion` (short 2-paragraph
  draft plus record links).
- Records: `swes_only_build_factories_now.md`, `monorepo_tools_are_trending.md`,
  `recursive_sase_improvement.md`, `tree_shaker_not_a_jelly_maker.md`,
  `out_of_tokens.md` under `~/bob/sase_blog_zettel/`.
- Supporting material: `~/bob/ref/blogs/redesigning_source_control.md` (Anthropic,
  "Redesigning source control at Anthropic," 2026-10-13) and `~/bob/sase_post_blog.md`
  `^cyan` task (sase-org/cyan open-source Scion idea, blocked).

## Bottom line

1. I agree with 7 of 10 annotations outright, agree conditionally with 2, and
   disobey 1 (the RSI parenthetical) for tone and jargon reasons explained below.
2. The paste-ready replacement in this report keeps the recommended draft's
   8-paragraph chain (thesis, scope, scale-plus-Scion, bootstrap kicker,
   master-factory payoff, jelly permission, status, job-ask closer) while applying
   every annotation that survives scrutiny.
3. Net effect versus the recommended draft: cut the control-callback opener, bold
   the thesis, end the scope paragraph at the Gill sentence, replace the
   VCS-agnostic portability paragraph with a compressed scale premise plus a
   Scion supporting sentence, keep the RSI kicker clean, fix the jelly grammar,
   keep the factory-pride closer (not "one of the last"), and link the GitHub
   profile.

## Annotation-by-annotation verdicts

### 1. "I opened this post by admitting..." — "This statement isn't great!" — AGREE

The hedge ("may have been") plus the vague "take back some control" undersells the
intro's actual pride paragraph ("I've always been proud to call myself a Software
Engineer"). The recommended draft opens with two sentences only to immediately
restate the thesis more strongly in sentence three ("It is not enough to say...").

Decision: cut the control sentence. Open on the "somewhat depressing conclusion"
line (which annotation 2 keeps), then the bold thesis. The pride callback still
lands where it matters — in the final paragraph ("I'm still proud..."). Losing the
opening callback is the cheaper cut; the trim ladder in the recommended draft
already lists these two sentences as cut #2.

### 2. "What I got instead... somewhat depressing conclusion." — "But this line is okay." — AGREE

Keep verbatim. It is the record claim (`swes_only_build_factories_now.md`) nearly
verbatim and supplies the honest cost the triage demanded. It also bridges the
intro's pride to the categorical thesis without re-arguing §4.

### 3. "building the software factory is the ONLY job we have left." — "should be bold" — AGREE

The current `sase_blog_contents.md` §6 already bolds this thesis; the recommended
draft accidentally lost the bold. Restore it. Caps-only ONLY is easy to skim past;
bold plus caps marks the post's thesis for scanners. No downside.

Proposed: **Building the software factory is the ONLY job we have left.**

### 4. Scope paragraph — "I like this part... Let's drop the rest." — AGREE

The liked part is the 2026-12-11 scope clarification (SWE-exclusive jobs; PM never
assigned them; user-talk and market knowledge never counted; review drifting to
plans/outputs with the Gill footnote). That update correctly supersedes the older
cue's "talking to users becomes part of the factory" and should stay intact
through `[^gill]`.

"Drop the rest" means dropping, after the Gill sentence: "Somebody still has to
build those checks, wire them together, and fix them when something slips through.
That's the job. It's an interesting one. It just isn't the one I was so proud of."

I agree to drop it. The dropped sentences editorialize before the evidence arrives,
and the pride sting ("isn't the one I was so proud of") duplicates the closer's
job. Ending the paragraph on the review sentence leaves a clean setup: scope
defined, evidence cited, next paragraph supplies the lived cost.

### 5. "The commit and line counts... roughly one user." — "This line should be dropped." — AGREE

The intro owns the `~19K commits / ~4.2M lines / ~1 user` stats (with `[^b]` TODO
to re-derive). Requoting them in §6 forces a second re-derivation, risks stale
numbers on publish day, and spends words restating what the reader just saw. The
scale point survives without numbers (see next item).

### 6. Agnostic portability paragraph — "drop; add Scion/podcast support; paragraph is about SWE expertise still needed for monorepo/scalable tools" — CONDITIONAL AGREE

The paragraph as recommended ("If I were starting over... agnostic about the
model, the VCS, the code host... can't be carried into a second company") makes a
portability claim the post never proves and the codebase only partly lives. I agree
to drop those two portability sentences.

I agree with the replacement direction: one to two sentences of external support
for "SWE expertise still needed to build scalable tools." The Anthropic Scion post
is the right citation, and it is already in the vault as
`ref/blogs/redesigning_source_control.md`:

- Anthropic built Scion (in-house VCS) plus Antique (review), search, and landing
  systems with a team of seven and migrated a monorepo off git in five months.
- Scion's premise is agent-driven scale: concepts "only make sense for truly
  enormous monorepos, with either tens of thousands of engineers or swarms of
  agents prolifically writing code," and Anthropic expects "this class of problems
  will become more commonplace over the next six to 12 months."
- Engineers still steer: members "still review every change request... examine the
  intent of the change as opposed to reading every line of code," matching the
  Gill "plans and outputs" framing already footnoted in ¶2.

That is independent corroboration from a team operating at the scale SASE reached
with one operator. Use it; do not link `sase-org/cyan` (the open-source Scion
idea in `sase_post_blog.md` `^cyan` is blocked/unbuilt — linking it from the close
promises a roadmap the time budget contradicts, as the consolidated draft already
warned).

One qualification: do not delete the scale premise entirely. Without "when agents
write the code, even a one-person project reaches monorepo scale in months," the
Scion sentence hangs with no lived cost connecting the thesis to the citation.
Compress to one clause, then the Scion sentence. Proposed (see draft ¶3):

> When agents write the code, even a one-person project reaches monorepo scale in
> months. Anthropic hit the same wall at team scale: seven people built Scion, an
> in-house VCS, plus review and search tooling in five months, and expect this
> class of problems to become commonplace as agents write more code.[^scion]

The podcast half of the request is already satisfied by `[^gill]` (Pragmatic
Engineer episode with Harjot Gill) retained in ¶2; no second podcast hunt is
needed before publish. If the buried podcast reference resurfaces, it can swap in
for or join `[^scion]`, but the post should not block on it.

### 7. "SASE's purpose is to build the next SASE." — Append " (RSI = Recursive SASE Improvement laugh-emoji)" — DISAGREE

I disobey this one annotation, with respect. Reasons:

- The kicker works because it is terse and biblical ("each factory's most
  important product being a slightly better factory... SASE's purpose is to build
  the next SASE"). An inline acronym definition plus emoji pops the solemnity at
  the exact moment the argument turns from depressing to generative.
- "RSI" is already taken (repetitive strain injury) and "recursive
  self-improvement" is language every record note since 2026-12-09 says to avoid
  (readers hear FOOM/singularity). Formalizing the in-joke invites the takeoff
  reading the compiler analogy was chosen to avoid.
- The self-hosting receipt already exists as `[^self]` ("nearly every commit since
  last summer was made by an agent SASE launched"). That footnote is the proof;
  the sentence does not need a gloss.

Alternative that honors the humor without paying the cost: keep the sentence clean
in body copy. If Bryan wants the laugh, put it in the commit message or the
social post, not the launch post's thesis bridge.

### 8. "attempt at some" → "attempt at making some" — AGREE

Straight copyedit. "Attempt at some jelly" is ungrammatical; "attempt at making
some jelly" fixes the gerund without changing voice. Zero risk.

### 9. Closer "the job turned out to be building the factory." vs "even if I'm one of the last." — THINK HARD: KEEP FACTORY, CONDITIONAL AGREE

Bryan is right the closing paragraph must be excellent; it carries pride, thesis,
and the job ask in ~60 words. I weighed both lines:

- "Even if the job turned out to be building the factory" closes the pride arc
  the post opened ("proud to call myself a Software Engineer" → "ONLY job" →
  "still proud"). It answers *what remains* and sets up "your company could use
  help building its software factory" in the next sentence. The ask follows
  logically from the pride sentence.
- "Even if I'm one of the last" is punchier in isolation but answers *who
  remains*. It risks elegy/self-pity ("last of breed"), undercuts the ask (why
  hire a holdout?), and drops the factory callback at the moment the whole post
  should pay it off. It also duplicates the depressing note without resolving it.

Decision: keep the factory clause as the pride sentence, tightened with an em dash,
then the conditional job ask as the final sentence (per the 2026-12-11 15:43
rewrite: setup tied to pride, ask last). If Bryan wants the "one of the last"
pathos, use it one sentence earlier as color, never as the pride sentence itself.
The draft below keeps the factory version; a variant with the elegy line is noted
after it but not recommended.

### 10. "my email is on my GitHub profile" — "Make sure that we link to my GitHub profile here." — AGREE

A job ask with no route is a dead end. Link it: `[my GitHub profile](https://github.com/bbugyi200)`
(profile handle corroborated across bob notes, e.g. mail and dotfiles references
to `github.com/bbugyi200`). Keep the issue-chooser link for bugs/questions
(`https://github.com/sase-org/sase/issues/new/choose`) in the preceding paragraph
so each ask has exactly one venue: bugs → issues, work → profile email. Verify
before publish that the profile email is actually public.

## Paste-ready replacement for `## 6. Conclusion`

Replacement body for `~/bob/sase_blog_contents.md`, `## 6. Conclusion`. Footnote
labels follow the post's existing `[^x]` style. Word count ~540 plus footnotes.

```markdown
## 6. Conclusion

What I got instead, about a year later, is a somewhat depressing conclusion. It is not enough to say that understanding how to build software factories is crucial for modern Software Engineers. I think it's more than that: **Building the software factory is the ONLY job we have left.**

Let me clarify what I mean by "only". I mean the jobs a Software Engineer was once uniquely needed for — the jobs a Product Manager was traditionally never assigned. Writing the code. Reviewing it. Debugging it. Shepherding it into production. Talking to users was never one of those jobs (a good PM was always doing it too), and knowing your market still matters as much as it ever did. But the work that used to need *us* is turning into parts of the factory. Code review, for example, is already drifting away from reading diffs line by line and towards checking plans and outputs.[^gill]

When agents write the code, even a one-person project reaches monorepo scale in months. Anthropic hit the same wall at team scale: seven people built Scion, an in-house version control system, plus review and search tooling in five months — and expect this class of problems to become commonplace as agents write more code.[^scion] Somebody still has to build that tooling. That expertise has not gone away.

So where does this end? I don't think anyone sits down and designs the master factory. I think it gets bootstrapped, the way a compiler eventually compiles itself, with each factory's most important product being a slightly better factory. SASE already works this way: nearly every commit it has received since last summer was made by an agent that SASE launched.[^self] If I'm honest about what SASE is for, it's this: SASE's purpose is to build the next SASE.

Follow that chain far enough and you reach the master factory. Once it exists, the only expertise that keeps its value may be whatever goes into the plugins: knowing your users, your product, and your market. That sounds a lot more like product management than engineering to me. But we're not there yet. Until then, the industry seems to have taken a liking to the title "Product Engineer". That seems honest enough from my perspective, while keeping my ego intact (I'm still an engineer! 🎉). I bet it sticks.

Kent Beck likes to describe himself with a line he borrowed from the Reverend Jesse Jackson: "I'm a tree shaker, not a jelly maker."[^jackson] Some people knock the fruit loose; others turn it into something that keeps. I've spent the last year shaking this tree, and this post was my attempt at making some jelly anyway. I hope it tasted good but, if not, I'm okay with that. This post was never about SASE being ready. It was about the interesting things that fell out of the tree. Take whichever ones you like. You don't need SASE to use them.

I'm running too low on time, money, and tokens to keep working on SASE at the pace I have been. To be clear, I'm not winding it down — it's still how I write software every day — but a week or two after this post goes up, most of my time will shift towards my job search. If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose).

I'm still proud to call myself a Software Engineer — even if the job turned out to be building the factory. So if this post rang true and your company could use help building its software factory, I'd be grateful for an introduction ([my email is on my GitHub profile](https://github.com/bbugyi200)).

[^gill]: Harjot Gill on The Pragmatic Engineer: [Software factories and code reviews](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews). TODO: Confirm the "review plans and outputs, not every line" framing against the episode transcript before publishing!
[^scion]: Anthropic, [Redesigning source control at Anthropic](https://www.anthropic.com/engineering/redesigning-source-control) (2026-10-13): Scion (in-house VCS) plus Antique (review), search, and landing tooling, built by seven people with a five-month git migration; "this class of problems will become more commonplace over the next six to 12 months" as agents write more code. TODO: Confirm quote wording against the post before publishing!
[^self]: TODO: Re-derive on publish day! Last measured 2026-12-11: 7,906 of the 8,228 commits to the sase repo since 2026-06-27 carry a `SASE_AGENT=` marker, including 697 of the 700 since 2026-11-01; the rest are release-automation commits.
[^jackson]: Jackson used the line to describe himself by 1987. Beck credits him whenever he repeats it, including on [The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software) (around 2:22:33).
```

Not-recommended variant for ¶8 sentence 1 (recorded per annotation 9, not proposed):
"I'm still proud to call myself a Software Engineer, even if I'm one of the last."
Rejected because it trades the thesis callback for elegy and weakens the
following job ask; listed here only so the lead synthesizer sees the option was
considered.

## What changed relative to the recommended draft, and why

- Cut ¶1 sentence 1 (control callback) per annotation 1; kept sentence 2 per
  annotation 2.
- Bolded the thesis per annotation 3.
- Ended ¶2 at the Gill sentence per annotation 4.
- Replaced ¶3's second and third sentences (agnostic/portability) with the
  compressed scale clause plus Scion sentence per annotation 6; dropped the
  one-user requote per annotation 5; retained "Somebody still has to build that
  tooling" as the paragraph's payoff for annotation 6's stated purpose.
- Kept ¶4 kicker clean per the disagreement in annotation 7.
- Fixed jelly grammar per annotation 8.
- Kept factory-pride closer per annotation 9 analysis; linked profile per
  annotation 10.

## Verify before publishing

- `[^self]` counts: re-derive on publish day (last: 7,906/8,228 since 06-27).
- `[^scion]` quotes: confirm "seven people / five months / commonplace over the
  next six to 12 months" wording against the Anthropic post (vault copy at
  `ref/blogs/redesigning_source_control.md` is the source of these paraphrases).
- `[^gill]` framing: confirm "plans and outputs, not every line" against the
  episode transcript.
- `[^jackson]`: attribution already established by prior research
  (`tree_shaker_quote_attribution`); no re-verification needed beyond link rot.
- GitHub profile: confirm `https://github.com/bbugyi200` shows a public email;
  confirm issue chooser accepts logged-out submissions.
- Do not link `sase-org/cyan` from §6 (blocked idea); do not add a Scion-vs-git
  explainer to §6 (belongs in intro or Future Work, if anywhere).

## Sources

- `~/bob/ref/chat/sase_blog_master_factory_conclusion.md` and
  `~/bob/lib/chat/sase_blog_master_factory_conclusion.md` (annotations).
- Recommended draft under `research:202612/sase_blog_master_factory_conclusion/`
  (base file only; no suffix peer reports read).
- `~/bob/sase_blog_contents.md` §6 and intro stats.
- Zettel records listed above; 2026-12-08/09/11 notes take precedence in that
  order.
- `~/bob/ref/blogs/redesigning_source_control.md` for Scion claims;
  `~/bob/sase_post_blog.md` `^cyan` for the blocked-status caution.
