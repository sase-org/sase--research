# Gemini over Grok: keep the size names, retune the pools

> **Research query:** How should SASE implement `^gem-over-grok` from `~/bob/sase.md` — migrate size aliases toward Gemini, add an `@xxl` consolidator pool, disable Grok in `rsa` by default, and rename `@xsmall`…`@xlarge` to `@xs`…`@xl`? Is that plan a good idea, and what should change?

**Researcher `grk` · 2026-12-17.** Independent report. Does not consult peer swarm drafts.

## Bottom line

1. **Swap Grok for Neon in the five shipped size aliases. That part of the plan is right.** Local swarm scoring already ranks Gemini 4 Neon as co-leader with Claude Opus, and Grok as the first seat to drop. The Google AI Ultra upgrade is done; live `agy usage` on this host shows the Gemini weekly window at **100%** remaining (reset 2026-12-24). The mechanical home for the swap is `src/sase/llm_provider/models.yml`, then `just fix`.
2. **Keep the public names `@xsmall`, `@small`, `@medium`, `@large`, `@xlarge`.** Rust maps every phase, task, and tale size to `@<size>` (`public_size_alias` in sase-core). The similarity the task wants to remove is the routing contract. Short names belong as optional home synonyms, or later as init-time config (`^require-size-model-aliases`), not as a rename of the five builtins.
3. **Add `@xxl` as a plugin custom alias, not a sixth builtin size.** Put it in `sase-research-artifacts` default config, point `#research_swarm` lead/linker/plan defaults at it, and change the chezmoi `rsa` snippet to `grok=false` (already the plugin default) with `lead_model=@xxl`.
4. **Catalog Carbon and retire dead Flash before any alias points at Gemini 4.** Live `agy models` 1.5.32 lists Carbon and Hydrogen and does **not** list `gemini-3.8-flash-*`. Today's `@xsmall` Gemini member and both agy tier defaults are already broken on this account.

## The task as written

From `~/bob/sase.md` `^gem-over-grok` (depends on completed `^upgrade-gemini-ai`; blocks `^require-size-model-aliases`):

1. `sase-research-artifacts` defines a new `@xxl` alias: a pool of Claude Fable and Gemini Carbon, used for the final/consolidator agent. Grok stays available and is disabled by default (update the `rsa` snippet).
2. Gemini Neon replaces Grok in the default size-model aliases.
3. Size aliases are renamed `@xs`, `@s`, …, `@xl` so they are easier to type and less similar to SASE sizes.
4. `@xl` becomes a round-robin pool of Opus and Neon.

Related work already done or queued: Ultra 20x is complete; `^drop-grok-upgrade-goog` still wants the xAI subscription cancelled after this lands.

## Critique: is this a good idea?

**The Gemini-for-Grok migration is a good idea.** It matches measured quality, the new quota, and the later drop-Grok chore.

Across 212 research swarms (30 judged), credit share was Claude Opus 1.36×, Gemini 4 Neon 1.34×, Codex 1.00×, Grok 4.6 0.94×. Neon was MVP in 6 of 17 swarms it joined; Grok was MVP in 0 of 30. Grok's claims were overruled 23% of the time. Gemini 3.8 Flash was net-negative (3.15 factual errors per report). That is the evidence behind "Neon in, Grok optional, never fall back to Flash" from `202612/research_swarm_model_impact.md`.

**The rename is a bad idea in this task.** SASE sizes (`xsmall`…`xlarge`) pick the matching `@<size>` alias in Rust. `sase/memory/sase_sizes.md` states that contract in words; `crates/sase_core/src/model_route.rs` enforces it:

```rust
pub fn public_size_alias(size: &PhaseSizeWire) -> &'static str {
    match size {
        PhaseSizeWire::Xsmall => "@xsmall",
        PhaseSizeWire::Small => "@small",
        PhaseSizeWire::Medium => "@medium",
        PhaseSizeWire::Large => "@large",
        PhaseSizeWire::Xlarge => "@xlarge",
    }
}
```

Escalation floors, the hijack ladder, `big_epic_lander_model`, Launch Control, and about ninety in-repo files all spell those five tokens. A rename is a sase-core API change plus a sunset flag (`sase_flags.md`: old branch stays reachable while callers migrate). It does not help Gemini replace Grok.

