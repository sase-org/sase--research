# `#research_swarm`: a quarter-weight planner, and the linker's wait on `.final`

_Researcher cld · 2026-12-08 · Task: `sase#^improve-research` (in `~/bob/sase.md`)._

## Bottom line

The two items in the task are not equally sound.

- **Item 1 (planner at `w=0.25`, coder does not inherit it): build it, but make it
  general.** The coder does **not** already avoid the planner's weight. Today a plan's
  coder inherits the planner's weight through three separate legs: the gate member
  copies it, session-attach metadata copies it, and Rust admission re-derives it from
  the claim lineage. So dropping `_plan_queue` from the macro would quietly run every
  research-plan coder at a quarter weight while it builds and tests. A Python-only
  metadata tweak is not enough either. The Rust admission code puts the lineage weight
  back on any coder whose weight is not explicit. It rejects an explicit weight that
  differs from a live lineage claim.

  The fix I recommend is a small sase-wide rule rather than a research-only opt-out:
  **a plan's coder is never admitted lighter than a configured floor (default `1.0`)
  unless the coder prompt itself authors a weight.** When the floor raises the weight,
  the host writes it as an explicit `%q(w=…)` on the coder prompt and starts a new
  capacity-claim lineage for the coder. That needs no sase-core change. With the rule
  shipped, the plugin can delete `_plan_queue` and give `.plan` the shared `#_queue`.

- **Item 2 (stop the linker waiting on `.final` when `.image` runs): do not do it as
  written.** It is redundant for *ordering*, since `.image` already waits on (and forks)
  `.final`. It is **not** redundant for *data*. `wait.artifacts` holds only the
  artifacts of agents the linker waits on directly. The lead's `research:` report
  reaches the linker only through `%wait:research.<id>.final`. Remove that wait and
  `#_report_records` renders empty, so the linker stops at step 1 with "missing input".
  The image agent deliberately registers its manifest under a `diagrams:` label so that
  it never shows up as a `research:` record.

  The redundant wait costs nothing in scheduling or failure handling. Its only effect
  is visual: the linker's row shows a two-target count summary instead of a single
  "image" badge. If that is what bothers you, fix it once in the TUI by collapsing
  *implied* waits, which helps every diamond-shaped workflow. Keep the macro's wait,
  and add a comment saying why it is there.

