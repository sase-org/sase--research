---
title: Allow large and xlarge tales when asked
description: How to let a tale select a large or xlarge coder, and an explicit model, without turning the tale into another planning handoff.
---

# Allow large and xlarge tales when asked

**Question.** `^allow-l-and-xl-tales` asks SASE to accept `size: large` or `size: xlarge` on a tale when Bryan asks for it, and, as of this morning, to let a tale name its coder model the way an epic phase does. The note's example is an Opus (`xlarge`) planner whose approved tale launches an Opus coder.

**Recommendation.** Do both, and keep them as two different knobs. Accept `large` and `xlarge` as real tale sizes that select `@large` or `@xlarge` and still implement the approved plan. Honor the tale `model` field that the schema already stores and the router currently drops. Leave `#plan`, commit expectation, and the "one coder implements this plan" shape alone. Gate the new sizes and the explicit model with the same planner rule phases already use: set them only when the user's prompt asked. No feature flag, no quote-gated schema field, no new global config.

## What the task is asking

From `~/bob/sase.md`, task `^allow-l-and-xl-tales` (created 2026-12-17, still in Next):

- Start allowing tales to have a size of `large` or `xlarge` if Bryan asks for it.
- Also allow a tale to name the model explicitly, the way epic phases do (added 2026-12-18).
- The example: an Opus (`xlarge`) agent writes a plan that launches an Opus coder.

The phrase "if I ask for it" is the product policy. It is a request that the default stay where it is, and that a planner be able to comply when the prompt asks for a stronger coder. It is not a request for a new confirmation field.

## What happens today

SASE has one size scale for epic phases, task beads, and tale plans: `xsmall`, `small`, `medium`, `large`, `xlarge`. `sase/memory/sase_sizes.md` gives that scale two jobs. Size picks the default work model through `@<size>`. Size also decides whether the worker plans before it implements. Only `large` and `xlarge` receive `#plan`. An explicit `model` is supposed to win over size-derived routing. The same note then forbids the top two sizes on tales: a tale is single-agent direct implementation, so `large` and `xlarge` "belong in an epic." The init template `src/sase/main/init_memory/templates/memory-sase-sizes.template.md` and the plan skill `src/sase/macros/skills/sase_plan.md` repeat the three-value tale rule. The skill also says authoring a tale is itself `large` work and authoring an epic is `xlarge` work. That sentence is about the planner's own effort, not about the tale's `size` field.

The authoritative check is in sase-core, `crates/sase_core/src/plan/validate.rs` (`validate_tale_size`, `is_tale_size`). Authoring and archived validation reject `large` and `xlarge` with `tale-size-invalid` and the message that the work belongs in an epic plan. Launch validation accepts those two values only by rewriting them to `medium` and warning. A missing tale size is an authoring error and a launch-time default of `medium`. Python mirrors that in `tests/test_plan_validate.py` (`test_facade_rejects_over_sized_tales_in_authoring_mode`, `test_legacy_over_sized_tale_is_normalized_for_launch`). `decisions:rust-core-required` applies: this rule is core backend behavior. A Python-only change would drift from the binding.

The coder route is already size-shaped for all five values, and then the validator erases two of them before the route can see them.

- `src/sase/tale_followup_routing.py` calls `phase_model_directive_value(None, size=plan.size)`. The `None` is the bug for the model subtask. The size argument would map `large` to `@large` and `xlarge` to `@xlarge` if launch validation stopped rewriting them.
- `src/sase/bead/work_prompt.py` `phase_requires_plan` is what injects `#plan`. Tale coder launch does not call it. A tale coder implements the approved plan. Widening the allowed sizes does not, by itself, make the coder plan again.
- `docs/reference/macros/directive-composition.md` and `docs/reference/providers/models.md` already say an accepted tale with no chosen model routes to `@xsmall` through `@xlarge`, and that a sizeless tale uses `@medium`. `docs/reference/work-units/plan-format.md` says the opposite: `large` and `xlarge` are invalid and launch mode normalizes them to `medium`. The Agents tab Size row (`docs/reference/tui/agents-tab-panels.md`, `docs/reference/tui/agents-main-deck.md`) renders an over-sized tale as a defaulted `medium` chip. The launch docs describe the router. The authoring docs describe the validator that runs first. Today the validator wins, so a tale can never actually arrive at `@large` or `@xlarge`.

The model subtask is half built.

