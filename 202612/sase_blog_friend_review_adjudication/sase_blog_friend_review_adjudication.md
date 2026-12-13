# Consolidated adjudication of the friend's review of "What's left for Software Engineers?" and "Conclusion"

> **Research query:** A friend has finished his final review of the "What's left for
> Software Engineers?" and "Conclusion" sections of `~/bob/sase_blog_contents.md`, the
> draft of SASE's blog post. Do one review on top of his: approve, reject, or modify
> every comment he left, and proofread both sections independently. The planner should
> implement the approved and modified comments plus any objective improvements
> recommended.

![Infographic summarizing the final review of the two SASE blog sections: a BUILD verdict, the approve, modify, and reject decision on each of the friend's comments, the June 2026 commit-provenance measurement, and the edits to make now versus before publishing](sase_blog_friend_review_adjudication_infographic.png)

## Bottom line

**Verdict: BUILD.** Implement the edit set below now.

- Of [the friend's nine comments](#verdicts-on-the-nine-comments): **4 approve** (1, 2,
  8b, 9), **2 modify** (4, 8a), **3 reject** (3, 5, 6, 7 — comment 8 splits into 8a/8b,
  so the reject count is 3 of the 10 decided asks).
- On top of that, implement **four objective proofread fixes**
  ([`[^self]` methodology](#modify-comment-4-by-keeping-june),
  [two `[^jackson]` citation fixes, "Until then" → "In the meantime"](#objective-proofread-fixes))
  and **one publish-day TODO** (GitHub email visibility + PR #301).
- Everything else the swarm proposed is
  [explicitly rejected](#rejected-swarm-suggestions) so the planner does not pick it up.

A paste-ready final text for both sections is in
[Drop-in final text](#drop-in-final-text). Edits touch only §6/§7 prose and the
`[^self]`/`[^jackson]` footnote definitions. Do not touch headings, the
`→ [[sase_blog_zettel/…]]` stub lines, other sections, the friend's note file, or any
zettel.

## Verdicts on the nine comments

| # | Highlight | Friend's ask | Verdict | Swarm split |
| --- | --- | --- | --- | --- |
| [1](#approve-comment-1-and-italicize-us) | `us` | Emphasize? | **Approve** | 5–0 |
| [2](#approve-comment-2-and-remove-though) | `, though` | Remove? | **Approve** | 4–1 |
| [3](#reject-comment-3-and-keep-the-anthropic-sentence) | Anthropic seven-people sentence | Footnote it? | **Reject** (keep in body) | 3 keep / 2 split |
| [4](#modify-comment-4-by-keeping-june) | `June 2026` | March or April? | **Modify** (keep June; fix `[^self]`) | settled by measurement |
| [5](#reject-comment-5-and-keep-the-rsi-sentence) | RSI sentence | "SASE was built to support RSI (" | **Reject** (keep current) | 3 keep / 2 reword |
| [6](#reject-comment-6-and-keep-the-knowledge-clause) | `: knowing your users, your product, and your market` | Delete? | **Reject** (keep) | 4–1 |
| [7](#reject-comment-7-and-keep-the-bare-opening) | `I'm` (running too low…) | Prepend "Besides, "? | **Reject** (keep bare opening) | 3 reject / 1 approve / 1 alt |
| [8a](#modify-comment-8a-by-dropping-asap) | Issues/PRs response note | Add it ("ASAP… no timeline") | **Modify** (add, without "ASAP") | 5–0 on intent |
| [8b](#approve-comment-8b-and-close-with-thanks) | — | Final ¶ starts "Thanks for reading!", "And if" → "If" | **Approve** | 4–1 |
| [9](#approve-comment-9-and-move-the-pride-line) | — | Move "I'm still proud…" to end of §6 | **Approve** (+ echo fix) | 3–2 |

### Approve comment 1 and italicize us

**Emphasize "us" — APPROVE.** In "But the work that used to need us is turning into parts
of the factory," italicize the pronoun: `need *us*`. Italics, not bold — bold is reserved
for the section's thesis sentence, and there are no other italics in §6 to crowd it. Do
not emphasize any other pronoun.

### Approve comment 2 and remove though

**Remove ", though" — APPROVE.** "Silver lining" already encodes the concessive turn after
the depressing thesis; ", though:" is filler plus a double-stop. Result: "There's a silver
lining: the job we have left is a big one." (mus's lone dissent — that "though" does
concessive work — is outweighed; the word "lining" does that work.)

### Reject comment 3 and keep the Anthropic sentence

**Move the Anthropic sentence to a footnote — REJECT (keep it in the body).** The sentence
is the **only concrete, load-bearing evidence** for "building it still takes Software
Engineers," and it is the most memorable detail in the section. A skeptical reader's
immediate objection to that claim is "why wouldn't agents build the tooling too?" — this
sentence is the answer, and footnoting it leaves the claim unsupported for everyone who
doesn't read footnotes.

The inline link already serves as the citation, and the paragraph already carries
`[^scale]`. All quoted facts verified against Anthropic's post (seven people, five months,
"better at writing code than them," "the role of the engineers was to tell Claude 'no'").
cdx/cld's split-the-sentence compromise adds a third footnote to one paragraph and demotes
the best material; not worth it.

### Modify comment 4 by keeping June

**"June 2026" — MODIFY: keep June in the body; fix `[^self]`.** The friend's memory of
March/April is explainable (SASE was clearly in heavy use by spring — `PLAN=` footers, SDD
subjects, and `SASE_*` env vars appear from March) but the claim in the sentence is
"nearly every commit **was made by an agent that SASE launched**," and no commit before
2026-05-24 carries agent provenance. Verified numbers are in
[the June 2026 dispute](#june-2026-dispute). Per the friend's own instruction, none of
this tag history goes in the post. Replace the `[^self]` definition with:

```markdown
[^self]: TODO: Re-derive on publish day, counting commits with a line that starts with `AGENT=` or `SASE_AGENT=`! Last measured 2026-12-13 at sase revision `db1149c40e`: 9,498 of the 9,931 commits since 2026-06-01 (96%) carry an agent provenance marker, including 757 of the 760 since 2026-11-01. The markers record agent provenance, not the absence of human direction.
```

The both-spellings instruction lives inside the TODO clause (deleted on publish day), so
it never reaches readers, but the next person to refresh the number won't repeat the
`SASE_AGENT=`-only mistake. Note: the June 1 window now makes the footnote substantiate
the body's "since June 2026" exactly, instead of the current 06-27 window that only
supports "since late June."

### Reject comment 5 and keep the RSI sentence

**RSI sentence rewrite — REJECT (keep the current sentence).** Keep "Taken further, that's
really what SASE is for: building the next SASE (RSI = Recursive SASE Improvement 😄)."
Three independent reasons:

1. "SASE **was built** to support RSI" contradicts the post's opening admission that SASE
   did *not* spawn from a grand vision — it rewrites the origin story the intro just
   disclaimed. The present-tense "that's really what SASE is for" honestly describes what
   it has become.
2. "Building the next SASE" is the payoff of the compiler-bootstrap metaphor two
   sentences earlier and the setup for "Follow that chain far enough" in the next
   paragraph; the zettel this fold carries (`recursive_sase_improvement`) states the
   claim as "SASE's purpose is to build the next SASE."
3. Putting bare "RSI" in the main clause makes readers parse "Recursive Self-Improvement"
   (an AI-takeoff claim) or "Repetitive Strain Injury" before the parenthetical can
   defuse it. As a parenthetical gag, it reads as the self-aware joke it is.

### Reject comment 6 and keep the knowledge clause

**Delete "knowing your users, your product, and your market" — REJECT.** The clause is the
logical hinge: without it, "domain knowledge encoded in the plugins" sounds like
engineering (or finance, or aerospace), and the very next sentence — "That sounds a lot
more like product management than engineering to me" — loses its referent. Keep all three
items and the colon. (cld's restructure variant is also rejected; it drops "your product"
and weakens the "That sounds" anaphora for no gain.)

### Reject comment 7 and keep the bare opening

**Prepend "Besides, " — REJECT.** "Besides" signals "one more reason for the claim just
made," but the preceding sentence is "It was about the interesting things that fell out of
the tree" — the resource constraint is not a reason for that. It reaches back two
sentences to "SASE still isn't jelly" and lands as a stacked excuse, adding a defensive
flavor to what is currently a candid, dignified status update. The paragraph break already
carries the turn from metaphor to logistics. (cld's "As for SASE itself," alternative is
likewise unnecessary.)

### Modify comment 8a by dropping ASAP

**Response-expectation sentence — MODIFY (add it, without "ASAP").** The intent is right:
set honest maintenance expectations before a job search. But "ASAP" both contradicts
"cannot commit to a timeline" and over-promises exactly when capacity is about to drop;
"open issues / PRs" also repeats "open" right after the `[open an issue]` link. Append
after the issue sentence:

> I'll do my best to respond to issues and PRs, but I can't promise a timeline.

Companion action outside the draft: **reply to PR #301 before publishing.** It is the
only open external PR and has sat without comment since 2026-09-20; anyone checking the
promise will find it first.

### Approve comment 8b and close with thanks

**"Thanks for reading!" final paragraph — APPROVE.** Split the introduction ask into its
own final paragraph, exactly as the friend proposed:

> Thanks for reading! If this post rang true and your company could use help building its
> software factory, I'd be grateful for an introduction (my email is on
> [my GitHub profile](https://github.com/bbugyi200)).

This separates the two audiences (SASE users vs. hiring managers), gives the post a warm
sign-off, and pairs with [comment 9](#approve-comment-9-and-move-the-pride-line). mus's
dissent ("Thanks for reading!" is cliché; "And" links the two asks) loses to the
4-researcher majority and to the fact that 8b+9 are a deliberate, internally consistent
package from the friend.

### Approve comment 9 and move the pride line

**Move the pride line to the end of §6 — APPROVE, with one companion fix.** Move "I'm
still proud to call myself a Software Engineer, and I'll be just as proud of whatever they
call us next." to a standalone paragraph at the end of §6's prose (after "I bet it
sticks.", before the footnote definitions), and delete it from §7.

Reasons: "whatever they call us next" refers to the job-title discussion ("Product
Engineer… I bet it sticks") — currently 200 words and a section break away from its
antecedent; it gives the section titled "What's left for Software Engineers?" its
emotional answer; and it lets §7 flow reflection → status → thanks/ask without a
late mic-drop. The friend's comments 8b and 9 only make sense together.

The minority view (grk, mus) — that the line is the bookend to the post's opening
sentence and the post shouldn't end on an ask — is real but outweighed: the bookend still
exists at the end of §6, and a thanks-plus-introduction close is a natural, warm ending
for a post that is explicitly a send-off into a job search.

**Companion fix (required by the move):** the line would land two short sentences after
"(I'm still an engineer! 🎉)", echoing "I'm still …". Tighten the parenthetical to
**"(still an engineer! 🎉)"** — smallest change that preserves the joke. (cld's "it's got
'Engineer' right in the name!" rewrite changes the joke; not needed.)

## Objective proofread fixes

Implement these:

- **P1 — `[^jackson]` range:** change `37:14–37:20` to **`37:14–37:24`**. Verified
  against the publisher transcript (attribution segment 37:14, quote segment 37:20, next
  segment 37:24); see [the timestamp dispute](#beck-and-jackson-timestamp-dispute).
- **P2 — `[^jackson]` second citation:** drop the unverified "around 2:22:33 of" and keep
  the _Pragmatic Engineer_ link without a timestamp. No researcher could verify 2:22:33;
  one found caption evidence the credited utterance is elsewhere (~17:00, with an
  uncredited repeat near 2:22:46). A timestamp we can't stand behind is worse than none.
- **P3 — "Until then" → "In the meantime"** (§6 last paragraph): "Until then" awkwardly
  introduces an already-completed observation ("seems to have taken a liking"); "In the
  meantime" fits both the interim framing and the present perfect.
- **P4 — publish-day TODO (no prose change):** add an HTML comment at the end of §7,
  before the zettel stubs:
  `<!-- TODO (publish day): make my email visible to logged-out visitors on github.com/bbugyi200 (profile bio or profile README), and reply to PR #301 before publishing the response-expectation sentence. -->`
  Verified: GitHub hides the profile email field from unauthenticated visitors, so the
  closing parenthetical is currently a dead end for exactly the signed-out recruiters it
  targets ([how this was settled](#github-email-visibility-dispute)). Fixing the profile
  is better than changing the prose. (Optional alternative if Bryan prefers a prose fix:
  add a LinkedIn link alongside the GitHub one — cld's E12 — but the default is profile
  fix + TODO.)

## Drop-in final text

Everything below replaces the prose and the `[^self]`/`[^jackson]` definitions in §6 and
§7. First paragraph of §6 and first paragraph of §7 are unchanged; `[^gill]` and
`[^scale]` are unchanged; all `→ [[sase_blog_zettel/…]]` lines stay exactly where they
are.

### Section 6 prose

§6 prose (paragraphs 2–6):

```markdown
By "only", I mean the jobs a Software Engineer was once uniquely needed for — the ones a Product Manager was traditionally never assigned. Writing the code. Reviewing it. Debugging it. Shepherding it into production. Talking to users was never one of those jobs (a good PM was always doing it too). But the work that used to need *us* is turning into parts of the factory. Code review, for example, is already drifting away from reading diffs line by line and towards checking plans and outputs.[^gill]

There's a silver lining: the job we have left is a big one. The first thing building a factory taught me is how fast it can outgrow you. When agents write the code, even a one-person project runs into monorepo problems in months. Small teams are about to need the kind of tooling that companies like Google, Netflix, and Facebook once built for thousands of engineers,[^scale] and building it still takes Software Engineers. The seven people who [built Anthropic's in-house replacement for git](https://www.anthropic.com/research/redesigning-source-control) in five months say that Claude writes better code than they do, but it was still their job to understand the whole system and, very often, to tell Claude "no".

So where does this end? I don't think anyone sits down and designs the master factory. I think it gets bootstrapped, the way a compiler eventually compiles itself, with each factory's most important product being a slightly better factory. SASE already does a small version of this: nearly every commit it has received since June 2026 was made by an agent that SASE launched.[^self] Taken further, that's really what SASE is for: building the next SASE (RSI = Recursive SASE Improvement 😄).

Follow that chain far enough and you reach the master factory. Once it exists, the only expertise that keeps its value may be the domain knowledge encoded in the plugins that hook into it: knowing your users, your product, and your market. That sounds a lot more like product management than engineering to me. But we're not there yet. In the meantime, the industry seems to have taken a liking to the title "Product Engineer". That feels honest enough from my perspective, while keeping my ego intact (still an engineer! 🎉). I bet it sticks.

I'm still proud to call myself a Software Engineer, and I'll be just as proud of whatever they call us next.
```

### Section 6 footnote definition

§6 `[^self]` definition (replace; `[^gill]`/`[^scale]` unchanged):

```markdown
[^self]: TODO: Re-derive on publish day, counting commits with a line that starts with `AGENT=` or `SASE_AGENT=`! Last measured 2026-12-13 at sase revision `db1149c40e`: 9,498 of the 9,931 commits since 2026-06-01 (96%) carry an agent provenance marker, including 757 of the 760 since 2026-11-01. The markers record agent provenance, not the absence of human direction.
```

### Section 7 prose

§7 prose (paragraph 1 unchanged):

```markdown
I'm running too low on time, money, and tokens to keep working on SASE at the pace I have been. To be clear, I'm not winding it down — it's still how I write software every day — but a week or two after this post goes up, most of my time will shift towards my job search. If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose). I'll do my best to respond to issues and PRs, but I can't promise a timeline.

Thanks for reading! If this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on [my GitHub profile](https://github.com/bbugyi200)).

[^jackson]: Beck credits Jackson when he repeats the line, at 37:14–37:24 of [_Still Burning_ S1E1 "Nobody Knows"](https://stillburningpodcast.com/episodes/nobody-knows.html) ([publisher transcript](https://share.transistor.fm/s/32f34c78/transcript.txt)). He also describes himself the same way on [_The Pragmatic Engineer_](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software).

<!-- TODO (publish day): make my email visible to logged-out visitors on github.com/bbugyi200 (profile bio or profile README), and reply to PR #301 before publishing the response-expectation sentence. -->
```

## Planner acceptance checks

1. Comments 1, 2, 8b, 9 applied; 4 and 8a applied as modified; 3, 5, 6, 7 **not**
   applied.
2. Body still says **June 2026**; `[^self]` counts both marker spellings from 2026-06-01
   and keeps its TODO; no tag-rename history appears in prose.
3. The pride sentence appears exactly once — last prose paragraph of §6 — and §7 ends
   with the "Thanks for reading!" paragraph (plus the `[^jackson]` definition, the TODO
   comment, and the untouched zettel stubs).
4. `[^jackson]` says 37:14–37:24 and has no 2:22:33 timestamp.
5. `[^gill]`, `[^scale]`, `[^self]`, `[^jackson]` each still have exactly one reference
   and one definition; no orphans.
6. Nothing outside §6/§7 changed; the friend's note file and all zettels untouched.
7. Preview the rendered Markdown once to confirm paragraph breaks, the `*us*` italics,
   and the new paragraph boundaries.

## Open questions and recommended defaults

1. **Pride-line placement ([comment 9](#approve-comment-9-and-move-the-pride-line))** —
   the one genuine judgment call (3–2 swarm split). **Default: move it to the end of §6**
   as above; it is the friend's explicit, internally consistent design together with 8b.
   If Bryan overrides, keep it as the last line of §7 *after* the "Thanks for reading!"
   paragraph and skip the "(still an engineer! 🎉)" tightening.
2. **Dead-end email route** — **Default: keep the prose and fix the GitHub profile before
   publish** (TODO comment in [P4](#objective-proofread-fixes)). Alternative: add a
   LinkedIn link to the closing parenthetical.
3. **Response-sentence wording** — **Default: "I'll do my best to respond to issues and
   PRs, but I can't promise a timeline."** Alternatives from the swarm ("as soon as I
   can…", "as I can, though…") are fine substitutes if Bryan prefers; none should say
   "ASAP."
4. **"In the meantime" (P3)** — **Default: apply.** If Bryan reads "Until then" as
   intentional, reverting is harmless; this is the lowest-stakes edit in the set.

## How the swarm disputes were settled

The five researchers unanimously agreed only on comment 1 (italicize *us*). Every other
comment had at least one dissenter. I settled the three material disputes with primary
evidence rather than majority vote.

### June 2026 dispute

This is comment 4. cld/grk/mus said keep June; gem said "May 2026"; cdx said "late May
2026." I re-ran the provenance count myself on the sase repo at `db1149c40e`:

- the first agent-marked commit (`AGENT=` trailer) is `1cf2cf54c0` on **2026-05-24**;
- zero marked commits exist before that date (3,301 commits across March–April, 0
  marked);
- since 2026-06-01, **9,498 of 9,931 commits (95.6%)** carry `AGENT=` or `SASE_AGENT=`;
- since 2026-05-01 only 73.6% do;
- since 2026-11-01, 757/760 (99.6%).

So "nearly every commit since **June 2026**" is true and verifiable, "since May 2026"
would be false under its natural since-May-1 reading, March/April is unsupportable, and
"late May" buys ~400 commits of coverage at the cost of awkward prose. **Keep June; fix
the footnote** (it currently counts only the renamed `SASE_AGENT=` spelling from
2026-06-27, which is a format-rename artifact — the exact thing that triggered the
friend's doubt). The full set of windows is in [the evidence appendix](#evidence-appendix).

### Beck and Jackson timestamp dispute

This is the `[^jackson]` footnote. cdx said the range should be 37:14–37:24; grk said the
whole line sits at 37:14–37:20. I fetched the publisher transcript: the attribution ("in
the words of the late Reverend Jesse Jackson") is the 37:14 segment, the line itself ("I'm
a tree shaker, not a jelly maker.") is the **37:20** segment, and the next segment starts
at **37:24**. cdx is right: **37:14–37:24**.

### GitHub email visibility dispute

grk said the API reports a public email (authenticated read); gem/cld said logged-out
visitors can't see it. I re-checked unauthenticated: `api.github.com/users/bbugyi200`
returns `"email": null` and the bio contains no address. gem/cld are right: the "my email
is on my GitHub profile" route is a dead end for signed-out readers. Handle via
[a publish-day TODO](#objective-proofread-fixes), not a prose change.

### Unanswered external PR

I also confirmed PR #301 (cld's find): it is the only open PR from an external contributor
(`rrimps`, opened 2026-09-20) and has zero comments after 12 weeks — answer it before
publishing [a sentence that promises responses to PRs](#modify-comment-8a-by-dropping-asap).

## Rejected swarm suggestions

Explicitly rejected; do NOT implement. Listed so the planner doesn't resurrect them from
the individual reports:

- **cdx P1–P5 hedging rewrites** ("uniquely needed" rewrite, "In some teams, code review…",
  "can run into", "I expect small teams…", "you might reach a master factory", "has come
  from work by an agent"). This is an opinion essay already framed with "I think" and
  "may"; hedging every claim flattens the voice. Three researchers independently said to
  keep the bold claims; the friend didn't object to any of them.
- **grk: drop "Google" from "Google, Netflix, and Facebook."** Keep it. The body sentence
  is a general, true claim not attributed to Gill (Google built Piper/Bazel for thousands
  of engineers); `[^scale]` quotes Gill accurately (Netflix/Facebook), and the Anthropic
  post it also cites names Google's Piper. gem verified no misattribution.
- **grk: "never assigned" → "never assigned to."** Not an error: "the jobs a PM was never
  assigned" is a standard ditransitive passive ("she was assigned the task").
- **mus:**
  - **delete "somewhat"** (voice; the self-deprecating hedge before the bold thesis is
    deliberate);
  - **"towards" → "toward"** (draft uses "towards" consistently; both standard);
  - **name "Scion" in the body** (the plain-English "in-house replacement for git" is more
    readable; the link carries the name);
  - **gloss "tokens"** (the post's audience knows the word);
  - **reorder the RSI parenthetical** (the `RSI =` form is a deliberate gag).
- **gem: "May 2026"** and **cdx: "late May 2026"** (see
  [comment 4](#modify-comment-4-by-keeping-june) — June is true, round, and matches the
  fixed footnote exactly).
- **cld: "As for SASE itself," opener** (comment 7 rejected outright) and **restructuring
  the users/product/market clause** (comment 6 rejected outright).

## Verified and kept as written

Checked by multiple researchers against primary sources; no action needed:

- "the late Reverend Jesse Jackson" (died 2026-02-17);
- both Gill quotes and their ~25:15 / ~18:44 timestamps;
- all Anthropic Scion facts;
- the canonical Anthropic URL;
- the issue-chooser URL (`/issues/new/choose`, templates exist);
- footnote reference/definition hygiene;
- "a week or two after this post goes up" (author's own timing — re-check on publish day);
- capitalization of job titles;
- spaced em-dashes;
- punctuation-outside-quotes convention.

## Scope and inputs

**Lead researcher** (consolidating `__cdx`, `__cld`, `__grk`, `__mus`, `__gem` plus my own
verification) · **2026-12-13**

- **Target:** `~/bob/sase_blog_contents.md`, sections `## 6. What's left for Software
  Engineers?` (lines 155–173) and `## 7. Conclusion` (lines 175–187) only.
- **Friend's notes:** `~/bob/ref/notes/sase_blog_contents_261213.md` (9 highlight comments
  on the 2026-12-13 08:37 snapshot).

## Evidence appendix

Lead researcher's own measurements, 2026-12-13.

**Git provenance** (sase repo, HEAD `db1149c40e`, full clone, committer timestamps,
UTC−04:00 midnight boundaries, both `^AGENT=` and `^SASE_AGENT=` message lines):

| Window | Marked commits / all commits | Share |
| --- | --- | --- |
| since 06-01 | 9,498/9,931 | 95.6% |
| since 06-27 | 8,038/8,363 | 96.1% |
| since 05-24 | 9,832/10,322 | 95.3% |
| since 05-01 | 9,832/13,359 | 73.6% |
| since 11-01 | 757/760 | 99.6% |

- First marked commit: `1cf2cf54c0` at 2026-05-24T13:41:50-04:00.
- Zero marked commits before 2026-05-24.
- March+April: 3,301 commits, 0 marked.

These reproduce cld/grk exactly and cdx within method tolerance; gem's denominators differ
by ~34 (date-pruning method), immaterial to any conclusion.

**Other checks:**

- Still Burning transcript (share.transistor.fm/s/32f34c78/transcript.txt): attribution
  segment 37:14, quote segment 37:20, next segment 37:24.
- GitHub: unauthenticated `users/bbugyi200` → `"email": null`; bio has no address.
  `sase-org/sase` open PRs: #301 (external, 2026-09-20, 0 comments) is the only
  non-maintainer PR.
- SASE decisions roster reviewed: no architectural decision governs these editorial
  choices.
