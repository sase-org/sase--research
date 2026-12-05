# Adding `plan=true` and a `research.<id>.plan` agent to `#research_swarm`

_Researcher cld · 2026-12-05 · Task: `sase#^plans-in-research-swarms` (in `~/bob/sase.md`)._

## Bottom line

**Build it. It is a good idea, and it costs less than it looks.** Prompt history shows
that `plan=true` would automate something the user already does by hand after about a
third of all swarms. That hand-typed follow-up is almost always a mechanical
restatement of the swarm prompt. It is also already queued *before* the user reads the
research, so the human checkpoint is already the plan-approval gate, not a read of the
report. Moving the follow-up into the macro therefore removes typing and guesswork
without removing review.

I would keep the overall shape of the request (an opt-in `plan` flag that adds a
`research.<id>.plan` clan member) and change six details. Each is listed under
[Requirement adjustments](#requirement-adjustments):

1. Put the planner instructions in a reusable **`#research/plan` companion macro**, the
   way `#research/audio`, `#research/image`, and `#research/diagrams` already work. The
   swarm segment stays thin, and the same macro covers the roughly 19% of follow-ups
   that are custom.
2. The planner **waits only on `research.<id>.final`**, never on the linker. That
   matches the user's current habit and lets planning run in parallel with
   image/audio/linker.
3. Replace the blanket "I agree with all of the requirements" with a **structured
   contract**. The report's called-out adjustments are adopted. Its open questions
   become plan `decisions:` with the report's recommendation as the default. Memory
   changes become a memory decision that defaults to *no*. A "don't build this" verdict
   produces no plan.
4. **Fix two plumbing gaps** that `plan=true` exposes:
   - The lead does not register its report when the linker is off.
   - The swarm's shared `w=0.25` queue weight would leak into the planner's coder
     session.
5. **Stay manual.** Add no `plan_auto` input in v1. `%auto` on these follow-ups fell
   from 69% (October) to 2 of 72 (November and December).
6. The plan **links back to the research** through the plan `links:` inlet
   (`derives-from`). That gives durable lineage on top of the automatic `read` link.

No change to sase or sase-core is needed. The whole change lives in the
`sase-research-artifacts` plugin, and every mechanism it relies on (`#plan`, plan
`decisions:`, the plan `links:` inlet, `%if(should_run=…)`, `wait.artifacts`) already
ships at the plugin's `sase>=0.18.0` floor.

## What the user does today

### Evidence from prompt history

I scanned `~/.sase/prompt_history/{2609..2612}.json` for typed prompts that contain
`#plan` and a `%w`/`%wait` on a `research.<id>.final` or `.linker` agent. Prompts were
deduplicated by exact text. These are regex heuristics, so treat the counts as close
estimates.

- **Swarm prompts:** 337 `#research_swarm` prompts since September.
- **Plan follow-ups:** 121 unique `#plan` follow-ups waiting on a swarm member, so about
  36% of swarms get one. By month: October 48/118 (41%), November 64/151 (42%),
  December so far 8/28.
- **Model:** `%m:@xlarge` in 117/121. Two used `claude-fable-5`, one `gpt-6-astra`, one
  had none.
- **Wait target:** `.linker` in 117/121 and `.final` in 4/121. However, every follow-up
  since 2026-12-02 (`7d`, `7g`, `7r` twice) waits on `.final`. **The current preference
  is `.final`** and reading `<name>__final.md`.
- **`%auto` (auto-approve the plan):** September 1/1, October 33/48, November 1/64,
  December 1/8. The user stopped auto-approving these plans in November.
- **Template phrases:**
  - "I agree with all of the requirements": 100/121.
  - `#beau`: 93/121.
  - "splitting up this work": 41/121.
  - The memory-file carve-out ("except for any sase memory file changes…"): 30/121.
    These are all recent, so it is now part of the standard template.
- **How mechanical is it?** I paired each follow-up with the nearest earlier swarm
  prompt and compared them after stripping template and boilerplate lines. The median
  `difflib` ratio is **0.97**:
  - 98/121 round to ≥ 0.9, a restatement of the swarm prompt plus the template.
  - 14/121 round to ≤ 0.5, genuinely custom. For example, "implement the E1 epic described
    in `auto_autonomy_epic_roadmap.md`", or follow-ups that add or change requirements.
- **Cancellations:** 7/121 follow-ups were cancelled.

### The `7r` swarm in this task, observed live

- Researcher reports were registered 07:03–07:15 local. The lead registered
  `album_subtrack_hierarchy__final.md` at 07:28.
- The user typed the follow-up from the task's clip at **07:19**, before the lead had
  finished. It used `%w:research.7r.final` and a literal `<research>__final.md`
  placeholder because the file name did not exist yet. Earlier follow-ups (`7d`, `7g`)
  hard-code the final file name.
- The follow-up is running right now as **`research.7r.final.w0`**. It has no clan, no
  tribe, and queue weight 1.0. That is the baseline this feature replaces.

### What this means for the design

- "I agree with all of the requirements recommended in that research file" is a
  **pre-commitment made before reading**, not a judgment made after reading. The real
  review happens at the plan gate. A fresh user launch without `%auto` is Manual, and
  `sase agent show research.7r.final` reports "Manual: every plan, epic, and question
  waits for you". The plan gate offers Approve, Commit, Reject, and Feedback
  (`src/sase/plan_approval_choices.py`).
- The one thing the manual flow does badly is **naming the report**. The user writes a
  placeholder or a guessed file name. The macro can hand the planner the exact
  registered artifact instead.

## Is this a good idea?

Yes. It is a small, opt-in, low-risk feature with good evidence behind it.

### What it buys

- **Less typing.** It removes an 8–12 line follow-up after about 36% of swarms.
- **Exact input.** The planner receives the lead's registered report from
  `wait.artifacts` (label plus a `file:explicit:` fallback ref), instead of
  `<research>__final.md` and "find it in the research sidecar".
- **Consistent policy.** The memory carve-out, the `@xlarge` model, and "you own the
  splitting" are applied every time, not only when remembered: the carve-out appears in
  only 30 of the 121 historical follow-ups.
- **Visibility.** A clan member that is waiting on the user (asking, awaiting plan
  review, or failed) outranks the clan's other statuses (glossary: *Agent Clan*). The
  research clan's row therefore reads "awaiting plan review" until the user acts.

### What can go wrong, and the mitigation for each

- **The research says "don't build" or "not yet".** The research prompt explicitly
  asks "Is this a good idea?", so this will happen. An unconditional planner would
  then plan something the report argued against. *Mitigation:* a no-go exit in the
  planner contract. It proposes no plan and ends with a short explanation (or asks one
  question, if a single answer unblocks a plan).
- **The follow-up needed custom instructions** (about 12–19% of the history).
  *Mitigation:* `plan` stays opt-in, and the standalone `#research/plan` macro serves
  those cases with whatever text the user writes around it.
- **Adjustments get adopted silently.** The blanket "I agree with all requirements"
  lets the planner adopt every adjustment and settle every open question without the
  user seeing it. In `7r`, for example, the report lists 9 explicit requirement
  adjustments, a memory-work section "with Bryan's approval", and 4 "Open questions for
  Bryan". The manual follow-up answers none of the open questions. *Mitigation:* map
  open questions and memory work onto plan `decisions:` (see
  [the planner contract](#the-planner-contract)). The user approves or overrides them
  at the plan gate they already use.
- **The research clan stays open longer.** If the planner is a clan member, the clan
  stays non-terminal through plan review and the tale coder, because session
  successors keep `agent_clan`. I confirmed this on `bob-cli-fl.land--N` coder members.
  A whole-clan `#fork:research.<id>` would then wait for the coding too. Prompt history
  has 0 whole-clan research forks against 7 member forks, so this cost is theoretical
  for this user, but it should be documented.
- **Queue-weight leak.** Gate-turn members inherit `queue_weight`
  (`src/sase/gate_turn/member.py:10-17`), and so does re-exec metadata. A planner
  admitted through the swarm's shared `#_queue` (`w=0.25`) would probably hand that
  quarter weight to the coder that runs builds and tests. I did not trace the coder
  member itself; every coder member on disk has weight 1.0, but none descends from a
  0.25-weight planner. *Mitigation:* give the planner its own queue line at the default
  weight.
- **No report to hand over.** The lead only registers its report when the linker runs
  (the registration step is inside `{%- if run_linker %}`). With `plan=true` and no
  image/audio/linker, `#_report_records` would be empty and the planner would stop.
  *Mitigation:* the lead also registers when `plan` is set.

## Design choices

### D1 — Where the planner instructions live: a companion `#research/plan` macro

- **Inline segment text in `research_swarm.md`.** Simplest, but it is useful only inside
  swarms, and the swarm file is already 624 lines.
- **A companion macro `#research/plan` (recommended).** This matches the established
  companion pattern: `#research/audio` is referenced from the audio segment and also
  works standalone with an explicit `@research:` input. It also gives the custom cases
  a one-liner instead of today's template paragraph:

  ```text
  +bob-cli <custom request> #research/plan @research:202612/x/x__final.md %m:@xlarge
  ```

  It works for single `#research` reports and for planning an old swarm after the fact,
  and the macro can be tested on its own.
- **A sase-level "follow-up template" directive (`%then:` or similar).** Rejected for
  now. One plugin flag is enough evidence; a general mechanism should wait until a
  second consumer needs it.

### D2 — What the planner waits on: `.final` only

- `.final` matches the user's practice since 2026-12-02. It starts planning as soon as
  the content exists, and runs in parallel with image, diagrams, audio, and linker. The
  linker's contract forbids changing meaning ("add no new claims… neither soften nor
  strengthen"), so waiting for it gains no content.
- Following the `#research/audio` precedent, the planner should **use `<name>__final.md`
  even if `<name>.md` has since appeared**, so the input does not change during the run.
- Waiting on the linker would add image and linker latency for a prettier copy that the
  planner does not need. Rejected.

### D3 — Where the planner's context comes from: a fresh read, not `#fork`

- `#fork:research.<id>.final` would inject the lead's whole transcript: five reports
  plus the lead's own research. That is a large share of context gone before the
  planner starts exploring the target repo, which is the part of planning that needs
  the room.
- A fresh agent that reads the consolidated report is what the user does manually
  today, and it works. It also gives the research an independent check against the
  code.
- An audited `sase artifact read` automatically records the plan's `read` link to the
  research ("SASE derives your plan's links from the artifacts you read this turn").

### D4 — Who plans: a separate agent, not the lead

Having the lead run `#plan` after writing its report looks cheaper, but it breaks
publication:

- Proposing a plan turns the lead into a plan → coder session.
- The image and audio members use `#fork:research.<id>.final`. A bare-name `#fork` bound
  to a plain agent "is recorded as a session wait, so a later promotion of that parent
  into a session keeps the fork waiting through review and coding" (macro built-ins
  docs). The linker waits on the lead the same way.
- The infographic, audio, and published report would then all wait on plan approval
  and coding.

Rejected.

### D5 — Clan membership: in the clan, as requested

Use `%id(plan, clan=research.{@1})`, like the image, linker, and audio members. This
keeps the requested name, puts the plan review on the research clan's row, and keeps
everything about one request in one place. The cost (the clan and the `research` tribe
row stay alive through review and the tale coder) is acceptable given zero whole-clan
forks in history.

If it ever annoys, the fallback is hood-only naming: `%id:research.{@1}.plan` without
`%clan`. That reproduces today's `research.7r.final.w0` behavior under a better name.
Also update the `research` tribe description in `default_config.yml`. It currently says
these agents "ship durable reports instead of code changes", which is no longer true
when `plan=true`.

### D6 — Queue admission: the swarm's `runners`/`priority`, default weight

Add a `_plan_queue` local macro that mirrors `_queue` but drops `w=0.25`. It honors
`runners` and `priority` and admits at the default weight of 1.0, the same as today's
manual follow-up. A planner → coder session is ordinary coding work, so it should not
inherit the quarter weight tuned for report-writing members.

### D7 — Model: `plan_model`, default `@xlarge`

117/121 follow-ups use `@xlarge`. The open `^escalate-stranded-and-qs` task also says
agents at `large` or below should escalate before proposing plans. An `@xlarge` default
avoids that problem.

### D8 — Autonomy: manual only in v1

- Do **not** add `plan_auto` yet. The data shows the user moved away from
  auto-approving these plans.
- Note for later: a call-site `%auto` will not reach the planner. Text before a sole
  swarm reference attaches only to the first generated segment (the `cdx` researcher),
  so auto-approval would need its own input, such as `plan_auto: bool` emitting bare
  `%auto`. That is the only spelling the user has ever used here (38/38).

### D9 — No `plan_note` input in v1

The custom follow-ups depend on what the research found ("implement E1 of the
roadmap"), which is unknowable at swarm launch. Instructions that are known at launch
fit in the swarm prompt, or in the standalone macro after the research lands. Revisit
this only if the user starts adding planning-only text to swarm prompts.

### D10 — Name: keep `research.<id>.plan`

Proposing a plan creates a `--plan` gate turn, so the row reads
`research.7r.plan--plan`. `.planner` would read a little better, but the user asked for
`.plan`, it matches the flag, and the stutter is cosmetic.

## The planner contract

This is what `#research/plan` should tell the agent. Each point fixes a gap observed in
the manual flow or the `7r` report.

1. **Find exactly one report.**
   - With an explicit `@research:` ref, use exactly that report.
   - Otherwise use the single `research.<id>.final` entry in the registered-report list
     above.
   - Read it with `sase artifact read`. If the `research:` label does not resolve from
     this project, fall back to its `ref` (`file:explicit:…`). Research sidecars are
     per project: from the `sase` workspace, `research:202612/album_subtrack_hierarchy/…`
     resolved as *missing*, while its `file:explicit:` ref worked.
   - Do not read researcher drafts or chat transcripts. Stop on a missing or ambiguous
     report instead of guessing.
2. **The research is finished.** The request text is the swarm's brief ("Can you do
   some research…", "critique…"). It has been answered, so do not repeat the research
   or write a report.
3. **Go / no-go.** If the verdict is "don't build", "not yet", or blocked on something
   outside this repo, do not propose a plan. Use `/sase_questions` only if a single
   answer would unblock a plan. Otherwise end the turn with a short explanation citing
   the report.
4. **Requirements.**
   - The requester accepts the report's recommended solution and every requirement
     adjustment it explicitly calls out. Build on them; do not relitigate them.
   - Verify load-bearing claims against the code. Where the code contradicts the report,
     follow the code and say so in the plan.
5. **Open questions become decisions.**
   - Each question the report leaves for the requester becomes a plan `decisions:`
     entry, with the report's recommendation (or your defended default) as `default`.
   - Plans allow at most five decisions. Put the most important first and memory
     decisions last.
   - Ask now with `/sase_questions` only when the answer changes the tier, the phase
     graph, or the architecture. This is the existing `/sase_plan` rule.
6. **Memory carve-out.** Any memory or agent-instruction change the report proposes is
   out of scope unless the request explicitly asks for it. Carry it as a memory decision
   authored with `/sase_memory_write`, defaulting to not making the change. This
   encodes the user's standard carve-out with the mechanism `/sase_plan` already has.
7. **You own the split.** Choose the tier, phases, and sizes yourself; the report's
   phasing is input, not a mandate. If the report sequences several epics or stages,
   plan the first independently landable one and list the rest as follow-ups. That is
   what the user did by hand in the "implement the E1 epic" follow-ups.
8. **Lineage.** Add a `links:` entry `{ref: <research label>, relation: derives-from,
   description: …}`. If `sase plan propose` rejects it (for example, when the label
   does not resolve), drop it; the audited read already records a `read` link.
9. **Then propose:** `#plan`. This is the built-in in sase's `default_config.yml`
   ("…use your `/sase_plan` skill… submit it with `sase plan propose`…").

## Requirement adjustments

These change or add to the task as written ("add `research.<id>.plan` agent and
`plan=true`"):

- **A1 (new): a companion `#research/plan` macro holds the planner contract.** The swarm
  segment references it. *Why:* reuse for custom and single-report cases; follows the
  existing companion pattern (D1).
- **A2 (clarified): the planner waits on `research.<id>.final` only** and reads
  `__final.md` even after `<name>.md` exists. *Why:* the user's current practice; no
  added latency; the linker cannot change meaning (D2).
- **A3 (new): the lead registers its report whenever `plan` is set, even without a
  linker.** *Why:* otherwise the planner has no input when image, audio, and linker are
  all off.
- **A4 (new): the planner uses its own `%q` without `w=0.25`.** *Why:* the planner
  session's coder is ordinary coding work, and gate members inherit `queue_weight` (D6).
- **A5 (new): a `plan_model` input, default `@xlarge`.** *Why:* 117/121 follow-ups; the
  `^escalate-stranded-and-qs` direction (D7).
- **A6 (changed): replace the blanket "I agree with all requirements" with the
  structured contract.** Adjustments are adopted, open questions become decisions,
  memory changes become a memory decision that defaults to no, and a no-go verdict
  produces no plan. *Why:* keeps the user's policy but makes each adoption reviewable
  at the gate the user already uses.
- **A7 (new): plan → research `derives-from` link.** *Why:* durable lineage beyond the
  `read` link.
- **A8 (explicit non-goals for v1): no `plan_auto`, no `plan_note`, no
  `plan=true`-by-default.** *Why:* data (D8, D9); about 64% of swarms get no plan.
- **A9 (housekeeping): update the `research` tribe description, plugin docs, and
  CHANGELOG** for the new member.
- **A10 (optional, recommended): one sentence for the lead when `plan` is set.** For
  example: "A planning agent will turn your recommendation into an implementation plan.
  State the verdict plainly and give every open question a recommended default." *Why:*
  in `7r`, some open questions had no default ("either works"). The risk of biasing the
  lead is small because the research prompt already demands a recommended solution, and
  the independent researchers never see the sentence.

## Recommended solution

### `research_swarm.md` changes

New inputs:

```yaml
  - name: plan
    type: bool
    default: false
    description:
      After the lead researcher finishes, launch `<clan>.plan`, which reads the lead's
      report and proposes an implementation plan for your review through
      `#research/plan`. Runs alongside the image, audio, and linker agents and never
      implies them.
  - name: plan_model
    type: model
    default: "@xlarge"
    description: Model alias or provider model for the `<clan>.plan` agent.
```

New local macro, next to `_queue`:

```yaml
  _plan_queue:
    description:
      Runner-queue admission for the planner session at default weight; its coder
      inherits this claim.
    content: |-
      %q({% if runners is not none %}{{ runners }}{% else %}1.5x{% endif %}{% if priority is not none %}, priority={{ priority }}{% endif %})
```

Lead segment: widen the registration step from `{%- if run_linker %}` to
`run_linker or plan`, keeping the "Do not create `<name>/<name>.md`" note under
`run_linker` only. Optionally add the A10 sentence under `{% if plan %}`.

New last segment, after audio:

```text
%if(should_run={{ plan }}) %id(plan, clan=research.{@1}) %m:{{ plan_model }}
%wait:research.{@1}.final #_plan_queue

You are the planning agent for a research swarm. The request below was the swarm's
research brief; the lead researcher, `research.{@1}.final`, has already answered it.
Plan the implementation its report recommends.

Original request (context; already researched):

{{ prompt }}

The lead researcher's registered report:

#_report_records

#research/plan
```

`{{ prompt }}` carries the request's own context pointers (for example, "See the
`^album-subtracks` task…") and snippets such as `#beau`. The `+project` call-site tag is
inherited by every generated segment, so the planner and its coder run in the same
project the researchers studied.

### New `research_plan.md` (`#research/plan`)

The macro has no inputs. Its body states the [planner contract](#the-planner-contract)
in about 40–60 lines and ends with `#plan`. It should open with the same two invocation
modes `#research/audio` documents:

- **Explicit `@research:` ref:** use exactly that report.
- **Launched by a swarm:** use the registered `.final` entry above.

### Tests in the plugin's `tests/test_macro_loading.py`

- `plan=false` adds nothing (all existing segment counts unchanged).
- `plan=true` adds exactly one `%id(plan, clan=research.{@1})` segment:
  - it has `%m:@xlarge`, `%wait:research.{@1}.final`, and no other waits;
  - it has no `w=0.25` and contains `#research/plan` and the report-records block.
- A `plan_typed_launch_units` edge test in the style of the audio planner-edges test:
  the planner's waits are exactly the lead's, across linker/image combinations.
- `plan=true` with no linker: the lead contains `sase artifact create`, still writes
  `<name>/<name>.md`, and lacks the linker's "Do not create" note.
- `plan_model` routes to the planner only.
- Everything on gives ten segments; update the nine-segment test.
- The standalone `#research/plan` loads, has no inputs, and mentions `@research:`, the
  no-go exit, the memory decision, and `#plan`.
- Update the wheel-contract and resource lists for the new macro file.

### Docs

Plugin `README.md`, `docs/macros.md`, the `AGENTS.md` architecture bullet (macro list),
and the `research` tribe description.

### Live validation after landing

1. `sase autonomy explain --prompt '#research_swarm(plan=true):: test'` reports the
   planner as Manual.
2. Run one small real swarm with `plan=true`. Check that:
   - the clan row shows plan review;
   - `sase artifact link` lists `read` and `derives-from` rows for the plan;
   - after approval, the coder member shows `agent_clan=research.<id>` and
     `queue_weight` 1.0.

## Side finding (pre-existing, outside this task)

Research-swarm lineage derivation is stale.
`src/sase/artifact_links/derive/_research_lineage.py` only recognizes `__a`/`__b`
sibling suffixes. Swarms now write `__cdx`, `__cld`, `__grk`, `__mus`, and `__gem`, and
the lead is `<name>__final.md`. The lookup `<stem>__a.md` from a `x__final` stem never
matches, so the documented "research lead `derives-from` its swarm siblings" link never
fires for current swarms. `docs/reference/artifact-links.md` repeats the `__a`/`__b`
claim.

## Evidence and provenance

- **Plugin and macros read:**
  - `sase-research-artifacts` `src/sase_research_artifacts/xprompts/research_swarm.md`
    (624 lines), `research_audio.md`, `default_config.yml`, and
    `tests/test_macro_loading.py`.
  - `sase macro show` for `plan`, `beau`, `research`, and `research/prompt`.
- **sase docs:**
  - `docs/reference/macros/multi-agent-prompts.md` (macro swarms, call-site tag
    inheritance, `plan_file`/`artifacts` variables) and `built-ins.md` (`#fork` session
    waits).
  - `directive-launch.md` (`%auto` profiles), `runner-slots.md`, `work-units/plan-format.md`
    (decisions cap of five, the `links:` inlet), and `artifact-links.md`.
- **sase code:**
  - `src/sase/gate_turn/member.py`, `src/sase/axe/run_agent_directive_metadata_preserved.py`,
    and `src/sase/plan_approval_choices.py`.
  - `src/sase/macros/skills/sase_plan.md` and
    `src/sase/artifact_links/derive/_research_lineage.py`.
- **Version check:** plan `decisions:` first shipped in sase `v0.18.0`, and the plan
  `links:` inlet in `v0.17.0`. Both are within the plugin's floor.
- **Live state:**
  - `sase agent list`/`show` for `research.7r.*` and `research.7r.final.w0`.
  - `sase artifact list` for `research.7r.*` registrations; `sase artifact read` of the
    `7r` lead report (sections: Verdict, Requirement adjustments, Memory work, Open
    questions).
  - Coder `agent_meta.json` files for `agent_clan`/`queue_weight` inheritance.
- **Prompt history:** `~/.sase/prompt_history/2609–2612.json`, typed entries, with regex
  and `difflib` heuristics as described above.
- **Not verified:** whether the post-approval *coder* member inherits a non-default
  `queue_weight` (only gate members and re-exec metadata were confirmed). The A4
  mitigation makes the question moot.
