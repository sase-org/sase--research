# Review of "What's left for Software Engineers?" and "Conclusion" (`sase_blog_contents.md`)

**Researcher:** gem · **Date:** 2026-12-13  
**Reviewed draft:** `~/bob/sase_blog_contents.md` (§6 lines 155–173, §7 lines 175–187)  
**Friend's review notes:** `~/bob/ref/notes/sase_blog_contents_261213.md` (9 highlights from the 2026-12-13 morning snapshot; note one post-snapshot edit already present in `sase_blog_contents.md`: `Google, ` added before `Netflix, and Facebook` on line 161)

---

## Executive Summary

Across the 9 comments in `sase_blog_contents_261213.md`, I recommend:

- **3 Approved:** Comment 1 (`*us*`), Comment 2 (cut `, though`), Comment 9 (move the closing Software Engineer pride line to the end of §6).
- **2 Modified:** Comment 4 (`June 2026` → `May 2026` with a corrected `[^self]` footnote counting both `AGENT=` and `SASE_AGENT=` since `2026-05-24`, rather than `June 2026` or `March 2026`), and Comment 8 (adopt the `"Thanks for reading!"` closing paragraph verbatim, while rewriting the issue/PR expectation sentence to drop `"ASAP"`, slash notation, and repeated `"open"`).
- **4 Rejected:** Comment 3 (keep the Anthropic Scion example in the body—it is the sole concrete proof backing `"building it still takes Software Engineers"`), Comment 5 (keep `"building the next SASE"` instead of `"was built to support RSI"`, which kills the aphorism and contradicts the post's opening admission), Comment 6 (keep `: knowing your users, your product, and your market`—deleting it breaks the logical bridge to `"product management"`), and Comment 7 (do not prepend `"Besides, "`—it attaches awkwardly to the wrong sentence and sounds defensive).

My independent proofread and primary-source verification surfaced **three objective items** the planner should address alongside the approved/modified comments:

1. **Commit-provenance bug in `June 2026` / `[^self]`:** `2026-06-27` was merely when commit `d6711811f2` added the `SASE_` prefix to pre-existing `AGENT=` tags. Unprefixed `AGENT=` tags began on `2026-05-24` (`5998fc2434`), yielding **9,832 / 10,288 commits (95.6%)** with `AGENT=` or `SASE_AGENT=` through `db1149c40e` (and **757 / 760 = 99.6%** since `2026-11-01`).
2. **Broken logged-out contact route on `github.com/bbugyi200`:** Live verification on 2026-12-13 confirmed that GitHub hides the profile `email` field from unauthenticated visitors (`api.github.com/users/bbugyi200` returns `"email": null` and the logged-out HTML contains no email address or `mailto:` link, even though authenticated `gh api` shows `bryanbugyi34@gmail.com`). Any recruiter, founder, or reader who isn't signed into GitHub will hit a dead end unless the email/contact info is exposed in the GitHub bio/README or linked directly.
3. **Triggered repetition from approving Comment 9:** Moving `"I'm still proud to call myself a Software Engineer..."` immediately beneath §6¶5 puts `(I'm still an engineer! 🎉)` and `I'm still proud to call myself a Software Engineer` two short sentences apart. Tightening the parenthetical to `(still an engineer! 🎉)` eliminates the echo cleanly without losing the joke.

All 7 external/GitHub URLs, all direct quotes (Harjot Gill, Anthropic Scion, Kent Beck / Rev. Jesse Jackson), and all timestamps verified cleanly against primary sources.

---

## Summary of Verdicts on Friend's Comments

| # | Highlight Anchor | Page | Highlighted Text | Friend's Comment | Verdict | Planner Action |
|---|---|---|---|---|---|---|
| 1 | `^h-bd009e335aad` | p. 3 | `us` (`need us`) | Emphasize? | **APPROVE** | Change `need us` → `need *us*`. |
| 2 | `^h-ae3c457c55da` | p. 3 | `, though` (`silver lining, though:`) | Remove this? | **APPROVE** | Change `There's a silver lining, though:` → `There's a silver lining:`. |
| 3 | `^h-c22c1db6d3e2` | pp. 3–4 | `The seven people who built Anthropic's in-house replacement for git ... tell Claude "no".` | Should this be a footnote / reference note at the bottom? | **REJECT** | Keep in body text (§6¶3). |
| 4 | `^h-6967e61c8ce0` | p. 4 | `June 2026` | Fact-check? Thought March or April; maybe wasn't using `SASE_<KEY>=<VALUE>` tags (don't mention in blog, just update month if appropriate). | **MODIFY** | Update prose `June 2026` → `May 2026` and update `[^self]` to count both `AGENT=` and `SASE_AGENT=` from `2026-05-24` (`5998fc2434..db1149c40e`). (See April option below.) |
| 5 | `^h-9e016588a82b` | p. 4 | `Taken further, that's really what SASE is for: building the next SASE (RSI =` | Replace with `"Taken further, SASE was built to support RSI ("`? | **REJECT** | Keep current wording. |
| 6 | `^h-65670bdb8822` | p. 4 | `: knowing your users, your product, and your market` | Delete this text? | **REJECT** | Keep it; it is required for the `"product management"` payoff in the next sentence. |
| 7 | `^h-7b350be5a12e` | p. 5 | `I'm` (`I'm running too low...`) | Prepend this sentence with `"Besides, "`? | **REJECT** | Keep opening directly on `I'm running too low...`. |
| 8 | `^h-4fb7fd19b159` | p. 5 | `And if this post rang true ... (my email is on my GitHub profile).` | (a) Say I'll try to respond to open issues / PRs ASAP, but cannot commit to a timeline? (b) Last paragraph starts with `"Thanks for reading!"` + highlighted text (`And if` → `If`)? | **MODIFY** | **Approve (b)** verbatim as §7's final paragraph. **Modify (a)** to: `I'll respond to issues and PRs as I can, though I can't promise a timeline.` |
| 9 | `^h-7330ec9ce81b` | p. 5 | `I'm still proud to call myself a Software Engineer, and I'll be just as proud of whatever they call us next.` | Move this to the end of the previous section? | **APPROVE** | Move to the end of §6 as a standalone closing paragraph, and tighten §6¶5 `(I'm still an engineer! 🎉)` → `(still an engineer! 🎉)`. |

