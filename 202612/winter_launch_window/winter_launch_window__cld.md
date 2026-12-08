# When to release the SASE essay over the 2026–27 winter break (cld)

> **Research query:** I'm finally making progress on the first blog post and want to
> start planning a release date. The entire world's winter break is coming up, so I
> figure there is probably an opportunity to increase the amount of views I get by
> releasing on a particular date / a particular date range. I can really buckle down and
> get this blog post done in the next 7 days if necessary (but I need to know now if I'm
> going to commit to that). Help me determine on what date(s) I should release the blog
> post, and give me a rough analysis of how important/impactful I should expect this
> date/time selection to be.

![Over the holidays, HN gets easier to reach while every audience shrinks](holiday_window__cld.png)

**Caption.** Weekday-matched ratios to a normal week, averaged over four holiday seasons
(2022–23 through 2025–26). In the Dec 24 – Jan 1 trough, a Hacker News story is 15–22%
more likely to reach 100 points, because submissions drop faster than readers. A typical
front-page story still collects 5–13% fewer points, and developer reference reading
(Wikipedia programming articles) falls 23–37%. Data: HN Algolia API and Wikimedia
pageviews. Scripts and daily data are in `cld_data/`.

## Bottom line

1. **The winter break is not a views opportunity.** I measured four seasons, and no
   audience metric goes _above_ normal at any point between Dec 6 and Jan 31. What falls
   is competition. On Hacker News the two effects roughly cancel (expected payoff ×0.98
   to ×1.14 of normal). Everywhere else the break is simply a trough: developer reading
   is down 19–37% from Dec 20 to Jan 1, and LinkedIn sessions bottom out on New Year's
   Eve. Inboxes are also full of out-of-office replies, which hurts the launch plan's
   emails to paper authors.
2. **The date is a second-order lever, worth roughly ±10–20%.** Within normal weeks, day
   of week and hour of day move HN's expected payoff by about ±10%. By contrast, the
   _same_ coding-agent essay (Mario Zechner's pi post) scored 2–4 points on each of its
   first six HN submissions in December 2025 and 421 points on Feb 1, 2026. Title,
   framing, quality, and luck span about 100×; the calendar spans about 1.2×.
3. **Don't commit to the 7-day sprint because of the calendar.** The sprint's target
   window (Tue Dec 15 – Wed Dec 16) and the post-break window (Tue Jan 12 – Thu Jan
   14, 2027) are statistically indistinguishable on HN. January is slightly better for
   the slower channels in your day 1–7 rollout. Sprint only if the essay would genuinely
   be finished, not just published, by Sunday Dec 13.
4. **Recommended dates:**
   - **Early exit (only if the go/no-go passes Sun Dec 13):** submit to HN **Tue Dec 15
     or Wed Dec 16, 9–11 am ET**.
   - **Default (put this on the calendar today):** **Tue Jan 12, 2027, 9–11 am ET**,
     with Wed Jan 13 and Thu Jan 14 as same-week fallbacks.
   - **Never for the main launch:** Mon Dec 21 – Sun Jan 3. The trough is fine for a
     _second_ HN attempt if the first flops (Sun Dec 27 – Tue Dec 29 is the best HN
     window of the season), but bad for everything else.
5. **These four things matter more than the date.** (a) The HN title and first screen of
   the essay. (b) Being online for 3–4 hours after submitting. (c) A repost plan: HN
   explicitly allows a small number of reposts of stories that got no attention, so one
   bad draw is not fatal. (d) Wiring up the **Cloudflare analytics token, which is still
   `token: ""` in `mkdocs.yml`**. Without it you cannot tell whether the date mattered,
   or whether anyone read the post at all.

## Context this report assumes

- **What is being launched.** The SASE essay ("SASE isn't ready; steal the ideas"),
  posted to sase.sh under the canonical-first plan from
  `research:202612/sase_sh_publish_runway/sase_sh_publish_runway.md`: Hacker News
  (regular link, not Show HN) on day 0; LinkedIn and X/Bluesky on day 0; Reddit and
  short emails on days 1–3; optional mirrors (Medium, DEV, Hashnode) from day 7.
- **What is ready.** The publish pipeline from that report has landed in sase:
  `tools/blog_import`, `just blog-preview`/`blog-publish`/`blog-verify-live`,
  `footnotes`, `post_excerpt: required`, and the July post's retirement. The site is not
  the bottleneck. The analytics token is the one missing launch-day input.
- **What is not ready.** As of today, `~/bob/sase_blog_contents.md` is still a 622-word
  spine with 17 `TODO`s. The album is triaged into anchor/fold, and `^put-date-calendar`
  ("Put a date on the calendar for blog post!") was opened this morning. A 7-day finish
  means dictating essentially the whole essay this week.
- **Who reads it.** You have effectively no existing audience (6 GitHub stars at the
  last check, and no analytics). For an unknown author, almost all launch-week views
  come from a Hacker News front-page appearance, if one happens. So HN dynamics dominate
  this analysis, and the other channels are tie-breakers.
- **Governing decisions.** I checked the `decisions` roster. All 32 records are
  architectural, and none governs publishing cadence or timing.

## Evidence

### 1. Hacker News over four holiday seasons

**Method.** I queried the public HN Algolia API for every day from mid-November to Jan
31 in four seasons (2022–23, 2023–24, 2024–25, 2025–26), using US Eastern day
boundaries. Each day got five metrics: story submissions, stories that ended at ≥100
points, comments, and the points of the day's top 30 stories (median and sum). Each day
is compared with the **same weekday** in that season's normal weeks (Nov 10 – Dec 5
excluding Thanksgiving week, plus Jan 12–31). That way, holidays falling on weekends
don't distort the comparison.

