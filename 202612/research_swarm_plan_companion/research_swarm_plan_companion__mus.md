# Plans in research swarms: `research.<id>.plan` and `plan=true`

_Research report · researcher `mus` · 2026-12-05_

> **Research query:** Add a `research.<id>.plan` agent and a `plan=true` input to
> `#research_swarm`, so a research swarm can automatically produce an implementation
> plan from its consolidated report instead of requiring a manual follow-up planning
> prompt. Critique the idea, adjust requirements where justified, and recommend a
> solution.

## Bottom line

- **Yes, do it, as an opt-in segment.** The manual two-step the request describes
  (swarm, then `#plan %m:@xlarge %w:research.7r.final` with the `rctxp` preamble) is
  real repeated workflow, and folding it into the swarm template is a small,
  well-isolated change: two new inputs plus one conditional segment in one file.
- **The change lives in the `sase-research-artifacts` plugin, not in sase core.**
  The file is `src/sase_research_artifacts/xprompts/research_swarm.md` in the
  `sase-research-artifacts` checkout (e.g.
  `/home/bryan/projects/github/sase-org/sase-research-artifacts/src/sase_research_artifacts/xprompts/research_swarm.md`).
  Nothing in `sase/sase_15/src` needs to change, except possibly the
  `sase-research-artifacts>=0.2.5` required-plugin floor in `sase/sase.yml` once the
  plugin releases the feature.
- **Recommended shape:** `plan: bool = false` plus `plan_model: model = null`
  (null resolves to `lead_model`). When true, emit one segment,
  `%id(plan, clan=research.{@1})`, waiting **only** on `research.{@1}.final`,
  which reads the final's registered report with `sase artifact read`, loads
  `/sase_plan`, authors/validates/proposes a plan, and finishes without waiting on
  its own proposal. `plan=true` must **not** imply the linker, must **not** take a
  tier parameter, and must **not** bake in the requester's one-off "no memory file
  changes" caveat.
- **Do not default it on.** Pure-research swarms are common, each plan agent is an
  `@xlarge`-class turn, and a proposed plan parks a plan-approval gate in front of
  the user. Surprise gates on a research command would be spam.

## How `#research_swarm` works today

The current template (read in full from the plugin checkout above) is a Jinja
multi-agent prompt with these moving parts:

- **Researchers.** Built from the `codex/claude/grok/muse/gemini` bools
  (`codex_model`, `claude_model`, `grok_model`, `muse_model`, `gemini_model`
  inputs), each filtered by `provider_enabled("hard")`. Each researcher segment is
  `%id(<short>, clan=research.{@1})` plus `#_queue` and ends with
  `{{ prompt }} #research(suffix=<short>)`, so each writes `<stem>__<short>.md`
  (`__cdx`, `__cld`, `__grk`, `__mus`, `__gem`) and registers it with
  `sase artifact create`. Researchers are told not to consult each other's
  reports; the lead synthesizes later.
- **Lead (`.final`).** `%id:research.{@1}.final %m:{{ lead_model }}`
  (`lead_model` defaults to `@xlarge`), waiting on every researcher. It
  identifies reports through the `#_report_records` launch-time list
  (`wait.artifacts` filtered to `research:` markdown labels), reads them with
  `sase artifact read` (never transcripts), does gap-filling research of its own,
  moves drafts into `<month>/<name>/`, and writes the consolidated report to
  `<name>__final.md` when a linker will run, else `<name>.md`. With no linker it
  does not register; with a linker it registers `__final.md` for the linker.
- **Conditional companions.** `run_visual = image or run_diagrams` gates the
  `.image` agent; `run_linker = linker or run_visual or audio` gates the
  `.linker` agent; `audio=true` gates the `.audio` agent. `image/diagrams/audio`
  each imply the linker; `linker=true` alone just splits publishing (`.final`
  writes `__final.md`, `.linker` publishes `.md`). Shared `_queue` helper applies
  the `runners`/`priority` budget to every member.
- **`#research(suffix=…)`** is the per-report writer contract
  (`xprompts/research.md`): open the research repo, write without overwrite,
  register with `sase artifact create -p … -l "research:…"`, no `--move`.