---

## Comment-by-Comment Adjudication

### Comment 1 (`^h-bd009e335aad`, Page 3) — **APPROVE**
- **Context:** `Talking to users was never one of those jobs (a good PM was always doing it too). But the work that used to need us is turning into parts of the factory.`
- **Friend's comment:** `Emphasize?`
- **Rationale:** The previous sentence explicitly brings PMs into the comparison. Putting italic stress on `*us*` lands the spoken contrast (`a good PM` vs. `*us*`, Software Engineers) immediately on first read. There are no other italics anywhere in §6's body paragraphs, so `*us*` will not visually crowd the prose.
- **Edit:** `need us` → `need *us*`.

### Comment 2 (`^h-ae3c457c55da`, Page 3) — **APPROVE**
- **Context:** `There's a silver lining, though: the job we have left is a big one.`
- **Friend's comment:** `Remove this?`
- **Rationale:** `"silver lining"` already encodes the concessive turn away from the `"somewhat depressing conclusion"` of ¶1–¶2. Removing `, though` eliminates a redundant filler word and avoids the choppy `, though:` double-stop punctuation, leaving a punchier opener: `There's a silver lining: the job we have left is a big one.`
- **Edit:** Remove `, though`.

### Comment 3 (`^h-c22c1db6d3e2`, Pages 3–4) — **REJECT**
- **Context:** `Small teams are about to need the kind of tooling that companies like Google, Netflix, and Facebook once built for thousands of engineers,[^scale] and building it still takes Software Engineers. The seven people who [built Anthropic's in-house replacement for git](https://www.anthropic.com/research/redesigning-source-control) in five months say that Claude writes better code than they do, but it was still their job to understand the whole system and, very often, to tell Claude "no".`
- **Friend's comment:** `Should this be a footnote / reference note at the bottom?`
- **Rationale:** Keep this sentence in the body. Right after `"...and building it still takes Software Engineers"`, every skeptical reader's immediate objection is: *"Wait—you just said agents write the code; why wouldn't agents build that tooling too?"* The Anthropic Scion example is the **only concrete, load-bearing proof** in §6 answering that objection, and it is also the single most memorable, grounded detail in the section. Demoting it to a footnote leaves `"building it still takes Software Engineers"` as an unsupported assertion for readers who do not jump down to footnotes.
- **Note on why it may have felt footnote-like:** It follows immediately after `[^scale]` (which links to the same Anthropic article), so the transition feels slightly abrupt. Keep it in the body; if anything feels slightly detached, `[^scale]` is still fine linking the URL for readers scanning footnotes directly.

