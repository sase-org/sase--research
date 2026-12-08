# When to release the first sase.sh essay: the winter-break verdict

> **Research query:** With the world's winter break coming up, on what date(s) should the
> first blog post be released to get the most views, and roughly how important or
> impactful should the choice of release date/time be expected to be? The post can be
> finished within the next 7 days if necessary, but committing to that has to be decided
> now.

![Infographic summarizing the launch decision: default launch Tuesday, January 12, 2027 at 9–11 am ET with a December 15–16 early option gated by a December 13 go/no-go; the holidays trade a smaller audience for less competition; timing rated about 2/10 in importance; and a short pre-launch checklist](winter_launch_window_infographic.png)

## Bottom line

1. **Do not commit to the 7-day sprint for the calendar's sake.** All five researchers,
   querying different data independently, converged on this. There is no winter-break
   views jackpot: no audience metric in four seasons of measured data goes *above*
   normal at any point between Dec 6 and Jan 31 (cld). What falls over the break is
   competition, and on Hacker News — the only channel where that matters — the two
   effects roughly cancel (×0.98–×1.15 of a normal week). See
   [the holiday trough evidence](#the-break-is-a-trough-everywhere-except-hn-odds) and
   [the Hacker News measurements](#hacker-news-competition-falls-faster-than-audience).
2. **Put Tuesday, January 12, 2027 on the calendar today as the committed launch date**
   (Wed Jan 13 / Thu Jan 14 as same-week fallbacks), submitting to HN at **9–11 am ET**
   and staying in the thread for 3–4 hours. This closes `^put-date-calendar` now, which
   is the actual decision the question asked for. See
   [the calendar verdict](#calendar-verdict) and
   [the first-week-vs-second-week tie-break](#first-week-of-january-vs-second-week).
3. **Keep the sprint as an option, not a commitment.** Go/no-go is **Sunday evening,
   Dec 13**: if the full draft passes a whole-read, the intro is written, and you can be
   online 9 am–1 pm ET, launch **Tue Dec 15 or Wed Dec 16** — the last normal pre-break
   week. If not, stay on January 12 with nothing lost. Either way, aim to have a full
   v1 draft by **Sat Dec 19**, so the break is for revision, titles, and launch copy
   rather than invention. The full checklist is in [the plan](#the-plan).
4. **Dec 27–30 is the only genuine "holiday opportunity," and it is best spent as a
   second HN attempt, not the main launch.** Three independent measurements agree a
   story's odds of reaching 100+ points rise ~10–20% that week because submissions fall
   faster than readers — but every non-HN channel is down 20–40%, comment activity is
   down ~25%, and a *mediocre* holiday front-page run (say 35–60 points) registers as
   "significant attention" in HN's dupe checker and blocks a clean resubmission for
   about a year (verified against the [HN FAQ](https://news.ycombinator.com/newsfaq.html)).
   See [the repost asymmetry](#the-repost-asymmetry) and
   [what Dec 29–30 is for](#what-dec-29-30-is-for).
5. **How much does the date matter? Low — about 2/10.** Avoiding the handful of dead
   days (Dec 24–26, Dec 31–Jan 3, overnight ET hours) is worth real money: shipping the
   full multi-channel plan into the trough costs an estimated 10–40% of launch-week
   views. But choosing among the *good* windows (Dec 15–16 vs Jan 5–7 vs Jan 12–14) is
   worth only ±10–35%, and the levers that actually decide the outcome — essay quality,
   title, first screen, author presence, and front-page luck — span **10×–100×**. Pick a
   good-enough date once, then spend everything else on the essay. See
   [the impact analysis](#how-impactful-is-the-date-and-time-choice).

## Calendar verdict

For Dec 2026 – Jan 2027: Christmas and New Year's Day both fall on Fridays, so the
trough runs Thu Dec 24 – Sun Jan 3; most US returns are Mon Jan 4–Tue Jan 5, much of
Europe Jan 6–7.

| Window | Verdict |
| --- | --- |
| **Tue Dec 15 – Thu Dec 17** | ✅ **Early exit** — last normal pre-break week; only if the Dec 13 go/no-go passes |
| Fri Dec 18 – Wed Dec 23 | ❌ Travel day, then ghost-town wind-down; Sun Dec 20 is a usable repost slot |
| Thu Dec 24 – Sat Dec 26 | ❌ Deepest trough; never |
| **Sun Dec 27 – Wed Dec 30** | ⚠️ Best HN odds of the season (+10–20%, near noise) — **second-attempt slot only** |
| Thu Dec 31 – Sun Jan 3 | ❌ Second trough |
| Mon Jan 4 – Fri Jan 8 | ⚠️ Acceptable (HN is normal); inbox backlog, CES Jan 6–9, Epiphany Jan 6 add noise |
| **Sun Jan 10 – Thu Jan 14** | ✅ **Default: Tue Jan 12**, 9–11 am ET; Jan 13–14 fallback; all channels at 100% |
| Fri Jan 15 – Mon Jan 18 (MLK) | ❌ for day 0; Sun Jan 17/Mon Jan 18 fine as repost slots |

```mermaid
---
title: "Which launch window should the first essay take?"
accTitle: "Launch window decision"
accDescr: "One go/no-go decision on Sunday December 13 routes the essay to a December 15-16 early exit or the default January 12 launch; dashed paths show allowed repost windows after a stalled Hacker News attempt."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 240
---
flowchart TD
  Q1{{"`**Pass Dec 13 go/no-go?**`"}}
  DEC["`**Tue Dec 15 - Wed Dec 16**<br/>Last normal pre-break week`"]
  JAN["`**Tue Jan 12, 2027 (default)**<br/>Jan 13-14 fallback, all channels back`"]
  R1["`**Repost slots**<br/>Sun Dec 20, or Dec 27-29 (best HN odds)`"]
  R2["`**Repost slots**<br/>Sun Jan 17 or Mon Jan 18`"]
  Q1 -->|"Yes: whole-read passes,<br/>can sit the HN thread"| DEC
  Q1 ==>|"No (expected)"| JAN
  DEC -.->|"HN stalls"| R1
  JAN -.->|"HN stalls"| R2
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class Q1 decision
  class DEC,JAN outcome
  class R1,R2 muted
```

*Commit to Tuesday, January 12, 2027 today; take the December 15–16 early exit only if
the essay passes a whole-read by Sunday evening, December 13. HN explicitly allows a
small number of reposts of stories that got no attention, so one bad draw is not fatal.
(Rendered with `@mermaid-js/mermaid-cli@12.0.0`, 592 × 588 px, 100% PDF fit.)*

## How impactful is the date and time choice

**Rating: ~2/10.** The five reports' estimates agree within noise once put on the same
scale. Treat timing as downside insurance plus one careful decision, not a growth hack:

| Lever | Rough effect on expected launch views | Source agreement |
| --- | --- | --- |
| Essay quality, title, first screen, author presence in thread | **×10–×100** (front-page cliff: ~100 vs 5,000–25,000+ visits) | all five |
| Single-attempt luck on `/new` | ×2–×10 on an identical URL | cld, gem |
| Legitimate 2nd/3rd HN attempts after a flop | roughly ×2–3 on P(front page) | cld, gem, cdx |
| Avoiding dead zones (Dec 24–26, Dec 31–Jan 3, overnight ET) | protects ~10–40% of expected multi-channel views (cld: 10–25%; gem: 30–60%) | all five |
| Choosing among good windows (Dec 15–16 vs Jan 5–7 vs Jan 12–14) | ±10–35% | all five; my Jan data confirms week 1 ≈ week 2 |
| Hour within 9 am–2 pm ET | ±15% | cld, grk, gem |

Two framing notes from cdx worth keeping: a 20% timing advantage is cancelled by a 20%
quality loss (1.2 × 0.8 = 0.96) — so an uncertain timing edge is never a reason to cut
the strongest example; and for an evergreen essay, launch week is a minority of lifetime
readership anyway, which further shrinks the stakes of this choice. Why the spread is so
wide is covered in [variance dwarfs all of it](#variance-dwarfs-all-of-it).

## The plan

**Today (Dec 8):**

- Put **Tue Jan 12, 2027** on the calendar as the committed launch date (closes
  `^put-date-calendar`).
- Decide to treat the 7-day sprint as optional. Writing pace this week should be set by
  the essay, not the calendar.

**Sunday Dec 13, evening — go/no-go for the early exit.** Go only if *all* hold: the v1
draft passes your whole-read; the intro is written; `just blog-preview` passes without
`--allow-todo`; you can be online 9 am–1 pm ET on Dec 15 or 16. Otherwise stay on
Jan 12 without guilt.

**If January (expected path):**

- Full v1 draft by **Sat Dec 19**; use the break for revision, 3–5 candidate titles
  (plain, ≤80 chars, no hype), the pre-written first HN comment, and the launch-blocking
  `sase_pre_blog` items.
- Week of Jan 4: dress rehearsal — re-derive footnote stats, `just blog-publish` diff
  check, prepare the LinkedIn/Reddit/email copy pack.

**Before any launch day (the two findable gotchas):**

- **Paste the Cloudflare Web Analytics token into `mkdocs.yml`** — it is currently
  `token: ""`, so there would be zero readership data and no way to know whether any of
  this mattered (cld, gem).
- Put an email address in your HN profile — it's how moderators send second-chance-pool
  invites for good posts that got unlucky (gem).

**Launch morning (either window):**

- 8 am ET: scan the HN front page; if a frontier-model or major coding-agent launch
  holds several top-10 slots, slip 24 hours (Tue → Wed → Thu). This can only be judged
  the same morning (cld).
- Verify the canonical URL is live, then submit as a regular link 9–11 am ET, post your
  prepared first comment, and stay present 3–4 hours.
- If it stalls (a handful of points after ~2 hours), do not resubmit the same day. From
  a Dec 15–16 launch, retry Sun Dec 20 or Sun Dec 27–Tue Dec 29; from Jan 12, retry Sun
  Jan 17/Mon Jan 18, then ~a week later with a sharper title. A few attempts, days
  apart, is explicitly sanctioned; never delete-and-repost.
- Hold the researcher emails until **Tue Jan 12 or later** in all scenarios (NeurIPS +
  recess); LinkedIn/X/Bluesky go day 0–1; Reddit days 1–3 after patching anything HN
  misunderstood.

The retry rules follow from [the repost asymmetry](#the-repost-asymmetry).

## Why the recommendation looks like this

### The launch context that drives it

This is a cold-start launch: first real essay on `sase.sh`, effectively no existing
audience (≈6 GitHub stars, no analytics, no subscribers). Per
`research:202612/sase_sh_publish_runway/sase_sh_publish_runway.md`, discovery is Hacker
News as a regular link on day 0 (with 2–4 hours of comment presence), LinkedIn and
X/Bluesky day 0–1, Reddit and short emails to `agent_swe`/SASE-vision paper authors days
1–3, optional mirrors day 7+. For an unknown author, launch-week views are close to
binary: a front-page run delivers roughly 5,000–25,000 visits; a miss delivers tens to
low hundreds. So HN dynamics dominate the date choice, and the other channels are
tie-breakers.

### The break is a trough everywhere except HN odds

- **General traffic:** Cloudflare measured global non-bot traffic down **19% on Dec 25**
  and **14% on Dec 24** (US −21%/−26%); those days plus Dec 31/Jan 1 were the four
  quietest of the whole season
  ([Cloudflare](https://blog.cloudflare.com/offline-celebrations-how-christmas-nye-and-lunar-new-year-festivities-shape-online-behavior)).
- **Developer reading:** weekday-matched Wikipedia pageviews for eight programming
  topics fall to 0.70–0.77 of normal Dec 24–30 and 0.63 over New Year's, not recovering
  fully until the second week of January (cld's original measurement).
- **LinkedIn/B2B:** delivery cliff starts ~Dec 23, bottoms around Christmas and New
  Year's Eve, snaps back Jan 2 and is fully normal by week 2 of January (grk, gem).
- **Email:** academic and corporate inboxes are at their worst Dec 21–Jan 4;
  additionally the paper authors on the outreach list are at **NeurIPS 2026 right now**
  (Sydney Dec 6–12; Atlanta/Paris satellites Dec 9–13 — verified at
  [neurips.cc](https://neurips.cc/Conferences/2026/Dates)), then on winter recess. Hold
  researcher emails for the week of Jan 11 regardless of when the post goes live.
- **Weekly newsletters:** the Friday send slots that re-amplify an HN hit collide with
  Fri Dec 25 and Fri Jan 1 this season; a Jan 12–14 hit feeds the normal Fri Jan 15
  cycle (gem).
- **"The entire world's winter break" is overstated** (grk): the synchronized pause is a
  US/UK/EU anglophone-tech phenomenon — which happens to be the HN audience. Much of
  Asia orients around Lunar New Year, and the Southern Hemisphere is in summer.

### Hacker News competition falls faster than audience

Measured three ways: three researchers independently queried the HN Algolia API across
3–4 holiday seasons and got the same shape:

| Measurement (independent) | Holiday-gap finding |
| --- | --- |
| cdx: pooled Dec 24–30 vs Dec 10–16, 3 seasons, UTC days | Submissions −23%; share of stories reaching ≥100 points **4.68% → 5.39%** (+15% relative). Dec 27–30 vs Dec 13–16: +9.6% relative, mostly driven by one season. |
| cld: weekday-matched daily ratios, 4 seasons, ET days | Dec 27–30 is the best expected-value window of the season at **≈ ×1.14, inside the noise**; comments (active users) −23–27%; top stories keep 85–94% of normal points. |
| grk: per-day counts, 3 seasons | Dec 26/Dec 29 reach ≥200 points at 3.3–3.4% of submissions vs ~2.5% mid-December baselines; Christmas Day cuts submissions 40–50%. |

Long personal essays demonstrably work in dead week — "How uv got so fast" (1,290
points, Dec 26, 2025), Ghostty 1.0 (2,319 points, Dec 26, 2024), Yegge's "Welcome to Gas
Town" (354 points, Jan 1, 2026) — but the known successes skew toward authors with
existing followings, and the holiday gap buys *odds*, not audience (gem, cld).

### The repost asymmetry

This is gem's find, verified. The HN FAQ states, *"If a story has not had significant
attention in the last year or so, a small number of reposts is ok. Otherwise we bury
reposts as duplicates."* A total flop (1–3 points) can be legitimately resubmitted
later, and moderators run a second-chance pool; a lukewarm holiday front-page run
cannot. That makes Dec 27–30 a poor slot for the *first* attempt (it caps the ceiling
while consuming the URL's clean shot) and an excellent slot for a *second* attempt after
a mid-December flop, where the downside is already spent.

### Hour and day of week

2026 datasets agree more than they disagree: the usable band for a regular-link essay is
**9–11 am ET (14:00–16:00 UTC) Tuesday–Thursday**, when US East Coast morning overlaps
the European afternoon and the voter pool is largest.
[Syften's 216,816-post study](https://syften.com/blog/best-time-to-post-on-hacker-news/)
puts the best hour at 15:00–16:00 UTC (×1.7 vs the worst hour); hour-of-day spread
across waking hours is only ~±15–25%, and day-of-week among weekdays ~±10%. The only
robust penalty is overnight ET (~×0.5). Sundays show genuinely higher per-post
engagement (Syften: 12.0 vs 9.7 average replies; cld: +30% odds of 100 points on ~25%
fewer points), and gem's staggered variant (HN on Sunday Jan 10, everything else Tuesday
Jan 12) is a reasonable minority option — but grk's caution wins for a first essay: pick
the morning you can actually sit the thread for 3–4 hours, which beats a statistically
prettier slot.

### Variance dwarfs all of it

The same essay URL has scored 2 and 421 points on different days (Mario Zechner's
coding-agent essay: seven submissions Dec–Jan at 1–4 points, the eighth at 421, on a
Sunday at 4:30 am). Median HN submission: 2 points; ~8% of stories reach the front page;
61% of submissions get zero replies; the top 1% absorb 45% of replies (cld, gem, grk
citing Pith & Pip's 384,871-post analysis, Ankle's 13,159-post tracking, and Syften).
Topic crowding matters more than the calendar too: agentic-coding stories currently run
8–10% of all HN submissions (~70–100/day) and reach 100 points *less* often than average
(2.3–3.4% vs 4–5%), so the title has to say something the other seventy posts that day
don't (cld).

## The two disagreements resolved

### First week of January vs second week

grk and mus recommended **Jan 5–7** (first full desk week, fresh-start intent, pre-glut);
cld, gem, and cdx recommended **Jan 10–14** (CES Jan 6–9 and media days Jan 4–5,
Epiphany Jan 6 in parts of Europe, Jan 4–5 inbox backlog, LinkedIn's week-2 surge). I
measured the HN side directly: Tue–Thu of the first vs second full work week of January,
three seasons, HN Algolia counts (collected 2026-12-08, exhaustive):

| Season | Week 1 (Tue–Thu): ≥100 / stories | Week 2 (Tue–Thu): ≥100 / stories |
| --- | --- | --- |
| 2024 (Jan 2–4 vs 9–11) | 153 / 2,644 (5.79%) | 151 / 3,245 (4.65%) |
| 2025 (Jan 7–9 vs 14–16) | 104 / 2,590 (4.02%) | 126 / 2,796 (4.51%) |
| 2026 (Jan 6–8 vs 13–15) | 132 / 3,415 (3.87%) | 148 / 3,387 (4.37%) |
| **Pooled** | **389 / 8,649 (4.50%)** | **425 / 9,428 (4.51%)** |

**On HN the two weeks are statistically identical** (the direction even flips by
season), so grk's "January glut is front-loaded" worry and gem's "week 2 is prime HN"
claim are both overstated. The tie is broken by everything else: week 2 avoids
CES/Epiphany/inbox-triage noise on the secondary channels, catches recovered LinkedIn
and researcher inboxes, feeds a normal Friday newsletter cycle, and buys four more
writing days. Hence **Jan 12 default, with Jan 5–7 acceptable** if the essay is done and
waiting feels worse than launching.

### What Dec 29-30 is for

grk called Dec 29–30 "the actual holiday play"; cdx a defensible third option; mus a
soft-launch-only slot; cld and gem restricted it to a second attempt. The verified
[dupe-checker asymmetry](#the-repost-asymmetry) settles it: **use Dec 27–30 (best: Sun
Dec 27–Tue Dec 29) as the second-attempt slot if a Dec 15–16 launch stalls**, where its
improved odds are pure upside — not as the primary launch, where it caps the ceiling,
mutes every other channel, and can lock the URL out of a January retry.

## Limitations

- HN points and comments are proxies for readers, not pageviews; no cross-season HN
  referral-traffic data exists in any of the five reports.
- All holiday measurements are observational calendar comparisons over 3–4 seasons, not
  randomized; topic mix shifts over the holidays could move a personal essay's odds
  differently from the base rate.
- 2026–27's Friday/Friday holiday geometry has no exact analog in the measured seasons;
  windows were matched by weekday, not by identical layout.
- The 2025–26 agentic-coding surge coincided with specific product moments (including
  holiday usage promotions from Anthropic and OpenAI); no 2026 promotion had been
  announced as of Dec 2, and the topic is now substantially more crowded on HN.
- My January week-1/week-2 comparison uses UTC day boundaries and Tue–Thu windows;
  other reasonable definitions (full weeks, ET boundaries) were checked by cdx and cld
  with the same null result, but none isolates causality.

## Research question and inputs

The lead researcher's statement of the question:

> **Research question:** With the world's winter break coming up, on what date(s) should
> the first blog post be released to maximize views, and how important should the
> date/time selection be expected to be? A 7-day finish (by ~Tue Dec 15) is possible but
> must be committed to now.

**Date:** 2026-12-08 (Tuesday) · **Lead researcher**, consolidating five independent
reports — [cdx](winter_launch_window__cdx.md), [cld](winter_launch_window__cld.md),
[grk](winter_launch_window__grk.md), [mus](winter_launch_window__mus.md),
[gem](winter_launch_window__gem.md) — plus original verification of
[the two points where they disagreed](#the-two-disagreements-resolved). The SASE
decisions roster was checked by every researcher and by me: all 32 records are
architectural; none governs release scheduling.

## Sources

**The five constituent reports** (this directory), each with full per-source citations:
[cdx](winter_launch_window__cdx.md) — original 45-query Algolia holiday analysis with
reproduction script; [cld](winter_launch_window__cld.md) — four-season weekday-matched
HN/Wikipedia dataset (`cld_data/`, chart `holiday_window__cld.png`), comparable-essay
submission histories, topic-crowding counts; [grk](winter_launch_window__grk.md) —
per-day season tables, 2026–27 school/university calendars, 2026 HN timing studies;
[mus](winter_launch_window__mus.md) — publishing-industry studies, fresh-start-effect
literature, January search-surge evidence; [gem](winter_launch_window__gem.md) —
dupe-checker asymmetry, newsletter/NeurIPS/CES calendar collisions, channel-by-channel
playbook.

**Lead-researcher verification (2026-12-08):**

- HN Algolia API, January week-1 vs week-2 counts
  ([table above](#first-week-of-january-vs-second-week)): six Tue–Thu windows,
  `tags=story`, UTC boundaries, thresholds 0/100, all counts exhaustive
  (`hn.algolia.com/api/v1/search`).
- [HN FAQ](https://news.ycombinator.com/newsfaq.html) — repost/duplicate policy
  [quoted verbatim above](#the-repost-asymmetry).
- [NeurIPS 2026 dates](https://neurips.cc/Conferences/2026/Dates) — Sydney Dec 6–12;
  Atlanta and Paris satellites Dec 9–13.

**Key shared external sources:**
[Cloudflare holiday traffic analyses](https://blog.cloudflare.com/offline-celebrations-how-christmas-nye-and-lunar-new-year-festivities-shape-online-behavior)
([2024 edition](https://blog.cloudflare.com/when-the-world-logs-off-christmas-new-years-and-the-internets-holiday-rhythm));
[Syften HN timing study](https://syften.com/blog/best-time-to-post-on-hacker-news/);
[The Growth List Show HN tracker](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news);
[CES 2027 dates](https://www.ces.tech/plan-your-visit/dates-and-hours/);
[HN submission guidelines](https://news.ycombinator.com/newsguidelines.html);
[dang on the second-chance pool](https://news.ycombinator.com/item?id=26998308);
front-page traffic reports from
[Simon Willison](https://simonwillison.net/2023/Feb/17/analytics/),
[ma.ttias.be](https://ma.ttias.be/the-frontpage-hacker-news-stats-graphs-analysis/), and
[solene](https://dataswamp.org/~solene/2021-07-27-hacker-news-impact.html).

**Local context:** `research:202612/sase_sh_publish_runway/sase_sh_publish_runway.md`
(launch channel order); `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`
(writing plan); `roster:decisions` (no governing record).
