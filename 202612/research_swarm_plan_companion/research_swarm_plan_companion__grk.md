---
create_time: 2026-12-05 12:36:00
updated_time: 2026-12-05 12:36:00
status: draft
---

# Add `plan=true` to `#research_swarm`

> **Research query:** What is the best way to add a `research.<id>.plan` agent and a `plan=true` input to `#research_swarm`, given the `^plans-in-research-swarms` task and the current manual `#plan %m:@xlarge %w:research.<id>.final` follow-up? Is that a good idea, and which requirements should change?

## Bottom line

**Yes, add an opt-in `plan=true` companion.** It encodes a follow-up Bryan already types constantly. The wait-directive research counted that about one in five of his Oct–Nov 2026 prompts carried `%wait`, and nine in ten of those waits were “plan once that research lands.” The swarm already has this shape for image, linker, and audio. A planner belongs in the same pattern.

**Do not copy the manual follow-up prompt verbatim.** The clip’s “I agree with all of the requirements recommended in that research file” is a human endorsement after reading the report. Baking that sentence into a launch-time companion pretends the report has already been accepted. The planner should treat the lead’s recommended solution as the **default**, encode disagreements as plan decisions, and leave agreement to the existing plan-approval gate.

**Wait on `research.<id>.final` only.** That matches the 2026-12-05 clip, even though that swarm also set `image=true`. It lets planning overlap with infographic, diagrams, and audio. Waiting on `.linker` matches an older habit and delays the planner for publication polish the linker is forbidden to change.

**Keep `plan=false` by default.** Research is often exploratory. An `@xlarge` planner and a plan gate on every swarm would be the wrong default.

Recommended shape: a `%if(should_run={{ plan }})` clan member in `sase-research-artifacts`, modeled on `.image` / `.linker` / `.audio`, that parks on the lead, reads the lead’s registered report through `wait.artifacts` + `sase artifact read`, and ends with `#plan`. No fork, no `%auto`, no write into the research sidecar.

## What the task is automating

The `^plans-in-research-swarms` task in `~/bob/sase.md` points at two clips from the same morning.

The research launch:

```text
+bob-cli
#research_swarm(lead_model=claude-fable-5,gemini=true,grok=true,muse=true,image=true,image_model=gpt-6-astra,codex_model=gpt-6-astra)::
I want to add support for "album subtracks".
...
```

The later planning launch:

```text
+bob-cli I want to add support for "album subtracks". Can you help me implement this?

- See the ^album-subtracks task ...
- Review the <research>__final.md file ... I agree with all of the requirements
  recommended in that research file (except for any sase memory file changes ...)
- #beau

#plan %m:@xlarge %w:research.7r.final
```

Three facts in that follow-up matter more than the album-subtracks topic:

1. The planner is a **new agent**, not a fork of the lead.
2. It waits on **`.final`**, not `.linker`, even though that swarm requested an infographic (and therefore a linker).
3. The human sentence “I agree with all of the requirements” is doing work the plan-approval gate should do.

The feature request is: stop requiring that second prompt. Launch the planner as `research.<id>.plan` when the swarm is created, gated by `plan=true`.

## Current machinery

`#research_swarm` lives in the `sase-research-artifacts` plugin (`xprompts/research_swarm.md`), not in sase core. Package defaults no longer ship this macro.

Today the swarm can launch up to **nine** agents: five per-provider researchers, `.final`, optional `.image`, optional `.linker`, optional `.audio`. Optional companions are dropped with static `%if(should_run=...)` so a default dispatch is still three segments (codex + claude + lead). Every launched segment authors `%q(1.5x, w=0.25)`.

Wait graph today:

- Researchers wait only on the optional inbound `wait=` argument.
- `.final` waits on every surviving researcher.
- `.image` and `.audio` wait on `.final` and **fork** the lead.
- `.linker` waits on `.final`, plus `.image` and `.audio` when those segments run, and does **not** fork. It is an editor: it must not add claims.

Handoff for reports is already artifact-native. `#research` registers `research:<repo-relative-path>` with no `--move`. The lead and linker consume `wait.artifacts`, not chat transcripts. That same loop is the right way for a planner to find `__final.md` or `<name>.md`.

Planning itself is already a host-owned pipeline (`decisions:single-turn-agents`, `handoffs-end-through-host-completion`, `gates-never-block`):

