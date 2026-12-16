# Which research-swarm models earn their seat?

> **Research query:** Like the Muse review, evaluate the other models used in research
> swarms. Which ones have the most impact and are most likely to produce a good
> consolidated report? Keep it concise, easy to understand, and visual.

_Research report · 2026-12-16 · corpus: the 212 research swarms in this repo with per-model
drafts and a lead report (2026-09 → 2026-12), at research `c3932f17`. Follows the Muse review
behind `~/bob/sase.md#^remove-muse-research`._

## Short answer

Ranked by impact on the consolidated report:

1. **Claude Opus (`cld`): the backbone.** It gets the most credit on every measure. It was
   the single biggest influence on the report (the MVP) in **23 of 30** judged swarms, and its
   evidence was decisive in 80% of them. It is also the slowest researcher.
2. **Gemini 4 Neon (`gem`, since late November): the new co-leader.** It matches Claude on
   credit share (1.34× vs 1.36×). It was MVP in **6 of the 17** swarms it joined and made very
   few factual errors. The upgrade from Flash turned Gemini from the swarm's biggest source of
   rework into its second-best seat.
3. **Codex (`cdx`): the accurate workhorse.** It gets exactly its fair share of credit and
   makes the **fewest factual errors** (2 in 30 swarms). It is fast, and its evidence decides
   one swarm in three. It is rarely the MVP, but it was often the minority the lead sided with.
4. **Grok 4.6 (`grk`): the marginal seat.** It is slightly below fair share, was never MVP,
   was decisive in 20% of swarms, and had 23% of its claims overruled. It mostly confirms the
   others or offers a framing. It would be the first seat to cut after Muse.
5. **Muse Spark (`mus`): last on every measure.** It gets 0.68× credit, had 31% of its claims
   overruled, and was decisive once in 30 swarms. This supports dropping it from `rsa`.

**Gemini 3.8 Flash** (the `gem` default before November) was the only seat with a **net
negative** effect. The lead overruled more of its findings than it kept, and it averaged
three factual errors per report.

![Scorecard: Claude and Gemini 4 Neon lead every quality column; Codex sits at par with the
fewest factual errors; Grok is slightly below par; Muse and Gemini Flash are worst](research_swarm_model_impact_scorecard.png)

## What this means for `rsa`

| Seat | Recommendation | Why |
|---|---|---|
| `cld` Claude Opus | **Keep** | Highest credit and MVP in 77% of swarms; its slowness costs about 5 min per swarm |
| `gem` Gemini 4 Neon | **Keep, Neon only** | Co-leader on credit. If Neon is unavailable, skip Gemini rather than fall back to Flash |
| `cdx` Codex | **Keep** | Most accurate, fast, and a frequent tie-breaker |
| `grk` Grok 4.6 | **Optional** | Never MVP and rarely decisive. Keep it for the extra perspective or cut it for a lean swarm |
| `mus` Muse Spark | **Drop** (already planned) | Lowest credit, most overruled claims, decisive once in 30 swarms |

The macro's own docs suggest `gemini_model=agy/gemini-3.8-flash-high` for accounts without
Neon. The data says that fallback hurts the report, because the lead spends its effort
correcting Flash. Running without Gemini is better.

## What the lead kept and what it threw out

