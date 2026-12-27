---
title: Pace — steer size aliases from the weekly outlook
create_time: 2026-12-27
author: research.sase-262.grk
status: recommendation
---

# Pace: steer size aliases from the weekly outlook

**Recommendation.** Build an opt-in overlay named **Pace**. It leaves the configured and shipped size aliases alone and, while it is fresh, resolves `@small`, `@medium`, `@large`, and `@xlarge` to an ordered fallback whose head is the smartest safe model of the highest-preference provider that can still last until its weekly reset. On the afternoon of 2026-12-27 that head is `codex/gpt-6.3-astra@xhigh`. Claude is omitted until its weekly outlook returns to "lasts to reset." `@xsmall` stays on the shipped cheap pool. Explicit models, launch pins, and manual overrides still win.

This is worth building. The data, the chart, and the manual workaround already exist. The missing piece is a calm controller that follows the same outlook the chart already prints.

## What the chart is saying

The Bob note's screenshot (`bob/img/20261227_152926.png`, athena, about 15:29 EST on 2026-12-27) is `sase stats usage -r 7d`, then the Claude drilldown. It is the weekly lens, which is the right lens for this feature. A second local read at 16:07 (`sase stats usage -j -r 7d` and `sase usage list --json`) still shows the same shape. The two reads are a few percent apart because the 24-hour rate moved; both say Claude runs out before Saturday.

| Provider window | 15:29 screenshot | 16:07 read | Outlook |
| --- | --- | --- | --- |
| Claude weekly, all models | 84% left. 24h about 21%/day. Empty in 4 days (Thu 15:22). Reset Sat 19:00. Sustainable about 13%/day. | 84% left. 24h 19.1%/day, budget ratio 1.39. 6h 24.3%/day, ratio 1.77. Empty 2027-01-01 01:55. Reset 2027-01-02 19:00. | `runs_out` |
| Codex primary | 95% left. Lasts to reset. 24h about 7.6%/day. | 95% left. 24h 6.0%/day, ratio 0.38. Projected 41% used at reset. Reset 2027-01-02 17:33. | `lasts` |
| Antigravity Gemini weekly | 96% left. Lasts. 24h about 1.7%/day. Reset Thu 08:32. | 96.1% left. 24h 1.3%/day (rough). Projected 8.8% used at reset. | `lasts` |
| Antigravity 3p weekly and 5h | Full, idle in the later read. | 100% left, idle. | `idle` |
| Grok included weekly | 97% left, idle 28h. Reset Thu 13:49. | 97% left, idle. 24h about 1%/day (rough). Projected 6.9% used at reset. | `idle` |
| Muse weekly, all models | 85% left. Lasts. Reset Sun 19:00, about 3.5h out. | 85% left. Reset 2026-12-27 19:00. Projected 15% used at reset. | `lasts`, then a new week |
| Claude Fable weekly | 100% left in the drilldown table. | 100% left, and the usage cache marks that window stale. | `idle`, not fresh enough to spend |

Claude's collector was `degraded` at 16:07 (two probe timeouts). The weekly window itself was fresh, from a stream event, with `applicability.kind: product`. Pace should trust a fresh window even when the probe pipeline is degraded. A stale window is not a destination.

The spare-capacity arithmetic is why a waterfall beats spraying every subscription. Claude's sustainable burn to an empty reset is about 13%/day (the chart's own "up to 13%/day"; 84 points over about 6.1 days). The 24-hour rate is several points above that. Codex is burning about 6%/day against a sustainable rate near 16%/day, so it has room for Claude's excess. Gemini, Grok, and Muse are almost untouched. The next preference can absorb the shed. The lower three should stay quiet.

## What the manual workaround is actually doing

Chezmoi `home/dot_config/sase/sase.yml` does not override `model_aliases.builtin`. Under `llm_provider` it sets `default_effort: xhigh` and nothing else. The live steering is machine-local Launch Control state:

- Claude is **soft-disabled** until 2027-01-19 06:55 EST (`~/.sase/llm_provider_disables.json`, source `ace`, created 2026-12-20 06:55).
- `@large` is pinned to `codex/gpt-6.3-astra@xhigh` for the same interval (`~/.sase/llm_override.json`).
- `@small` and `@medium` were pinned to that same Astra target at 15:25 today, expiring 2027-01-02 17:25, just before the Codex reset.
- `@xxlarge` is pinned to `claude/opus@xhigh` until 2027-01-21. That name is a custom alias in the `researchers` bucket ("Consolidate research with Claude Fable or Gemini Carbon"), currently a two-member round-robin whose peeked member is `agy/gemini-4-carbon-high`. It is a specialty pool, separate from the five size aliases.
- There is no provider-priority file.

The catalog peek at the same time shows the hole in this workaround. `@xlarge` is the shipped ordered fallback and its peeked target is still `claude/opus@xhigh` with provenance `soft`. A soft disable never diverts `||`. `@xlarge` keeps spending the window the soft disable was meant to protect. Pool aliases do move off a soft member when another member can cover, but they round-robin the survivors. They do not prefer Codex over Gemini, and they do not upgrade `@small` from Luna to Astra.

The durations are also guesses. `@large` stays on Codex until 19 January even though the Claude week resets on 2 January. `@small` and `@medium` expire near that reset. Pace's job is to make those dates unnecessary.

## Is this a good idea?

Yes. The goal is right, and the materials are already in the product:

- Usage windows, burn rates, and the four outlooks (`used up`, `idle`, `empty in …`, `lasts to reset`) are measured in sase-core and drawn by `sase stats usage`. The glossary rule is already the right one: overlapping windows stay independent, and a window's percent is never added to another window's percent.
- Size aliases are the load valve. Delegated work, the default model, and most launches enter through `@xsmall` … `@xlarge`.
- `decisions:size-alias-effort-ladder` already fixes the shipped quality ladder and requires each shipped alias to be able to reach more than one provider. That decision should keep governing the baseline. Pace is an opt-in overlay on top of it.
- Temporary overrides, soft disables, and provider priority each solve a neighboring problem and leave this one open. Overrides pin one alias to one model for a duration someone has to pick. Soft disable does not move an ordered fallback and does not choose the next provider's best model. Priority reorders an existing `|` pool and does not touch `||`.

The risky version of the idea is a job that rewrites `sase.yml` on a timer. That file is chezmoi-managed, shared across machines, and reviewed as source. A 60-second usage routine must not edit it. The safe version writes a machine-local effective chain, the same way overrides and disables already live under `~/.sase/`.

Two goals in the brief pull in different directions, and they do have a single reading that matches the screenshot:

- "The smartest model I can, for as long as I have usage" means: while the preferred provider's weekly outlook lasts, every steered size alias uses that provider's best safe model. With a comfortable Claude week, `@small` through `@xlarge` are Opus at `xhigh`.
- "Use the quota up on a consistent basis without exhausting it" means: follow the chart's safe-pace line. When the preferred provider would be empty before the reset, stop sending it new size-alias work. Spend the next preference, which still has slack. Do not hit 0%, because 0% becomes a usage-limit hard disable, a drain, and lost in-flight work.

What the screenshot does **not** ask for is emptying Grok and Muse while Codex still lasts. Leftover quota on a lower preference is the correct result of a preference order. See the adjustments below.

## Adjustments to the brief

These are deliberate changes to the request. Each one is load-bearing.

1. **Steer the effective alias, and leave the configured alias stored.** "Programmatically control the size model alias configuration" should mean the value Launch Control and `%model:@large` resolve to. It should not mean rewriting chezmoi. The preference list and `enabled: true` belong in chezmoi. The computed chain belongs in `~/.sase/llm_pace.json`.

2. **Keep `@xsmall` on the shipped cheap pool.** The brief's "99%" leaves the lookup and formatting alias alone. `@xsmall` is that 1%. A `promote_xsmall` switch can put it on the Pace chain later. Default it off.

3. **Do not auto-steer custom aliases.** `@xxlarge` is a Fable/Carbon research pool with its own pin to Opus. Specialty aliases stay put unless their names are listed in config. The five built-in sizes are the default list, minus the `@xsmall` exception above.

