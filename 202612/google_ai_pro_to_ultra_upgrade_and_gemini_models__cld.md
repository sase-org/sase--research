# Upgrading from Google AI Pro: options, what you actually gain, and which Gemini models to try

**Researcher `cld`, 2026-12-16.** Sources: Google's official plan, help, Antigravity, and model pages,
read on 2026-12-16; live probes of the `agy` CLI (v1.5.32) on athena with your account; sase's model
catalog and run artifacts. Claims backed only by third parties are labeled as such. Sources are at the
end.

## Bottom line

1. **Above the $20 plan there are just two options.** Google AI Ultra **5x** costs **$99.99/mo** and
   Ultra **20x** about **$199.99/mo**. Both are billed monthly only. Nothing sits between Pro and
   Ultra 5x. The pay-as-you-go option is **AI credits**, which are charged at API rates when your
   plan quota runs out.
2. **For the way you use Gemini (through sase → `agy` → Antigravity), Ultra adds no new models.**
   Paid AI Pro already gets everything in Antigravity's catalog: Gemini 4 **Neon**, Gemini 4
   **Carbon**, Gemini 4 **Hydrogen**, the **Orchestrator** pairings, and Claude Opus/Sonnet 5.5. You
   can confirm this with `agy models` on athena, which lists Carbon today. What Ultra buys in
   Antigravity is **quota**: Google's wording is "5X" and "20X worth of tokens compared to the
   $20/month Pro plan". Ultra-only extras are Carbon in the *Gemini app*, a third-party coding-agent
   pilot (OpenCode and others), Project Genie, Lyria 4, more Flow/Colab/Cloud credits, more storage,
   and YouTube Premium Family.
3. **Your real limit is Pro's weekly Gemini cap, and you have already hit it.** `agy usage` shows
   **Gemini weekly limit remaining: 0%** (resets 2026-12-20 12:25 UTC) and **0 AI credits**. sase ran
   **16 `gemini-4-neon-xhigh` agent runs** between 2026-12-13 22:24 and 2026-12-16 14:41 UTC. That
   is about 2.7 days of Neon-xhigh work at your current pace, against a 7-day allowance.
   **Recommendation:** if this happens most weeks, upgrade to **Ultra 5x**. You can cancel monthly,
   so a one-month trial is cheap. Use AI credits only for occasional overflow. Ultra 20x only makes
   sense if Gemini becomes a main workhorse in sase, not a single swarm voice.
4. **Keep Neon as your default, and add three models to try.** On Artificial Analysis's leaderboard,
   **Neon xhigh (62) scores higher than Carbon high (60)** and costs less per task, so Neon is not a
   compromise. Things to try:
   - **Carbon**, for the hardest long-horizon, security-review, or adversarial-verification work.
     It is already available to you; it has no `xhigh` tier.
   - **Hydrogen**, for fast, cheap work at half of Neon's token price.
   - **Orchestrator (Neon)** for coding: Neon plans and Hydrogen executes. Google says it reaches
     near-frontier success while using about 24% less quota.
   - **Running Neon at `high` instead of `xhigh`**, to stretch Pro's quota.
5. **sase has drifted from Antigravity again** (found during this research; details in §7). Carbon
   and the Orchestrator slugs are not in sase's catalog. `agy` now **rejects** `gemini-3.8-flash-*`
   and `gemini-4-argon-*` for your account, because both are Enterprise-only now. That breaks:
   - sase's agy tier defaults
   - the `agy/gemini-3.8-flash-high` member of the `@xsmall` alias
   - the fallback hint in `#research_swarm`
   - your `m_agy*` / `m_swarm` snippets, which still point at 3.7 Flash.

## 1. Where you stand today (live evidence from athena)

