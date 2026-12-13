# Independent final-sections review of “Why I built SASE” — cdx

Researcher: **cdx**  
Reviewed: **2026-12-13**  
Scope: **“What's left for Software Engineers?” and “Conclusion” only**

## Recommendation

Implement the decisions below: **3 approve, 4 modify, 2 reject**, covering all **9 annotations**. Annotation 8 contains two requests, which are decided separately. Also implement the bounded factual and clarity corrections in the independent proofreading pass. Preserve the author's provocative thesis, humor, and personal voice; the available evidence does not justify replacing his essay with a generic prediction about AI employment.

The most consequential finding is that **“June 2026” can safely become “late May 2026.”** Earlier provenance used `AGENT=`, not `SASE_AGENT=`. Counting both formats establishes approximately 95% agent-associated commits from May 24 onward. March or April is plausible but not established by the evidence examined. Do not present May as the date self-development began.

This is a research report for the planner, not an edit to the vault. Neither input was modified. No other researcher's report, transcript, summary, or findings were consulted.

## Inputs and evidence boundaries

- Draft: `~/bob/sase_blog_contents.md`, particularly lines 155–185. SHA-256: `e500e20e41becceaf098551ccddad453b5b04a175f2a7d42c9a12af6be90f444`.
- Friend's review: `~/bob/ref/notes/sase_blog_contents_261213.md`, read through `bob ref show … -c -f markdown`: nine highlights and nine comments, annotation snapshot `2026-12-13T19:02:25Z`. SHA-256: `4968ad23fcce726c500f35417d6597b993b630496364a0e0c259d12c7c8c2266`.
- SASE history: full, non-shallow checkout at `db1149c40ec7dda5f79c6edeb64a5bca9f18ee9e`; also reproduced the draft's older measurement at `bb33511081`.
- External evidence: the articles and transcripts already cited by the draft, checked independently, plus a source confirming the description of Jesse Jackson as deceased.
- The SASE decisions roster was reviewed. No architectural decision governs these editorial choices; this report recommends no product or workflow behavior changes.

Line numbers identify this draft snapshot. The planner should locate passages by their quoted text if the file changes.

## Decisions on every annotation

| ID | Friend's highlighted text and request | Decision | Planner instruction and rationale |
| --- | --- | --- | --- |
| F1 | “us” — “Emphasize?” | **Approve** | Change only the relevant occurrence to `*us*`: “But the work that used to need *us* is turning into parts of the factory.” Italics make the distinction between the work and the people clear without adding another bold assertion. |
| F2 | “, though” — remove? | **Approve** | Use “There's a silver lining: the job we have left is a big one.” The transition is already supplied by “silver lining.” This is a small stylistic improvement, not a grammar correction. |
| F3 | Entire Anthropic example — move to a footnote/reference note? | **Modify** | Move the team-size and elapsed-time detail to a new `[^scion]` footnote, but keep one short body sentence about the continuing human engineering role. Moving everything would remove useful support for the paragraph's conclusion. Exact wording appears below. |
| F4 | “June 2026” — verify whether March/April is more accurate; keep the investigation out of the blog | **Modify** | Replace with **“late May 2026.”** This is the earliest sustained interval supported by the commit provenance examined. Do not substitute March or April, and do not claim May was the beginning. Update `[^self]` to count both historical formats. Keep the tag-history investigation in this report, not the published prose. |
| F5 | Replace “Taken further, that's really what SASE is for: building the next SASE (RSI =” with “Taken further, SASE was built to support RSI (” | **Modify** | Use: “Taken further, that's what I want SASE to support: RSI (Recursive SASE Improvement 😄).” It keeps the joke and improves the sentence, without inventing a founding intention that conflicts with the introduction's account of the project emerging from pride rather than a grand vision. |
| F6 | Delete “: knowing your users, your product, and your market” | **Reject** | Keep the explanation. It makes “domain knowledge” concrete and explains why the next sentence compares the work with product management. Deletion would leave a more abstract claim with a less intelligible transition. This list illustrates the author's argument; it need not purport to exhaust all domain expertise. |
| F7 | Prepend “Besides,” to “I'm running too low on time, money, and tokens…” | **Reject** | Keep the direct opening. The resource constraint is a clear new topic and does not need a connective. “Besides” makes it sound like an additional excuse for SASE's unfinished state, rather than a straightforward statement of availability. |
| F8 | Add a response expectation for issues/PRs; make the final paragraph start “Thanks for reading!” followed by the introduction request, replacing “And if” with “If” | **Modify overall: 8a modify, 8b approve** | **8a:** Add “I'll do my best to respond to issues and pull requests, but I can't promise a response time.” Do not promise fixes or merges, and do not use “ASAP” alongside a disclaimer about timelines. **8b:** Make the thanks and introduction request a separate final prose paragraph. Use the exact combined passage below. |
| F9 | Move “I'm still proud to call myself a Software Engineer…” to the end of the previous section | **Approve** | Move the entire sentence, unchanged, to a standalone paragraph after “I bet it sticks.” and before section 6's footnote definitions/reference stubs. Remove its old occurrence from the conclusion. It completes the identity discussion and leaves the conclusion with a clear invitation. |

