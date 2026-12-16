# Is Google AI Ultra worth it for SASE?

**Independent research by cdx · 16 December 2026 · U.S. personal accounts · prices in USD**

**I would try Ultra 5x for one billing cycle if this is a typical working week.** The signed-in Antigravity CLI identified your plan as **Google AI Pro**. I used U.S. pricing based on the $20 figure and your time zone. Its Gemini allowance was already **99.53% used for the week** on Wednesday evening, with the next weekly reset on Sunday morning. If this was an unusual burst, keep Pro, use the other tools below and price a one-time top-up. I would hold off on Ultra 20x until you have evidence that 5x is too small.

**You can try Gemini 4 Carbon in SASE now.** The first two experiments I would run are `%m:agy/gemini-4-carbon-high` on a difficult problem Neon couldn't solve and `%m:agy/gemini-pro-orchestrator` on a multi-file change. Keep Neon for routine research and demanding coding. For image quality, look at the image generator separately.

## What the upgrade buys

These are the regular monthly prices on [Google’s U.S. subscription page](https://gemini.google/us/subscriptions/?hl=en). I used its detailed comparison table for the two Ultra variants and [Google One’s Ultra benefit terms](https://support.google.com/googleone/answer/16286513?hl=en) for the quota multipliers. Taxes, your billing channel and temporary offers can change the checkout amount.

| Benefit | Pro today | Ultra 5x | Ultra 20x |
| --- | ---: | ---: | ---: |
| Monthly subscription | $19.99 | $99.99 | $199.99 |
| Extra vs Pro per month | — | $80 | $180 |
| Extra vs Pro over 12 monthly payments | — | $960 | $2,160 |
| Gemini app and Antigravity usage, relative to Pro in each | 1× | 5× | 20× |
| Gemini app context | 1M tokens | 1M | 1M |
| Google Cloud credits claimable per month | $10 | $40 | $100 |
| Colab compute units per month | 200 | 1,000 | 2,000 |
| Extra Flow credits per month | 1,000 | 10,000 | 25,000 |
| Drive, Gmail and Photos storage | 5 TB | 20 TB | 30 TB |
| YouTube benefit where eligible | Premium Lite individual | Premium Family | Premium Family |
| Google Home Premium where eligible | Standard | Advanced | Advanced |

Ultra gives Antigravity requests priority and early access to new models as capacity permits. It also adds access to Project Genie and higher creative limits. For family sharing, the Ultra purchaser needs to be the family manager to share YouTube Premium. Check existing YouTube billing before counting any savings. Google also describes a 10 TB Pro option, but I found no separate Antigravity allowance for it. [Pro benefits](https://support.google.com/googleone/answer/14534406?hl=en), [Ultra memberships and billing restrictions](https://support.google.com/googleone/answer/16476748?hl=en), [family eligibility](https://support.google.com/googleone/answer/16286513?hl=en-419).

**How to value the two jumps.** At full utilization, 5x costs almost exactly five times the Pro fee. It mainly saves downtime and gives you the other benefits. Moving from 5x to 20x costs another $100 for four times the advertised capacity. If you already pay for enough eligible API or Cloud use to exhaust the extra credits every month, the effective increases over Pro could fall to $50 and $90 respectively. Count only expenses you'd actually displace. At a personal value of $40 per hour, 5x needs to save two hours per month to justify $80 on time alone.

### Carbon access depends on where you work

| Where you ask | Paid Pro | What Ultra changes |
| --- | --- | --- |
| [Antigravity CLI, including SASE’s `agy` provider](https://antigravity.google/docs/models/) | Hydrogen, Neon, **Carbon**, Orchestrator, Claude Sonnet 5.5 and Opus 5.5 | Same current core lineup with more quota and priority |
| [Gemini app](https://support.google.com/gemini/answer/18648722?hl=en) | Hydrogen and Neon, plus Auto in regular chat | Adds manual Carbon selection. Auto favors fast models, so select Carbon explicitly |
| [Search AI Mode](https://support.google.com/websearch/answer/16011537?hl=en) | Eligible adults can already choose Carbon or Neon in the input menu | More access. Try this on Pro for a difficult web question |
| [AI Studio Playground and Build](https://aistudio.google.com/docs/google-ai-plans) | Daily web allowance including Hydrogen, Neon and Nano Banana 3 | Carbon included and higher daily limits. A paid API key can also access Carbon on Pro |
| [Gemini API](https://aistudio.google.com/docs/pricing) | Separate API account, rates and billing | Larger claimable credits. Metered calls still draw against API billing |

Standard Workspace subscriptions do not raise the [individual Antigravity limit](https://antigravity.google/docs/plans/). The [Carbon launch announcement](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) described Ultra access. The current Antigravity-specific documentation explicitly includes **paid Pro**, and the signed-in CLI independently confirmed the selection. Standard trials and promotional offers can differ from a paid subscription.

## What is actually running out?

I checked Antigravity CLI 1.5.32 with `agy usage` and the fresh SASE reading from `sase usage list -p agy`. These account-level readings capture one moment on December 16. They cannot tell us how much came from SASE or whether the week was typical.

| Antigravity allowance | Remaining at inspection | Next reset, US Eastern |
| --- | ---: | --- |
| Gemini, five hours | 89.33% | Dec 16, 7:33 p.m. EST |
| Gemini, weekly | 0.47% | Dec 20, 7:25 a.m. EST |
| Third-party models, both windows | 100% each | No time shown |

The CLI rounds the weekly figure to 0%. A five-hour refresh cannot restore an exhausted weekly allowance. Neon, Hydrogen and Carbon share Gemini capacity. Switching among them can change the cost of future work, but won't reset a depleted pool. The independent third-party meter is a useful reason to try Claude through Antigravity. I didn't run a paid request to test behavior at exhaustion.

[Antigravity quotas](https://antigravity.google/docs/plans/) depend on work performed and available capacity. A long debugging loop can consume far more than a short question. Google does not promise a fixed number of SASE tasks, parallel slots or tokens per week. Even if you spread the observed 99.53% usage evenly over about 3½ days, that pace projects to roughly two Pro allowances in a week. That rough estimate supports starting at 5x, though it misses any work you held back. [Gemini Apps](https://support.google.com/gemini/answer/16275805?gl=US&hl=en) have their own compute limits, visible under **Settings → Usage Limits**. Move a research pass there when the CLI is tight.

**A cheaper option for isolated bursts.** The CLI’s `Use AI Credits` setting was off. I couldn't verify account-specific pack prices or Google One’s separate auto-reload setting. Eligible plan managers can buy a one-time pack through [Google One](https://one.google.com/ai/credits). Google gives examples from 500 to 20,000 credits. Check the quoted price and expiry at checkout. The [purchase instructions](https://support.google.com/googleone/answer/17103110) don't give a fixed cost per SASE run. In interactive `agy`, use `/credits` to check the balance and `/config` to allow spending after baseline quota runs out. I would leave Google One auto-reload off and disable CLI overages again after the burst. Those are separate controls. If your top-ups cover the work for under $80 a month, they beat 5x on cash cost alone. [CLI controls](https://antigravity.google/docs/cli/credits/) and [eligibility and shared credits](https://support.google.com/googleone/answer/16287445).

## The Gemini models I would use in SASE

Put one of these directives at the start of a SASE prompt. Each one resolved to the intended provider and model in this checkout and passed the CLI’s read-only `/model` check. Use the full `agy/` prefix and put effort in the model name. Leave off separate SASE effort directives. Carbon goes up to high. Neon and Hydrogen also offer xhigh.

| Work | SASE directive | Why I would choose it |
| --- | --- | --- |
| Source comparison, chart reading, code review, most feature work | `%m:agy/gemini-4-neon-high` | Strong general choice. Ask for source dates, contradictory evidence and a reproducible check |
| Difficult synthesis or review where one mistake would invalidate the answer | `%m:agy/gemini-4-neon-xhigh` | Test deeper reasoning on the familiar model before changing families |
| A persistent race, migration across repositories, ambiguous architecture or research dead end | `%m:agy/gemini-4-carbon-high` | Let the strongest long-horizon specialist examine each step. Give it a clean problem statement so it can challenge Neon's assumptions |
| Tests for a specified function, log triage, document edits, bulk extraction | `%m:agy/gemini-4-hydrogen-medium` | Fast execution for work with cheap verification. Have Neon check the exceptions |
| Several files with an objective test | `%m:agy/gemini-pro-orchestrator` | Carbon plans and reviews, with Hydrogen as the usual executor. The executor can return a failed assumption to the planner |
| Routine implementation with a planning step | `%m:agy/gemini-pro-orchestrator-neon` | Neon plans with a faster executor. A useful candidate for day-to-day development |
| Independent critique when the Gemini pool is tight | `%m:agy/claude-sonnet-5-5-high` or `%m:agy/claude-opus-5-5-high` | Optional non-Gemini control via the Google plan. Different from the native Claude provider |

[Orchestrator](https://antigravity.google/docs/models/#orchestrator) coordinates a planner and executor within one turn. Check the actual pairing in interactive `agy` with `/model`, then highlight Orchestrator and press Tab for the executor. For read-only reviews the planner may answer directly. In [Google’s Terminal-Bench 4.1 test](https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity/), the Carbon/Hydrogen combination approached solo Carbon's success rate while using 24% less quota and finishing 19% faster on average. Savings over Neon remain unmeasured.

### Is Carbon better?

[DeepMind describes Neon](https://deepmind.google/models/model-cards/gemini-4-neon/) as a Carbon derivative tuned for frequent, complex tasks. Independent data support keeping it in regular use. These are Artificial Analysis measurements retrieved December 16 at each model’s highest listed Antigravity effort. The times are for that benchmark mix.

| Model and source | Intelligence Index | Minutes per index task | API cost per index task |
| --- | ---: | ---: | ---: |
| [Neon xhigh](https://artificialanalysis.ai/models/gemini-4-neon/) | 62 | 20.3 | $6.44 |
| [Carbon high](https://artificialanalysis.ai/models/gemini-4-carbon/) | 60 | 25.3 | $7.76 |
| [Hydrogen xhigh](https://artificialanalysis.ai/models/gemini-4-hydrogen/) | 54 | 13.0 | $3.16 |

A two-point lead on a broad index is a weak basis for predicting which model will resolve your next bug. [Google’s evaluations](https://deepmind.google/models/gemini/) also split the results. Carbon led Neon on Agents’ Last Exam v1.1 (77.4% vs 75.8%), while Neon led on Chartography (73.5% vs 72.5%). These are different evaluation runs. None measures SASE usage charges or guarantees local performance.

### Why the SASE picker can mislead you

At SASE revision `b1cbeb07d6`, `src/sase/llm_provider/models.yml` lists Neon and Hydrogen but omits Carbon and Orchestrator. The bundled large and small Antigravity defaults still select Gemini 3.8 Flash. The current [Google model table](https://antigravity.google/docs/models/) puts standalone Argon and 3.8 Flash in Enterprise, and neither appeared as a standalone option in `agy models` here. A legacy Orchestrator (Argon) entry did appear. I would skip it.

Explicit provider/model names can pass through even when missing from the picker. I verified this in `_registry_resolution.py` and checked how `_agy_invocation.py` supplies `--model`. In your current SASE configuration the `@image` alias can choose Codex, Grok or Neon xhigh. Pin `agy` when comparing Google results. SASE’s Antigravity adapter limits the initial prompt to **120 KiB** and [Antigravity documents up to 512K tokens for Neon](https://antigravity.google/docs/models/#gemini-4-neon). Give SASE references to files it can read during the task. The Gemini app's 1M context figure doesn't remove either constraint.

For a reproducible access check without starting a model turn, run the following in a shell.

```sh
agy models
agy --model gemini-4-carbon-high -p "/model" --output-format json
agy usage
sase usage list -p agy
```

The second command should echo the selected ID with `num_turns` equal to zero. The last command reads the SASE cache. These checks establish selection and available quota only. I ran no live generation and made no purchases or configuration changes. I didn't inspect your billing statement. The credit checkout and AI Studio account dashboards linked here require sign-in and are included as destinations from Google's instructions.

## Images and video

**The reasoning model directs the image tool.** Spending more reasoning effort can improve the brief, layout instructions and critique. It doesn't select a different image renderer. Antigravity’s [December 8 rollout announcement](https://antigravity.google/blog/nano-banana-3/) says the built-in image agent is moving to **Nano Banana 3** for personal accounts. The [general model reference](https://antigravity.google/docs/models/#additional-models) still names Nano Banana 2. The installed CLI changelog confirms the image agent, but the renderer of any particular past SASE result is unknown.

- **For a controlled comparison on Pro**, give Neon the same screenshot, palette, exact labels and requested PNG dimensions you give Nano Banana 3 directly in [AI Studio](https://aistudio.google.com/docs/google-ai-plans) or the [Gemini app](https://support.google.com/gemini/answer/16275805?hl=en). Score spelling, alignment, transparency and how well one small revision preserves the rest. For charts with exact values, render the data in code and use generated art for illustrations.
- **For a demo clip**, use Flow. Its monthly credits are specific to Flow. You also get 50 daily credits, with unused daily and monthly balances expiring at their respective resets. At today's Omni Flash 1.2 rate of three credits per second at 720p, ten seconds costs 30 credits. Monthly extras alone cover roughly 33, 333 or 833 such generations across Pro, 5x and 20x. Ultra adds 4K video upscaling. Eligible Ultra 20x users also get a zero-credit lower-priority mode for Veo 3.1 Lite. [Flow credit schedule and rates](https://support.google.com/flow/answer/16526234?hl=en).

## Other ways to put the subscription to work

1. **Run a separate evidence check in Gemini Deep Research.** In the [app’s source picker](https://support.google.com/gemini/answer/15719111), combine public search with release notes and an uploaded design doc, or turn search off for an internal-only comparison. Ask for a table of claims, dated evidence and unresolved conflicts. Bring only the disputed rows to SASE for verification against code. Ultra reports can add interactive visuals when Gmail and Drive aren't included as sources.
2. **Build an ongoing research notebook.** Put selected papers, transcripts and your own conclusions in [Gemini Notebook, formerly NotebookLM](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/). Ask for source-linked disagreements and a short audio briefing for the commute. Add each new release note and ask which earlier conclusions changed. [Notebook limits](https://support.google.com/gemininotebook/answer/17670842?hl=en) also scale to 5× or 20× Pro.
3. **Use AI Studio for experiments and Colab for evaluation.** Compare a fixed set of ten prompts in Playground, prototype a small UI in Build, then use a [Colab](https://support.google.com/googleone/answer/14534406?hl=en) notebook to score the outputs against expected values. Keep the API key unselected while using the web allowance. AI Studio resets daily. The programmatic Deep Research and Antigravity Preview agents require API billing.
4. **Delegate isolated work away from the home server.** [Antigravity Remote Agents](https://antigravity.google/docs/remote-agents/) can run a test or investigate a small reproducible issue on a hosted machine while your laptop sleeps, already on Pro. Give one a clean project with no private credentials and ask for a test reproducing the bug. Keep tasks that need your local SASE state or hardware on your own machine.
5. **Turn connected apps into a daily digest.** With the appropriate apps connected, try “Every weekday at 8 a.m., summarize today's calendar and outstanding email decisions. Link the source messages and draft replies for review.” [Gemini schedules](https://support.google.com/gemini/answer/16316416) require History on and allow up to ten active schedules. Use them for summaries where some delay is acceptable. Only connect data you're comfortable including.
6. **Try a second coding environment if you upgrade soon.** Through **January 9, 2027**, eligible Ultra subscribers or paying family managers can connect tools including OpenCode, Amp and Pi with the official Google AI Ultra sign-in. This [pilot](https://aistudio.google.com/docs/google-ai-plan-in-other-apps) gives one additional monthly allowance across eligible apps. SASE itself isn't listed. Treat it as a short experiment in a supported client, give it no recurring dollar value, and keep Antigravity credentials confined to Antigravity. [Google's December 9 announcement](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/).

### A developer benefit worth claiming even on Pro

In [AI Studio](https://aistudio.google.com/docs/google-ai-plans#claim-api-credits), the primary subscriber can select **Claim monthly credits** or **Redeem**, choose a Cloud project and link billing. Each monthly grant lasts 12 months. A new Prepay account may require a $5 deposit and needs a positive paid balance before promotional credits apply. Set a [project spend cap](https://aistudio.google.com/spend) before automating requests and watch the [billing dashboard](https://aistudio.google.com/billing). [Developer Program billing FAQ](https://developers.google.com/profile/help/faq?hl=en).

For scale, at [current standard API prices](https://aistudio.google.com/docs/pricing), a single call with 100,000 uncached input tokens and 10,000 total output tokens including thinking would cost about **$0.225 Hydrogen, $0.45 Neon or $0.60 Carbon** before extra tools. A multi-step agent can make many calls. These dollar credits apply to eligible billed use. Flow credits, purchased Google One AI credits and baseline Antigravity allowance have separate rules. Adding a paid API key to the CLI changes the billing route, so keep the normal subscription login for SASE unless you deliberately want metered usage.

## My one-cycle decision test

- **If the current week was unusual**, stay on Pro for the next weekly reset. Try one representative coding task on Orchestrator, a routine task on Hydrogen, and a hard research question on Carbon against Neon. For a fair comparison, start from the same files in separate clean sessions, use identical acceptance tests and avoid other Gemini jobs while measuring.
- **If the current week was typical**, choose monthly 5x in [Google One](https://one.google.com/about/google-ai-plans/). Track the two quota windows separately before and after jobs. Record elapsed time, corrections needed, tests passed or source errors found, and hours of work blocked by quota. One observation cannot tell us how much work you would have submitted after hitting the limit.
- **Before renewal**, keep 5x if it recovers $80 a month in time, avoided overages or bundles you actually use. Return to Pro if the new task mix does just as well there. Consider 20x if 5x still blocks valuable work and the next increase is worth another $100 per month.