**`@xxl` as a sixth builtin size is also the wrong shape.** There is no `xxlarge` phase size. The consolidator is a *role*, and SASE already has custom aliases for roles (`image`, `audio` in the plugin; `astra_or_grok` in home config). Plugin custom aliases are allowed to be named `xxl`; doctor only rejects custom names that collide with the five builtins.

**Round-robin Opus|Neon at the top alias is right; dropping Codex from that alias is not.** Today's `@xlarge` is an ordered fallback `opus || astra || grok` so strand recovery, the question floor, and big epic landers prefer Opus. A 50/50 Opus|Neon *pool* spreads Ultra quota and matches Neon's quality. Codex should remain a last-resort tail so a Gemini or Claude outage still launches `@xlarge`.

**Equal-weight Fable|Carbon for the consolidator is the wrong pool.** Carbon has no `-xhigh` slug, costs more per task, and prior Ultra research treated it as a long-horizon specialist (quota-weighted ~3× list price in unverified vendor telemetry). Fable already is the `rsa` lead (`lead_model=claude-fable-5`) and has its own weekly usage window. Prefer Fable, fall back to Carbon, then Opus.

<div id="figure-layers">

![Three owners: sase catalogs Carbon and retunes the five aliases, the plugin adds @xxl, chezmoi updates rsa](figure_layers.png)

_Catalog Carbon and retune the five shipped size aliases in sase; add `@xxl` and point the research-swarm lead at it in `sase-research-artifacts`; change the chezmoi `rsa` snippet only after the plugin ships._

Rendered size: 445.75 × 923 px; fit scale: 96.7%. Mermaid CLI 12.0.0.

```mermaid
---
title: "Where should each gem-over-grok change live?"
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TB
  subgraph SASE["sase"]
    direction TB
    CAT["`**Catalog first**<br/>Carbon, drop dead Flash`"]
    ALIAS["`**Five size aliases**<br/>Neon in for Grok`"]
  end
  subgraph PLUGIN["sase-research-artifacts"]
    direction TB
    XXL["`**Custom @xxl**<br/>Fable then Carbon`"]
    LEAD["`**Lead defaults**<br/>@xxl for consolidator`"]
  end
  subgraph HOME["chezmoi"]
    direction TB
    RSA["`**rsa snippet**<br/>Grok off, lead @xxl`"]
  end
  CAT ==> ALIAS
  CAT ==> XXL
  XXL ==> LEAD
  LEAD -.->|"after plugin ships"| RSA
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class CAT,ALIAS focus
  class XXL,LEAD outcome
  class RSA muted
  style SASE fill:none,stroke:#3B78C2
  style PLUGIN fill:none,stroke:#2E7D4F
  style HOME fill:none,stroke:#6B7280
```

</div>

## Current routing

Shipped builtins from `src/sase/llm_provider/models.yml` (generated table in `docs/reference/providers/models.md`):

| Alias | Selector | Grok / Gemini today |
| --- | --- | --- |
| `@xsmall` | `haiku-5-5@xhigh \| luna@medium \| agy/gemini-3.8-flash-high \| muse-spark-1.3-contributor@medium` | Flash only; **live `agy` rejects this slug** |
| `@small` | `sonnet@high \| luna@high \| grok-4.6@medium \| muse@high` | Grok |
| `@medium` | `sonnet@xhigh \| luna@xhigh \| grok-4.6@high \| muse@xhigh` | Grok |
| `@large` (default launch) | `opus@high \| astra@xhigh \| grok-4.7@xhigh` | Grok |
| `@xlarge` (strand, questions, big lander) | `opus@xhigh \|\| astra@xhigh \|\| grok-4.7@xhigh` | Grok last |

`|` is round-robin; `||` is ordered fallback; `(A \| B) \|\| C` is a pool with a last-resort tail. Missing CLIs are `UNAVAILABLE` and skipped; plan-gating is **not** checked — if `agy` is on `PATH`, a Neon pool member can be selected and then fail at the CLI. That is the same rule Grok already uses.