## Independent proofreading pass

These changes are additional to the friend's comments. They address scope, logical clarity, and evidence, not a preference for a different writing voice.

### P1 — Describe the role distinction without claiming historical exclusivity

**Location:** line 159, first sentence and the sentence about talking to users.

“Uniquely needed” and “traditionally never assigned” make universal historical claims that the argument does not need. “Talking to users was never one of those jobs” also briefly sounds as if engineers did not talk to users, even though the parenthesis explains otherwise.

Use:

> By “only,” I mean the technical work that has traditionally distinguished software engineering from product management. Writing the code. Reviewing it. Debugging it. Shepherding it into production. Talking to users was never exclusive to engineers; a good PM was doing it too.

Then retain the sentence containing F1's italicized `*us*`. The short fragments are intentional rhetorical sentences, not errors to repair.

### P2 — Limit the code-review claim to the evidence available

**Location:** line 159, final sentence.

Use:

> In some teams, code review is already shifting from reading diffs line by line to checking plans and outputs.[^gill]

The cited interview describes Gill's approach and beliefs; it does not establish a profession-wide transition. Its published takeaways support the narrower statement. Retain the footnote's identification of Gill as the CEO of an AI code-review company, which gives readers relevant context. [Published interview](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews).

### P3 — Distinguish a possible scaling problem from an inevitable one

**Location:** line 161.

Change:

> When agents write the code, even a one-person project **can run into** monorepo problems in months.

Replace the next sentence with:

> I expect small teams to need more of the tooling that companies like Google, Netflix, and Facebook once built for thousands of engineers,[^scale] and building it still takes Software Engineers.

The first change avoids claiming that every one-person agent project inevitably experiences these problems. The second clearly identifies the extrapolation as the author's forecast. Keep `[^scale]`, but do not imply that the cited organizations establish a universal need for bespoke source control.

### P4 — Attribute work without confusing it with the literal commit operation

**Location:** line 163, self-development sentence.

Use:

> SASE already does a small version of this: nearly every commit it has received since late May 2026 has come from work by an agent that SASE launched.[^self]

This wording says what provenance supports without implying that an agent necessarily ran the final Git operation or worked without human direction. It also carries F4's verified date correction.

### P5 — Keep the “master factory” explicitly hypothetical

**Location:** line 165, opening two sentences.

Use:

> Follow that chain far enough and you might reach a master factory. If that happens, the only expertise that keeps its value may be the domain knowledge encoded in the plugins that hook into it: knowing your users, your product, and your market.

The current “you reach” / “Once it exists” turns a speculative chain into a certainty. “Might” / “If” makes the inference consistent with the surrounding “I think” and “may.” Preserve the provocative “only expertise” prediction as the author's hypothesis; do not pretend the cited case studies prove it.

### P6 — Make the quotation citation cover the actual utterance

**Location:** `[^jackson]`, line 183.

