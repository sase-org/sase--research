# SASE blog Conclusion: critique and ranked changes

> **Research query:** Review and critique the conclusion section in the
> `sase_blog_contents.md` file in my Obsidian vault. End the analysis with a ranked list
> of recommended changes (if any).

## Bottom line

**The Conclusion is nearly done. Make five small edits, then leave it alone until the
rest of the post exists.**

- **Two edits fix real problems.** The job ask sends readers to an email address that
  logged-out visitors can't see, and the Jackson footnote cites a moment where Kent Beck
  doesn't credit Jackson.
- **Two edits are wording.** The job-search sentence will go stale and assumes news the
  reader hasn't heard. The tree metaphor uses SASE as both the tree and the jelly.
- **One edit has to wait.** The Conclusion never names a single idea from the post, and
  it can't until those sections are written.
- **Keep the last line.** It answers the post's first sentence and agrees with the
  paragraph about job titles.

## Scope

This reviews `## 7. Conclusion` as of 2026-12-12 12:10 (vault commit `b755e3169`): three
paragraphs, about 190 words, and one footnote. The factory argument was part of the
Conclusion until that morning, when it became
`## 6. What's left for Software Engineers?`. I cover section 6 only where it affects
section 7.

I read the live text, your 2026-12-12 annotations, the notes behind this section, and
the earlier conclusion reports. The 2026-12-13 snapshot has no annotations yet. I
checked the links, the GitHub profile, and both Kent Beck recordings directly. I didn't
change anything in the vault.

## What works

- **The close answers the opening.** The post starts "I've always been proud to call
  myself a Software Engineer" and ends "I'm still proud to call myself a Software
  Engineer". Readers will notice without being told.
- **The split helped.** Section 6 makes the argument, so section 7 can be short and
  personal. It doesn't repeat the thesis, and it shouldn't.
- **The first paragraph ends in the right place.** Cutting "I hope you found a few worth
  making jelly out of" left "the interesting things that fell out of the tree" as the
  last image. That's stronger.
- **The ask is specific.** "Your company could use help building its software factory"
  ties the request to the post's argument, and "if this post rang true" keeps it polite.

## What doesn't work yet

### The job ask points at an email most readers may not see

The ask ends "(my email is on my GitHub profile)". I loaded that profile logged out. It
shows your bio, location, sase.sh, and LinkedIn, but no email, because GitHub only shows
a profile email to people who are signed in. Someone who follows the link from a phone or
a recruiter's laptop will find nothing.

The last proofread listed this as a pre-publish item, and it's still open. It matters
most because this is the only request in the post that could change something for you.
Adding the LinkedIn link fixes it without taking the email route away.

### The Jackson footnote cites the wrong moment

The footnote says Beck credits Jackson "around 2:22:33" of *The Pragmatic Engineer*. The
episode's captions show otherwise:

| Time | What Beck says | Credits Jackson? |
| --- | --- | --- |
| 17:00–17:06 | "as the Reverend Jesse Jackson said uh I'm a tree shaker not a jelly maker" | Yes |
| 2:22:46–2:22:50 | "I'm a tree shaker, not the jelly maker" | No |

2:22:33 is the start of a chapter in the show notes, which is probably how it got in. The
last proofread flagged this timestamp as unverified. The other citation is right: the
*Still Burning* transcript has the credit at 37:14 and the line at 37:20.

The same wrong timestamp is in the 2026-12-11 credit note on the
`tree_shaker_not_a_jelly_maker` record and in the `tree_shaker_quote_attribution`
report.

### The job-search sentence will go stale, and it skips a step

> To be clear, I'm not winding it down — it's still how I write software every day — but
> a week or two after this post goes up, most of my time will shift towards my job
> search.

- **It expires.** "A week or two after this post goes up" is only true for a week or two.
  Anyone who finds the post in March has to work out what it means now.
- **It assumes news.** Nothing earlier in the draft says you're looking for work, so "my
  job search" refers to something the reader hasn't been told. "Finding my next job"
  tells them.

Timing is your call, and the last proofread left it alone for that reason. I'd change it
anyway, because the shorter version is still true on launch day and later.

### SASE is both the tree and the jelly

"I've spent the last year shaking this tree, and SASE still isn't jelly" makes SASE the
finished product that didn't happen. "The interesting things that fell out of the tree"
makes SASE the tree. "This tree" also has nothing to point back to. Most readers will get
the gist, but the metaphor is cleaner if SASE is only the tree, the ideas are the fruit,
and nobody has made jelly yet.

### "The interesting things" are never named

This is the weakest spot in the content. A reader will have just finished several
thousand words about specific ideas, and the Conclusion calls them "the interesting
things". Naming two or three would remind readers what they got and give them something
to quote.

You can't do it yet. Sections 1–5 and all eight subsections of section 3 are still a bare
`TODO`. Pick the names after you've written them, based on which ones came out best.

### "Still" is used up before the last line

