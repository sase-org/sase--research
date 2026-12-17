# Gemini over Grok in SASE

**Independent research · cdx · 17 December 2026 · Bob `sase.md#^gem-over-grok`**

**I would change the routing now and ship the rename separately.** The largest immediate gain comes from replacing four built-in Grok routes and fixing two explicit choices in `rsa`. A small configuration change can do both. The public rename affects how the host chooses and remembers models, including during recovery. It deserves its own compatibility tests.

## What would change for Bryan

Bob marks `^upgrade-gemini-ai` complete. `^drop-grok-upgrade-goog` is separate and still open. I treat “stop using Grok” as zero automatic Grok selections in the five built-ins and the research workflow, including fallbacks. Explicit Grok prompts and `grok=true` remain supported, subject to provider access. Subscription changes and `^require-size-model-aliases` at init are separate decisions.

With the proposed `rsa` and all three primary researchers enabled, the workflow looks like this.

```text
Codex Astra ─┐
Claude Opus ─┼─► .final  @xxl  ──► .image  Codex Astra ──► .linker  @xl
Gemini Neon ─┘         └───────────────────────────────────────▲
```

The lead writes the consolidated analysis. The linker also waits on the lead and publishes the combined report. **Give the premium pool to the lead only.** A new `@xl` will also change the optional planner and linker, big epic landing, and some recovery launches. A model alias is a routing policy. A work size estimates scope. The proposed spellings help with typing, but SASE already displays sizes as XS through XL (`src/sase/phase_size_presentation.py`). Keep the `@` marker and describe the two concepts separately in help.

### Current routes and likely surprises

| Source at the inspected revision | Consequence |
| --- | --- |
| SASE `src/sase/llm_provider/models.yml:353–376` | `@small` and `@medium` rotate through Grok 4.6, `@large` through 4.7. `@xlarge` currently prefers Opus, then Astra, then Grok via ordered fallback. `@xsmall` has Flash 3.8 and no Grok. Editing the commented examples in `default_config.yml` changes none of this. |
| Plugin `src/sase_research_artifacts/xprompts/research_swarm.md:34–85,112–115,152–154,177–183,227–228` | `grok` already defaults false. `gemini` defaults false, with Neon XHigh when requested. Codex and Claude default true. Lead, linker and planner independently default to `@xlarge`. The researcher list drives the lead's waits. |
| Chezmoi `home/dot_config/sase/sase.yml:201–208,254–255,277–291` | `rsa` forces both `grok=true` and `lead_model=claude-fable-5`. Changing only the plugin would leave both pins intact. `repr` and `work` spell `@xlarge`. Two custom aliases, `astra_or_grok` and `opus_or_grok`, still have Grok tails, but these are absent from the swarm defaults. Preserve them as explicit choices or retire them separately after checking callers. |
| Plugin `src/sase_research_artifacts/default_config.yml:1–14` | `@image` independently rotates through Grok. Bryan's `rsa` pins Codex for images, so a test of that snippet alone misses this route. `diagrams=true` can also create the image segment. |

**Observed on this host.** The effective alias map had no built-in overrides or short-name collisions. Claude was hard-disabled at inspection. In that state the existing researcher filter omits Claude, while the direct Fable lead remains pinned. With Claude still disabled, both proposed pools choose Gemini if available. That concentrates the researcher, lead and linker on one quota. It also leaves two independent research voices, Codex and Gemini. Do not silently enable another researcher to replace Grok.

## Exact selectors I would try

These are working overrides for today's **long** built-in keys under `llm_provider.model_aliases.builtin`. Merge with existing config. Each value becomes the corresponding `aliases.<short>.target` in the final SASE manifest once the rename and model-access checks are ready.

```yaml
xsmall: "claude/claude-haiku-5-5@xhigh | codex/gpt-6-luna@medium | agy/gemini-4-hydrogen-xhigh | muse/muse-spark-1.3-contributor@medium"
small: "claude/sonnet@high | codex/gpt-6-luna@high | agy/gemini-4-neon-low | muse/muse-spark-1.3-contributor@high"
medium: "claude/sonnet@xhigh | codex/gpt-6-luna@xhigh | agy/gemini-4-neon-medium | muse/muse-spark-1.3-contributor@xhigh"
large: "claude/opus@high | codex/gpt-6.3-astra@xhigh | agy/gemini-4-neon-high"
xlarge: "(claude/opus@xhigh | agy/gemini-4-neon-xhigh) || codex/gpt-6.3-astra@xhigh"
```