- `#plan` expands to “use `/sase_plan`, validate, `sase plan propose`, make no file changes.”
- Propose stages a processless `--plan` gate turn. The planner’s provider turn ends.
- Human review (or `%auto` covering that tier) launches a tale coder or epic follow-up.
- `sase artifact read` this turn is how SASE derives the plan’s links. `derives-from` already lists `plan` and `research` as recommended endpoint kinds.

Plans and research are **different sidecars**. The research README’s job is “keeping exploratory findings and generated media separate from implementation plans.” A planner that writes `sase_plan_*.md` and proposes it is doing the right thing. A planner that writes into the research checkout is not.

## Critique: is this a good idea?

**Yes, as opt-in automation of a mechanical second prompt.** The wait-directive consolidated report (`research:202612/the_wait_directive_record/the_wait_directive_record.md`) already treated “`#plan %m:@xlarge %w:research.<id>.linker`” as the dominant `%wait` use. Encoding that in the swarm is the same move as `image=true`: stop pasting a companion that has a stable contract.

It is a **bad** idea if any of these sneak in:

- **Default on.** Most research should not open a plan gate. Image, diagrams, audio, and linker are already opt-in for the same reason.
- **Pre-endorsing the report.** “I agree with all recommended requirements” belongs to a human who has read the file. At launch time the report does not exist. The approval gate is that endorsement.
- **Waiting on the linker by default.** Linker, image, and audio can run for a long time (TTS especially). The linker must not change claims, so the planner does not need `<name>.md` to know what to build. The motivating clip waits on `.final` with `image=true` already set.
- **Forking the lead.** `#fork` injects chat history and implies `%wait`. Image and audio do that because they continue the lead’s media job. A planner needs a fresh window, code exploration, and an audited `sase artifact read` of the report so the plan links to research. Dumping the lead’s entire research turn into the planner crowds that out. The clip does not fork.
- **Letting the lead plan.** `.final` is already the largest prompt in the macro. Mixing consolidation with `/sase_plan` would delay image/audio/linker, mix tribes of work, and still need a second context window after propose.
- **Auto-approving** with `%auto`. The value of `plan=true` is overlapping planning with publication, then reviewing research and plan together. `%auto` would start coding from unread research.

The honest cost of `plan=true` is that an `@xlarge` planner will run even when the research later says “do not do this.” That is acceptable **only** because the flag is opt-in and the planner can author a small tale that records the negative recommendation instead of inventing an implementation epic.

```mermaid
---
title: "When should plan=true be set?"
accTitle: "Decision rule for enabling the research swarm plan companion"
accDescr: "Leave plan off when research is exploratory. Launch a later planner if the report must be read first. Set plan=true only when the swarm is already meant to become implementation work."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Implement after this?**`"}}
  Q2{{"`**Commit at launch?**`"}}
  SKIP["`**plan=false**<br/>Research only`"]
  LATER["`**plan=false**<br/>Later #plan wait`"]
  ON["`**plan=true**<br/>Planner on .final`"]
  Q1 -->|No| SKIP
  Q1 -->|Yes| Q2
  Q2 -->|No| LATER
  Q2 -->|Yes| ON
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class Q1,Q2 decision
  class ON outcome
  class SKIP,LATER muted
```

_Set `plan=true` only when this swarm is already meant to become implementation work and you are willing to review the plan without a separate research-reading pause._

## Alternatives

| Approach | What it does | Verdict |
| --- | --- | --- |
| A. Opt-in swarm companion `plan=true` | Parks `research.<id>.plan` on `.final`, then `#plan` | **Do this.** Matches image/linker/audio. |
| B. User-authored second `---` segment | Already possible today | Worse UX; this task exists because that paste is the product. |
| C. Lead runs `#plan` after consolidating | One fewer agent | Mixes jobs, delays media, bloated lead prompt. |
| D. New `#research_then_plan` wrapper | Second macro around the swarm | Less discoverable than a flag on the macro people already type. |
| E. TUI / Artifacts action “Plan this report” | Human launches `#plan` from the published file | Excellent **later** affordance for `plan=false` swarms. Not a substitute for the launch-time flag. |
| F. Research-review gate before planning | New gate kind | Safer, slower, more mechanism than the clip asks for. The plan gate already reviews. |
| G. `sase plan approve --wait` on the coder | Planner starts blind; coder waits | Planning needs the report. The wait belongs on the planner, not the implementer. |

I would not pick C–G for v1. E is the right follow-up for exploratory swarms once A exists.

