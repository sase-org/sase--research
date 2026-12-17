# Google AI Pro upgrade options, Gemini 4 models, and extra subscription uses

> **Research query:** What paid Google AI plans sit above the $20/month plan, what extra access they unlock, which Gemini models a SASE user currently pinned to Gemini Neon should try, and what else a Gemini subscription is good for besides SASE agents.

_Researcher `grk` · 2026-12-16 · US list prices. Official pages: Google One AI plans, Gemini subscriptions, Antigravity models/plans, Gemini 4 Neon/Hydrogen/Carbon launch posts. Live `agy models` on this host (agy 1.5.32)._

## Short answer

Stay on **Google AI Pro** ($19.99/month, or $199.99/year) unless you are burning Antigravity's 5-hour or weekly quota, or you specifically want Ultra-only extras. The next paid step is **Google AI Ultra 5x** at **$99.99/month**, then **Ultra 20x** at **$199.99/month**. Both Ultra tiers are monthly-only.

For SASE coding, research, and image-tool work, **Gemini 4 Neon is already the daily frontier model Google designed for that job.** You already have it on Pro. The models worth trying *without* paying more are:

1. **Gemini 4 Hydrogen** — faster, cheaper executor; four thinking levels including Extra High.
2. **Gemini 4 Carbon** — slower, deeper long-horizon model. Live `agy models` on this Pro-signed-in host already lists it.
3. **Orchestrator (Neon)** and **Orchestrator (Carbon)** — Neon or Carbon plans, Hydrogen (or Neon) executes.
4. **Neon Extra High** (`gemini-4-neon-xhigh`) if you currently run Neon at High or Medium.

Ultra's SASE-relevant gift is **more Antigravity quota** (Google's subscriptions page: Ultra 5x = higher rate limits, Ultra 20x = highest). Carbon in the **Gemini app** is the consumer headline Ultra exclusive. Project Genie, the third-party coding-agent pilot, 10k–25k Flow credits, 20–30 TB storage, and YouTube Premium Family are the other Ultra extras.

**Caption:** Hitting Antigravity caps is the SASE reason to buy Ultra 5x. Otherwise stay on Pro and mix Hydrogen, Carbon, and Orchestrator with Neon.

![Should a Google AI Pro subscriber who uses Gemini 4 Neon in SASE upgrade?](google_ai_pro_upgrade_gemini_models__grk.svg)

Rendered size: 715.3 × 562 px; fit scale: 91.3%. Mermaid CLI 12.0.0, PDF-mirroring config.

```mermaid
---
title: "Should a Google AI Pro subscriber who uses Gemini 4 Neon in SASE upgrade?"
accTitle: "Google AI Pro upgrade decision"
accDescr: "Hitting Antigravity caps leads to Ultra 5x. Otherwise stay on Pro unless an Ultra-only extra is needed."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Hitting Antigravity caps?**`"}}
  Q2{{"`**Need Ultra-only extras?**`"}}
  MIX["`**Stay on Pro**<br/>Try Hydrogen, Carbon, Orchestrator`"]
  ULTRA["`**Buy Ultra 5x**<br/>$99.99/mo, 5x Pro quota`"]
  Q1 -->|Yes| ULTRA
  Q1 -->|No| Q2
  Q2 -->|Yes| ULTRA
  Q2 -->|No| MIX
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  class Q1,Q2 decision
  class MIX outcome
  class ULTRA focus
