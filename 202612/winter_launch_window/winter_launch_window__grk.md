# When to publish the first SASE essay around winter break 2026–27

> **Research query:** The first real sase.sh essay is close enough that a 7-day finish is possible. Winter break is coming. On which date or date range should it be released, and how much should date/time selection be expected to move views?

**Date:** 2026-12-08 · **Researcher:** grk · Independent pass. Shared input: the 202605/202606 publishing research, `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`, and `research:202612/sase_sh_publish_runway/sase_sh_publish_runway.md`. New evidence: Hacker News Algolia daily counts for three holiday seasons, 2024–25 Cloudflare Radar holiday traffic, 2026–27 school calendars, and 2026 HN timing studies. No SASE architectural decision dictates a calendar date; `decisions:corpus-before-mechanism` applies only in spirit (do not build scheduling machinery for one post).

## Bottom line

Do not commit to a 7-day finish in order to hit a winter-break jackpot. There is no jackpot on 2026-12-15. Date selection is a real but second-order lever: among reasonable weekday mornings it is roughly **1.5–2.5×** on Hacker News referral. Hitting the HN front page versus missing it is **10–100×**. Essay quality, title, and two to four hours of presence in the thread dominate the calendar.

The winter-break opportunity, such as it is, is **not** next week. It is the low-competition, high-leisure window of **Tuesday 2026-12-29 or Wednesday 2026-12-30**, about 10:00–11:00 America/New_York (15:00–16:00 UTC), **if** the essay is actually ready and you can sit the HN thread. The default if the writing still needs time is **Tuesday 2027-01-05 or Wednesday 2027-01-06** at the same hour. Wednesday 2026-12-16 or Thursday 2026-12-17 is a fine *ordinary* weekday if the manuscript is already proud; it is the last working week before US school break, not a holiday-traffic boost.

Avoid 2026-12-23 through 12-26, 12-31, 2027-01-01, and Friday 2026-12-18.

## What this post is, which is the whole timing problem

Prior research already fixed the launch shape. This is a long first-person engineering essay on a site with no measured audience: one retired July ghost-draft, empty Cloudflare analytics, six GitHub stars, and no RSS subscribers worth counting. Discovery is Hacker News as a regular link (not Show HN), then a staggered human pack: LinkedIn and X/Bluesky on day 0–1, Reddit on days 1–3 after HN confusion is patched on sase.sh, optional mirrors later. The publish-runway consolidation asked for **two to four hours of HN presence** on day 0.

That mix decides the calendar. Timing advice written for B2B newsletters, LinkedIn ads, or SEO blogs is the wrong prior. The question is: which morning gives a long essay the best shot at the HN front page, with you in the thread, without burning the last-mile writing.

## The 2026–27 calendar, which is not "the entire world"

Christmas 2026 is Friday 12-25. New Year's Day 2027 is Friday 01-01. Two Friday holidays produce a long sandwich, not a single synchronized global pause.