## Recommended design

Implement this entirely in `sase-research-artifacts`. No sase-core change. No feature flag. The wait, queue, clan, `%if`, `wait.artifacts`, `#plan`, and plan-approval contracts already exist.

### Inputs

Add to `#research_swarm`:

| Input | Type | Default | Role |
| --- | --- | --- | --- |
| `plan` | bool | `false` | Launch the planner companion. Does **not** imply linker, image, or audio. |
| `plan_model` | model | `@xlarge` | Matches the clip and `/sase_plan` (“authoring an epic plan is xlarge work”). |
| `plan_prompt` | text | `null` | Optional extra instructions appended to the planner. |

**Justified addition:** `plan_prompt` (the task did not name it). The album-subtracks follow-up carries task context and project-specific constraints. Without an escape hatch, `plan=true` is too rigid and people will keep pasting a second prompt.

Do **not** add `plan_after=linker` in v1. If someone wants the published file, they can keep using a manual `#plan %w:research.<id>.linker`. Revisit only if that remains common after `plan=true` lands.

### Agent identity

Honor the requested name `research.<id>.plan` via `%id(plan, clan=research.{@1})`, the same pattern as `%id(image, clan=research.{@1})`.

**Justified warning, not a rename unless you want one:** a planner that proposes becomes a `--plan` gate turn. The TUI will show `research.7s.plan--plan`. That is readable enough to keep `.plan`. If the doubled suffix bothers you, use `%id(planner, ...)` and keep the flag named `plan=true`. I would keep `.plan` to match `.image` / `.linker` / `.audio`.

### Segment

```text
%if(should_run={{ plan }}) %id(plan, clan=research.{@1}) %m:{{ plan_model }}
%wait:research.{@1}.final #_queue

You are the planning agent for this research swarm. ...
#_report_records
...
#plan
```

Rules for that body:

1. **Wait on `.final` only.** `for_epic` can stay at the default; the lead does not launch epics. Do not wait on `.image`, `.audio`, or `.linker`.
2. **Do not fork.**
3. **Do not `%auto`.**
4. **Reuse `_report_records`.** Identify exactly one `wait_name` of `research.{@1}.final` whose label starts with `research:`. Stop if missing or ambiguous. Read it with `sase artifact read` so the plan picks up a `read` / `derives-from` link.
5. **Restate the original `{{ prompt }}`** as the work to plan, plus optional `{{ plan_prompt }}`.
6. **Treat the report’s recommended solution as the default**, not as an approved spec. Disagreements become plan decisions. `/sase_questions` only when the answer changes tier, size, phase graph, or architecture (`/sase_plan` already says this).
7. **Memory-file changes** stay behind `/sase_memory_write` memory decisions unless the original prompt explicitly asked for them. The clip’s exception is already platform policy; restating it in the planner prompt is still worth it because the clip cares about it.
8. **If the report recommends against implementing**, or is too uncertain to split, author a small tale that records that outcome, or a plan decision. Do not invent an implementation epic.
9. **Do not edit the research repo.** Propose through `sase plan propose` into the plans sidecar.
10. **End with `#plan`** so the built-in part still supplies the skill/validate/propose contract.
11. **Same `#_queue` as every other member.**

```mermaid
---
title: "When does the plan agent start?"
accTitle: "Research swarm wait graph with an optional plan companion"
accDescr: "Researchers feed the lead. The plan agent waits only on the lead, so it runs beside the optional image and audio agents. The linker still waits for the lead and those companions before publishing."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TD
  R["`**Researchers**<br/>Independent reports`"]
  F["`**.final lead**<br/>Consolidated report`"]
  I["`**.image**<br/>Optional media`"]
  A["`**.audio**<br/>Optional media`"]
  L["`**.linker**<br/>Publishes name.md`"]
  P["`**.plan**<br/>Drafts the plan`"]
  G["`**Plan gate**<br/>Human reviews`"]
  R -->|"all complete"| F
  F --> I
  F --> A
  F -->|"always"| L
  I --> L
  A --> L
  F ==>|"wait only here"| P
  P --> G
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class R,F focus
  class P,G outcome
  class I,A,L muted
```

_The planner parks on the lead only, so it can draft while optional media and the linker still run. The linker always waits on the lead, and also on image and audio when those segments exist._

### Extract `#research/plan` in the same PR

