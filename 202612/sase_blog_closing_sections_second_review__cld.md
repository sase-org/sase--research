# SASE blog sections 6 and 7: second review on top of the friend's notes

> **Research query:** A friend finished a final review of the "What's left for Software
> Engineers?" and "Conclusion" sections of `~/bob/sase_blog_contents.md`. Approve,
> reject, or modify each of their comments, proofread the sections independently, and
> give the planner the edits to implement.

## Bottom line

**Apply 12 edits, then stop polishing these two sections.** Of the friend's nine
comments, I approve four (one needs lighter wording and one needs a linked fix), modify
four, and reject one.

- **The rejected comment is the date check.** "June 2026" is right and should stay. The
  footnote behind it is wrong, because it counts only one of the two spellings of the
  commit marker.
- **An earlier report got this wrong too.** `sase_blog_software_engineers_critique`
  recommends "since late June 2026". Don't apply that. It has the same counting error.
- **My own proofread adds three edits:** a Kent Beck timestamp that doesn't hold up, a
  contact route that signed-out readers can't see, and one wrong connective ("Until
  then").
- **One thing to do outside the draft:** answer
  [PR #301](https://github.com/sase-org/sase/pull/301) before publishing a line that
  says you'll respond to PRs. It is from a first-time contributor and has had no reply
  since 2026-09-20.

## Verdicts on the friend's comments

| # | Highlight | Comment | Verdict | What to do |
| --- | --- | --- | --- | --- |
| 1 | "us" | Emphasize? | **Approve** | `us` → `_us_` |
| 2 | ", though" | Remove this? | **Approve** | Delete it |
| 3 | The Anthropic sentence | Should this be a footnote? | **Modify** | Keep a shorter sentence in the body and move the details to a footnote |
| 4 | "June 2026" | Fact-check; March or April? | **Reject the change** | Keep the month, fix the count in `[^self]` |
| 5 | "Taken further, that's really what SASE is for…" | Replace with "Taken further, SASE was built to support RSI (" | **Modify** | "Taken further, that becomes RSI (Recursive SASE Improvement 😄)." |
| 6 | ": knowing your users, your product, and your market" | Delete? | **Modify** | End the sentence there, and move a shorter version into the next one |
| 7 | "I'm" (running too low…) | Prepend "Besides, "? | **Modify** | Open with "As for SASE itself, " |
| 8 | The job ask | Promise a response without a timeline; open the last paragraph with "Thanks for reading!" | **Approve**, light wording | Both changes, without "ASAP" |
| 9 | "I'm still proud…" | Move to the end of section 6? | **Approve**, plus one linked fix | Move it, and reword the joke it would now sit beside |

### 1. Emphasize "us": approve

The sentence contrasts engineers with the product managers in the sentence before it, so
a reader saying it aloud would stress "us". The December 12 review took the emphasis off
and this one wants it back. Reading it plain and missing the stress is good evidence, so
treat this as settled.

### 2. Remove ", though": approve

"Silver lining" already signals the turn. "There's a silver lining: the job we have left
is a big one" is cleaner.

### 3. Move the Anthropic sentence to a footnote: modify

The friend is right that the sentence is too long (40 words) and carries reference
detail. Moving all of it would leave "building it still takes Software Engineers" with
nothing behind it, and that claim is the paragraph's whole point. It is also why the
sentence exists: the December 12 annotations asked for supporting material in this
paragraph to show that engineering expertise is still needed.

So split it. The body keeps the part people will remember, which is that Claude writes
better code and the engineers still had to tell it "no". The link, the five months, and
the "understand the whole system" point go in a new `[^scion]` footnote.

Both halves check out against
[Anthropic's post](https://www.anthropic.com/research/redesigning-source-control):

- "A team of seven people built both Scion and Antique … and fully migrated to them in
  five months."
- "All of the engineers who worked on this system would now rate Claude as better at
  writing code than them."
- "Very often, we found that the role of the engineers was to tell Claude 'no.'"

### 4. March or April instead of June: reject, but fix the footnote

**The month is right.** I counted every commit on the sase default branch that names the
agent that made it, at revision `db1149c40e`:

| Commits since | All commits | Name an agent | Share |
| --- | ---: | ---: | ---: |
| 2026-05-01 | 13,359 | 9,832 | 74% |
| 2026-05-25 | 10,265 | 9,814 | 96% |
| **2026-06-01** | **9,931** | **9,498** | **96%** |
| 2026-06-27 | 8,363 | 8,038 | 96% |
| 2026-11-01 | 760 | 757 | 99.6% |

**The friend's hunch about the tags is also right.** Commits began naming their agent on
2026-05-24, as `AGENT=` (commit `5998fc2434`). The marker was renamed to `SASE_AGENT=` on
2026-06-27 (commit `d6711811f2`). No commit before May 24 has either one.

**March or April can't be shown.** SASE was clearly involved by then: 73% of April's
commits carry a weaker trace, meaning a `PLAN=` line, a bead ID in the subject, or an
SDD-plan subject. That isn't "nearly every commit", and it doesn't prove an agent made
them. The transcripts I could find on athena and apollo only go back to July. June is
the first full month the history supports.

**The footnote needs correcting.** It starts at June 27 only because it searched for
`SASE_AGENT=`. Counting from June 1 that way gives 81%, which is why the earlier critique
thought the month was wrong. The replacement in E4 counts both spellings from June 1.

The friend asked to keep the tag history out of the post. The only mention in E4 is inside
the `TODO:` clause, which gets deleted on publish day. Without it, the next person to
refresh the number will repeat the mistake.

### 5. Reword the RSI sentence: modify

The friend's structure is better. Putting "RSI" first and expanding it afterwards lets
the joke land, and it drops the clunky "that's really what SASE is for".

The problem is "SASE was built to support RSI". The post opens by saying the opposite:
you'd *like* to say SASE "spawned from some grand vision", but it may have just been
pride. "Taken further, that becomes RSI (Recursive SASE Improvement 😄)." keeps the joke
and makes no claim about why SASE was built.

### 6. Delete "knowing your users, your product, and your market": modify

A plain deletion breaks the next sentence. "The domain knowledge encoded in the plugins…
That sounds a lot more like product management than engineering" doesn't follow, because
writing plugins sounds like engineering. Users and markets are what make it sound like
product management.

This is the second review in a row to object to this clause, so it shouldn't stay as it
is. Ending the sentence at "hook into it" and starting the next with "Knowing your users
and your market sounds a lot more like product management…" gives the friend the shorter
sentence and keeps the logic. It also replaces a vague "That".

### 7. Prepend "Besides, ": modify

The PDF coordinates confirm that the highlighted "I'm" is the first word of "I'm running
too low on time, money, and tokens". The friend has found a real gap, since the paragraph
jumps from fruit to finances.

"Besides" isn't the right bridge. It introduces one more argument for the point just
made, so it makes the status news sound like an excuse, and "To be clear," follows
immediately. "As for SASE itself, " says what the paragraph does: it turns from the post
to the project.

### 8. Response promise and "Thanks for reading!": approve

- **Response line.** The friend's "ASAP, but cannot commit to a timeline" argues with
  itself a little. I suggest "I'll respond to issues and PRs as soon as I can, but I can't
  commit to a timeline."
- **"Thanks for reading!"** Approve exactly as suggested, including "And if" → "If".
- **PR #301 matters here.** [It](https://github.com/sase-org/sase/pull/301) is the only
  open PR from someone else, and it has no comments or reviews after 12 weeks. Anyone who
  checks your promise will see it first.

### 9. Move "I'm still proud…" to section 6: approve, with a linked fix

It fits better there. "Whatever they call us next" directly follows the paragraph about
job titles, and it gives the question in the heading a real answer. It also leads nicely
into "Kent Beck likes to describe himself…".

The cost is that the post no longer ends on an echo of its first line. I think that's
worth it, because the post's one request now gets the last word.

The move puts the line right after "(I'm still an engineer! 🎉)", which says nearly the
same thing. Earlier reviews kept both because a heading and two paragraphs separated them. Keep the
joke but reword it: "(it's got "Engineer" right in the name! 🎉)".

## My own proofread

1. **Drop the 2:22:33 citation in `[^jackson]`.** The episode's chapter list shows
   2:22:33 is just where the chapter "What Kent is excited about" starts. The
   `sase_blog_conclusion_critique` report read the captions and found the credit to
   Jackson around 17:00, with an uncredited repeat near 2:22:46. I couldn't confirm
   either one, because YouTube blocked the captions and the third-party transcript
   wouldn't load. You don't need the second timestamp. The *Still Burning* transcript has
   the credit at 37:14 and the line at 37:20, and the *Pragmatic Engineer* page says Kent
   "sees himself as a 'tree shaker, not a jelly maker.'" E11 says only that much.
2. **Add LinkedIn to the job ask.** Your GitHub profile shows your email only to people
   who are signed in. Signed out, I saw LinkedIn and sase.sh but no email. After comments
   8 and 9 this is the last sentence of the post, so it shouldn't be a dead end.
3. **"Until then" → "In the meantime".** "Until then, the industry seems to have taken a
   liking to…" describes something that has already happened, which "until then" can't
   introduce.

## Edits for the planner

**Target:** `~/bob/sase_blog_contents.md`, sections 6 and 7 only. SHA-256 when reviewed:
`e500e20e41becceaf098551ccddad453b5b04a175f2a7d42c9a12af6be90f444`. The friend's snapshot
matches it except for "Google, ", which you added to the tooling sentence afterwards.
Keep that. If the hash has changed, match on the text and keep any newer edits.

I applied all of these to a scratch copy. Every old string matched exactly once, and
every footnote has one reference and one definition. Nothing in the vault was changed.

| Edit | Source | Old text | New text |
| --- | --- | --- | --- |
| E1 | #1 | `used to need us is` | `used to need _us_ is` |
| E2 | #2 | `silver lining, though: the` | `silver lining: the` |
| E3 | #3 | The whole sentence "The seven people who … tell Claude "no"." | See the final text. Also add the `[^scion]` definition between `[^scale]` and `[^self]` |
| E4 | #4 | The whole `[^self]` definition | See the final text. Leave "June 2026" in the body alone |
| E5 | #5 | `Taken further, that's really what SASE is for: building the next SASE (RSI = Recursive SASE Improvement 😄).` | `Taken further, that becomes RSI (Recursive SASE Improvement 😄).` |
| E6 | #6 | `hook into it: knowing your users, your product, and your market. That sounds` | `hook into it. Knowing your users and your market sounds` |
| E7 | #7 | `I'm running too low on time, money, and tokens to keep working on SASE at` | `As for SASE itself, I'm running too low on time, money, and tokens to keep working on it at` |
| E8 | #8 | `And if this post rang true` | `I'll respond to issues and PRs as soon as I can, but I can't commit to a timeline.`, then a paragraph break, then `Thanks for reading! If this post rang true` |
| E9 | #9 | The paragraph "I'm still proud … call us next." in section 7 | Move it, unchanged, to its own paragraph after "I bet it sticks." Change `(I'm still an engineer! 🎉)` to `(it's got "Engineer" right in the name! 🎉)` |
| E10 | Mine | `Until then, the industry` | `In the meantime, the industry` |
| E11 | Mine | The whole `[^jackson]` definition | See the final text |
| E12 | Mine | `an introduction (my email is on [my GitHub profile](https://github.com/bbugyi200)).` | `an introduction. I'm on [LinkedIn](https://www.linkedin.com/in/bryan-bugyi/), and my email is on [my GitHub profile](https://github.com/bbugyi200).` |

### Choices worth offering in the plan

These are the three places where I overrode the friend's wording. Everything else can be
applied directly. The plan should still name the joke (E9) and the LinkedIn link (E12),
since nobody asked for those.

| Decision | Default | Alternatives |
| --- | --- | --- |
| Anthropic sentence | Split it between body and footnote | Move it all to the footnote, with `[^scion]` after "takes Software Engineers"; or leave it in the body |
| Users and market clause | Move it into the next sentence | Delete it, and change "That sounds" to "That still sounds"; or leave it |
| Opening of the status paragraph | "As for SASE itself, " | "Besides, "; or no opener |

### Final text with every default applied

Section 6, from the second paragraph on (the first is unchanged):

```markdown
By "only", I mean the jobs a Software Engineer was once uniquely needed for — the ones a Product Manager was traditionally never assigned. Writing the code. Reviewing it. Debugging it. Shepherding it into production. Talking to users was never one of those jobs (a good PM was always doing it too). But the work that used to need _us_ is turning into parts of the factory. Code review, for example, is already drifting away from reading diffs line by line and towards checking plans and outputs.[^gill]

There's a silver lining: the job we have left is a big one. The first thing building a factory taught me is how fast it can outgrow you. When agents write the code, even a one-person project runs into monorepo problems in months. Small teams are about to need the kind of tooling that companies like Google, Netflix, and Facebook once built for thousands of engineers,[^scale] and building it still takes Software Engineers. The seven people who built Anthropic's in-house replacement for git all say that Claude writes better code than they do, but their job was still, very often, to tell it "no".[^scion]

So where does this end? I don't think anyone sits down and designs the master factory. I think it gets bootstrapped, the way a compiler eventually compiles itself, with each factory's most important product being a slightly better factory. SASE already does a small version of this: nearly every commit it has received since June 2026 was made by an agent that SASE launched.[^self] Taken further, that becomes RSI (Recursive SASE Improvement 😄).

Follow that chain far enough and you reach the master factory. Once it exists, the only expertise that keeps its value may be the domain knowledge encoded in the plugins that hook into it. Knowing your users and your market sounds a lot more like product management than engineering to me. But we're not there yet. In the meantime, the industry seems to have taken a liking to the title "Product Engineer". That feels honest enough from my perspective, while keeping my ego intact (it's got "Engineer" right in the name! 🎉). I bet it sticks.

I'm still proud to call myself a Software Engineer, and I'll be just as proud of whatever they call us next.
```

Section 6 footnotes. `[^gill]` and `[^scale]` are unchanged:

```markdown
[^scion]: [Redesigning source control at Anthropic](https://www.anthropic.com/research/redesigning-source-control) (2026-10-13). The team built it and migrated to it in five months, and Anthropic credits its engineers with supplying "the invaluable understanding of the high-level inter-system components and the design-level tradeoffs."
[^self]: TODO: Re-derive on publish day, counting commits with a line that starts with `AGENT=` or `SASE_AGENT=`! Last measured 2026-12-13 at sase revision `db1149c40e`: 9,498 of the 9,931 commits since 2026-06-01 (96%) name the SASE agent that made them, including 757 of the 760 since 2026-11-01. That records agent provenance, not the absence of human direction.
```

Section 7, after the unchanged Kent Beck paragraph:

```markdown
As for SASE itself, I'm running too low on time, money, and tokens to keep working on it at the pace I have been. To be clear, I'm not winding it down — it's still how I write software every day — but a week or two after this post goes up, most of my time will shift towards my job search. If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose). I'll respond to issues and PRs as soon as I can, but I can't commit to a timeline.

Thanks for reading! If this post rang true and your company could use help building its software factory, I'd be grateful for an introduction. I'm on [LinkedIn](https://www.linkedin.com/in/bryan-bugyi/), and my email is on [my GitHub profile](https://github.com/bbugyi200).

[^jackson]: Beck credits Jackson at 37:14–37:20 of [_Still Burning_ S1E1 "Nobody Knows"](https://stillburningpodcast.com/episodes/nobody-knows.html) ([publisher transcript](https://share.transistor.fm/s/32f34c78/transcript.txt)). He also describes himself that way on [_The Pragmatic Engineer_](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software).
```

## What to leave alone

- **The zettel links, headings, and sections 0–5.** Leave the friend's note and the
  zettel files alone too.
- **"The master factory".** It's still undefined at first use, but the open task
  `^define-master-factory` already covers that in the introduction. Don't define it twice.
- **The bold thesis and the certainty of "Follow that chain…".** An earlier critique
  wanted the second one hedged. It's your argument to make, and the friend didn't
  object.
- **"A week or two after this post goes up".** It will go stale, but the timing is yours,
  and you've kept it through several reviews. Check it on publish day.
- **The Gill quotes.** Both match the transcript at 18:44 and 25:15. He names Netflix and
  Facebook, not Google, but the body doesn't attribute Google to him, and Anthropic's post
  points to Google's monorepo tooling as notable prior art.
- **"Towards" and the punctuation outside quotes.** The body uses both consistently.

## Publish-day checks

1. Reply to PR #301.
2. Re-derive `[^self]` with both markers, and delete its `TODO:` clause.
3. Confirm "a week or two" is still true.

## Sources

- The draft, the friend's note (`~/bob/ref/notes/sase_blog_contents_261213.md`), its
  annotated PDF, and the December 12 annotations.
- sase git history at `db1149c40e`. Method: `git log --since=<date>T00:00:00-04:00
  --format=%B%x00`, split on NUL, count messages matching `^(SASE_)?AGENT=\S`. The same
  method with only `SASE_AGENT=` reproduces the old footnote exactly (7,980 of 8,331 at
  `bb33511081`). The May 1 row uses author dates.
- [Redesigning source control at Anthropic](https://www.anthropic.com/research/redesigning-source-control),
  the [*Still Burning* transcript](https://share.transistor.fm/s/32f34c78/transcript.txt),
  the [Kent Beck episode page](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software),
  and the local transcript of the
  [Harjot Gill episode](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews).
- <https://github.com/bbugyi200>, read signed out and through the signed-in API.
- Earlier reports in `202612/`: `sase_blog_software_engineers_critique`,
  `sase_blog_conclusion_critique`, and `sase_blog_conclusion_proofread_round2`. I did not
  open any report from this swarm.
