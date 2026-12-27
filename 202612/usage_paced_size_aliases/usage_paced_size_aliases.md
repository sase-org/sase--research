# Usage pacing: let each provider's weekly allowance pick the model behind a size alias

> **Research query:** What is the best way to implement automatic usage-based model alias management, with a design that is intuitive, reliable and, last but not least, beautiful? Is this plan a good idea, or would a different approach be better? Make any adjustments to the requirements that are justified, call them out clearly, and end with a recommended solution.

![Usage pacing infographic. Choose the model when the agent starts, using the first preferred provider with enough weekly allowance to spare; manual choices win, and pacing aims for a 5% reserve. In one snapshot, @large goes to Claude at 5 points over pace, @medium to Codex with 7 points to spare, and @small to Antigravity with 41. Over eight days of launches, large and extra-large work on Claude goes from 60% measured to 95% simulated, and alias work on a top model from 77% to 83%.](usage_paced_size_aliases_infographic.png)

## Bottom line

**[Build it](#recommended-solution).** All four researchers ([cdx, cld, grk and gem](#sources-and-scripts)) said yes, and so do I. Two [changes to the plan](#changes-to-your-requirements) matter most:

1. **Don't rewrite the aliases.** Leave the config and your overrides alone. SASE should work out the model when it needs one, so there is nothing to go stale or clean up.
2. **Pick the model [when the agent starts](#figure-queue-timing), not when it is queued.** None of the four reports caught this. SASE picks at queue time today, and your alias launches then wait a median of 24 minutes. 28% wait more than two hours.

The feature is called **usage pacing**, and [the rule](#the-rule) fits in two sentences:

> Use the most preferred provider that has allowance to spare. The smaller the task, the more it must have to spare.

![Launch Control mockup with a usage pacing section above the size aliases](usage_paced_size_aliases__final_launch_control.png)

*Mockup built from this machine's readings at about 16:25 EST on December 27. The white tick marks an even pace to the reset.*

**What to expect.** I replayed [eight days of your real launches](#how-far-to-trust-the-numbers) through [every proposed rule](#the-rules-compared):

| | Alias work on a top model | Large and extra-large work on Claude |
| --- | ---: | ---: |
| You, steering by hand (measured) | 77% | 60% |
| Usage pacing (simulated) | 83% | 95% |

So the gain is mostly that Opus is still there for the hard work, and that you stop steering by hand. Total top-model use rises only a little, because your overrides already do a decent job. Here "top model" means Opus, Astra, Gemini Neon or Carbon; the measured row also counts Fable.

## Why this is a good idea

**Is this a good idea? Yes.**

- You are already running this policy by hand: three size overrides plus a soft disable on Claude. Two of the overrides are timed to end minutes before Codex resets.
- The usage readings it needs are already collected and fresh.
- Size aliases are the right lever. cld found that about 94% of Claude's recorded cost came from sessions that began with an alias.

[Earlier research](../../202609/model_alias_budget_policy/model_alias_budget_policy.md) in September chose to retune the aliases by hand and warned that they are not a complete budget controller. Since then SASE has gained usage history and reset detection, and this rule needs only the current reading.

### What it cannot do

- **Create capacity.** At twice your current demand, every rule I tested ran Claude dry for 24 hours a week or more. The fix then is fewer agents or a bigger plan.
- **Keep results repeatable.** `@medium` may be Opus at 10:00 and Astra at 11:00. Every agent has to record why it got its model.
- **Know the cost of a launch in advance.** Providers report percentages, not cost per task. Pacing corrects after the fact.

## The rule

**Room** is how far a provider sits from an even pace, in points of its weekly allowance:

```text
room = % left − (5 + 95 × time until reset ÷ window length)
```

The 5 is a reserve that pacing tries not to spend. cdx and cld arrived at this same formula independently.

| Task size | Room a provider needs before its `@large` model is used |
| --- | --- |
| `@xlarge` | Any, until it is down to the 5% reserve |
| `@large` | −10 or better |
| `@medium` | 0 or better |
| `@small` | +10 or better |
| `@xsmall` | Never; it stays on its own fast models |

```mermaid
---
title: "How does a size alias get its model?"
accTitle: "Model choice for a paced size alias"
accDescr: "Four checks at agent start choose an existing pin, the preferred top model, the size's own model, or today's routing."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 14
    wrappingWidth: 240
---
flowchart TD
  Q1{{"`**Did a person pin it?**`"}}
  Q2{{"`**Fresh weekly readings?**`"}}
  Q3{{"`**Enough room for this size?**`"}}
  Q4{{"`**Any own model usable?**`"}}
  PIN["`**The pinned model**<br/>Override or explicit model`"]
  TOP["`**Provider's @large model**<br/>First in preference order`"]
  OWN["`**The size's own model**<br/>First provider with room`"]
  TODAY["`**Today's routing**<br/>A launch never fails here`"]
  Q1 -->|Yes| PIN
  Q1 -->|No| Q2
  Q2 -->|No| TODAY
  Q2 -->|Yes| Q3
  Q3 -->|Yes| TOP
  Q3 -->|No provider| Q4
  Q4 -->|Yes| OWN
  Q4 -->|No| TODAY
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  class Q1,Q2,Q3,Q4 decision
  class PIN,OWN,TODAY outcome
  class TOP focus
```

*A person's choice always wins. Otherwise the most preferred provider with enough room serves the task, and missing data falls back to today's behaviour.*

### How each size picks

In detail:

1. **`@xlarge`** keeps its written order and skips a provider that is down to the reserve. It uses its own entries (`opus@xhigh`, then Astra, then Carbon).
2. **`@large`, `@medium` and `@small`** go to the first provider in your preference order that has a model in `@large`, is above the reserve, and has the room in [the table](#the-rule). They use that exact entry, effort included.
3. **Otherwise use the size's own models.** Take the most preferred provider with room of 0 or better. If there is none, take the one with the most room. Providers at the reserve come last. `@xsmall` starts here, and so does any size that no provider has room for.
4. **Equal preferences**, such as Grok and Muse, go to whichever has more room.

[The fallback-ranking diagram](#figure-fallback-ranking) shows the proposed order of checks in step 3: preference decides while any provider has room of 0 or better, and the most room decides otherwise.

<div id="figure-fallback-ranking">

```mermaid
---
title: "How would pacing rank a size’s own models?"
accTitle: "When does room outweigh preference?"
accDescr: "With no usable readings, routing stays as it is today. Otherwise stale readings rank behind known room. Among providers at or above zero room, preference wins. If all are over pace, the most room wins."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 20
    wrappingWidth: 240
---
flowchart TD
  DATA{{"`**Usable weekly readings?**`"}}
  OLD["`**Today’s routing**<br/>No pacing`"]
  RANK["`**Rank providers**<br/>Fresh readings first<br/>Providers at reserve last`"]
  ROOM{{"`**Any room ≥ 0?**`"}}
  PREF["`**Preference wins**<br/>Consider only providers<br/>with room ≥ 0`"]
  MOST["`**Most room wins**<br/>Least over pace`"]
  DATA -.->|None| OLD
  DATA -.->|Yes| RANK
  RANK -.-> ROOM
  ROOM -.->|Yes| PREF
  ROOM -.->|No| MOST
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class DATA,ROOM decision
  class RANK focus
  class OLD,PREF,MOST outcome
  class DATA,ROOM,RANK,PREF,MOST proposed
```

_With usable readings, the proposed fallback would favor providers on or under pace, then the least over pace if none qualify._

</div>

### Example picks

**What it would pick from [the readings in the mockup above](#bottom-line), with your overrides cleared:**

| Alias | Pick | Why |
| --- | --- | --- |
| `@xlarge` | Claude `opus@xhigh` | First choice, above the reserve |
| `@large` | Claude `opus@high` | Claude is 5 over pace; `@large` allows 10 |
| `@medium` | Codex `gpt-6.3-astra@xhigh` | Claude is over pace; Codex has 7 to spare |
| `@small` | Antigravity `gemini-4-neon-xhigh` | Codex's 7 is under the 10 needed; Antigravity has 41 |
| `@xsmall` | Codex `gpt-6-luna@medium` | First provider with room, on its own fast model |

## Changes to your requirements

| You asked for | I recommend | Why |
| --- | --- | --- |
| Control the alias *configuration* | Leave it alone; decide per agent | No stale state, no fights with chezmoi or your overrides |
| Decide from *projected exhaustion* | Decide from [room](#the-rule); show the projection as context | A projection reacts to pacing's own choices: move work off Claude and its burn rate falls, so it looks safe again |
| *Require* a provider preference | Make it optional, defaulting to the order in `@xlarge` | `enabled: true` then works alone. Yours will be set explicitly |
| Smartest model for *every* task | Every size except `@xsmall` | Those tasks are sized for speed. You launched one in nine days, so little is lost |
| Use up every quota steadily | Protect the preferred provider first; let the others expire unused | "Smartest model" and "use every quota" conflict. I chose smartest |
| *(not asked)* | Protect large work with the size table | In cld's replay this moved large work on Claude from 56% to 93% |
| *(not asked)* | [Decide at agent start](#figure-queue-timing) | Queue waits make earlier picks stale |

## Where the reports disagreed

### The rules compared

I ran all four rules in one simulator, on the same launches, with real queue waits and delayed, whole-percent readings.

| Rule | Top-model work | Large+ work on Claude | Claude empty (h/week) | Same, at 1.5× demand | Route changes/day |
| --- | ---: | ---: | ---: | ---: | ---: |
| Today's rotation, no overrides | 34% | 81% | 0.0 | 15.5 | 72 |
| Preferred provider until empty | 94% | 63% | 65.8 | 94.3 | 5 |
| grk: burn rate, 2-hour hold | 84% | 56% | 0.1 | 11.0 | 13 |
| gem: five pressure bands | 78% | 84% | 0.0 | 4.2 | 18 |
| cdx: pace, never step up | 34% | 91% | 0.1 | 0.8 | 3 |
| cld: pace, step up by size | 80% | 91% | 0.5 | 7.1 | 8 |
| **Recommended** | **83%** | **95%** | **0.3** | **5.6** | **9** |
| Recommended, but decided when queued | 84% | 94% | 0.9 | 9.8 | 5 |

*Averages of 48 runs. grk and gem also send 14% and 17% of work to Grok 4.7 or Muse Wonder, which are not in your `@large` and are not counted as top models here.*

The settings are forgiving. Reserves of 2–10% and size steps of 5–15 points gave similar results.

### Decisions on each question

| Question | Reports | Decision |
| --- | --- | --- |
| May a small task use a `@large` model? | cdx no; others yes | **Yes.** Without it, top-model work stays at 34% and your second goal fails |
| What signal? | cdx, cld: pace. grk: burn rate. gem: both, in bands | **Pace.** It is simpler, needs no history, and protected large work best |
| What if nobody has room? | cld: the preferred provider's smaller model | **A provider with room first.** cld's version spent Claude on Sonnet while Grok and Muse sat idle. This fix is why the recommended row beats cld's |
| Hold times or return gaps to stop flicker? | cdx, grk, gem yes; cld no | **No.** A 3-point gap halves route changes but gains nothing else, and today's rotation already changes 72 times a day |
| Store the current route in a file? | grk, gem yes; cdx, cld no | **No.** Calculate it from the latest readings |
| `@xsmall`? | cld: step up at +20. gem, grk: keep fast | **Keep it fast** |
| Neon or Hydrogen for Antigravity? | grk: Hydrogen, because Neon needs a paid plan | **Neon.** It is already your `@large` entry and you run it daily |
| Notify on every change? | grk yes; others no | **No.** [See below](#keep-it-out) |

## How far to trust the numbers

Treat the ranking as solid and the exact figures as rough.

- The replay covers eight days, including a holiday, on one machine.
- Costs per turn for Opus, Astra, Neon, and the everyday Grok and Muse models come from observed burn. Sonnet's is a guess, because you ran it three times. When I varied every cost at random, the recommended rule still kept more large work on Claude (94%) than any of the four original rules.
- The hand-steered row [in the first table](#bottom-line) is measured and the rest are simulated, so compare them loosely.
- I reproduced cld's published results exactly, then rebuilt the test with queue waits, delayed readings and explicit-model launches.

### Prior art

[LiteLLM's budget routing](https://docs.litellm.ai/docs/proxy/provider_budget_routing) skips a provider only after its budget is spent. The size table is a simple form of [Littlewood's rule](https://en.wikipedia.org/wiki/Littlewood%27s_rule), which airlines use to hold seats for higher fares.

### Sources and scripts

This is consolidated research for bead `sase-262`, 2026-12-27. It merges four independent reports ([cdx](usage_paced_size_aliases__cdx.md), [cld](usage_paced_size_aliases__cld.md), [grk](usage_paced_size_aliases__grk.md), [gem](usage_paced_size_aliases__gem.md)) with the lead's own checks and a head-to-head test of their rules.

The scripts and full results are in [`usage_paced_size_aliases__final_data/`](usage_paced_size_aliases__final_data/).

## Configuration

```yaml
llm_provider:
  pacing:
    enabled: true                               # default: false
    prefer: [claude, codex, agy, [grok, muse]]  # inner list = equal priority
    reserve_percent: 5                          # default
```

This is a normal config field, not a feature flag, because it is a permanent choice. Keep [the size table](#the-rule) out of config until someone needs to change it. An unknown or repeated provider name should give a clear error and leave today's routing on. [The provider-order diagram](#figure-provider-order) traces how pacing would read the preference list when it is omitted, invalid or tied, and where room would settle a tie.

<div id="figure-provider-order">

```mermaid
---
title: "How would pacing read provider preferences?"
accTitle: "Proposed provider order for preference-based picks"
accDescr: "If the preference list is omitted, use the extra-large alias order. Unknown or repeated names give an error and keep today’s routing. In a valid list, more room breaks ties such as Grok and Muse."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 12
    wrappingWidth: 240
---
flowchart TD
  SET{{"`**Preference list supplied?**`"}}
  DEFAULT["`**Default order**<br/>Use @xlarge order`"]
  ERROR{{"`**Unknown or repeated name?**`"}}
  KEEP["`**Configuration error**<br/>Report it and keep<br/>today’s routing`"]
  TIE{{"`**Equal priority?**`"}}
  NORMAL["`**List order**<br/>Follow user priorities`"]
  MORE["`**Break the tie**<br/>Prefer more room`"]
  SET -.->|No| DEFAULT
  SET -.->|Yes| ERROR
  ERROR -.->|No| TIE
  ERROR -.->|Yes| KEEP
  TIE -.->|No| NORMAL
  TIE -.->|"Yes, as with<br/>Grok and Muse"| MORE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class SET,ERROR,TIE decision
  class KEEP risk
  class DEFAULT,NORMAL,MORE outcome
  class SET,ERROR,TIE,KEEP,DEFAULT,NORMAL,MORE proposed
```

_Omitting preferences would use the extra-large alias order, while unknown or repeated provider names would leave current routing in place._

</div>

## Where people see it

The test for each surface: does someone choose a model here, or ask why one was chosen?

![Mockups of the status row, completion menu, agent card, override row and first-run message](usage_paced_size_aliases__final_surfaces.png)

### Show it

- **Launch Control** is the home. The pacing section says what each provider takes, in words. Each size row says `paced`, and the strip below explains the selected row.
- **The status row by the prompt** already switches its label between `model:` and `override`. Add `paced:`.
- **`%model` completion** shows what each alias means right now.
- **The agent's Context card** answers "why this model?" from a reason saved at start. While the agent is queued, it says `likely, decided at start`.
- **`sase usage pace`** prints the same table, with `-j` for JSON. It works even when pacing is off, so it doubles as a preview.
- **`sase doctor`** reports pacing that is on but blocked or missing data.

### Keep it out

- **No toast when a route changes.** That would be about nine a day.
- **No mark on agent rows.** The model badge already shows the result.
- **Nothing in the `overrides:` pills.** Those mean a person changed something.
- **No new text in the usage header.** Space is tight there. Use the tooltip.

### One notification

Send it when a provider reaches its reserve, at most once per weekly window. That is when your hardest work changes provider.

### Watch the wording

`sase stats usage` already draws a line called "safe pace", which runs from *now* to empty at the reset. Pacing's line runs from the *start* of the window. Say "over pace" and "to spare", and never call it "safe pace".

## Reliability

| Situation | Behaviour |
| --- | --- |
| Override, `%model:opus`, or a size pointed at one model | Wins; pacing waits |
| Custom alias such as `@xxlarge` | Left alone unless it points at a size |
| Provider soft-disabled by hand | Never stepped up to. Otherwise as today: spared in pools, still used by `@xlarge` |
| Provider hard-disabled, missing, or at its limit | Skipped, as today |
| Reading older than an hour, or reset passed with no new reading | No stepping up on that provider; it ranks behind providers with known room |
| No usable readings at all, or any pacing error | Today's routing |
| No weekly window, such as an API key | Never steps up, so pacing can't raise a metered bill |
| A 5-hour window is down to 5% | Skip that provider until it recovers |
| A limit on one model, such as Fable | Applies to that model only |
| Follow-up turns in a session | Keep the session's model, as today |
| Several machines on one account | No coordination; they all read the same account percentage |
| Many agents starting at once | They may all see the same reading. The reserve absorbs normal bursts |

Counting running agents' expected use cut Claude's empty time slightly (5.6 to 4.4 hours a week at 1.5× demand). It needs cost estimates, so leave it for later.

## Notes for the implementation plan

### Core rule in sase-core

**Phase 1.** Add a pure function in `sase-core`: readings, preferences, alias entries, disables and the time go in; the pick, the reason and the runners-up come out. Expose it beside the existing `provider_policy` bindings and move `sase-core-revision.txt` past that commit. Ship `sase usage pace` with it.

- It needs only the live usage snapshot. The full stats query took cdx 31 ms, so keep it out of this path.
- **Scope trap, confirmed:** `usage_window_applies()` returns *unknown* for Claude's all-models window, because that window lists no model IDs. Use the weekly and scope rules in `provider_usage/history/classify.rs`, which also fill in Claude's missing window length.

### Routing in sase

**Phase 2.** Apply [the rule](#the-rule) in `model_alias_resolution_resolve.py`, after overrides and before the pool. Use the same result in `model_alias_resolution_selector.py`, so displays and launches agree. This phase has the real risk:

- `resolve_launch_model_selection()` reserves a model before the dependency and runner-slot waits. For a paced alias, save that as a *provisional* pick and decide again in `resolve_prompt_step_launch_selection()`.
- `launch_selection_from_reservation()` rejects any model outside the alias's own pool, so it would throw away a stepped-up pick.
- With no `%model` and no reservation, the first step inherits the model in `agent_meta.json`. A default launch would then silently keep its stale pick. The provisional marker must prevent that without breaking `sase pipe`, which relies on inheriting.
- The runner's in-memory provider and its running marker are also set before the wait. Refresh both after the final pick. Slot admission itself doesn't depend on the provider.
- Pacing must not mark a skipped provider as unavailable. Escalation reads availability from the same code.

[The queue-timing diagram](#figure-queue-timing) sets today's order beside the proposed one, where the pick would stay provisional through both waits and be made again at agent start.

<div id="figure-queue-timing">

```mermaid
---
title: "When does a queued alias get its final model?"
accTitle: "Queue timing today and with proposed usage pacing"
accDescr: "Today the model is set before waiting. Under the proposal the queued model is provisional and the agent chooses again at start, then refreshes its runner and running marker."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 24
    wrappingWidth: 240
---
flowchart TD
  subgraph PACE["Proposed usage pacing"]
    direction TB
    PQ["`**In the queue**<br/>Show a provisional model`"]
    PW["`**Wait**<br/>Dependencies and a slot`"]
    PS["`**At start**<br/>Pick from live readings<br/>and refresh runner state`"]
    PQ -.-> PW
    PW -.-> PS
  end
  subgraph NOW["Today"]
    direction TB
    NQ["`**In the queue**<br/>Reserve the final model`"]
    NW["`**Wait**<br/>Dependencies and a slot`"]
    NS["`**At start**<br/>Keep the model<br/>chosen before the wait`"]
    NQ --> NW
    NW --> NS
  end
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class NQ,NW,NS,PW muted
  class PQ focus
  class PS outcome
  class PQ,PW,PS proposed
  style NOW fill:none,stroke:#6B7280
  style PACE fill:none,stroke:#3B78C2
```

_Usage pacing would keep the queued model provisional so the final choice could use the readings available at agent start._

</div>

### Surfaces

**Phase 3.** [Launch Control, status row, completion, Context card, notification, doctor](#where-people-see-it), docs, and visual snapshots.

### Cutover in chezmoi

**Phase 4.** Enable pacing, then clear the `@small`, `@medium` and `@large` overrides and Claude's soft disable. **Until those are cleared, pacing changes almost nothing.** Launch Control should offer it as one confirmed action. Leave `@xxlarge` alone.

### Decision to record

Also record a new decision. `decisions:size-alias-effort-ladder` keeps adjacent sizes distinct, and stepping up blurs them on purpose. The shipped aliases don't change.

### Tests that matter most

Pacing off gives identical launches; [the live table above](#example-picks) as a fixture; a queued agent whose best provider changes while it waits; a stepped-up pick that survives to the provider call; the displayed, launched and recorded model all match.

## Open questions with defaults

| Question | Default |
| --- | --- |
| Is it fine for Grok and Muse to serve only overflow? | **Yes.** To use them more, add one to `@large`; pacing picks it up with no other change |
| Overflow can reach Muse's contributor model, which trains on your data. OK? | **Yes, unchanged.** It is already in your pools. Its share of small and medium work would fall from about 20% to 11% |
| Should borrowed Opus run at `high` or `xhigh`? | **`high`**, matching `@large` |
| Does pacing manage a size whose pool you have edited? | **Yes**, using your entries. A single model is a pin |
| Should there be a preview mode? | **No.** `sase usage pace` covers it |

## Recommended solution

**Build usage pacing as described: off by default, on in your config, with [the three settings above](#configuration).** Start with [the core rule and `sase usage pace`](#core-rule-in-sase-core). Compare its picks with your own for a day or two, then turn on [routing](#routing-in-sase) and [hand over the overrides](#cutover-in-chezmoi).

After two weeks, call it a success if:

- you made no size overrides just to manage quota;
- alias launches never ran a provider to its limit;
- at least 80% of alias work ran on a top model;
- at least 85% of large and extra-large work ran on Claude.