4. **Switch providers. Do not step Opus down to Sonnet to save a shared meter.** Claude's weekly window is `applicability.kind: product` for the Claude product. Opus and Sonnet draw down the same percent. A dumber model on the same meter does not buy a later reset. Inside the chosen provider, use that provider's smartest non-advisory model at its top effort rung. The size name still selects planning policy (`#plan` for large and xlarge). It stops selecting a weaker model merely to save quota.

5. **Bind each candidate to the worst fresh window that applies to it.** Do not average the 5-hour window with the weekly window. A model is eligible only when every fresh, in-horizon window that covers it is healthy. Fable sits in the Claude product window and in `weekly:claude-fable-5`. If the product window is `runs_out`, Fable is shedding even while its own meter reads 100%. Antigravity Gemini models bind to `gemini-weekly` and `gemini-5h`. The idle `3p` windows are a different product. "Gemini via Antigravity" does not mean spending the 3p meter, and it does not mean routing Claude or Codex traffic through Antigravity.

6. **Waterfall, in the configured preference order.** Spend the best provider up to its safe pace. Overflow goes to the next provider that is under pace. Do not pull work onto Grok or Muse, or onto a window that resets in the next couple of hours, just so a lower subscription ends the week empty. Equal priority is real: Grok and Muse share one rung and, when that rung is leading, share one round-robin pool.

7. **No silent advisory models.** Neon, Carbon, Muse Wonder, and the Contributor variants carry advisories. The automatic head for Antigravity is `agy/gemini-4-hydrogen-xhigh`. The automatic head for Muse is `muse/muse-spark-1.3@xhigh`. Bryan already reaches for Neon from `#m_agy_pro`. That choice belongs on an explicit `models.agy` line, where he can see it, because Neon and Hydrogen spend the same Gemini weekly window and the difference is quality plus entitlement.

8. **No reserved "always Opus for `@xlarge`" slot.** Today's `@xlarge` fallback is still Opus while the week is projected to run out. That leak is part of the over-burn. Pace moves `@xlarge` with the other steered sizes. A manual override is the way to keep Opus anyway.

9. **This is a config field, not a feature flag.** `sase/memory/sase_flags.md` reserves flags for temporary betas and sunsets. Choosing Pace forever is `llm_provider.pace.enabled`, default `false`.

10. **Do not move agents that are already running.** Pace changes the next resolution. Draining live work stays the usage-limit hard-disable path, which Pace exists to avoid.

## The controller

Evaluate after the usage cache updates. The scheduler already refreshes on a 60-second routine. Evaluation can run that often. **Commits** wait for a dwell, proposed at 2 hours, except for a safety trip: `used up`, or remaining at or under the reserve (proposed 8%), applies on the next evaluation.

For each provider, consider only fresh windows that cover the candidate model and that reset farther out than the dwell. A Muse week with three hours left can still be read; a window that resets inside the dwell does not cause a move. The provider's mode is the worst of those windows:

```mermaid
---
title: "How hot is this provider window?"
accTitle: "Pace provider modes from a usage outlook"
accDescr: "A fresh window lands in shed, absorb, cruise, or unknown. Only absorb may lead the Pace chain."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 16
    wrappingWidth: 220
---
flowchart TD
  Q{{"`**Fresh window?**`"}}
  SHED["`**Shed**<br/>Leave the chain`"]
  ABS["`**Absorb**<br/>May lead the chain`"]
  CRU["`**Cruise**<br/>Hold, do not pull`"]
  UNK["`**Unknown**<br/>Not a destination`"]
  Q -->|No| UNK
  Q -->|Runs out, or reserve| SHED
  Q -->|Lasts, under the band| ABS
  Q -->|Between the bands| CRU
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class Q decision
  class SHED risk
  class ABS outcome
  class CRU,UNK muted
```

A fresh window sheds when its outlook is `used up` or `runs_out`, when remaining is at or under the reserve, or when the 24-hour budget ratio is above 1.15. It absorbs when it `lasts` or is `idle` with room, the reset is beyond the dwell, and the budget ratio is under 0.85. Idle with no measured rate counts as under the band. The band between holds the current assignment. An unknown provider is not a destination; if the current head's data goes stale or the collector is `failing` and the window is stale, that alias falls back to its baseline expression.