A test encodes the current Gemini policy: `test_only_shipped_xsmall_has_antigravity_member` requires that **only** `@xsmall` has an `agy/` member, and that member is Flash. `docs/reference/providers/agy.md` says the same in prose: "no shipped size alias routes to a Gemini 4 model." This task reverses that policy. The test and the sentence have to change with the YAML.

`decisions:size-alias-effort-ladder` still governs the retune:

- Scan `@xlarge` down to `@xsmall`.
- A `|` pool member or the **primary** of a `||` chain consumes a rung; last-resort tails do not.
- First appearance is `xhigh`; each later appearance drops one effort level; never clamp.
- agy bakes effort into the slug (`gemini-4-neon-xhigh`) and rejects `@effort` suffixes.
- Every alias must reach at least two providers (`model_policy.py`).

agy members currently consume **no** validator rung because they have no `@effort`. Putting `neon-xhigh` on every size would pass CI and still violate the *intent* of the decision. The implementer has to descend the slug by hand (and a follow-up should teach the validator those slugs).

### Research swarm vs `rsa`

| Knob | Plugin default | chezmoi `rsa` today |
| --- | --- | --- |
| `grok` | `false` | `grok=true` |
| `gemini` | `false` | `gemini=true` |
| `lead_model` | `@xlarge` | `claude-fable-5` |
| `grok_model` | `grok/grok-4.6@xhigh` | unused unless `grok=true` |
| `gemini_model` | `agy/gemini-4-neon-xhigh` | default |
| `image` alias | `astra \| grok-4.6 \| neon-xhigh` | overridden to `codex/gpt-6.3-astra` |

"Disable Grok by default" is already true in the plugin. Only `rsa` turns it on. The `grok` *researcher* is a different switch from Grok *size-alias* members.

Home config still has leftover `astra_or_grok` / `opus_or_grok` custom aliases and `m_agy*` snippets pinned to `agy/gemini-3.7-flash-high`, which live `agy models` does not list.

## Live Gemini 4 lineup (athena, 2026-12-17)

`agy` 1.5.32, after the Ultra upgrade:

| Probe | Result |
| --- | --- |
| Gemini weekly | **100%** remaining, reset 2026-12-24T13:32Z |
| Gemini 5-hour | 98% |
| Claude/GPT via agy | 100% weekly and 5-hour (separate bucket) |
| Models | Neon xhigh/high/med/low; **Carbon high/med/low (no xhigh)**; Hydrogen xhigh/high/med/low; Orchestrator Neon/Carbon/Argon; Claude Opus/Sonnet 5.5 |
| Missing vs catalog | `gemini-3.8-flash-*`, `gemini-4-argon-*` (except orchestrator-argon) |
| Grok CLI | still installed, `grok 1.0.112` |

Carbon, Orchestrator, and Claude 5.5 pass through an explicit `agy/…` name even while missing from `models.yml`. Completions and advisories stay empty until they are catalogued. `@xxl` can name `agy/gemini-4-carbon-high` today; the picker will not offer it until slice 0.

Hydrogen is paid Pro/Ultra (not Free, Plus, or Pro trial). Neon is Pro/Ultra. There is **no** remaining all-plans Gemini slug on this CLI. Flash was that slug; it is gone.

## Requirement adjustments

These replace bullets in `^gem-over-grok`. Each is a change to the written requirements, with the reason.

1. **Keep `@xsmall`…`@xlarge` as the public builtin names.** Optional chezmoi custom aliases `@xs`, `@s`, `@m`, `@l`, `@xl` may point at those builtins for typing. Product-wide short names wait for `^require-size-model-aliases`.
2. **`@xxl` is a `sase-research-artifacts` custom alias**, in `llm_provider.model_aliases.custom`, bucket `researchers`. It is not a sixth row in `models.yml` `aliases:` and not a `PhaseSizeWire` value.
3. **`@xlarge` becomes `(claude/opus@xhigh | agy/gemini-4-neon-xhigh) || codex/gpt-6.3-astra@xhigh`.** Opus|Neon round-robin as requested; Codex stays as last-resort so strand recovery still launches when both front members are down.
4. **`@xxl` is ordered fallback, not an equal pool:** `claude/claude-fable-5@xhigh || agy/gemini-4-carbon-high || claude/opus@xhigh`. Fable remains the consolidator; Carbon covers a depleted Fable window; Opus is the last resort. Equal-weight Carbon would spend the expensive specialist on ordinary merge work.
5. **Catalog Carbon (and retire Flash as a live default) in the same sase change that retunes aliases**, before the plugin points `@xxl` at Carbon. Completions, advisories, and `just check` policy all read `models.yml`.
6. **Replace the dead `@xsmall` Flash member with `agy/gemini-4-hydrogen-xhigh`.** Neon already occupies four effort slugs on `@xlarge`…`@small`; Hydrogen is the remaining Gemini 4 family with `-xhigh`. This is extra relative to the Bob bullets and is a live bugfix.
7. **Do not keep a Flash fallback in `#research_swarm`'s `gemini_model` help text.** The impact report is explicit: skip the Gemini seat rather than run Flash.
8. **Drop Grok from the plugin `image` alias** in the same plugin change. It still names Grok after size aliases stop.