| Period           | Submissions | Comments | Top-30 pts (sum) | Typical top-30 story (median pts) | P(story ≥100 pts) vs normal | HN EV proxy\* |
| ---------------- | ----------- | -------- | ---------------- | --------------------------------- | --------------------------- | ------------- |
| Dec 6–12         | 0.95        | 0.95     | 0.99             | 1.01                              | ×0.97                       | 0.98          |
| Dec 13–19        | 0.95        | 0.95     | 0.99             | 1.00                              | ×1.01                       | 1.01          |
| Dec 20–23        | 0.91        | 0.87     | 0.95             | 0.94                              | ×1.05                       | 0.99          |
| **Dec 24–26**    | **0.65**    | **0.73** | 0.87             | **0.85**                          | **×1.22**                   | 1.04          |
| **Dec 27–30**    | 0.83        | 0.91     | 0.95             | 0.98                              | **×1.16**                   | **1.14**      |
| **Dec 31–Jan 1** | **0.74**    | **0.77** | 0.93             | 0.94                              | ×1.15                       | 1.08          |
| Jan 2–10         | 0.98        | 0.99     | 1.02             | 1.04                              | ×1.02                       | 1.06          |
| Jan 11–31        | 1.03        | 1.02     | 1.00             | 1.00                              | ×0.99                       | 0.99          |

\* _EV proxy_ = (relative chance of reaching 100 points) × (relative points of a typical
top-30 story). It is a rough stand-in for "expected attention per submission". Values
within about ±0.1 of 1.0 are inside the noise of four seasons.

What this shows:

- **HN's holiday dip is shallow and short.** Through Dec 23, HN is essentially normal:
  top-30 points are 0.95–0.99 of normal and comments 0.87–0.95. The real dip is only Dec
  24–26 and Dec 31–Jan 1. Even then, top stories keep 85–94% of their usual points,
  because the front page turns over more slowly and each surviving story sits there
  longer.
- **Competition falls faster than audience.** Submissions drop 26–35% on the holidays,
  while points on top stories drop only 6–15%. A given story's chance of reaching 100
  points rises 15–22%. This is the real "opportunity" in your intuition, but it buys
  _odds_, not audience.
- **Net: roughly neutral.** The best HN period of the whole season is Dec 27–30, at
  about +14%, and that is near the edge of the noise. Jan 2–10 is already back to normal
  on HN.
