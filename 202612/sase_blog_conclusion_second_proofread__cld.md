# Second proofread of the SASE blog Conclusion: 19 edits, 5 for you to decide

> **Research query:** A friend just proofread the "Conclusion" section of the SASE blog
> post and left notes in `~/bob/ref/notes/sase_blog_contents_261212.md`. Do a second
> proofread and produce a list of edits to make. A planner agent will apply them to
> `~/bob/sase_blog_contents.md`, using plan decisions so that Bryan controls the
> riskiest ones.

## Bottom line

1. **Make 19 edits.** They are [listed below](#the-edits), and the
   [finished text](#the-finished-text) is ready to paste. The prose drops from about 650
   words to about 605.
2. **The notes are right almost everywhere.** There are 15. I'd apply 6 as written, 4
   with a small repair to the words around them, and 3 as rewrites, because the note asked
   for better wording. I disagree with 2:
   - **The job ask shouldn't become a footnote.** It is the one thing this section needs
     from readers, and few of them open footnotes. Fold it into the paragraph that
     mentions the job search.
   - **"Final Thoughts" is the wrong name for the new section.** The split itself is
     good, but "Final Thoughts" followed by "Conclusion" reads as the same heading twice.
     I'd use "What's left for Software Engineers?"
3. **New last line:** "I'm still proud to call myself a Software Engineer, and I'll be
   just as proud of whatever they call us next."
4. **I found six things the notes didn't mention.** The main ones:
   - Jesse Jackson died in February 2026, so he should be "the late Reverend Jesse
     Jackson". Kent Beck says it that way in the episode you cite.
   - The code review footnote quotes Harjot Gill without saying that he runs a company
     that sells AI code review.
5. **Five edits should be plan decisions:** the last line, the job ask, the bold thesis,
   the jelly metaphor, and the new section's name. The
   [decision block](#plan-decisions) passes `sase plan validate`. Five is the most a plan
   allows.

## Edits that undo your own recent choices

The notes reverse four things you wrote or asked for in the last two days. I agree with
all four, but you should know before you approve them.

| Text being changed | Where it came from |
| --- | --- |
| "even if I'm one of the last" | You suggested it in your 2026-12-11 notes on the previous draft. |
| "In my search for control and meaning" | You added it on 2026-12-12 at about 08:26. |
| "it outgrows you" | You changed it to "can outgrow" at 08:28, then changed it back a minute later. |
| "my attempt at making some jelly" | You asked for "making some" in your 2026-12-11 notes. |

## The edits

"Note" is the friend's note, counted in the order they appear. "New" means I found it.
**D** marks a plan decision. The planner should apply everything else without asking.

### New section: "What's left for Software Engineers?"

| # | Source | Edit | Why |
| --- | --- | --- | --- |
| 1 **D** | Note 1 | Split the section before "Kent Beck likes to…", where the red box in the screenshot starts. Rename section 6 and add `## 7. Conclusion`. | The first five paragraphs make an argument, and the rest is a goodbye. The other headings say what their section covers, so this one should too. |
| 2 | Note 2 | Open with "After about a year of building SASE, I've come to a somewhat depressing conclusion." | Deleting only "In my search…" leaves "What I got after about a year", and nothing says what you were trying to get. "Come to a somewhat depressing conclusion" is the wording in your own zettel. |
| 3 **D** | Note 3 | "is the ONLY job" → "may be the ONLY job" | The section goes on to say that work "is turning into" factory parts, that review is "already drifting", and that "we're not there yet". An absolute "is" contradicts all three. |
| 4 | Note 4 | "Let me clarify. I'm only talking about the jobs…" | Deleting the phrase alone leaves "Let me clarify. I mean the jobs…", which reads as a definition of the job that's left. "Only talking about" keeps the limit you meant. |
| 5 | Note 5 | Delete ", and knowing your market still matters as much as it ever did" | Edit 12 makes the same point better. |
| 6 | Note 6 | `_us_` → `us` | The bold, capitalized thesis is one paragraph earlier. A third kind of emphasis weakens it. |
| 7 | Notes 7, 8 | "There's a silver lining, though: the one job we have left is a big one. The first thing building a factory taught me is how fast it can outgrow you." | "There's a silver lining" can't sit directly before "it can outgrow you", because being outgrown isn't the good news. The added clause says what the good news is. Leave the paragraph where it is: "So where does this end?" needs to follow it. |
| 8 | New | "The team of seven that … admits that" → "The seven people who … admit that" | The sentence switched from a singular "team … admits" to "they" and "their". |
| 9 | New | "…compiles itself: each factory's most important product is a slightly better factory." | Replaces the clumsy "with each … being". |
| 10 | Note 9 | Delete "SASE already works this way…" and its `[^self]` footnote. | The note is right: each factory is supposed to build the next one, and SASE hasn't done that. See [the fallback](#if-you-want-to-keep-the-commit-stat) if you want to keep the number. |
| 11 | Note 10 | "If I'm honest about what SASE is for, it's this: SASE's purpose is…" → "By that logic, SASE's purpose is…" | It's shorter, follows directly from the sentence before it, and sets up the RSI joke. It also removes one of two uses of "honest". |
| 12 | Note 11 | "…may be domain knowledge (your users, your product, your market), delivered through plugins that hook into the factory." | Takes the note's wording but keeps your three examples. Applying notes 5 and 11 exactly as written would remove every mention of users and markets, and "That sounds a lot more like product management" would have nothing to point to. "Delivered" replaces "implemented", which sounds like engineering. |

### "Conclusion"

| # | Source | Edit | Why |
| --- | --- | --- | --- |
| 13 | New | "the Reverend Jesse Jackson" → "the late Reverend Jesse Jackson" | [He died on 2026-02-17](https://www.deseret.com/politics/2026/02/17/jesse-jackson-civil-rights-leader-dies/). Beck says "the late Reverend Jesse Jackson" at [37:14](https://share.transistor.fm/s/32f34c78/transcript.txt). |
| 14 **D** | Notes 12, 13 | "…shaking this tree, and SASE still isn't jelly. But this post was never about SASE being ready. It was about the interesting things that fell out of the tree. I hope you found a few worth making jelly out of." | The metaphor now works: building SASE was the shaking, the ideas are the fruit, and any jelly is up to the reader. It also keeps the invitation to borrow the ideas, so the two sentences in note 13 can go. |
| 15 **D** | Note 14 | Join the job ask to the end of the "running too low" paragraph, starting with "And if this post rang true…" | It drops the standalone paragraph that bothered the note's author, keeps the ask visible, and leaves the last line on its own. Your zettel claim already joins these two sentences. |
| 16 **D** | Note 15 | "I'm still proud to call myself a Software Engineer, and I'll be just as proud of whatever they call us next." | See [the last line](#the-last-line). |

### Footnotes

| # | Source | Edit | Why |
| --- | --- | --- | --- |
| 17 | New | `[^gill]`: identify him as "CEO of CodeRabbit (which sells AI code review)", and add Anthropic's source control team as a second source. | Readers should know he profits from the claim. Anthropic's team says it reviews "the intent of the change as opposed to reading every line of code", which is your point almost word for word. |
| 18 | New | `[^scale]`: link "source control team" to the Anthropic post. | The footnote quotes them without a link. |
| 19 | New | `[^jackson]`: "whenever he repeats the line" → "when he repeats the line" | Two examples don't prove "whenever". |

## The last line

The note has two complaints: the line is too bleak, and it contradicts the part that says
our title may change. "One of the last" says the job is dying. The "Product Engineer"
paragraph says it's getting a new name. The last line has to agree with that paragraph.

The post opens with "I've always been proud to call myself a Software Engineer" and admits
that SASE may have been an attempt to hold on to that identity. My pick repeats the pride
and then lets go of the title. The last word is also "next", so the post ends looking
forward.

| Choice | Line | Trade-off |
| --- | --- | --- |
| `next_title` (my pick) | I'm still proud to call myself a Software Engineer, and I'll be just as proud of whatever they call us next. | Answers the first line of the post. Doesn't mention the factory. |
| `builder` | I'm still proud to call myself a Software Engineer. Whatever they call us next, I want to be one of the people building the factory. | Connects the pride, the thesis, and the job ask. But you rejected an earlier last line that ended on building the factory, and this sounds a little like a cover letter. |
| `mirror` | I'm still proud to call myself a Software Engineer. I'm just practicing "Product Engineer" in the mirror, in case it sticks. | Funny, and it calls back to "I bet it sticks". But it ends the post on a joke, right after a sincere request. |
| `keep` | I'm still proud to call myself a Software Engineer, even if I'm one of the last. | The current line, with both problems. |

## The finished text

This is section 6 to the end of the file with every default applied. Footnotes and zettel
links move with the paragraphs they belong to.

````markdown
## 6. What's left for Software Engineers?

After about a year of building SASE, I've come to a somewhat depressing conclusion. It is not enough to say that understanding how to build software factories is crucial for modern Software Engineers. I think it's more than that: **Building the software factory may be the ONLY job we have left.**

Let me clarify. I'm only talking about the jobs a Software Engineer was once uniquely needed for — the jobs a Product Manager was traditionally never assigned. Writing the code. Reviewing it. Debugging it. Shepherding it into production. Talking to users was never one of those jobs (a good PM was always doing it too). But the work that used to need us is turning into parts of the factory. Code review, for example, is already drifting away from reading diffs line by line and towards checking plans and outputs.[^gill]

There's a silver lining, though: the one job we have left is a big one. The first thing building a factory taught me is how fast it can outgrow you. When agents write the code, even a one-person project runs into monorepo problems in months. Small teams are about to need the kind of tooling that companies like Netflix and Facebook once built for thousands of engineers,[^scale] and building it still takes Software Engineers. The seven people who [built Anthropic's in-house replacement for git](https://www.anthropic.com/research/redesigning-source-control) in five months admit that Claude writes better code than they do, but it was still their job to understand the whole system and, very often, to tell Claude "no".

So where does this end? I don't think anyone sits down and designs the master factory. I think it gets bootstrapped, the way a compiler eventually compiles itself: each factory's most important product is a slightly better factory. By that logic, SASE's purpose is to build the next SASE (RSI = Recursive SASE Improvement 😄).

Follow that chain far enough and you reach the master factory. Once it exists, the only expertise that keeps its value may be domain knowledge (your users, your product, your market), delivered through plugins that hook into the factory. That sounds a lot more like product management than engineering to me. But we're not there yet. Until then, the industry seems to have taken a liking to the title "Product Engineer". That seems honest enough from my perspective, while keeping my ego intact (I'm still an engineer! 🎉). I bet it sticks.

[^gill]: Harjot Gill, CEO of CodeRabbit (which sells AI code review), on The Pragmatic Engineer: [Software factories and code reviews](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews) (2026-11-18). His short version (around 25:15): "human code review is dead, but the human review is not dead." Anthropic's [source control team](https://www.anthropic.com/research/redesigning-source-control) says its members "still review every change request for the system, but they now examine the intent of the change as opposed to reading every line of code."
[^scale]: Harjot Gill again, around 18:44 in the same episode: the tooling Netflix and Facebook needed to ship at scale "is something that small teams are going to need now with AI." Anthropic's [source control team](https://www.anthropic.com/research/redesigning-source-control) agrees: "we anticipate that this class of problems will become more commonplace over the next six to 12 months."

→ [[sase_blog_zettel/swes_only_build_factories_now|SWEs Only Build Factories Now]]
  → [[sase_blog_zettel/monorepo_tools_are_trending|Monorepo Tools are Trending]]
  → [[sase_blog_zettel/recursive_sase_improvement|Recursive SASE Improvement]]

## 7. Conclusion

Kent Beck likes to describe himself with a line he borrowed from the late Reverend Jesse Jackson: "I'm a tree shaker, not a jelly maker."[^jackson] Some people knock the fruit loose; others turn it into something that keeps. I've spent the last year shaking this tree, and SASE still isn't jelly. But this post was never about SASE being ready. It was about the interesting things that fell out of the tree. I hope you found a few worth making jelly out of.

I'm running too low on time, money, and tokens to keep working on SASE at the pace I have been. To be clear, I'm not winding it down — it's still how I write software every day — but a week or two after this post goes up, most of my time will shift towards my job search. If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose). And if this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on [my GitHub profile](https://github.com/bbugyi200)).

I'm still proud to call myself a Software Engineer, and I'll be just as proud of whatever they call us next.

[^jackson]: Beck credits Jackson when he repeats the line: at 37:14–37:20 of [_Still Burning_ S1E1 "Nobody Knows"](https://stillburningpodcast.com/episodes/nobody-knows.html) ([publisher transcript](https://share.transistor.fm/s/32f34c78/transcript.txt)) and around 2:22:33 of [The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software).

→ [[sase_blog_zettel/tree_shaker_not_a_jelly_maker|Tree Shaker Not a Jelly Maker]]

→ [[sase_blog_zettel/out_of_tokens|Out of Tokens]]
````

## Plan decisions

Paste this into the plan's frontmatter. The plan body also needs to mention each decision
id, or validation warns about it.

```yaml
decisions:
  last_line:
    ask: What should the post's last line be?
    choices:
      next_title: "\"...and I'll be just as proud of whatever they call us next.\""
      builder: "\"...Whatever they call us next, I want to be one of the people building the factory.\""
      mirror: "\"...I'm just practicing 'Product Engineer' in the mirror, in case it sticks.\""
      keep: "\"...even if I'm one of the last.\" Bleak, and it fights the Product Engineer paragraph"
    default: next_title
    why: it mirrors the post's first line, accepts the title change, and looks forward
  job_ask:
    ask: Where should the job ask go?
    choices:
      inline: End of the status paragraph; readers see it, and the last line stands alone
      footnote: Footnote on "job search", as annotated; cleaner, but most readers will miss it
      standalone: Its own paragraph, as it is now
    default: inline
    why: the ask is the one thing this section needs from readers
  thesis:
    ask: How strongly should the bold thesis be worded?
    choices:
      may_be: "\"may be the ONLY job we have left\"; fits the later \"we're not there yet\""
      is: "\"is the ONLY job we have left\"; punchier, but the paragraphs after it soften it"
    default: may_be
    why: the section's own evidence is about work that is still moving into the factory
  jelly:
    ask: What should the jelly stand for?
    choices:
      reader: What readers make from the ideas; also replaces the invitation being deleted
      post: This post, "the closest I've come to making some, so I hope it tasted good"
    default: reader
    why: neither SASE nor the post has to pretend to be finished
  section_name:
    ask: What should the new section before the Conclusion be called?
    choices:
      question: "\"What's left for Software Engineers?\"; says what the section answers"
      final_thoughts: "\"Final Thoughts\", as annotated; means nearly the same as \"Conclusion\""
      no_split: Keep one Conclusion section and skip the split
    default: question
    why: the other headings say what their section covers
```

### Text for the other choices

- **`last_line`:** use the full lines in [the table above](#the-last-line).
- **`job_ask` = `footnote`:** end the sentence with "towards my job search.[^job]", end
  the paragraph at "open an issue", and add this after `[^jackson]`:

  ```markdown
  [^job]: If this post rang true and your company could use help building its software factory, I'd be grateful for an introduction. My email is on [my GitHub profile](https://github.com/bbugyi200).
  ```

- **`job_ask` = `standalone`:** leave the paragraph as it is in the current draft.
- **`thesis` = `is`:** leave the bold sentence unchanged. Nothing else depends on it.
- **`jelly` = `post`:** replace everything after "something that keeps." with:

  ```markdown
  I've spent the last year shaking this tree, and SASE still isn't jelly. This post is the closest I've come to making some, so I hope it tasted good. It was never about SASE being ready. It was about the interesting things that fell out of the tree.
  ```

- **`section_name` = `final_thoughts`:** use `## 6. Final Thoughts`. Everything else stays
  the same.
- **`section_name` = `no_split`:** keep `## 6. Conclusion`, don't add section 7, and leave
  the footnotes and zettel links in their current order at the end.

### If you want to keep the commit stat

I left this out of the decisions because of the five-decision limit, and because the note
and I agree on it. If you disagree, put this where the deleted sentence was:

```markdown
SASE is an early version of this: it has never rebuilt itself from scratch, but nearly every commit it has received since last summer was made by an agent that SASE launched.[^self]
```

Keep the `[^self]` footnote with it. I recounted today at sase revision `eacf94d417`:
7,989 of the 8,341 commits since 2026-06-27 (96%) carry a `SASE_AGENT=` marker, including
734 of the 737 since 2026-11-01. The number is worth using somewhere. Section 1, where it
would simply describe how SASE gets built, is a better home.

## Notes for the planner

- **File checked:** `~/bob/sase_blog_contents.md`, SHA-256
  `ae6b5530d1fd481b02c4c2734d68b671dcd1840bae85218eeccf5086f378826d`. It's identical to
  the version the friend marked up. If the hash has changed, find the text by its wording,
  not by line number, and keep any newer edits. Bryan edits this file from other machines.
- **Tested on a scratch copy:** every original phrase appears exactly once, sections 0–5
  don't change, each remaining footnote has one reference and one definition, and
  `bob prose outline` numbers the sections 6 and 7.
- **Edit the file directly.** It's a prose note, not an album record. Don't touch the
  zettel records or the friend's notes.
- **Leave the rest alone.** The other sentences are fine, including the "Product Engineer"
  ending, which is mostly your original wording.

## Before you publish

- **Keep the post's first sentence** when you rewrite the intro. The last line answers it.
- **Define "master factory" in the intro** (`^define-master-factory`), and mention plugins
  there. The new section uses both without explaining them.
- **Check how people will find your email.** This morning's report on this section found
  that your GitHub profile only shows it to people who are logged in. I didn't recheck.
  That matters more now that the ask is a single sentence.
- **Outside this section:** "Why SASE is still NOT ready?" needs either "Why is SASE" or
  no question mark.

## What I checked

| Claim | Result |
| --- | --- |
| Gill's two quotes and times (18:44, 25:15) | Both match the saved transcript. I didn't listen to the audio. |
| Anthropic: seven people, five months, Claude writes better code, telling Claude "no", "six to 12 months" | All match the [live post](https://www.anthropic.com/research/redesigning-source-control). |
| Beck's quote at 37:14–37:20 | Matches the [publisher's transcript](https://share.transistor.fm/s/32f34c78/transcript.txt). I didn't check the second one, at 2:22:33. |
| Source links in the footnotes and body | All five load. I didn't recheck the issue form or the GitHub profile. |
| The industry likes the title "Product Engineer" | I found commentary but no solid numbers. "Seems to have" is the right strength, so leave it. |

Other sources: the friend's notes and screenshot
(`~/tmp/screenshots/20261212_105059.png`), the vault's Git history for the draft, your
2026-12-11 notes on the previous draft, the five zettel records behind this section, and
the earlier report
`research:202612/sase_blog_conclusion_annotation_merge/sase_blog_conclusion_annotation_merge.md`.