- Tale frontmatter already has optional `model`, described in the Rust schema as "Model for the tale's coder follow-up." `validate_model_value` accepts any string without control characters, so `model: "@xlarge"` and `model: claude/opus@xhigh` both validate.
- `src/sase/main/plan_explain.py` already tells a tale author to set `model` only when the user's prompt requested one. The plan skill never mentions the field, so an agent that follows the skill and not `--explain` will not set it.
- Nothing in the follow-up path reads `plan.model`. Epic phases do: `phase_model_directive_value(assignment.model, size=...)` lets the phase model win, and `#plan` still depends only on size. Epic top-level `model` is the land agent (`src/sase/bead/epic_from_plan.py`), which is a different role.

What does win for a tale coder, in order, from `src/sase/axe/run_agent_exec_plan_accept.py` and `run_agent_exec_plan_accept_models.py`:

1. A `%model` directive inside the approval-time extra coder prompt.
2. The approval picker's `coder_model`, unless it is the `worker` sentinel, which means "use the size route."
3. The size alias, after launch validation has already folded `large` and `xlarge` down to `medium`.

Under `%auto` there is no picker. The planner cannot record "use Opus" in a way the coder launch will honor. The human can still pick Opus on a manual gate. That covers a one-off review and misses the example, which is a plan that launches the coder by itself.

The shipped pools, from the generated table in `docs/reference/providers/models.md`, are why "Opus" and "`xlarge`" are not the same word:

| Alias | Who actually runs |
| --- | --- |
| `@medium` | Sonnet, Luna, Hydrogen, Grok 4.6, and Muse Contributor, all at `xhigh`. This is the strongest coder a legal tale can select today. |
| `@large` | Opus at `high`, Astra at `xhigh`, Neon high. |
| `@xlarge` | Opus at `xhigh` or Neon at `xhigh`, rotating, with Astra at `xhigh` as last resort. |

`decisions:size-alias-effort-ladder` is why those are pools. A size alias is supposed to survive one provider being down. A concrete `claude/opus@xhigh` does not.

Two nearby floors are easy to confuse with this task and should stay put.

- `escalation.floors.tale_plan` defaults to `@large`. That is the minimum model for the agent who proposes a tale, not the coder.
- The plan skill's "authoring a tale is `large` work" is the same kind of sentence. A planner running at `@xlarge` must not copy its own size onto the tale.

No decision record owns the tale-size ban. The decisions roster has `size-alias-effort-ladder` and `rust-core-required`, which govern how a size becomes a model and where the validator lives. The ban itself is reference memory plus the Rust check.

A workspace search found no authored `size: large` or `size: xlarge` tale. I did not census the plans sidecar. The migration risk is limited to any tale whose frontmatter already says `large` or `xlarge`: launch mode currently runs it as `medium`, and the change below runs it at the size it names. Sizeless tales stay `medium`.

## Critique

The request is a good idea. The current ban answers a different question than the one Bryan is asking.

The ban is trying to keep "this worker must plan first" and "this work needs several agents" from being expressed as a tale. That concern is real, and it is already implemented in the place that matters: tale approval launches one coder, and that coder does not get `#plan`. Forbidding the size was a second, coarser lock on the model dial. The cost is the example in the note. A strong planner cannot hand a strong coder a single plan. The workarounds are both worse than the feature:

- Pick the coder in the approval dialog. Works once, by hand. `%auto` never shows the dialog, so the user's request dies at propose time.
- Write a one-phase epic whose phase is `medium` or smaller and set `phases[].model`. That does launch an explicit model, and it also creates phase beads and a land agent for work that is still one coder. A `large` phase would plan again instead of implementing, so the epic workaround only works when the phase stays in the direct-implementation sizes and then overrides the model. That is the tale shape, with extra machinery.

Taking the task title literally, and only widening the size enum, is also incomplete. `size: xlarge` selects the xlarge pool. It does not pin Opus. Neon at `xhigh` is an equally eligible primary, and Astra is the last resort. The morning subtask is the knob that means "this model." The schema already grew that knob and the launch path never connected it. Shipping the size change alone leaves "use Opus" unrecordable. Shipping the model change alone leaves "make this tale xlarge" as a field the skill does not mention, and it leaves the launch docs describing a route the validator deletes.

I would not drop the size ban and stop there, and I would not keep the ban and only wire `model`. The two fields answer the two ways the note is worded.

What I would not do:

