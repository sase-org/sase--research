# `#research_swarm`: a quarter-weight planner behind a coder weight boundary, and the linker's wait on `.final`

**Date:** 2026-12-08 · **Lead researcher:** consolidation of five independent swarm
reports (`__cdx`, `__cld`, `__grk`, `__mus`, `__gem`, in this directory) plus the
lead's own code verification. · **Task:** `^improve-research` in `~/bob/sase.md` —
"Improve the `#research_swarm` macro!" · **Snapshot:** sase `af4254f967`,
`sase-research-artifacts` `b59d7bf`, sase-core `fa74d83e`.

## Verdicts

1. **Item 1 — `.plan` at weight `0.25`, coder must not inherit it: BUILD.** The premise
   "this may already be the case" is false: the coder **does** inherit the planner's
   weight today, through three Python copy sites and a Rust lineage walk, all verified
   independently by four researchers and re-verified by the lead in both checkouts.
   The right fix is a general plan→code weight boundary in the host (and sase-core),
   shipped **before** the plugin switches `.plan` to the shared `w=0.25` queue macro.
2. **Item 2 — drop the linker's `%wait:…final` when an image agent runs: DON'T BUILD
   as written.** The wait is redundant for *ordering* but it is the linker's only
   *data channel* to the lead's registered report: `wait.artifacts` covers direct
   waits only, and the linker's step 1 fails closed without a `.final` record. Removal
   breaks publication on every `image=true` / `diagrams=true` / `audio=true` run and
   buys zero scheduling improvement. Keep the wait and document it; fix the actual
   annoyance (the TUI wait display) with a general implied-wait collapse, filed as a
   separate feature. A safe edge-removal design exists if the honest DAG is wanted
   anyway; it is specified below as the fallback.

![Where a 0.25 planner weight leaks into the coder, and the proposed boundary.](plan_chain_weight__grk.png)

*Figure (from the `__grk` report): three Python copy sites plus a sase-core
`parent_timestamp` walk carry `0.25` into the `--code` coder today; the fix stamps the
coder with a fresh claim owner and a non-inherited worker weight. mermaid-cli 12.0.0,
PDF-mirroring config; measured 580.836 × 505 px, fit 100%.*

## The task, and why it surfaced now

`^improve-research` (created 2026-12-08) has two sub-items:

1. Give the `.plan` research swarm agent weight `0.25`, like the other agents in this
   swarm; make sure the coder agent does not inherit weight from the planner agent
   ("this may already be the case, or we may need to add generalized support").
2. Stop making the `.linker` agent wait for `.final` when an image agent is run
   ("waiting for `.image` is enough").

Both items live in `sase-research-artifacts`
(`src/sase_research_artifacts/xprompts/research_swarm.md`); item 1 also needs work in
`sase` and `sase-core`. Timing context (`__cld`, `__gem`): the WAITING ON jump roster
and wait-inlay improvements landed in the sase TUI on Dec 7 (`4653a6811f`,
`c1205dd801`), making the linker's two-target wait row newly visible — with two
targets the agent row falls back to a "2 waiting" count instead of a single
`WAITING · research.<id>.image` badge. That display regression is almost certainly
what item 2 is really about, which matters for choosing the fix.

Related but separate: `^plan-coder-weights` (`~/bob/sase.md:509`, scheduled
2026-12-16) wants configurable plan/research = 1 vs coder/phase = 4 weights. This task
must not bake those numbers in, but should build the boundary that task needs.

## Where the five reports agreed

- `0.25` is the right planner weight. The planner reads one registered report, checks
  claims against the repo, and proposes a plan — the same read-mostly profile as the
  quarter-weight researchers. At `1.0` it holds as much accounted capacity as four
  researchers. The current `1.0` was never a product choice: the `_plan_queue` macro's
  own description says weight is omitted *because* it leaks into the coder. It is a
  documented workaround (decision A4 of the `research_swarm_plan_companion` research),
  not an oversight.