<div id="figure-rename">

![Keep @xsmall through @xlarge because size still maps to @size; short names are home synonyms or later init-time config](figure_rename.png)

_Size still selects `@<size>` in sase-core, so the five builtin names stay. Short tokens are home synonyms or the later init-time-config task._

Rendered size: 634.258 × 650 px; fit scale: 100%. Mermaid CLI 12.0.0.

```mermaid
---
title: "Should the five builtin size aliases be renamed?"
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 14
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Does size still pick @size?**`"}}
  KEEP["`**Keep @xsmall to @xlarge**<br/>Rust public_size_alias`"]
  Q2{{"`**Need shorter names?**`"}}
  SYN["`**Home synonyms**<br/>@xs @s @m @l @xl`"]
  WAIT["`**Init-time config later**<br/>require-size-model-aliases`"]
  BREAK["`**Sixth mapping table**<br/>sase-core plus ~90 files`"]
  Q1 -->|"Yes, today"| KEEP
  Q1 -->|"Break the identity"| BREAK
  KEEP --> Q2
  Q2 -->|"Personal typing"| SYN
  Q2 -->|"Every install"| WAIT
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class Q1,Q2 decision
  class KEEP,SYN,WAIT outcome
  class BREAK risk
```

</div>

## Recommended solution

Three slices, in order. Each is independently shippable; slice 2 needs Carbon in the sase catalog.

### Slice 0 — sase catalog (small, first)

In `src/sase/llm_provider/models.yml` `providers.agy`:

- Add `gemini-4-carbon-high`, `gemini-4-carbon-medium`, `gemini-4-carbon-low` (CLI order, effort descending), short aliases `carbon4h` / `carbon4m` / `carbon4l`, and the same Pro/Ultra advisory Neon uses, noting **no xhigh**.
- Add the three Orchestrator slugs if the picker should name them; not required for `@xxl`.
- Change agy tiers from Flash to Hydrogen: `large: gemini-4-hydrogen-high`, `small: gemini-4-hydrogen-low` (Hydrogen has `-xhigh`; using `high`/`low` for tiers keeps `-xhigh` free for `@xsmall`).
- Mark Flash/Argon with an "Enterprise / may be rejected" advisory, or drop them from `models` once `just check` callers are updated.

`just fix` regenerates the provider tables. Update the agy.md sentence that forbids Gemini 4 in size aliases as part of slice 1.

### Slice 1 — shipped size aliases (sase)

Edit only the `aliases:` block in `models.yml` (plus the test that pins "agy only on `@xsmall`"):

| Alias | Recommended target |
| --- | --- |
| `@xlarge` | `(claude/opus@xhigh \| agy/gemini-4-neon-xhigh) \|\| codex/gpt-6.3-astra@xhigh` |
| `@large` | `claude/opus@high \| codex/gpt-6.3-astra@xhigh \| agy/gemini-4-neon-high` |
| `@medium` | `claude/sonnet@xhigh \| codex/gpt-6-luna@xhigh \| agy/gemini-4-neon-medium \| muse/muse-spark-1.3-contributor@xhigh` |
| `@small` | `claude/sonnet@high \| codex/gpt-6-luna@high \| agy/gemini-4-neon-low \| muse/muse-spark-1.3-contributor@high` |
| `@xsmall` | `claude/claude-haiku-5-5@xhigh \| codex/gpt-6-luna@medium \| agy/gemini-4-hydrogen-xhigh \| muse/muse-spark-1.3-contributor@medium` |

Effort / slug descent this produces:

| Lineage | `@xlarge` | `@large` | `@medium` | `@small` | `@xsmall` |
| --- | --- | --- | --- | --- | --- |
| Claude Opus | xhigh (pool) | high | — | — | — |
| Claude Sonnet | — | — | xhigh | high | — |
| Claude Haiku 5.5 | — | — | — | — | xhigh |
| Codex Astra→Luna | last-resort (no rung) | astra xhigh | luna xhigh | luna high | luna medium |
| Gemini Neon | neon-xhigh (pool) | neon-high | neon-medium | neon-low | — |
| Gemini Hydrogen | — | — | — | — | hydrogen-xhigh |
| Muse Spark contributor | — | — | xhigh | high | medium |

Grok leaves the shipped pools. `%model:grok/grok-4.7` and a user builtin override still work until `^drop-grok-upgrade-goog`. A temporary last-resort Grok tail on `@xlarge` is optional for the week between this landing and uninstalling the CLI; it is not required.

Must-change tests (not an exhaustive list):

- `tests/llm_provider/test_load_balanced_alias_defaults.py` (`test_only_shipped_xsmall_has_antigravity_member` and the effort-ladder walk)
- Generated docs tables (via `just fix`)
- `decisions:size-alias-effort-ladder` example text that currently says Gemini holds `@xsmall` because a fifth Grok rung does not exist — still true, with Hydrogen as that Gemini.

No feature flag is needed for a pool-member swap: users who already override `llm_provider.model_aliases.builtin.*` keep their overrides; everyone else gets the new shipped targets. A `sunset` flag would be mandatory for a *rename*.

### Slice 2 — `sase-research-artifacts`

`src/sase_research_artifacts/default_config.yml`:

```yaml
llm_provider:
  model_aliases:
    custom:
      xxl:
        model: "claude/claude-fable-5@xhigh || agy/gemini-4-carbon-high || claude/opus@xhigh"
        description: "Research-swarm lead, linker, and planner (Fable, then Carbon, then Opus)."
        bucket: researchers
      image:
        model: "codex/gpt-6.3-astra@xhigh | agy/gemini-4-neon-xhigh"
        description: "Research-swarm infographic and image-generation agent."
        bucket: researchers