The manual flow the task wants to automate is therefore: wait for
`research.<id>.final`, read `<name>__final.md` (the `rctxp` preamble:
"Review the `$1__final.md` file … I agree with all of the requirements …
except sase memory file changes … you are responsible for planning and
splitting up this work"), then `#plan %m:@xlarge %w:research.7r.final`.

## What `#plan` and `/sase_plan` actually do

- `#plan` is a built-in macro (`docs/reference/macros/built-ins.md`): "Asks the
  agent to think the work through and use its `/sase_plan` skill before any file
  changes." It is a prompt-level instruction, not a launcher, so the swarm
  template must spell out the equivalent behavior in the new segment's prose.
- `/sase_plan` (`sase macro show skill/sase_plan --format raw`): explore first
  (including `sase memory read sase_sizes.md` for size guidance), choose `tale`
  vs `epic` tier itself, write `sase_plan_<name>.md` with `tier:` frontmatter,
  `sase plan validate` until green, then `sase plan propose`. On **Staged**, the
  agent finishes through `/sase_final` and never waits on its own proposal.
- Plan-gate mechanics (`docs/reference/macros/directive-composition.md`,
  "Plan Approval and Coder Follow-up"): submission hands the session to a
  processless plan gate turn and ends the planner turn. A plan agent embedded in
  the swarm clan terminates exactly like a standalone planner, so there is no
  deadlock — provided its prompt explicitly says to stage-and-finish, never to
  wait. This is the single most important sentence in the new segment.

## Critique: is this a good idea?

**Yes, with the adjustments below.** Arguments for:

- The two-step is already routine (the task's own clips show it), and manual
  transcription of the follow-up is where context gets dropped (wrong report
  name, missing `rctxp` constraints, wrong model).
- Clan membership (`%id(plan, clan=research.{@1})`) preserves provenance: the
  plan agent, its prompt, and its outcome stay attached to the swarm that
  produced the evidence, instead of living in an unrelated follow-up turn.
- Cost is contained: one extra turn, only when asked.

Arguments against / risks, and how the recommendation answers each:

- **Surprise plan gates.** A `plan=true` default would park a `PlanApproval`
  gate after every research swarm, including pure surveys. Answer: default
  `false`; research-only invocations are byte-identical to today.
- **Research prompts are not always implementation prompts.** A survey ("compare
  X and Y") has nothing to plan; auto-planning produces busywork. Answer: the
  segment prompt must say "plan the implementation the consolidated report
  recommends; if the report makes no implementation recommendation, say so and
  stop instead of inventing work." A planner that may decline is better than a
  flag that must guess.
- **Flag sprawl.** The macro already has ~20 inputs. Answer: two inputs is the
  minimum viable (`plan`, `plan_model`), matching the established
  bool-plus-model pattern (`image`/`image_model`, `audio`/`audio_model`). No
  tier, size, or scope inputs — the planner owns tier selection per the
  `/sase_plan` skill, and per the project's corpus-before-mechanism bias, extra
  knobs wait for demonstrated need.
- **Stale source.** Should the planner read the linker's polished `<name>.md`
  or the lead's `<name>__final.md`? The linker is defined as "an editor, not a
  researcher" whose file "must carry exactly the lead's meaning and intent," so
  planning from the lead's registered output loses nothing and avoids waiting on
  the linker (transitively the image/audio agents). Answer: wait only on
  `.final`; read whatever the final registered.
- **The memory-file caveat is personal, not general.** The manual prompt's "no
  sase memory file changes unless I approve" reflects one user's standing
  preference for one task. Baking it into the shared template would silently
  change every user's planning behavior. Answer: omit it; the `/sase_plan`
  skill already routes memory corrections through memory decisions.

## Alternatives considered

- **Snippet for the manual follow-up (no code change).** A user snippet
  expanding to the `#plan %m:@xlarge %w:…` + `rctxp` text costs nothing and
  helps one user today. It does not preserve clan provenance and it rots
  independently of the template. Do this anyway as a stopgap; it is not the
  fix.
- **Separate `#research/plan` macro, invoked manually.** More flexible (plans
  from any past swarm/report) but keeps the manual two-step. Worth adding later
  only if reuse of old reports becomes routine; not needed for this task.
- **Hand-written second segment chaining (`#research_swarm…` + `#plan
  %w:research.N.final` in one prompt).** Fragile: it duplicates the template's
  wait-graph logic in every invocation and depends on guessing the swarm key.
  Reject.
- **Default `plan=true`.** Rejected: cost, surprise gates, survey prompts.
- **`plan` implying the linker (mirroring `image`/`audio`).** Rejected: the
  planner does not need the published file (see above), and the coupling would
  serialize planning behind infographic/audio rendering for no benefit.
- **Plan agent `#fork`s the final instead of reading its artifact.** Rejected:
  fork injects sanitized transcript text (directives stripped); the swarm's
  established contract is artifact reads via `#_report_records`, which is also
  what makes the report resolvable after reorganization (`ref` fallback).

## Recommended solution

Implement in the `sase-research-artifacts` plugin (one file plus tests/docs):

1. **Inputs** (following the `image`/`image_model` pattern):
   - `plan: bool = false` — launch the planning agent.
   - `plan_model: model = null` — model for `<clan>.plan`; when null, resolve
     to `lead_model` (`{% set pm = plan_model if plan_model else lead_model %}`),
     so one `lead_model=` override keeps research and planning at the same
     quality bar. Document `@xlarge` equivalence (the manual flow's `%m:@xlarge`
     equals today's `lead_model` default).
2. **Segment** (emitted only when `plan`), placed after the linker segment so
   segment order reads researchers → final → companions → plan:
   - Directives: `%id(plan, clan=research.{@1}) %m:<pm> %wait:research.{@1}.final #_queue`.
     Join the swarm clan (no new tribe config needed; the user's `research`
     tribe already covers swarm members). Wait on the final only — never on the
     linker, image, or audio agents.
   - Body: role ("planning agent for this swarm"), the original request
     (`{{ prompt }}` for intent), the final's registered report
     (`#_report_records`, filtered to `wait_name == research.{@1}.final`,
     read with `sase artifact read`), instruction to load `/sase_plan` and
     follow it exactly (explore; SASE size guidance; tale/epic chosen by the
     planner; write/validate/propose), instruction to plan the implementation
     the report recommends (decline cleanly if there is none), and the
     stage-and-finish rule (on **Staged**, finish through `/sase_final`; never
     wait on, poll, or re-read the proposal).
3. **No other template changes.** `run_linker`, `lead_report`, file-layout
   trees, and researcher segments are untouched; `plan=false` expands
   byte-identically to today.
4. **Tests** in the plugin's `tests/` (mirroring `test_macro_loading.py` /
   `test_frontmatter.py` style): `plan=false` emits no `research.{@1}.plan`
   segment; `plan=true` emits exactly one, with `%wait` on `.final` only, with
   no linker segment implied; `plan_model` unset uses `lead_model`;
   `sase macro expand` smoke test for `plan=true` alone and combined with
   `image=true` (plan still waits only on final).
5. **Docs:** extend the `#research_swarm` section in the plugin's
   `docs/macros.md` with the two inputs and the wait graph note; note in the
   release (release-please) that sase's `sase-research-artifacts>=0.2.5` floor
   in `sase/sase.yml` may need a bump to consume it. No sase-core, Rust, or
   binding changes (the Rust core boundary decision keeps this in template
   land).
6. **Stopgap snippet** (optional, immediate): a personal snippet for the manual
   `#plan %m:@xlarge %w:<clan>.final` + `rctxp` follow-up, usable until the
   plugin release lands.

## Verdict

Ship `plan=false` + `plan_model→lead_model` + a final-waiting
`research.<id>.plan` segment in `#research_swarm`. It automates a proven manual
flow, stays off by default, adds no coupling to the linker/image/audio graph,
and leaves tier judgment to the planner where the `/sase_plan` skill already
puts it.