- A feature flag. `sase/memory/sase_flags.md` is for behavior that reaches users before it is ready, or for a deprecated branch that must stay reachable. This is a relaxation of a validator. The off branch would re-break the request. Per-tale `size` and `model` are already the choice. A flag would also make the skill and the validator disagree depending on config.
- A `requested:` quote, copied from memory decisions. Phase models are not quote-gated. The user's "if I ask" is the same rule the phase docs already state in prose. A new required quote makes a legal tale harder to author than a legal phase, which is the opposite of the example.
- A global "tale coder model" setting. The ask is per request. A permanent default would change every tale.
- Injecting `#plan` on a large tale so that tale size means the same thing as phase size. The tale is the plan. A second planning handoff throws away the approval that just happened.
- Letting a large tale skip the commit expectation the way a large phase does. Large phases skip it because they propose another plan. A large tale's coder still implements.

The idea is good because the model dial and the workflow dial got tied together, and the user wants the model dial. It is a bad idea only if `large` on a tale starts meaning "plan again" or "this should have been an epic." Those meanings should stay guidance for work that actually needs more than one agent, and they should stop being a validation error on the size field.

## Requirement adjustments

These are changes to the task as written. Each one is load-bearing.

1. **`large` and `xlarge` on a tale select the coder pool and nothing else.** The coder still implements the approved plan, still gets the tale's `expect_commit` (default true), and still does not receive `#plan`. "Work that large belongs in an epic" stays as authoring guidance for work that needs more than one agent. It stops being a schema error.

2. **Opus and `xlarge` stay different.** When the user names a size (`large`, `xlarge`), set `size` and omit `model`, so `decisions:size-alias-effort-ladder` still applies and the coder stays on a multi-provider pool. When the user names one model and means that model only, set `model` to that slug and leave `size` as the size of the work. The note's "Opus (xlarge)" should be read as `size: xlarge`, which is the pool whose primaries include Opus at `xhigh`. Say so in the plan body if it matters that Neon can also run. Set `model: claude/opus@xhigh` only when the prompt excludes the rest of the pool.

3. **The model field is a wiring fix, not a new field.** Tale `model` already validates and is already documented as the coder follow-up. The plan skill, the follow-up router, the approval default, and `directive-composition.md` have to catch up to the schema. Precedence becomes: extra-prompt `%model`, then the approval picker, then authored `model`, then `@<size>`. The picker's follow-up-default / `worker` sentinel uses authored `model` when it is present and the size alias otherwise. An explicit model does not change size and does not change `#plan`, matching phases.

4. **"If I ask" lives in the planner instructions.** `sase_sizes.md` and `sase_plan.md` should say: set a tale `size` above `medium`, or set tale `model`, only when the user's prompt asked for that size or that model. Do not copy the planner's own alias onto the tale. The planner being `@xlarge` is not a request for an `@xlarge` coder. Do not add a schema flag or a quote field to enforce this.

5. **Launch mode stops rewriting `large` and `xlarge` to `medium`.** Once those sizes are legal, the rewrite is a behavior change for any existing tale that already carries them, not a compatibility shim worth keeping. Missing size stays a launch-time `medium`. I found no such tales in this checkout; the plans sidecar was not censused.

6. **The Size chip must show the size that will launch, and the follow-up label must show the model that will launch.** Today both surfaces hide an over-sized tale as medium, and neither shows tale `model`. After the change, an authored `xlarge` renders as `xlarge`. A `medium` tale with `model: "@xlarge"` must not look like a medium-pool coder. The approval dialog already computes its default through `validated_tale_followup_model_directive`, so fixing that function fixes the dialog. The Agents tab Size row should also show the model when one is set, the way a phase row already does, so the chip and the coder agree before approval.

## Recommended solution

One change in sase-core, one change in the Python route, then the copies of the rule that agents and the TUI actually read.

### Validator

In `crates/sase_core/src/plan/validate.rs`:

- Treat `large` and `xlarge` as legal tale sizes in authoring, launch, and archived modes.
- Delete the launch-mode branch that rewrites those two values to `medium`.
- Keep the missing-size behavior: authoring error, launch warning plus `medium`.
- Change `TALE_SIZE_FIELD_TYPE` to the same five-value union phases use, and rewrite `TALE_SIZE_DESCRIPTION` so it points at `sase_sizes.md` and says a tale size selects the coder alias only.
- Leave `ValidatedPlanWire` and `PLAN_WIRE_SCHEMA_VERSION` alone. `size` is already an optional string. This is not a wire break.
- Update the Rust tests around `tale_size_is_required_strict_and_normalized` so authoring accepts both sizes and launch returns them unchanged.