**Justified extra.** Image and audio are reusable macros the swarm expands. The planner body will be long enough to deserve the same split: `#research/plan` holds the research-aware instructions; the swarm segment supplies `%id`, `%wait`, `#_queue`, `{{ prompt }}`, and trailing `#plan`.

That also preserves the `plan=false` world: `#research/plan %w:research.7r.final #plan` is the old follow-up without rewriting it each time.

If you want the smallest possible diff, inline the body in `research_swarm.md` like the linker and skip the extra macro. I would still extract it. `research_swarm.md` is already past 600 lines.

### Docs, config, tests

Update in the plugin:

- `docs/macros.md` input table, agent list, execution matrix (add a `plan` column or a footnote that `plan` is independent of linker).
- README “up to nine launched agents” → **ten**.
- `default_config.yml` `researchers` bucket description (add the optional planner) and the `research` tribe blurb (“durable reports instead of code changes” is no longer exact once a clan member proposes implementation work).
- `tests/test_macro_loading.py`:
  - `test_research_swarm_declares_typed_input` grows `plan`, `plan_model`, `plan_prompt`.
  - Default dispatch stays **3** segments.
  - `plan=true` adds a fourth (or a tenth at full fan-out).
  - Planner has `%wait:research.{@1}.final`, no `#fork`, contains `#plan`, reuses `_WAIT_ARTIFACTS_LOOP`.
  - Inbound swarm `wait=` still gates **researchers only**, not the planner (the planner waits on `.final`, which already waited on those researchers).
  - `plan=true` does not force a linker; lead still writes `<name>.md` when no media/linker.
- `test_default_config.py` assertions on the bucket/tribe strings.

Capacity: ten members × 0.25 weight = 2.5 units against the default `1.5x` budget. That still fits a typical `max_running_agents` of 5 (budget 7.5). No queue-policy change.

## Justified requirement adjustments

These differ from a literal reading of the task. Each is called out on purpose.

1. **`plan` defaults to `false`.** The task does not state a default. Matching image/audio/linker is the right one.
2. **Do not bake “I agree with all of the requirements.”** Replace with “recommended solution is the default; the plan gate is the endorsement.”
3. **Wait on `.final`, not `.linker`.** Matches the cited clip; overlaps with publication; linker is editorial. Older Oct–Nov waits on `.linker` were a habit from before this companion existed.
4. **No fork.** Matches the clip; preserves a clean planning context and artifact-read links.
5. **No `%auto`.** Human still reviews.
6. **Add `plan_model` (default `@xlarge`) and optional `plan_prompt`.** The clip hard-codes both the model and extra instructions.
7. **Do not imply the linker.** Planning does not need `<name>.md`.
8. **Do not write the plan into the research sidecar.** Split-companion layout (`split_plans_research_companion_layout_consolidated`) and the research README both exist so research and plans do not share a repo.
9. **Negative research gets a small tale or a decision, not a fake epic.**
10. **Extract `#research/plan`** so the manual follow-up stays one expansion after `plan=false` swarms.
11. **Keep the agent id `plan`.** Flag the `research.<id>.plan--plan` gate name; do not rename unless you dislike it.

## What not to do in this change

- **Do not implement the blocked “optional `wait` field for plan files” task** (`~/bob/sase.md`). That field would hold *implementers* until other agents or beads finish. Different problem. `sase plan approve --wait` already covers the coder-side case.
- **Do not fix research lineage derivation** in the same PR. `derive_research_swarm_lineage` still looks for `__a` / `__b` siblings, while live swarms write `__cdx`, `__cld`, `__grk`, `__mus`, `__gem`. The planner’s `sase artifact read` of the lead report is the link that matters for this feature. The stale `__a`/`__b` derivation is a real follow-up in sase core.
- **Do not put this in sase core or in home `sase.yml`.** The macro is a plugin resource. User overrides would drift from tests.
- **Do not have the planner read peer researcher drafts** unless the lead report is missing. The lead already merged them. Independence rules on researchers still apply; the planner is downstream of the lead, not a sixth researcher.

## Implementation sketch

Primary edit surface: linked `sase-research-artifacts`.