The chain, highest preference first:

- The first `absorb` provider leads, using its configured pace model.
- One further `absorb` provider is the `||` outage tail. A missing CLI then falls through without waiting for the dwell, and the tail does not take traffic while the head is up.
- A tied rank that is leading becomes one legal pool: `(grok/grok-4.7@xhigh | muse/muse-spark-1.3@xhigh) || <next absorb>`. The selector grammar already allows one parenthesized pool plus a tail. A second tied rank in the same expression is a later grammar question; v1 keeps the tail as a single model.
- `shed` providers are absent. `cruise` providers are absent from a newly computed chain and are kept only by the dwell, which refuses to publish a new chain until the dwell has passed.
- If nobody absorbs, the chain is the baseline expression. Pace fails open.

Default heads, one top rung each, advisory models excluded:

| Preference | Pace model | Window it spends |
| --- | --- | --- |
| Claude | `claude/opus@xhigh` | Claude product weekly, plus any fresh shorter Claude window |
| Codex | `codex/gpt-6.3-astra@xhigh` | `codex:primary` |
| Antigravity | `agy/gemini-4-hydrogen-xhigh` | `gemini-weekly` and fresh `gemini-5h` |
| Grok, tied with Muse | `grok/grok-4.7@xhigh` | `included_weekly` |
| Muse, tied with Grok | `muse/muse-spark-1.3@xhigh` | Muse weekly, plus a fresh session window that outlasts the dwell |

`@xsmall` does not use this table unless `promote_xsmall` is on.

Applied to the 16:07 snapshot, with Claude shedding and Codex absorbing, the four steered aliases become:

```text
codex/gpt-6.3-astra@xhigh || agy/gemini-4-hydrogen-xhigh
```

`@xsmall` stays the shipped Haiku / Luna / Hydrogen-medium / Spark pool. Gemini is only the outage tail, so the Gemini week stays near 96%. That matches the waterfall. A later week in which Claude's 24-hour ratio stays under 0.85 for a full dwell publishes:

```text
claude/opus@xhigh || codex/gpt-6.3-astra@xhigh
```

That is the "infinite tokens, use Opus" setting, reached by measurement instead of by a hand pin.

### What still outranks Pace

```mermaid
---
title: "Which rule picks a size alias target?"
accTitle: "Size alias resolution with Pace"
accDescr: "Five questions choose an explicit model, a launch pin, a manual override, the Pace chain, or the baseline alias."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 12
    wrappingWidth: 220
---
flowchart TD
  Q1{{"`**Explicit model?**`"}}
  Q2{{"`**Launch pin?**`"}}
  Q3{{"`**Manual override?**`"}}
  Q4{{"`**Pace fresh?**`"}}
  EXPLICIT["`**Typed model**<br/>That model is used`"]
  LAUNCH["`**Launch keyword**<br/>This lineage only`"]
  PIN["`**Temporary override**<br/>Pace stays paused`"]
  PACE["`**Pace chain**<br/>Preference and outlook`"]
  BASE["`**Baseline alias**<br/>Configured or shipped`"]
  Q1 -->|Yes| EXPLICIT
  Q1 -->|No| Q2
  Q2 -->|Yes| LAUNCH
  Q2 -->|No| Q3
  Q3 -->|Yes| PIN
  Q3 -->|No| Q4
  Q4 -->|Yes| PACE
  Q4 -->|No| BASE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  class Q1,Q2,Q3,Q4 decision
  class EXPLICIT,LAUNCH,PIN,BASE outcome
  class PACE focus
```

An explicit `%model:claude/opus`, a `#m_opus` macro, a launch-scoped `%model(... large=...)` keyword, and a Launch Control temporary override all beat Pace. The override pauses Pace for that alias until it expires or is cleared. Hard and soft disables remove a provider from the chain before the head is chosen. A soft-disabled Claude cannot become the head just because the week looks comfortable. That composition matters on this machine today: the soft disable runs until 19 January, so enabling Pace without clearing it will keep Claude out of the chain even after Saturday's reset.