| Probe | Result |
| --- | --- |
| `agy --version` | 1.5.32 |
| `agy usage` | Gemini Models: **weekly 0%** (resets 2026-12-20T12:25:30Z), 5-hour 89%. Claude and GPT models: weekly 100%, 5-hour 100% |
| `agy -p "/credits"` | Remaining credits **0**; upgrade link `antigravity.google/g1-upgrade`, which redirects to Google One AI |
| `agy models` | Neon `xhigh/high/medium/low`; **Carbon `high/medium/low`**; Hydrogen `xhigh/high/medium/low`; `gemini-pro-orchestrator-neon` "Orchestrator (Neon)"; `gemini-pro-orchestrator` "Orchestrator (Carbon)"; `gemini-pro-orchestrator-argon`; Claude Opus 5.5 and Sonnet 5.5 `low/medium/high` |
| `agy --model gemini-3.8-flash-high -p …` | `error: invalid model selection … not recognized` (Argon slugs behave the same) |

The models this Pro account can see match Antigravity's documented paid-Pro catalog exactly. The two
quota buckets are separate, which is why the Claude bucket is still at 100% while the Gemini bucket is
empty.

**How sase uses Gemini today.** Every recent `agy` run in sase's artifacts is `gemini-4-neon-xhigh`:
21 runs since Nov 15, 16 of them in the current weekly window. Neon reaches sase two ways:
- `#research_swarm`'s `gemini_model` default (`agy/gemini-4-neon-xhigh`)
- the `@image` pool in your config (`codex/gpt-6.3-astra@xhigh | grok/grok-4.6@xhigh |
  agy/gemini-4-neon-xhigh`)

Run sizes vary a lot. Small runs use about 35–95K uncached input tokens. The big research runs use
about 350–925K uncached input plus 9–14M cached tokens.

**A gap I could not explain.** Priced at Neon's list rates, the token counters sase recorded for the
16 runs come to about $36 (4.58M input, 0.68M output, 79.8M cache-read). A third-party vendor
estimates Pro's weekly Gemini allowance at about $121 of Neon list price (§4). Three things could
explain the gap:
- `agy`'s usage counters may leave out thinking tokens or built-in subagent work.
- You may be using Antigravity outside sase (the 5-hour meter shows activity after the last sase run).
- The vendor's number may be wrong.

Either way, the binding fact is the same: **at your current pace, Pro's weekly cap lasts about
three days.**

## 2. Your plan options (US prices, December 2026)