- `wait.artifacts` is exact-producer. `resolve_wait_context` resolves only the names
  the agent itself waited on (`src/sase/axe/run_agent_refs.py:85-140`); the Rust query
  matches exact producer directories and never traverses a producer's own waits.
  `.image` registers only `diagrams:`/image-kind artifacts (deliberately, to stay out
  of `research:` listings), so with the `.final` wait removed the linker's
  `#_report_records` renders empty and step 1 stops with "missing input".
- Dropping the `.final` edge yields no latency or throughput win: `.image` already
  waits on `.final`, so the linker becomes eligible at `max(image, audio)` either way,
  and failure handling is identical (a failed lead parks `.image` and the linker under
  either wiring).
- Nothing else leaks across the plan→code boundary: `queue_capacity`, the `1.5x`
  multiplier, and `wait_priority` are not copied; `reasoning_effort` is explicitly
  dropped; the coder gets a fresh context window and its own model. Weight (and the
  claim owner key) are the sole holdovers. Epic approvals are already clean — phase
  workers launch with their own claims, and the epic launch monitor's intentional
  zero-weight override must not be touched.

## The one factual dispute, settled

The `__mus` report concluded the coder "almost certainly does not inherit" because no
launch edge connects planner to coder, and recommended shipping the plugin change
after a cheap probe. That is wrong, and the error is instructive: the accepted-plan
coder is not a standalone launch. It is a host-composed session successor
(`spawn_turn_agent_session_successor(..., suffix=PLAN_CHAIN_CODER_SUFFIX,
agent_session_role="code")`, `src/sase/plan_gate_turn/create.py:253-263`) — exactly
the attach path `__mus` itself acknowledged inherits weight. The lead re-verified
every leg at snapshot `af4254f967` / `fa74d83e`:

| Leg | Location | Verified behavior |
| --- | --- | --- |
| 1. Gate member copy | `src/sase/gate_turn/member.py:10-17` | `_GATE_INHERITED_METADATA_FIELDS` includes `queue_weight`, `queue_weight_explicit`, `runner_claim_owner_key`; the plan gate holds the planner's weight while approval commands run |
| 2. Session-attach copy | `src/sase/axe/run_agent_directive_metadata_build.py:370-379` | Copies the parent's weight unless the child is already explicit; **always** copies `runner_claim_owner_key` |
| 3. Follow-up copy | `src/sase/axe/run_agent_helpers_artifacts.py:289-299` | `create_followup_artifacts` unconditionally copies `inheritable_queue_weight(base_meta)` plus the owner key; `plan_followup_base_meta` (`run_agent_exec_plan_accept_models.py:113-122`) drops **only** `reasoning_effort` |
| 4. Rust lineage walk | sase-core `runner_capacity/claims.rs:255-283`, `candidate.rs` | When the candidate's weight is not explicit, `effective_weight = inherited_weight.unwrap_or(requested_weight)`: an active claim on the same owner key, or a `parent_timestamp` walk past non-explicit ancestors, restores the planner's `0.25` even if Python stops copying it |

`inheritable_queue_weight` (`src/sase/core/runner_slots/_queue_weight.py:36-70`)
deliberately re-marks a positive inherited weight as *implicit* so lineage claim reuse
keeps working — which is precisely what lets leg 4 re-derive `0.25`. The `__cdx`
report additionally ran isolated probes against the installed core confirming:
implicit coder `1.0` after a released `0.25` parent → effective `0.25`; explicit `1.0`
→ effective `1.0`; explicit `1.0` against a **live** `0.25` claim on the same owner
key → `active-claim-weight-conflict` (blocker exists at `candidate.rs:77`).

Two consequences every design must respect:

- A Python-only metadata tweak (implicit `1.0`) is insufficient — Rust re-inherits.
- An explicit `1.0` on the planner's copied owner key can hit the active-claim
  conflict — the coder needs a **fresh claim lineage**, not just a new number.

