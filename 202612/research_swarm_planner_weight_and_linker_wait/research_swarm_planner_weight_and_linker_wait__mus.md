# Improving `#research_swarm`: planner weight and linker waits

**Date:** 2026-12-08 · **Researcher:** mus (independent swarm member) ·
**Subject:** the `^improve-research` task in `~/bob/sase.md`
("Improve the `#research_swarm` macro!", two sub-bullets).

I did not consult any peer report from this swarm. Prior swarm outputs were
used only as process evidence, never for topic content.

## Bottom line

Both sub-bullets point in the right direction, but each is stated with more
confidence than the code supports, and the second one as literally written
would likely break the linker. Ship bullet 1 (planner weight `0.25`) after
one verification; do **not** ship bullet 2 (drop the linker's `%wait:final`
edge) until its load-bearing assumption is proven, because the linker's step
1 explicitly requires a direct `wait_name == research.{@1}.final` record.
Details and the recommended solution are at the end.

## The task under review

`~/bob/sase.md` line 115 (`^improve-research`, status `[/]`, created
2026-12-08) carries exactly two work items:

1. Give the `.plan` research-swarm agent weight `0.25`, like the other agents
   in this swarm. Make sure the coder agent does not inherit weight from the
   planner agent (this may already be the case, or we may need generalized
   support for this).
2. Stop making the `.linker` agent wait for the `.final` agent when an image
   agent is run (waiting for `.image` is enough).

The `#research_swarm` macro lives outside the main sase repo, in the linked
`sase-research-artifacts` plugin:
`src/sase_research_artifacts/xprompts/research_swarm.md` (671 lines as read).
The two relevant template regions are the queue macros at the top and the
linker segment near the bottom.

## How the swarm template works today

One Jinja template renders researcher segments (`.cdx`/`.cld`/`.grk`/`.mus`/`.gem`,
provider-gated), a lead `.final` segment, conditional `.image`/`.linker`/`.audio`
segments, and a `.plan` segment. The queue macros (lines 159-168):

```jinja
_queue:
  content: |-
    %q({% if runners is not none %}{{ runners }}{% else %}1.5x{% endif %}, w=0.25{% if priority is not None %}, priority={{ priority }}{% endif %})
_plan_queue:
  content: |-
    %q({% if runners is not none %}{{ runners }}{% else %}1.5x{% endif %}{% if priority is not None %}, priority={{ priority }}{% endif %})
```

Every segment uses `#_queue` except `.plan` (line 660), which uses
`#_plan_queue`. The stated rationale is in the `_plan_queue` description
(lines 164-166): "Planner admission uses the default weight 1.0 because
weight is inherited through plan review and into the coder session that may
follow."

The linker segment (lines 342-343) is:

```jinja
%id(linker, clan=research.{@1}) %m:{{ linker_model }}
%wait:research.{@1}.final {% if run_visual %}%wait:research.{@1}.image {% endif %}{% if audio %}%wait:research.{@1}.audio {% endif %}#_queue
```

The image segment (lines 330-331) is
`%wait:research.{@1}.final #_queue #fork:research.{@1}.final`, and the audio
segment (line 655) is `%wait:research.{@1}.final #_queue #fork:...` on the
audio xprompt. The linker consumes the lead's report through
`#_report_records` (lines 193-200, instantiated for the linker at the
"registered report" blocks), which iterates `wait.artifacts` for
`kind == "markdown"` labels starting with `research:`.

## Finding 1 — planner weight: the 1.0 rationale looks stale

Weight semantics, confirmed against the implementation and the reference
docs (`docs/reference/macros/directive-launch.md`, "queue" section):

- A launch without an authored weight claims `1.0` (`DEFAULT_QUEUE_WEIGHT =
  1.0` in `src/sase/axe/run_agent_directive_metadata_inputs.py:24`).
  `w=0.25` authors an explicit quarter-slot claim; four such claims fit in
  capacity `1`.
- `_plan_queue` authors no weight, so `.plan` gets the implicit default
  `1.0` with `queue_weight_explicit=False`
  (`src/sase/axe/run_agent_directive_metadata_build.py:76-83`).
- Successor inheritance is real but narrow. Serial continuations and
  follow-up agents inherit the starter's weight when their own prompt omits
  one: `_add_agent_session_metadata` in
  `run_agent_directive_metadata_build.py:370-376` (host-composed session
  children) and `run_agent_helpers_artifacts.py:289-292`
  (`inheritable_queue_weight`), where a positive weight is inherited
  **implicitly** (`_queue_weight.py:62-70` returns `(weight, False)` for
  positive weights; only an explicit `0.0` stays explicit, and a monitor's
  override zero never leaks). The docs confirm: "serial continuations
  inherit the session weight when their prompt omits one", "phase agents
  launched by the epic monitor claim their own", and "A standalone agent
  owns one claim of its effective weight."