```

## The plan ladder above $20

US consumer Google AI plans, read 2026-12-16 from [Google One](https://one.google.com/about/google-ai-plans/) and [gemini.google/us/subscriptions](https://gemini.google/us/subscriptions/?hl=en). Google does not publish a prompt count. Usage is described as multipliers, and Antigravity quota "correlates with the amount of work done by the agent."

| Plan | US price | Gemini usage (Google's words) | Headline model in the Gemini app | Storage | Flow credits / month |
| --- | --- | --- | --- | --- | --- |
| Free | $0 | Baseline | Auto (Hydrogen when the prompt needs it) | 15 GB | Limited Nano Banana Pro |
| Google AI Plus | $4.99 / mo | 2× Free | Gemini 4 Hydrogen | 400 GB | 200 |
| **Google AI Pro (current)** | **$19.99 / mo or $199.99 / yr** | **4× Free** | **Gemini 4 Neon + Hydrogen** | **5 TB** | **1,000** |
| Google AI Ultra 5x | $99.99 / mo, monthly only | 5× Pro | Highest access to Carbon, Neon, Hydrogen | 20 TB | 10,000 |
| Google AI Ultra 20x | $199.99 / mo, monthly only | 20× Pro | Same models, highest limits | 30 TB | 25,000 |

There is no $40 or $50 consumer SKU. The only paid step up from Pro is Ultra. Google AI Plus is a step *down*. Gemini for business Team Standard starts at $20/seat/year-billed and is a different product (admin, pooled seats, Workspace connectors), not a personal SASE upgrade.

Pro AI benefits can be shared with a Google One family group. Ultra 20x is twice Ultra 5x's price and four times 5x's stated usage multiple versus Pro, so 20x is the better dollars-per-quota buy *if* you will actually consume it.

## What Ultra adds that Pro does not

Split this in two, because the Gemini app marketing and Antigravity's model table disagree on Carbon.

### Extra that matters for SASE / Antigravity

Google's Antigravity [plans](https://antigravity.google/docs/plans) page:

- Pro: "a high, generous quota, refreshed every five hours until the weekly limit is reached," plus "access to frontier Gemini models—including Gemini 4 Neon, Gemini 4 Carbon, and Gemini 4 Hydrogen—within your shared Gemini quota."
- Ultra: "the highest, most generous quota, refreshed every five hours" and "the highest weekly rate limits."
- The Gemini subscriptions FAQ: Ultra 5x gets **higher** Antigravity rate limits; Ultra 20x gets the **highest**.

Google still does not print the token numbers. Pro and Ultra can buy [AI credits](https://one.google.com/ai/credits) for overage at Gemini Enterprise consumption prices once baseline quota is gone. A personal Gemini API key in Antigravity App 2.38.0+ (or `GEMINI_API_KEY` in the CLI) bills local conversations at API rates and leaves the plan quota untouched.

**Live check, this host, 2026-12-16, `agy` 1.5.32:** `agy models` already returns Carbon (`gemini-4-carbon-{low,medium,high}`), Neon, Hydrogen, Orchestrator (Neon/Carbon/Argon), and Claude Opus/Sonnet 5.5. That is a Pro-signed-in Antigravity catalog. **Buying Ultra is not required to *see* Carbon in SASE's Antigravity CLI.** Ultra is required to run a lot more of it before the 5-hour/weekly cap.

### Extra that is Ultra-only (or Ultra-highest) outside SASE

From the US subscriptions page and Google One:

- **Gemini 4 Carbon in the Gemini app**, marketed as Ultra's headline ("Includes Gemini 4 Carbon"). Pro's app card is Neon + Hydrogen. Pro *does* get Carbon in **Search AI Mode**.
- **Project Genie** (Genie 3 world model): Ultra only, 140+ countries.
- **Third-party coding-agent pilot** (through 2027-01-09): Amp, fx (Vercel), Hermes Agent, omp, OpenClaw, OpenCode, Pi. Ultra individual @gmail.com accounts only; a *separate* monthly allowance that does not draw Antigravity/Gemini-app/AI Studio quota. [Launch post, 2026-12-09](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/).
- **YouTube Premium Family** (Ultra) versus Premium Lite individual (Pro).
- **Google Home Premium Advanced** (Ultra) versus Standard (Pro).
- **Storage:** 20 TB (5x) or 30 TB (20x) versus Pro's 5 TB.
- **Google Flow:** 10,000 or 25,000 credits versus 1,000. Same video model (Gemini Omni Flash) on every paid plan; Ultra adds 4K upscaling on the One comparison grid. Flow Music credits: 30,000 on both Ultra tiers versus 10,000 on Pro. Lyria 4 on Ultra versus Lyria 3.5 on Plus/Pro.
- **Gemini Notebook:** "highest limits and best model capabilities" on Ultra versus Pro's "5× more Audio Overviews, notebooks, and more" than Free.
- **Google Colab:** 1,000 (Ultra 5x) or 2,000 (Ultra 20x) compute units/month versus 200 on Pro, per the One comparison grid.
- **Google Developer Program / AI Studio Cloud credits:** $40/month (Ultra 5x) or $100/month (Ultra 20x) versus $10/month on Pro, per that same grid.
- **Jules:** official [limits page](https://jules.google/docs/usage-limits) still lists 100 daily tasks / 15 concurrent on Pro and 300 / 60 on Ultra. Independent write-ups from November 2026 claimed a 2026-12-31 shutdown; the official limits page was still serving those numbers on 2026-12-16. Treat Jules as a maybe, not a reason to upgrade.

Deep Think, Gemini Spark, and Gemini 3.1 Pro as Ultra differentiators have largely fallen off the current US plan cards. Carbon is the deep-reasoning product Google is selling now.

## Gemini 4 family: what is different from Neon

Google's own framing, from the [Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/), [Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/), and [Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) posts plus [Antigravity model docs](https://antigravity.google/docs/models):

| Model | Role Google assigns | Thinking levels | API price (per 1M tokens, in / out) | Where a Pro subscriber can use it |
| --- | --- | --- | --- | --- |
| **Gemini 4 Hydrogen** | Fast everyday coding and agent execution; Flash-line successor | Low, Medium, High (default), Extra High | $1.50 / $7.50, flat across 1M context | Gemini app, Search, AI Studio, Antigravity, SASE (`agy/gemini-4-hydrogen-*`) |
| **Gemini 4 Neon** | Frontier daily driver: coding, research, knowledge work, science, at lower cost/task than Carbon | Low, Medium, High, Extra High | $3 / $15 (cached input $0.15); 1M context on the API | Gemini app, Antigravity, AI Studio paid, SASE (`agy/gemini-4-neon-*`) |
| **Gemini 4 Carbon** | Hardest long-horizon coding, verification loops, cyber, science | Low, Medium, High (**no Extra High**) | Intro $2 / $10 until 2026-11-30, then $4 / $20 | Antigravity on paid Pro (live `agy models` confirms); Gemini app "highest access" on Ultra; Search AI Mode on Pro |
| **Gemini 4 Argon** | Earlier Gemini 4 frontier model; Neon replaced it in the app | Low, Medium, High | Same post-intro band as Carbon | Enterprise-only in current Antigravity table; standalone Argon is **absent** from live `agy models` |

Google's numbers that matter for a Neon user:

- Neon at Extra High scores **61** on Artificial Analysis Intelligence Index (#3 overall), **#1** on the AA Coding Agent Index (58.6) and Zapier's AutomationBench (56.3%).
- Neon at default High is **32% cheaper per task than Carbon** on that AA index. Extra High is still "36%+ less per task" than competing frontier models at their highest setting.
- Hydrogen at default High scores **51** on the same index (Argon 50) and **54** at Extra High; Terminal-Bench 4.1 **57% versus 18.2%** for Gemini 3.8 Flash, and 2.5× faster.
- Antigravity Orchestrator (Carbon planner + Hydrogen executor, measured on Terminal-Bench 4.0) reached near-Carbon success while using **24% less quota** and finishing **19% faster**.
- Antigravity documents Neon context as **up to 512K tokens** in the agent app, even though the API lists 1M.

Neon is the model Google built for "demanding daily workflows." Carbon spends more thought tokens on long verification. Hydrogen is the model you want on the *other* agents in a swarm. That maps cleanly onto SASE.

Local evidence in this research sidecar agrees that Neon is already a strong SASE researcher: [research_swarm_model_impact.md](research_swarm_model_impact.md) (2026-12-16) ranks Gemini 4 Neon as co-leader with Claude Opus across 17 swarms it joined, and treats Gemini 3.8 Flash as net-negative. Switching SASE research off Neon onto Flash would be a downgrade. Switching some *worker* seats onto Hydrogen, or a hard singleton onto Carbon, is the experiment worth running.

## What SASE actually exposes today

Two catalogs, and they have drifted.

**SASE bundled `agy` catalog** (`src/sase/llm_provider/models.yml`, docs/reference/providers/agy.md): Neon (xhigh/high/medium/low), Argon (high/medium/low), Hydrogen (xhigh/high/medium/low), Gemini 3.8/3.7/3.6/3.5 Flash, Gemini 3.1 Pro, Claude Sonnet/Opus 4.6, GPT-OSS-120b. Tier defaults stay on 3.8 Flash. **No Carbon. No Orchestrator. No Claude 5.5.**

**Live `agy models` on this host (2026-12-16, agy 1.5.32):**

```
gemini-4-neon-{xhigh,high,medium,low}
gemini-4-carbon-{high,medium,low}
gemini-4-hydrogen-{xhigh,high,medium,low}
gemini-pro-orchestrator-neon
gemini-pro-orchestrator          # Carbon planner
gemini-pro-orchestrator-argon
claude-opus-5-5-{low,medium,high}
claude-sonnet-5-5-{low,medium,high}
```

Hydrogen is already in SASE's picker. Carbon and Orchestrator are live in Antigravity and missing from SASE's bundled list. Explicit provider/model still routes to `agy`:

```
%model:agy/gemini-4-hydrogen-high
%model:agy/gemini-4-hydrogen-xhigh
%model:agy/gemini-4-carbon-high
%model:agy/gemini-4-neon-xhigh
%model:agy/gemini-pro-orchestrator-neon
%model:agy/gemini-pro-orchestrator
```

The TUI also has a Custom… field that accepts `provider/model`. Bare names that SASE does not know fall back to the default provider; keep the `agy/` prefix. Re-run `agy models` after any plan change — Google has been moving families on and off the consumer table (Argon and 3.8 Flash are now Enterprise-only in Antigravity's published table).

SASE still catalogues Argon and 3.8 Flash as consumer options. Live `agy models` on this Pro account does not list them as standalone agent models. Skip them.

## Models to try, in order, still on Pro

1. **Hydrogen as swarm workers / small tasks.** `%model:agy/gemini-4-hydrogen-high` for fast code, tests, docs, image-adjacent edits. `%model:agy/gemini-4-hydrogen-xhigh` when a cheap seat needs more thought. This is the highest-leverage change for someone who currently sends *everything* to Neon: same subscription, less quota per routine step, and Google designed Hydrogen as Neon's executor.
2. **Neon Extra High for hard singletons.** `%model:agy/gemini-4-neon-xhigh`. If you already launch Neon at High, this is the remaining Neon knob. Extra High is the setting behind Neon's 61 AA-index score.
3. **Carbon for long-horizon one-offs.** `%model:agy/gemini-4-carbon-high`. Architecture, nasty debugging, multi-repo migrations, adversarial review. It will chew quota faster than Neon. That is the point, and it is why Ultra exists if Carbon becomes a habit.
4. **Orchestrator (Neon).** `%model:agy/gemini-pro-orchestrator-neon`. One conversation: Neon plans, Hydrogen executes, Neon re-plans on friction. Closest Antigravity-native equivalent to "Neon brain, cheaper hands." Orchestrator (Carbon) is the same pattern with a heavier planner.
5. **Claude Opus 5.5 / Sonnet 5.5 in Antigravity**, if you want a non-Gemini control. They share a *separate* five-hour/weekly quota from Gemini. They are on paid Pro in live `agy models`. They are outside the Gemini-model question.

Image generation: in Antigravity the agent image tool is **Nano Banana 3** (not a model you pick). In the Gemini app, Pro already includes Nano Banana 3 image gen/edit. Video is **Gemini Omni Flash** in Flow and the Gemini app, billed in Flow credits. Neon-in-SASE is not a separate image model; it calls those tools.

## Other powerful uses of the same Pro subscription

These are already on Pro. Ultra raises limits; it does not invent most of them.

**Research and writing**

- **Gemini Deep Research** in the Gemini app and Search. Pro already has expanded access; Ultra has the highest.
- **Gemini Notebook** (the renamed NotebookLM) at [notebook.google](https://notebook.google/). Pro: 5× Free's Audio Overviews / notebooks; Ultra: highest sources-per-notebook and "best model capabilities."
- **1M-token context** and large file uploads in the Gemini app (Google still advertises "up to 1,500 pages").
- **Search AI Mode with Carbon** on Pro — the one consumer Carbon surface Pro already has.

**Google apps you already live in**

- **Gemini in Gmail, Docs, Sheets, Slides, Drive, Vids.** Pro is the first plan that puts Gemini in Docs/Sheets/Slides, not only Gmail.
- **Gemini in Chrome auto browse** (expanded on Pro, highest on Ultra).
- **Tasks in Gemini** (expanded on Pro, first-access/highest on Ultra, select countries).
- **Gemini agent** continuous conversation: rolling out in US, Canada, Australia, Korea; Google currently lists it as free for eligible users, not an Ultra exclusive.

**Creative**

- **Google Flow**: 1,000 credits/month on Pro for Omni Flash scenes, custom tools, Flow Agent. Ultra is 10× or 25× credits, plus 4K upscaling.
- **Nano Banana 3** images in the Gemini app, Search, and Antigravity's image tool.
- **Flow Music / Lyria**: 10,000 music credits/month on Pro; Lyria 4 is on the Ultra comparison row.
- **Google Photos Remix** and photo-to-video (US).

**Developer surfaces besides SASE**

- **Google Antigravity desktop app, IDE extensions, `/swarm`.** `/swarm` is the native multi-agent board (coordinator + isolated worktree workers + verifiers). It burns quota fast; pin Carbon on the coordinator/verifier and Hydrogen on workers. SASE already has its own swarm; Antigravity `/swarm` is the Google-native cousin.
- **Google AI Studio** with expanded Neon + Nano Banana 3 limits on Pro; Carbon + higher limits on Ultra.
- **$10/month Google Cloud / AI Studio credits** on Pro (claim through the Google Developer Program / AI Studio). Enough to A/B Carbon or Neon against the API without buying Ultra.
- **Colab** 200 compute units/month.
- **Bring-your-own Gemini API key** in Antigravity App/CLI when you want overflow at API prices instead of a $100 Ultra bill.
- **Jules** (if still accepting new tasks): 100/day on Pro.

**Bundle perks that are not models**

- 5 TB Google One storage, YouTube Premium Lite, Google Home Premium Standard, Google Health Premium (Pixel Watch / Fitbit, select countries). Ultra swaps in Family YouTube, Home Advanced, and 20–30 TB.

## Recommendation

1. **Do not buy Ultra in order to "get a better Gemini than Neon" for SASE.** Neon is the model Google is selling as the daily frontier coding/research agent. Carbon is a different *shape* (deeper, slower, hungrier), and this Pro account already has it in `agy models`. Hydrogen is the model that will change day-to-day SASE cost and latency.
2. **Try this week, still on Pro:** Hydrogen-high on small/worker launches; Neon-xhigh on hard single agents; Carbon-high on one long-horizon coding or research job; Orchestrator-Neon on a mid-size feature. Watch the Antigravity quota card (5-hour + weekly) while you do it.
3. **Buy Ultra 5x ($99.99/mo) when** the 5-hour refresh or weekly cap is the actual constraint after mixing Hydrogen/Orchestrator, or when you want Carbon in the Gemini app, Project Genie, the third-party agent pilot, or 10× Flow credits. Start at 5x; 20x is for people who already know 5x is too small.
4. **Prefer overflow credits or a Gemini API key** over Ultra if the only pain is occasional overage. Pro includes $10/month of Cloud/AI Studio credit and optional paid AI credits at Enterprise rates.
5. **If you stay on Pro, switch monthly billing to annual ($199.99/yr)** if you have not already. That is the only Pro-side price move.

## Uncertainties

- Google still does not publish Antigravity token or prompt numbers. "5× Pro" and "20× Pro" are the only official multipliers.
- Carbon's Gemini-*app* availability on Pro is marketed as an Ultra exclusive; Carbon's *Antigravity* availability on paid Pro is in the current official models table and in this host's `agy models`. Those two sentences can both be true.
- SASE's bundled agy catalog lags live `agy models` (missing Carbon, Orchestrator, Claude 5.5; still listing Argon/Flash 3.8/Claude 4.6). Explicit `agy/…` slugs are the workaround until the catalog is refreshed.
- Jules' official limits page is still live; independent reports of a 2026-12-31 shutdown were not confirmed here.
- The third-party Ultra agent pilot ends 2027-01-09 unless Google extends it.
- Prices and model-to-plan maps have moved several times in November–December 2026 (Argon dropped from consumer plan cards, Hydrogen opened broadly, Carbon opened in Antigravity on paid Pro). Re-check `agy models` and [one.google.com/about/google-ai-plans](https://one.google.com/about/google-ai-plans/) before paying.

## Sources

- [Google AI plans (Google One)](https://one.google.com/about/google-ai-plans/)
- [Gemini subscriptions, US](https://gemini.google/us/subscriptions/?hl=en)
- [Antigravity: choose a model](https://antigravity.google/docs/models)
- [Antigravity: plans](https://antigravity.google/docs/plans)
- [Introducing Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) (updated 2026-11-23)
- [Gemini 4 Neon in Google Antigravity](https://antigravity.google/blog/gemini-4-neon-in-google-antigravity/)
- [Introducing Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/)
- [Gemini 4 Carbon is now available](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)
- [Gemini 4 Carbon and /swarm](https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity/)
- [Try your Google AI Ultra plan in eligible coding agents](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/)
- [Jules limits and plans](https://jules.google/docs/usage-limits)
- Live `agy models`, agy 1.5.32, this host, 2026-12-16
- SASE `src/sase/llm_provider/models.yml` and `docs/reference/providers/agy.md`

Library check: 0 of 10 official-page candidates already in your library (0 finished). Proposed captures: `bob ref create -L <url>` for the One plans page, the three Gemini 4 launch posts, and the Antigravity models page.