`sase-core-revision.txt` in the sase repo has to move to a core commit that contains that validator before the Python tests can pass. `docs/rust_backend.md` is the pin procedure.

### Coder route

In `src/sase/tale_followup_routing.py`, pass the validated plan model through:

```python
return phase_model_directive_value(plan.model, size=plan.size)
```

`phase_model_directive_value` already prefers a non-empty explicit model and otherwise returns `@<size>`. That one call fixes manual approval, `%auto`, `sase plan approve`, and the "Follow-up default" sentinel, because they all end in this function when no picker model and no extra-prompt `%model` are set. Do not call `phase_requires_plan` from the tale path.

Add tests:

- Authoring accepts `large` and `xlarge` and launch mode preserves them.
- A tale with `size: medium` and `model: "@xlarge"` routes to `@xlarge`.
- A tale with `size: xlarge` and no model routes to `@xlarge`.
- A tale with both set uses the model.
- A picker `coder_model` still beats the frontmatter model.
- An extra-prompt `%model` still beats the picker.
- The `worker` sentinel uses frontmatter model, then size.
- A `large` tale's coder prompt contains no `#plan`, and `expect_commit: false` still opts that coder out.
- A missing size still launches as `@medium`.

### Display

`src/sase/main/plan_show_render.py` (`_AUTHORED_TALE_SIZES`) and `src/sase/sdd/_plan_display_loading.py` treat any size outside `xsmall|small|medium` as a legacy default. Once the sizes are legal, an authored `large` or `xlarge` is `size_defaulted = false`. Keep the defaulted marker for a missing size that launch mode filled in as `medium`.

Show tale `model` on the Size row when it is set, next to the chip. Phase rows already append `· model <value>` in `src/sase/sdd/_plan_display_rendering.py`. Tale rows should do the same so a medium-sized tale with an explicit model is not labeled as the medium pool.

### Instructions agents read

Update these together, or planners will keep refusing a request the validator now accepts:

- `sase/memory/sase_sizes.md`, through the memory-write path. State the two-knob rule and the "only when the user asked" rule. State that tale `large` / `xlarge` do not add `#plan`.
- `src/sase/main/init_memory/templates/memory-sase-sizes.template.md`, so new projects get the same note.
- `src/sase/macros/skills/sase_plan.md`, and the generated-skill deploy that note's memory describes. Add the model rule next to the size rule. Repeat that the planner's own size is not the tale's size.
- `src/sase/main/plan_explain.py` (`TALE_PLAN_EXPLANATION`) so `sase plan validate --explain` matches.
- Docs that currently contradict each other: `docs/reference/work-units/plan-format.md` (allow the sizes; say model wins; say `#plan` stays a phase/task behavior), `docs/reference/macros/directive-composition.md` (insert authored `model` between the picker and the size alias), `docs/reference/providers/models.md` (the five-alias sentence can stay; add the frontmatter-model precedence), and the two Agents-tab pages that describe the defaulted medium chip.

`tests/main/test_init_skills_sources.py` pins the skill sentence `Tale frontmatter must declare size: xsmall | small | medium`. That assertion changes with the skill.

### What a planner should write

For the note's example, with the planner already launched as Opus at `xlarge` and the prompt asking for an Opus-class coder:

```yaml
---
tier: tale
title: …
goal: …
size: xlarge
---
```

No `model` line. The coder resolves to `@xlarge`, which is Opus at `xhigh` or Neon at `xhigh`, then Astra. The coder implements the plan and is expected to commit.

For "use Opus, not the pool":

```yaml
size: medium
model: claude/opus@xhigh
```

`medium` here is whatever size the work actually is. The model wins.

For an ordinary tale the user did not ask to enlarge: `size: small` or `size: medium`, no `model`. That remains the default, and it remains what the skill should reach for.

## Limits

I read the validator, the follow-up router, the approval precedence, the size memory, the plan skill, and the docs those pieces disagree with. I did not execute the validator or the test suite. I did not inventory tales outside this checkout, so a tale that already says `size: large` and is waiting in the plans sidecar would change from `@medium` to `@large` when this lands. I did not read other reports from this swarm.