```

`#research_swarm` input defaults: `lead_model`, `linker_model`, and `plan_model` all `@xxl`. Leave `grok` default `false`. Change the `gemini_model` description so accounts without Neon omit the Gemini seat rather than passing Flash.

Bump the plugin's `sase>=` floor only if a published sase with Carbon in the catalog is required for completions; runtime pass-through already accepts the slug.

### Slice 3 — chezmoi (after slice 2 is installed)

`home/dot_config/sase/sase.yml` snippet `rsa`:

```text
#research_swarm(lead_model=@xxl,gemini=true,image=true,image_model=codex/gpt-6.3-astra,codex_model=codex/gpt-6.3-astra):: $1
```

Grok remains one flag away: add `grok=true` on a single swarm. Also refresh `m_agy`, `m_agy_pro`, `m_flash`, and `m_swarm` off `gemini-3.7-flash-high` onto Neon/Hydrogen, and delete or rewrite the unused `astra_or_grok` / `opus_or_grok` aliases.

Optional typing helpers in the same file:

```yaml
llm_provider:
  model_aliases:
    custom:
      xs: { model: "@xsmall", description: "Synonym for @xsmall." }
      s:  { model: "@small",  description: "Synonym for @small." }
      m:  { model: "@medium", description: "Synonym for @medium." }
      l:  { model: "@large",  description: "Synonym for @large." }
      xl: { model: "@xlarge", description: "Synonym for @xlarge." }
```

These do **not** change size routing. `size: large` still launches `@large`.

### Sequence on the Bob board