| Cluster | Typical window 2026–27 | Source |
| --- | --- | --- |
| US K–12 | Most large districts off **Mon 12-21 through Fri 01-01**; students back **Mon 01-04 or Tue 01-05**. NYC starts Thu 12-24, back Mon 01-04. LAUSD runs through Fri 01-08. Of 125 tracked districts, 99 start 12-21; return is 51 on 01-04 and 52 on 01-05. | District calendars aggregated Oct–Nov 2026 ([schoolstartdates.com/winter-break](https://schoolstartdates.com/winter-break/), [freshcalendars.com](https://freshcalendars.com/news/winter-break-2026-27-school-districts-dates/)) |
| US universities | Example: University of Kentucky academic break Sat 12-19 through Sun 01-10; staff holiday Thu 12-24 through Sun 01-03. | [uknow.uky.edu, 2026-12-03](https://uknow.uky.edu/campus-news/winter-break-parking-and-transit-updates-0) |
| UK / EU universities | Commonly ~18–21 Dec through ~3–8 Jan (York: 19 Dec–3 Jan; KCL: 18 Dec–8 Jan; Vienna: 21 Dec–6 Jan; German lecture pause often 23 Dec–1 Jan). | Published 2026/27 term dates |
| US/EU tech offices | Wind-down week of 12-21; many people gone 12-24 through 01-01; first real desk week **Mon 01-04**, with serious reading more like **Tue 01-05**. | Inferred from the Friday–Friday holiday pair plus the LinkedIn delivery cliff below |
| HN-light regions | Japan Christmas traffic −6%; much of East and Southeast Asia orients around Lunar New Year, not 12-25. India treats 12-25 as a single holiday. Southern-hemisphere schools are in summer. | Cloudflare Radar 2024–25 |

"The entire world's winter break" is overstated. The **HN audience** (US, UK, EU, anglophone tech) does take 12-24 through 01-01 off in large numbers. That is the cluster that matters. Parents of US schoolchildren start disappearing on 12-21, a week before Christmas.

Working-week map from today (Tue 2026-12-08):

| Dates | What it actually is |
| --- | --- |
| **Tue 12-15 – Thu 12-17** | Last ordinary-ish work week for a large fraction of US/EU tech. US schools still in session in most districts. |
| Fri 12-18 | Travel day. Skip. |
| Mon 12-21 – Wed 12-23 | Ghost-town week at many companies; US schools already off. |
| **Thu 12-24 – Sat 12-26** | Offline. Cloudflare's four quietest days of the 2024–25 season included 12-24, 12-25, 12-31, and 01-01. |
| **Mon 12-28 – Wed 12-30** | Classic dead week: offices nominally open, people on couches with laptops. |
| Thu 12-31 – Fri 01-01 | Offline again. |
| Mon 01-04 | Inbox-clearing. Weak for a 5,000-word essay. |
| **Tue 01-05 – Thu 01-07** | First full desk week. LinkedIn and email work. HN submission volume is back to (or above) normal. |

## Hacker News is the discovery channel, so measure it directly

I pulled daily `tags=story` counts from the public Algolia HN API (`hn.algolia.com`) for the 2023–24, 2024–25, and 2025–26 holiday seasons, plus a November 2026 baseline and the first days of December 2026. A story is counted on its UTC created day. `points>=100` is a rough front-page-or-better proxy; `points>=200` is a clear hit.

### Submission volume falls on the holidays; hit *rate* does not collapse

Selected days (total stories / with ≥100 points / with ≥200 points):

| Day | Total | ≥100 | ≥200 | ≥200 rate |
| --- | --- | --- | --- | --- |
| 2025-11-11 Tue (baseline) | 921 | 46 | 24 | 2.6% |
| 2026-11-03 Tue (baseline) | 1,223 | 43 | 24 | 2.0% |
| 2026-11-04 Wed | 1,140 | 57 | 33 | 2.9% |
| **2026-12-01 Tue (this week)** | **1,383** | 53 | 36 | 2.6% |
| 2026-12-02 Wed | 1,261 | 49 | 28 | 2.2% |
| 2025-12-16 Tue | 1,143 | 58 | 31 | 2.7% |
| 2025-12-24 Wed | 728 | 32 | 14 | 1.9% |
| **2025-12-25 Thu Christmas** | **578** | 19 | 13 | 2.2% |
| **2025-12-26 Fri** | **705** | **42** | **23** | **3.3%** |
| **2025-12-29 Mon dead week** | **879** | **48** | **30** | **3.4%** |
| 2025-12-30 Tue | 928 | 39 | 23 | 2.5% |
| 2026-01-05 Mon | 1,123 | 38 | 24 | 2.1% |
| **2026-01-06 Tue** | **1,163** | 38 | **18** | **1.5%** |
| 2026-01-07 Wed | 1,136 | 51 | 30 | 2.6% |
| 2024-12-25 Wed Christmas | 482 | 24 | 16 | 3.3% |
| 2024-12-26 Thu | 593 | 36 | 20 | 3.4% |
| 2024-12-30 Mon | 750 | 46 | 19 | 2.5% |
| 2023-12-19 Tue | 995 | 55 | 25 | 2.5% |
| 2023-12-25 Mon Christmas | 538 | 33 | 17 | 3.2% |
| 2023-12-26 Tue | 615 | 49 | 20 | 3.3% |

What that table says:

1. **Christmas Day cuts submissions ~40–50%** versus a mid-December Tuesday (578 vs 1,143 in 2025; 482 vs ~850–880 in 2024; 538 vs 995 in 2023).
2. **The count of 200-point stories stays in a similar band** (teens to low thirties). The pie does not disappear; there are fewer slices.
3. **Dec 26 and the Mon–Tue of dead week often have a *higher* 200-point rate** than the first Tuesday back in January. 2025-12-26 was 3.3%; 2025-12-29 was 3.4%; 2026-01-06 was 1.5% on 1,163 submissions. January is a launch glut.
4. **Early December 2026 is an unusually crowded HN.** 1,228–1,383 stories/day on Dec 1–4, above the November baseline. The Growth List's Show HN tracker agrees: the partial month of December 2026 (through Dec 6) is **1.8% reaching 50 points**, against 2.9% for the trailing year and 3.3% for January 2026 ([thegrowthlist.co, data through 2026-12-06](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)). Next week is not a quiet opportunity. It is still the crowded season.

### Long essays already do well in dead week

Top stories in those windows, from the same API ranked by points:

- **2025-12-26:** "How uv got so fast" (nesbitt.io) 1,290 points — a personal technical blog. "Maybe the default settings are too high" (raptitude.com) 937 points on Christmas Day. "How we lost communication to entertainment" (ploum.net) 701 points on Dec 27.
- **2025-12-28–30:** "What an unprocessed photo looks like" 2,510 points. "Kidnapped by Deutsche Bahn" (theocharis.dev) 1,187. "Google is dead. Where do we go now?" 1,046. These are leisure-length reads, not product launches.
- **2024-12-26:** Ghostty 1.0, 2,319 points — the canonical "ship on Boxing Day" product post.
- **2024-12-25:** "That's not an abstraction, that's a layer of indirection" (fhur.me) 599 points.
- **First week of January also works**, with more industry news in the mix: tonsky's Tahoe-icons essay 2,487 points on 2026-01-05; "How I program with LLMs" (crawshaw.io) 919 on 2025-01-07; "Mistakes engineers make in large established codebases" (seangoedecke.com) 811 on 2025-01-07.

A reflective "SASE isn't ready; steal the ideas" essay is a **dead-week content type**. It is also a first-week-of-January content type. It is a poor Christmas-Eve content type (you will not be in the thread; the internet is at dinner).

### Hour and weekday, from 2026 studies

These studies are about ordinary weeks. They still set the hour inside whichever date you pick.

- **Syften, 216,816 submissions, March–October 2026:** best hour **15:00–16:00 UTC** (10:00–11:00 ET under US standard time, which is in force in December and January). Average replies 11.79 versus 6.88 in the weakest hour, about **72% more**. Sunday had the highest average replies (12.01) versus Tuesday 9.67. **61.4% of submissions got zero replies.** The top 1% of posts accounted for 44.8% of all replies. ([syften.com, 2026-10-23](https://syften.com/blog/best-time-to-post-on-hacker-news/))
- **The Growth List, 50,160 Show HN posts, year to 2026-12-06:** best busy hour **12:00 ET** (17:00 UTC), 4.1% reaching 50 points versus 2.9% overall (**1.4×** the average, **2.4×** the worst hour at 1.7%). Saturday 3.3% / Sunday 3.2% versus Wednesday 2.6%. Median Show HN: **2 points**. Top 1%: **154+**. This is Show HN, which this essay is not; use it for the shape of the distribution, not as a reason to post at noon instead of 10:00. ([thegrowthlist.co](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news))
- **Submitium, 40,874 Show HN in 2026:** 9:00–noon San Francisco time reached 100 points 2.2% of the time versus 1.0% at 18:00–21:00 SF. Weekends 1.9% versus weekdays 1.6%. ([submitium.com, 2026-11-01](https://submitium.com/blog/show-hn))

Consensus for a **regular link** (this essay): start **10:00–11:00 ET / 15:00–16:00 UTC** on a Tuesday–Thursday, and stay. The hour is chosen so East Coast morning coffee and European afternoon overlap; West Coast is waking as the thread is already moving. Presence beats a 60-minute optimization. Syften's own launch advice: do not post before a meeting, a flight, or sleep.

Sunday's higher reply average is real and is a legitimate experiment for a *follow-up* post. For a first essay that needs you in the thread for hours, a weekday you will actually sit is better than a statistically prettier Sunday you spend with family.

## The rest of the internet during the same weeks

### General traffic

Cloudflare Radar, non-bot HTTP, Christmas 2024 versus the prior week ([blog.cloudflare.com, 2025-02-11](https://blog.cloudflare.com/offline-celebrations-how-christmas-nye-and-lunar-new-year-festivities-shape-online-behavior/)):

- Global: **−19% on 12-25**, **−14% on 12-24**. Those two days, plus 12-31 and 01-01, were the four lowest-traffic days between 2024-10-01 and 2025-02-06.
- United States: **−21% on 12-24, −26% on 12-25**.
- United Kingdom: −22% / −32%. Germany −24% / −16%. France −24% / −24%.
- Hourly dinner collapses in Europe reach 50–67%. US Christmas morning −32% at 09:15 ET in the 2023 analysis.

Dead week (12-27 through 12-30) is **not** in that trough. People come back online after Boxing Day; they are not yet at their desks. That is the HN-shaped hole.

### LinkedIn, email, X

LinkedIn ad delivery in one 2025–26 B2B dataset: the cliff starts **December 23**, not mid-December. Dec 22 ~60% of normal delivery; Dec 23 below 50%; Dec 24 ~35%; Dec 25 ~25% (most expensive CPM of the season); Dec 27–30 a partial recovery around half; Dec 31 ~28%; snap-back **January 2**. Engagement *rate* among the people still scrolling rose about 10–25% between Christmas and New Year, which is a smaller denominator looking busier. ([speedworksocial.com, 2026-11-23](https://speedworksocial.com/linkedin-ads-holidays/))

For this launch, LinkedIn is a day-0/1 pack item, not the discovery engine. Dead-week LinkedIn is weak in absolute reach and fine as a secondary post. If you publish 12-29, still post LinkedIn that morning; do not wait. If you keep a personal email list, **hold the email until 2027-01-05** even if the canonical URL went live in dead week — otherwise it sits under a pile of "back on January 5" autoresponders.

X/Bluesky is low-expectation in the runway research regardless of date. Holiday weeks do not change that.

### Reddit

Prior research already narrowed Reddit: read each sidebar, skip subs that ban AI-focused projects, go after HN has landed. r/programming peaks on weekday US mornings (Postpone: Thursday 11:00 ET; other trackers say Tuesday 09:00–12:00 ET). Holiday-specific Reddit studies for that sub were not found. Treat Reddit as **days 1–3 after HN**, on a weekday morning, not as a reason to pick the publish date.

### SEO and RSS

A new domain with one post does not have a search audience on day one. Publish-hour is irrelevant to Google's recrawl. RSS `guid` is the permalink (already decided: new slug, `date` set on publish). There are no subscribers to time for. SEO is a 2027 problem.

## How large is the date/time effect, really

Three layers, in increasing order of importance.

**Layer 1 — hour and weekday, same week.** Empirical 2026 HN studies put this at about **1.4–2.4×** on the probability of a meaningful score (best busy hour versus average or versus the worst hour). Day-of-week among weekdays is smaller, about **1.2–1.3×**. Syften's reply gap is 72% hour-to-hour, 24% Sunday-versus-Tuesday. Marketing claims of "timing affects success by up to 30%" (TrackMaven, recycled in 2025 listicles) are in the same ballpark and are not HN-specific.

**Layer 2 — holiday week versus a normal week.** For this post the mechanism is **competition, not audience size**. Christmas morning has ~20–30% fewer people on the internet and ~40–50% fewer HN submissions. Dead week keeps a good share of the readers who still browse HN and drops the submitters. Measured 200-point *rates* on 12-26 and 12-29 were as good as or better than the first January Tuesday in the last two seasons. A plausible net on HN referral for a *good* essay in dead week versus the first January week is **on the order of 1.0–1.5×**, not 3×. Christmas Day itself is worse in absolute visitors and worse for your presence; skip it even when the rate looks fine.

**Layer 3 — making the front page at all, and the essay itself.** Median Show HN last year: 2 points. Top 1%: 154+. Syften: 61% of all submissions get zero replies; the top 1% take 45% of replies. That is a **50–100×** gap between a post that connects and a post that does not. Title, first comment, and whether the essay is actually good sit in this layer. So does being in the thread: HN ranks on early velocity; a first comment from the author that is a real note (not a sales pitch) is part of how regular links survive.

For a first post with no residual audience, **almost all week-one views are HN if HN works, and almost none if it does not.** Date selection is a modest input to that binary. It is not a substitute for it.

A rough ranking of what to spend the remaining days on:

1. The essay is proud, in your voice, with a boringly accurate HN title.
2. You can sit the thread for two to four hours after submit.
3. sase.sh is live, OG card works, slug is new, July URL 301s (the runway list).
4. Date and hour, chosen from the three windows below.

Do not invert 1 and 4 to catch winter break.

## The three windows, and the 7-day question

```mermaid
---
title: "Which winter window should this essay take?"
accTitle: "Publish-window decision"
accDescr: "Essay readiness and two to four hours of Hacker News presence choose among 16-17 December, 29-30 December, and 5-6 January."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TD
  Q1{{"`**Proud in 7 days?**`"}}
  Q2{{"`**Sit HN on 29-30 Dec?**`"}}
  Q3{{"`**Ready before 5 Jan?**`"}}
  D16["`**16-17 Dec**<br/>Last working week`"]
  D29["`**29-30 Dec**<br/>Dead week, long reads`"]
  J5["`**5-6 Jan**<br/>Default desk week`"]
  LATER["`**12-14 Jan**<br/>Keep writing`"]
  Q1 -->|Yes, and present| D16
  Q1 -->|No| Q2
  Q2 -->|Yes, and proud| D29
  Q2 -->|No| Q3
  Q3 -->|Yes| J5
  Q3 -->|Not yet| LATER
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class Q1,Q2,Q3 decision
  class D16,D29,J5 outcome
  class LATER muted
```

_Readiness and two to four hours of HN presence pick the window; the calendar does not pick the essay._

### Window A — Wed 2026-12-16 or Thu 2026-12-17, 10:00–11:00 ET

Last ordinary work week before US school break. Tuesday 12-15 is inside the 7-day offer; Wednesday/Thursday are slightly better if you need one more editing pass. This is a **normal good weekday**, competing with a still-busy HN (last mid-December Tuesdays ran 1,000+ stories). People are at desks. You are likely still in work mode and can sit the thread. LinkedIn and a small email list still function.

**Commit to a 7-day finish for this window only if the essay is already close** — outline placed, most sections dictated, remaining work is cut and polish, not invention. A rushed 7-day last mile is how the July ghost-draft happened (agent-drafted, then 41 post-publication commits). Winter break does not pay you back for that.

### Window B — Tue 2026-12-29 or Wed 2026-12-30, 10:00–11:00 ET (the actual holiday play)

This is the date range the question is reaching for. Submissions are down, 200-point rates were *higher* than the first January Tuesday in the last two seasons, and the front page in those days was full of long personal technical posts. You have ~21 days from today, which is enough to finish without a panic sprint if dictation is already moving.

**Binding constraint: you must be able to sit HN.** If 12-28 through 12-30 is family time with no laptop block, skip this window. LinkedIn will under-deliver; accept that and still post the pack item. Hold any email list until 01-05. Do not publish 12-24, 12-25, or 12-26 even if the essay is done on the 23rd — wait for Monday/Tuesday.

Mon 12-28 is acceptable if 12-29 is blocked; Tuesday is the better of the two.

### Window C — Tue 2027-01-05 or Wed 2027-01-06, 10:00–11:00 ET (the default)

People are back. Schools are back in most US districts. LinkedIn delivery has snapped back. HN is crowded again (1,100+ stories/day in early January 2026; Show HN volume that January was the second-highest month in the Growth List year). You get four weeks of writing. You are in work mode for the thread.

Skip Monday 01-04 (inbox-clearing, leftover travel). If 01-05–01-07 is still not proud, slip to **Tue 01-12 or Wed 01-13** rather than forcing it. The January glut is front-loaded.

### Dates to refuse

- Fri 12-18 (travel).
- 12-23 through 12-26 (Cloudflare trough + no presence).
- 12-31 and 01-01 (second trough).
- Weekends as the *primary* submit, unless you already know you will sit a Sunday thread; not for a first essay.
- Any morning you cannot watch `/item?id=` for two hours.

## Publish-morning runbook (date-independent)

This is the runway research, compressed onto whichever window you pick.

1. Canonical URL live on sase.sh *before* the HN submit. Same morning, not the night before with an empty comments page and not the day after with a stale "new" listing.
2. Submit as a regular HN link, 10:00–11:00 ET. Title is the essay's claim in plain language; no "Show HN"; no marketing words.
3. First comment is yours, written in advance in the launch pack: what the post is, what it is not, one honest limitation. Then answer for two to four hours.
4. LinkedIn + Featured, X/Bluesky with the TUI GIF, same day or next morning.
5. Days 1–3: patch sase.sh for anything HN actually misunderstood, then Reddit (one or two subs, after reading the rules). Add the HN URL to the post's `links:` in a one-line republish.
6. If you used Window B, send the email on 01-05. If you used A or C, the email can go the same afternoon.

## Recommendation

**Plan for Window C (2027-01-05 or 01-06) unless the writing is ahead of that.** That is the answer to "do I buckle down in the next 7 days": **no, not for the calendar.** Buckle down on the essay at a pace that produces a post you will still want attached to your name in 2028. If that pace happens to finish before 12-29 **and** you can sit the thread, take Window B. If it is already almost done this week, take 12-16 or 12-17. Do not manufacture a 12-15 deadline to harvest a winter-break effect that next week does not have.

Expect date/time selection to matter **moderately for HN, weakly everywhere else, and much less than the essay.** A good morning in a good window is worth taking. It is not worth a worse post.

## Sources

**Shared SASE input (audited reads):** `research:202612/sase_sh_publish_runway/sase_sh_publish_runway.md`; `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`; `research:202606/sase_blog_launch_strategy_consolidated.md`. `roster:decisions` (no calendar ADR; `corpus-before-mechanism` in spirit).

**Hacker News measurements (this report):** Algolia HN Search API `https://hn.algolia.com/api/v1/search_by_date` and `.../search`, `tags=story`, daily UTC buckets for 2023-12-15–31, 2024-01-01–12, 2024-12-15–2025-01-12, 2025-11-10–14, 2025-12-15–2026-01-12, 2026-11-03–07, 2026-12-01–07. Counts of `points>=50/100/200`. Top-N by points for 2024-12-24–30, 2025-01-06–09, 2025-12-24–2026-01-02, 2026-01-05–08, 2026-11-03–06. Collected 2026-12-08. A 403 rate-limit interrupted one pass; missing days were retried and filled.

**HN timing studies:** [The Growth List, Show HN day/hour, data through 2026-12-06](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news); [Syften, 216,816 posts, 2026-10-23](https://syften.com/blog/best-time-to-post-on-hacker-news/); [Syften HN posting guide, 2026-12-06](https://syften.com/blog/hacker-news-marketing/); [Submitium Show HN 2026, 2026-11-01](https://submitium.com/blog/show-hn); [Alcazar Security summary, 2026-03-14](https://blog.alcazarsec.com/tech/posts/best-time-to-post-on-hacker-news).

**Holiday traffic:** [Cloudflare, offline celebrations 2024–25, 2025-02-11](https://blog.cloudflare.com/offline-celebrations-how-christmas-nye-and-lunar-new-year-festivities-shape-online-behavior/); [Cloudflare, when the world logs off, 2024-12-24](https://blog.cloudflare.com/when-the-world-logs-off-christmas-new-years-and-the-internets-holiday-rhythm/). US 12-24 −21%, 12-25 −26%; global 12-25 −19%.

**Calendars:** [US district winter break 2026–27](https://schoolstartdates.com/winter-break/) (125 districts: 99 start 12-21; returns 01-04 or 01-05); [15 large-district table](https://freshcalendars.com/news/winter-break-2026-27-school-districts-dates/); [UK university term dates 2026–28](https://ukschoolcalendar.co.uk/university-term-dates/); University of York, KCL, Vienna, Innsbruck, Corvinus published 2026/27 breaks; [University of Kentucky winter break notice, 2026-12-03](https://uknow.uky.edu/campus-news/winter-break-parking-and-transit-updates-0).

**LinkedIn / B2B holidays:** [Speedwork Social, LinkedIn ads over the holidays, 2026-11-23](https://speedworksocial.com/linkedin-ads-holidays/) (delivery cliff 12-23, snap-back 01-02). Creator anecdotes about holiday LinkedIn growth are not used as evidence.

**Reddit (secondary):** Postpone r/programming Thursday 11:00 ET; Postwatch Tuesday 09:00–12:00 ET. Not used to pick the canonical date.

**Not used as load-bearing:** Orbit Media annual blogger surveys (frequency and word count, not calendar timing); generic "Tuesday 9am" SEO listicles; TrackMaven "up to 30%" without a public method for 2026.