The publisher's timed transcript introduces Jackson at **37:14**, begins the quoted line at **37:20**, and starts the next segment at **37:24**. Change `37:14–37:20` to **`37:14–37:24`**. The quotation itself and Beck's attribution to Jackson are correct. [Publisher transcript](https://share.transistor.fm/s/32f34c78/transcript.txt).

### Keep these deliberate choices

- Keep the bold “ONLY job” thesis: the preceding “I think” and “may” already identify it as opinion. Qualify its factual premises rather than silently changing the author's conclusion.
- Keep the emojis, compiler analogy, “SASE still isn't jelly,” and personal references to ego, money, and tokens. They form the essay's voice.
- Keep “towards”; both “toward” and “towards” are standard.
- Keep “Software Engineer” / “Product Engineer” capitalization consistent with the opening. Lowercasing all job titles would be a broader house-style decision, not a necessary correction confined to these sections.
- Keep “the late Reverend Jesse Jackson.” His death on February 17, 2026 is independently documented; this is not an anachronism in a December draft. [Human Rights Watch](https://www.hrw.org/news/2026/02/17/us-jesse-jackson-dies-at-84).

## Implementation-ready passages

### Anthropic example: short body sentence plus a new footnote

Replace the long final sentence in line 161 with:

> Anthropic's source-control engineers still had to make architectural decisions and reject unsuitable agent proposals.[^scion]

Add:

> [^scion]: Anthropic reports that seven people built Scion, Antique, and related systems and completed the migration in five months. The engineers rated Claude's coding ability above their own, while retaining responsibility for system design and tradeoffs. See [“Redesigning source control at Anthropic”](https://www.anthropic.com/research/redesigning-source-control), particularly “What we learned building Scion.”

Use `Git` when naming the product in prose if any reference to its replacement remains; reserve `git` for a literal command. Keep `[^scale]` and `[^scion]` separate: one supports the scale forecast, the other supplies the human-role example.

### Updated public self-development footnote

At the verified revision, an appropriate public footnote is:

> [^self]: As of December 13, 2026, 9,832 of the 10,322 commits since May 24—about 95%—were associated with SASE-launched agents. That does not mean the work happened without human direction.

Refresh the date, revision, and counts at publication. Keep the exact counting method in editorial/research records; do not add the disagreement about March/April or commit-tag details to the public article. Replace the old `TODO` footnote when publishing; do not leave both versions.

### Conclusion after the tree-shaker paragraph

Keep the existing first conclusion paragraph. Replace the remaining prose with:

> I'm running too low on time, money, and tokens to keep working on SASE at the pace I have been. To be clear, I'm not winding it down — it's still how I write software every day — but a week or two after this post goes up, most of my time will shift towards my job search.
>
> If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose). I'll do my best to respond to issues and pull requests, but I can't promise a response time.
>
> Thanks for reading! If this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on [my GitHub profile](https://github.com/bbugyi200)).

This implements both parts of F8 and assumes F9 has moved the identity sentence into section 6. Preserve `[^jackson]` and the vault's existing reference stubs. The job-search timing is the author's stated intention, not something an external source can confirm; leave it intact rather than inventing a new deadline.

## Date investigation: why late May is justified

### What the history actually shows

1. **May 24:** commit `5998fc2434f8713a6d48f51ca0bce861019bfa4c`, “feat: add runtime commit provenance tags,” added runtime-owned `AGENT` and `MACHINE` footers. Its `src/sase/workflows/commit/runtime_tags.py` resolves the agent identity from `SASE_AGENT_NAME` or the run's agent metadata. This is stronger evidence than merely spotting an arbitrary string in a commit message.
2. **May 24:** the first observed `AGENT=` commit is `1cf2cf54c0990279bce1900fe67cd4b7fc5e6828`, at `2026-05-24T13:41:50-04:00`.
3. **June 27:** commit `d6711811f24a03542095fa5e085416d1bfa4cfb2`, “feat(commit)!: prefix SASE commit footer tags with SASE_,” explicitly changed the spelling while preserving compatibility with old unprefixed tags. Its message states that historical commit messages were not migrated.
4. **June 27:** the first observed `SASE_AGENT=` commit is `0682924ec831c80253075f74764732b05d6f0c7c`, at `2026-06-27T09:19:38-04:00`.

Therefore, June 27 is a **format boundary**, not evidence that the development practice started then. A search for all `SASE_` strings is also insufficient: an April commit mentions `SASE_CORE_BACKEND=rust` in ordinary prose, which is not agent provenance.

### Reproduced counts

Count unique reachable commits in the primary SASE repository, including merges and reverts, with at least one line matching `^(?:SASE_)?AGENT=\S`. Filter by **committer timestamp**, using midnight at **UTC−04:00** for the date boundaries below. This does not count the linked `sase-core` repository.

| Revision | Start of interval | Marker test | Associated / total | Share |
| --- | --- | --- | --- | --- |
| `bb33511081` | May 24, 2026 | old or new spelling | 9,800 / 10,290 | 95.24% |
| `db1149c40ec7dda5f79c6edeb64a5bca9f18ee9e` | May 24, 2026 | old or new spelling | 9,832 / 10,322 | 95.25% |
| `bb33511081` | June 27, 2026 | new spelling only | 7,980 / 8,331 | 95.79% |
| `db1149c40ec7dda5f79c6edeb64a5bca9f18ee9e` | June 27, 2026 | new spelling only | 8,012 / 8,363 | 95.80% |

The old footnote's 7,980 / 8,331 figure reproduces with the local-offset boundary. Midnight UTC adds one earlier commit to its denominator. This is a timezone distinction, not a factual error in that old measurement.

A reproducible full-history count, avoiding date-pruning ambiguity:

```python
import datetime as dt
import re
import subprocess

revision = "db1149c40ec7dda5f79c6edeb64a5bca9f18ee9e"
start = dt.datetime.fromisoformat("2026-05-24T00:00:00-04:00")
raw = subprocess.check_output(
    ["git", "log", revision, "--format=%H%x1f%cI%x1f%B%x1e"],
    text=True,
)
total = associated = 0
for record in raw.split("\x1e"):
    fields = record.strip().split("\x1f", 2)
    if len(fields) != 3:
        continue
    _, timestamp, message = fields
    if dt.datetime.fromisoformat(timestamp) < start:
        continue
    total += 1
    associated += bool(re.search(r"^(?:SASE_)?AGENT=\S", message, re.MULTILINE))
print(associated, total, f"{associated / total:.2%}")
# 9832 10322 95.25%
```

**Limits:** the available March/April commit messages do not provide comparable agent provenance. Earlier agent-launch functionality establishes that SASE could launch agents, not what fraction of changes came from those launches. Missing tags do not establish human authorship. These counts establish association with SASE agents, not independent completion, absence of human steering, code quality, or a literal first day of self-development. No need to block the planner: “late May” is supported without resolving the earlier onset.

## External fact-check results and limits

- **Anthropic:** the article supports the team-size, duration, coding-assessment, and human-judgment details. It also says humans still review each change's intent and cautions that Scion addresses an exceptional workload. Treat it as a case study, not proof that every small team needs the same system. [Primary article](https://www.anthropic.com/research/redesigning-source-control).
- **Gill:** the November 18, 2026 interview and its published takeaways support the move toward reviewing plans and completed work. The article itself characterizes his company's spending and workflow as unusual. I checked the published page, not the full audio; the existing 18:44 and 25:15 timestamps were not independently re-timed. Those exact times are not necessary to implement the prose corrections. [Interview](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews).
- **Beck/Jackson:** both the episode page and the timed publisher transcript support Beck's attribution. The transcript was accessible with a direct HTTP fetch even though the browser tool could not open its `.txt` URL. The second Pragmatic Engineer interview's published summary also confirms Beck uses the metaphor, but its precise 2:22:33 time was not independently checked. [Still Burning episode](https://stillburningpodcast.com/episodes/nobody-knows.html), [timed transcript](https://share.transistor.fm/s/32f34c78/transcript.txt), [second interview](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software).

## Planner acceptance checks

1. Every F1–F9 disposition is reflected; F8a and F8b are both handled. Rejected F6/F7 edits are not applied.
2. P1–P6 are implemented without changing the thesis into a claim the author did not make.
3. The public text says **late May 2026**, not March/April and not a claimed start date. Its refreshed count recognizes both provenance formats.
4. The pride sentence appears exactly once, at the end of section 6's prose. The final conclusion paragraph begins **“Thanks for reading! If…”**.
5. `[^scion]`, `[^self]`, `[^gill]`, `[^scale]`, and `[^jackson]` each have a valid reference and definition; no orphaned footnotes or duplicate definitions result from moving text.
6. Read the two revised sections consecutively and preview the Markdown to check paragraph breaks, italics, footnotes, and the transition into the conclusion. Keep unrelated TODO sections and vault reference stubs outside this edit's scope.
