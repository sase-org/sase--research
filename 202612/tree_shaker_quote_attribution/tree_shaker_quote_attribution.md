# "Tree Shaker, Not a Jelly Maker": Consolidated Attribution

> **Research query:** Who is the original author or speaker of the "tree-shaker, not a
> jelly-maker" quote, and how should they be credited? The context is the
> `^find-quote-old` task in `~/bob/sase_blog_v1_draft.md`, and the origin should be
> recorded as a single bullet on the appropriate `sase_blog_zettel` record.

![Infographic on the origin of "I'm a tree shaker, not a jelly maker": Rev. Jesse Jackson's self-description, quoted by Kent Beck](tree_shaker_quote_attribution_infographic.png)

## Bottom line

1. **The line is Rev. Jesse Jackson's** (1941–2026, founder of Operation PUSH, 1984/1988
   presidential candidate). It was his stock self-description answering critics of his
   management: *I knock the fruit loose; someone else turns it into something that
   lasts.* By December 1987 the press called it "his favorite retort"; by March 1988 he
   had "often portrayed himself" this way. Every source that names a speaker names
   Jackson; [none names an earlier coiner](#disagreements-resolved).
2. **The "old SWE" is Kent Beck** (born 1961; creator of XP, TDD pioneer, JUnit
   co-author). Beck has used the line as a signature self-description since at least
   2016, always crediting Jackson. He is the only software engineer any researcher found
   using it. [Which Beck appearance Bryan heard is
   unproven](#open-questions-and-recommended-defaults) — none is in his ref library —
   but the two 2026 candidates are Beck's own podcast *Still Burning* (March 2026) and
   *The Pragmatic Engineer* episode on Beck (July 2026).
3. **The cleanest citable source for the full chain** is Beck's *Still Burning* S1E1
   "Nobody Knows" (RSS pubDate 2026-03-25). The publisher-hosted timestamped transcript
   ([verified twice](#confidence), by cdx and by the lead) reads: **00:37:14** "but in
   the words of the late Reverend Jesse Jackson," **00:37:20** "I'm a tree shaker, not a
   jelly maker." That is the only occurrence in the episode.

**Verdict: build.** Add [exactly one credit bullet](#what-the-planner-should-do) to
`sase_blog_zettel/tree_shaker_not_a_jelly_maker.md` crediting **Rev. Jesse Jackson,
quoted by Kent Beck**, linked to the research-ref task the linker agent
(`research.8z.linker`) creates. The planner must wait for the linker before filling in
that task link. All four reports and the lead verification pass agree on this
attribution; no report dissents.

## Attribution chain

Sources are listed earliest first.

| Date | Source | What it establishes | Strength |
| --- | --- | --- | --- |
| 1981-08-15 | *Kokomo Tribune* "Sermon notes", p. 13: Rev. Don Denton sermon titled "Tree Shakers and Jelly Makers" (via Garson O'Toole, ADS-L, 2016-09-26) | The paired metaphor circulated in church print **before** Jackson's documented use; O'Toole: "Perhaps Jesse Jackson picked it up from colleague's sermon" | ADS-L post verified by lead; underlying clipping is O'Toole's Newspapers.com transcription |
| 1983-01-20 | *The Review* (Univ. of Delaware), p. 3: Lionel H. Newsom describes MLK as both tree shaker **and** jelly maker | Early circulation of the pairing, spoken *about* King — a related formulation, not the first-person quote (cdx) | University-hosted PDF, checked via pdftotext |
| 1985 | *The Crisis* XCII: "OIC would be the jelly maker who comes behind, but it took the tree shaker to get the apples off the tree…" (via Jonathan Lighter, ADS-L) | Fully-formed image, third person, not Jackson | Google Books snippet, labeled "not verified" by Lighter himself |
| 1987-11-29 | Purnick & Oreskes, "Jesse Jackson Aims for the Mainstream," *NYT Magazine* | Earliest **named** journalistic source for Jackson's first-person line, via American RadioWorks footnote 4 ("I'm a tree shaker, not a jam maker") and a Gale citation ("jelly") | Body unreadable to all researchers; exact wording (jam vs jelly) unconfirmed |
| 1987-12-27 | David Maraniss, "Jackson Playing to the Camera," *Washington Post* | "his favorite retort: 'I'm a tree-shaker, not a jelly-maker'" — earliest exact-"jelly"-form attestation located | Search snippet only (page 403s) |
| 1988-03-07 | Michael D. Stankiewicz, "Jesse Jackson," *Harvard Crimson* | "JESSE Jackson has often portrayed himself as a 'Tree shaker, not a jelly maker.'" — earliest contemporaneous page read **in full** | **Verified by cld and re-verified by lead** |
| 1988 | *Newsweek* CXI: Jackson "dislikes being reminded that he once said he was a 'tree shaker, not a jelly maker'"; *WaPo* 1988-04-04 ("To borrow a phrase from Jesse L. Jackson…"); *TIME* 1988-04-11 | The antithesis is campaign shorthand, treated as Jackson's | Snippets / almanac text |
| 1998–2026 | Boston.com quotations page, Salon 1999, Rangel memoir 2007, Clarence Page 2013 ("early 1980s"), Borosage (*The Nation*) 2025, *LA Times* obituary 2026-02-17 ("'I am a tree-shaker, not a jelly-maker,' he would often say") | Four decades of consistent attribution to Jackson | Mostly fetched and verified by cld/grk |
| 2016-04 | Kent Beck, "When Should Visual Design Precede Implementation?" | "I am a tree shaker, not a jelly maker (tx Jesse Jackson)" — Beck's earliest found use, already crediting Jackson | Fetched (reposted 2025 on his newsletter) |
| 2023–2025 | Beck: Mechanical Orchard post 2023 ("a natural 'tree shaker'"); "One Room At A Time" 2025-01-28 ("a starter more than a finisher, a 'tree shaker' in the words of the Reverend Jesse Jackson, not a 'jelly maker'") | Repeated signature usage, always crediting Jackson | Fetched |
| 2026-03-25 | *Still Burning* S1E1 "Nobody Knows" (Beck's podcast), transcript 00:37:14–00:37:20 | Beck names Jackson and gives the line verbatim — the canonical citation | **Publisher-hosted transcript, verified twice** |
| 2026-07-01 | *The Pragmatic Engineer*, "How Kent Beck shapes the software engineering industry" (Orosz), chapter ~2:22:33; show-notes observation #12 | Beck repeats the line, crediting Jackson; most likely place Bryan heard it (he follows this podcast) | Show notes verified; transcripts are third-party with minor wording variance ("a" vs "the jelly maker") |

## Disagreements resolved

1. **"Jelly" vs "jam" (mus vs cld/grk).** The mus report claimed Jackson's wording was
   "jam maker" and that "jelly" is Beck's software-world adaptation. That is
   **contradicted by the record**: the 1987 *Washington Post*, 1988 *Newsweek*, and 1988
   *Harvard Crimson* (read in full, twice) all attribute the "jelly" form to Jackson
   himself, decades before Beck's first documented use. Both variants are attested for
   Jackson — "jam" appears in American RadioWorks (citing the unread 1987 *NYT
   Magazine*), Britannica, and several 2026 obituaries — but "jelly" is the dominant
   contemporaneous US-press form and is **not** a Beck coinage. Keep "jelly".
2. **Dating Jackson's first use.** mus's "1970s Operation PUSH era" is inference from
   context (PUSH founded 1971; the line answers PUSH-management criticism), and Page's
   "early 1980s" is an undated recollection. The defensible claim: **in national press
   by November–December 1987, already described then as habitual**. No dated first
   utterance exists in any accessible source; pinning it down would need ProQuest or
   NYT/WaPo archive access, and the accreditation does not depend on it.
3. **Ultimate coinage.** Jackson is the popularizer of the first-person self-description,
   not the proven coiner: the pairing is in church print by 1981 (Denton sermon title)
   and in third-person use by 1983 (Newsom on MLK) and 1985 (*The Crisis*).
   QuoteInvestigator has no article on the phrase; O'Toole's 2016 ADS-L note is the best
   existing scholarship. Credit language should say "in print by 1987" / "his
   self-description", not "coined by Jackson in [year]".
4. **The "old SWE" cue.** [The task wording](#about-this-report) is explained by a
   metaphor collision: compiler "tree shaking" (Lucid Common Lisp Treeshaker, internal by
   1987, productized 1992; later Closure/Dart/Rollup) shakes dead code off a call tree —
   a different image sharing only the verb. No software engineer other than Beck uses
   the jelly-maker antithesis. The memory of "an old SWE" saying it is Beck, not a lost
   programmer aphorism.

## Confidence

| Claim | Confidence |
| --- | --- |
| Beck used the line and explicitly credited Jackson | **High** (publisher transcript verified twice) |
| Jackson used it as his own self-description, "jelly" form included, by 1987–88 | **High** (Crimson full read verified twice; WaPo/Newsweek snippets concur) |
| Beck is the "old SWE" Bryan remembers | **High, not proven** (only SWE found using it; Bryan follows the podcast that featured it) |
| Jackson's exact first utterance date | **Unknown** (pre-Dec-1987; "early 1980s" per Page is unverified) |
| Jackson coined the pairing | **Not established** ([church print 1981](#attribution-chain); third-person uses 1983/1985 predate his documented first-person form) |

## What the planner should do

**Target record:** `sase_blog_zettel/tree_shaker_not_a_jelly_maker.md` in the Bob vault
(album `sase_blog_zettel`, stem `tree_shaker_not_a_jelly_maker`).

**Precedent:** sibling record `sase_blog_zettel/teach_to_learn_quote.md` carries a
one-line, visible, link-first credit bullet. Match it; **do not add `#hide`** — Bryan
needs the credit in view while drafting.

**Suggested bullet** (one bullet only; replace the placeholder with the research-ref
task anchor created by the linker agent — the planner must wait for the linker to
complete):

> Quote credit: **Rev. Jesse Jackson, quoted by Kent Beck** — Jackson's self-description
> ("I'm a tree-shaker, not a jelly-maker", in US press by 1987); Beck names Jackson at
> 37:14 and gives the line at 37:20 in [*Still Burning: Nobody
> Knows*](https://stillburningpodcast.com/episodes/nobody-knows.html)
> ([transcript](https://share.transistor.fm/s/32f34c78/transcript.txt)). See
> [[sase_blog_v1_draft#^<linker-ref-anchor>]]

**Mechanism:** cld dry-ran an append-only `bob records update` command that renders a
new timestamped last bullet and touches nothing else:

```bash
bob records update sase_blog_zettel tree_shaker_not_a_jelly_maker \
  -n '<bullet text with the real linker anchor>'
```

**For the blog prose itself** (if the planner's scope extends to the gloss the cue card
asks for): a half-sentence in Bryan's voice suffices, e.g. *"Jesse Jackson used to say
he was a tree shaker, not a jelly maker — the person who knocks the fruit down, not the
one who puts it in jars."* Do not present the line as a programmer's coinage.

## Open questions and recommended defaults

1. **Which Beck appearance did Bryan actually hear?** Unprovable from the vault, ref
   library, or Gmail (all checked by cld; `bob ref find` returns `not_found` for every
   Beck candidate). **Default:** don't claim one; cite the *Still Burning* transcript as
   the canonical Beck source since it is publisher-hosted and timestamped.
2. **"Jelly" or "jam" in the blog?** **Default:** keep "jelly" — it matches Beck's form,
   Bryan's record, and [the dominant 1987–88 press form](#disagreements-resolved)
   attributed to Jackson.
3. **Mention the pre-Jackson 1981 church circulation?** **Default:** not in the blog
   prose (half-sentence gloss only); it is recorded here and may go in a footnote if
   Bryan ever wants the deeper history.
4. **Claim a first-utterance date for Jackson?** **Default:** no — say "in print by
   1987" (or "his self-description during the PUSH years and presidential campaigns").
5. **Name both people or just one?** **Default:** both — "Jesse Jackson, quoted by Kent
   Beck". "Coined by Kent Beck" is contradicted by Beck's own attribution; Jackson alone
   drops the software thread that explains why the quote is in a SASE post.
6. **Add the sources to Bryan's ref library?** grk proposed four `bob ref create` lines
   (NYT 1987, ADS-L, RadioWorks, LAT obituary). **Default:** no — out of scope for the
   single-bullet edit; leave them in this report for Bryan to adopt manually.

## Key sources

- *Still Burning* S1E1 "Nobody Knows" (Kent Beck), 2026-03-25: episode page
  <https://stillburningpodcast.com/episodes/nobody-knows.html>; timestamped transcript
  <https://share.transistor.fm/s/32f34c78/transcript.txt>; RSS
  <https://feeds.transistor.fm/still-burning>
- Gergely Orosz, "How Kent Beck shapes the software engineering industry," *The
  Pragmatic Engineer*, 2026-07-01:
  <https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software>; video
  <https://www.youtube.com/watch?v=ddHQQtjIOpw&t=8553s>
- Kent Beck, "When Should Visual Design Precede Implementation?" (2016-04, reposted
  2025-04-04): <https://newsletter.kentbeck.com/p/when-should-visual-design-precede>;
  "One Room At A Time," 2025-01-28: <https://newsletter.kentbeck.com/p/one-room-at-a-time>
- Michael D. Stankiewicz, "Jesse Jackson," *Harvard Crimson*, 1988-03-07:
  <https://www.thecrimson.com/article/1988/3/7/jesse-jackson-pbfbor-eight-years-ronald/>
- David Maraniss, "Jackson Playing to the Camera," *Washington Post*, 1987-12-27:
  <https://www.washingtonpost.com/archive/politics/1987/12/27/jackson-playing-to-the-camera/93acb0c9-0119-40f9-8aad-18b113cc3432/>
- Purnick & Oreskes, "Jesse Jackson Aims for the Mainstream," *NYT Magazine*,
  1987-11-29 (cited via American RadioWorks, *Say It Plain*, footnote 4:
  <https://americanradioworks.publicradio.org/features/sayitplain/jjackson.html>)
- Garson O'Toole and Jonathan Lighter, ADS-L "tree-shaker, jelly-maker" thread,
  2016-09-26: <https://listserv.linguistlist.org/pipermail/ads-l/2016-September/144425.html>,
  <https://listserv.linguistlist.org/pipermail/ads-l/2016-September/144411.html>
- Lionel Newsom on MLK, *The Review* (Univ. of Delaware), 1983-01-20, p. 3:
  <https://udspace.udel.edu/server/api/core/bitstreams/ec3e580e-74ca-4fd6-b4ce-8d64788e2011/content#page=3>
- David Lauter and Johanna Neuman, Jesse Jackson obituary, *LA Times*, 2026-02-17:
  <https://www.latimes.com/obituaries/story/2026-02-17/jesse-jackson-dead-obituary>
- Robert L. Borosage, *The Nation*, 2025-11-05:
  <https://www.thenation.com/article/politics/democratic-party-populism-jesse-jackson/>

## About this report

**Date:** 2026-12-11 · **Lead researcher** consolidation of four independent reports
(`__cdx`, `__cld`, `__grk`, `__mus`) plus a lead verification pass.

**Task:** `^find-quote-old` in `~/bob/sase_blog_v1_draft.md` — *Find "tree-shaker" quote
from old SWE!* — raised on the conclusion record
`sase_blog_zettel/tree_shaker_not_a_jelly_maker.md`, whose claim opens: "I'm a tree
shaker, not a jelly maker. With that said, here's some jelly…"

Fuller per-report source lists, dead ends (NYT/WaPo/Britannica fetch failures, Yegge
check, Erasmus/Irish-proverb look-alikes), and grk's rendered timeline figure
(`tree_shaker_not_a_jelly_maker_quote_origin__grk.png`, moved alongside its report) are
preserved in the four sibling reports in this directory.