Against that machinery, the `_plan_queue` comment's claim — weight flows
"through plan review and into the coder session that may follow" — does not
match any normal path I could find:

- The `.plan` agent's own contract (`research_plan.md:68-70`) says:
  "Propose the plan. Follow `/sase_plan`: validate it and run
  `sase plan propose`. On **Staged**, finish through `/sase_final`. Never
  wait on, poll, or reread the proposal, and **never spawn a coder**."
  The planner never launches a coder, so there is no parent-to-child launch
  across which weight could inherit.
- Coders in the normal flow are launched later by a human or by epic
  machinery, as standalone agents or epic phase agents. Both own their own
  claim (docs, quoted above). Agent-session weight inheritance only fires
  for host-composed attach children (`%id(..., session=...)` under the
  parent), which a later coder launch is not.
- The remaining path is a human forking the planner
  (`#fork:research.X.plan`) to start implementation work. That fork *would*
  inherit the planner's weight — but that is the generic fork-inherits
  behavior, and forking a planner into a coder is not a flow the template
  creates.

So the task's parenthetical "(this may already be the case...)" is, on the
evidence, correct: **the coder almost certainly does not inherit the
planner's weight today**, because no launch edge connects them. The 1.0 on
`.plan` is therefore not protecting coders; it is just making the planner
four times heavier than every sibling for no measured reason. Note the
planner runs *alongside* image/audio/linker (line 659-660 waits only on
`.final`), inside the same `1.5x` multiplier budget — exactly the situation
the `0.25` swarm weight was designed for.

One caveat I could not fully close: plan-review gate turns. A gate turn
that `%auto` resolves runs inside the creating agent's claim; otherwise the
gate makes one capacity attempt and "the follow-up can inherit it" (docs).
If a plan-review follow-up ever did implementation work, it could carry the
planner's weight. I found no such path (follow-ups are plan revisions, and
the plan agent is forbidden from spawning coders), but I did not exhaust
the gate-turn code. The verification step below covers this cheaply.

**Adjustment:** do not build "generalized support" (e.g. a no-inherit
weight directive) on this task's evidence alone. That is a new host-level
feature with design, docs, and test surface, justified only if a real
inheritance path is demonstrated. The proportionate fix is: (a) verify no
path exists (one test/probe), (b) switch `.plan` to `#_queue` and delete
`_plan_queue`, (c) if paranoia persists, author an explicit weight on the
coder side (tale/epic coder launches) rather than inventing host machinery.

## Finding 2 — linker waits: the dropped edge saves nothing and risks the artifact record

The premise is true as far as it goes: `.image` (and `.audio`) each
`%wait` on `.final`, so `.final` → `.linker` is transitively redundant when
either runs. The linker starts when *all* of its waits complete, so
`max(final, image, audio)` versus `max(image, audio)` with
`image, audio > final` are the same instant. Consequences:

- **No latency or throughput gain.** Clan waves are computed from `%wait`
  edges ("A member is in wave 1 when none of its declared waits resolves
  to another member...", glossary `clan-wave`): the linker sits in the wave
  after `max(final, image, audio)` either way. Scheduling is identical.
- **The value is graph hygiene only**: one fewer edge, and the Agents-tab
  wait display states the true data flow (linker consumes image/audio
  output).
- **The risk is real.** The linker's step 1 (lines 397-405) requires
  "exactly one entry with `wait_name` `research.{@1}.final` whose label has
  the form `research:<YYYYMM>/<name>/<name>__final.md`", drawn from "the
  registered reports above" — i.e. `#_report_records`, which renders from
  `wait.artifacts`, the *direct* waits' artifacts. If the linker drops
  `%wait:final`, its direct waits are only `.image`/`.audio`, whose
  registered artifacts are images (`kind == "image"`), `diagrams:` labels,
  and `audio:` labels — not the lead's `__final.md`. On a strict reading,
  step 1 then fails closed ("stop and report the missing ... input instead
  of guessing"). I did not find evidence that `wait.artifacts` resolves
  transitively through the image's `#fork:final` (fork carries conversation
  context per `directive-launch.md` and the monitors docs, not artifact
  records), so the task's "(waiting for `.image` is enough)" assumes a
  transitivity I could not confirm.

There is also prior scar tissue here: `sase/repos/plans/202608/
research_swarm_wait_fallout.md` records that the earlier `wait`-input commit
(`a7d9e04`) needed a follow-up plan purely for test/doc fallout. Wait-edge
edits in this template have a history of breaking packaged-contract tests
in `sase-research-artifacts` (`tests/test_xprompt_loading.py` style pins).

**Adjustment:** if the edge is dropped, the linker's step 1 must be reworked
in the same change — e.g. accept the lead's label derived from the image's
`diagrams:`/image artifact label for the same `<YYYYMM>/<name>/`, or keep a
data-only reference — plus rendering tests in both directions
(linker-only, linker+image, linker+audio, all three), mirroring the 202608
fallout plan's coverage demand. My actual recommendation (below) is
stronger: keep the edge until transitivity is proven, because the payoff is
cosmetic.

## Is this a good idea in general?

Yes, as hygiene, no as performance work. Neither bullet changes what the
swarm produces or how fast it finishes; both change how much runner
capacity the swarm's tail (plan/linker) claims and how clean the wait graph
reads. That matches the task's scale (two bullets, no new agents or
contracts) and I would keep it that way. I would explicitly **not** widen
this into: per-researcher weight tuning (researchers do comparable work; the
uniform `0.25` under the shared `1.5x` multiplier is the right shape),
generalized no-inherit weight directives, linker restructuring, or touching
`_queue` itself — all unasked-for surface with no motivating failure.