## Where a person should see it

Use the chart's words. `lasts to reset`, `empty in 4d`, `idle 28h`, and `used up` are already the vocabulary. Pace should not invent a second one.

**Right places**

- **`sase stats usage`**, the screen in the screenshot. Under the outlook sentence, one line: `Pace: @small @medium @large @xlarge → Codex Astra · Claude weekly empty in 4d · hold 2h`. The drilldown is where the decision is audited.
- **Launch Control**, on the four steered rows. The badge is the chain head, in that provider's color. The state chip says `pace`, distinct from `implicit`, `configured`, and `override`. The second line is the outlook sentence, and a quieter line keeps the baseline (`shipped pool` or the configured expression). `e` still edits the baseline. `o` still pins a temporary override, and the description says that the pin pauses Pace. A new explanation belongs here, not a new panel.
- **The header**, one quiet `pace` token beside the usage dock, only while some steered alias differs from its baseline. Amber when any included provider is shedding, blue when the preferred provider is absorbing. The tooltip lists the chain. The token must not move the centered title or the existing usage segments.
- **`%model` completion**, on the alias row only: `@large → CODEX(astra) · pace`. This is the moment of choice. The menu stays read-only.
- **One notification when a chain's head provider changes.** "Pace moved @medium from Claude Opus to Codex Astra. Claude weekly is empty in 4d. Codex lasts to reset." The action is Pin, which writes an ordinary temporary override. No notification on a routine refresh, and no notification for a tail change.
- **`sase pace` and `sase pace explain`.** The first prints the table. The second prints the window, the ratio, the mode, and the rule that fired. `sase doctor` warns when Pace is on and usage collection is off, when a steered provider's collector is failing and its window is stale, and when a soft disable is hiding the preferred provider.

**Wrong places**

- The chezmoi file, on a timer.
- Agent prompts, the composer placeholder, and the agents list. The model chip already says `CODEX(astra) ← @large`. That chip is the record of what launched. A second "paced" stamp on every row is noise.
- A startup wizard, a toast every minute, or a reuse of the priority star and the soft-disable amber. Those marks already mean something else.
- Historical chips. Completed agents keep the alias they launched with.

The sentence on the Launch Control strip, for today, should be able to stand next to the drilldown without translation: "At 19%/day, Claude weekly is empty before Sat 19:00. Sustainable is about 13%/day. @small, @medium, @large, and @xlarge are on Codex Astra until Claude's 24-hour rate falls under the band."

## Config

```yaml
llm_provider:
  pace:
    enabled: true
    providers:
      - claude
      - codex
      - agy
      - [grok, muse]
    # Built-in sizes Pace may retarget. @xsmall is omitted on purpose.
    aliases: [small, medium, large, xlarge]
    reserve_percent: 8
    shed_budget_ratio: 1.15
    absorb_budget_ratio: 0.85
    dwell: 2h
    promote_xsmall: false
    # Uncomment only as an explicit entitlement choice. Neon spends the
    # same Gemini weekly window as Hydrogen and carries a paid-access advisory.
    # models:
    #   agy: agy/gemini-4-neon-xhigh
```

Bryan's chezmoi change is this block with `enabled: true` and the preference list above. The implementation does not clear his soft disable or his four overrides. The first time Launch Control opens with Pace enabled, it should say, in one place, that Claude is soft-disabled until 19 January and that `@small`, `@medium`, `@large`, and `@xxlarge` are pinned, so the chart's Pace line will not match live routing until those are cleared. Clearing them is his verification step, not a migration script.

## Where the code lives

The pure function `(preference, pace config, usage snapshot, disable snapshot, now) → chain + explanation` belongs in sase-core, beside the outlook it already computes. Python's usage charts only render that outlook. A second implementation in the TUI would drift. The sase repo keeps the config schema, the `sase pace` command, Launch Control, the header token, the notification, and the doctor check, and it calls the Rust binding. Landing the binding means moving `sase-core-revision.txt` past the sase-core commit that adds the function.

State is a versioned `~/.sase/llm_pace.json`: per alias, the published chain, the reason, and the time of the last commit. Writes are atomic and fail open to the baseline. Pace never edits `sase.yml`.

