# SASE Blog §§6–7 Second Review: Friend Comments Adjudication + Independent Proofread (__mus)

Researcher: mus (independent swarm member).
Sources read in full:
- Draft: `/home/bryan/bob/sase_blog_contents.md` (§§6 "What's left for Software Engineers?" and 7 "Conclusion", including footnotes `[^gill]`, `[^scale]`, `[^self]`, `[^jackson]`).
- Snapshot: `/home/bryan/bob/.bob/ref-sources/notes/sase_blog_contents_261213--7a780b1a1ec1/source.md` (same text, confirmed identical for §§6–7).
- Friend notes: `/home/bryan/bob/ref/notes/sase_blog_contents_261213.md` (9 highlights) plus sidecar `/home/bryan/bob/lib/notes/sase_blog_contents_261213.md` for anchor disambiguation.
- External verification: Anthropic "Redesigning source control" post, Pragmatic Engineer Gill episode page, Still Burning S1E1 page, Pragmatic Engineer Beck episode page, sase git history (`SASE_AGENT=` trailers, rev `bb33511081`).

Peer reports (`__cdx`, `__cld`, `__grk`, `__gem`) were not located, opened, or consulted.

## TL;DR for the planner

- Friend comments: **1 approve-with-modification, 1 split (half-approve), 7 reject** (two of the rejections carry a modified counter-proposal).
- Implement: emphasize *us* (F1, as italics); keep everything else in place except the small precision fixes below.
- Objective fixes to implement regardless of friend notes: drop "somewhat"; fix "Google, Netflix, and Facebook" citation gap; name Scion and correct the Anthropic team-scope wording; fix "towards" → "toward"; clarify the RSI parenthetical; add one honest slow-reply sentence (modified version of F8a, not the friend's wording).
- Do NOT implement: removing ", though"; moving the Anthropic sentence to a footnote; changing June → March/April; the proposed RSI rewrite; deleting the domain-knowledge gloss; "Besides,"; "Thanks for reading!"; "If" for "And if"; moving the last line to §6.

## Friend-comment verdicts

### F1 — "us" → "Emphasize?" — APPROVE WITH MODIFICATION

- Anchor: §6 ¶2, "the jobs a Software Engineer was once uniquely needed for … But the work that used to need us is turning into parts of the factory."
- Verdict: approve the instinct, modify the execution.
- Reason: the contrast being drawn is us (SWEs) vs. PMs (previous sentence) and us vs. the factory (this sentence). Light emphasis helps the reader track it.
- Recommendation (objective): italicize, do not bold or underline — bold is reserved in this section for the thesis sentence ("Building the software factory may be the ONLY job we have left."):
  `But the work that used to need *us* is turning into parts of the factory.`

### F2 — ", though" → "Remove this?" — REJECT

- Anchor: §6 ¶3, "There's a silver lining, though: the job we have left is a big one."
- Verdict: reject.
- Reason: "though" is doing real concessive work after a deliberately depressing thesis ("depressing conclusion … ONLY job we have left"). Without it the tonal turn is abrupt and the voice flattens. It is two syllables, conversational, and consistent with the post's register. No clarity is gained by deletion.

### F3 — Anthropic seven-people sentence → "Should this be a footnote?" — REJECT (keep in body; apply precision fix from §"Own proofread" O2)

- Anchor: §6 ¶3, "The seven people who built Anthropic's in-house replacement for git in five months say that Claude writes better code than they do, but it was still their job to understand the whole system and, very often, to tell Claude 'no'."
- Verdict: reject the move.
- Reason: this sentence is the load-bearing evidence for the paragraph's claim ("the job we have left is a big one"). Demoting it to a footnote leaves the paragraph asserting without showing. Length is appropriate for the body (one sentence, with detail already pushed to `[^scale]`-style supporting material). Verified faithful to source (see Fact-checks): Anthropic says a team of seven built Scion + Antique in five months, rates Claude as better at *writing* code, and describes the engineer role as telling Claude "no."

### F4 — "June 2026" → "fact-check; March or April?" — REJECT the date change; KEEP June

- Anchor: §6 ¶4, "nearly every commit it has received since June 2026 was made by an agent that SASE launched" + `[^self]`.
- Verdict: keep "June 2026." The friend's memory is explainable but the draft is correct under its stated methodology.
- Evidence (checked in this session): the `SASE_AGENT=` commit-trailer convention begins at `0682924ec8` (2026-06-27, "docs: add TUI auto-loading research infographic", `SASE_AGENT=research.0r.image`). Counts re-derived now: ~8,005/8,297 commits since 2026-06-27 carry the marker (~96%), vs. the footnote's 7,980/8,331 at rev `bb33511081` (2026-12-12, confirmed to exist). November subset: 754 commits total now vs. footnote's 728 (725 marked) — normal drift of a moving HEAD, covered by the existing "Re-derive on publish day!" TODO, which must be kept.
- Why the friend remembers March/April: `SASE_AGENT_*` *environment variables* (e.g. `SASE_AGENT_PLAN_MODE`, `SASE_AGENT_CHAT_PATH`) appear in history from March 2026, but those are runtime env vars, not the commit-provenance trailers the footnote counts. The footnote already discloses this ("markers record agent provenance, not the absence of human direction"), so no methodology change is needed. Do not mention env vars vs. trailers in the blog per the friend's own instruction; just keep the month.

### F5 — "Taken further…" → replace with "Taken further, SASE was built to support RSI (" — REJECT as worded; OFFER modified alternative

- Anchor: §6 ¶4, "Taken further, that's really what SASE is for: building the next SASE (RSI = Recursive SASE Improvement 😄)."
- Verdict: reject the proposed replacement.
- Reasons: (1) it is ungrammatical/incomplete as quoted — opens a parenthesis after "RSI (" that is never closed and drops the expansion; (2) "was built to support" is weaker and more passive than the author's intentional teleological punch ("what SASE is for: building the next SASE"); (3) it deletes the self-compilation callback ("the way a compiler eventually compiles itself") payoff.
- Counter-proposal (only if the author wants a touch-up; otherwise keep original): fix the acronym style, keeping the meaning: `Taken further, that's really what SASE is for: building the next SASE (Recursive SASE Improvement — RSI 😄).` Standard form puts the expansion first, acronym second.

### F6 — ": knowing your users, your product, and your market" → "Delete this text?" — REJECT

- Anchor: §6 ¶5, "the only expertise that keeps its value may be the domain knowledge encoded in the plugins that hook into it: knowing your users, your product, and your market."
- Verdict: reject deletion.
- Reason: without the gloss, "domain knowledge" is an empty abstraction — the exact sin this post criticizes elsewhere. The three-item list is the payoff that makes the next sentence work ("That sounds a lot more like product management than engineering to me"). Deleting it leaves a vague claim followed by a punchline with no setup. If length is a concern, re-punctuate rather than delete (e.g. em-dash instead of colon), but keep all three items: users, product, market.

### F7 — "I'm" → "Prepend with 'Besides,'?" — REJECT

- Anchor: §7 ¶2, "I'm running too low on time, money, and tokens…" (the only "I'm" on page 5 for which "Besides," is even candidate; the other is the closer "I'm still proud…", where "Besides" would be nonsensical).
- Verdict: reject.
- Reason: "Besides," is additive filler that weakens the honest turn from poetics (tree-shaker paragraph) to logistics (winding-pace paragraph). The paragraph break already signals the turn; the bare "I'm running…" is more direct and more in-voice. No clarity or rhythm is gained.

### F8 — "And if this post rang true…" → two sub-proposals — SPLIT: (a) APPROVE IN MODIFIED FORM, (b) REJECT

- Anchor: §7 ¶2, "And if this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on my GitHub profile)."
- F8a ("say I will try to respond to open issues/PRs ASAP, but cannot commit to a timeline?"): approve the *intent* (set support expectations before a job search), reject the *wording*. "ASAP" over-promises precisely when capacity is about to drop, and it sits awkwardly next to the issue-link sentence. Recommended replacement appended to the issue sentence (keeps honesty, avoids a promise that will be broken):
  `If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose) — I'll do my best to respond, though replies may be slow as my time shifts toward my job search.`
- F8b ("Last paragraph should start with 'Thanks for reading!' then the highlighted text with 'And if'→'If'?"): reject both halves. "Thanks for reading!" is a cliché closer that deflates the deliberate bookend ("I've always been proud…" → "I'm still proud…"). And the leading "And" is correct continuity after the issue sentence — it links the bug-report ask to the introduction ask. Changing to "If" makes the two asks read as disconnected.

### F9 — "I'm still proud…" → "Move this to the end of the previous section?" — REJECT

- Anchor: §7 ¶3 (closer), "I'm still proud to call myself a Software Engineer, and I'll be just as proud of whatever they call us next."
- Verdict: reject.
- Reason: the line is the post's closing bookend with the lede ("I've always been proud to call myself a Software Engineer"). Moving it to the end of §6 strands §7 ending on an ask (grateful-for-an-introduction), which reads as mercenary, and destroys the symmetry the whole post is built on (pride → factory → pride). It also belongs emotionally to the Conclusion (personal coda), not to the argumentative §6 (master-factory speculation).

## Independent proofread (my own findings)

O1. §6 ¶1: "somewhat depressing conclusion." — Recommend deleting "somewhat." It hedges the bold thesis that follows in the same paragraph. The author means it; the boldface says so. Objective tone fix.
O2. §6 ¶3, Anthropic scope precision (companion to F3). Draft: "built Anthropic's in-house replacement for git." Source (verified this session): a team of seven built **both Scion *and* Antique** (code-review surface), "not to mention half a dozen related systems," and migrated in five months. "Replacement for git" understates and omits the product name readers would search for. Recommended minimal fix: `The seven people who built [Scion, Anthropic's in-house replacement for git](https://www.anthropic.com/research/redesigning-source-control) in five months…` Optionally extend `[^scale]` or add a clause "…(plus a code-review surface and related systems)". Do not bloat the body beyond naming Scion.
O3. §6 ¶3, uncited "Google." Body lists "Google, Netflix, and Facebook"; `[^scale]` cites Gill on Netflix/Facebook tooling and the Anthropic team's "six to 12 months" line — no Google. Either drop Google (`companies like Netflix and Facebook`) or add a citation. Objective citation-hygiene fix; default to dropping "Google," as the smaller diff.
O4. §6 ¶4, RSI parenthetical style (companion to F5). `(RSI = Recursive SASE Improvement 😄)` inverts standard acronym introduction. Recommend `(Recursive SASE Improvement — RSI 😄)` if touched at all. Emoji retention is a voice call; no objection either way, but keep exactly one.
O5. §7 ¶2, "towards" → "toward." US-style post; "toward" preferred. One-word mechanical fix: "shift toward my job search."
O6. §7 ¶2, "tokens" jargon. "Time, money, and tokens" is a nice tricolon, but general readers won't know "tokens" means LLM API usage/cost. The `→ Out of Tokens` zettel link sits below the section, not inline, so first-time readers hit the word cold. Recommend the smallest gloss preserving rhythm, e.g. "time, money, and tokens" stays, with the existing zettel link kept — OR inline-link "tokens" to the issue/usage context. At minimum, confirm the `Out of Tokens` zettel actually defines it for newcomers.
O7. §7 attribution check — PASS, no change. "Late Reverend Jesse Jackson" is correct (died 2026-02-17, verified via HRW/Wikipedia/Legacy obituaries this session). Beck→Jackson borrowing is correctly hedged ("likes to describe himself with a line he borrowed"), and the Still Burning transcript confirms Beck uses the line and credits Jackson. The dual citation (Still Burning timestamp + Pragmatic Engineer 2:22:33) is retained as is.
O8. Gill citations — PASS with one note. `[^gill]` ("human code review is dead, but the human review is not dead," ~25:15) matches the episode's own framing ("Human code review is dead, long live the human review!"). `[^scale]` (~18:44, small teams needing Netflix/Facebook-scale tooling; Anthropic "six to 12 months") is consistent with the episode description and the Anthropic post's "more commonplace over the next six to 12 months" line. Timestamps are approximate ("around") and honestly marked — keep.
O9. No typos found in §§6–7 beyond O5. "Shepherding," "bootstrapped," "monorepo," em-dashes, and footnote markers (`[^gill]`, `[^scale]`, `[^self]`, `[^jackson]`) are all well-formed. Capitalization of "Software Engineers" is consistent with the post's convention.

## Fact-check log (what was actually verified, not assumed)

- `SASE_AGENT=` trailer start: `0682924ec8` 2026-06-27. Earlier March–May hits are `SASE_AGENT_*` env-var mentions in bodies, not trailers — friend's memory explained, draft's June upheld.
- Footnote numbers at HEAD today (~8,005/8,297 ≈ 96%; November 754 total) bracket the footnote's frozen numbers (7,980/8,331; 725/728 since 11-01) at rev `bb33511081` (exists, 2026-12-12). Drift is normal; the "Re-derive on publish day!" TODO must stay.
- Anthropic: "five months," "team of seven," "better at *writing* code," "tell Claude 'no,'" and "examine the *intent*" all confirmed in the Scion post body. Only correction is scope (Scion + Antique + related systems, not Scion alone).
- Gill: "human code review is dead" / "long live the human review" confirmed as the episode's own heading; "5,000 pull requests," "$250k/mo" context matches the episode page.
- Beck/Jackson: tree-shaker line and Jackson credit confirmed on the Still Burning page ("In the words of the late Reverend Jesse Jackson: I'm a tree shaker, not a jelly maker").
- Jackson "late": confirmed died 2026-02-17.

## Planner-ready edit list (implement these; nothing else from the friend notes)

1. §6 ¶1: delete "somewhat."
2. §6 ¶2: `*us*` (F1).
3. §6 ¶3: drop "Google, " (O3) unless a citation is added.
4. §6 ¶3: "built [Scion, Anthropic's in-house replacement for git](…)" (O2).
5. §6 ¶4: keep June; re-derive `[^self]` numbers on publish day (F4 + existing TODO).
6. §6 ¶4 (optional): normalize RSI parenthetical (F5 counter-proposal).
7. §7 ¶2: "toward" (O5).
8. §7 ¶2: append slow-reply clause to the issue sentence using the F8a replacement wording above; do not add "Thanks for reading!", do not change "And if."
9. Explicitly do not move the Anthropic sentence, the domain gloss, or the closing pride line (F3/F6/F9 rejections stand).
