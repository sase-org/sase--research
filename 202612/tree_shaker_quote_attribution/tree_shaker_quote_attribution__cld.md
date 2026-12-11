# "Tree Shaker, Not a Jelly Maker": Who Said It, and Who You Heard It From (Researcher cld)

- **Date:** 2026-12-11
- **Task:** `^find-quote-old` in `~/bob/sase_blog_v1_draft.md`: *Find "tree-shaker" quote
  from old SWE!*. It was raised on the Conclusion record
  `sase_blog_zettel/tree_shaker_not_a_jelly_maker.md`, whose cue card says the metaphor
  "isn't a common idiom" and needs a half-sentence gloss.
- **Inputs:** the zettel record and close-track notes in the Bob vault, Bryan's ref library
  (`bob ref find`), Bryan's Gmail (read-only search), and web sources (cited inline and
  listed at the end).
- **Question:** Who originally said "I'm a tree shaker, not a jelly maker"? Which "old SWE"
  did Bryan pick it up from? How should the blog post and the zettel record credit it?

---

## 0. Bottom line

1. **The line is Rev. Jesse Jackson's.** The civil-rights leader (1941–2026), founder of
   Operation PUSH and a 1984 and 1988 presidential candidate, used it about himself. It
   was his stock reply to critics who said his organizations were badly run and that his
   rhetoric outran his follow-through. By late 1987 the press already called it "his
   favorite retort," and by March 1988 said he had "often portrayed himself" this way. No
   source credits anyone before Jackson. Read it as *I stir things up and knock the fruit
   loose; someone else turns it into something that lasts.*
2. **The "old SWE" is almost certainly Kent Beck.** He is the creator of Extreme
   Programming (XP), the pioneer of test-driven development (TDD), and co-author of
   JUnit. He has used the line as a self-description since at least 2016, always crediting
   Jackson. Recent uses include his newsletter ("I'm a starter more than a finisher, a
   'tree shaker' in the words of the Reverend Jesse Jackson, not a 'jelly maker'"), his
   own podcast *Still Burning* (March 2026), and The Pragmatic Engineer podcast episode on
   him (July 2026). Bryan listens to The Pragmatic Engineer. I could not prove *which*
   Beck appearance Bryan heard: none of them is in his library.
3. **Credit both in the post, Jackson as the source.** Beck's own form is the model:
   "a tree shaker, not a jelly maker (tx Jesse Jackson)." Section 4 has a suggested
   zettel bullet and a tested `bob records update` command for the planner.

**Confidence:**

| Claim | Confidence | Why |
|---|---|---|
| Originator is Jesse Jackson | **High** | Every source that attributes the line names Jackson; it is in print as his by 1987–88; none names an earlier coiner |
| Exact first use (date and venue) | **Unknown** | Already "favorite" and "often" by late 1987. The NYT and WaPo 1987 originals could not be opened. No pre-1987 dated source found |
| The "old SWE" is Kent Beck | **High, not proven** | Beck is the only software engineer I found using the line, and he uses it repeatedly (2016–2026). Bryan follows the podcast that featured it in July 2026. Bryan should confirm |

---

## 1. Origin: Jesse Jackson

### 1.1 Evidence, earliest first

| Date | Source | Wording | Status |
|---|---|---|---|
| 1987-11-29 | Joyce Purnick and Michael Oreskes, "Jesse Jackson Aims for the Mainstream," *New York Times Magazine*, pp. 28–31 | "I'm a tree shaker, not a jam maker" (as quoted by American RadioWorks, which cites this article) | **Cited, not opened.** nytimes.com refused the fetch. The quote comes via American RadioWorks' "Say It Plain" page, whose footnote cites this article |
| 1987-12-27 | *Washington Post*, "Jackson Playing to the Camera" | Calls it "his favorite retort: 'I'm a tree-shaker, not a jelly-maker'" | **Search snippet only.** The page returned HTTP 403. The article covers criticism of his conduct at PUSH |
| 1988-03-07 | Michael D. Stankiewicz, "Jesse Jackson," *The Harvard Crimson* | "JESSE Jackson has often portrayed himself as a 'Tree shaker, not a jelly maker.' It's time to shake the tree." | **Verified** (fetched). The earliest page I read in full |
| 1998 (speech, per page) | Boston.com Black History, "1st Person: Jesse Jackson," quotations block "On his activism" | "I'm a tree-shaker, not a jelly-maker." | Verified (fetched). Undated page |
| 1999-09-14 | Larry S. Platt, "Jelly maker," *Salon* | "Jesse Jackson is fond of saying, 'There are tree shakers, and there are jelly makers.'" | Verified. A paraphrase; Platt casts Ali as the tree shaker and Jordan as the jelly maker |
| 2007 | Charles Rangel, *And I Haven't Had a Bad Day Since*, p. 221 (excerpted on OnTheIssues) | "As Jesse himself is fond of saying, he's a tree shaker, not a jelly maker." | Verified via the OnTheIssues excerpt |
| 2007 | *Pittsburgh Post-Gazette*, "Caught between Jesse Jackson and Jena, La." | Says Jackson used it to define his management style "during one of his historic runs for the presidency" | Search snippet only; the site was unreachable |
| 2025-11 | Robert L. Borosage, *The Nation*; DeWayne Wickham (a reporter who covered Jackson), *Texas Metro News* | "a tree shaker not a jelly maker"; "I'm a tree-shaker, not a jelly-maker" | Verified (fetched) |
| 2026-02-17 | Obituaries on Jackson's death (an LA Times obituary syndicated by *L'Officiel*; *NJ Today*) | "'I am a tree-shaker, not a jelly-maker,' he would often say"; "a 'tree shaker,' he admitted, not a 'jam maker'" | Verified (fetched) |