### Comment 4 (`^h-6967e61c8ce0`, Page 4) — **MODIFY**
- **Context:** `SASE already does a small version of this: nearly every commit it has received since June 2026 was made by an agent that SASE launched.[^self]`
- **Friend's comment:** `Can you fact-check this? I thought it was more like March or April? Maybe I wasn’t using SASE_<KEY>=<VALUE> commit tags at the time though (don’t mention any of this in the blog, just update the month if appropriate).`
- **Forensic fact-check (measured against `sase` repo `HEAD = db1149c40e`, 2026-12-13, 17,429 total commits since 2026-02-14):**
  - **Why `June 2026` is wrong:** `2026-06-27` was NOT when SASE began self-hosting or even when agent commit tags began. Commit `d6711811f2` (`feat(commit)!: prefix SASE commit footer tags with SASE_`, 2026-06-27) merely renamed the pre-existing `AGENT=` footer to `SASE_AGENT=`. The previous `[^self]` measurement grepped only `SASE_AGENT=`, artificially clipping off more than a month of tagged agent commits.
  - **When per-commit agent tags actually started:** Commit `5998fc2434` (`feat: add runtime commit provenance tags`, 2026-05-24) introduced `AGENT=` and `MACHINE=` trailers. On the very next active day (`2026-05-26`), **62 of 63 commits (98.4%)** immediately carried `AGENT=`, proving self-hosting was already running near ~100% before tags existed. Across `5998fc2434..db1149c40e` (**since 2026-05-24**):
    - **9,832 of 10,288 commits (95.6%)** carry `AGENT=` or `SASE_AGENT=`.
    - **10,032 of 10,288 commits (97.5%)** carry any SASE footer tag (`AGENT`/`SASE_AGENT`/`TYPE`/`SASE_TYPE`/`PLAN`/`SASE_PLAN`).
    - Since **2026-11-01**: **757 of 760 commits (99.6%)** carry `SASE_AGENT=` (the 3 unmarked commits are all `0.19.0` release-automation commits on 2026-11-11).
  - **What happened in March and April 2026 (before `AGENT=` existed):**

| Period (calendar dates) | Commits | `AGENT=` / `SASE_AGENT=` | Any SASE footer (`AGENT`/`TYPE`/`PLAN`) | Explicit SDD / `PLAN=` / bead ID in subject | Evidence summary |
|---|---:|---:|---:|---:|---|
| 2026-02-14 .. 02-28 | 769 | 0 (0.0%) | 0 (0.0%) | 194 (25.2%) | Initial `gai → sase` migration; `#gh`/`#git` added Feb 16–23. |
| 2026-03-01 .. 03-15 | 472 | 0 (0.0%) | 0 (0.0%) | 33 (7.0%) | Manual branches still present (`Merge ... into banana`/`vision` on Mar 14); **not** yet "nearly every commit". |
| 2026-03-16 .. 03-23 | 588 | 0 (0.0%) | 25 (4.3%) | 99 (16.8%) | `/sase_plan` (Mar 15), SDD auto-commits (Mar 16–17), `PLAN=` footers (Mar 19) land—ramp-up week. |
| 2026-03-24 .. 03-31 | 599 | 0 (0.0%) | 164 (27.4%) | 317 (52.9%) | VCS-agnostic `sase commit` dispatch + commit skills land Mar 24 (`84f0c4149e`); sharp jump in SDD/`PLAN=`. |
| **2026-04-01 .. 04-15** | **500** | 0 (0.0%) | 165 (33.0%) | **360 (72.0%)** | Explicit SDD/`PLAN=`/bead share surpasses May–June's 61.8%, though a handful of short manual `AGENTS.md` tweaks still appear (e.g., Apr 12). |
| **2026-04-16 .. 04-30** | **1,142** | 0 (0.0%) | 290 (25.4%) | **821 (71.9%)** | Only 4.8% short/no-body commits (mostly `close bead`); functionally self-hosting. |
| **2026-05-01 .. 05-23** | **3,036** | 0 (0.0%) | 558 (18.4%) | **1,870 (61.6%)** | Same structural signature as May 25–Jun 26 (61.8%), right before `AGENT=` tags turn on. |
| **2026-05-25 .. 06-26** | **1,902** | **1,776 (93.4%)** | **1,840 (96.7%)** | **1,176 (61.8%)** | Ground-truth `AGENT=` proves ~93–97% SASE authorship at the exact same ~62% SDD/`PLAN=`/bead rate. |
| **2026-06-27 .. 12-13** | **8,363** | **8,038 (96.1%)** | **8,173 (97.7%)** | 2,858 (34.2%) | `SASE_AGENT=` prefix begins (`d6711811f2`). |
| **2026-11-01 .. 12-13** | **760** | **757 (99.6%)** | **757 (99.6%)** | 49 (6.4%) | Only 3 unmarked commits (all `0.19.0` release commits). |

