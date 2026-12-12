# SASE conclusion: independent second proofread

Researcher: **cdx** · 2026-12-12

The strongest revision would keep the personal voice and the software-factory argument, but distinguish experience, prediction, and aspiration. Shorten the explanation of “only”; retain the concrete example of using SASE to develop SASE with narrower wording; make the master-factory future conditional; repair the fruit metaphor; and replace the last line with an ending about continuing to build. Use five plan decisions for the changes that alter the argument, structure, personal presentation, or ending.

This is research for the planner, not an applied edit or a submitted implementation plan. I have not modified the blog or consulted any other report, chat, or findings from this swarm.

## Scope and evidence

- **Working draft:** [sase_blog_contents.md](/home/bryan/bob/sase_blog_contents.md:155), especially lines 155–178. The conclusion is about 650 words, excluding footnotes. The opening at line 10 supplies the identity/pride callback. Most intervening sections remain outlines, so this review cannot assess repetition against a finished article body.
- **Friend’s annotations:** [sase_blog_contents_261212.md](/home/bryan/bob/ref/notes/sase_blog_contents_261212.md), read using `bob ref show … -c -f markdown`. All 15 comments are addressed below. Snapshot reported by Bob: `2026-12-12T16:05:39Z`.
- **Screenshot:** [20261212_105059.png](/home/bryan/tmp/screenshots/20261212_105059.png), inspected visually. The proposed Conclusion starts at the Kent Beck/tree-shaker paragraph and includes the maintenance note, employment appeal, and last line. It does **not** start at “So where does this end?”
- **Draft fingerprint:** SHA-256 `ae6b5530d1fd481b02c4c2734d68b671dcd1840bae85218eeccf5086f378826d`. Line numbers are locators for this snapshot; implementations should match text and reread surrounding paragraphs.
- I reviewed the SASE decisions roster. None of its architecture decisions dictates an editorial position here. The planner’s `decisions:` choices are review controls, not new architectural decision records.

External checks were deliberately limited to sources already cited in the draft:

1. [Anthropic’s Scion article](https://www.anthropic.com/research/redesigning-source-control) supports the seven-person team, five-month build/migration, the engineers’ assessment of Claude’s coding ability, and their continuing responsibility for system-level choices. It also says the workload is unusual and its solution is unsuitable for general Git use. This supports the example, not a universal forecast about every small team.
2. [The Harjot Gill episode page](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews) supports the discussion of reviewing plans/results and explicitly characterizes CodeRabbit as atypical. Its exposed page did not establish the draft’s exact quotations at 18:44 and 25:15; I did not independently listen to those timestamps.
3. [The Still Burning episode’s HTML transcript](https://stillburningpodcast.com/episodes/nobody-knows.html) confirms that Beck uses the tree-shaker line and credits Jesse Jackson. The separate `.txt` endpoint failed in the web tool; the HTML transcript supplied the relevant evidence. I did not independently verify the precise 37:14–37:20 timing or the second podcast’s 2:22:33 timing.
4. The numerical `[^self]` footnote is a **measurement already recorded in the draft**, not a measurement I independently reran. Preserve its publish-day remeasurement TODO and its caveat about human direction. Do not represent this report as validating those counts.

## Response to every annotation

| # | Friend’s proposed change | My recommendation |
|---|---|---|
| 1 | Split out “Final Thoughts” before “Conclusion” | **Agree, decision D2.** Make the factory/occupation argument section 6, and the personal close section 7, with the boundary shown in the screenshot. |
| 2 | Remove “In my search for control and meaning,” | **Agree.** The opening of the article already supplies this motivation. Start with the year spent building SASE. See E1. |
| 3 | Change “is the” to “may be the” in the thesis | **Agree as default, decision D1.** This changes the thesis, not just its grammar. Apply the same treatment to the later master-factory forecast. |
| 4 | Remove “what I mean by ‘only’” | **Remove the throat-clearing, keep the definition.** Without the scope limitation, the next paragraph appears to deny ongoing product work. See E2. |
| 5 | Remove the market-knowledge clause | **Agree.** Its idea returns in the plugin paragraph. Retain the short observation that engineers and PMs both talk to users. |
| 6 | Deemphasize “us” | **Agree.** Remove the italics. The argument does not need an additional us-versus-them cue. |
| 7 | Add “but there’s a silver lining”; possibly move the paragraph | **Keep its position; use “But that still leaves plenty to build.”** This makes the turn concrete. “Silver lining” tells readers how to feel without naming the useful work. |
| 8 | Change “it outgrows you” to “it can outgrow you” | **Agree.** This is a possibility illustrated by the author’s experience, not a necessary outcome. See E3. |
| 9 | Remove “SASE already works this way…” because no v2 was built from scratch | **Keep the example, narrow its claim.** Incremental self-hosted development need not be a clean-sheet v2. The real problem is presenting it as evidence of an autonomous improvement loop. See E4. |
| 10 | Improve “If I’m honest about what SASE is for…” | **Agree.** It repeats “SASE” and suggests the preceding account was less candid. State the aspiration directly. See E4. |
| 11 | Replace the plugin wording with “domain knowledge…” | **Partly agree.** Name domain knowledge but retain concrete examples and distinguish knowledge from how it is expressed in plugins. See E5. |
| 12 | Rethink the jelly passage | **Agree, decision D3.** Keep fruit as discoveries and SASE as the experiment; stop making the post into jelly and asking whether it tasted good. |
| 13 | Remove “Take whichever… You don’t need SASE…” | **Cut the first sentence; retain or compress the second idea.** It gives a reason to care about the article despite the tool’s unfinished state. See E6. |
| 14 | Move the employment request into a footnote | **Keep it in the body by default, decision D4.** Introductions appear to be a real purpose of publishing. A footnote is a legitimate alternative when the author values a quieter close more highly. |
| 15 | Replace the bleak last line | **Agree, decision D5.** “One of the last” is an unsupported extinction forecast and cuts against the title-change passage. Offer exact endings rather than instructing an agent to “make it killer.” |

## Concrete edit units for the planner

### E1 — Shorten the opening; make the thesis an explicit choice

At line 157, replace the text before the bold sentence with:

> After about a year of building SASE, I've reached a somewhat depressing conclusion. Understanding how to build software factories may be more than a crucial skill for Software Engineers:

Under D1’s recommended `qualified` branch, use:

> **Building the software factory may be the only job we have left.**

Under `forceful`, use this opening instead, so the certainty is consistent:

> After about a year of building SASE, I've reached a somewhat depressing conclusion. My prediction is that understanding how to build software factories is more than a crucial skill for Software Engineers:
>
> **Building the software factory is the ONLY job we have left.**

The recommended version preserves the provocative proposition. It does not silently replace it with the much weaker claim that factory-building is simply useful. Calling it a prediction in the forceful branch also makes the author’s stance explicit.

### E2 — Define the scope without a preamble

At line 159, replace everything from “Let me clarify” through the market-knowledge sentence with:

> By “only,” I mean the work traditionally assigned to Software Engineers rather than Product Managers: writing code, reviewing it, debugging it, and shepherding it into production. Talking to users was never exclusive to engineers; good PMs have always done it too.

Then change `_us_` to `us` and retain the following code-review example and its footnote.

This also fixes a fresh problem: “was once uniquely needed” and “traditionally never assigned” invite arguments about job descriptions. The intended distinction is responsibility for implementation, not an absolute historical division of labor. The original fragments (“Writing the code. Reviewing it…”) are valid rhetorical choices, not grammatical mistakes; retaining that rhythm is an acceptable lighter edit.

### E3 — Make the evidence paragraph connect and stay within its scope

Keep line 161 immediately after E2. Replace its first two sentences with:

> But that still leaves plenty to build. Building SASE taught me how quickly a factory can outgrow its builder. Even a one-person project can run into monorepo problems within months when agents write the code.

Change “Small teams are about to need” to “Small teams using agents heavily may soon need”. Replace “admits that” with “says that”, and “it was still their job” with “their job still included”. Retain the link, team size, time period, and human-judgment example. The neutral verb reports a judgment without adding an attitude of reluctant confession.

In `[^scale]`, change “Anthropic’s source control team agrees:” to “Anthropic’s source control team also expects these pressures to spread:”. This avoids making the sources sound identical in scope. Preserve the quoted wording unless separately checked against its source.

### E4 — Separate an improvement aspiration from existing provenance

At line 163, replace the two sentences beginning “SASE already works this way” through the end of the paragraph with:

> I already use SASE to develop SASE.[^self] My hope is that each version will help me build a better one: Recursive SASE Improvement 😄.

Keep `[^self]` and its measurement/caveat. This keeps the personal example and joke while removing the implied claim that SASE has independently designed its successor. Do not “correct” this into a claim that a from-scratch v2 is required: that is not required for iterative improvement.

In the compiler analogy, replace “the way a compiler eventually compiles itself” with “the way a compiler can be used to compile its own next version”. Self-hosting is an analogy for using the tool in its own development, not proof that a compiler redesigns itself or inevitably improves.

Define “master factory” on first use by changing it to “a master factory—a general-purpose system for building software factories”. If that is not the author’s intended meaning, retain the existing phrase for author review rather than inventing capabilities.

### E5 — Keep the future paragraph speculative and the plugin sentence readable

At line 165, D1’s recommended `qualified` branch replaces the first two sentences with:

> Perhaps that chain eventually leads to a master factory. If it does, the expertise that matters most may be domain knowledge—understanding your users, product, and market—and knowing how to express it through the factory's plugins.

This changes both “Once” and “only expertise”; changing only the earlier bold thesis leaves the later certainty intact. It also avoids suggesting that knowing users and a market is automatically equivalent to implementing plugins.

Under D1’s `forceful` branch use instead:

> I think that chain eventually leads to a master factory. If it does, the only expertise that keeps its value may be domain knowledge—understanding your users, product, and market—and knowing how to express it through the factory's plugins.

Retain “That sounds a lot more like product management than engineering to me” as a clearly personal interpretation. The report does not establish that product-specific technical judgment disappears. The choice between “matters most” and “only…keeps its value” belongs to the author.

Also change the unsupported industry-wide assertion “Until then, the industry seems to have taken a liking to the title ‘Product Engineer’” to the personal proposal:

> Until then, “Product Engineer” seems like a fitting title.

Keep the ego joke and “I bet it sticks.” They preserve the author’s humor; removing every joke is not proofreading. This edit avoids requiring new labor-market research for a passing observation.

### E6 — Repair the metaphor without losing its purpose

D3’s recommended `fruit` branch keeps the first two sentences of line 167 (the Beck/Jackson quotation and its explanation), then replaces the rest with:

> I've spent the last year shaking this tree. SASE still isn't ready, but I hope some of the ideas that fell out are useful. You don't need SASE to try them.

The post now shares discoveries; it is not a finished product that must pass a taste test. Deleting “I’m okay with that” also avoids ending on an apology for disappointing the reader. Keeping a short portability sentence matters because the article explicitly says the tool is not ready.

D3’s `plain` alternative replaces the **whole** paragraph with:

> SASE still isn't ready, but building it has taught me things I wanted to share. I hope some of those ideas are useful in your own work, whether or not you ever use SASE.

Remove `[^jackson]` only in the plain branch, after confirming that nothing else references it. Do not remove the bottom-of-file zettel link just because this paragraph loses the quotation; it is an authoring pointer, not a footnote definition.

If keeping the attribution, improve the footnote’s overbroad “Beck credits Jackson whenever he repeats the line” to “Beck credits Jackson in these two appearances”. The HTML transcript confirms one attribution; “whenever” would require evidence about every occurrence. Retain the second occurrence only subject to the draft’s existing source verification.

### E7 — Preserve the honest status and the useful employment request

Keep line 169’s account of time, money, tokens, continuing use, and the job search. These are author-owned facts. Do not invent a maintenance schedule, release date, response-time promise, or extra financial detail. The relative timing (“a week or two after this post goes up”) should be checked by the author at publication, not silently revised during proofreading.

For D4’s recommended `body` branch, replace line 171 with:

> If your company could use help building its software factory, I'd be grateful for an introduction. My email is on [my GitHub profile](https://github.com/bbugyi200).

This removes the extra condition “If this post rang true” and turns a parenthetical into a direct contact route. Keep it before the final line.

For `footnote`, remove the body paragraph, append `[^work]` immediately after the job-search sentence in line 169, and put that same revised request in the new `[^work]:` definition. Keep the existing issue link in the body. Avoid putting the footnote marker on the final sentence, where it weakens the close.

### E8 — Give the last line one job

Replace line 173 according to D5:

- **Recommended `title`:** “The title may change. I'm not done building.” This connects the opening identity concern with the possible new title and leaves the reader with agency rather than resignation.
- **`minimal`:** “I'm still proud to call myself a Software Engineer.” This is the smallest correction and directly mirrors the opening; it gives up some forward motion.
- **`exploratory`:** “I'm still proud to call myself a Software Engineer. I'm still figuring out what that means.” This keeps uncertainty and the personal voice, with less swagger than the recommended version.

Do not replace the original with a new universal guarantee that engineers will always be needed. The strength of these endings is that the author can honestly speak for himself.

### E9 — Apply the structural decision exactly

D2’s recommended `split` branch:

1. Rename `## 6. Conclusion` to `## 6. Final Thoughts`.
2. Insert `## 7. Conclusion` immediately before the paragraph beginning “Kent Beck…” (or E6’s plain alternative).
3. Keep E1–E5 in section 6; keep E6–E8 in section 7. Keep footnote definitions and the source-note links following the prose.

Under `single`, retain the existing section 6 heading and add no new heading. No paragraph needs to move. “Final Thoughts” is generic, but it is the friend’s proposal and a modest intervention; renaming it “What’s Left for Software Engineers?” would be another stylistic choice, not necessary for this proofread.

## Suggested plan-decision entries

These are a frontmatter fragment for the **planner to incorporate**, not a standalone validated plan. All branches above are local and executable; no preliminary user interview is needed. Routine edits E2–E4 and their footnote repairs should be specified as ordinary work, not separately put to a vote.

```yaml
decisions:
  forecast_strength:
    ask: Should the factory argument be framed as a possibility rather than a categorical prediction?
    choices:
      qualified: Use “may be the only job” and conditional master-factory wording; say domain expertise may matter most
      forceful: Keep the bold ONLY thesis and the exclusive-expertise forecast, explicitly presented as personal predictions
    default: qualified
    why: The examples support a direction of change, not the elimination of every other engineering role.
  section_split:
    ask: Should Final Thoughts become its own section before a shorter Conclusion?
    choices:
      split: Put the factory argument in section 6 and begin section 7 at the tree-shaker paragraph
      single: Keep the complete passage under the existing Conclusion heading
    default: split
    why: The screenshot identifies a natural boundary between the argument and the personal close.
  closing_metaphor:
    ask: Should the tree-shaker metaphor remain in a shorter, consistent form?
    choices:
      fruit: Keep Beck’s quotation and describe the ideas as fruit, using E6’s shorter passage
      plain: Replace the whole metaphor paragraph with E6’s literal explanation and remove its unused footnote
    default: fruit
    why: The metaphor is distinctive; its inconsistent extension is the problem.
  employment_request:
    ask: Should the request for an introduction remain in the body?
    choices:
      body: Keep the shortened request visible before the closing line
      footnote: Move the request to a footnote attached to the job-search sentence
    default: body
    why: A visible request better serves the stated job search while leaving the final line free.
  final_line:
    ask: Should the close emphasize continuing to build despite a possible title change?
    choices:
      title: “The title may change. I'm not done building.”
      minimal: “I'm still proud to call myself a Software Engineer.”
      exploratory: “I'm still proud to call myself a Software Engineer. I'm still figuring out what that means.”
    default: title
    why: It resolves the title tension and ends with a personal commitment rather than a claim of extinction.
```

## Implementation and review boundaries

The implementation target is **`~/bob/sase_blog_contents.md`**, not the annotation note. Edit the conclusion, its associated footnotes, and the heading boundary only. Keep the frontmatter, earlier outline sections, and zettel pointers intact. An instruction to proofread this conclusion is not a request to complete the rest of the article or rewrite its opening.

Before editing, reread the current target and compare the anchored passages with this snapshot. Preserve intervening author changes. Show a focused diff and read the result aloud for cadence: especially the transition into the scale example, the jump from the future forecast to the personal close, and the final three paragraphs.

Check that each footnote reference has one definition, that the plain-metaphor branch leaves no unused Jackson footnote, and that the employment-footnote branch has no duplicate request. Confirm headings are sequential and that the selected D1 wording is applied in both the opening and future paragraph. Do not normalize the whole vault’s prose or delete TODOs as incidental cleanup.

No software test suite is needed for this editorial change. A Markdown/Obsidian preview, focused diff, and source/footnote checks are the relevant verification. Publish-day numerical remeasurement, exact podcast timestamps, and the author’s current availability remain explicitly unverified by this report.