1. Slice 0 + 1 in sase (one PR is fine; catalog-first if split).
2. Slice 2 in `sase-research-artifacts`, depending on the sase pin if you want picker rows.
3. Slice 3 in chezmoi.
4. Then `^require-size-model-aliases` can ask new users to *override* the five names, with the names themselves stable.
5. Then `^drop-grok-upgrade-goog` can uninstall the Grok CLI.

## Risks

- **Default launches (`@large`) will send about one third of ready agents to Neon** in a three-way pool. That is the point of Ultra 20x. Watch the Gemini weekly window for a week; if it hits zero mid-week, weight Opus/Astra up (`2 claude/opus@high | 2 astra | neon-high`) rather than removing Neon.
- **`@xlarge` strand recovery becomes 50% Neon.** Neon is strong on audits; Opus remains the other half. Codex is the outage tail.
- **Plan-gating is invisible to the pool.** A Free-plan `agy` on `PATH` can still win a Neon slot and fail at the CLI, the way a wrong `grok` binary already can. `sase doctor` remains the check. Soft-disable after a usage error already exists for windows; there is no preflight "does this account have Neon?"
- **Carbon on `@xxl` can drain Gemini quota** if Fable is hard-disabled or missing. The `||` chain only reaches Carbon when Fable is unavailable, which is the desired spend.
- **Instruction-bundle and adapter work is out of scope.** `decisions:adapters-normalize-harnesses` and `decisions:instructions-per-invocation` already cover Grok and agy explicit delivery. This task does not touch adapters.
- **Grok still hangs after turn end** enough that sase grew a reaper (`ed03952`). Removing it from automatic pools also removes that failure from default launches.

## What I would not do

I would not fold the four Bob bullets into one PR. I would not add `@xxl` to `BUILTIN_MODEL_ALIAS_NAMES`. I would not put Carbon on `@large`/`@xlarge`. I would not keep Flash as a documented fallback. I would not wait on `^require-size-model-aliases` to move Neon into the pools — that blocked task is about *who configures* aliases, not *which models they name*.

## Recommended solution (short)

Ship three changes in order: (1) catalog Carbon and retune the five shipped size aliases so Neon replaces Grok at descending slugs, Hydrogen replaces dead Flash on `@xsmall`, and `@xlarge` is `(opus | neon-xhigh) || astra`; (2) add plugin custom `@xxl = fable || carbon-high || opus` and point research-swarm lead/linker/plan at it; (3) drop `grok=true` from `rsa` and set `lead_model=@xxl`. Leave the public names `@xsmall`…`@xlarge` alone.

## Sources

- Bob task: `~/bob/sase.md` `^gem-over-grok`, `^upgrade-gemini-ai`, `^drop-grok-upgrade-goog`, `^require-size-model-aliases`
- Shipped aliases and catalog: `src/sase/llm_provider/models.yml`, `src/sase/llm_provider/model_alias_policy.py`, `src/sase/llm_provider/model_policy.py`, `src/sase/default_config.yml` (`escalation.floors`, `llm_provider.default_model`)
- Size identity: `sase/repos/linked/sase-core/crates/sase_core/src/model_route.rs` `public_size_alias`; `sase/memory/sase_sizes.md`; `src/sase/bead/work_prompt.py` `size_model_route_alias`
- Decisions: `decisions:size-alias-effort-ladder`, `decisions:adapters-normalize-harnesses`, `decisions:single-turn-agents`, `decisions:rust-core-required`; flag rules in `sase/memory/sase_flags.md`
- Research swarm: `sase/repos/linked/sase-research-artifacts/src/sase_research_artifacts/xprompts/research_swarm.md`, `…/default_config.yml`; chezmoi `home/dot_config/sase/sase.yml` `rsa`
- Prior research: `research:202612/google_ai_ultra_upgrade_and_gemini_lineup/google_ai_ultra_upgrade_and_gemini_lineup.md`; `research:202612/research_swarm_model_impact.md`
- Live probes: `agy` 1.5.32 `agy models` / `agy usage` on athena, 2026-12-17; `grok --version` 1.0.112
- Tests encoding current Gemini policy: `tests/llm_provider/test_load_balanced_alias_defaults.py`
- Docs: `docs/reference/providers/models.md` implicit role aliases; `docs/reference/providers/agy.md`; `docs/reference/providers/grok.md` (no autodetect; size aliases may still select Grok)