- **Editorial recommendation (why **MODIFY** to `May 2026`):**
  - **Definitely do not use March 2026:** Early March (Mar 1–15) had only 7.0% bead markers, zero SDD/`PLAN=` commits, and manual feature-branch merges; self-hosting only ramped up after Mar 24.
  - **Recommended default: `May 2026` + updated `[^self]`.** Updating the body from `June 2026` to **`May 2026`** and updating `[^self]` to count both `AGENT=` and `SASE_AGENT=` from `2026-05-24` (`5998fc2434..db1149c40e`: 9,832 of 10,288 commits, 96%) fixes the `SASE_`-prefix oversight, honors `"don't mention any of this in the blog"` (no tag-history explanation needed in prose), and keeps the public claim **100% reproducible by any reader inspecting `git log`** with zero date mismatch between body and footnote.
  - **Acceptable alternative if Bryan prefers the lived transition date:** `April 2026` is strongly supported by the 71.9% explicit SDD/`PLAN=`/bead rate (higher than the verified 93–97% May–June baseline), **provided** Bryan is comfortable with `[^self]` noting that per-commit `AGENT=`/`SASE_AGENT=` provenance markers began on `2026-05-24`. Because the reviewer explicitly asked not to explain commit-tag history in the blog, **`May 2026`** is the cleanest, most bulletproof choice for the planner.
- **Edit:**
  - Body: `since June 2026` → `since May 2026`.
  - Footnote `[^self]`: ``TODO: Re-derive on publish day! Last measured 2026-12-13 at sase revision `db1149c40e`: 9,832 of the 10,288 commits since 2026-05-24 (96%) carry an `AGENT=` or `SASE_AGENT=` marker, including 757 of the 760 since 2026-11-01. The markers record agent provenance, not the absence of human direction.``

