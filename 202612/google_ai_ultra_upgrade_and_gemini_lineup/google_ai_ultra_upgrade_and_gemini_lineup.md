# Upgrading from Google AI Pro: Ultra options, the Gemini 4 lineup, and what else the subscription buys

> **Research query:** I want to upgrade my Google AI subscription from the $20-a-month plan
> to something higher: what are my options, and what extra access (if any) would I get? I
> only use the Gemini Neon model in sase today (to research, code, generate images, and so
> on); are there better Gemini models I have access to, or different ones I should try, and
> what other powerful ways can I make use of a Gemini AI subscription?

![Infographic summarizing the Google AI Pro, Ultra 5x, and Ultra 20x upgrade options, the Gemini 4 models available to sase, and other ways to use the subscription](google_ai_ultra_upgrade_and_gemini_lineup_infographic.png)

## Bottom line

1. **There are exactly two upgrade options, both monthly-only:** Google AI **Ultra 5x** at
   **$99.99/month** and **Ultra 20x** at **$199.99/month** (cut from $249.99 at I/O 2026;
   all three researchers agree and the lead confirmed the $200 figure against Google's I/O
   2026 blog post). Nothing sits between Pro and Ultra 5x. For sase, Ultra buys **quota,
   not models**: the Antigravity model catalog is
   [identical on paid Pro and Ultra](#the-plan-ladder-and-what-ultra-actually-adds).
2. **You are already quota-bound, today.** The
   [live weekly Gemini allowance](#where-you-stand) was at **0%**
   on Wednesday evening (resets Sunday 2026-12-20 ~07:25 ET). sase ran 16
   `gemini-4-neon-xhigh` agent turns in ~2.7 days — Pro's 7-day allowance consumed in under
   half a week. **If that pace is typical, trial Ultra 5x for one month** ($99.99,
   cancellable monthly). If it was a burst, stay on Pro and buy a
   [one-time AI-credit pack](#pay-as-you-go-instead) for overflow instead.
3. **No Gemini model strictly beats Neon, and you already have every Gemini model on Pro.**
   Live `agy models` on this Pro account lists Gemini 4 **Carbon**, **Hydrogen**, both
   **Orchestrator** pairings, and Claude Opus/Sonnet 5.5 alongside Neon. Neon xhigh scores
   *higher* than Carbon high on the Artificial Analysis Intelligence Index (62 vs 60,
   current page) at lower cost per task. The models worth trying are
   [different in *shape*](#gemini-models-to-run-in-sase):
   Carbon for long-horizon/adversarial work, Hydrogen for cheap fast execution,
   Orchestrator (Neon or Carbon planner + Hydrogen executor) for quota-efficient coding.
4. **The highest-leverage free change is mix, not upgrade:**
   [stop sending everything to Neon xhigh](#the-experiment-order). Hydrogen for routine
   work, Neon high (Google's default) for ordinary tasks,
   Neon xhigh for hard research, Carbon high for rare long-horizon singletons,
   Orchestrator (Neon) for implementation. That alone may stretch Pro's week far enough.
5. **Jules is dead — remove it from the calculus.** Lead verification: Google announced on
   2026-10-29 that Jules went read-only 2026-11-11 and shuts down **2026-12-31**, folding
   into Antigravity. Two researchers hedged on stale limits pages;
   [this is now resolved](#resolved-disagreements-between-the-reports).

## Where you stand

Live evidence: athena, 2026-12-16, `agy` 1.5.32.

| Probe | Result |
| --- | --- |
| `agy usage` — Gemini models | **Weekly: 0% remaining** (resets 2026-12-20T12:25Z); 5-hour: 89% |
| `agy usage` — Claude/GPT models | Weekly and 5-hour both **100% remaining** (separate bucket) |
| `agy -p "/credits"` | 0 AI credits; overage toggle (`Use AI Credits`) off |
| `agy models` | Neon (xhigh/high/med/low), **Carbon (high/med/low)**, Hydrogen (xhigh/high/med/low), Orchestrator (Neon/Carbon/Argon), Claude Opus 5.5 + Sonnet 5.5 (low/med/high) |
| `gemini-3.8-flash-*`, `gemini-4-argon-*` | **Rejected** — now Enterprise-only |

Three readings on the same facts, all consistent (cdx's "0.47% remaining" and cld's "0%"
are the same number before/after rounding). sase's artifacts show every recent `agy` run is
`gemini-4-neon-xhigh` — 21 runs since Nov 15, 16 in the current window — reaching sase via
`#research_swarm`'s `gemini_model` default and the `@image` alias pool.

One unexplained gap (cld): list-pricing the token counters sase recorded for those 16 runs
gives ~$36, while vendor telemetry (Wokey, unverified) estimates Pro's weekly allowance at
~$121 of Neon list price. Possible explanations: counters omit thinking/subagent tokens,
Antigravity use outside sase, or a wrong vendor number. Either way the binding fact stands:
at the current pace, Pro's weekly cap lasts about three days.

## The plan ladder and what Ultra actually adds

| | **AI Pro** (current) | **Ultra 5x** | **Ultra 20x** |
| --- | --- | --- | --- |
| Price | $19.99/mo or $199.99/yr | **$99.99/mo**, monthly only | **$199.99/mo**, monthly only |
| Antigravity/Gemini-app quota | 1× (baseline, 5-hour refresh up to weekly cap) | 5× Pro | 20× Pro |
| Effective price per quota token | 1× | **same as Pro** | **half of Pro** |
| Antigravity models | Neon, Carbon, Hydrogen, Orchestrator, Claude 5.5 | **same** | **same** |
| Gemini-app models | Auto, Hydrogen, Neon | + **Carbon** (manual select) | + **Carbon** |
| Third-party coding-agent pilot | — | yes (through 2027-01-09) | yes |
| Project Genie (Genie 4 world model) | waitlist | yes | yes |
| Monthly AI credits (Flow/Antigravity overage pool) | 1,000 | 10,000 | 25,000 |
| Google Cloud / AI Studio credits per month | $10 | $40 | $100 |
| Colab compute units per month | 200 | 1,000 | 2,000 |
| Gemini Notebook sources per notebook | 300 | 500–600 (third-party figures) | 500–600 |
| Storage | 5 TB | 20 TB | 30 TB |
| YouTube | Premium Lite (individual) | Premium **Family** | Premium **Family** |
| Google Home Premium | Standard | Advanced | Advanced |
| Music | Lyria 3.5 | **Lyria 4** | **Lyria 4** |

There is no $40–$50 SKU; AI Plus ($4.99) is a step down, and Gemini business/Workspace
seats are a different product that does **not** raise the individual Antigravity limit.
Google publishes multipliers, not absolute token numbers.

**What Ultra does *not* add for sase:** new Antigravity models, a different image model
(Nano Banana 3 is the image agent on every paid plan since 2026-12-08), or a larger
context window (Gemini app is 1M on both; Antigravity lists Neon at up to 512K, and sase's
adapter caps the initial prompt at 120 KiB regardless — pass file references, not file
dumps).

### Quota economics

Ultra 5x is 5× the quota at 5× the price (same unit price — it buys
headroom, priority, and the bundle, not efficiency). Ultra 20x is 20× the quota at 10× the
price: **half Pro's unit price**, the better per-token buy *if* actually consumed. In run
counts at the current mix: roughly 16 Neon-xhigh runs/week on Pro → ~80 on 5x → ~320 on
20x.

### Pay-as-you-go instead

Pro can buy one-time **AI credit** packs (2,500 / 5,000 /
20,000 credits; ~$25 per 2,500 per secondary sources — price shows only at signed-in
checkout) that draw **after** plan quota, at API-equivalent rates, only when overages are
enabled (`/config` → "Use AI Credits" in the CLI). Google's help pages indicate the
plan-included monthly credits (1,000 on Pro) and purchased packs are one pool usable
across Flow *and* Antigravity. Sensible hygiene (cdx): enable overage for a burst, disable
after; leave Google One auto-reload off. If top-ups run under $80/month, they beat Ultra
5x on cash. [The quota-exhausted options diagram](#figure-gemini-quota-options) separates
three Pro paths once the weekly Gemini allowance hits 0%: wait for Sunday's reset, use
Claude 5.5's separate bucket, or temporarily enable AI-credit overage.

<div id="figure-gemini-quota-options">

```mermaid
---
title: "What can you do when Gemini quota runs out?"
config:
  flowchart:
    rankSpacing: 15
    nodeSpacing: 14
    wrappingWidth: 260
---
flowchart TD
  ZERO["`**Pro on 16 Dec 2026**<br/>Gemini weekly quota at 0%<br/>No credits, overages off`"]
  CHOICE{{"`**What do you need?**`"}}
  RESET["`**Wait for reset**<br/>Sunday, 20 Dec`"]
  CLAUDE["`**Claude 5.5**<br/>Separate quota<br/>100% remaining`"]
  PACK["`**One-time credit pack**<br/>Shared with Flow<br/>Turn on “Use AI Credits”`"]
  DISABLE["`**Disable overages**<br/>Keep auto-reload off`"]
  ZERO --> CHOICE
  CHOICE -.->|"Gemini later"| RESET
  CHOICE -.->|"Another model"| CLAUDE
  CHOICE -.->|"More Gemini now"| PACK
  PACK -->|"After the burst"| DISABLE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class ZERO,PACK focus
  class CHOICE decision
  class RESET,CLAUDE,DISABLE outcome
```

_On Pro, Claude uses a separate allowance, while extra Gemini work in Antigravity before the reset requires AI credits and enabled overages._

</div>

### Annual-plan caution

You may be on annual Pro ($199.99/yr); Ultra is monthly-only, and
Google does not document mid-term proration. The upgrade preview in Google One → Manage
membership shows the charge before confirming; forum reports exist of a botched
Ultra-trial/refund interaction, so read the preview before paying.

## Gemini models to run in sase

All available **today on Pro** — upgrading changes none of this table, only how much of it
you can run per week.

| Model (sase directive) | Shape | Effort levels | API price in/out per 1M | AA Index |
| --- | --- | --- | --- | --- |
| **Neon** — `%m:agy/gemini-4-neon-{xhigh,high}` | Frontier daily driver: coding, research, repo-level edits; "32% lower cost per task than Carbon" at high | low→**xhigh** | $3 / $15 | **62** xhigh (61 at Nov launch, re-measured up; #3 overall), 60 high |
| **Carbon** — `%m:agy/gemini-4-carbon-high` | Deepest long-horizon model: extended verification loops, cyber, hardest agentic work; slower, hungrier | low→high (**no xhigh**) | $4 / $20 | 60 high |
| **Hydrogen** — `%m:agy/gemini-4-hydrogen-{high,xhigh}` | Fast cheap executor; Flash-line successor; the only all-plans model | low→xhigh | $1.50 / $7.50 | 54 xhigh |
| **Orchestrator (Neon)** — `%m:agy/gemini-pro-orchestrator-neon` | Neon plans, Hydrogen executes, control returns on friction — one turn | n/a | n/a | n/a |
| **Orchestrator (Carbon)** — `%m:agy/gemini-pro-orchestrator` | Carbon planner + Hydrogen: near-Carbon success, **24% less quota, 19% faster** (Google, Terminal-Bench 4.1) | n/a | n/a | n/a |
| Claude Opus/Sonnet 5.5 — `%m:agy/claude-{opus,sonnet}-5-5-high` | Non-Gemini control, **separate untouched quota bucket** | low→high | n/a | Opus 5.5 Max: 59 |

**Is Carbon "better" than Neon?** Not as a default. Neon xhigh outscores Carbon high on
the broad AA index (62 vs 60) at lower cost per task ($6.44 vs $7.76), and Google's own
evals split: Carbon leads Agents' Last Exam v1.1 (77.4% vs 75.8%), Neon leads Chartography
(73.5% vs 72.5%). DeepMind describes Neon as a Carbon derivative tuned for frequent
complex work. Carbon is a different *tool*: it spends far more tokens verifying over long
horizons. Vendor telemetry (Wokey, unverified) says Carbon has been quota-weighted at 3×
list price since 2026-12-01, meaning a Carbon run may burn Pro quota ~4× a comparable Neon
run — a strong reason to reserve it, and the main reason Ultra exists if it becomes a
habit.

### The experiment order

All free on Pro:

1. **Hydrogen high/xhigh on routine and worker seats** — tests for a specified function,
   log triage, docs, bulk extraction, swarm workers. Highest-leverage change for someone
   sending everything to Neon xhigh: half Neon's token price, and its xhigh score (54) is
   near Claude Sonnet 5.5 Max (55). Have Neon review the exceptions.
2. **Neon high instead of xhigh for non-research runs** — high is Google's default and the
   cheapest way to stretch the week; keep xhigh for hard research swarm seats (local
   evidence — `202612/research_swarm_model_impact.md` — ranks Neon co-leader with Claude
   Opus across 17 swarms, so don't demote research).
3. **Orchestrator (Neon) on a mid-size implementation task** — "Neon brain, cheaper
   hands." Untested under sase's print mode; run a small task first.
4. **Carbon high on one hard singleton** — a bug Neon couldn't crack, an adversarial
   plan/security review, a cross-repo migration. Give it a clean problem statement so it
   can challenge Neon's assumptions.
5. **Claude 5.5 via agy when the Gemini pool is empty** — it draws from the separate
   third-party bucket that is sitting at 100% right now.

### Caveats for sase

Carbon, the Orchestrator slugs, and Claude 5.5 are live in `agy` but
**missing from sase's bundled catalog** (`src/sase/llm_provider/models.yml`); explicit
`agy/…` directives pass through anyway (verified in `_registry_resolution.py`), you just
get no completion or advisory. Worse, the catalog's agy tier defaults, the
`@xsmall` alias member, `#research_swarm`'s fallback hint, and the chezmoi `m_agy*` /
`m_swarm` snippets all point at `gemini-3.8-flash-*` / Argon / 3.7-3.6 Flash slugs that
`agy` now **rejects** (Enterprise-only). Hydrogen is the natural replacement tier default.
Details in `__cld.md` §7. Filed as follow-up work.
[The model-selection diagram](#figure-model-selection) contrasts the two routes:
explicit `agy/…` names missing from the catalog pass through to Antigravity, while bundled
tier defaults hit rejected slugs.

<div id="figure-model-selection">

```mermaid
---
title: "Why can a model outside the sase catalog work?"
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 14
    wrappingWidth: 260
---
flowchart TD
  ROUTE{{"`**What selects the model?**`"}}
  EXPLICIT["`**Explicit agy/… name**<br/>Carbon, Orchestrator<br/>or Claude 5.5`"]
  DEFAULT["`**Bundled tier defaults**<br/>Old Flash or Argon names`"]
  PASS["`**sase passes it through**<br/>No autocomplete or advice`"]
  LIVE["`**Antigravity lists it**<br/>Available on Pro`"]
  FAIL["`**Antigravity rejects it**<br/>Enterprise only`"]
  FIX["`**Proposed default**<br/>Hydrogen`"]
  ROUTE -->|"Explicit name"| EXPLICIT
  ROUTE -->|"Tier default"| DEFAULT
  EXPLICIT -->|"Missing in catalog"| PASS
  PASS --> LIVE
  DEFAULT -.->|"Current failure"| FAIL
  DEFAULT -.->|"Suggested fix"| FIX
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class ROUTE decision
  class EXPLICIT,DEFAULT,PASS,LIVE,FIX focus
  class FAIL risk
  class FIX proposed
```

_Explicit model names can work in Antigravity even when sase omits them from autocomplete and its bundled defaults fail._

</div>

### Images and video

The image renderer is the same on every plan and regardless of which
reasoning model you pick: Antigravity's image agent moved to **Nano Banana 3** for
personal accounts on 2026-12-08. A stronger reasoning model only writes a better brief and
critique. For charts with exact values, render data in code; use generated art for
illustration. Video is Gemini Omni Flash in Flow, billed in credits (~3 credits/second at
720p, so Pro's 1,000 monthly credits ≈ 33 ten-second clips; Ultra adds 4K upscaling).

## Decision rule

| Situation | Do this |
| --- | --- |
| This week was an unusual burst | Stay on Pro past Sunday's reset. Rebalance models ([model section](#gemini-models-to-run-in-sase)), enable AI-credit overage for the burst, disable after |
| The pace is typical (the evidence leans this way: cap gone in ~2.7 days, and even spread evenly the usage projects to ~2× Pro's weekly allowance) | **Ultra 5x, one monthly cycle ($99.99).** Track both quota windows, hours blocked, and overage avoided. Starting before 2027-01-09 also opens the coding-agent pilot |
| Only occasional overflow | Pro + one-time AI-credit packs (beat 5x on cash below ~$80/month of top-ups) |
| Gemini becomes a primary sase workhorse (e.g. joins `@medium`/`@large` pools) or 5x still blocks valuable work | **Ultra 20x** — half Pro's per-token price, ~4× 5x's headroom |
| You want Carbon-in-app, Genie 4, Lyria 4, 10× Flow, YouTube Family | Ultra 5x covers all of these |

**Before renewal:** keep 5x only if it recovers ~$80/month in saved time, avoided
overages, or bundle perks you genuinely use (storage, YouTube, Cloud credits can offset
up to ~$30–50 for the right household); drop back to Pro if the rebalanced model mix holds.
[The Ultra 5x renewal diagram](#figure-ultra-renewal) traces the one-month trial from
the Google One charge preview through both quota windows to returning to Pro, keeping 5x,
or considering Ultra 20x.

<div id="figure-ultra-renewal">

```mermaid
---
title: "How should you evaluate a month of Ultra 5x?"
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  BILL["`**If on annual Pro**<br/>Preview the Google One charge`"]
  MONTH["`**Ultra 5x**<br/>Try one month at $99.99`"]
  TRACK["`**Track 5-hour and weekly quotas**<br/>Log blocked hours and<br/>overages avoided`"]
  REVIEW{{"`**What did the trial show?**`"}}
  PRO["`**Return to Pro**<br/>Keep the new mix`"]
  KEEP["`**Consider keeping 5x**<br/>Time saved, overages<br/>avoided, perks used`"]
  MORE["`**Consider Ultra 20x**<br/>4× the 5x quota`"]
  BILL --> MONTH
  MONTH --> TRACK
  TRACK -->|Before renewal| REVIEW
  REVIEW -->|"Pro fits the<br/>new model mix"| PRO
  REVIEW -->|"5x recovers about<br/>$80 per month"| KEEP
  REVIEW -.->|"5x still blocks<br/>valuable work"| MORE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class BILL,MONTH,TRACK focus
  class REVIEW decision
  class PRO,KEEP,MORE outcome
```

_Keep Ultra 5x only if saved time, avoided overages and benefits you use are worth about $80 a month._

</div>

## Other powerful uses of the subscription

Most of these are **already on Pro**; Ultra raises limits rather than inventing features.
Ordered by fit for a coding/research/automation workflow:

1. **Antigravity's own multi-agent modes** (interactive `agy` or the desktop app — sase
   only uses `--print`): `/boost` (implementer + challenger + verifier pipeline for nasty
   bugs), `/teamwork` (multi-day team with critics and auditors; Google demoed 1.5–2.7×
   kernel speedups), `/swarm` (shared-board workers; drains quota fast — pin Carbon on
   coordinator/verifier, Hydrogen on workers).
2. **Remote Agents and Remote Control** (Pro and up): hosted sessions against GitHub
   repos/Drive that keep running while your machines sleep (`agy --remote-agent`), and
   driving athena's `agy` from the web or a phone (`agy remote-control start`). Both use
   plan quota. Give remote agents clean projects without private credentials.
3. **Gemini Deep Research** as a second evidence stream: pick sources (public search,
   uploads, or search-off for internal-only), ask for claims + dated evidence + unresolved
   conflicts, and bring only disputed rows back to sase for verification against code.
4. **Gemini Notebook** (ex-NotebookLM): load a month of `sase--research` reports or a
   design corpus (300 sources/notebook on Pro), query with citations; audio overviews
   complement `sase-listen`.
5. **Claimable developer credits even on Pro**: $10/month Google Cloud/AI Studio credit
   (AI Studio → Claim monthly credits; each grant lives 12 months; set a spend cap first),
   AI Studio's daily free web allowance (Neon, Hydrogen, Nano Banana 3), and Colab's 200
   compute units. Enough to A/B Carbon vs Neon at API rates without touching agy quota —
   but keep the subscription login for sase; a `GEMINI_API_KEY` in the CLI reroutes
   billing to metered API rates.
6. **The Gemini agent + scheduled Tasks** (launched 2026-12-14, US, free tier included):
   daily briefs, email-forward-to-act, scheduled summaries (up to 10 active schedules;
   needs History on). Plus Gemini in Gmail/Docs/Sheets/Slides and Chrome auto-browse.
7. **Search AI Mode with Carbon — already on Pro.** The one consumer Carbon surface you
   have today without Ultra; try it on a hard web question before paying $100/month to get
   Carbon in the Gemini app.
8. **Media**: Flow video (Omni Flash), Flow Music / Lyria 3.5, Nano Banana 3 editing up to
   8K via API, Photos Remix.
9. **Family sharing**: Pro and Ultra share storage *and* AI with up to 5 people; the Ultra
   purchaser must be family manager to share YouTube Premium Family — check existing
   YouTube billing before counting the savings.
10. **Ultra-only, if you upgrade before 2027-01-09**: the third-party coding-agent pilot
    (OpenCode, Amp, Pi, and others — not Claude Code/Codex/Cursor) with a **separate**
    monthly allowance that doesn't draw Antigravity quota. sase already has an `opencode`
    provider, so on Ultra this could be extra free Gemini 4 capacity — untested, allowance
    size unpublished, pilot may end in January. Treat as a bonus experiment, not a reason
    to buy. Never wire Antigravity credentials into third-party tools any other way (ToS).

## Resolved disagreements between the reports

| Point | cdx | cld | grk | Lead verification |
| --- | --- | --- | --- | --- |
| Ultra 20x price | $199.99, Google page | ~$199.99, secondary | $199.99 | **$199.99/mo** — Google's I/O 2026 post cut the top tier from $250 to $200 |
| Neon AA Intelligence Index | 62 | 62 | 61 | **Both right**: 61 at the 2026-11-18 launch measurement; current AA model page shows 62. Ordering vs Carbon (60) unchanged |
| Project Genie model | — | Genie 4 | Genie 3 | **Genie 4** since the October rollout; Genie 3 remains in Genie's model picker; Pro can join the waitlist |
| Jules | not covered | limits may be stale | "maybe, not a reason to upgrade" | **Shutting down**: read-only 2026-11-11, gone 2026-12-31, folded into Antigravity. Not a factor |
| Gemini Notebook limits | "5×/20× Pro" | 300 Pro / 600 Ultra | "highest limits" | Pro 300 sources/notebook; Ultra 500 (20 TB) – 600 (30 TB) per third parties; Google's page doesn't publish numbers |
| Weekly quota reading | 0.47% left | 0% | — | Same moment, rounding; lead re-probe reads 0% |
| AI-credit pack price | unverified | ~$25 / 2,500 (secondary) | — | Packs of 2,500/5,000/20,000 per Google help; ~$25/2,500 remains secondary — price shows at checkout only |

## About this report

The lead researcher framed the request as three questions: What sits above the $20/month
Google AI plan and what extra access does it unlock? Are there Gemini models better than,
or usefully different from, the Gemini Neon model currently used in sase? What other
powerful uses does a Gemini AI subscription have?

**Consolidated report · lead researcher · 2026-12-16 · US prices.** Merges three
independent reports (`__cdx.md`, `__cld.md`, `__grk.md` in this directory) plus the lead's
own verification research. All three researchers independently probed the live `agy` CLI
(v1.5.32) on athena; the lead re-ran the probes and confirmed them. Vendor-only claims are
labeled.

## Key sources

Primary (Google): [Google AI plans](https://one.google.com/about/google-ai-plans/) ·
[Gemini subscriptions US](https://gemini.google/us/subscriptions/?hl=en) · Antigravity
[models](https://antigravity.google/docs/models/) / [plans](https://antigravity.google/docs/plans) /
[credits](https://antigravity.google/docs/cli/credits/) / [remote agents](https://antigravity.google/docs/remote-agents) ·
[I/O 2026 subscriptions post](https://blog.google/products-and-platforms/products/google-one/google-ai-subscriptions/) ·
Gemini 4 launch posts ([Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/),
[Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/),
[Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)) ·
[Nano Banana 3 in Antigravity](https://antigravity.google/blog/nano-banana-3/) ·
[Ultra in third-party coding agents](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/) ·
[Genie 4 in Project Genie](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/) ·
Google One help: [Ultra benefits](https://support.google.com/googleone/answer/16286513) /
[AI credits](https://support.google.com/googleone/answer/16287445) /
[credit purchase](https://support.google.com/googleone/answer/17103110).

Secondary: [Artificial Analysis — Gemini 4 Neon](https://artificialanalysis.ai/models/gemini-4-neon) ·
[Wokey Antigravity limits](https://wokey.ai/antigravity-limits) (vendor telemetry, unverified) ·
[TechRadar on the Jules shutdown](https://techradar.com/pro/google-kills-off-jules-its-ai-coding-agent-which-promised-to-do-all-the-jobs-you-didnt-want-to) ·
[Engadget on the $100 Ultra tier](https://engadget.com/2176060/the-google-ai-ultra-plan-now-starts-at-100-a-month).

Local evidence: `agy models` / `agy usage` / `agy -p "/credits"` (athena, 2026-12-16,
re-run by the lead); sase `src/sase/llm_provider/models.yml`; sase run artifacts; prior
report `202612/research_swarm_model_impact.md`.