![Per report, the lead keeps about 15 findings each from Claude and Gemini Neon, 11 from
Codex, 10 from Grok, 7 from Muse, and 5.5 from Gemini Flash, while overruling 6.6 of
Flash's](research_swarm_model_impact_kept_vs_overruled.png)

- **Claude and Neon both contribute about 15 findings per report that the lead keeps.** Only
  about 1.7 per report get overruled.
- **Codex has nearly no red in its bars.** Its overruled claims are judgment calls, not
  mistakes. Claude, by contrast, averaged 0.53 factual errors per report that the lead caught.
  Claude is the most *influential* researcher, and Codex is the most *accurate*.
- **Flash's bars are mostly red.** In
  [can_hermes_replace_sase](../202610/can_hermes_replace_sase/can_hermes_replace_sase__final.md),
  nearly every row of the lead's correction table is a Flash claim. In
  [sase_launch_post_introduction](../202610/sase_launch_post_introduction/sase_launch_post_introduction__final.md),
  the lead removed a biography Flash had invented and statistics that were out of date.
- **Muse's overruled claims are mostly lone dissents.** It was the one dissenter overruled in
  [sase_blog_from_album_to_v1](../202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1__final.md),
  and it was overruled on almost every split in
  [sase_blog_page9_heading_and_contradiction](../202612/sase_blog_page9_heading_and_contradiction/sase_blog_page9_heading_and_contradiction__final.md).
  Occasionally a safeguard it raised survives, as the earlier Muse review also found.

## Speed is not the bottleneck

![Claude is the slowest researcher (about 17 min median) but has the highest credit share;
Muse is fastest (about 5.5 min) with the lowest](research_swarm_model_impact_speed_vs_impact.png)

- The lead waits for every researcher, so the slowest one sets the start time. **Claude
  finishes last in 61% of swarms**, but it holds up the lead by only about 5 minutes on
  average. No other model holds it up by more than about half a minute.
- Cutting a fast, low-impact researcher (Muse) saves almost no wall-clock time. What it saves
  is lead reading time and tokens: every draft is about 2–5k words the lead has to read and
  then argue with.

## What each model is good at

These examples come from the judges' notes and were checked against the lead reports.

| Model | Typical decisive contribution | Example |
|---|---|---|
| `cld` | Measurements and forensics: usage data, live-bug hunts, benchmarks, reproductions | Found a live held-workspace re-notification loop on athena; measured Gemini's proposed `commonpath` swap as a 5–8× slowdown, which the lead re-benchmarked and confirmed |
| `gem` Neon | Exhaustive audits: keybinding sweeps, AST audits, root-cause traces | 26-letter chord audit in [composer_placeholder_fill_keymap](composer_placeholder_fill_keymap/composer_placeholder_fill_keymap__final.md) |
| `cdx` | Runtime probes, parser experiments, acceptance tests | The lead sided with the cdx + cld minority over the other three in [waiting_on_remote_machine_agents](../202611/waiting_on_remote_machine_agents/waiting_on_remote_machine_agents__final.md) |
| `grk` | Framing and diagnosis | "Hermes swaps models, SASE swaps harnesses"; the collector's-fallacy diagnosis |
| `mus` | Dissent and "strongest case against" | Its one decisive call was that a rename hides a workflow change |

## How much to trust this

- **The lead is always Claude.** Every judged swarm, and 147 of the 149 swarms with a known
  lead, used Opus or Fable, so some family bias toward `cld` is possible. Three things
  suggest it is not the main effect:
  - `cld` gets the same credit share under an Opus lead (1.36×) as under a Fable lead (1.33×).
  - The lead regularly overrules `cld` and sides with `cdx`.
  - Gemini Neon reached parity with Claude under the same Claude leads.

  One effect is real: an Opus lead reuses Opus's *wording* more (unique-text share 4.1× vs
  2.6× under Fable). The clean test is about 10 swarms with `lead_model=codex/gpt-6.3-astra`.
- **The Neon sample is small and recent:** 37 swarms in the corpus, 17 judged. It also
  coincides with the switch to Fable leads in December. Credit share is relative, so Neon's
  rise pulled the others down in December (Codex went from 1.06× in October to 0.87×).
- **Credit is not correctness.** These numbers measure influence on the consolidated report,
  as recorded by the lead. They do not measure whether the final recommendation was right.
- **Model versions:** `cdx` is mostly GPT-6 Astra; the current `gpt-6.3-astra` default
  appears in only 3 swarms. Flash rows for Sep–Oct are identified by era: the agent index
  shows every Gemini run in those months was Flash.

## Method

- **Corpus:** 212 swarm directories in this repo with `__<code>.md` drafts and a lead report.
  The lead report is `__final.md` when it exists, otherwise `<name>.md`. Lead and draft models
  come from `SASE_MODEL` commit trailers and from time-matching against the agent index.
- **Credit share:** counts the lead's by-code mentions of each researcher (`cld`, `grk`, …),
  excluding file links. It is normalized so that 1.00× is an equal share of the researchers
  who ran. Intervals are 95% bootstrap intervals.
- **Judge scoring:** 30 stratified swarms (10 October Opus-led, 6 November, 14 December
  Fable-led). Five independent judge agents read only the lead reports through
  `sase artifact read`. For each researcher they counted findings kept, findings overruled,
  and factual errors, and recorded whether its verdict matched, whether its evidence was
  decisive, and which researcher was MVP.
- **Text cross-check:** each final report's 5-word phrases were traced to the drafts, against
  a baseline from unrelated swarms. The baseline overlap was near zero, so the reuse is
  topic-specific. About 9% of `cld`'s phrases reappear in the final, versus 1–2% for the others.
- **Timing:** draft commit time is the finish time; launch time comes from the agent index.
  Finish order uses 184 swarms. Runtimes use 29–106 timed runs per model.

| Model | Credit share (95% CI) | Kept / overruled per report | Factual errors per report | Decisive | MVP | Median runtime | Last to finish |
|---|---|---|---|---|---|---|---|
| Claude Opus | 1.36× (1.31–1.40) | 14.8 / 1.8 | 0.53 | 80% | 23 / 30 | 17.1 min | 61% |
| Gemini 4 Neon | 1.34× (1.26–1.41) | 14.5 / 1.6 | 0.12 | 53% | 6 / 17 | 13.8 min | 15% (all `gem`) |
| Codex | 1.00× (0.95–1.06) | 10.9 / 1.8 | 0.07 | 33% | 1 / 30 | 11.3 min | 7% |
| Grok 4.6 | 0.94× (0.90–0.97) | 9.6 / 2.8 | 0.60 | 20% | 0 / 30 | 13.9 min | 20% |
| Gemini 3.8 Flash | 0.91× (0.86–0.95) | 5.5 / 6.6 | 3.15 | 0% | 0 / 13 | 9.8 min | 15% (all `gem`) |
| Muse Spark | 0.68× (0.65–0.72) | 6.7 / 3.1 | 0.67 | 3% | 0 / 30 | 5.5 min | 1% |