| | **AI Pro** (current) | **AI Ultra 5x** | **AI Ultra 20x** |
| --- | --- | --- | --- |
| Price | $19.99/mo or $199.99/yr | **$99.99/mo**, monthly only | **~$199.99/mo**, monthly only ("$200/month" in Google's Antigravity post; exact figure from 9to5Google) |
| Gemini app usage | 4x the no-plan limits | 5x Pro | 20x Pro |
| Antigravity quota | "high, generous", refreshes every 5 hours up to a weekly cap | "5X worth of tokens" vs Pro | "20X worth of tokens" vs Pro |
| Price per quota token | 1x | **same as Pro** | **half of Pro** |
| Gemini app models | Auto, Hydrogen, Neon | + **Carbon** | + **Carbon** |
| Antigravity models | Neon, Carbon, Hydrogen, Orchestrator, Claude 5.5 | same | same |
| Third-party agents pilot | no | **yes** (to Jan 9, 2027) | **yes** |
| Storage | 5 TB | 20 TB | 30 TB |
| Flow credits/mo (video) | 1,000 | 10,000 | 25,000 |
| Music | Lyria 3.5 | **Lyria 4** | **Lyria 4** |
| Colab compute units/mo | 200 | 1,000 | 2,000 |
| Google Cloud credits/mo | $10 | $40 | $100 (the Google page lists all three values; the per-tier mapping comes from secondary sources) |
| YouTube | Premium Lite (individual) | Premium **Family** | Premium **Family** |
| Google Home Premium | Standard | Advanced | Advanced |
| Project Genie (Genie 4 world model) | waitlist | **yes** | **yes** |
| Family sharing | storage + AI, up to 5 people | same | same |

All plans include Nano Banana 3 image generation, Omni Flash video, Deep Research, Gemini Notebook
(formerly NotebookLM), Gemini in Gmail/Docs, Chrome auto-browse (US/India), and Google Health
Premium (Pro and up). The limits rise with each tier.

**AI credits** (the pay-as-you-go option). Pro and Ultra only. They are used **after** your plan
quota runs out, and only if overages are turned on:
- Antigravity app: Settings › Models
- CLI: `/config` › "Use AI Credits", or `"useG1Credits": true` in `settings.json`

Google says credits are charged "at standard Gemini Enterprise consumption pricing", i.e. API list
rates. Google does not publish pack prices; third-party checkout reports cite about $25 for 2,500
credits. The same credits also work in the Gemini app and in Flow. When the Gemini app runs out of
quota, it falls back to Flash-Lite.

## 3. What Ultra adds over Pro, ranked by how much it matters to you

**Matters for sase:**

1. **5x or 20x Antigravity quota.** This is the only Ultra benefit that changes what `agy` can do for
   sase. Google's May 19, 2026 post folds all Gemini models into "a single rate limit, drawn down
   according to API pricing", so a Carbon or `xhigh` turn costs more quota than a Hydrogen or `low`
   one. Claude models inside Antigravity have their own fixed limit.
2. **The third-party coding-agent pilot.** It runs from 2026-12-09 to 2027-01-09, is Ultra-only, and
   requires a personal @gmail account. Supported agents: Amp, fx (Vercel), Hermes Agent, omp,
   OpenClaw, **OpenCode**, and Pi. Claude Code, Codex, and Cursor are not included. You sign in
   through OAuth ("Google AI Ultra plan" as the provider). Models offered: Neon, Carbon, Hydrogen,
   and 3.5 Flash-Lite. Usage comes from a **separate monthly allowance** that "does not affect"
   Antigravity or Gemini-app limits.
   - sase already has an `opencode` provider, so on Ultra, OpenCode agents could run Gemini 4 models
     without touching your `agy` quota.
   - This is untested with sase: the OpenCode model IDs would need cataloguing, the allowance size
     is unpublished, and the pilot may end in January.
   - Do not wire Antigravity credentials into third-party tools any other way; Google says that
     "remains against Antigravity's Terms of Service".

**Gemini-app and media extras (only matter if you use those surfaces):**

3. **Gemini 4 Carbon in the Gemini app and AI Mode.** You can already use Carbon in Antigravity.
4. **10x–25x Flow credits** for Omni Flash video, **Lyria 4** music (full tracks with vocals, stem
   swapping), and **Project Genie** for interactive generated worlds.
5. **Higher limits** in Deep Research, Gemini Notebook (up to 600 sources per notebook vs 300 on Pro),
   AI Studio, Tasks, and Colab.

**Lifestyle perks:** 20 or 30 TB of storage, YouTube Premium Family, and Google Home Premium
Advanced. They are worth counting only if you would otherwise pay for them.

**What Ultra does *not* add for you:** new Antigravity models, a different image model, or a
larger context window. The Gemini app gives Pro and Ultra the same 1M-token context, and the
Antigravity docs list Neon at "up to 512K tokens" there.

## 4. Quota economics and a decision rule

- **Google's official numbers.** Ultra 5x is 5x Pro's tokens at 5x the price, so the price per token
  is the same. Ultra 20x is 20x the tokens at 10x the price, so it is half Pro's price per token.
  Every paid plan refreshes every 5 hours up to a weekly ceiling. Google publishes no absolute sizes.
- **Third-party measurement** (Wokey, a vendor that routes traffic through Pro/Ultra accounts;
  unverified by Google):
  - Pro: about $121 of list-price Neon/Hydrogen per week and about $30 per 5 hours.
  - Ultra 20x: about $2,190 per week (about 18x Pro).
  - Since 2026-12-01, Carbon is weighted at **3x list price**, which would cut Pro's all-Carbon
    weekly allowance to about $40.
  - Too few Ultra 5x accounts were measured to publish a figure.
  - If accurate, **Carbon burns Pro quota about 4x faster than Neon** per dollar of list price,
    which is a strong reason to keep Carbon for selected tasks only.
- **Your pace, in run counts.** About 16 Neon-xhigh runs (several of them heavy research runs)
  used up Pro's week in about 2.7 days. That suggests:
  - Pro: roughly **16 runs/week**
  - Ultra 5x: roughly **80 runs/week**
  - Ultra 20x: roughly **320 runs/week**

  These assume your current mix of run sizes.

**Decision rule:**

| Situation | Do this |
| --- | --- |
| You hit the weekly cap only occasionally | Stay on Pro. Turn on AI-credit overages and buy a small pack. Shift routine work to Neon-high, Hydrogen, or Orchestrator (§5) |
| You hit the weekly cap most weeks (your current state) | **Ultra 5x ($99.99).** It is monthly, so try one month. If you want to test the OpenCode pilot, start before 2027-01-09 |
| Gemini becomes a primary sase worker (e.g. added to `@medium`/`@large` pools, frequent swarms with Gemini researchers) | Ultra 20x: half the per-token price, about 4x Ultra 5x's headroom |
| You want Carbon in the Gemini app, Genie, Lyria 4, or YouTube Family | Ultra 5x covers all of these |

If you're on the **annual** Pro plan ($199.99/yr), check how Google One prorates a switch before
upgrading; I did not find that documented.

## 5. Gemini models: what you have, and what to try in sase

| Model (agy slugs) | Google's positioning | Effort levels | API price in/out per 1M | AA Intelligence Index | Your access |
| --- | --- | --- | --- | --- | --- |
| **Gemini 4 Carbon** (`gemini-4-carbon-{high,medium,low}`) | "our strongest model", for the hardest long-horizon, cyber, and agentic work; explores and verifies at length, using more tokens | low / medium / high | $4 / $20 | 60 (high) | **Antigravity: yes (paid Pro).** Gemini app: Ultra only |
| **Gemini 4 Neon** (`gemini-4-neon-{xhigh,high,medium,low}`) | "balances depth and efficiency"; repo-level edits, debugging, refactors, science/knowledge work; "32% lower cost per task than Carbon" at High | low / medium / **high (default)** / xhigh | $3 / $15 | **62 (xhigh), #3 overall** | Yes, everywhere |
| **Gemini 4 Hydrogen** (`gemini-4-hydrogen-{xhigh,high,medium,low}`) | "daily driver for agentic workflows"; fast everyday coding and maintenance | low / medium / high / xhigh | $1.50 / $7.50 | 54 (xhigh) | Yes, everywhere (all plans) |
| **Orchestrator (Neon)** (`gemini-pro-orchestrator-neon`) | Neon plans, Hydrogen executes, and control returns to Neon when Hydrogen gets stuck, all in one turn | n/a (`/effort` ignored) | n/a | n/a | Antigravity: paid Pro / Ultra |
| **Orchestrator (Carbon)** (`gemini-pro-orchestrator`) | Carbon plans, Hydrogen executes; "near-Carbon task success … 24% less quota, 19% faster" (Google's own Terminal-Bench 4.1 test) | n/a | n/a | n/a | Antigravity: paid Pro / Ultra |
| Gemini 4 Argon, 3.8/3.7/3.6 Flash, 3.1 Pro | Previous generation. Argon is deprecated in the API (requests route to Carbon since 2026-12-15) | — | — | — | **Enterprise only. Rejected on your account** |

For context, the same leaderboard lists:
- Claude Fable 5.2 Max: 65
- GPT-6.3 Astra Max: 64
- Claude Opus 5.5 Max: 59
- Grok 4.7 xhigh: 35

Neon xhigh's cost per task ($6.44) is lower than Carbon high's ($7.76) and Opus 5.5 Max's ($10.04).
Neon is also much faster to its first answer token (about 54 s vs about 390 s for Opus 5.5 Max).

**Recommendations for sase:**

1. **Keep Neon xhigh for research-swarm `.gem` work.** It is Google's highest-scoring model, and
   heavy multi-step research is what `xhigh` exists for.
2. **Try Carbon (`%m:agy/gemini-4-carbon-high`) on selected hard tasks.** Good candidates are
   security audits, adversarial review of a plan or patch, very long refactors, and the "verify
   everything" step of a pipeline. Watch your quota: if the 3x weighting is real, a Carbon run costs
   about 4x a Neon run. Because these are bare `agy/` selectors, they should pass validation, but
   Carbon is uncatalogued, so you get no completion entry or advisory for it.
3. **Try Orchestrator (Neon) for implementation tasks** (`%m:agy/gemini-pro-orchestrator-neon`).
   This is Google's recommended way to get near-frontier results on everyday feature work while
   saving quota. It is untested under sase's print-mode no-progress guard, so run a small task first.
4. **Use Hydrogen xhigh or high for cheap and fast work**: lookups, formatting, docs, test
   scaffolding, and second-opinion passes. It costs about half of Neon per token, and its AA score
   (54) is close to Claude Sonnet 5.5 Max (55).
5. **Try Neon `high` for non-research runs.** High is Google's default and the level behind the
   "32% cheaper than Carbon" claim. Running it instead of `xhigh` is the cheapest way to stretch Pro.
6. **Images.** Antigravity's built-in image subagent now uses **Nano Banana 3** (rolled out
   2026-12-08) for personal accounts on every plan, so choosing a different Gemini 4 model or
   upgrading to Ultra does not change image quality inside `agy`. Google does not document whether
   image generation uses Gemini quota.
7. **Claude inside `agy` has its own quota bucket.** Even with the Gemini bucket at 0%, Antigravity
   still serves Claude Opus/Sonnet 5.5 from a separate limit. This matters little to you because
   sase calls Claude directly, and sase's agy catalog still lists retired Claude 4.6 slugs instead.

## 6. Other powerful ways to use the subscription

You get most of these on Pro already; Ultra mainly raises limits. Ordered by fit for a heavy
coding, research, and automation workflow:

1. **Antigravity's multi-agent commands.** sase uses only `agy --print`. In interactive `agy`
   sessions (or the desktop app) you also get:
   - `/boost <task>` (paid plans): a deep-reasoning pipeline with implementer, challenger, and
     verifier workers, for nasty bugs, race conditions, and tightly coupled refactors.
   - `/teamwork <goal>` (paid plans): a multi-day team with a scoping interview, sentinel, critics,
     and auditors. Google used it for autonomous benchmark-driven optimization (1.5–2.7x kernel
     speedups).
   - `/swarm <task>` (all plans, preview): named workers on a shared message board. Quota drains
     fast.

   One experiment: `agy` expands slash commands in print mode by default (it has a
   `--disable-slash-commands` flag to turn that off). However, sase wraps every prompt in a
   preamble, so a sase prompt never starts with `/boost`. Wiring that up would be a sase feature.
2. **Remote Agents (`agy --remote-agent`, Pro/Ultra).** Sessions run in Google's cloud against
   attached GitHub repos or Drive files and keep going while your machines are off. **Remote
   Control** (`agy remote-control start`) lets you drive athena's `agy` from the web or your phone.
   Both use plan quota.
3. **Jules** (jules.google), an asynchronous GitHub coding agent that opens PRs. Its page lists 100
   tasks/day and 15 concurrent on Pro, and 300/day and 60 concurrent on Ultra. The page still cites
   Gemini 3 Pro, so it may be stale. Useful for routine maintenance PRs on your repos without using
   `agy` quota (I could not confirm whether Jules shares quota with Antigravity).
4. **Gemini Notebook** (formerly NotebookLM): 300 sources per notebook on Pro, 600 on Ultra. Load a
   month of `sase--research` reports or a design corpus and query it with citations. Its audio
   overviews complement `sase-listen`.
5. **The new Gemini agent** (launched 2026-12-14, free tier included, US). One continuous
   conversation that runs Tasks: scheduled routines, daily briefs, forwarding an email to get
   something done, calling US businesses, and Google Pay checkout. Also available:
   - **computer use** in the Mac app (Plus/Pro/Ultra)
   - **Chrome auto-browse** (US)
   - **Deep Research** for long cited reports
6. **Google Cloud monthly credits ($10 on Pro) and AI Studio limits.** Use them for direct Gemini
   API calls from your own tools, e.g. Nano Banana 3 or Neon in scripts, or a pay-as-you-go
   fallback that does not touch your Antigravity quota. Colab's 200 compute units per month cover
   GPU experiments.
7. **Workspace AI.** AI Inbox and Gemini in Gmail, Docs, and Vids, plus Gmail Live and Docs Live
   (US mobile, rolling out). Note that `sase_gmail` is read-only, so these are separate.
8. **Media.** Nano Banana 3 for image editing (object/layer edits, up to 8K through the API), Omni
   Flash video in Flow (1,000 credits per month on Pro), and Flow Music / Lyria 3.5 (10,000 credits,
   about 2,000 songs per month on Pro).
9. **Family sharing.** Pro and Ultra share both storage **and AI** with up to 5 people, which lowers
   the effective cost of Ultra if anyone in your household would use it.

## 7. sase follow-ups found during this research

These are outside the scope of the question, but they explain errors you might hit. All were
checked live on 2026-12-16 with `agy` 1.5.32 on athena:

- **Broken now:** `gemini-3.8-flash-*` and `gemini-4-argon-*` are Enterprise-only, and `agy` rejects
  them for your Pro account. The affected places:
  - The agy `tiers` (`large: gemini-3.8-flash-high`, `small: gemini-3.8-flash-low`) in
    `src/sase/llm_provider/models.yml`
  - The `agy/gemini-3.8-flash-high` member of the shipped `@xsmall` alias
  - `#research_swarm`'s "on other accounts pass `gemini_model=agy/gemini-3.8-flash-high`" hint
  - The `docs/reference/providers/agy.md` claim that 3.8 Flash is "available on every plan"

  Hydrogen is now the only all-plans model, so it is the natural new tier default.
- **Broken in chezmoi config:** `m_agy`, `m_agy_pro`, `m_agy_pro_flash`, and `m_swarm` in your
  `sase.yml` point at `gemini-3.7-flash-high` (and 3.6), which are Enterprise-only.
- **Uncatalogued:** `gemini-4-carbon-{high,medium,low}`, the three `gemini-pro-orchestrator*` slugs,
  and Claude Opus/Sonnet 5.5 under `agy`. The catalogued Claude 4.6 and `gpt-oss-120b-medium` slugs
  are gone upstream.
- **Stale advisory:** the Hydrogen advisory says it is not available on Free or AI Plus, but
  Antigravity's current table shows Hydrogen on every plan.

## 8. Unverified or uncertain

- The Ultra 20x price ($199.99) is confirmed by secondary sources and by Google's "$200/month"
  wording, but not as an exact figure on a Google page.
- The mapping of Google Cloud credits to tiers ($10/$40/$100) and the AI-credit pack prices are
  secondary.
- Wokey's quota sizes and the 3x Carbon weighting come from vendor telemetry; Google has not
  announced them.
- I found no current Google page for **Deep Think** (last seen: Gemini 3 Deep Think, Ultra-only,
  Feb 2026) or for **Gemini Spark** (Ultra 2026-05, US Pro rollout announced on X). Neither appears
  on the current plan pages, so check in the app before paying for either.
- The Jules limits may be stale. Whether Jules and the Gemini app share quota with Antigravity is not
  documented. Google lists their limits as separate.
- The Gemini app's per-feature availability table didn't render in text, so per-tier feature checks
  beyond the plan page are unconfirmed.

## Sources

**Google (primary)**
- [Google AI plans](https://one.google.com/about/google-ai-plans/) · [Google One plans](https://one.google.com/about/plans)
- [Gemini Apps limits & feature availability](https://support.google.com/gemini/answer/16275805) · [About Gemini models](https://support.google.com/gemini/answer/18648722) · [Use Google AI Pro benefits](https://support.google.com/googleone/answer/14534406)
- Antigravity docs: [models](https://antigravity.google/docs/models/) · [plans](https://antigravity.google/docs/plans) · [pricing](https://antigravity.google/pricing) · [credits](https://antigravity.google/docs/cli/credits/) · [boost](https://antigravity.google/docs/boost) · [swarm](https://antigravity.google/docs/swarm) · [teamwork](https://antigravity.google/docs/teamwork) · [remote agents](https://antigravity.google/docs/remote-agents) · [remote control](https://antigravity.google/docs/cli/remote-control) · [subagents](https://antigravity.google/docs/subagents) · [browser](https://antigravity.google/docs/browser)
- Antigravity blog: [Changes to Antigravity plans (2026-05-19)](https://antigravity.google/blog/changes-to-antigravity-plans/) · [Neon](https://antigravity.google/blog/gemini-4-neon-in-google-antigravity/) · [Hydrogen and Orchestrator](https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity/) · [Carbon and /swarm](https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity/) · [Nano Banana 3](https://antigravity.google/blog/nano-banana-3/) · [Autonomous codebase optimization](https://antigravity.google/blog/autonomous-codebase-optimization-with-teamwork/)
- Model posts: [Introducing Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) · [Gemini 4 Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/) · [Carbon now available](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) · [Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) · [Gemini 4 Argon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-argon/)
- [AI Studio model docs](https://aistudio.google.com/docs/models) ([Neon](https://aistudio.google.com/docs/models/gemini-4-neon), [Carbon](https://aistudio.google.com/docs/models/gemini-4-carbon))
- [Ultra in third-party coding agents (2026-12-09)](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/) · [Lyria 4](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/) · [Project Genie](https://labs.google/projectgenie) · [Gemini Omni](https://deepmind.google/models/gemini-omni/)
- [Gemini Apps release notes](https://gemini.google/release-notes/) · [Gemini Notebook plans](https://notebook.google/plans) · [Jules](https://jules.google/)

**Third party**
- [Artificial Analysis leaderboard](https://artificialanalysis.ai/leaderboards/models)
- [Wokey: Antigravity limits (Dec 2026)](https://wokey.ai/antigravity-limits) (vendor telemetry)
- [Enjoy.dev: Pro vs Ultra for Antigravity](https://enjoy.dev/blog/google-ai-pro-vs-ultra-antigravity/) (vendor)
- [9to5Google: Ultra in third-party agents](https://9to5google.com/2026/12/09/google-ai-ultra-gemini-agents/)
- [pinkcard.cc: Google AI credits pack prices](https://pinkcard.cc/en/guides/google-ai-credits-payment/) (from search summaries only, not fetched)

**Local evidence (athena, 2026-12-16)**
- `agy --version`, `agy models`, `agy usage`, `agy -p "/credits"`, and rejected-slug probes
- sase `src/sase/llm_provider/models.yml` and `docs/reference/providers/agy.md`
- `sase macro show research_swarm`, plus `~/.config/sase/sase.yml` (chezmoi-managed)
- `usage.json` / `run_metadata.json` in `~/.sase/projects/*/artifacts/ace-run/`
- Prior research: `202611/argon_hydrogen_completion_and_swarm/` (consolidated report)