### 1.2 What the evidence supports

- **Attribution.** Every attributing source names Jackson, and describes the line as his
  own phrase about himself ("he would often say," "his favorite retort," "fond of
  saying"). No source names an earlier coiner or a folk proverb he borrowed it from. I
  searched for older forms ("shakes the tree … makes the jelly," Erasmus and Luther,
  proverb collections) and found nothing.
- **Date of first use is open.** The December 1987 *Washington Post* calls it his
  "favorite retort," and the March 1988 *Crimson* says he "often" used it, so it predates
  both. That points to his Operation PUSH years
  (1971–1983) or the 1984 campaign, but no source I could read dates it. Pinning it down
  would take a newspaper database such as ProQuest, or the NYT and *Washington Post*
  archives for 1983–1987.
- **Wording varies.** The forms are "tree-shaker, not a jelly-maker" (WaPo 1987, Boston.com),
  "tree shaker, not a jam maker" (NYT 1987 via RadioWorks, *NJ Today*), and "There are tree
  shakers, and there are jelly makers" (Salon's paraphrase). **"Jelly" is the dominant
  form**, and it is the one Beck and Bryan use.
- **Meaning, from the sources.** In context it answered management criticism. A tree
  shaker agitates and knocks the fruit loose. A jelly maker does the patient work of
  turning that fruit into something usable and lasting. Beck's gloss is the
  software-native one: "a starter more than a finisher."

---

## 2. The "old SWE": Kent Beck

### 2.1 Beck's uses, earliest first

| Date | Where | Wording |
|---|---|---|
| 2016-04 (first published; reposted to his newsletter 2025-04-04) | Kent Beck, "When Should Visual Design Precede Implementation?" (*Software Design: Tidy First?*) | "I am a tree shaker, not a jelly maker (tx Jesse Jackson), so I'm long gone before reaching this stage." |
| 2023-01-10 | Kent Beck, "Mechanical Orchard: A New Company With a Long History" | "As a natural 'tree shaker', I needed someone to do the day-to-day work of leading teams" (no jelly half) |
| 2025-01-28 | Kent Beck, "One Room At A Time" (paid post; opening paragraph is public) | "I'm a starter more than a finisher, a 'tree shaker' in the words of the Reverend Jesse Jackson, not a 'jelly maker'." |
| 2026-03-25 (RSS `pubDate`) | *Still Burning* (Beck's own podcast) S1E1, "Nobody Knows — Kent Beck Solo," chapter at 36:52 "I don't keep up — I'm too busy staying ahead" | "In the words of the late Reverend Jesse Jackson: I'm a tree shaker, not a jelly maker." (The transcript also has a bare "I'm a tree shaker, not a jelly maker.") |
| 2026-07-01 | *The Pragmatic Engineer* podcast, "How Kent Beck shapes the software engineering industry" (Gergely Orosz) | Show notes, Key observation #12: "Kent sees himself as a 'tree shaker, not a jelly maker.'" Orosz then lists what Beck started and pushed until it took off: patterns, SUnit, JUnit, TDD, XP, 3X |

### 2.2 Why Beck is the "old SWE," and the gap

- **Fit.** Beck is a veteran software engineer, born 1961. *Still Burning* is his podcast
  about long-career "geeks who still care." He uses the line as a signature
  self-description over a decade and across formats.
- **Search coverage.** Searching "tree shaker" with "jelly maker" alongside software
  terms finds only Beck. Other hits are the unrelated JavaScript and Lisp sense of
  "tree shaking" (dead-code elimination).
- **Bryan's exposure.** Bryan's library holds two Pragmatic Engineer podcast episodes,
  both marked read (Satya Nadella, published 2026-11-16, and Harjot Gill, published
  2026-11-18). The 2026-07-01 Beck episode is the most likely place he heard the line
  spoken.
- **The gap.** `bob ref find` returns `not_found` for all five Beck candidates: both
  "One Room At A Time" URLs, its title, the Pragmatic Engineer Beck episode, and the
  Mechanical Orchard post. A Gmail search for the phrase found nothing relevant. So *which*
  appearance Bryan heard is an inference. Two more limits on the evidence:
  - I could not read the Pragmatic Engineer transcript (YouTube blocked automated subtitle
    download), so its "jelly maker" wording is Orosz's summary, not a checked Beck quote.
  - The *Still Burning* episode is a checked transcript.

---

## 3. How to credit it in the post

Credit both, with Jackson as the source. This follows Beck's own practice ("tx Jesse
Jackson") and avoids presenting a famous Jackson line as a programmer's coinage. It also
supplies the "half-sentence gloss" the cue card asks for. Two options, in increasing
weight:

- **Light:** "To borrow a line Kent Beck borrowed from Jesse Jackson, I'm a tree shaker,
  not a jelly maker: I'd rather knock ideas loose than turn them into a finished product."
- **Footnote:** keep the sentence in Bryan's voice and footnote it: *Rev. Jesse Jackson's
  line about himself; I picked it up from Kent Beck, who uses it to call himself "a starter
  more than a finisher."*

Link targets, if the post links: Beck's public 2016/2025 post
(`newsletter.kentbeck.com/p/when-should-visual-design-precede`) is free, and his
"One Room At A Time" post is paywalled. For Jackson, the *Harvard Crimson* 1988 piece is
free and dated. An obituary or Britannica works as a general reference.

---

## 4. For the planner: the zettel bullet

**Target record:** `~/bob/sase_blog_zettel/tree_shaker_not_a_jelly_maker.md` (album
`sase_blog_zettel`, stem `tree_shaker_not_a_jelly_maker`).

**Precedent:** the sibling quote record `sase_blog_zettel/teach_to_learn_quote.md` already
carries Bryan's credit bullet in this shape:
`- *2026-12-11 08:27* — Give credit to [[book_four_thousand_weeks#^ch-01]] for this quote!`.
A one-line, visible, link-first bullet matches it. **Do not add `#hide`**: Bryan needs the
credit in view while drafting.

**Suggested text** (replace the placeholder with the linker's research-ref task anchor):

> Quote origin: Rev. Jesse Jackson ("I'm a tree-shaker, not a jelly-maker", his
> self-description, in print by 1987); I got it from Kent Beck, who credits Jackson. See
> [[sase_blog_v1_draft#^<linker-ref-anchor>]]

**Command.** Append-only. I dry-ran it with a placeholder anchor: it renders as a new last
bullet with the current timestamp and touches nothing else.

```bash
bob records update sase_blog_zettel tree_shaker_not_a_jelly_maker \
  -n 'Quote origin: Rev. Jesse Jackson ("I'\''m a tree-shaker, not a jelly-maker", his self-description, in print by 1987); I got it from Kent Beck, who credits Jackson. See [[sase_blog_v1_draft#^<linker-ref-anchor>]]'
```

---

## 5. Dead ends (so nobody repeats them)

- Exact-phrase web searches for "tree shaker, not a jelly maker" with software terms
  return only Beck and the dead-code "tree shaking" sense.
- Erasmus/Luther ("laid the egg") and Irish-politics ("shakes the tree … picks up the
  apples") look-alikes contain no jelly and no link to Jackson.
- Steve Yegge, whose Beads and Gas Town ideas SASE borrows: no use of the line found.
- These pages failed to fetch:
  - NYT 1987: fetch refused.
  - *Washington Post* 1987 and Britannica: HTTP 403.
  - *Pittsburgh Post-Gazette*: connection refused.
  - *SFGate* "A tree shaker and a jelly maker try to fix tech": paywall redirect.
  - Both WordReference threads: HTTP 418.
- Bryan's Gmail: no relevant hit for "tree shaker" or "jelly maker". The single
  loose-term hit was an unrelated Send-to-Kindle message.

---

## Sources

- Kent Beck, "One Room At A Time," 2025-01-28: https://newsletter.kentbeck.com/p/one-room-at-a-time
- Kent Beck, "When Should Visual Design Precede Implementation?" (first published 2016-04; reposted 2025-04-04): https://newsletter.kentbeck.com/p/when-should-visual-design-precede
- Kent Beck, "Mechanical Orchard: A New Company With a Long History," 2023-01-10: https://www.mechanical-orchard.com/insights/mechanical-orchard-a-new-company-with-a-long-history
- *Still Burning* S1E1 "Nobody Knows" (transcript): https://stillburningpodcast.com/episodes/nobody-knows.html. The date comes from the RSS feed https://feeds.transistor.fm/still-burning
- Gergely Orosz, "How Kent Beck shapes the software engineering industry," 2026-07-01: https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software
- Michael D. Stankiewicz, "Jesse Jackson," *The Harvard Crimson*, 1988-03-07: https://www.thecrimson.com/article/1988/3/7/jesse-jackson-pbfbor-eight-years-ronald/
- *Washington Post*, "Jackson Playing to the Camera," 1987-12-27 (snippet only): https://www.washingtonpost.com/archive/politics/1987/12/27/jackson-playing-to-the-camera/93acb0c9-0119-40f9-8aad-18b113cc3432/
- American RadioWorks, "Say It Plain: Jesse Jackson" (cites Purnick & Oreskes, NYT Magazine, 1987-11-29): http://americanradioworks.publicradio.org/features/sayitplain/jjackson.html
- Boston.com, "1st Person: Jesse Jackson": http://cache.boston.com/blackhistory/biography/1pjesse/html/1d.htm
- Larry S. Platt, "Jelly maker," *Salon*, 1999-09-14: https://www.salon.com/1999/09/14/jordan/
- OnTheIssues (Rangel memoir excerpt): https://www.ontheissues.org/celeb/Rev__Jesse_Jackson_Principles_+_Values.htm
- Robert L. Borosage, *The Nation*, 2025-11-05: https://www.thenation.com/article/politics/democratic-party-populism-jesse-jackson/
- DeWayne Wickham, "Jackson casts his shadow," 2025-11-20: https://texasmetronews.com/103786/jackson-casts-his-shadow/
- *L'Officiel* (syndicated LA Times obituary), 2026-02-17: https://lofficielifestyle.com/jesse-jackson-powerful-voice-for-equality-has-died/
- *NJ Today* obituary, 2026-02-17: https://njtoday.news/2026/02/17/death-silences-a-voice-for-justice-jesse-jackson-civil-rights-titan-presidential-candidate/