One genuine adjacent gap worth filing as follow-up, not doing here: the
`_queue`/`_plan_queue` duplication (two macros differing by one field) is
exactly the kind of near-duplicate that caused the 202608 fallout. After
bullet 1 lands, `_plan_queue` should be deleted, not left for reuse.

## Recommended solution

1. **Bullet 1 — ship after one check.** Change the `.plan` segment (line
   659-660) from `#_plan_queue` to `#_queue` and delete the `_plan_queue`
   macro (lines 163-168). Before that, run one probe: launch a test
   `#research_swarm(plan=true)`-style dispatch (or a minimal
   `%wait`-chain equivalent) and confirm from the run's `agent_meta.json`
   records that no coder/follow-up launch carries `queue_weight: 0.25`
   inherited from the planner (expect: coder launches own their default
   `1.0` claim; epic phase agents "claim their own" per the docs). If the
   probe instead shows an inheritance path, the fix belongs on the coder
   side (author an explicit weight where coders are launched), not in new
   host inheritance machinery. Do not build a generalized no-inherit
   directive on current evidence. Update the stale `_plan_queue` comment
   rather than moving it.

2. **Bullet 2 — do not ship as written; prove transitivity first.**
   Before editing the linker line, answer one question against the running
   host: does a linker's `wait.artifacts` include the lead's `__final.md`
   when the linker waits only on `.image`/`.audio`? If yes, drop the
   `%wait:research.{@1}.final` edge when `run_visual or audio` (keep it for
   linker-only runs) and add rendering tests for all four combinations
   (linker-only, +image, +audio, +both). If no — the outcome my reading
   predicts — keep the edge: it costs nothing at runtime (same clan wave,
   same start time) and the linker's step 1 depends on it. Do not rework
   step 1 to derive the lead's label indirectly just to satisfy a cosmetic
   edge removal; that trades a harmless redundancy for a real resolution
   mechanism.

3. **Tests and rollout.** Either change must update the
   `sase-research-artifacts` packaged-contract tests (input/segment pins in
   the `tests/test_xprompt_loading.py` family) and the `wait`-quoting docs,
   per the 202608 fallout precedent. Both changes are template-only (no
   Python, no Rust core — presentation/launch wiring, safely outside the
   `rust_core_backend_boundary`: no `sase-core` checkout needed), verified
   with `sase tool run check` in the plugin repo (guarded recipe; agents
   must not run bare `just check`).

## Sources checked

- `~/bob/sase.md:115-119` (`^improve-research`, the task itself).
- `sase-research-artifacts` plugin (opened via `sase repo open
  sase-research-artifacts`): `xprompts/research_swarm.md` (full 671-line
  read; `_queue`/`_plan_queue` lines 159-168, linker lines 342-343, image
  line 330-331, plan segment lines 659-670), `xprompts/research_plan.md`
  (planner contract, "never spawn a coder"), `AGENTS.md`,
  `default_config.yml`.
- Main sase checkout: `src/sase/core/runner_slots/_queue_weight.py`
  (inheritance rules),
  `src/sase/axe/run_agent_directive_metadata_build.py`
  (`DEFAULT_QUEUE_WEIGHT`, session-child inheritance),
  `src/sase/axe/run_agent_helpers_artifacts.py:289-292` (follow-up
  inheritance), `docs/reference/macros/directive-launch.md` (weight,
  capacity, fork-implies-wait semantics).
- Memory (via `sase memory read`): `roster:decisions` (no governing
  decision found for either change), `macros.md` (`%wait`/`%queue`/`#fork`
  semantics), glossary clan-vocabulary strands.
- Prior work: `202610/research_swarm_improvement_ideas__mus.md` (October
  swarm architecture review, process context only),
  `sase/repos/plans/202608/research_swarm_wait_fallout.md` (wait-change
  fallout precedent).