**Two machines, one subscription.** Usage state is machine-local today, and Pace should be too for v1. Athena and another machine that share a Claude account can both read "absorb" and both send Opus. The dwell and the fail-open path limit the damage. They do not remove it. A shared Pace record is a follow-up, not a reason to block the athena-shaped v1. The doctor text should say the controller is this machine's view.

## Rejected shapes

| Shape | Why it loses |
| --- | --- |
| Rewrite `model_aliases.builtin` in chezmoi | Fights `chezmoi apply`, dirties git, and is not machine-local. |
| Automate only the soft disable | Leaves `@xlarge` on Opus, round-robins the remaining pool, and still needs a guessed expiry. |
| Automate only provider priority | Reorders a `|` pool that already exists. It does not change `@small` from Luna to Astra, and it does not touch `||`. |
| Collapse every size into one alias | Breaks phase and tale size policy. The five names stay; their targets move. |
| Estimate tokens per size and solve an exact budget | The meters are percents, not tokens, and all-model windows hide per-model weights. The closed loop with a deadband is the honest controller. |
| A feature flag | The off branch is the permanent default for everyone who does not opt in. |

## Fixture the tests should pin

Use a frozen snapshot shaped like the 16:07 read, plus the shipped alias expressions.

- Claude `runs_out` at ratio 1.39, Codex `lasts` at ratio 0.38, Gemini `lasts` near idle, Grok idle, Muse `lasts` with a near reset: `@small` through `@xlarge` publish the Codex head and the Hydrogen tail. `@xsmall` is unchanged. Grok and Muse are absent.
- Every preferred window `lasts` under 0.85, Claude first: those four aliases publish `claude/opus@xhigh || codex/gpt-6.3-astra@xhigh`.
- Claude and Codex both shed, Gemini absorbs: the head is `agy/gemini-4-hydrogen-xhigh`, not Neon and not a 3p model.
- Grok and Muse are the first absorbing rung: one equal pool of `grok-4.7@xhigh` and `muse-spark-1.3@xhigh`.
- A stale or failing window on the current head: that alias reverts to baseline.
- A temporary override on `@medium`: the override wins, and explain says Pace is paused.
- A soft-disabled Claude with a comfortable ratio: Claude is still absent, and explain names the disable.
- One sample inside the deadband, or a shed that is younger than the dwell: the published chain does not change. A remaining percent at the reserve publishes immediately.
- Fable's own window at 100% while the Claude product window is `runs_out`: Fable is not a head.

## How Bryan checks it

Enable the block above. Clear the Claude soft disable and the `@small`, `@medium`, and `@large` pins when he is ready to trust the loop. On a day whose chart looks like 27 December, `sase pace` shows those three aliases plus `@xlarge` on Codex Astra, `@xsmall` unchanged, and a Launch Control line that quotes the Claude outlook. On a later week whose Claude row says `lasts to reset` and whose 24-hour rate has stayed under the absorb band for the dwell, the same four aliases return to Opus without anyone editing an expiry. Explicit `#m_opus`, `#m_fable`, and `#m_agy_pro` keep doing what they say.

## Sources

- Bob task `sase.md#^auto-usage-mgmt` and screenshot `bob/img/20261227_152926.png`.
- Live athena state at 2026-12-27 16:07 EST: `sase usage list --json`, `sase stats usage -j -r 7d`, `~/.sase/llm_override.json`, `~/.sase/llm_provider_disables.json`, and the macro model catalog's alias rows.
- Chezmoi `home/dot_config/sase/sase.yml` `llm_provider` section.
- `docs/reference/providers/usage.md` (outlook, independent windows, usage-limit disable), `docs/reference/providers/models.md` (size aliases, effort ladder, advisories), `docs/reference/providers/routing.md` (soft disable does not divert `||`; priority only reorders `|`), `docs/reference/tui/launch-control.md`.
- `decisions:size-alias-effort-ladder`. Glossary term Usage Window. `sase/memory/sase_flags.md` for the flag-versus-config boundary. `src/sase/llm_provider/models.yml` for the model ids named above.
