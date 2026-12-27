# Keep Opus available for the work that needs it

**Automatic usage-based size aliases · sase-262 · independent research by cdx · 27 December 2026**

**Build this.** At about 4:05 pm EST on December 27, Claude still showed **84% left**. At the recent rate it would run out about **1.7 days before reset**. With the proposed policy, a medium task could go to Codex while a new large task still gets Opus. That is the decision worth automating.

I would keep aliases as the user's list of acceptable models and make the choice at launch. Give the preferred provider first pick while it is on pace. As it gets ahead of budget, move the smaller jobs first. A temporary override should always have the same meaning it has today.

## What I would change in the brief

| Decision | Why it matters |
| --- | --- |
| Define “smartest” as the user's highest-ranked eligible choice **within the requested size**. | A provider ranking expresses a preference. It cannot establish that Haiku beats every other small model, or that Opus belongs in a five-minute lookup. Keep the size, effort and explicit model contracts. |
| Aim to have preferred capacity **available through reset**. Allow spare capacity to expire. | Using up every provider conflicts with preferring Claude whenever possible. A nearly full Muse allowance about to reset is no reason to displace a healthy Opus. Never manufacture work. |
| Pace against the weekly clock. Show the recent exhaustion forecast as supporting evidence. | A forecast extrapolates the load the controller is about to change. Switching everyone off a provider lowers its measured rate, which can trigger a premature switch back. I tested that failure mode below. |
| Add a near-empty check for any applicable fresh window, including sessions. | A five-hour constraint can prevent a launch even with a full week left. A Fable-only constraint should leave Opus alone. |
| Treat the reserve as a target and be explicit about its limits. | Reports are delayed, calls vary in size and other applications can share a plan. This is a preference for new launches. It cannot guarantee a balance, cap spending or take back in-flight work. |

The main value judgment is that a good placement on a large job is worth several missed first choices on small jobs. If Bryan values every invocation equally, the simpler “Claude until the last 5%” rule kept more jobs on Claude in my busy-week test. The stated preference for Opus and the existing size ladder make the former interpretation a better fit.

## What SASE can tell us today

I used the cached `sase usage list --plain --verbose` and offline `sase stats usage -r 7d` in Markdown and JSON on the host. The read-only Bob query did not expose the referenced image. The table uses **live cache observations** from roughly 16:05–16:06 EST. No refresh or model call was needed.

| Relevant allowance | Left | Reset in | Recent rate in points/day | Existing outlook |
| --- | ---: | ---: | ---: | --- |
| Claude · weekly all models | 84% | 6.12 d | 19 | Empty in 4.4 d |
| Codex · `codex:primary` | 95% | 6.06 d | 6 | Lasts to reset |
| Antigravity · Gemini weekly | 96% | 3.68 d | ~1 | Lasts to reset |
| Grok · included weekly | 97% | 3.91 d | ~1 | Idle about 21 h |
| Muse · weekly | 85% | 2.9 h | 2 | Lasts to reset |

**Three things a percent-only design would miss**

1. **Time changes the answer.** Claude can sustain about `84 / 6.12 = 13.7` points/day until empty or `(84 − 5) / 6.12 = 12.9` with five points held back. Its recent 19 exceeds both. Muse has a similar balance with hours left. Codex's weekly window here is `primary`. Hard-coding `secondary` would lose it.
2. **The data can disagree legitimately.** Claude's weekly observation was fresh from the stream while its probe was degraded and its separate Fable window stale. Grok had a numeric balance with vendor state `unknown`. The seven-day view included an early Claude reset, several successive Codex cycle boundaries and a Grok anomaly. The 30-day query only had about 9.2 days of local history. There is too little stable history to learn a reliable cost per task or weekday schedule.
3. **The human is already steering.** A read-only disable peek showed a manual **soft** disable for Claude. That already spares Claude in eligible pools. It leaves ordered fallback alone. The proposed examples assume the manual control is clear unless labeled. No controls were changed.

The constraints are real beyond this sample. [Anthropic describes shared usage and overlapping limits](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work), including plan-specific exceptions. [OpenAI lists the work and account factors affecting Codex usage](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan). [Claude usage credits](https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans) can allow paid continuation. Never enable credits, change credentials, infer free capacity from a successful call, or add a paid route on the user's behalf.

