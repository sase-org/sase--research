# A plan companion for research swarms

> **Research query:** What is the best way to add a `research.<id>.plan` agent and a
> `plan=true` option to `#research_swarm`, as described in the `^plans-in-research-swarms`
> task in `~/bob/sase.md`? Is the plan a good idea, or would a different approach be
> better? Call out any justified adjustments to the requirements, and end with a
> recommended solution.

![Infographic "From research to a reviewable plan": with plan=true, the lead's .final report feeds both publication (image, audio, linker) and a separate .plan agent that ends at human plan review, alongside prompt-history stats, review guardrails, and the two plumbing fixes](research_swarm_plan_companion_infographic.png)

## Bottom line

**Build it, as an opt-in companion, entirely in the `sase-research-artifacts` plugin.**
All four researchers independently reached the same core shape, and
[the lead's code verification](#how-the-swarm-works-today) confirms every load-bearing
claim behind it:

- Add `plan: bool = false` and `plan_model: model = "@xlarge"` to `#research_swarm`.
- When `plan=true`, emit one extra segment: `%id(plan, clan=research.{@1})`, waiting
  **only** on `research.{@1}.final` — never on the linker, image, or audio agents, and
  never implying them.
- The planner is a **fresh agent** that reads the lead's registered report through
  `wait.artifacts` + `sase artifact read` (no `#fork`), verifies the recommendation
  against the target repository, and ends with `#plan` so the normal
  `/sase_plan` → `sase plan propose` → plan-gate lifecycle applies.
- Put the planner's instructions in a reusable companion macro, **`#research/plan`**,
  following the existing `#research/audio` / `#research/image` pattern; the swarm
  segment stays thin.
- Fix two plumbing gaps the flag exposes: the lead currently **registers its report
  only when the linker runs**, and the swarm's shared queue weight (`w=0.25`) would
  **leak into the planner's coder session** through metadata inheritance (see
  [the queue-inheritance diagram](#figure-queue-inheritance)).
- Replace the manual prompt's blanket "I agree with all of the requirements" with a
  [structured contract](#the-planner-contract): adopt the report's called-out
  adjustments, turn its open questions into plan `decisions:`, keep memory changes
  behind a memory decision that defaults to *no*, and allow an honest no-plan outcome
  when the research says don't build. The human endorsement is the plan-approval gate,
  which the user already uses.
- No `%auto`, no `plan_auto`, no `plan_prompt` in v1. No sase-core change.

## What this automates

The `^plans-in-research-swarms` task in `~/bob/sase.md` points at two clips from the
same morning. The first launches a research swarm
(`#research_swarm(lead_model=claude-fable-5, gemini=true, grok=true, muse=true,
image=true, …)`) asking for a recommended solution. The second — typed by hand —
launches the planner:

```text
+bob-cli I want to add support for "album subtracks". Can you help me implement this?

- See the ^album-subtracks task in the ~/bob/bob.md file for context.
- Review the <research>__final.md file in the research sidecar repo for context and
  inspiration before planning. I agree with all of the requirements recommended in that
  research file (except for any sase memory file changes, which should only be
  implemented if I approve them or explicitly asked for them in this prompt), but keep
  in mind that you are responsible for planning and splitting up this work
  appropriately.
- #beau

#plan %m:@xlarge %w:research.7r.final
```

Researcher **cld** quantified how routine this is by scanning
`~/.sase/prompt_history/{2609..2612}.json` (regex + `difflib` heuristics, so close
estimates, not exact counts):

- **337** `#research_swarm` prompts since September; **121** unique `#plan` follow-ups
  waiting on a swarm member — about **36%** of swarms get one.
- **117/121** used `%m:@xlarge`.
- **117/121** historically waited on `.linker`, but **every follow-up since
  2026-12-02 waits on `.final`** — the current preference, matching the clip.
- The median similarity between a follow-up and its swarm prompt (template stripped) is
  **0.97**; 98/121 are ≥ 0.9 (mechanical restatements), 14/121 are genuinely custom
  (for example "implement the E1 epic described in the roadmap report").
- `%auto` on these follow-ups collapsed from 33/48 in October to **2 of 72** across
  November and December: the user stopped auto-approving these plans.
- The memory carve-out sentence appears in only 30/121 follow-ups — but in all of the
  recent ones. The clip's follow-up was typed at 07:19, **before the lead finished at
  07:28**, using a `<research>__final.md` placeholder because the file did not exist
  yet.

Two conclusions follow directly. First, the follow-up is almost always a mechanical
restatement, so automating it removes typing and the error-prone report-name guessing
without removing anything of value. Second, "I agree with all of the requirements" is a
**pre-commitment made before reading the report**, not a judgment made after it: the
real human checkpoint is already the plan-approval gate. The feature should encode that
honestly rather than pretending review happened at launch time.

## Is this a good idea?

**Yes.** All four researchers answered yes independently, for converging reasons:

- It automates a proven, high-frequency manual flow whose hand-typed form is where
  context gets dropped: wrong or placeholder report names, forgotten carve-outs,
  forgotten model override.
- It hands the planner an **exact input** — the registered artifact with a
  `file:explicit:` snapshot fallback — instead of "find `<research>__final.md` in the
  sidecar".
- Research and planning are genuinely different deliverables (challenge the premise
  vs. verify the direction against the repo and bound the work), and a separate agent
  gives planning a fresh context window. The fresh-read design also gives the research
  an independent check against the code — while remaining honest that a planner
  conditioned on the synthesis is not an independent reviewer and can inherit its
  mistakes.
- Clan membership keeps provenance: the plan, its gate, and its outcome stay attached
  to the swarm that produced the evidence, and a clan member awaiting plan review
  surfaces on the research clan's row.

It is a good idea **only** with these guardrails, which all four reports converged on:

- **Opt-in, never default.** Most research ([about 64% here](#what-this-automates))
  produces no plan; surveys have nothing to plan; an `@xlarge` planner plus a surprise
  plan gate on every swarm would be cost and spam. This also preserves the `plan=false`
  workflow for research the user wants to read before any planning starts.
- **No pre-endorsement.** Do not bake in "I agree with all of the requirements";
  encode the [structured contract](#the-planner-contract) instead and let the plan gate
  be the endorsement.
- **No `%auto` / `plan_auto`.** The user demonstrably stopped auto-approving these
  plans. Also note: a call-site `%auto` attaches to the first generated segment, not
  the planner, so autonomy could not silently leak in even if typed.
- **An honest no-plan exit.** The swarm prompt template literally asks "Is this a good
  idea?", so "don't build it" verdicts will happen. The planner must be allowed to
  propose nothing and explain why (or ask one question through `/sase_questions` if a
  single answer would unblock a plan), rather than inventing an implementation epic to
  satisfy its role.

The honest residual cost: with `plan=true`, an `@xlarge` planner runs even when the
research concludes "don't build" — acceptable because the flag is opt-in and the no-go
exit keeps the waste to one short turn.

## How the swarm works today

The lead re-verified every mechanism this feature touches, in
`sase-research-artifacts` (`src/sase_research_artifacts/xprompts/research_swarm.md`,
624 lines) and sase at `25d7ede23f`:

- **Up to nine agents today**: five per-provider researchers (`provider_enabled("hard")`
  gated), `.final`, plus optional `.image`, `.linker`, `.audio` behind static
  `%if(should_run=…)`. `image`/`diagrams`/`audio` imply the linker
  (`run_linker = linker or run_visual or audio`); the plugin test
  `test_research_swarm_has_nine_top_level_segments` pins the count.
- **Every member shares `_queue`**, which authors `%q(1.5x, w=0.25, …)` — the quarter
  weight is tuned for report-writing members.
- **The lead's filename depends on the linker**: `<name>__final.md` when `run_linker`,
  else `<name>.md`. The explicit `sase artifact create` registration step exists
  **only inside the `{%- if run_linker %}` block**, and that same block contains the
  "Do not create `<name>/<name>.md`" prohibition. This is the implementation trap cdx
  flagged and the lead confirmed line-by-line: widening the whole block to
  `run_linker or plan` would tell a no-linker lead both to create and not to create
  `<name>.md`. Registration must be guarded by `run_linker or plan` **separately** from
  the prohibition, which stays linker-only.
- **`.image` and `.audio` fork the lead** (`#fork:research.{@1}.final`) because they
  continue its media job; **the linker does not fork** — it reads the registered report
  through the `_report_records` helper (`wait.artifacts` filtered to `research:`
  markdown labels) and is contractually "an editor, not a researcher" that must not
  change claims.
- **The swarm's `wait=` input gates researchers only**; downstream members wait on
  swarm-internal names.
- **`#plan` is a thin built-in** ("create a plan using your `/sase_plan` skill …
  submit it with `sase plan propose` … before making any file changes"), and the
  plan lifecycle is host-owned: propose stages a processless `--plan` gate turn, the
  planner's turn ends through `/sase_final`, and the host adopts the gate
  (`decisions:single-turn-agents`, `decisions:gates-never-block`,
  `decisions:handoffs-end-through-host-completion`).
- **Queue weight is inherited.** Gate-turn members inherit `queue_weight` and
  `queue_weight_explicit` (`src/sase/gate_turn/member.py:10-17`), and re-exec metadata
  preservation carries them too
  (`src/sase/axe/run_agent_directive_metadata_preserved.py:116-120`). cld could not
  verify the post-approval coder member's inheritance directly; the lead confirmed the
  gate and re-exec legs, which is enough to treat a `w=0.25` planner as a real risk of
  an under-weighted coding session.
- **Plan→research lineage has two legs**: the audited `sase artifact read` gives an
  automatic `read` link, and the plan `links:` frontmatter inlet
  (`src/sase/sdd/artifact_link_inlet.py`) supports an explicit `derives-from` edge —
  there is an existing proposal test for exactly this relation to a research report. A
  read is deliberately *not* treated as a derivation by the derivation dispatcher, so
  the explicit inlet is the right mechanism for lineage.

## Resolved design decisions

The four reports disagreed on four points. The lead verified the underlying facts and
resolves them as follows.

### Where the planner prompt lives: a companion `#research/plan` macro

cld and grk recommended extracting a standalone companion macro; cdx and mus treated it
as optional/later. **Resolved: extract it now.** The deciding evidence is cld's finding
that 14–23 of 121 historical follow-ups are genuinely custom — those cases are served
by a standalone `#research/plan` (with an explicit `@research:` ref) and cannot be
served by any launch-time flag, because what makes them custom depends on what the
research found. The plugin already has exactly this pattern (`#research/audio`,
`#research/image`, `#research/diagrams` are separate macro files invoked both from the
swarm and standalone), the swarm file is already 624 lines, and the standalone form
turns the old manual two-step into a one-liner for `plan=false` swarms. This also
subsumes grk's `plan_prompt` motivation (see below).
[The planning entry-point diagram](#figure-invocation-timing) shows both proposed routes
into `#research/plan`: `plan=true` at launch for known requests, or a standalone
invocation once custom scope depends on the findings.

<div id="figure-invocation-timing">

```mermaid
---
title: "Proposed: which planning entry point fits the request?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 20
    wrappingWidth: 220
---
flowchart TD
  Q{{"`**Custom scope needs findings?**`"}}
  AUTO["`**Swarm flag**<br/>plan=true at launch`"]
  FIND["`**Research findings**<br/>Choose custom scope`"]
  SOLO["`**Standalone invocation**<br/>Explicit research reference`"]
  MACRO["`**#research/plan**<br/>Reusable planning instructions`"]
  Q -.->|"No: request known"| AUTO
  Q -.->|"Yes: decide afterward"| FIND
  FIND -.->|"express custom request"| SOLO
  AUTO -.->|"invoke automatically"| MACRO
  SOLO -.->|"invoke explicitly"| MACRO
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class Q decision
  class AUTO,FIND,SOLO focus
  class MACRO outcome
  class Q,AUTO,FIND,SOLO,MACRO proposed
```

_Either route invokes #research/plan: automate known requests at launch, or express outcome-dependent custom scope afterward._

</div>

### `plan_model` default: literal `@xlarge`, not `lead_model`

mus proposed `plan_model: model = null` resolving to `lead_model`; cdx, cld, and grk
proposed a literal `@xlarge`. **Resolved: literal `@xlarge`.** The motivating clip is
itself the counterexample to the coupling: that swarm set `lead_model=claude-fable-5`
while the manual planner still ran `%m:@xlarge`. Coupling would have silently changed
the planner's model exactly when the user overrides the lead's. 117/121 historical
follow-ups used `@xlarge`, the plugin's `linker_model` already defaults to a literal
`@xlarge` rather than chaining off another input, and the open
`^escalate-stranded-and-qs` task points the same way (agents at `large` or below
should escalate before proposing plans).

### Queue admission: own queue line, default weight

cdx, grk, and mus all reused the shared `#_queue` for consistency; cld flagged that its
`w=0.25` would ride metadata inheritance into the plan gate and onward into the coder
session. **Resolved: cld is right.** The lead verified both inheritance legs
(`gate_turn/member.py`, re-exec preservation). A planner that proposes becomes a
plan → coder session doing ordinary builds and tests; admitting that at a quarter of
its real weight under-counts load against the runner budget. Today's manual baseline
(`research.7r.final.w0`, observed live by cld) runs at weight 1.0. Give the planner a
`_plan_queue` local that honors the swarm's `runners`/`priority` but omits `w=0.25`.
This is a deliberate, called-out deviation from "every member shares `_queue`".
[The queue-inheritance diagram](#figure-queue-inheritance) traces each admission path
through the plan gate to the coding session, showing the quarter-weight risk
`_plan_queue` avoids and the coder weight live validation still has to confirm.

<div id="figure-queue-inheritance">

```mermaid
---
title: "Proposed planner: why use a separate queue?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 24
    wrappingWidth: 220
---
flowchart TB
  subgraph SHARED["If the planner reused the research queue"]
    direction TB
    S1["`**Planner admission**<br/>Shared queue: weight 0.25`"]
    S2["`**Plan gate / re-exec**<br/>Weight 0.25 preserved`"]
    S3["`**Coding session**<br/>Risk: weight 0.25`"]
    S1 -.->|"metadata inheritance"| S2
    S2 -.->|"downstream risk"| S3
  end
  subgraph OWN["Proposed: separate planner queue"]
    direction TB
    P1["`**Planner admission**<br/>Own queue: default weight`"]
    P2["`**Plan gate / re-exec**<br/>Default weight preserved`"]
    P3["`**Coding session**<br/>Validate weight 1.0`"]
    P1 -.->|"metadata inheritance"| P2
    P2 -.->|"expected inheritance"| P3
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class S1,S2,S3 risk
  class P1,P2 focus
  class P3 outcome
  class S1,S2,S3,P1,P2,P3 proposed
  style SHARED fill:none,stroke:#C0392B
  style OWN fill:none,stroke:#3B78C2
```

_A separate planner queue avoids quarter-weight inheritance; gate and re-exec preservation are verified, while the coding-session weight still needs live validation._

</div>

### No `plan_prompt` input in v1

grk proposed an optional `plan_prompt: text` escape hatch; cdx, cld, and mus argued to
defer. **Resolved: defer.** cld's history analysis shows the custom follow-ups depend
on the research *outcome*, which is unknowable at swarm-launch time, so a launch-time
input cannot serve them; instructions known at launch already flow through
`{{ prompt }}`, which the planner segment restates. The standalone `#research/plan`
macro covers the after-the-fact custom cases. Adding the input later is cheap if swarm
prompts start accumulating planning-only text (`decisions:corpus-before-mechanism`).

### Unanimous points (adopted without change)

- **Wait on `.final` only.** Matches the clip and all follow-ups since 2026-12-02. The
  linker is forbidden from changing meaning, so waiting for it buys no content and adds
  image/audio/TTS latency; a pending plan review must never become a publication
  barrier, and no publication stage acquires a wait on `.plan`. Read `__final.md` (or
  `<name>.md` in no-linker mode) even if the published `<name>.md` appears mid-run, so
  the input cannot change during the turn.
- **Fresh read, no `#fork`.** A fork would inject the lead's whole transcript (five
  reports plus its own research), crowding out the repo exploration that planning
  actually needs, and a bare-name fork recorded as a session wait would ride through
  review and coding. The registered-artifact read is also what produces the plan's
  `read` link.
- **A separate agent, not the lead.** Letting `.final` run `#plan` would turn the lead
  into a plan → coder session that `.image`, `.audio` (forks), and `.linker` all
  transitively await — publication would block on plan approval and coding. Letting
  the linker plan violates its editorial contract.
- **Clan member, name `.plan`.** `%id(plan, clan=research.{@1})` like the other
  companions. The gate turn will display as `research.<id>.plan--plan`; cosmetic, keep
  it. Known cost: session successors keep `agent_clan`, so the clan (and its tribe
  row) stays non-terminal through plan review and the tale coder. Whole-clan waits
  (`#fork:research.<id>` or a wait on the clan) would then include implementation;
  prompt history shows zero whole-clan research forks, so document it rather than
  design around it.

[The wait-graph figure](#figure-plan-wait-graph) shows where the proposed companion
attaches and why publication never depends on it.

<div id="figure-plan-wait-graph">

```mermaid
---
title: "Where does the plan companion sit in the swarm's wait graph?"
accTitle: "Research swarm wait graph with the proposed plan companion"
accDescr: "Independent researchers feed the lead. The proposed plan agent waits only on the lead, so it runs beside the optional image and audio companions. The optional linker waits on the lead and those companions before publishing. The plan agent ends at a human-reviewed plan gate."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TD
  R["`**Researchers**<br/>Independent reports`"]
  F["`**.final lead**<br/>Consolidated report`"]
  I["`**.image**<br/>Optional infographic`"]
  A["`**.audio**<br/>Optional narration`"]
  L["`**.linker**<br/>Publishes the report`"]
  P["`**.plan**<br/>Proposes the plan`"]
  G["`**Plan gate**<br/>Human reviews`"]
  R -->|"all complete"| F
  F --> I
  F --> A
  F --> L
  I --> L
  A --> L
  F -.->|"proposed: waits<br/>only on the lead"| P
  P -.-> G
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class R,F focus
  class P,G outcome
  class P,G proposed
  class I,A,L muted
```

_Arrows mean "waits for" (converging arrows mean all); the dashed branch is the
proposed planner, which parks only on the lead and ends at a human-reviewed plan gate,
so publication never depends on it._

</div>

## Called-out requirement adjustments

Beyond the task's literal "add `research.<id>.plan` and `plan=true`":

- **A1.** `plan` defaults to **false** (the task states no default; matching
  image/audio/linker).
- **A2.** The planner waits on **`.final` only** and never implies or delays the
  linker, image, or audio agents.
- **A3.** The lead **registers its report whenever `run_linker or plan`** — a new
  obligation in the no-linker case — while the "do not create `<name>.md`" note stays
  linker-only ([the split-block trap above](#how-the-swarm-works-today)). Registration
  failure means the lead has not completed the handoff.
- **A4.** The planner admits through its own `_plan_queue` at **default weight**, not
  the members' `w=0.25` (verified inheritance into gate turns and re-execs).
- **A5.** New `plan_model` input, default literal **`@xlarge`**; supplying it alone
  never enables the stage.
- **A6.** The blanket "I agree with all of the requirements" becomes the
  [**structured contract**](#the-planner-contract) (adjustments adopted; open
  questions → decisions; memory → default-no memory decision; no-go → no plan).
- **A7.** The plan carries an explicit **`derives-from`** link to the lead report via
  the `links:` inlet, on top of the automatic `read` link.
- **A8.** Extract **`#research/plan`** as a standalone companion macro in the same
  change.
- **A9. Non-goals for v1:** no `plan_auto`, no `plan_prompt`, no `plan_tier`, no
  planner-after-linker option, no generic role/postprocessor system. Each is a
  credible later addition awaiting demonstrated need.
- **A10. Housekeeping:** update the `research` tribe description ("ship durable
  reports instead of code changes" is no longer exact), the plugin README/docs agent
  counts (nine → ten), and the segment-count test.
- **A11 (optional).** When `plan` is set, add one sentence to the lead's prompt asking
  it to state its verdict plainly and give every open question a recommended default —
  low risk, since the prompt already demands a recommended solution and independent
  researchers never see it.

## The planner contract

What `#research/plan` tells the agent. Each point fixes an observed gap in the manual
flow (merged from cld's contract, cdx's lifecycle rules, and grk/mus's no-go exits):

1. **Find exactly one report.** With an explicit `@research:` ref, use exactly that.
   Otherwise select the single `wait.artifacts` markdown record whose `wait_name` is
   `research.<id>.final` and whose label is a `research:` reference matching the
   lead's naming mode (`…__final.md` with a linker, `<name>.md` without). Read it with
   `sase artifact read`; if the canonical label does not resolve from this project
   (research sidecars are per-project), fall back to the record's `file:explicit:` ref.
   Derive the directory from the label, never the current date. Never use another
   agent's absolute `source_path` as an edit target. Missing or ambiguous input is an
   input failure: stop and report, never synthesize a plan from memory or a neighboring
   report. Do not read researcher drafts or chat transcripts.
2. **The research is finished.** The restated request was the swarm's brief; it has
   been answered. Do not repeat the research or write another report, and do not write
   anything into the research sidecar.
3. **Go / no-go.** If the verdict is "don't build", "not yet", or blocked outside this
   repo, propose no plan; end with a short explanation citing the report. Use
   `/sase_questions` only when a single answer would unblock a plan.
4. **Requirements.** Adopt the report's recommended solution and its explicitly
   called-out requirement adjustments as the baseline; do not relitigate them. Verify
   load-bearing claims against the code; where the code contradicts the report, follow
   the code and say so in the plan. Never claim the user has already reviewed a report
   generated after launch.
5. **Open questions become plan `decisions:`**, with the report's recommendation (or a
   defended default) as the default, most important first. Ask now only when the
   answer changes tier, phase graph, or architecture — the existing `/sase_plan` rule.
6. **Memory carve-out.** Memory or agent-instruction changes the report proposes are
   out of scope unless the original request explicitly asked for them; carry each as a
   memory decision authored through `/sase_memory_write`, defaulting to *not* making
   the change. (This encodes the user's standing carve-out with the mechanism
   `/sase_plan` already has — the middle path between baking in personal prose, which
   mus objected to, and dropping the protection.)
7. **You own the split.** Choose tier, phases, and sizes yourself; the report's
   phasing is input, not a mandate. If the report sequences multiple epics, plan the
   first independently landable one and list the rest as follow-ups.
8. **Lineage.** Add a plan `links:` entry
   `{ref: <research label>, relation: derives-from, description: …}` through the
   frontmatter inlet; if propose rejects it (label unresolvable), drop it — the
   audited read already records a `read` link.
9. **Then `#plan`.** Follow `/sase_plan`: validate, `sase plan propose`, and on
   **Staged** finish through `/sase_final`. Never wait on, poll, or re-read the
   proposal; never spawn a coder; the host adopts the gate after finalizers settle.

## Implementation sketch

All in `sase-research-artifacts` (no sase-core change; consistent with
`decisions:rust-core-required` — this is macro composition, not shared backend logic):

1. **Inputs**, appended after `audio_edition` to preserve positional bindings:

   ```yaml
   - name: plan
     type: bool
     default: false
     description:
       After the lead researcher finishes, launch `<clan>.plan`, which reads the
       lead's registered report and proposes an implementation plan for your review
       through `#research/plan`. Runs alongside the image, audio, and linker agents
       and never implies them.
   - name: plan_model
     type: model
     default: "@xlarge"
     description: Model alias or provider model for the `<clan>.plan` agent.
   ```

2. **`_plan_queue` local macro** next to `_queue`: same `runners`/`priority`
   plumbing, no `w=0.25`.

3. **Lead segment:** guard the existing registration step with
   `{%- if run_linker or plan %}` (rewording "so the linker agent … can find it" to
   name whichever consumers are enabled), keeping the `<name>.md` prohibition under
   `run_linker` only. Optionally add the A11 sentence under `{% if plan %}`.

4. **New final segment** (placed last, after audio, so full-fan-out tests assert a
   stable order):

   ```text
   %if(should_run={{ plan }}) %id(plan, clan=research.{@1}) %m:{{ plan_model }}
   %wait:research.{@1}.final #_plan_queue

   You are the planning agent for a research swarm. The request below was the swarm's
   research brief; the lead researcher, `research.{@1}.final`, has already answered
   it. Plan the implementation its report recommends.

   Original request (context; already researched):

   {{ prompt }}

   The lead researcher's registered report:

   #_report_records

   #research/plan
   ```

   `{{ prompt }}` carries the request's own context pointers and snippets (`#beau`),
   and the call-site `+project` tag is inherited by every generated segment, so the
   planner and its coder run in the researched project — never hardcode a project, and
   remember the research repo is the output sidecar, not the planning target.

5. **New `research_plan.md`** (`#research/plan`): no inputs; opens with the two
   invocation modes (explicit `@research:` ref, or the swarm's registered `.final`
   record); states the planner contract; ends with `#plan`. Add it to the wheel
   resource/entry-point contract.

6. **Tests** (`tests/test_macro_loading.py` style, plus the deferred-artifact
   patterns cdx catalogued):
   - `plan=false` and omitted `plan` expand byte-identically to today; `plan_model`
     alone adds nothing; default dispatch stays three segments.
   - `plan=true` adds exactly one segment with `%wait:research.{@1}.final` and no
     other waits, no `#fork`, no `w=0.25`, containing `#research/plan` and the
     report-records block; no linker is implied; full fan-out becomes ten segments
     (update `test_research_swarm_has_nine_top_level_segments`).
   - `plan=true` without linker: the lead still writes `<name>.md`, now contains the
     registration step, and lacks the "do not create" note.
   - Inbound `wait=` still gates researchers only; `plan_model` routes only to the
     planner; provider-gated and solo-lead (zero researchers) dispatches still get a
     working planner; two swarms in one prompt produce distinct planner names.
   - Deferred `_report_records` selection: both naming modes, wrong producers, zero
     and multiple matches.
   - Segment-splitter hygiene: a `plan=true` expansion still yields a distinct last
     segment (the 2026-11 missing-image/linker regression showed how a broken fence in
     the lead can swallow `---` separators).
   - Standalone `#research/plan` loads, documents both modes, the no-go exit, the
     memory decision, and ends with `#plan`.
7. **Docs/config:** plugin `docs/macros.md` input table and wait-graph note, README
   agent count, `researchers` bucket and `research` tribe descriptions, CHANGELOG.
   Run the plugin's guarded `sase tool run check`. After release, bump sase's
   `sase-research-artifacts>=0.2.0` floor in `sase/sase.yml` when sase should assume
   the feature exists (mus cited 0.2.5; the actual current floor is 0.2.0).
8. **Live validation:** one small real swarm with `plan=true` — confirm the clan row
   shows plan review, `sase artifact link` lists `read` + `derives-from` for the
   plan, publication proceeds while review is pending, and the post-approval coder
   member reports `queue_weight` 1.0.

## Failure semantics

- A failed `.final` leaves the planner waiting (existing identity-wait behavior,
  fail-closed); no partial-research fallback.
- A successful lead with no matching registered artifact is an explicit source
  diagnostic, never a glob for the newest report.
- A planning failure must not disturb the report or the linker's dependencies; a
  publication failure must not invalidate a proposal built on a valid lead snapshot.
  Report, proposal, review, and implementation are distinct outcomes.
- With planning enabled, a wait on the planner's whole session can include
  implementation turns; consumers wanting only findings wait on `.final`, canonical
  presentation on `.linker`. Document; no scheduler change.

## Follow-ups outside this change

- **Stale research lineage derivation (verified bug):**
  `src/sase/artifact_links/derive/_research_lineage.py` only recognizes `__a`/`__b`
  sibling suffixes, while swarms write `__cdx`/`__cld`/`__grk`/`__mus`/`__gem` and the
  lead is `__final.md`, so the documented lead→sibling `derives-from` links never fire
  for current swarms (`docs/reference/artifact-links.md` repeats the stale claim).
  Already tracked as task bead `sase-15r` (READY), corroborated today by researcher
  cld with a +1 at master `25d7ede23f`; do not fix it in this PR.
- **"Plan this report" affordance** (grk's alternative E): a TUI/artifacts action to
  launch `#research/plan` from a published report would serve the `plan=false` +
  read-first workflow; worth considering once the companion macro exists.
- `plan_prompt`, `plan_auto`, and a structured `planning` output variable: revisit
  only on demonstrated need.

## Provenance

Consolidated report by the lead researcher (`research.7s.final`), 2026-12-05, merging
four independent reports — `__cdx`, `__cld`, `__grk`, `__mus` — with the lead's own
verification against the `sase`, `sase-research-artifacts`, and vault sources. The
fifth researcher (`gem`) hit a provider usage limit and never reported, so this
synthesis covers four reports instead of five.

- **Researcher reports merged:** `research_swarm_plan_companion__{cdx,cld,grk,mus}.md`
  (this directory). cdx contributed the registration-block trap, the link-inlet vs.
  read-link distinction, and the lifecycle/acceptance catalogue; cld the prompt-history
  quantification, the queue-weight leak, and the structured contract; grk the clip
  analysis, alternatives table, and wait-graph framing
  ([the figure above](#figure-plan-wait-graph) is adapted from grk's, re-rendered and
  re-reviewed: mermaid-cli 12.0.0, PDF-mirroring config, 636.59×674 px, fit 100%); mus
  the lead_model-coupling alternative (rejected above, with reasons) and the cleanest
  minimal-change framing. The `gem` researcher failed on a provider usage limit and
  contributed nothing.
- **Lead verification this turn:** `~/bob/sase.md` `^plans-in-research-swarms` and
  both clips; `research_swarm.md` in the `sase-research-artifacts` checkout (inputs,
  `_queue`, registration block, fork/wait graph, test names, tribe description,
  `sase>=0.18.0` floor); sase at `25d7ede23f`: `src/sase/gate_turn/member.py`,
  `src/sase/axe/run_agent_directive_metadata_preserved.py`,
  `src/sase/artifact_links/derive/_research_lineage.py`, the `#plan` built-in in
  `src/sase/default_config.yml`, and the `sase-research-artifacts>=0.2.0` floor in
  `sase/sase.yml`; decisions roster (`single-turn-agents`,
  `handoffs-end-through-host-completion`, `gates-never-block`,
  `corpus-before-mechanism`, `rust-core-required`, `helpers-return-roots-declare`).
- **Heuristic caveat:** the prompt-history percentages are cld's regex/`difflib`
  estimates, not exact counts; the quality hypothesis (automated planner prompts
  produce plans as good as manual ones) remains to be checked against
  [the live validation in the implementation sketch](#implementation-sketch).