- **Comments, the best proxy for logged-in active users, fall more than points.** They
  are down 23–27% on the holidays. Expect a holiday launch to draw fewer comments and
  less discussion, even if the point total looks normal.

### 2. Everywhere other than HN, the break is just a trough

- **Developer reference reading.** I used Wikimedia pageviews for Python, Git, Rust,
  JavaScript, Kubernetes, Docker, SQL, and Large language model, weekday-matched the
  same way over the same four seasons. Results: Dec 13–19 is 0.89 of normal, Dec 20–23
  is 0.81, Dec 24–26 is 0.70, Dec 27–30 is 0.77, Dec 31–Jan 1 is 0.63, Jan 2–10 is 0.90,
  and Jan 11–31 is 1.03. Work-adjacent technical reading falls earlier, deeper, and
  longer than HN, and it doesn't fully recover until the second week of January. (Some
  2024–25 articles were rate-limited, so these figures pool roughly 6–8 articles per
  season. Treat them as ±0.05.)
- **General internet.** Cloudflare's 2024 holiday analysis found worldwide traffic down
  19% on Dec 25 and 14% on Dec 24 versus the prior week. Christmas Eve was the biggest
  offline moment in most of Europe, and the largest New Year's drops were in Latin
  America
  ([Cloudflare](https://blog.cloudflare.com/when-the-world-logs-off-christmas-new-years-and-the-internets-holiday-rhythm)).
- **LinkedIn.** LinkedIn's own data shows a dip in overall sessions over Christmas, with
  the biggest dip on New Year's Eve. B2B ad engagement had recovered above November
  levels by the second week of January
  ([Social Media Today on LinkedIn's data](https://www.socialmediatoday.com/news/linkedin-publishes-new-data-on-ad-engagement-for-b2b-brands-over-the-holida/569548)).
  The data is old (2018–19) and from a source with a stake in it, but the direction
  matches everything else.
- **Email to researchers** (the launch plan's short list of `agent_swe` and SASE-vision
  paper authors). Academic and corporate inboxes are at their worst from Dec 21 to
  Jan 4. Emails sent then get buried under out-of-office replies and the January
  backlog.
- **Reddit.** I found no measurement of holiday browsing on Reddit; only Reddit's own
  marketing material on holiday shopping showed up. Treat it as unknown, probably flat.

### 3. Day of week and hour of day (2026 data)

**Day of week.** Daily means from Feb 1 to Dec 7, 2026, excluding Thanksgiving week:

| Day | Submissions | Comments | Median top-30 pts | P(≥100 pts) | EV proxy (normalized) |
| --- | ----------- | -------- | ----------------- | ----------- | --------------------- |
| Mon | 1,097       | 11,112   | 327               | 4.4%        | 1.09                  |
| Tue | 1,216       | 12,113   | 345               | 4.0%        | 1.04                  |
| Wed | 1,169       | 11,471   | 337               | 4.0%        | 1.02                  |
| Thu | 1,162       | 11,209   | 319               | 4.0%        | 0.96                  |
| Fri | 1,010       | 10,625   | 296               | 4.4%        | 0.98                  |
| Sat | 728         | 8,012    | 244               | 4.8%        | 0.88                  |
| Sun | 748         | 8,320    | 263               | 5.2%        | 1.03                  |

The same pattern holds as for the holidays: weekends are easier to reach (Sunday +30%
odds) but smaller (−20 to −30% points). Every day except Saturday lands within ±10% of
the mean, which is consistent with published analyses that found no reliable "best day"
([chanind, 2019](https://chanind.github.io/2019/05/07/best-time-to-submit-to-hacker-news.html);
[Schaefer](https://medium.com/@mi.schaefer/what-is-the-best-time-to-post-to-hacker-news-829fad3eac71)).
Tue–Wed has a practical edge for _your_ plan: it leaves the rest of the work week for
the day 1–3 channels.

**Hour of day.** I sampled 79,791 stories from 2026 (every 4th day, Jan 12 – Nov 21).
The chance of reaching 100 points ranges only from 3.2% to 5.2% by Eastern hour. The
best band is 9 am – 2 pm ET (4.2–5.2%), even though that is when most stories are
submitted, because that is when most voters are online. The old advice to post at night
to dodge competition doesn't show up in 2026 data. Pick a time in 9–11 am ET that lets
you be present for the next 3–4 hours.

### 4. The topic: agentic coding around last year's break

- **The 2025 break was an agentic-coding tinkering week.** Anthropic doubled Pro/Max
  limits (claude.ai, Claude Code, Claude in Chrome) Dec 25–31, 2025, and OpenAI did the
  same for Codex through Jan 1
  ([Claude Help Center](https://support.claude.com/en/articles/13163666-holiday-2025-usage-promotion);
  [The Register](https://www.theregister.com/2026/01/05/claude_devs_usage_limits/)). On
  HN, stories with "Claude Code", "coding agent(s)", "Codex", or "agentic" in the title
  held a steady 5.9–6.4% share of submissions through the break. The share then jumped
  to 7.4% the week of Jan 5 and to 9–11% by late January to mid-February 2026, as people
  came back and wrote up what they had built.
- **Several high-profile AI-coding essays used the year-end window:** Karpathy's "LLM
  Year in Review" (Dec 19, 384 pts), Simon Willison's "2025: The Year in LLMs" (Dec 31,
  940 pts), and Steve Yegge's "Welcome to Gas Town" (Jan 1, 354 pts). All three authors
  already have large followings, so these show the audience exists over the break, not
  that an unknown author can reach it then.
- **No 2026 holiday promotion had been announced as of Dec 2**
  ([claudekit summary](https://claudekit.app/blog/claude-holiday-usage-limits-2026)), so
  don't plan around a repeat.
- **The topic is crowded now.** Over the last nine weeks (Oct 5 – Dec 6, 2026), about
  500–700 agentic-coding stories were submitted to HN _per week_ (about 300 in
  Thanksgiving week). That is typically 8–10% of all submissions, and only 2.3–3.4% of
  them reached 100 points, against 4–5% for HN overall. In-topic competition, roughly
  70–100 rival submissions a day, matters far more than the calendar. The title has to
  say something no other coding-agent post says.

### 5. Variance dwarfs the calendar

Every submission of comparable essays I found (all by individuals, about their own
agentic-coding setups):

| Essay                                                                            | Submissions → result                                                                       | When the hit happened         |
| -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ | ----------------------------- |
| Mario Zechner, _What I learned building an opinionated and minimal coding agent_ | 7 submissions Dec 2 – Jan 23 scored **1–4 pts**; the 8th scored **421 pts / 173 comments** | Sun Feb 1, 2026, ~4:30 am ET  |
| Boris Tane, _How I use Claude Code_                                              | 1 → **976 pts**                                                                            | Sat Feb 21, 2026, ~7:30 pm ET |
| sshh.io, _How I use every Claude Code feature_                                   | 1 → **534 pts**                                                                            | Sat Nov 1, 2025, ~8 pm ET     |
| Maggie Appleton, _Gas Town's agent patterns…_                                    | 1 → **403 pts**                                                                            | Fri Jan 23, 2026              |
| Steve Yegge, _Welcome to Gas Town_                                               | 1st → **354 pts**; 2nd (8 h later) → 14 pts                                                | Thu Jan 1, 2026 (a holiday)   |

Lessons:

- **The same URL can score 2 or 421.** The difference was not the season. Pi's
  popularity had grown in between, and the draw was luck.
- **The big hits landed on "bad" days:** Saturday evenings, a Sunday 4:30 am, and New
  Year's Day.
- **Reposting is legitimate.** The HN FAQ says that if a story has not had significant
  attention, "a small number of reposts is ok". Moderators also run a second-chance pool
  that re-surfaces good stories that were missed
  ([HN FAQ](https://news.ycombinator.com/newsfaq.html);
  [dang on the second-chance pool](https://news.ycombinator.com/item?id=26998308)).

**Expected traffic.** Reported numbers for a front-page appearance range from about
2,000 to about 50,000 visits. Most fall around 5,000–15,000, and they depend mostly on
how many hours the story stays near the top
([Simon Willison](https://simonwillison.net/2023/Feb/17/analytics/);
[ma.ttias.be](https://ma.ttias.be/the-frontpage-hacker-news-stats-graphs-analysis);
[solene](https://dataswamp.org/~solene/2021-07-27-hacker-news-impact.html)). A miss
means tens to low hundreds of visits from your own shares. That bimodal gap, not the
date, is what decides your launch week.

## The 2026–27 calendar, window by window

Christmas Day is a **Friday** this year and New Year's Day is a Friday, so the trough
runs from Thu Dec 24 to Sun Jan 3. Most US workers return Mon Jan 4. Much of Europe
returns around Jan 6–7. CES is Jan 6–9 in Las Vegas, with media days from Jan 4
([CES](https://www.ces.tech/About-CES/Dates-and-Hours.aspx);
[audioXpress](https://audioxpress.com/news/ces-returns-january-with-ai-connected-mobility-and-new-opportunities-for-audio)).

| Window                      | HN                                               | Other channels (LinkedIn, Reddit, email, mirrors)                                     | Verdict                                     |
| --------------------------- | ------------------------------------------------ | ------------------------------------------------------------------------------------- | ------------------------------------------- |
| **Tue Dec 15 – Wed Dec 16** | Normal (EV ≈1.0)                                 | Normal for days 0–3; mirrors (day 7) land in the trough, which costs little           | ✅ **Early exit**, only if done             |
| Thu Dec 17 – Sun Dec 20     | Normal                                           | Days 1–3 run into the weekend before Christmas week; many people start PTO Fri Dec 18 | ⚠️ HN only; good _repost_ slot (Sun Dec 20) |
| Mon Dec 21 – Wed Dec 23     | ~0.95; comments −13%                             | Reading −20%; inboxes start filling with out-of-office replies                        | ❌ Main launch                              |
| Thu Dec 24 – Sat Dec 26     | Odds +22%, payoff −15%                           | Deepest trough (reading −30%)                                                         | ❌                                          |
| **Sun Dec 27 – Wed Dec 30** | **Best HN EV of the season (≈+14%, near noise)** | Reading −23%; LinkedIn and email weak                                                 | ⚠️ **Second-attempt slot** only             |
| Thu Dec 31 – Sun Jan 3      | Odds +15%, comments −23%                         | Reading −37%; New Year's Eve is LinkedIn's low                                        | ❌                                          |
| Mon Jan 4 – Fri Jan 8       | Normal (≈1.06)                                   | Reading −10%; Europe partly out until ~Jan 6; post-break backlog; CES noise           | ⚠️ Acceptable, not ideal                    |
| **Sun Jan 10 – Thu Jan 14** | Normal                                           | Fully normal (reading 1.03); full work week for days 1–7                              | ✅ **Default**                              |
| Mon Jan 18 (US MLK Day)     | Slightly weekend-like                            | US-only holiday                                                                       | Fine for a repost                           |

## How much does the date matter? A rough model

Expected launch-week views ≈ **P(front page) × views if front page + trickle**. Each
lever is a multiplier on that expectation:

| Lever                                             | Rough multiplier                                      | Evidence                                           |
| ------------------------------------------------- | ----------------------------------------------------- | -------------------------------------------------- |
| Holiday trough vs normal week, **HN**             | ×0.95 – ×1.15                                         | Section 1                                          |
| Holiday trough vs normal week, **other channels** | ×0.6 – ×0.8                                           | Section 2                                          |
| Day of week (excluding Saturday)                  | ×0.95 – ×1.10                                         | Section 3                                          |
| Hour of day (within US daytime)                   | ×0.85 – ×1.15                                         | Section 3                                          |
| A 2nd and 3rd HN attempt after a flop             | roughly ×2–3 on P(front page)                         | Section 5; FAQ allows it                           |
| Title, framing, first screen, essay quality       | ×10 – ×100                                            | Same URL: 2 → 421 pts                              |
| Big AI launch on the same morning                 | can roughly halve the odds for an agentic-coding post | Topic crowding (Section 4); judgment, not measured |

**Rating: low importance (about 2/10).** Picking the "best" date over a merely fine one
is worth maybe 10–20% of expected views. Launching the whole multi-channel plan inside
Dec 21 – Jan 3 costs perhaps 10–25% overall: HN is roughly neutral and every other
channel is down 20–40%. That is smaller than the cost of publishing a visibly rushed
essay, and an order of magnitude smaller than the title/quality lever. The calendar
decision is "avoid a handful of bad days, then stop optimizing".

## Should you commit to the 7-day sprint?

**Not for the date's sake.** The sprint buys a Dec 15–16 slot that is statistically the
same as Jan 12–14 on HN and slightly worse for the slower channels. What you'd trade for
it is essay quality. The essay is still a 620-word spine, and the prior album-to-v1
research ended on whole-read checkpoints and writing the intro last.

But a deadline also has value as a forcing function: this project's history shows that
capture and planning expand to fill open time. So my recommendation is a **committed
date plus an optional early exit**, not "whenever it's ready":

1. **Today:** put **Tue Jan 12, 2027** on the calendar as the committed launch date.
   This closes `^put-date-calendar`.
2. **Sprint if you want to, as an option rather than a commitment.** Go/no-go is **Sun
   Dec 13, evening**. Go only if all of these hold: the v1 draft passes your whole-read;
   the intro is written; `just blog-preview` passes without `--allow-todo`; and you can
   be online 9 am – 1 pm ET on Dec 15 or 16. Otherwise, stay on the January date without
   guilt; nothing was lost.
3. **If you stay on January, set an internal milestone:** a full v1 draft by about **Sat
   Dec 19**, before the break. That leaves the break for revision, the title, and the
   launch copy, instead of letting the holidays swallow the writing.

## Launch-day protocol (timing parts only)

- **Before launch:** paste the Cloudflare Web Analytics token into `mkdocs.yml`. It is
  currently empty, so there would be zero readership data. Also do the LinkedIn Post
  Inspector check from the runway plan.
- **8 am ET on the day:** look at the HN front page. If a frontier-model or major
  coding-agent launch holds several top-10 slots, slip 24 hours (Tue → Wed → Thu). AI
  news can't be predicted weeks ahead, so plan to make this call the same morning.
- **Submit at 9–11 am ET** as a regular link with your own first comment, and stay
  present for 3–4 hours.
- **If it stalls** (a handful of points after about 2 hours), don't resubmit the same
  day. Plan the next attempt:

  | You launched | 2nd attempt                                                            | 3rd attempt                                                       |
  | ------------ | ---------------------------------------------------------------------- | ----------------------------------------------------------------- |
  | Dec 15/16    | Sun Dec 20 (normal audience) or Sun Dec 27 – Tue Dec 29 (best HN odds) | Sun Jan 10 – Tue Jan 12                                           |
  | Jan 12       | Sun Jan 17 or Mon Jan 18 (MLK Day)                                     | About 1 week later, with a sharper title if the first two stalled |

  Keep it to a few attempts, spaced days apart. Watch for a moderator's second-chance
  invitation email.

- **Days 1–3 (Reddit, emails) and day 7+ (mirrors)** follow the runway plan unchanged. A
  January launch keeps all of them inside normal weeks.

## Limitations

- **Points and comments are proxies for readers, not pageviews.** Holiday readers may
  vote more or less than usual per visit. I had no direct HN referral-traffic data
  across seasons.
- **P(≥100 points) is a base rate over all submissions.** If the _mix_ of submissions
  changes over the holidays (fewer corporate announcements, more personal posts), a
  personal essay's odds may shift differently than the average.
- **Four seasons, none with Christmas on a Friday.** 2026's layout (trough Thu Dec 24 –
  Sun Jan 3) is inferred by matching calendar dates and weekdays. The weekday-matched
  ratios are robust to that, but treat any single period as ±0.1.
- **Topic dynamics in 2025–26 may not repeat.** The January 2026 agentic-coding surge
  coincided with specific product moments.
- **Wikipedia coverage is partial.** Some 2024–25 article-seasons were rate-limited and
  skipped. Reddit holiday behavior is unmeasured.

## Sources

**Primary data (collected 2026-12-08, reproducible from `cld_data/`):**

- **HN daily metrics:** daily story, ≥100/≥300-point, comment, and top-30 point counts
  from the [HN Algolia API](https://hn.algolia.com/api), Nov–Jan for 2022–23 through
  2025–26, plus Feb 1 – Dec 7, 2026. Files: `hn_daily.py`, `analyze2.py`, `s20xx.json`,
  `b2026*.json`.
- **HN hour-of-day:** a 79,791-story sample from 2026 (`hours.py`).
- **Agentic-coding share:** weekly title-match counts Nov 2025 – Feb 2026 and Oct–Dec
  2026 (`agentic_weekly.json`).
- **Comparable essays:** per-URL submission histories from the same API.
- **Wikipedia:** Wikimedia per-article pageviews for 8 programming articles over the
  same four seasons (`wiki.py`).
- **Chart:** `chart.py` → `holiday_window__cld.png`.

**Web:**

- [Hacker News FAQ (reposts)](https://news.ycombinator.com/newsfaq.html)
- [dang on the second-chance pool](https://news.ycombinator.com/item?id=26998308)
- [minimaxir, _hacker-news-undocumented_](https://github.com/minimaxir/hacker-news-undocumented)
- [chanind, _Best time to submit to Hacker News_ (2019)](https://chanind.github.io/2019/05/07/best-time-to-submit-to-hacker-news.html)
- [Schaefer, _What is the best time to post to Hacker News?_](https://medium.com/@mi.schaefer/what-is-the-best-time-to-post-to-hacker-news-829fad3eac71)
- [Cloudflare, _When the world logs off_ (2024)](https://blog.cloudflare.com/when-the-world-logs-off-christmas-new-years-and-the-internets-holiday-rhythm)
- [Social Media Today on LinkedIn holiday data](https://www.socialmediatoday.com/news/linkedin-publishes-new-data-on-ad-engagement-for-b2b-brands-over-the-holida/569548)
- [Stack Overflow, weekday vs weekend activity](https://stackoverflow.blog/2022/09/27/stack-overflow-trends-weekday-vs-weekend-site-activity/)
  (85% of traffic is on weekdays)
- [Claude Help Center, Holiday 2025 usage promotion](https://support.claude.com/en/articles/13163666-holiday-2025-usage-promotion)
- [The Register, Jan 5 2026](https://www.theregister.com/2026/01/05/claude_devs_usage_limits/)
- [claudekit, 2026 holiday limits status](https://claudekit.app/blog/claude-holiday-usage-limits-2026)
- [CES dates](https://www.ces.tech/About-CES/Dates-and-Hours.aspx)
- [audioXpress on CES 2027](https://audioxpress.com/news/ces-returns-january-with-ai-connected-mobility-and-new-opportunities-for-audio)
- HN front-page traffic reports:
  [Simon Willison](https://simonwillison.net/2023/Feb/17/analytics/),
  [ma.ttias.be](https://ma.ttias.be/the-frontpage-hacker-news-stats-graphs-analysis),
  [solene](https://dataswamp.org/~solene/2021-07-27-hacker-news-impact.html)

**Local context (read-only):**

- `research:202612/sase_sh_publish_runway/sase_sh_publish_runway.md` (launch channel
  order)
- `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md` (writing
  plan)
- sase checkout: `mkdocs.yml` (analytics token empty; footnotes and excerpt enabled),
  `tools/blog_import`, and the `blog-*` recipes in the `Justfile`
- Bob vault: `sase_blog_contents.md` (622 words, 17 TODOs) and `sase_blog.md`
  (`^put-date-calendar`)
- `roster:decisions` (no governing record)