## The design boundary

I inspected SASE `9656c6a48e16`, sase-core `37a8d4d9db04` and chezmoi `e13a5c535018`. Paths below are relative to those repositories. SASE's CI pin was `11490581e779`. The provider usage and priority Rust sources inspected here had no diff from that pin.

The real defaults live in `src/sase/llm_provider/models.yml:364–391`. The examples in `src/sase/default_config.yml` illustrate syntax. Bryan's `home/dot_config/sase/sase.yml:39,153–154` sets Bob dispatch to `@xlarge` and global default effort to `xhigh`, with no size alias definitions there. SASE's ordinary default and regular epic lander use `@large`. The big epic lander uses `@xlarge`.

| Requested size | Claude | Codex | Gemini through `agy` | Grok and Muse | Selection today |
| --- | --- | --- | --- | --- | --- |
| `@xsmall` | Haiku 5.5 xhigh | Luna medium | Hydrogen medium | Muse medium only | Pool |
| `@small` | Sonnet high | Luna high | Hydrogen high | Both high | Pool |
| `@medium` | Sonnet xhigh | Luna xhigh | Hydrogen xhigh | Both xhigh | Pool |
| `@large` | Opus high | Astra xhigh | Neon xhigh | Neither | Pool |
| `@xlarge` | Opus xhigh | Astra xhigh | Carbon high | Neither | Ordered fallback |

For someone who wants Opus xhigh on unqualified work, `llm_provider.default_model: "@xlarge"` is a separate, reversible choice. I would leave the default size alone for the first rollout so we can attribute changes to pacing.

**The easy implementation misses the most important row.** Temporary priority only affects pools. A controller that periodically sets priority, changes weights or writes soft disables would leave Bob's default on Opus as it approaches exhaustion. Writing hard disables can interfere with direct launches and trigger recovery of running work. Rewriting YAML or temporary overrides would erase intent, interfere with expiry and produce competing writers across projects.

Keep `decisions:size-alias-effort-ladder`. Converting the last row into a pool changes which appearances count toward the ladder. Carbon has no xhigh slug. Antigravity encodes the effort in the model identifier. Preserve each existing target and the normal effort precedence, including rejection of incompatible explicit effort. Before proposing a diversion, use the existing capability metadata (`_registry_maps.py`, `_effort_args.py`) to exclude substitutes known to be incompatible with the requested effort. If none qualify, preserve the ordinary diagnostic path. Preserve `decisions:escalation-floors` and `decisions:below-floor-strands-escalate`. Never use a lower size to find spare capacity or remove a model from the floor candidate list on a forecast.

## How I would choose a model

### One preference list and one switch

Proposed addition to Bryan's existing chezmoi `llm_provider` block, **after** the feature is available. Keep `default_effort` and Bob dispatch intact.

```yaml
llm_provider:
  default_effort: xhigh
  size_routing:
    mode: auto
    preference:
      - [claude]
      - [codex]
      - [agy]
      - [grok, muse]
```

Ship `mode: "off"` and `preference: []`. `preview` computes the alternative but launches the ordinary choice. `auto` acts. Quote `"off"` in YAML so boolean-coercing readers agree. This is a durable user choice under the project's `sase_flags` guidance. I would ship the reserve and switching thresholds as documented policy constants initially. Add a reserve setting only if field data shows different needs.

Groups run top to bottom. Equal ranks rotate using the existing pool cursor. The list never adds a member. Omitted providers share the last rank after named groups. An empty preference in an enabled mode, empty groups, duplicates, malformed entries or unknown IDs should produce a path-specific validation diagnostic and leave normal routing active. Validate IDs against known providers, treating an absent CLI as runtime unavailability. Suggest `agy` for `gemini`. Respect collection opt-outs. Never auto-enable a collector because a name is ranked.

### One rule per allowance

Give each fresh applicable weekly window its own target line. Let `D` be its established duration and `t` the time left until its own reported reset. Use seconds, full precision and one captured clock. For a recognized nominal weekly window with a valid future reset, `D = 7 days` is acceptable. Record that assumption. Reject inconsistent clocks, impossible ranges and expired cycles.