See [the recommended solution](#recommended-solution) for the phased plan, and
[the requirement adjustments](#requirement-adjustments) for every place I depart from
the task as written.

## What the task asks

From `~/bob/sase.md` (`^improve-research`):

1. "Give `.plan` research swarm agent weight of 0.25, like the other agents in this
   swarm! Make sure that coder agent does not inherit weight from planner agent (this
   may already be the case, or we may need to add generalized support for this)!"
2. "Stop making the `.linker` agent wait for the `.final` agent when an image agent is
   run (waiting for `.image` is enough)!"

Both items live in the `sase-research-artifacts` plugin's macro,
`src/sase_research_artifacts/xprompts/research_swarm.md`. Item 1 also needs work in the
`sase` host.

## How the swarm works today

Only the members these items touch are listed:

- Every member except the planner admits through `#_queue`:
  `%q(1.5x, w=0.25[, priority=N])` (`research_swarm.md:159-162`).
- The planner uses `#_plan_queue`, the same directive without `w=0.25`
  (`research_swarm.md:163-168`). Its description gives the reason: "weight is
  inherited through plan review and into the coder session that may follow." This was
  decision **A4** of the earlier plan-companion research
  (`research:202612/research_swarm_plan_companion/research_swarm_plan_companion.md`).
  That report verified the gate and re-exec legs of the inheritance.
- `.image`: `%wait:research.<id>.final #_queue #fork:research.<id>.final`
  (`research_swarm.md:330-331`).
- `.linker`: `%wait:research.<id>.final`, plus `%wait:…image` when the visual segment
  runs and `%wait:…audio` when `audio=true` (`research_swarm.md:342-343`).
- The linker finds the lead's report through `#_report_records`. This loop runs at
  launch over `wait.artifacts`, keeping only `research:` markdown labels
  (`research_swarm.md:169-175`). Step 1 then requires exactly one entry whose
  `wait_name` is `research.<id>.final`; otherwise the linker stops
  (`research_swarm.md:397-400`).
- `.plan`: `%wait:research.<id>.final #_plan_queue` (`research_swarm.md:659-660`).

## Item 1: a quarter-weight planner whose coder runs at full weight

### Is 0.25 the right weight for the planner?

Yes. `#research/plan` reads one registered report, checks load-bearing claims against
the repository, and proposes a plan. It does not build or run test suites, and it is
told not to repeat the research (`research_plan.md`, contract steps 1–4). That is the
same read-mostly, network-bound profile as the quarter-weight researchers.

At weight 1.0 the planner holds as much capacity as four researchers for its whole run.
Under the swarm's `1.5x` budget it can hold back a queued member, or an unrelated agent
in the same pool. The gain from 0.25 is real but modest: one agent per `plan=true`
swarm, for the length of its run. There is no runtime history to measure yet. The only
research planner on this host is this swarm's own `research.69.plan`, which is queued at
weight `1.0` and explicitness `false`. The flag landed on 2026-12-05.

### Does the coder already avoid the planner's weight?

**No.** I traced every route from approval to the coder's admission. A quarter-weight
planner hands a quarter-weight coder down three legs:

1. **The gate member copies the weight.** `_GATE_INHERITED_METADATA_FIELDS` includes
   `queue_weight`, `queue_weight_explicit` and `runner_claim_owner_key`
   (`src/sase/gate_turn/member.py:10-17`). When the decision arrives, the gate makes
   one capacity attempt at that inherited weight "so a follow-up coder can inherit it"
   (`src/sase/gate_turn/log.py:171-221`).
2. **Session-attach metadata copies it.** A host-composed child copies the parent's
   weight through `inheritable_queue_weight` unless the child authored one. It always
   copies the parent's `runner_claim_owner_key`
   (`src/sase/axe/run_agent_directive_metadata_build.py:370-379`).
   - A positive inherited weight is deliberately re-marked as *implicit*, "so lineage
     claim reuse still works" (`src/sase/core/runner_slots/_queue_weight.py:36-70`).
   - The in-process follow-up path copies the same fields
     (`src/sase/axe/run_agent_helpers_artifacts.py:289-299`).
3. **Rust admission re-derives it.** In sase-core, a candidate whose weight is not
   explicit takes the weight of its active lineage claim. With no live claim, it takes
   the weight found by walking `parent_timestamp` up through other implicit records
   (`crates/sase_core/src/runner_capacity/candidate.rs:24-39`, `claims.rs:222-283`).

The coder's prompt carries no `%q` of its own. It is
`{model}{vcs}@<plan> … Implement it now.{decisions}{extra}`
(`src/sase/axe/run_agent_exec_plan_accept.py:611-616`), and the `#coder` macro has none
either. So the coder ends up at the planner's weight whichever leg wins. Capacity
budget and priority are *not* inherited; only weight and the claim owner are.

**Why a Python-only fix fails.** Suppose you set the coder's metadata to `1.0`
(implicit) in Python. Rust still replaces it with the lineage weight of 0.25. Suppose
you set `1.0` *explicitly* instead. While the gate's 0.25 transfer claim is live, Rust
returns `active-claim-weight-conflict` → `invalid`
(`candidate.rs:71-87`), and the coder fails admission. Any working fix must therefore
**also leave the planner's claim lineage**, not just change a number.

### The leak is wider than the swarm

Prompt history (`~/.sase/prompt_history`, 12,855 prompts) holds 54 hand-authored
`%q(… w=…)` weights:

| Weight | Uses |
| --- | --- |
| 0.25 | 33 |
| 0.3 | 9 |
| 0.1 | 8 |
| 0 | 2 |
| Above default (2) | 2 |

That is 50 of 54 at 0.3 or below. They sit on read-mostly prompts: hand-typed swarm
segments, and questions such as `#fork:… What exactly is …? %q(10, w=0.1)`. Any of those
agents can end in a plan, and that plan's coder silently inherits 0.1–0.3 while it runs
builds and tests. At `w=0.1`, ten such coders fit in one unit of capacity.

Under-counting load is the dangerous direction: it is how a host overcommits memory and
CPU. Over-counting only costs throughput. The epic route already behaves the way you
want: epic phase workers are separate launches with their own `%queue`, so they never
see the planner's weight. Today, approving the same plan as an epic or as a single coder
gives different coder weights. That is an inconsistency, not a design choice.

### Options

| Option | What it does | Verdict |
| --- | --- | --- |
| A. Keep `_plan_queue` (status quo) | Planner at 1.0, coder at 1.0 | Safe, but over-counts the planner by 0.75 and leaves the general leak in place |
| B. Drop `_plan_queue` only | Planner at 0.25 | **Unsafe.** The coder runs at 0.25 (see above) |
| C. Opt-in scoped weight, e.g. `%q(w=0.25, scope=plan)` | Weight stops at plan approval only when marked | Works, but needs new syntax in the sase-core parser (`queue_directive.rs`) plus a core pin bump. Fixes only prompts that remember to opt in |
| D. Reset at approval | Coder never inherits; uses its own authored weight or 1.0 | Simple, but a heavy planner (`w=2`) silently drops to 1.0 |
| **E. Coder weight floor** | Coder weight = its own authored weight if any, else `max(inherited, floor)`, floor default 1.0 | **Recommended.** Changes behavior only when the inherited weight is below the floor. Fixes every light prompt. No new syntax. No sase-core change |
| F. Rust "claim resize" | Admission grows a live lineage claim when a successor needs more weight | Most general, but changes the admission algorithm (delta-fit checks, blocking while upsizing). Overkill for one boundary |

### Recommended design: the plan-coder weight floor (option E)

**Rule.** At the plan→code boundary, the coder's queue weight is:

1. the weight its own prompt authors, if any (for example through
   `sase plan approve -p '%q(w=…)'`); otherwise
2. `max(inherited planner weight, runner_slots.plan_coder_min_weight)`, with the
   setting defaulting to `1.0`.

Setting it to `0` restores today's pure inheritance. An explicit `%q(w=0)` planner also
gets a `1.0` coder. This should be a config field, not a feature flag: users may
reasonably want a different floor forever (`sase/memory/sase_flags.md`).

**Why the plan boundary.** Plan approval already re-decides everything else about the
coder:

- It starts with a fresh context window. The code comment says the coder "does not
  inherit the planner's chat" (`run_agent_exec_plan_accept.py:606-607`).
- It gets a new model, picked from the tale's size-derived phase-worker alias
  (`run_agent_exec_plan_accept.py:566-572`).
- It sits behind a human decision during which the gate held no capacity
  (`docs/reference/macros/directive-launch.md:329-346`).

Weight is the one thing still carried over by inertia. Question follow-ups and the
feedback replanner are still planning, so they keep the planner's weight. That is
correct, and the rule leaves them alone.

**Mechanics.** These apply only when the floor raises the weight. Otherwise today's
path is unchanged byte for byte.

1. **Author the weight explicitly.** Prefix the coder prompt with
   `%q(w=<floor>)`. The host already does this for monitor continuations:
   `queue_launch_prefix` re-authors the parent's weight as a `%queue(...)` prefix
   through `format_queue_directive`
   (`src/sase/monitor/continuation_delivery.py:272-297`). Being explicit matters
   twice. Session attach no longer overwrites the weight (`:370`). Rust's
   lineage-weight walk also stops at the coder (`claims.rs:265`), so the coder's own
   question follow-ups and monitors inherit 1.0, not 0.25.
2. **Start a new claim lineage.** Give the coder a fresh `runner_claim_owner_key`, for
   example `plan-code:<coder timestamp>`, instead of copying the planner's.
   - Simply *not copying* the key is not enough: Rust would fall back to walking
     `parent_timestamp` into the gate's lineage (`claims.rs:115-141`) and hit the same
     conflict.
   - With a new key there is no active claim, so the coder acquires 1.0 through normal
     admission.
   - The owner key is used only for capacity (and a TUI field merge), so nothing else
     changes.
3. **Leave the gate alone in v1.** Its one-shot 0.25 transfer claim overlaps the
   coder's new claim only until the gate's commands finish. Nearly always the coder is
   already re-entering admission after a human approval anyway.
   - Optional optimization: have the gate claim at the successor's weight, so an
     approved coder still starts without re-queueing.
4. **Cover every approval route.** All of them must use one helper, placed next to
   `inheritable_queue_weight` in `src/sase/core/runner_slots/_queue_weight.py`:
   - gate approve or tale, built in `prepare_accepted_plan_successor`;
   - direct `sase plan approve`, which launches `#coder` with
     `%id(…, session=…)` (`src/sase/main/plan_direct_approval_launch.py`,
     `plan_direct_approval_prompt.py`);
   - the in-process successor path.
5. **The in-process path is the one real risk.** `continue_as_inprocess_successor` never
   re-admits; it stamps `run_started_at` and keeps running. If the floor raises the
   weight there, either re-run runner-slot admission for the new coder record before
   the provider starts, or force the staged (detached) path. Without one of these, that
   coder would overcommit by `floor - inherited` without admission. This path is
   reached only when the gate resolves in-process (for example `%auto`).
6. **Show where the weight came from.** Record `queue_weight_source: "plan_coder_floor"`
   (or similar). Otherwise the Capacity Inspector labels a host-chosen weight
   "authored" (`src/sase/agents/cli_load.py:55`, `capacity_inspector_options.py:122`).
7. **Update docs and defaults.** Two docs currently say serial continuations "inherit
   the session weight when their prompt omits one": `directive-launch.md:331-341` and
   `config/agents-and-runners.md:82-85`. Add the plan-coder exception to both. Add the
   key to `src/sase/default_config.yml` (see the default-config gotcha).

**Where the rule lives.** `inheritable_queue_weight` and successor-metadata
construction are Python today. Rust admission is unchanged because the rule speaks to
it through existing fields (explicit weight, owner key). So this does not cross the
`rust_core_backend_boundary` line, and no `sase-core-revision.txt` bump is needed. If
successor-metadata building moves into sase-core later, the rule moves with it.

**Tests.** For each of gate approve, direct approve and in-process:

- a 0.25 planner gives a 1.0 coder with a fresh owner key and explicit weight;
- a 2.0 planner gives a 2.0 coder on the unchanged path, with the shared lineage;
- a coder prompt that authors `%q(w=0.5)` stays at 0.5;
- the floor set to `0` restores inheritance;
- a 0.25 planner's question follow-up and feedback replanner stay at 0.25.

Add one Rust-facing admission test: a 1.0 explicit coder with a fresh key admits
alongside a live 0.25 gate claim.

### The plugin change

Once a sase release with the floor exists:

- Delete `_plan_queue` and use `#_queue` on the `.plan` segment.
- Update the README, `docs/macros.md`, `docs/configuration.md` and `AGENTS.md` wording
  that calls the planner "the only member that does not use `w=0.25`".
- Update the tests that pin `queue_weight is None` for the planner
  (`tests/test_macro_loading.py` around lines 773-819, 903-904 and 1056, plus
  `tests/wheel_smoke.py:87`).
- **Raise the plugin's `sase>=` floor** (currently `0.18.0`, `pyproject.toml:22`) to the
  release that ships the coder floor, in the same commit.

The order is load-bearing. A plugin that drops `_plan_queue` running against an older
sase would bring back exactly the under-weighted coder that A4 prevented.

## Item 2: the linker's wait on `.final`

### It is redundant for ordering only

`.image` cannot start before `.final` completes. A wait on `.image` alone would
therefore release the linker no earlier, and failure handling is identical:

- Only `completed`, `noop`, `epic_approved` and `plan_committed` release a wait
  (`src/sase/core/dismissed_agent_completion.py:33-38`).
- If the lead fails, `.image` parks and so does the linker, under either wiring.

### It is the linker's only route to the lead's report

- `wait.artifacts` is built per awaited name. `resolve_wait_context` resolves each name
  in the agent's own `wait_names`. The lazy `artifacts` property queries one producer
  group per resolved name (`src/sase/axe/run_agent_refs.py:56-79, 85-140`; called from
  `run_agent_runner_launch.py:357-364`).
- Nothing follows the awaited agent's own waits, or `#fork` lineage. The docs say the
  same: `wait.artifacts` holds artifacts "produced by those waited agents"
  (`docs/reference/macros/templating.md:35-36`).
- `.image` never registers a `research:` label. Its manifest uses `diagrams:`, and the
  macro says why: "The `diagrams:` label keeps it out of every `research:` listing"
  (`research_diagrams.md:202`). Its infographic is an image-kind artifact.

So with only `%wait:…image`, the linker's `#_report_records` is empty. Step 1 then
"stop[s] and report[s] the missing or ambiguous input". Every `image=true`,
`diagrams=true` or `audio=true` swarm would publish nothing. The plugin's tests already
pin the wait (`tests/test_macro_loading.py:944, 1000, 1097, 1403`). An implementer
following the task literally would have to delete those tests, which should be a red
flag.

### What the redundant wait actually costs

It is cosmetic:

- **Agents-tab row.** With exactly one plain agent target, a WAITING row shows that
  target's status badge and label. With two, it falls back to a count summary
  (`src/sase/ace/tui/widgets/_agent_list_render_agent_status.py:199-224, 330-352`).
  So the linker reads as "2 deps, 1 done" rather than "⏳ image".
- **Rosters.** The WAITING ON roster gets one extra row (already done). `.final`'s
  WAITED ON BY list includes the linker.
- **No effect on** admission, priority, hood relations or prompt size. `%wait` does not
  inject chats; `wait.chats` is only a template variable, and the linker is told not to
  read transcripts.

### Options

| Option | Verdict |
| --- | --- |
| Drop the wait (task as written) | **Breaks the linker** (above) |
| Drop the wait; read the lead's report from `agents[...]`, since earlier `%id` segments are "upstreams" even without a wait (`src/sase/agent/output_variable_context.py:126-194`) | **Rejected.** An upstream record points to the lead's *original* artifacts directory. `wait.artifacts` instead resolves the name across session members and successful runs, so it also finds a report registered after a lead retry, question follow-up or handoff. Switching makes the swarm more fragile for a cosmetic gain |
| Make `wait.artifacts` transitive, or add a `wait.upstream_artifacts` namespace | **Rejected.** Making it transitive changes the meaning for every macro: the lead would also see reports from the swarm's `wait=` dependencies. A new namespace means core work for one cosmetic win |
| **Keep the wait; document it** | **Recommended.** Add a Jinja comment on the linker segment saying `%wait:…final` is the artifact channel for `#_report_records`, not an ordering edge, and give the pinning tests a matching message |
| **Optional: collapse implied waits in the TUI** | A target T of waiter W is *implied* when another of W's authored targets transitively waits on T. Leave implied targets out of the single-target test and the counts, and show them dimmed or "via image" in the WAITING ON roster. This fixes the visual for every diamond-shaped workflow, not just this macro. Precedents: the `wait_checks` chop already computes "via" chains for blocker notices, and the epic bead-work prompts already skip waits that dependents inherit (`src/sase/bead/work_prompt.py:147-151`). Use authored wait lists, not live state, so the display stays stable. If a CLI or other frontend should show the same thing, put the graph reduction in sase-core |

## Requirement adjustments

These are the places where I depart from the task as written:

1. **Premise correction (item 1).** "This may already be the case" is false. The coder
   inherits the planner's weight through the gate member, session-attach metadata and
   Rust lineage reuse. Dropping `_plan_queue` without host support would make every
   research-plan coder a quarter-weight builder.
2. **Generalize item 1 into a sase-wide floor, not a research-only opt-out.** The
   requirement becomes "a plan's coder is never admitted below
   `runner_slots.plan_coder_min_weight` (default 1.0) unless its own prompt authors a
   weight". This is a floor (`max`), not a reset, so heavier planners keep their weight.
   It also fixes the identical leak on the ~50 light-weight questions and research
   prompts in history, and makes single-coder approval match epic approval.
3. **Ship order is a requirement.** sase ships the floor first. The plugin then drops
   `_plan_queue` *and* raises its `sase>=` floor in the same change.
4. **Item 2 is withdrawn as written.** The wait carries data, not just ordering, so
   removing it breaks publication. Replace it with:
   - (a) keep the wait and document it in the macro and tests; and
   - (b) if the visual matters, a separate small TUI task for implied-wait collapse.
     That is a `feature` bead filed through `/sase_new_task`, not part of this change.
5. **Non-goal.** Leave the image agent's own `%wait:…final` and `#fork:…final` alone.
   The image's diagrams prompt also renders `#_report_records`, and sase already dedupes
   a same-name fork plus wait (`src/sase/axe/run_agent_directives_flow.py:230-236`).

## Recommended solution

**Phase 1: sase, the plan-coder weight floor (small to medium).**

- One helper next to `inheritable_queue_weight` decides the coder weight:
  - its own authored weight if any;
  - else `max(inherited, plan_coder_min_weight)`;
  - and it reports whether the floor raised it.
- When it did, every approval route (gate approve or tale, direct `sase plan approve`,
  in-process):
  - prefixes the coder prompt with an explicit `%q(w=<weight>)`, reusing
    `format_queue_directive`;
  - gives the coder a fresh `runner_claim_owner_key`;
  - re-admits the in-process coder, or forces the staged path;
  - records `queue_weight_source`.
- Add `runner_slots.plan_coder_min_weight: 1.0` to `default_config.yml`.
- Document the exception in `directive-launch.md` and `config/agents-and-runners.md`.
- Add the tests listed in [the design](#recommended-design-the-plan-coder-weight-floor-option-e).
- No sase-core change and no revision-pin bump.

**Phase 2: sase-research-artifacts (small).**

- Delete `_plan_queue` and give `.plan` the shared `#_queue` (`w=0.25`).
- Raise `sase>=` to the Phase 1 release.
- Update the README, docs, `AGENTS.md`, wheel smoke and macro tests.
- Add a comment on the linker segment that `%wait:research.{@1}.final` feeds
  `#_report_records` and must stay even when `.image` and `.audio` run. Add matching
  assertion messages to the tests that pin it.

**Phase 3 (optional, separate task): the TUI collapses implied waits.** This only
matters if the linker's two-target row is what prompted item 2. It is a general
presentation improvement and should be filed as its own feature bead.

### Open questions, with recommended defaults

1. **Floor value and key name.** Default: `runner_slots.plan_coder_min_weight: 1.0`.
   `0` gives legacy inheritance.
2. **Should the floor apply to other successor kinds** (pipe, `sase_handoff`)?
   Default: **no**. Only the plan-chain coder (`PLAN_CHAIN_CODER_SUFFIX`) crosses from
   planning into implementation.
3. **In-process path.** Default: **re-admit** the coder record before the provider
   starts. If that proves invasive, force the staged path instead.
4. **Gate transfer claim.** Default: leave it at the inherited weight in v1 and accept
   the brief overlap. Claim at the successor weight only if coders visibly re-queue
   after approval.
5. **Implied-wait TUI collapse.** Default: file it as a separate feature bead. Build it
   only if the row and roster clutter is what motivated item 2.
