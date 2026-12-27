# Usage pacing: let each provider's weekly allowance choose the model behind `@medium`

> **Question.** How should SASE manage the size aliases automatically from each provider's weekly usage, and is that a good idea? (Bead `sase-262`, researcher `cld`, 2026-12-27.)

## Bottom line

**Yes, build it, but not as a tool that rewrites your aliases.** Make it a rule that SASE applies at the moment an agent launches. I call it **usage pacing**:

> Use the first provider in your preference order that has allowance to spare. The smaller the task, the more it must have to spare.

When a provider has room, smaller tasks borrow its `@large` model. When it runs ahead of a steady pace, it is kept for bigger work.

![Mockup of Launch Control with a usage pacing section above the size aliases](usage_paced_size_aliases__cld_launch_control.png)

*Mockup using this machine's real readings from 2026-12-27, about 16:10 EST. The white tick is where steady use would be now.*

I replayed eight days of your real launches through several policies. Compared with today's rotation, pacing raised the share of work on a top model from **36% to 86%**, with Claude locked out for about 0.1 hours a week. Always choosing Claude first locked it out for 66 hours a week.

I changed several requirements. The three that matter most:

1. **Decide from distance to a steady pace, not from projected exhaustion.** Show the projection, but don't route on it.
2. **Protect big tasks.** You didn't ask for this, and it was the biggest quality gain in the replay.
3. **Accept idle Grok and Muse.** At your current demand, "smartest model" and "use up every quota" conflict. I chose smartest.

## What you do by hand today

Your live state shows the policy you are running yourself:

| Alias | Your override | What pacing would pick now |
| --- | --- | --- |
| `@small` | Codex `gpt-6.3-astra@xhigh`, until Sat 17:25 | Antigravity `gemini-4-neon-xhigh` |
| `@medium` | Codex `gpt-6.3-astra@xhigh`, until Sat 17:25 | The same |
| `@large` | Codex `gpt-6.3-astra@xhigh`, until Jan 19 | Claude `opus@high` |
| `@xlarge` | None | Claude `opus@xhigh`, as configured |

You also have Claude soft-disabled until Jan 19. The two Saturday overrides end about seven minutes before Codex's weekly reset, so you are already timing them to the allowance.

Pacing agrees with you on `@medium`. It differs on `@small` because Gemini has 96% left with under four days to go. It differs on `@large` because Claude is only 5 points over pace.

## Is it a good idea?

**Yes, for three reasons.**

- **The aliases control almost all the spend.** Among runs that recorded tokens, about 94% of Claude's cost came from sessions that began with an alias. `@medium` alone was 64%.
- **The data is good enough.** In nine days of history, no weekly reading was ever more than 33 minutes old, and the main ones were over 15 minutes old at most 0.2% of the time.
- **The manual version goes stale.** Your 30-day `@large` override outlived two Codex resets.

**The case against it, and my answers.**

- **Earlier research rejected this.** The [September alias budget report](../202609/model_alias_budget_policy/model_alias_budget_policy.md) turned down automatic soft-disables because percentages aren't amounts of work and bursts distort pace. Both are still true. Since then SASE gained usage history and tested reset detection, and the rule below uses no burn rate at all.
- **Results become less repeatable.** `@medium` can mean Opus at 10:00 and Astra at 11:00. Every agent must therefore record why it got its model. Comparisons between models should name the model directly.
- **It can't create capacity.** At twice your current demand, every policy I tried still locked Claude out for about 9 hours a week or more. The answer then is fewer agents or a bigger plan.

## The rule

**Spare** is how far a provider is from steady use, in points of its weekly allowance:

```text
pace line = 5 + 95 × (time until reset ÷ window length)
spare     = % left − pace line
```

The 5 is a reserve that pacing leaves unspent. Spare decides which sizes may use that provider's `@large` model:

| Spare | The provider takes |
| --- | --- |
| +20 or more | Every size |
| +10 to +20 | Small and up |
| 0 to +10 | Medium and up |
| −10 to 0 | Large and up |
| Below −10 | Extra-large only |
| 5% or less left | Nothing, unless nobody else can |

For each launch, SASE takes the first match:

1. **`@xlarge` keeps your written order**, skipping providers that are down to the reserve.
2. **Other sizes** go to the most preferred provider whose spare qualifies, on its `@large` model.
3. **If none qualifies,** use the size's own configured models: the most preferred provider no more than 10 points over pace. Equal preferences go to whoever has the most spare.
4. **If all are further over,** use the configured model whose provider has the most spare.
5. **If nothing is usable,** do what SASE does today.

A task never gets a model below the ones you configured for its size.

**Why this shape.** Comparing spend with a target curve is how [ad budgets are commonly paced](https://arxiv.org/pdf/2503.06942). Holding capacity back for more valuable work is how [airlines protect seats](https://en.wikipedia.org/wiki/Littlewood%27s_rule). The closest gateway feature I found, [LiteLLM's budget routing](https://docs.litellm.ai/docs/proxy/provider_budget_routing), moves traffic only after a budget is spent. I read these through search summaries, not in full.

## Evidence

Each policy replayed your real session starts, resampled into 4 scored weeks with 8 random seeds.

| Policy | Work on a top model | Large and extra-large work on Claude | Claude locked out | Route changes |
| --- | ---: | ---: | ---: | ---: |
| Today's rotation | 36% | 83% | 0 h/week | 74/day |
| Always most preferred | 96% | 61% | 66 h/week | 1.6/day |
| Projected exhaustion, as in the brief | 92% | 60% | 1.5 h/week | 10/day |
| Projected exhaustion + size protection | 87% | 86% | 0.2 h/week | 6.7/day |
| Pace line without size protection | 82% | 56% | 0.1 h/week | 10/day |
| Pace line, never borrowing `@large` | 36% | 87% | 0.1 h/week | 2.4/day |
| **Pacing (recommended)** | **86%** | **93%** | **0.1 h/week** | **4.6/day** |

- **Size protection matters most.** It moved big work on Claude from 56% to 93%.
- **Borrowing `@large` delivers your "smartest model" goal.** Without it, the top-model share stays at 36%.
- **The pace line is a modest win over projection.** With size protection, the two are close. I prefer the pace line because it needs no burn history, works right after a reset, and doesn't react to its own routing. When routing moves work off Claude, Claude's burn rate falls, which makes it look safe again.
- **Borrowing costs headroom when demand is high.** At twice the demand, Claude was locked out 22 h/week with borrowing and 9 h/week without.

**Early resets favour steady spending.** Five of the ten weekly periods that finished in your history ended 23 hours to 6 days early. Some may be plan changes. Allowance saved for later can simply vanish, so the reserve should stay small.

**How far to trust this.** Treat the ranking as solid and the exact numbers as rough.

- It covers eight full days from one machine.
- Costs per turn are calibrated from observed burn. Sonnet's and Luna's costs, and the split between Gemini models, are my assumptions.
- Codex runs save no token counts, so its cost comes only from its percentage.
- With every cost doubled, pacing still kept the most big work on Claude (66%). Only never borrowing `@large` locked Claude out less.

The scripts are in [`usage_paced_size_aliases__cld_data/`](usage_paced_size_aliases__cld_data/).

## Requirements I changed

| You asked for | I recommend | Why |
| --- | --- | --- |
| Control the alias *configuration* | Leave config and overrides alone; choose at launch | Nothing goes stale, and there is no cleanup after a crash. SASE already prefers this for holds (`decisions:hold-pull-fail-open`) |
| Decide by projected exhaustion | Decide by the pace line; show the projection | Steadier, and needs no burn history |
| Require a provider preference | Make it optional; default to the order in `@xlarge`, then `@large` | Works with one line of config |
| Use quotas consistently | Never run out first, smartest model second, full use third | Grok and Muse have no `@large` model, so they stay mostly idle |
| Make it very obvious | Obvious where you choose or question a model, silent elsewhere | `@medium` would have changed about 4 times a day in your real history |
| *(not asked)* | Protect large work with size thresholds | The largest quality gain |
| *(not asked)* | Leave custom aliases such as `@xxlarge` alone at first | You asked about size aliases, and custom ones are deliberate picks |

## Configuration

```yaml
llm_provider:
  pacing:
    enabled: true                                # default: false
    prefer: [claude, codex, agy, [grok, muse]]   # inner list = equal priority
    reserve_percent: 5                           # default
```

Keep the size thresholds out of config until someone needs to change them.

## Where people see it

![Mockup of four surfaces: header arrows, agent card reason, override row, and reserve notification](usage_paced_size_aliases__cld_surfaces.png)

*Mockup. The real header uses provider icons instead of names.*

**Show it here:**

- **Launch Control** is the home. The pacing section says what each provider takes, in words. Each size row says `paced`, and the strip below gives the reason.
- **The header** gains one arrow per provider: ▲ has spare, ▼ is over pace.
- **The agent card** answers "why did this agent get this model?" using the reason saved at launch.
- **`%model` completion and launch previews** show what `@medium` means right now.
- **`sase usage pace`** prints the same table, with JSON output. `sase doctor` reports pacing that is on but can't act.

**Keep it out of here:**

- No toast or inbox message when a route changes.
- No extra mark on agent rows. The model badge already shows the result.
- Nothing in the `overrides:` pills. Those mean "a person changed this".

**One routine notification:** a provider reaches its reserve, at most once per weekly window. That is when your hardest work changes provider.

## Keeping it reliable

| Situation | Behaviour |
| --- | --- |
| Manual override on a size | The override wins; the row says `pacing waits` |
| `%model:opus` or another direct choice | Unchanged |
| Provider soft-disabled by hand | Used only if nobody else can |
| Provider hard-disabled or at its limit | Skipped, as today |
| Reading is old | Judge it as of when it was taken; stop borrowing after 1 hour |
| Reset passed, no new reading yet | No borrowing until one arrives |
| No weekly allowance, such as an API key | Never borrows, so pacing can't raise a metered bill |
| Fable or another model has its own limit | Use the tighter of the two limits for that model |
| 5-hour windows | Block only near the limit; a pace line is meaningless for bursts |
| Any pacing error | Today's rotation; a launch never fails because of pacing |

Follow-up turns keep their session's model, as today. That is safe: about 92% of `@medium`'s Claude cost falls in the turn that picked the model. Several machines on one account also need no coordination, because they all read the same account-wide percentage.

## Building it

1. **Core rule.** Add a pure function to `sase-core`: usage, preferences, alias candidates, and disables in; the pick and its reason out. Reuse the existing weekly-window detection, because Claude and Muse don't report a window length. Ship `sase usage pace` with it, so you can check the picks before anything routes.
2. **Routing.** Apply it in `model_alias_resolution_resolve.py`, after overrides and before the pool. Save the reason in `agent_meta.json`.
   - **Watch this:** `launch_selection_from_reservation()` rejects any model outside the alias's own pool, so it would discard a borrowed one. It must accept the saved pacing pick, or an agent could show one model and run another.
3. **Surfaces.** Launch Control, header arrows, agent card, completion, notification, and docs.
4. **Your cutover.** Enable it in chezmoi, then clear the three size overrides and Claude's soft disable. **Until you clear them, pacing changes almost nothing.** Launch Control should offer this as one action: `3 sizes are held by overrides. Hand them to pacing?`

Record a new decision too. `decisions:size-alias-effort-ladder` keeps adjacent sizes distinct, and borrowing deliberately blurs them when there is allowance to spare.

**Alternatives I rejected**

| Option | Why not |
| --- | --- |
| Write temporary overrides automatically | Mixes machine choices with yours and can go stale |
| Toggle soft disables automatically | Never upgrades a model, and `\|\|` chains ignore it |
| Set provider priority automatically | Only one provider at a time, with no difference by size |
| Fixed pool weights | Can't react to a reset or a busy day |

## Recommended solution

**Build usage pacing as described: off by default, on in your config, with the three settings above.** Start with the core rule and `sase usage pace`, compare its picks with your own for a day or two, then turn on routing.

After two weeks, call it a success if:

- you made no manual size overrides;
- alias launches never pushed a provider to its limit;
- at least 80% of alias launches ran on a top model;
- at least 85% of large and extra-large work ran on Claude.

**One decision for you:** is it fine for Grok and Muse to sit mostly idle? I assumed yes, because you put the smartest model first. If not, add a Grok or Muse model to `@large`, and pacing will start using it without any other change.