The last line depends on "still", and it's the third one in the section, after "SASE
still isn't jelly" and "it's still how I write software". Near its end, section 6 also
says "(I'm still an engineer! 🎉)", which is close to the same sentence told as a joke.
Edits 3 and 4 below remove the first two. I'd keep the section 6 joke: it's funny, and a
heading separates it from the last line's paragraph. If the last line feels repetitive
when you read the post aloud, cut the joke first.

## What I'd leave alone

- **The last line.** Section 6 bets on "Product Engineer", and "whatever they call us
  next" accepts that bet. You've already turned down closers that mention the factory or
  being "one of the last", and I didn't find anything better.
- **The ask inside the second paragraph.** A separate paragraph would be easier to spot,
  but you wanted it less prominent. The end of the paragraph, right before the last line,
  is a good spot.
- **"Time, money, and tokens."** It's honest, and ending on tokens keeps it light.
- **The invitation to borrow ideas.** You've cut two versions of it. Naming the ideas
  does the same job without asking.
- **No introduction for Kent Beck.** Most of this audience knows him, and the footnote
  helps the rest.

## The section with edits 1–4 applied

```markdown
Kent Beck likes to describe himself with a line he borrowed from the late Reverend Jesse Jackson: "I'm a tree shaker, not a jelly maker."[^jackson] Some people knock the fruit loose; others turn it into something that keeps. I've spent the last year shaking the SASE tree, and I don't have any jelly to show for it. But this post was never about SASE being ready. It was about the interesting things that fell out of the tree.

I'm running too low on time, money, and tokens to keep working on SASE at the pace I have been. To be clear, I'm not winding it down — it's how I write software every day — but most of my time is about to shift to finding my next job. If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose). And if this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (I'm on [LinkedIn](https://www.linkedin.com/in/bryan-bugyi/), and my email is on [my GitHub profile](https://github.com/bbugyi200)).

I'm still proud to call myself a Software Engineer, and I'll be just as proud of whatever they call us next.

[^jackson]: Beck credits Jackson at 37:14–37:20 of [_Still Burning_ S1E1 "Nobody Knows"](https://stillburningpodcast.com/episodes/nobody-knows.html) ([publisher transcript](https://share.transistor.fm/s/32f34c78/transcript.txt)) and around 17:00 of [_The Pragmatic Engineer_](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software).
```

## Ranked changes

| # | Change | Why | When |
| --- | --- | --- | --- |
| 1 | Add LinkedIn to the job ask: "(I'm on [LinkedIn](https://www.linkedin.com/in/bryan-bugyi/), and my email is on my GitHub profile)" | Logged-out readers can't see the email, so the post's main request can dead-end | Now |
| 2 | In the Jackson footnote, change "around 2:22:33" to "around 17:00", and "when he repeats the line: at" to "at" | Beck doesn't credit Jackson at 2:22:33, so the citation is wrong | Now |
| 3 | Change "a week or two after this post goes up, most of my time will shift towards my job search" to "most of my time is about to shift to finding my next job", and drop "still" from "it's still how I write software" | It won't go stale, and it tells readers you're looking instead of assuming they know | Now |
| 4 | Change "shaking this tree, and SASE still isn't jelly" to "shaking the SASE tree, and I don't have any jelly to show for it" | SASE stops being both the tree and the jelly, and "still" is saved for the last line | Now; optional |
| 5 | Name two or three ideas, for example "It was about gates, single-turn agents, research swarms, and whatever else fell out of the tree." | "The interesting things" is the vaguest phrase in the section | After sections 1–5 are written |

Changes 1 and 2 are the only ones I'd call necessary.

**After that, stop editing this section.** It has now been through several rounds of
review while sections 1–5 are still empty. The next useful look is when you read the
whole draft aloud, because that's when you'll know which ideas to name and whether the
last line lands.

## Sources

- `~/bob/sase_blog_contents.md`, SHA-256 `45b173dc…`, read 2026-12-13.
- `~/bob/ref/notes/sase_blog_contents_261212.md` (annotations) and the
  `tree_shaker_not_a_jelly_maker`, `out_of_tokens`, and `swes_only_build_factories_now`
  records.
- Earlier reports: `sase_blog_conclusion_proofread_round2`,
  `sase_blog_conclusion_annotation_merge`, `out_of_tokens_issue_intake_and_job_ask`,
  `tree_shaker_quote_attribution`, and `sase_blog_next_steps`, all in `202612/`.
- *The Pragmatic Engineer* with Kent Beck: auto-generated YouTube captions for
  <https://www.youtube.com/watch?v=ddHQQtjIOpw>, and the chapter list on the newsletter
  page. The captions are machine-made, so listen at 17:00 once before publishing.
- *Still Burning* S1E1: publisher transcript at
  <https://share.transistor.fm/s/32f34c78/transcript.txt>.
- <https://github.com/bbugyi200>, fetched without signing in on 2026-12-13.