The new mapping in ascending order is `xsmall → @xs`, `small → @s`, `medium → @m`, `large → @l`, `xlarge → @xl`. Keep the unrelated Claude, Codex and Muse members unchanged. With equal eligibility and no priority override, Gemini gets 1 in 4 primary picks for each of XS, S and M, 1 in 3 for L, and 1 in 2 for XL. Previously XL could run entirely on Opus. Those shares describe launches only. Quota consumption and quality require separate measurement. The Muse Contributor data-use warning remains relevant at the three smallest sizes.

**Plugin change.** Merge these entries under `llm_provider.model_aliases.custom`, retaining `audio` and the existing bucket. Keep `xxl` out of SASE's built-ins and size enumeration.

```yaml
xxl:
  model: "(claude/claude-fable-5@xhigh | agy/gemini-4-carbon-high) || codex/gpt-6.3-astra@xhigh"
  description: "Research lead that reconciles independent findings and recommends a solution."
  bucket: researchers
image:
  model: "codex/gpt-6.3-astra@xhigh | agy/gemini-4-neon-xhigh"
  description: "Research-swarm infographic and image-generation agent."
  bucket: researchers
```

**Chezmoi change.** After the plugin exposes `@xxl`, use this under `ace.snippets`. It preserves the two existing Codex pins, image behavior, Gemini opt-in and input tabstop.

```yaml
rsa: |-
  #research_swarm(lead_model=@xxl,gemini=true,image=true,image_model=codex/gpt-6.3-astra,codex_model=codex/gpt-6.3-astra):: $1
```

### Adjustments to the request