```text
target used = 95 × (1 − t / D)
lead        = observed percent used − target used     [percentage points]
```

The line spends 95 points over a week. Idle time creates room for later bursts. Never divide by the tiny interval since a reset. A window at 16% used with 6.12 days left is about 4 points ahead. The proposed default protects Opus for larger work at this stage if the stronger threshold hasn't already been crossed.

| Independent rule | Start diverting | Resume | Effect when another choice can cover |
| --- | --- | --- | --- |
| Save for large work | Lead ≥ +2 points | Lead ≤ −1 point | Prefer alternatives for xsmall, small and medium |
| Save for later | Lead ≥ +5 points | Lead ≤ +2 points | Prefer alternatives for every size |
| Near reserve | Fresh balance ≤ 5% | Fresh balance > 5% or confirmed new cycle | Divert all sizes, including for a matching short window |
| Empty | Fresh rejection or 100% used | Fresh recovery or expiry of the evidence | Last choice, subject to real availability |

The first two rules are separate switches with memory. At +5 both are on. At +2 on the way down only the first remains on. At −1 both are off. A single jump can cross both thresholds. A +5 lead corresponds to roughly nine hours of budget. The three-point return gap reduces flicker from whole-percent reporting. This is the same general reason [Kubernetes stabilizes decisions around noisy metrics](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/#stabilization-window). The numbers here are hypotheses for SASE.

Use the **most restrictive applicable rule** for a particular candidate and size. Never add or average overlapping percentages. A 3% Muse session can protect all sizes even if the indicator hides it. An empty `agy` third-party allowance has no bearing on Gemini. Fresh numeric readings with an unknown vendor permission state can contribute pace when scope and timing are unambiguous. Keep that uncertainty visible. An observation without a usable reset can support only the near-empty or rejection check while fresh.

**Forecast role.** Show the existing recent-rate outlook next to the target line, especially when they disagree. “Recently idle · still 7 points ahead” is useful. A one-hour burst extrapolated for seven days is a poor reason to move all launches. Do not promote stale, idle, rough or missing forecasts to facts. In preview, compare an alternate rule that starts saving small work sooner when already at or ahead of target and a well-covered recent rate also predicts early exhaustion. The experiment below is why I would wait to let it drive routing.

### Resolve intent first

1. **Leave pins alone.** Preserve direct model/provider requests, execution-provider overrides, inherited concrete selections, launch-scoped overrides and active temporary alias or setting overrides. Keep the existing hard-disable pause and fall-through behavior. Never rewrite prompts, move a running job or reselect an in-flight retry solely on new telemetry.
2. **Manage the five shipped size selectors.** Apply the policy at the actual implicit size owner, including a default, lander, tale or custom alias that simply references that size. A custom selector, inline raw selector or explicitly configured built-in selector retains its authored semantics. A concrete edit effectively opts that row out. Resetting the row restores management. Explain that in the edit preview. This scope is deliberately narrow and fits Bryan's current configuration.
3. **Keep the existing availability constraints.** Remove unregistered, missing, invalid and hard-disabled candidates as today. In pools start from Rust's `pool_eligibility_mask`. Actual soft disables and a usable temporary priority continue to win. A priority on a provider outside this pool must not block selection. Preserve an all-soft pool and the existing all-unavailable diagnostic. Never let pressure trigger a last-resort tail.
4. **Choose by pressure first.** Among the permitted pool members prefer on-pace for this size, then saved for large work, then saved for later, then unknown, then near reserve, then empty. A provider saved for large work is on-pace for large and xlarge. Within the best measured class apply the preference groups and the existing weighted cursor on ties. Preserve the original fingerprint and indices. Within unknown use existing selection. With all data missing, collection disabled, invalid policy, or no usable readings, the ordinary selector wins. A healthy session alone supplies no weekly trajectory. Treat a missing weekly signal as unknown unless a separate fresh near-empty or rejected window applies. A provider lacking telemetry never looks artificially full.
5. **Give the shipped `@xlarge` an explicit exception.** In auto mode permit skipping an earlier candidate for one in a better pressure class. Keep declared order within a class, with no rotation. Do not let preference alone, soft disable or temporary priority reorder `||`. Explain “ordered · skips ahead-of-budget providers” in the panel. A user-authored `||` remains strict, even if textually identical. This is the one intentional change to shipped fallback behavior. It avoids reclassifying Carbon or Astra as pool members.
6. **When no better option exists, preserve service.** If every usable option is under pressure, apply the least restrictive class and say so. If all report empty, retain the ordinary diagnostic choice and explicitly expose “all report empty · normal routing”. The provider's live enforcement and existing usage-limit detector remain authoritative. Hard disables always win. This fail-open choice can consume paid credits where already enabled. Users needing a spending guarantee would need a separate fail-closed policy.

A manual soft disable can explain the same winner as pacing. Show the manual reason first. A weekly balance that is still fresh remains usable through an unrelated probe failure. On stale data, passed reset without a new reading, account change, unknown scope or ambiguous product, discard the affected evidence and recompute. Never synthesize a full balance at reset.

## What I tested

I ran a small closed-loop simulation. Moving a job changes the next reading. This matters because replaying a chart from the old policy cannot predict the new one's spending.

**Busy week, means over 1,000 synthetic weeks.** Each has 168 jobs, about 42 large. “Switches” counts changes of provider between successive jobs of the same size class, summed over the two classes. A large and a small job intentionally going to different providers does not count as a switch.

| Rule | Large jobs on first choice | All jobs on first choice | First allowance used | Switches |
| --- | ---: | ---: | ---: | ---: |
| Stop at 5% left | 31.87 | 126.75 | 95.25% | 2.00 |
| Divert all on projected exhaustion or 5% left | 31.81 | 126.85 | 95.24% | 41.07 |
| Two size thresholds, no return gap | 40.52 | 109.61 | 95.32% | 31.20 |
| **Two thresholds with return gaps** | **41.05** | **107.78** | **94.94%** | **9.89** |
| Same, plus earlier forecast trigger for small jobs | 41.17 | 107.54 | 94.94% | 11.41 |

Against stopping at 5%, the proposed rule retains about **9 more large jobs** on the first choice and gives up about **28 small ones**. The extra forecast trigger bought just 0.12 large jobs and more switching. At light demand the proposed rule kept 83.88 of 84.02 total jobs and essentially all large jobs. Raising the all-size threshold from 5 to 14 points improved large placements from 41.05 to 41.62 in the busy case. It also permits about a day's advance spending, with a much longer wait for recovery. I would start at 5 and measure.

**Where it loses.** Put 42 large jobs in the first 42 hours and leave the rest idle. The proposed rule gives the preferred provider only 18, using 27 points. The simple reserve cutoff gives it all 42, spending 63. No deterministic controller can tell this workload from the start of a sustained surge at hour one. This makes a temporary override for a known sprint important. If this pattern is common, relax the large-work threshold before building a demand predictor.

**Reproduction.** For each seed 0–999 use Python `random.Random(seed).choices("HL-", weights=(1,3,0), k=168)`. Light weeks use `(1,3,4)`. At hour `h` from 0 through 167, evaluate using all prior usage, `target = 95h/168`, switches initially off. Then debit 1.5 points for H or 0.5 for L if selected. A dash has no cost. An unlimited substitute costs this allowance zero. The no-gap variant tests the entry thresholds directly each hour. The forecast comparator diverts if the preceding 24 hours burned at least two points and that rate times the remaining hours would exceed the balance, starting at hour 24. The hybrid adds that test at lead ≥ 0 to the small-job entry rule. All rules check the 5% reserve **before** the job. A job can overshoot it.

This tests the policy tradeoff under explicit assumptions. It measures neither actual model quality nor Bryan's marginal quota cost. There is no observation delay, cross-host traffic, cost variance within a size or scarcity at the substitute. The live experiment must measure those effects.

## Make the choice legible

The user should know **what will run, why, and how to change it** without watching a dashboard. I reviewed the existing Launch Control, 80-column Usage and 70-column completion PNG baselines in `tests/ace/tui/visual/snapshots/png/`. The list already aligns names, model badges and state. Use that space. The Usage table is already tight at 80 columns. Keep the reasoning in the focused detail area. This follows Microsoft's guidance on [local explanations](https://www.microsoft.com/en-us/haxtoolkit/guideline/make-clear-why-the-system-did-what-it-did/) and [global controls](https://www.microsoft.com/en-us/haxtoolkit/guideline/provide-global-controls/).

### Launch Control · `,m`

An illustrative preview with manual controls clear and Claude in the first saving band follows. The outline is text so it can be judged at terminal width.

```text
  Built-in size aliases ──────────────────── Auto · 5% reserve

  xsmall      CODEX(luna)   @ medium        auto · pool 4/4
  small       CODEX(luna)   @ high          auto · pool 5/5
› medium      CODEX(luna)   @ xhigh         auto · pool 5/5
  large       CLAUDE(opus)  @ high          auto · pool 3/3
  xlarge      CLAUDE(opus)  @ xhigh         auto · ordered

  Next  Codex · saving Claude for large work
        Claude weekly  84% left · 4 pts ahead · reset in 6.1d

  o Override    u Usage    p Providers    H History
```

Use actual model badges where they fit. The mockup abbreviates display names. Preserve provider colors and the violet effort suffix. Use a quiet cyan `auto` label, amber only on the limiting fact, and red for actual unavailability. Keep the winner arrow and the member list accessible in the focused detail. Preserve `pool 5/5` even when four are passed over. Do not paint a paced member with the disabled cross or the manual priority star.

- **Before launch** show `@medium → Codex · auto` in an existing resolved model preview, picker or submit summary, including the implicit default. Keep the authored alias after accepting completion. On a narrow terminal keep the actual model and `auto`, then drop extra timing and counts. Static `=alias` spelling suggestions need no forecast. Show `preview · would use Codex` separately from the real winner in preview mode.
- **On demand** open Usage on the limiting provider/window via `u` from a managed row. Add a focused sentence such as “16% used · target 12% · saving for large work” and a second line “Recent pace 19 pts/day · empty ~1.7d early · observed 1m ago”. If fresh data is missing, say “Normal rotation · waiting for fresh usage” and retain the modal's existing update action. Use “back on pace in ~9h if idle” only when calculable, never promise a resumption time.
- **To take control** retain `o` for a timed model override, `x` to clear it and `p` for provider controls. An override replaces the auto label with its own expiry. Clearing it returns to the current policy immediately. Put the durable mode and editable preference groups beside provider routing with a configuration preview through the existing user/chezmoi edit flow. Show exactly which rows are managed. Keep help and conditional key hints synchronized.
- **After launch** show the actual choice in the agent's existing model detail and `H` history, with the reason captured then. Never recompute a historical reason from today's quota. Older rows can omit the reason. A proposed read-only `sase usage explain @medium` with `-j/--json` should show the same choice, exclusions, ordinary alternative, data age and reset without probing or spending a turn.
- **Everywhere else** leave the global percentage indicator, explicit model choices, prompts, chat body, unrelated tabs and notifications quiet. No toasts on each change, duplicate override pill, new dashboard or blinking countdown. In a remote preview say “chosen on destination” if the destination's state is unavailable.

Distinguish **Next** from **Ran**. A different launch can consume a turn or a fresh measurement can arrive between them. When they differ, expose the decision time and reason in history. Never reorder the five rows or move the highlight as readings change.

## Implementation findings for the planner

### The backend needs one small decision, shared by all surfaces

Under `decisions:rust-core-required` put the pure policy, scope normalization, threshold logic, reason codes and tests in `sase-core/crates/sase_core`. Python should gather plugin availability, pass effective settings and resolved members, own existing launch I/O and render the result. Add a separate versioned PyO3 request/response and round-trip tests. `provider_priority_routing.py` validates the exact keys of the current context. Adding ad hoc fields to it will break strict readers. Move SASE's `sase-core-revision.txt` past the binding commit and coordinate the released wheel before activating callers.

**Inputs** should include one clock, policy revision, size owner and source, selector kind, original member indices and concrete provider/model/effort, existing availability records, and compact scoped usage facts. **Outputs** should include an eligible index mask for the existing pool cursor or a single ordered index, the reason for each candidate, limiting window, sample time, target, next reevaluation boundary and whether the policy applied. The final choice must incorporate the actual cursor winner. Keep the ordinary and hypothetical choices separate in preview. A switch in policy must never change the membership fingerprint.

**Scope trap.** In Rust `provider_usage/mod.rs:661`, `usage_window_applies` returns unknown for a product with no model IDs. SASE's `usage/_claude_support_windows.py` emits precisely this shape for Claude. Reuse or extract the positive shared-scope rule from `provider_usage/history/classify.rs` for Claude's `session` and `weekly`. Then use the model matcher for explicit families and model IDs. Normalize aliases to the collector's canonical ID before matching. The same classifier treats `agy/gemini-weekly` as a weekly display anchor while retaining family scope. A blanket `weekly_all` filter would leak that allowance across families and miss narrow caps. Never use the UI headline, minimum percentage, `alias_capacity_hint` or collector health as the decision.

**Read path.** Derive the two switches from the latest decisive threshold crossings in the current cycle. They need no new global override file, separate daemon or launch-time writes. In `provider_usage/history/schema.rs` the series identity includes provider, context, account generation, storage epoch, key, period and scope. Samples are indexed by series and time. Reuse Rust's cycle and reset handling, including early resets and clock jitter. Start with the latest winning live reading at the captured clock. For any switch still inside its return gap, scan backwards from the latest sample using each reading's own time and reset. The first decisive crossing for each switch fixes its value. Skip retracted readings and stop once both values are known. Never carry the previous account or cycle forward. Bound work by row count and deadline. With no history, `history_days: 0`, timeout or an undecided switch at the bound, use the current entry threshold for that switch and mark the reduced stability. With no usable snapshot, use ordinary routing. This fallback can switch more often.

Use existing freshness rules with provider polling floors, independently per window. Discard invalid samples. Keep the stats outlook in the detail path. `history/burn.rs` uses a range-dependent rate ladder, an idle check and a capped projection. `history/reduce.rs` separately computes active-cycle pace. A user changing the chart range must never change the next launch. Do not calculate deficit from the projected used percentage clipped to 100%.

**Performance check.** The local workspace wheel `sase-core-rs 0.47.2` took a median **31.37 ms** over five warm direct `provider_usage_stats_query` calls after one warm-up for seven days and five providers. The returned object serialized to about 1.07 MB of JSON. Timing excluded that JSON serialization. The installed stats CLI reported core 0.47.4. The proposed compact path still needs measurement. Do not build full charts per alias. Batch the compact facts once per top-level resolution. For the TUI, load them in a coalesced background worker and render memory-only. Revalidate on config, overrides, disable/priority, cursor, usage generation, time crossings, freshness and resets. `usage/peek.py` gates its display cache on the indicator toggle. The routing snapshot must still work with the header hidden. Keep disk, JSON and provider I/O out of typing and painting.

### Where selection can diverge

Paths in this table are relative to `src/sase/` unless marked Rust.

| Seam | Required invariant |
| --- | --- |
| Rust `provider_priority.rs:521–574` and `llm_provider/load_balancing.py:478–599` | Apply pressure to the permitted primary mask. Retain the old cursor, tie weights, hard/soft semantics and diagnostic candidate. No new rotation for ordered fallback. |
| `llm_provider/model_alias_resolution_resolve.py`, `model_alias_resolution_selector.py`, `alias_view.py` and `model_launch_settings.py` | Runtime and display currently take different paths to selecting a member. Share one decision for the selected arrow, scalar setting, badge, preview and actual resolution. Batch one context through nested references. |
| `llm_provider/_registry_resolution.py` and `launch_selection.py` | Carry the reason through to `LaunchSelection`. The current cursor tuple would lose it. Keep requested size, alias trail, origin, explicitness and effort. Use a structured result internally. |
| `axe/run_agent_directives_flow.py:359–389` and `macro/workflow_executor_steps_prompt_launch.py:78–125` | Bootstrap consumes a pool slot and stores a reservation. The first step redeems it. Preserve this despite older prose in `docs/reference/providers/routing.md` describing a preview. Respect Rust’s `pool_reservation_eligible` if a new soft disable can be honored. A refreshed forecast or priority alone must not spend a second slot. |
| `agent/hijack/config.py:111–184` and `agent/escalation_facts.py` | Floor logic enumerates available candidates in display order. Keep `available` distinct from “chosen by auto”. Never mark a paced provider unavailable to force the UI arrow. |

**Ordered fallback needs special care.** Today only a pool owner sets `cursor_alias`. Extend the launch handoff with an optional cursor-free ordered choice for a managed `@xlarge`, including the policy reason, selector identity and effort. Validate against current intent, membership and real availability at redemption. Reuse the choice across an ordinary meter change. If a hard disable or a changed explicit target invalidates it, spend the obsolete reservation once, resolve anew and record the change. Preserve true inherited concrete metadata and runner re-exec. Avoid a second independent pick for a step marker, provider call or chat. Later independent invocations take fresh decisions.

Store only a bounded explanation on the actual step and root metadata, with policy version, requested alias, selected target, reason, relevant window and sample time, rounded balance/target and manual precedence when relevant. Keep account identifiers, raw probes and credential material out. Extend alias history to read it. Distinguish an execution-provider override or real retry from the original choice.

**Concurrency limit.** Quota can be shared across devices and telemetry is machine-local. A burst of ten launches may see the same reading. The cursor serializes ties. Subscription consumption remains asynchronous. Eight jobs costing one point each can wipe out a six-point balance before the next probe. Keep normal refresh coalescing and the existing hard limit detector, retries and drains. Measure bursts and cross-host divergence. If they dominate failures, test a short-lived count of outstanding starts against the same account and sample generation before attempting distributed reservations.

## Release criteria

- **Prove compatibility first.** With routing off, require identical launches and no extra usage reads. With preview on, require unchanged real selections and cursor advancement. Test pins, custom references, edited built-ins, ordered fallback, last-resort tails, weighted ties, paused overrides, manual priority and soft/hard combinations, all unavailable, disabled collection, ignored indicator settings, and invalid preference groups.
- **Use a fake clock and fixed windows.** Check both directions at every equality, a drop across both thresholds, post-reset gaps, early or shifted resets, partial stream updates, account changes, stale model-specific limits, Grok missing amounts, overlapping sessions, conflicting scopes and no history. Assert a Fable-only cap cannot move Opus and a Gemini cap cannot move an unrelated family.
- **Test end to end.** Extend `tests/test_pooled_alias_single_consumption*.py`, launch metadata, alias history and usage tests. Include a queued reservation, re-exec, inherited selection, concurrent consumes and a hard disable between selection and execution. Compare CLI, Launch Control, actual dispatch and recorded history for the same facts. Check narrow and wide, light and dark, large fonts or truncated cells, colorless and ASCII views. Verify navigation p95 stays below the project's 16 ms target.
- **Roll out intentionally.** Compare ordinary and proposed decisions in preview for a reset cycle on the execution host. Review unexpected changes, missing-data fraction, size-specific first-choice share, switches per size and manual corrections. Check especially that an existing soft disable or timed override isn't hiding the policy's effect. Preview cannot measure counterfactual spending. Then enable Bryan's chezmoi `auto` setting and compare actual reset balances, early exhaustion time, paid spill if reported, failures, overrides and large-job placements across comparable cycles. A pin violation, duplicate consumption or a misleading recorded winner warrants immediate rollback to `"off"`. No alias repair should be necessary.

## Recommended solution

**Ship opt-in, launch-time pacing for the five shipped sizes.** Use Bryan's ordered provider groups, keep equal choices rotating, and move smaller jobs off an ahead-of-budget provider first. Let the shipped maximum-size chain skip a constrained member without changing anyone's authored fallback. Start with a 5% reserve and the two tested return gaps. Use recent exhaustion estimates to explain and evaluate decisions. Put the next choice in Launch Control and the actual reason in history. After preview, enable it in Bryan's chezmoi configuration. The success test is whether Bryan can leave the controls alone and still get Opus for important work late in the week.