The leak is also wider than this swarm: `__cld` surveyed `~/.sase/prompt_history`
(12,855 prompts) and found 54 hand-authored `%q(w=…)` values, 50 of them at `0.3` or
below, sitting on read-mostly research/question prompts. Any of those can end in a
plan whose coder silently builds and tests at `0.1`–`0.3`. Under-counting load is the
dangerous direction (overcommit); this justifies a general fix, not a research-swarm
opt-out. Concrete live evidence: this very dispatch's `research.69.plan` is queued at
weight `1.0`, implicit — the workaround in action.

## Item 1 — recommended design: a plan→code weight boundary

Consensus mechanics (all three detailed designs — `__cld`, `__grk`, `__gem` — agree):

1. **The boundary is the plan→code transition**, identified by
   `PLAN_CHAIN_CODER_SUFFIX` / `agent_session_role == "code"` — not the agent's name,
   model, or any `research.*` substring. A coder after any lightweight planner has the
   same accounting problem.
2. **A weight the coder's own prompt authors wins** (e.g. `%q(w=…)` passed in
   `coder_prompt` at approval), including explicit zero where existing policy permits.
3. **Otherwise the coder runs at the default worker weight `1.0`** — never the
   planner's inherited weight.
4. **The coder gets a fresh `runner_claim_owner_key`** (the fakey convention: this
   member's artifacts-directory name). Merely not copying the key is insufficient —
   Rust falls back to the `parent_timestamp` walk; a copied key plus explicit `1.0`
   risks `active-claim-weight-conflict` while the gate's transfer claim is briefly
   live. A fresh key sidesteps both. The owner key is used only for capacity identity
   (plus a TUI field merge), so nothing else changes.
5. **Planning-phase continuations keep inheriting**: feedback replanner rounds
   (`--plan-N`, role `feedback`) and planning-phase question gates are still planning
   turns and correctly stay at `0.25`. Once the coder runs, its own follow-ups
   (questions, monitors, retries) inherit the **coder's** weight, not the planner's.
6. **Every approval route goes through one helper** (next to
   `inheritable_queue_weight`): gate approve/tale via
   `prepare_accepted_plan_successor`, direct `sase plan approve`, and the in-process
   successor path.
7. **Epic approvals are untouched** — add a regression test proving phase-worker
   defaults stay independent.

### Where the rule lives (the main design divergence, resolved)

Three proposals: a Python-only floor with an explicit `%q` prompt prefix (`__cld`), a
Python metadata stamp with an optional core boundary (`__grk`), and a core role
boundary plus Python skip-copy (`__gem`). Recommended: **`__gem`'s Option 1B, with
`__grk`/`__cld`'s fresh owner key** — i.e. do it properly once, core first:

- **sase-core:** treat `agent_session_role == "code"` as a weight-inheritance
  boundary in `runner_capacity`: `inherited_lineage_weight` returns `None` for a
  code-role candidate, and `lineage_record_weight_inner` stops walking at a code-role
  ancestor (so a coder's later follow-ups inherit the coder's weight, never walk past
  it back to `0.25`). Guard the owner-key fallback scan the same way. The wire already
  carries `agent_session_role` (`wire.rs:71`) and Python already populates it from
  scans (`_admission_capacity_records.py:250`) and candidate enrichment
  (`run_agent_wait_slot_candidate.py:402-404`) — **no wire schema bump**. Add tests
  next to the existing candidate/claims tests: released `0.25` planner → code
  candidate admits at `1.0` (`weight_source = "default"`); released `2.0` planner →
  code at `1.0`; `0.25` planner → `feedback` candidate still inherits `0.25`; coder
  follow-up inherits the coder's weight; explicit coder `%q(w=2)` admits at `2.0`
  ("authored").
- **sase:** ratchet `sase-core-revision.txt`; skip the weight copy in
  `_add_agent_session_metadata` and `create_followup_artifacts` when the resolved
  role is `code`; stamp the fresh owner key; forward `agent_session_role` into the
  synthetic candidate record too (`_admission_capacity_records.py:355` currently
  passes `None`). This satisfies `decisions:rust-core-required` (capacity policy is
  shared backend behavior; any frontend must see the same admission result) and keeps
  provenance honest: the coder's weight reports as **default**, not as a weight
  somebody authored — `__gem`'s strongest argument against `__cld`'s prompt-prefix
  variant, which would make the Capacity Inspector label a host default "explicit".
  If the planner must split delivery, `__grk`'s Python explicit-stamp
  (`queue_weight=1.0, queue_weight_explicit=True`, fresh owner key) is functionally
  sufficient alone (confirmed by `__cdx`'s probes) — but then record a
  `queue_weight_source` marker so the inspector does not misattribute it, and treat
  the core boundary as the durable invariant to land in the same cycle.

### Reset vs. floor (second divergence, resolved)

`__cld` proposed a floor — `max(inherited, 1.0)` behind a
`runner_slots.plan_coder_min_weight` config — so a deliberately heavy planner
(`w=2`) still yields a heavy coder. `__grk`, `__gem`, and `__cdx` proposed a reset to
the default `1.0`. Recommended: **reset**. Planner weight describes planning load,
not build/test load; the user can author a coder weight at approval; and reset is the
substrate `^plan-coder-weights` needs (role-based weights from config, not
inheritance). The difference only bites for inherited weights above `1.0` — 2 of the
54 authored weights in history. Call the heavy-planner drop out as an accepted
behavior change. **Add no new config key now**; `^plan-coder-weights` (scheduled
Dec 16) is the right home for configurability, and this task's helper should be the
single place that task later reads config from.

### The `%auto` in-process path (easy to miss)

When `%auto` resolves a tale plan synchronously, `continue_as_inprocess_successor`
loops into the next turn without re-entering runner-slot admission. Raising the
weight from `0.25` to `1.0` there would overcommit without admission. Recommended
default (`__cld` and `__gem` concur): **re-admit the coder record through runner-slot
admission before the provider starts**, or force the staged/detached successor path
when the weight would rise. The acceptable fallback is documented bounded overshoot
(accounting corrects immediately; new arrivals block), but prefer re-admission.

### Plugin flip (strictly after the host fix)

- Delete `_plan_queue` (`research_swarm.md:163-168`); point `.plan` (line 660) at the
  shared `#_queue` (`w=0.25`, same `runners`/`priority` passthrough).
- Raise the plugin's `sase>=` floor (currently `0.18.0`) to the release carrying the
  boundary, **in the same commit**. A plugin that flips first re-opens exactly the
  quarter-weight-coder leak `_plan_queue` was written to close.
- Update the tests that pin the exception (`tests/test_macro_loading.py` planner
  assertions, `tests/wheel_smoke.py`), plus README / `docs/macros.md` /
  `docs/configuration.md` / `AGENTS.md` wording that calls the planner the only
  member without `w=0.25`.
- sase docs: `docs/reference/macros/directive-launch.md` and
  `docs/config/agents-and-runners.md` both state that serial continuations inherit
  the session weight — add the plan→code exception.
- Live validation (`__grk`): one `plan=true, image=true` swarm; confirm `.plan` meta
  is `0.25` explicit, the approved `--code` meta is `1.0` with a different
  `runner_claim_owner_key`, and planner feedback rounds keep `0.25`.

## Item 2 — keep the linker's `.final` wait; fix the display instead

What the five reports established, in combination:

- **Ordering:** redundant, unanimously confirmed. No wave, latency, capacity, or
  failure-handling change from removal.
- **Data:** load-bearing, unanimously confirmed. The linker's step 1 requires exactly
  one `wait.artifacts` record with `wait_name = research.<id>.final` and the
  `research:<YYYYMM>/<name>/<name>__final.md` label; that record exists *because* the
  linker waits on `.final`. Removal fails closed → no publication on every companion
  run.
- **Cost of keeping it:** cosmetic only (`__cld` traced the exact TUI paths,
  `_agent_list_render_agent_status.py:199-224`): a two-target count row instead of a
  single-target badge, plus one extra WAITING ON roster row.

Replacement contracts proposed by the two "build it" reports, and why neither clears
the bar as the default:

| Replacement | Proposed by | Problem |
| --- | --- | --- |
| Transitive `wait.artifacts` (or a new `wait.upstream_artifacts` namespace) | considered by all, recommended by none | Changes a documented exact-producer API for every macro; violates `decisions:corpus-before-mechanism` |
| Companion `sase var set lead_report` on `.image`/`.audio`; linker reads the var, then `diagrams.source_ref`, then a sibling path | `__grk` | Adds LLM tool-call burden and new failure modes to the image/audio agents and couples the standalone `#research/image`/`#research/audio` macros to swarm plumbing (`__gem`'s 2D critique); a forgotten var silently degrades to path guessing |
| `agents["research.<id>.final"].artifacts` (upstream output variables, shipped in sase 0.18.0, available without a wait) plus a `sase artifact list --agent … --kind markdown --explicit --json` fallback | `__gem` (2C) | Best mechanism if removal is required, but has real edge cases: `SASE_AGENT_VAR_UPSTREAMS_JSON` is not persisted across linker relaunches, hardcodes the lead's launch-time artifacts dir (stale after a lead rerun/recovery), and the CLI fallback is exact-string agent matching — not the session-aware producer resolution `wait.artifacts` uses, so a lead promoted into a multi-turn session (question follow-up, handoff) can be missed (`__cdx`'s caveat). The wait-based channel survives all of these today |

**Recommended default (3 of 5 researchers, and the lead):** withdraw item 2 as
written.

1. Keep `%wait:research.{@1}.final` on the linker. Add a Jinja comment on the linker
   segment stating it is the artifact channel for `#_report_records`, not an ordering
   edge, and must stay even when `.image`/`.audio` run; give the tests that pin the
   wait matching assertion messages so a future implementer hits the explanation, not
   a mystery pin.
2. Fix the actual annoyance generally: a **TUI implied-wait collapse** — a target T of
   waiter W is *implied* when another of W's authored targets transitively waits on
   T; drop implied targets from the single-target test and the counts, and show them
   dimmed or as "via image" in the WAITING ON roster. This fixes every diamond-shaped
   workflow, not just this macro, using authored wait lists (stable display). If
   other frontends should show the same reduction, the graph reduction belongs in
   sase-core. File as its own feature bead (through `/sase_new_task`), not as part of
   this change.

**Fallback if the honest DAG is wanted anyway** (Bryan may simply want the wait list
to state true data flow): use `__gem`'s 2C, with these constraints folded in from
`__cdx` and `__grk`: generalize the condition to `run_visual or audio` (a
`diagrams=true, image=false` run still creates `.image`; audio-only has the identical
shape); keep `%wait:…final` for bare `linker=true`; keep the linker fail-closed (the
fallback selects only the exact expected `__final.md` label and never recovers by
picking the newest report globally); ship the sase-side upstream-refresh hardening
(persist/refresh upstream vars across relaunch and lead rerun) in the same change;
and test all four flag combinations plus a lead-promoted-to-session case with runtime
artifact context derived from the real wait expansion — not a fixture that smuggles
the removed predecessor back in.

## Requirement adjustments (explicit)

| # | Original requirement | Adjustment | Why |
| --- | --- | --- | --- |
| A1 | "coder… may already be the case" | Premise corrected: the coder **does** inherit today; the fix needs sase + sase-core work, generalized to every plan→code transition | Verified in four reports and re-verified by the lead (table above) |
| A2 | Give `.plan` weight 0.25 | Ship order is load-bearing: host boundary first, plugin flip + `sase>=` floor bump second, same commit | A flipped plugin on an older host re-opens the quarter-weight coder |
| A3 | (implicit) coder weight semantics | Reset to default `1.0` (coder-authored weight wins), not a floor; heavy planners (`w>1`) no longer pass weight to coders — accepted change; no new config key (defer to `^plan-coder-weights`) | Planner weight describes planning load; 2 of 54 historical weights exceed 1 |
| A4 | (implicit) | The `%auto` in-process successor must re-admit (or detach) when the weight rises | It currently never re-enters admission |
| A5 | Drop linker's `.final` wait when image runs | Withdrawn as written: keep + document the wait; file a separate TUI implied-wait-collapse feature. If removal is insisted on, use the `agents[…].artifacts` + fallback contract, extended to `run_visual or audio` | The wait is the report-delivery channel; removal risks publication for zero scheduling benefit |

## Open questions, each with a recommended default

1. **Core boundary in the first PR, or Python-only first?** Default: one train — core
   role boundary first (no wire bump), ratchet `sase-core-revision.txt`, then the
   Python skip-copy + fresh owner key. If split is forced, `__grk`'s explicit stamp
   is an acceptable interim **only** with a recorded host-default weight source.
2. **Reset or floor?** Default: reset to `1.0`; coder-authored `%q(w=…)` wins.
3. **New config key now?** Default: no — `^plan-coder-weights` adds configurability
   to this task's single helper.
4. **`%auto` in-process coder?** Default: re-admit through runner-slot admission
   before the provider starts; force the staged path if re-admission is invasive.
5. **Gate transfer claim weight?** Default: leave it at the inherited planner weight
   in v1 (brief overlap with the coder's fresh claim is harmless); revisit only if
   approved coders visibly re-queue.
6. **Planning feedback / question follow-ups?** Default: keep inheriting the
   planner's `0.25` — they are still planning turns.
7. **Item 2 disposition?** Default: keep the wait + document; file the TUI
   implied-wait collapse as a separate feature bead; adopt the `__gem` 2C fallback
   only if Bryan still wants the edge gone after seeing the display fix.
8. **If the edge is removed, audio-only too?** Default: yes — `run_visual or audio`,
   keeping `.final` for bare `linker=true`.

## Rollout plan

1. **PR 1 — sase-core:** code-role weight-inheritance boundary in
   `runner_capacity/{claims,candidate,snapshot}.rs` + unit tests. No wire schema
   bump.
2. **PR 2 — sase:** revision ratchet; skip-copy at the code role in
   `_add_agent_session_metadata` and `create_followup_artifacts`; fresh
   `runner_claim_owner_key`; role on the synthetic candidate; `%auto` re-admission;
   docs (`directive-launch.md`, `agents-and-runners.md`); Python + fakey E2E tests
   (planner `0.25` → coder `1.0` across gate approve, direct approve, in-process;
   feedback keeps `0.25`; coder override wins; epic phase workers unchanged).
3. **PR 3 — sase-research-artifacts:** delete `_plan_queue`, `.plan` → `#_queue`,
   `sase>=` floor bump, test/docs updates, plus the linker-wait documentation comment
   and test assertion messages. Verify with `sase tool run check` in the plugin repo.
4. **Separate feature bead:** TUI implied-wait collapse.
5. **Live validation:** one `plan=true, image=true` swarm as described above.

## Provenance

Consolidated from the five swarm reports in this directory (each read through its
registered `sase artifact read` reference) and the lead's own verification at the
same snapshots: sase `af4254f967` (`gate_turn/member.py`,
`run_agent_directive_metadata_build.py`, `run_agent_helpers_artifacts.py`,
`run_agent_exec_plan_accept_models.py`, `plan_gate_turn/create.py`,
`_queue_weight.py`, `_admission_capacity_records.py`, `run_agent_refs.py`), sase-core
`fa74d83e` (`runner_capacity/candidate.rs`, `claims.rs`, `wire.rs`),
`sase-research-artifacts` `b59d7bf` (`research_swarm.md` queue macros 159–168,
linker 342–343, plan segment 660). Governing decisions:
`decisions:rust-core-required`, `decisions:corpus-before-mechanism`,
`decisions:handoffs-end-through-host-completion`. The figure and its source
(`plan_chain_weight__grk.{mmd,svg,png}`) are carried over from the `__grk` report
unchanged; the `__grk` linker-wait figure was not carried over because this report's
recommendation keeps the wait.
