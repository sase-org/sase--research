# Super-review of the friend's notes on “What's left for Software Engineers?” and “Conclusion”

> **Research query:** The friend finished a final review of sections 6 and 7 of
> `~/bob/sase_blog_contents.md`. His notes are in
> `~/bob/ref/notes/sase_blog_contents_261213.md` (nine Highlights comments on a
> 2026-12-13 08:37 snapshot). Approve, reject, or modify every comment; proofread
> the same sections independently; and tell the planner exactly what to implement.

Researcher: `grk`. Scope is only `## 6. What's left for Software Engineers?` and
`## 7. Conclusion` in the live draft. No other researcher's report from this swarm
was consulted.

## Bottom line

**Verdict: implement a mixed pass.** Of the nine friend comments, **four are
approved**, **four are modified**, and **one is rejected**. On top of that, the
planner should land **two objective proofread fixes** (drop “Google” from the
Gill sentence; add “to” after “assigned”). Keep June 2026. Keep the Anthropic
Scion sentence in the body. Keep “knowing your users, your product, and your
market.” Keep the pride line as the last sentence of the post.

The friend's snapshot is the 08:37 PDF of the whole note. The live draft has
moved in one material way since then: the Gill sentence now names Google, which
Gill did not. Revert that.

Paste-ready prose for both sections is in [The draft to paste](#the-draft-to-paste).
Do not mention commit-tag history, `AGENT=` vs `SASE_AGENT=`, or this review in
the blog.

## Comment roster

Comments are in Highlights order. IDs are from
`~/bob/ref/notes/sase_blog_contents_261213.md`. Quotes are the friend's
highlighted spans.

| ID | Highlight | Friend's ask | Verdict |
| --- | --- | --- | --- |
| `h-bd009e335aad` | `us` | Emphasize? | **Approve** — italicize `*us*` |
| `h-ae3c457c55da` | `, though` | Remove this? | **Approve** — delete `, though` |
| `h-c22c1db6d3e2` | Anthropic seven-person / five-month sentence | Footnote / reference note at the bottom? | **Modify** — keep in the body; the inline link is the citation |
| `h-6967e61c8ce0` | `June 2026` | Fact-check; maybe March or April? | **Modify** — keep June; do not backdate |
| `h-9e016588a82b` | `Taken further, that's really what SASE is for: building the next SASE (RSI =` | Replace with `Taken further, SASE was built to support RSI (` | **Modify** — keep “building the next SASE”; keep the RSI joke as a gloss |
| `h-65670bdb8822` | `: knowing your users, your product, and your market` | Delete this text? | **Reject** |
| `h-7b350be5a12e` | `I'm` | Prepend `Besides, `? | **Approve** |
| `h-4fb7fd19b159` | The introduction sentence | Issues/PRs hedge; last paragraph = “Thanks for reading!” + “If …” | **Modify** — land the hedge and the Thanks/If rewrite; keep the pride line after it |
| `h-7330ec9ce81b` | Pride sentence | Move to the end of the previous section? | **Modify** — do not move it into §6; keep it as the last line of the post |

## Comment by comment

### 1. `us` — Approve (italicize)

The highlight is the pronoun in “the work that used to need us” (§6, second
paragraph, PDF page 3). Emphasis belongs on *who* those jobs needed, which is
the point of the “only” clarification two sentences earlier.

Implement as Markdown italics, not bold (bold is already used for `ONLY`) and
not the whole clause:

```markdown
But the work that used to need *us* is turning into parts of the factory.
```

Do not italicize the earlier “we” in “the ONLY job we have left.” One marked
pronoun is enough.

### 2. `, though` — Approve (delete)

The sentence is “There's a silver lining, though: the job we have left is a big
one.” “Silver lining” already names the turn after the depressing thesis.
“Though” is filler.

Implement:

```markdown
There's a silver lining: the job we have left is a big one.
```

### 3. Anthropic Scion sentence — Modify (keep in the body)

The friend asks whether the seven-person / five-month / “tell Claude no”
sentence should become a footnote. **Do not move it.** It is the proof of
“building it still takes Software Engineers,” not a citation of a number. A
footnote would bury the best evidence in the paragraph.

The claims check out against Anthropic, *Redesigning source control at
Anthropic* (updated 2026-10-15), canonical URL
`https://www.anthropic.com/research/redesigning-source-control` (the
`/engineering/` URL 308s here):

- “fully migrated our monorepo from git in five months”
- “A team of seven people built both Scion and Antique”
- “All of the engineers who worked on this system would now rate Claude as
  better at *writing* code than them.”
- “Very often, we found that the role of the engineers was to tell Claude
  ‘no.’”

The live draft already links the phrase “built Anthropic's in-house replacement
for git.” That is enough. Do not add a third numbered footnote (`[^gill]` and
`[^scale]` already sit on this paragraph). `[^scale]` already quotes a
different Anthropic line (“this class of problems will become more commonplace
over the next six to 12 months”) and should stay attached to the Gill tooling
claim.

Acknowledgments list Nick G. plus seven initials; the article body still says
“a team of seven.” Keep “seven” as the article states it in prose.

### 4. `June 2026` — Modify (keep June; do not backdate)

The friend asked for a silent month fix if March or April is right, and asked
that tag history stay out of the blog.

Measured on this checkout of `sase` (HEAD `db1149c40e`, 17,429 commits):

| Window | Commits with `AGENT=` or `SASE_AGENT=` | Share |
| --- | ---: | ---: |
| 2026-03 | 0 / 1,659 | 0% |
| 2026-04 | 0 / 1,642 | 0% |
| 2026-05 | 334 / 3,428 | 9.7% |
| Since 2026-05-24 (first `AGENT=` trailer) | 9,832 / 10,324 | 95.2% |
| Since 2026-06-01 | 9,498 / 9,931 | 95.6% |
| Since 2026-06-27 (first `SASE_AGENT=` trailer) | 8,038 / 8,363 | 96.1% |

`src/sase/workflows/commit/runtime_tags.py` landed 2026-05-24
(`5998fc2434`, keys `AGENT` and `MACHINE`). The `SASE_` prefix landed
2026-06-27 (`d6711811f2`, `feat(commit)!: prefix SASE commit footer tags with
SASE_`). March and April have no provenance trailers, so “nearly every commit
since March/April” is not a claim the footnote can support.

May as a whole is 9.7% tagged, so “since May 2026” is false. “Since late May”
would be true if the footnote counted legacy `AGENT=` as well as `SASE_AGENT=`.
The live footnote measures `SASE_AGENT=` since 2026-06-27 at revision
`bb33511081` (7,980 / 8,331 = 96%). That method matches the prose “since June
2026.”

**Keep “June 2026” in the body and keep the 2026-06-27 footnote window.** Do
not write “March,” “April,” “May,” or any tag-rename story. Leave the
`[^self]` TODO in place; re-derive on publish day.

### 5. RSI rewrite — Modify (keep the aphorism)

The friend wants:

> Taken further, SASE was built to support RSI (“

That swap does three things the surrounding paragraph cannot afford:

1. It drops the landing of the compiler/bootstrap metaphor (“building the next
   SASE”), which is the claim the recursive-SASE fold was written to carry
   (`sase_blog_zettel/recursive_sase_improvement.md`: “SASE's purpose is to
   build the next SASE”).
2. It makes RSI the grammatical object of “was built to support,” which reads
   as a takeoff mission. The same fold says to skip the phrase “recursive
   self-improvement” because readers will hear an AI-takeoff claim. A joke
   expansion of RSI is a wink; “built to support RSI” is the claim.
3. “Was built to support” is weaker than “that's really what SASE is for.”

Keep the current sentence. Optional tightening of the gloss only (not required):

```markdown
Taken further, that's really what SASE is for: building the next SASE (RSI = Recursive SASE Improvement 😄).
```

### 6. “knowing your users, your product, and your market” — Reject (keep)

Deleting the gloss leaves “the domain knowledge encoded in the plugins that
hook into it” hanging, and the next sentence (“That sounds a lot more like
product management”) has nothing concrete to point at. The colon clause is the
bridge from plugins to PMs. Keep it.

“Product Engineer” as a title is real enough for “the industry seems to have
taken a liking”: Pendo (2026-06-15) and follow-ups through late 2026 treat the
phrase as a post-May-2025 hiring label. No change needed there.

### 7. Prepend “Besides, ” to “I'm running…” — Approve

The highlight is the “I'm” that opens the job-search paragraph in §7, not the
pride sentence. Implement:

```markdown
Besides, I'm running too low on time, money, and tokens to keep working on SASE at the pace I have been.
```

It hinges the tree-shaker admission (SASE still isn't jelly) to the resource
constraint without pretending they are the same fact. Slight risk: a hostile
reader can hear a stacked excuse. The voice still matches the rest of the
close, so take the friend's hinge.

### 8. Issues/PRs hedge + “Thanks for reading!” / “If” — Modify

Two asks in one comment. Land both of the wording asks; do not let “last
paragraph” steal the pride line (see comment 9).

- **Hedge:** The 2026-12-11 `out_of_tokens` cue said “no fix or cadence
  promises.” A sentence that *refuses* a timeline is a non-promise, not a
  cadence. Add it after the issue link, and mention PRs as the friend asked.
  One sentence, no SLA, no “ASAP” (that word is a timeline):

  ```markdown
  If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose). I'll try to respond to issues and PRs as soon as I can, but I can't commit to a timeline.
  ```

  Checked: `sase-org/sase` is public, `has_issues: true`,
  `blank_issues_enabled: false`, templates are Bug / Feature / Question, so
  `/issues/new/choose` is the right URL. Do not add a second hyperlink for
  PRs.

- **Thanks / If:** Split the introduction onto its own paragraph so it can
  start with “Thanks for reading!” and “If” as the friend asked. That
  paragraph is the job ask. The pride line stays after it, so it is not
  literally the last paragraph of the post.

```markdown
Thanks for reading! If this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on [my GitHub profile](https://github.com/bbugyi200)).
```

GitHub's user API reports a public email on `bbugyi200`
(`bryanbugyi34@gmail.com`); the profile also shows LinkedIn. Do not print the
address in the post.

### 9. Move the pride line to the previous section — Modify (keep it last)

“Previous section” in a numbered post is §6. Moving the line there stacks it
on “I'm still an engineer! 🎉” and “I bet it sticks,” then leaves §7 ending
on a CTA. The intro opened on “I've always been proud to call myself a
Software Engineer.” The matching close belongs at the end of the post, after
the ask.

Do not move the sentence. Do not delete the §6 parenthetical either; one is a
title joke inside the Product Engineer beat, the other is the intro callback.

If the friend meant “previous paragraph” (the tree-shaker paragraph), still
don't: that would put pride in the middle of §7 and make the ask the last
word. The ask can be the last *action*; the pride line should be the last
*sentence*.

## Independent proofread

Objective fixes the planner should land even though the friend did not mark
them. The friend's PDF (08:37) still said “Netflix and Facebook”; the live
draft added Google after that pass.

1. **Drop “Google,” from the Gill sentence.** Gill at the tooling beat (source
   transcript around the 18:44 mark the footnote already cites): “the way
   Netflix, Facebook used to ship with thousands of engineers and the kind of
   tooling they needed … is something that small teams are going to need now
   with AI.” Google appears later in the episode as “ex-Google” talent and as
   Ads/Cloud, not as the third tooling company in that claim. `[^scale]`
   already names Netflix and Facebook. Anthropic's Scion post mentions
   Google's Piper as prior art for monorepo VCS; that does not license adding
   Google to Gill's list.

   Live (wrong):

   ```markdown
   companies like Google, Netflix, and Facebook
   ```

   Implement:

   ```markdown
   companies like Netflix and Facebook
   ```

2. **Add “to” after “assigned.”** “the ones a Product Manager was traditionally
   never assigned” is missing its preposition. Implement “never assigned to.”

Non-blocking notes (do **not** change unless a later sitting wants them):

- “About a year” / “the last year”: the `sase` repo's first commit is
  2026-02-14 (~10 months before this draft). Keep the round number; the gai →
  sase migration may sit behind it, and both sections already use “year.”
- “**…may be the ONLY…**”: hedge plus all-caps is a mixed signal. The zettel
  claim was “is the ONLY job.” Leave it; the friend did not touch it.
- Jesse Jackson: Beck's Still Burning S1E1 transcript at 37:14–37:20 is “in
  the words of the late Reverend Jesse Jackson, I'm a tree shaker, not a jelly
  maker.” Jackson died 2026-02-17 (LA Times, NPR, CBS). “Late” is correct.
  Hyphenation (`tree-shaker`) is optional; match Beck's unhyphenated form.
- Gill at ~25:15: “the human code review is dead, but the human review is not
  dead.” `[^gill]` already has this. No change.
- `[^self]` counts will have drifted by publish day; leave the TODO.

## The draft to paste

Replace the prose under `## 6. What's left for Software Engineers?` through
the last prose paragraph of `## 7. Conclusion`. Keep every existing footnote
definition (`[^gill]`, `[^scale]`, `[^self]`, `[^jackson]`) and every
`→ [[sase_blog_zettel/…]]` line exactly as they are. Do not add footnotes.
Do not retouch headings.

### Section 6 prose

```markdown
After about a year of building SASE, I've come to a somewhat depressing conclusion. It is not enough to say that understanding how to build software factories is crucial for modern Software Engineers. I think it's more than that: **Building the software factory may be the ONLY job we have left.**

By "only", I mean the jobs a Software Engineer was once uniquely needed for — the ones a Product Manager was traditionally never assigned to. Writing the code. Reviewing it. Debugging it. Shepherding it into production. Talking to users was never one of those jobs (a good PM was always doing it too). But the work that used to need *us* is turning into parts of the factory. Code review, for example, is already drifting away from reading diffs line by line and towards checking plans and outputs.[^gill]

There's a silver lining: the job we have left is a big one. The first thing building a factory taught me is how fast it can outgrow you. When agents write the code, even a one-person project runs into monorepo problems in months. Small teams are about to need the kind of tooling that companies like Netflix and Facebook once built for thousands of engineers,[^scale] and building it still takes Software Engineers. The seven people who [built Anthropic's in-house replacement for git](https://www.anthropic.com/research/redesigning-source-control) in five months say that Claude writes better code than they do, but it was still their job to understand the whole system and, very often, to tell Claude "no".

So where does this end? I don't think anyone sits down and designs the master factory. I think it gets bootstrapped, the way a compiler eventually compiles itself, with each factory's most important product being a slightly better factory. SASE already does a small version of this: nearly every commit it has received since June 2026 was made by an agent that SASE launched.[^self] Taken further, that's really what SASE is for: building the next SASE (RSI = Recursive SASE Improvement 😄).

Follow that chain far enough and you reach the master factory. Once it exists, the only expertise that keeps its value may be the domain knowledge encoded in the plugins that hook into it: knowing your users, your product, and your market. That sounds a lot more like product management than engineering to me. But we're not there yet. Until then, the industry seems to have taken a liking to the title "Product Engineer". That feels honest enough from my perspective, while keeping my ego intact (I'm still an engineer! 🎉). I bet it sticks.
```

### Section 7 prose

```markdown
Kent Beck likes to describe himself with a line he borrowed from the late Reverend Jesse Jackson: "I'm a tree shaker, not a jelly maker."[^jackson] Some people knock the fruit loose; others turn it into something that keeps. I've spent the last year shaking this tree, and SASE still isn't jelly. But this post was never about SASE being ready. It was about the interesting things that fell out of the tree.

Besides, I'm running too low on time, money, and tokens to keep working on SASE at the pace I have been. To be clear, I'm not winding it down — it's still how I write software every day — but a week or two after this post goes up, most of my time will shift towards my job search. If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose). I'll try to respond to issues and PRs as soon as I can, but I can't commit to a timeline.

Thanks for reading! If this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on [my GitHub profile](https://github.com/bbugyi200)).

I'm still proud to call myself a Software Engineer, and I'll be just as proud of whatever they call us next.
```

## Planner checklist

Implement:

- [ ] Italicize `*us*` in “need *us*”
- [ ] Delete `, though` after “silver lining”
- [ ] Keep the Anthropic sentence in the body with the existing inline link
- [ ] Keep “June 2026” and the `[^self]` TODO / 2026-06-27 window
- [ ] Keep “building the next SASE (RSI = Recursive SASE Improvement 😄)”
- [ ] Keep “knowing your users, your product, and your market”
- [ ] Prepend `Besides, ` to the job-search sentence
- [ ] Add the issues/PRs hedge; no timeline, no “ASAP”
- [ ] Start the introduction paragraph with `Thanks for reading! If`
- [ ] Leave the pride sentence as the last line of §7
- [ ] Change `Google, Netflix, and Facebook` to `Netflix and Facebook`
- [ ] Change `never assigned` to `never assigned to`

Do not implement:

- [ ] March/April (or May) in place of June
- [ ] Any blog mention of `SASE_*` / `AGENT=` tag history
- [ ] Moving the Scion sentence into a footnote
- [ ] `SASE was built to support RSI`
- [ ] Deleting the users/product/market gloss
- [ ] Moving the pride line into §6
- [ ] Printing Bryan's email address
- [ ] A second URL for pull requests
- [ ] New footnotes
- [ ] Edits outside §6 and §7 prose

## Sources

- Live draft: `~/bob/sase_blog_contents.md` (§6 lines 155–169, §7 lines 175–183
  at the time of this review)
- Friend's notes: `~/bob/ref/notes/sase_blog_contents_261213.md` (captured
  2026-12-13T08:37-0500; nine highlights)
- Snapshot PDF: `~/bob/lib/notes/sase_blog_contents_261213.pdf`
- Close-track zettels: `swes_only_build_factories_now`,
  `monorepo_tools_are_trending`, `recursive_sase_improvement`,
  `tree_shaker_not_a_jelly_maker`, `out_of_tokens`
- Anthropic, *Redesigning source control at Anthropic*,
  https://www.anthropic.com/research/redesigning-source-control (updated
  2026-10-15); library note `[[ref/blogs/redesigning_source_control]]`
  (finished 2026-10-21; stored URL is the `/engineering/` form)
- Harjot Gill on *The Pragmatic Engineer*, 2026-11-18,
  https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews
  and captured transcript
  `~/bob/.bob/ref-sources/blogs/software_factories_and_code_reviews_with_harjot_gill--e41aa6736536/source.md`;
  library note `[[ref/blogs/software_factories_and_code_reviews_with_harjot_gill]]`
  (finished 2026-11-21)
- Kent Beck, *Still Burning* S1E1 “Nobody Knows”, publisher transcript
  https://share.transistor.fm/s/32f34c78/transcript.txt (37:14–37:20)
- Jesse Jackson death: LA Times / NPR / CBS, 2026-02-17
- `sase` git history on this checkout: first `AGENT=` 2026-05-24T13:41:50-04:00;
  first `SASE_AGENT=` 2026-06-27T09:19:38-04:00; prefix commit `d6711811f2`
- GitHub: `gh api users/bbugyi200`, `gh api repos/sase-org/sase`,
  `.github/ISSUE_TEMPLATE/` (Bug / Feature / Question; `blank_issues_enabled: false`)
- Pendo, *The evolution of the product engineer [2026]*, 2026-06-15,
  https://www.pendo.io/pendo-blog/product-engineering/

None of the project's accepted architectural decisions govern blog voice.
The RSI modification follows the recursive-SASE zettel's skip note, not an
ADR.

Library check: 2 of 7 cited-source candidates already in the library (2
finished: Anthropic Scion, Gill episode). The Still Burning transcript, the
Kent Beck *Pragmatic Engineer* episode, the GitHub profile, and the issue
chooser are not `ref/` notes; they were checked live instead.