1. **Keep a concrete Codex last resort on both pools.** This preserves Codex-only installations and recovery if both providers are hard-disabled. Healthy rotation is still strictly two-way. A fallback of `|| @xl` inside `@xxl` would nest selectors and fails resolution. Use the parentheses shown. A tail covers unavailability at selection, without promising a retry after a failed model call.
2. **Use Hydrogen XHigh for XS.** The four Neon variants fit XL through S exactly. Under `decisions:size-alias-effort-ladder`, primary pool members descend one rung per appearance and fallback tails consume none. This keeps Astra at XHigh on L while retaining it as an emergency option on XL. `agy models` on this account omitted Flash 3.8. [Google's current availability table](https://antigravity.google/docs/models/) lists Flash 3.8 as Enterprise-only and Hydrogen on every plan. That contradicts the manifest comment at lines 27–33. Hydrogen gives tiny jobs a different model with its own first rung. Also correct the Hydrogen advisory, review the provider's separate `large` and `small` tier defaults and replace obsolete Flash advice in the plugin. Retain explicit Flash access for accounts that have it.
3. **Opt into premium consolidation through `rsa` first.** Ship `@xxl` in the plugin. Keep the generic `#research_swarm` lead at the standard top alias for now. [Claude Code documents](https://code.claude.com/docs/en/model-config#fable-and-usage-credits) that some seats can incur usage credits without a prompt in print mode. Bryan already requests the exact Fable 5 ID, so preserve it instead of using a floating `fable` spelling. If the plugin's audience explicitly accepts that cost and has access, change just `lead_model.default` to `"@xxl"` and drop the redundant snippet argument. Leave `linker_model` and `plan_model` at `"@xl"` after migration.
4. **Make the rename independent of the provider rollout.** This lets you undo a poor routing choice with a config edit while leaving saved prompts and escalation history intact. For an immediate typing shortcut, a custom `xl` with `model: "@xlarge"` and a description works today. Keep long keys authoritative until the coordinated cutover below.

## Model access and operating limits

I checked `agy --version` (1.5.32), `agy models`, `agy usage` and the adapter. The signed-in CLI listed Neon `xhigh/high/medium/low` and Carbon `high/medium/low`. There was no Carbon XHigh. [Google describes Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) as a frequent coding and reasoning choice and Carbon as aimed at harder long-running work. This makes the proposed split a reasonable experiment. It says little about citation quality or independent judgment on Bryan's actual research. A model from the same provider as a researcher may repeat that researcher's errors.

- **Register Carbon.** Add the three explicit slugs to `providers.agy.models` in `models.yml`, short display names such as `carbon4h/m/l` and accurate plan advisories. Include them in adapter and picker tests. The manifest already includes Neon, Hydrogen, Fable 5 and both Grok models. An explicit `agy/...` route can reach the adapter even when the bare model is missing from discovery. A green config schema check alone says little about actual access.
- **Respect the adapter.** The installed CLI supports `--effort`. SASE's `_agy_provider.py` and `_agy_invocation.py:206–215` still expose no separate effort support. Use the exact variant and no appended `@effort`. `config.py:94–122` currently treats alias-derived and default effort as best-effort. I observed `reasoning_effort=xhigh` even for Neon Low with the home default, and the adapter skipped that default. Read the actual slug when measuring. Explicit `%e:high` or `%m:@xl@medium` can instead raise on the Gemini turn of a pool. Before general release, reject incompatible explicit overrides on mixed pools before consuming a slot, with a suggestion to select a concrete variant. Keep direct provider semantics. A future adapter supporting `--effort` needs its own tested conflict rule for slug versus flag.
- **Plan for one Gemini budget.** [Antigravity plans](https://antigravity.google/docs/plans/) and [quota reporting](https://antigravity.google/docs/cli/commands/usage/) describe shared limits. The CLI showed one Gemini group with five-hour and weekly windows. Monitor both. A recognized quota error can hard-disable `agy` across the machine (`_agy_provider.py:177–199` and `default_config.yml:2115–2132`). Changing from Neon to Carbon does not create new headroom.
- **Gate the shared defaults on usable models.** `_registry_availability.py:64–82` checks provider registration, visibility and executable availability. `provider_enabled("hard")` in the macro checks disable state. Neither proves entitlement. A Free or Plus user with `agy` installed can be selected for an unavailable Neon or Carbon. For the pilot, confirm the exact IDs on each launch host. Before broad rollout, use an explicit configured allowlist or a refreshed, account-specific `agy models` snapshot outside the launch hot path. For automatic paid routes, exclude missing or unconfirmed models, show why, and use another eligible member. Keep direct requests explicit. Test unknown, stale, empty and changed accounts. Avoid login probes on every completion. If that work is deferred, keep premium Gemini routes in verified home overrides and provide shared, Grok-free defaults using broadly available members.

## What the dry runs established

I used SASE source `d23181f929a3`, linked core `4d19cad6a719` (the CI revision), plugin `20eb88780c6b` and chezmoi `27fe06bf6cfc`. I ran the source with the installed SASE interpreter and `sase-core-rs` 0.46.8, matching the linked workspace version. The local development environment could not import its native extension. The published dependency in this checkout is still 0.44.2. These were isolated parser, policy, selection and template experiments with temporary state, synthetic prompts and in-memory config. No inference or billing test was performed.

| Probe | Result and implication |
| --- | --- |
| Load the edited selectors under the current five keys and call `validate_manifest_policy` | Passed. Repeating Neon XHigh on all four also passed. `model_policy.py` skips effort descent for providers without a separate effort. Assert the exact Neon sequence and the XS family explicitly. |
| Validate the proposed plugin config against the SASE schema, then extract directives and call `resolve_launch_selection` with custom short names forwarding to long names | All five short forms and `@xxl` parsed. Four successive selections gave Opus, Neon, Opus, Neon for XL and Fable, Carbon, Fable, Carbon for XXL. Peeks did not spend slots. |
| Hard-disable Claude, hard-disable `agy`, then disable both in controlled routing contexts | Gemini only, Claude only, then Astra only, respectively. With both primaries soft-disabled they still rotated. Priority can also change participation. `load_balancing.py:478–605` explains the difference. |
| Expand the installed swarm template using the proposed named arguments | Six segments with eligible Claude, five with Claude hard-disabled, four with both Claude and `agy` hard-disabled. The lead waited only for present researchers. `grok=true` restored a seventh segment and its wait in the fully enabled case. The image and linker dependencies survived. |
| Compare forwarding with canonical identity | Alternating long and short spellings shared a pool cursor. But `build_alias_candidates` on a forwarding key saw only the current pick (`claude/opus`) while the owner exposed all three candidates with their efforts. An `xl=` launch override also missed a direct `@xlarge` request. Two independent custom aliases do not provide a safe migration. |
| Run core `capability_rank` on the proposed ladder | Fable at `@xxl` ranked at XL via `claude/claude-fable-*`. Carbon at `@xxl` was unranked. Adding exact `agy/gemini-4-carbon-high` to `escalation.top_models` ranked it at XL. Astra XHigh in L also counted as XL when present as the XL tail. An old `@xlarge` Grok run lost its rank without normalization. |
| Exercise the TUI snippet matcher with the actual home triggers | When Tab reaches `_try_expand_snippet`, `%m:@s` matched `#{project}` and `%m:@xs` matched “macro skill”. I tested the matcher in isolation. Protect model-token contexts and test Tab with and without a completion popup. Keep the bare snippets working. |

**Recovery policy matters.** Keep five capability rungs. Add the exact Carbon High entry alongside the Fable glob in the pilot's top-model list if both consolidators should satisfy the top floor. Otherwise a Carbon lead asking a question can be handed down to Neon. This setting affects every Carbon High invocation, so test direct and custom routes before making it global. Retaining the Astra tail preserves today's equal-concrete ranking for Astra on L and XL. Escalation uses available candidates and same-provider preference, so a last resort in ordinary selection can also be a recovery target. See `src/sase/agent/{escalation_facts,hijack/config}.py` and core `capability_rung/{rank,decision}.rs`, governed by `decisions:escalation-floors` and `decisions:below-floor-strands-escalate`.

## How to ship the rename safely

1. **Give core one mapping.** In `sase-core/crates/sase_core/src/model_route.rs:13–18,58–85` public alias names currently reuse `PhaseSizeWire::NAMES`. The binding returned `{size: xlarge, alias: @xlarge}` and rejected `@xl`. Preserve all work-size wire values, validation and plan syntax. Expose a Rust-owned mapping and canonicalization function for model contexts via `crates/sase_core_py/src/provider_policy/`. Prefer an additive API for mixed-version consumers. Test every input, old and new, and reject `xxl` as a size. Update the source pin through the linked-repo finalizer. Release automation owns the published wheel pin. See `decisions:rust-core-required` and `docs/contribute/rust-backend.md`.
2. **Normalize at input and lookup boundaries.** Ship exactly five built-ins. Treat old spellings as temporary input synonyms using SASE's required `sunset` flag process (`sase flag new`, both-state tests, removal criteria). Normalize both sides of overrides, references, cycles, ladders, floors, lineage and history queries. Preserve raw historical data. Migrate `llm_override.json` and `llm_lb.json` keys through the existing loaders, respecting fingerprints and expiry. Warn on conflicting old/new settings. Detect existing short custom aliases before cutover because custom values win today's merge. Avoid silently hijacking a user's `@s`. Block ambiguous migration with a targeted diagnostic. Drop old input support after dependent plugins, config and queued work have migrated. Keep historical interpretation.
3. **Update consumers together.** Align `model_alias_policy.py`, `model_policy.py`, `models.yml`, `model_launch_settings.py`, config schema, doctor, shell completion (`completion/candidates/catalog_build.py`), macro validity, Launch Control and editor shortcuts. Keep the size-to-model boundary in `core/model_route_facade.py` and `bead/work_prompt.py`. Set default and ordinary land to `@l` and big land to `@xl`. Keep floors at equivalent levels and change both the full escalation ladder and the two-rung hijack ladder, including fallback constants. Cover `%model(l=...)` and resume paths. Update plugin defaults and `research_plan.md` examples only once the plugin's SASE minimum supports the new spelling. Migrate `repr` and `work`, remove pilot overrides once defaults match, and regenerate the provider/config tables.
4. **Protect release behavior.** Replace the “ordered xlarge” and “only xsmall has agy” assumptions in `tests/llm_provider/test_load_balanced_alias_defaults.py`. Exercise real defaults alongside the frozen fixture, policy order, advisory metadata, old reservations, alias history, same-provider recovery, exact effort overlays, no eligible providers and old/new config collisions. In the plugin cover `test_default_config.py`, `test_macro_loading.py` and wheel packaging. Check both plain `image=true` and `rsa`, explicit overrides, planner and linker waits, and Grok opt-in. Run each affected repo's guarded checks.

## Recommended solution

**Start with the verified account.** Register Carbon, ship the plugin aliases, remove Grok from `@image`, update `rsa`, then apply the long-key overrides above. Keep `@xxl` specific to research. Record the actual chosen slug, failed launches, rework, completion time and Gemini quota changes through a full weekly window. Compare a small matched set of prior, unrelated research prompts with each lead pinned and review them blind for missing evidence, incorrect citations and useful decisions. Treat equal rotation as an experiment. If a provider fails or quality drops, pin the working lead, temporarily override the affected built-ins to Claude or Codex and preserve the Grok opt-in.

**Then ship the five short names as a coordinated migration.** Promote the Gemini pools to shared defaults once lower-tier access and explicit effort handling are safe. This sequence delivers the subscription benefit immediately, keeps a working recovery path and leaves the later init task with one stable set of five keys.