1. Add `plan` / `plan_model` / `plan_prompt` inputs next to `audio_edition` in `research_swarm.md`.
2. `{%- set run_plan = plan -%}` beside `run_linker`. `run_plan` must not feed `run_linker` or `lead_report`.
3. New trailing segment after audio (or beside it; order among post-lead companions does not matter because waits, not `---` order, sequence them). Audio currently last is fine; put plan last so full-fan-out tests can assert `segments[9]`.
4. Prompt body as above; local macro `_plan_body` or standalone `#research/plan`.
5. Docs + default_config + tests listed above.
6. No sase `just check` obligation unless you also change sase core (you should not). Plugin `sase tool run check`.

A first user-visible prompt:

```text
#research_swarm(plan=true, grok=true, gemini=true, muse=true, image=true)::
I want to add research.<id>.plan and plan=true to #research_swarm.
```

That should park `research.<n>.plan` until `.final` completes, then open an ordinary plan-approval gate. Image and linker continue in parallel.

## Risks

- **Unread research still produces a plan gate.** Mitigation: default off; planner may author a “do not implement” tale.
- **`research.<id>.plan--plan` naming.** Cosmetic.
- **Tribe copy is slightly wrong** until updated (“reports instead of code changes”).
- **A failed lead parks the planner forever**, same as image/linker, with the existing wait_checks notice. Correct fail-closed behavior (`decisions` wait research: success-only release).
- **Someone waiting on the whole clan** `research.<n>` will also wait for the planner (and its gate, if the session still counts the `--plan` member). Today almost nothing waits on the clan name; inbound `wait=` is researchers-only. Document it.
- **Segment-splitter regressions.** A 2026-11 report (`research:202611/research_swarm_missing_image_linker_agents.md`) showed how a broken fence in the lead swallowed image and linker `---` separators. Any new segment must keep the lead’s `{{ tree(...) }}` fence hygiene and add a test that `plan=true` still yields a distinct last segment.

## Recommended solution

Ship **`plan=true` as an opt-in `#research_swarm` companion in `sase-research-artifacts`**, named `research.<id>.plan`, waiting only on `research.<id>.final`, without fork or auto-approve, ending in `#plan`.

Give it `plan_model=@xlarge` and optional `plan_prompt`. Instruct it to `sase artifact read` the lead’s registered report, treat that report’s recommended solution as the default, keep memory edits behind memory decisions, and refuse to invent an implementation epic when the research says stop.

Extract **`#research/plan`** in the same change so the old two-step launch remains a one-liner when `plan=false`.

Leave the plan-approval gate as the human endorsement. That is the whole point of SASE planning, and it is a better endorsement than a sentence typed before the report exists.

## Sources

- Task `^plans-in-research-swarms` in `~/bob/sase.md` and clips `file/clip-20261205-072151-bob-cli`, `file/clip-20261205-072151-bob-cli-i-want-to-add-support-for-album`
- Plugin macro `sase-research-artifacts` `src/sase_research_artifacts/xprompts/research_swarm.md` and `docs/macros.md`
- Plugin tests `tests/test_macro_loading.py` (`test_research_swarm_has_nine_top_level_segments`, `test_research_swarm_wait_argument_gates_researchers_only`)
- `/sase_plan` skill; built-in `#plan` part in sase `default_config.yml`
- `docs/reference/macros/directive-launch.md` (named waits, `--plan` rows, `for_epic`)
- `docs/reference/macros/templating.md` (`wait.artifacts`, `agents["p--plan"].plan_file`)
- `docs/reference/artifact-links.md` (`derives-from` recommended kinds include plan and research)
- `sase artifact link relation show derives-from`
- `sase/memory/sase_sizes.md`
- Decisions `single-turn-agents`, `handoffs-end-through-host-completion`, `gates-never-block`, `helpers-return-roots-declare`
- `research:202612/the_wait_directive_record/the_wait_directive_record.md` (91% of `%wait` prompts were plan-after-research)
- `research:202611/research_swarm_missing_image_linker_agents.md` (companion segments lost to fence-aware splitting)
- Split companion layout report at repo root `split_plans_research_companion_layout_consolidated/`
- Research sidecar `README.md` (research stays separate from implementation plans)

### Diagrams in this report

| Figure | Reader question | Render check |
| --- | --- | --- |
| When should `plan=true` be set? | When is the launch-time flag the right choice? | `mmdc` 12.0.0 with the PDF-mirroring config, 517.853×538 px, fit 100% |
| When does the plan agent start? | Where does `.plan` sit in the wait graph? | same CLI, 615.133×674 px, fit 100% |

Scratch render files stayed under `/tmp/mmd.*`; only the fences above belong in the research checkout.