### Comment 5 (`^h-9e016588a82b`, Page 4) — **REJECT**
- **Context:** `Taken further, that's really what SASE is for: building the next SASE (RSI = Recursive SASE Improvement 😄).`
- **Friend's comment:** `Replace with “Taken further, SASE was built to support RSI (“?` (yielding: `Taken further, SASE was built to support RSI (Recursive SASE Improvement 😄).`)
- **Rationale:** Reject on four independent grounds:
  1. **Destroys the plain-English aphorism:** `"building the next SASE"` directly mirrors `"each factory's most important product being a slightly better factory"` two sentences earlier and sets up `"Follow that chain far enough"` in ¶5. Replacing it with `"support RSI"` deletes the concrete image.
  2. **Contradicts the post's opening paragraph:** Line 10 explicitly admits SASE did *not* spawn from a grand vision—it grew out of pride and became a prototype gone wild. Past-tense `"SASE was built to support RSI"` rewrites that origin story into a premeditated grand plan, whereas present-tense `"that's really what SASE is for"` honestly describes what it has turned into.
  3. **Promotes a cheeky pun acronym into the main clause:** Reading `"support RSI"` before the parenthetical triggers either *"Repetitive Strain Injury"* or AI-takeoff *"Recursive Self-Improvement"* (which the record's own cue card warns readers will misread as a FOOM/singularity claim). Keeping `(RSI = Recursive SASE Improvement 😄)` in the parenthetical preserves it clearly as a self-aware joke after a grounded engineering statement.
  4. **Weaker verb:** `"was built to support [acronym]"` sounds flat and bureaucratic next to `"building the next SASE"`.
- **Edit:** None (keep current sentence).

### Comment 6 (`^h-65670bdb8822`, Page 4) — **REJECT**
- **Context:** `Once it exists, the only expertise that keeps its value may be the domain knowledge encoded in the plugins that hook into it: knowing your users, your product, and your market. That sounds a lot more like product management than engineering to me.`
- **Friend's comment:** `Delete this text?` (referring to `: knowing your users, your product, and your market`)
- **Rationale:** Deleting this clause breaks the logical hinge of the paragraph. On its own, `"domain knowledge encoded in the plugins that hook into it"` does **not** sound like product management—in finance, medicine, compilers, or aerospace, "domain knowledge" sounds like technical or subject-matter expertise, and "encoded in plugins" sounds like engineering. A skeptical reader will immediately reject `"That sounds a lot more like product management than engineering to me."` The concrete tricolon `: knowing your users, your product, and your market` is what narrows "domain knowledge" specifically to product work and earns the next sentence (and the transition to `"Product Engineer"`).
- **Edit:** None (keep `: knowing your users, your product, and your market`).

### Comment 7 (`^h-7b350be5a12e`, Page 5) — **REJECT**
- **Context:**
  > `...I've spent the last year shaking this tree, and SASE still isn't jelly. But this post was never about SASE being ready. It was about the interesting things that fell out of the tree.`
  >
  > `I'm running too low on time, money, and tokens to keep working on SASE at the pace I have been.`
- **Friend's comment:** `Prepend this sentense with “Besides, “?`
- **Rationale:** `"Besides,"` signals *"an additional reason supporting the claim just made."* Here, the immediately preceding sentence is `"It was about the interesting things that fell out of the tree."`—running low on time, money, and tokens is not a reason for what the post was about; it reaches clumsily back two sentences to `"SASE still isn't jelly"`. Worse, `"Besides, I'm running too low..."` adds a slightly defensive, excuse-making flavor (*"I didn't want to make jelly anyway—besides, I'm broke"*) to what is currently a candid, dignified status update. The paragraph break already transitions cleanly from the reflective metaphor (¶1) to practical next steps (¶2).
- **Edit:** None (keep opening directly on `I'm running too low...`).

### Comment 8 (`^h-4fb7fd19b159`, Page 5) — **MODIFY**
- **Context:** `If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose). And if this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on [my GitHub profile](https://github.com/bbugyi200)).`
- **Friend's comment (two bullets):**
  - **(a)** `Say that I will try to respond to open issues / PRs ASAP, but cannot commit to a timeline?`
  - **(b)** `Last paragraph should start with “Thanks for reading!” and then the next sentence should be this (the highlighted) text (with “And if” replaced with “If”)?`
- **Rationale:**
  - **Bullet (b) — APPROVE verbatim:** Splitting the job ask out of the maintenance/issues paragraph separates two different audiences (SASE users vs. hiring managers/founders), gives the post a warm human sign-off (`Thanks for reading!`), and makes the introduction ask the unmistakable closer—especially once Comment 9 moves the Software Engineer pride line up to §6.
  - **Bullet (a) — MODIFY wording:** Setting honest maintenance expectations while starting a job search is a good call, and aligns with avoiding SLA promises. However, the raw wording has three small snags: (1) `"ASAP"` contradicts `"cannot commit to a timeline"` and introduces corporate jargon into a plainspoken conclusion; (2) `"open issues / PRs"` repeats `"open"` right after `[open an issue]` and uses slash punctuation in narrative prose; and (3) `"cannot"` is stiffer than the contractions used everywhere else in §7 (`I'm`, `it's`, `I'd`, `I'll`). Tightening to `"I'll respond to issues and PRs as I can, though I can't promise a timeline."` keeps the exact intent in Bryan's voice without promising urgency.
- **Edit:**
  - End of §7¶2: `If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose). I'll respond to issues and PRs as I can, though I can't promise a timeline.`
  - New §7¶3 (final paragraph of post): `Thanks for reading! If this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on [my GitHub profile](https://github.com/bbugyi200)).`

### Comment 9 (`^h-7330ec9ce81b`, Page 5) — **APPROVE** (with companion de-duplication in §6¶5)
- **Context:** `I'm still proud to call myself a Software Engineer, and I'll be just as proud of whatever they call us next.`
- **Friend's comment:** `Move this to the end of the previous section?`
- **Rationale:** Moving this line to the end of §6 (as its own standalone one-sentence closing paragraph) is a clear structural win for both sections:
  1. **Fixes the antecedent distance:** `"whatever they call us next"` now lands directly after `"the industry seems to have taken a liking to the title 'Product Engineer'... I bet it sticks."` instead of 200 words and a section header later.
  2. **Closes §6's emotional arc cleanly:** §6 opens with `"a somewhat depressing conclusion"` about Software Engineers' future and now closes with an undefeated callback to the post's opening line (`"I've always been proud to call myself a Software Engineer"`).
  3. **Eliminates tonal whiplash in §7:** Currently, §7 swings from tree-shaker reflection → job search/GitHub email → sudden philosophical mic-drop. Moving this line to §6 lets §7 flow naturally from reflection → status/issues → `"Thanks for reading!"` + job ask (paired with Comment 8b).
- **Companion objective polish triggered by this move:** Placing `I'm still proud to call myself a Software Engineer...` right below `(I'm still an engineer! 🎉). I bet it sticks.` echoes `"I'm still ... [E/e]ngineer"` across two nearly adjacent lines. Trimming the parenthetical in §6¶5 from `(I'm still an engineer! 🎉)` to **`(still an engineer! 🎉)`** preserves the exact joke while letting `"I'm still proud..."` hit with fresh force.
- **Edit:** Move line 181 to the end of §6 (after §6¶5, separated by a blank line, before the `[^gill]`/`[^scale]`/`[^self]` footnotes) and tighten `(I'm still an engineer! 🎉)` → `(still an engineer! 🎉)`.

---

## Independent Proofread & Primary-Source Fact-Check

### A. Objective Improvements (Planner Should Implement)

1. **Fix `[^self]` cutoff and marker regex (`2026-05-24`, `AGENT=` + `SASE_AGENT=`):**
   - Replace the artificially late `2026-06-27` / `SASE_AGENT=`-only count with the true runtime provenance-tag window (`5998fc2434..db1149c40e`, since `2026-05-24`): **9,832 of 10,288 commits (96%)** carry `AGENT=` or `SASE_AGENT=`, including **757 of 760** since `2026-11-01`. Keep the `TODO: Re-derive on publish day!` reminder.
2. **De-duplicate `"I'm still"` at the end of §6 (caused by Comment 9):**
   - Change `(I'm still an engineer! 🎉)` → `(still an engineer! 🎉)` in §6¶5 so it does not echo `I'm still proud to call myself a Software Engineer` two short sentences later.
3. **Critical UX defect on `my email is on [my GitHub profile](https://github.com/bbugyi200)`:**
   - Verified live on 2026-12-13:
     - Authenticated `gh api users/bbugyi200` returns `"email": "bryanbugyi34@gmail.com"`.
     - **Unauthenticated** `curl https://api.github.com/users/bbugyi200` returns `"email": null`, and the logged-out HTML of `https://github.com/bbugyi200` contains **zero email addresses and zero `mailto:` links** (GitHub hides the profile Email field from anyone not signed into GitHub).
   - **Impact:** Any recruiter, founder, or reader viewing the post on mobile or in a logged-out browser who clicks `my GitHub profile` to make an introduction will find **no email address**.
   - **Recommended planner action:** Either (a) keep the prose and add a `TODO` / publish-checklist task to put the email address (or a contact link) directly in the `bbugyi200` GitHub profile bio or a `bbugyi200/bbugyi200` profile README before publishing, or (b) replace the parenthetical with a directly visible contact route (e.g., `mailto:` or a public contact page on `sase.sh`) alongside or instead of the GitHub profile link. Do not ship the post with the current GitHub profile setup unchanged.

### B. Full Fact, Quote, and Link Verification Audit

Every factual claim, quote, timestamp, and URL in §§6–7 was verified directly against primary sources on 2026-12-13:

| Item | Location | Verification Result | Notes |
|---|---|---|---|
| `"After about a year of building SASE"` | §6¶1 | ✅ Verified | `sase` repo began 2026-02-14 after `gai`; target publish date is 2027-01-12 (~11 months of `sase` + earlier `gai`). |
| Harjot Gill episode URL & date (`2026-11-18`) | `[^gill]` | ✅ HTTP 200 & Verified | `https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews`; episode published 2026-11-18. |
| Gill quote & timestamp (`25:15`: `"human code review is dead, but the human review is not dead."`) | `[^gill]` | ✅ Verified | Matches transcript (`25:15`, line 424 of `software_factories_and_code_reviews_with_harjot_gill` source). Body's `"plans and outputs"` is framed as Bryan's observation rather than attributed to Gill, so no misattribution. |
| Gill scale quote & timestamp (`18:44`: `"is something that small teams are going to need now with AI."`) | `[^scale]` | ✅ Verified | Verbatim match at `18:44` (transcript line 358). |
| Post-snapshot addition of `Google, ` before `Netflix, and Facebook` | §6¶3 vs `[^scale]` | ✅ Verified | Body says `"companies like Google, Netflix, and Facebook"`; `[^scale]` accurately quotes Gill (`Netflix and Facebook`), while Anthropic's post (p. 5) explicitly cites **Google's Piper** and Meta's Sapling. No misattribution. |
| Anthropic Scion URL (`https://www.anthropic.com/research/redesigning-source-control`) | §6¶3 & `[^scale]` | ✅ HTTP 200 (canonical) | `/engineering/redesigning-source-control` redirects to `/research/redesigning-source-control`; draft already uses the canonical live URL. |
| Anthropic Scion facts (`seven people`, `five months`, `"better code than they do"`, `tell Claude "no"`, `"six to 12 months"`) | §6¶3 & `[^scale]` | ✅ Verified | Verified directly against `~/bob/lib/blogs/redesigning_source_control.pdf` pp. 12–13 and p. 16 (including Anthropic's exact `"six to 12 months"` numeral style). |
| `"since June 2026"` & `[^self]` counts | §6¶4 & `[^self]` | ❌ **Stale/incomplete cutoff** | Missed unprefixed `AGENT=` tags starting `2026-05-24` (`5998fc2434`). Fixed by Comment 4 modification above. |
| `"the master factory"` undefined in §6 | §6¶4–5 | ⚠️ Publish dependency | Deliberately owned by the Introduction (`^define-master-factory` in `~/bob/sase_blog_v1_draft.md`); confirm the intro defines `"master factory"` and mentions **plugins** before publishing. |
| `"the late Reverend Jesse Jackson"` | §7¶1 | ✅ Verified | Rev. Jesse Jackson died 2026-02-17; Beck himself uses `"the late Reverend Jesse Jackson"` in *Still Burning* S1E1 (2026-03-25). |
| Beck / Jackson quote & links (`Still Burning` 37:14–37:20, transcript URL, `Pragmatic Engineer` 2:22:33) | §7¶1 & `[^jackson]` | ✅ All 3 URLs HTTP 200 | Verified live URLs and prior attribution check (`tree_shaker_quote_attribution`). |
| Issue chooser link (`https://github.com/sase-org/sase/issues/new/choose`) | §7¶2 | ✅ Verified | `sase-org/sase` is public with `has_issues: true`; `.github/ISSUE_TEMPLATE/` contains `1-bug.yml`, `2-feature.yml`, `3-question.yml`, `config.yml`. (Logged-out curl redirects to GitHub login, which is standard GitHub behavior for `/issues/new/choose`.) |
| GitHub profile email (`https://github.com/bbugyi200`) | §7¶2 (→ §7¶3) | ❌ **Hidden when logged out** | URL returns HTTP 200, but GitHub strips the email field for unauthenticated visitors. See Objective Improvement #3 above. |

### C. Mechanics, Punctuation, and Style Check (Verified Clean — No Changes Needed)

- **Quotation punctuation:** Consistently uses technical/logical punctuation throughout §§6–7—periods/commas outside short scare quotes and titles (`By "only",`, `tell Claude "no".`, `title "Product Engineer".`) and inside full-sentence or clause quotations (`"I'm a tree shaker, not a jelly maker."`, `[^gill]`, `[^scale]`).
- **Dashes:** Consistently uses spaced em-dashes (` — `) in prose (lines 159, 179) and an unspaced en-dash (`37:14–37:20`) for the numeric timestamp range in `[^jackson]`.
- **Spelling & hyphenation:** `towards` is consistent across both occurrences (§6¶2, §7¶2); `line by line` is correctly unhyphenated as an adverbial phrase; `one-person` and `in-house` are correctly hyphenated as compound modifiers; `SASE` is consistently uppercase in all body prose across §§6–7 (lowercase `sase` appears only in `[^self]` for the repo name).
- **Role-title capitalization:** `Software Engineer(s)`, `Product Manager`, and `Product Engineer` are capitalized consistently across the Intro, §6, and §7.
- **Footnote hygiene:** All four footnote references (`[^gill]`, `[^scale]`, `[^self]`, `[^jackson]`) are placed cleanly after terminal punctuation/commas and match their definitions 1-to-1 with no orphans.

### D. Optional Judgment Notes (Not Required for Planner)

- **Capital `B` after colon in §6¶1** (`I think it's more than that: **Building the software factory may be the ONLY job we have left.**`): Acceptable American style for a formal standalone thesis after a colon (even though lines 161 and 163 lowercase after colons); worth leaving as-is since bold + capital `B` gives the thesis deliberate visual punch.
- **`May 2026` vs. `April 2026` in §6¶4:** The planner should default to **`May 2026`** so prose and `[^self]` agree without explaining commit-tag history. If Bryan personally prefers `"April 2026"` to reflect when self-hosting operationally took hold (~72% SDD/`PLAN=`/bead rate), `[^self]` should explicitly note that per-commit agent tags began on `2026-05-24`.

---

## Drop-In Revised Text for Sections 6 & 7

*(Preserves all Obsidian zettel links `→ [[sase_blog_zettel/...]]` untouched below each section.)*

```markdown
## 6. What's left for Software Engineers?

After about a year of building SASE, I've come to a somewhat depressing conclusion. It is not enough to say that understanding how to build software factories is crucial for modern Software Engineers. I think it's more than that: **Building the software factory may be the ONLY job we have left.**

By "only", I mean the jobs a Software Engineer was once uniquely needed for — the ones a Product Manager was traditionally never assigned. Writing the code. Reviewing it. Debugging it. Shepherding it into production. Talking to users was never one of those jobs (a good PM was always doing it too). But the work that used to need *us* is turning into parts of the factory. Code review, for example, is already drifting away from reading diffs line by line and towards checking plans and outputs.[^gill]

There's a silver lining: the job we have left is a big one. The first thing building a factory taught me is how fast it can outgrow you. When agents write the code, even a one-person project runs into monorepo problems in months. Small teams are about to need the kind of tooling that companies like Google, Netflix, and Facebook once built for thousands of engineers,[^scale] and building it still takes Software Engineers. The seven people who [built Anthropic's in-house replacement for git](https://www.anthropic.com/research/redesigning-source-control) in five months say that Claude writes better code than they do, but it was still their job to understand the whole system and, very often, to tell Claude "no".

So where does this end? I don't think anyone sits down and designs the master factory. I think it gets bootstrapped, the way a compiler eventually compiles itself, with each factory's most important product being a slightly better factory. SASE already does a small version of this: nearly every commit it has received since May 2026 was made by an agent that SASE launched.[^self] Taken further, that's really what SASE is for: building the next SASE (RSI = Recursive SASE Improvement 😄).

Follow that chain far enough and you reach the master factory. Once it exists, the only expertise that keeps its value may be the domain knowledge encoded in the plugins that hook into it: knowing your users, your product, and your market. That sounds a lot more like product management than engineering to me. But we're not there yet. Until then, the industry seems to have taken a liking to the title "Product Engineer". That feels honest enough from my perspective, while keeping my ego intact (still an engineer! 🎉). I bet it sticks.

I'm still proud to call myself a Software Engineer, and I'll be just as proud of whatever they call us next.

[^gill]: Harjot Gill, CEO of CodeRabbit (an AI code-review company), on _The Pragmatic Engineer_: [Software factories and code reviews](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews) (2026-11-18). His short version (around 25:15): "human code review is dead, but the human review is not dead."
[^scale]: Harjot Gill again, around 18:44 in the same episode: the tooling Netflix and Facebook needed to ship at scale "is something that small teams are going to need now with AI." [Anthropic's source control team](https://www.anthropic.com/research/redesigning-source-control) agrees: "we anticipate that this class of problems will become more commonplace over the next six to 12 months."
[^self]: TODO: Re-derive on publish day! Last measured 2026-12-13 at sase revision `db1149c40e`: 9,832 of the 10,288 commits since 2026-05-24 (96%) carry an `AGENT=` or `SASE_AGENT=` marker, including 757 of the 760 since 2026-11-01. The markers record agent provenance, not the absence of human direction.

→ [[sase_blog_zettel/swes_only_build_factories_now|SWEs Only Build Factories Now]]
  → [[sase_blog_zettel/monorepo_tools_are_trending|Monorepo Tools are Trending]]
  → [[sase_blog_zettel/recursive_sase_improvement|Recursive SASE Improvement]]

## 7. Conclusion

Kent Beck likes to describe himself with a line he borrowed from the late Reverend Jesse Jackson: "I'm a tree shaker, not a jelly maker."[^jackson] Some people knock the fruit loose; others turn it into something that keeps. I've spent the last year shaking this tree, and SASE still isn't jelly. But this post was never about SASE being ready. It was about the interesting things that fell out of the tree.

I'm running too low on time, money, and tokens to keep working on SASE at the pace I have been. To be clear, I'm not winding it down — it's still how I write software every day — but a week or two after this post goes up, most of my time will shift towards my job search. If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose). I'll respond to issues and PRs as I can, though I can't promise a timeline.

Thanks for reading! If this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on [my GitHub profile](https://github.com/bbugyi200)).

[^jackson]: Beck credits Jackson when he repeats the line: at 37:14–37:20 of [_Still Burning_ S1E1 "Nobody Knows"](https://stillburningpodcast.com/episodes/nobody-knows.html) ([publisher transcript](https://share.transistor.fm/s/32f34c78/transcript.txt)) and around 2:22:33 of [_The Pragmatic Engineer_](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software).

→ [[sase_blog_zettel/tree_shaker_not_a_jelly_maker|Tree Shaker Not a Jelly Maker]]

→ [[sase_blog_zettel/out_of_tokens|Out of Tokens]]
```

---

## Planner Implementation Checklist

1. Apply the drop-in updates to `## 6. What's left for Software Engineers?` and `## 7. Conclusion` in `~/bob/sase_blog_contents.md` (implementing Comments 1, 2, 4 [modified], 8 [modified], 9, plus the `(still an engineer! 🎉)` de-duplication and corrected `[^self]` footnote; leaving Comments 3, 5, 6, and 7 unapplied).
2. Add or track a pre-publish check for `https://github.com/bbugyi200`: make Bryan's contact email visible to **logged-out** visitors (e.g., in the GitHub bio or profile README) or update the closing parenthetical to a directly visible contact route.
3. Keep the existing `TODO: Re-derive on publish day!` reminder on `[^self]` (updating both `AGENT=` and `SASE_AGENT=` counts on publish day) and ensure `^define-master-factory` lands in the Introduction (mentioning plugins) before publishing.
