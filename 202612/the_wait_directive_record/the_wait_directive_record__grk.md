# Claim and section for `The Wait Directive`

**Date:** 2026-12-04
**Researcher:** grk
**Question:** What `claim` and `section` should the new `~/bob/sase_blog_zettel/` record for `sase_blog.md` `^wait-record` carry?
**Task:** *Add "The Wait Directive" to "Prompt Macros" section!* (`^wait-record`, created 2026-12-04)
**Snapshot:** album `sase_blog_zettel` (61 seed records; 4 already in `macros`); sase glossary and decisions as of this turn; bob-cli `glossary:record-note` / `glossary:album-note`.

---

## Bottom line

The record already has a title and a home. `^wait-record` names both: **The Wait Directive**, under **Prompt Macros**. That is the right pair. Fork is a `#` macro and lives in `turn` because it continues a session. Wait is a `%` directive and belongs in `macros` because it is prompt-language launch ordering — the other half of the language that `sase_blog_contents.md` §1.1 still has as `TODO`.

The sentence that is still unsaid, after `agent_control_flow`, `agents_are_single_turn`, `a_gate_never_blocks_an_agent`, `mayor_vs_cockpit`, and `the_fork_macro`, is the fail-closed DAG you write in the same Markdown as the work.

**Recommended `section`:** `macros` (label: 📜 Prompt language (macros))

**Recommended `claim`:**

```
`%wait` parks the next agent until named work completes successfully — fail-closed, so a crash never unblocks the next step. A Markdown file with `---` and `%wait` is a pipeline without a YAML workflow.
```

33 words. Two short sentences. Present tense. Mechanism, then so-what. Does not repeat the title.

YAML for the seed:

```yaml
title: The Wait Directive
status: seed
section: macros
claim: "`%wait` parks the next agent until named work completes successfully — fail-closed, so a crash never unblocks the next step. A Markdown file with `---` and `%wait` is a pipeline without a YAML workflow."
```

---

## What the `claim` field is for

bob-cli's glossary is the contract for this object. A **Record Note** is a durable item in an **Album Note**'s folder, with `type: "[[record]]"` and `parent` pointing at the album. Schema-defined fields hold facts about the item; optional dated `## Notes` hold observations. The album's generated `[!records]` index catalogs those facts. `bob records new|update` writes the same format; `bob records check` validates it. Record notes are not notebooks, references, or tasks.

This zettel *is* such a record. The parent album (`sase_blog_zettel.md`) states the unit rule in its summary: *Topic-sized pieces of my SASE posts, one claim per record, in my own voice.* `claim` is a required free-text field and an `index_facets` member. The generated callout prints `Title — status · claim`, so the sentence is the blurb under the title, not a hidden YAML note. `walk_by: section` and `index_group_by: section` put it in the Prompt language group; there is no order field. The drafting research (`lib/chat/sase_blog_drafting_in_records.md`) is stricter still: *one record per topic/claim, never one per outline section. The outline is explicitly unstable; claims are not. A section can draw on several records, and a record can feed one paragraph or nothing.*

The album guide (`lib/chat/sase_blog_zettel_album_guide.md`) says a 🌱 Seed is *a title and a real one-sentence claim.* Two short sentences that still read as one thesis are in band with the December 3 index blurbs (gate 26 words, single-turn 34, meta-harness 41). A spec list is not a claim.

Implications:

- The sentence has to stand after the title *The Wait Directive* without defining "wait directive."
- Present tense, a concrete mechanism, a so-what. Hedging, keyword catalogs (`bead=`, `hood=`, `target=session|turn`), AXE intervals, and file paths belong in this report or in later `## Notes`.
- Do not steal a neighboring record's sentence. Do not mint a second wait zettel for monitors, holds, or runner capacity.

---

## What `^wait-record` is, and what it is not

`sase_blog.md` Next & In Progress, 2026-12-04:

> Add "The Wait Directive" to "Prompt Macros" section! `^wait-record`

A sibling on the same day, same section: *Add record for "Alternations" to "Prompt Macros" section!* (`^record-alternations`). A third new seed, *The Fork Macro*, is already captured — in `turn`, not `macros`. A fourth, *Add "Agent Hijack" record to "turns" section*, is also `turn`.

That split is load-bearing. Bryan already named wait a **directive** and fork a **macro**. Directives are `%` tags stripped before the model sees the prompt. Macros are `#` tags that expand prompt text. The album section key `macros` is the umbrella for the whole prompt language (contents §1.1 is still titled *What is a "prompt language" (macros)?*). The wait record feeds that heading. Fork feeds §1.2 / §1.4, the turn/session story.

The November–December album-additions pass recommended parking `%wait` as a screenshot note on `agents_are_single_turn` (*waiting is a mechanical handoff*) and treated "Waiting Without a Live Model" as a monitor/automation candidate. `^wait-record` is a later, more precise decision: the *directive* is its own claim, in the prompt-language section, not a note on single-turn and not the monitor story. Honor that. Do not reopen the monitor zettel here.

The live screenshot Bryan already flagged as the demo (`~/tmp/screenshots/20260616_115015.png`, `sase_blog.md` Screenshots) is a land agent `sase-4q` in `WAITING`, prompt containing `%w:sase-4q.1,sase-4q.2,sase-4q.3,sase-4q.4`, detail pane *Waiting for: sase-4q.1, sase-4q.2, sase-4q.3, sase-4q.4*. Four phase agents running or done, the lander parked. That picture is the claim. Attach it in `## Draft`, not in the blurb.

---

## Neighboring claims: the hole this sentence fills

| Record | Section | Sentence it already owns | What it leaves for wait |
| --- | --- | --- | --- |
| `agent_control_flow` | `macros` | Control-flow with other agents should be specified deterministically in the launch prompt. | The parent. Wait is the ordering primitive that makes that true. Do not restate the parent. |
| `model_alias_pools` | `macros` | Provider/model (and alias pools) should be specified deterministically in prompts. | Sibling "specified in prompts" claim for `%model`. Wait is the `%wait` half. |
| `layers_of_prompt_management` | `macros` | Prompts stack from the composer up to `#research_swarm` workflows. | Wait is how most pipelines stay on the Markdown rung instead of climbing to YAML. |
| `the_prompt_composer` | `macros` | I've spent a lot of time polishing the composer. | Composer-specific `%wait` fact (bare wait = pane above; pane order never sequences) is a dated note, not this blurb. |
| `the_fork_macro` | `turn` | `#fork:<name>` continues a named session/turn, including, later, any known one. | Fork continues a conversation. Wait delays a launch. Together they are wait-then-fork; that pairing is draft prose, not this claim. |
| `agents_are_single_turn` | `turn` | Anything longer than one provider turn — waiting, monitoring, planning, a question — is a mechanical handoff. | Owns *waiting as not-polling*. Does not name `%wait`. Monitor handoff stays a note there. |
| `a_gate_never_blocks_an_agent` | `gate` | Creating a gate ends the turn; the host owns the wait, so a human checkpoint never holds a model or a runner slot. | Owns *human* wait. `%wait` waits on agents, beads, hoods, time — not on Bryan. |
| `plan_mode_is_a_gate` | `gate` | Plan mode is one instance of a deeper gate primitive. | A `%wait` on a `--plan` row unblocks at plan submit. That is a note, not a second gate claim. |
| `mayor_vs_cockpit` | `what` | Gas Town puts an LLM Mayor on dispatch; SASE pushes waits, queues, gates, finalizers, triggers into boring code. | Names waits as boring code. Does not say how you *write* one in a prompt. |
| `jobs_are_deterministic` | `automation` | Background automation should not be an always-on LLM. | Scheduler/jobs, not launch directives. |

`^record-alternations` will take Cartesian fan-out (`%alt` / `%{ a \| b }`). This claim must not mention variants, model branches, or vibe-evals.

Governing SASE decisions, read for this report: `decisions:single-turn-agents`, `decisions:gates-never-block`, `decisions:handoffs-end-through-host-completion`, `decisions:adapters-normalize-harnesses`. They say an agent never waits in place, a gate never holds a live model, staged handoffs complete through the host, and adapters do not model a harness's private wait. `%wait` is SASE's wait, authored in the prompt and enforced by the host. That is why the claim says *the next agent is parked* and *fail-closed*, not *the model decides to wait*.

---

## What `%wait` actually is

From `sase/memory/macros.md` and `docs/reference/macros/directive-launch.md` (current HEAD):

- `%wait:<n>` / `%w` is a launch **directive**. Bare `%wait` is the most recently named agent. Comma lists collapse several waits (`%wait:a,b`).
- Directives are stripped before the model sees the prompt. The model cannot ignore a wait, because it never sees it.
- Named waits unblock only after the newest matching run has `done.json` outcome `"completed"`. Failed, killed, crashed, still-running, malformed, or missing artifacts do **not** satisfy the wait. There is no fail-open. The waits job writes `ready.json` only then. A blocker that can never self-resolve posts one red `wait_checks` notice; the waiter stays parked until a later successful run, an expire, a kill, or a clear.
- Clan, session, and workflow names wait for every member. Exact names wait for that agent. `bead=`, `hood=`, `proc=`, `unit=`, `time=`, `target=session|turn`, and `for_epic=` exist. Agent waits follow launched epics by default. `#t:5m` is shorthand for `%wait(time=5m)`.
- `%queue` / `%q` took capacity, priority, and weight off `%wait` (migration error if you still pass them). `%hold` is the reverse: it makes *other* work wait. `%repeat` injects `%wait` between serial slots. `#fork` plus `%wait` is wait-then-continue; if both are present, the fork-derived `.f@` name wins and the wait still controls order.
- In the prompt composer, pane order alone never sequences agents. A bare `%wait` waits on the pane above (`glossary:prompt-composer`).
- Workspace preparation starts after admission, so a waiting launch does not hold a workspace number (`0`) until the dependency completes.

The blog drafts already teach the same shape in Bryan's register, which is why the claim can stay short:

- *Directives are the other half of the language.* (`docs/blog/posts/structured-agentic-software-engineering.md`)
- *A Markdown file with `---` separators and `%wait` directives* is "run agent A, then B, then C." YAML is for real graphs. (`docs/blog/posts/macros-in-depth.md`, `why-coding-agents-need-orchestration.md`)
- *There is no "fail open" on `%wait`.* (`docs/blog/posts/axe-background-daemon.md`)

"Named work" in the recommended claim is deliberate. It covers agents, clans, sessions, workflows, beads, and hoods without a keyword catalog. Time floors and epic-follow stay in notes.

**Reader question:** How does `%wait` turn a Markdown file into a pipeline?

**Caption:** Each `---` segment is an agent. `%wait` parks the next launch until the named agent completes successfully, fail-closed.

![How %wait turns a Markdown file into a pipeline](figure_pipeline.png)

Rendered size: 813.5 × 142 px; fit scale 80.2%. Mermaid CLI 12.0.0, PDF-mirroring config.

```mermaid
---
title: "How does %wait turn a Markdown file into a pipeline?"
accTitle: "Wait directive pipeline"
accDescr: "Each Markdown segment is an agent. %wait parks the next launch until the named agent completes successfully, fail-closed."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 28
    wrappingWidth: 260
---
flowchart LR
  PLAN["`**plan**<br/>writes the plan`"]
  CODE["`**code**<br/>implements it`"]
  REVIEW["`**review**<br/>checks the diff`"]
  PLAN -->|"%wait:plan"| CODE
  CODE -->|"%wait:code"| REVIEW
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class PLAN,CODE focus
  class REVIEW outcome
```

The land-epic screenshot is the same figure with four named predecessors instead of one. Keep that image for the draft body.

---

## Section: keep `macros`

**Reader question:** Which wait story does this zettel own?

**Caption:** Human checkpoints go to the gate record, long commands to single-turn notes, session continuation to fork, and prompt-language launch ordering to The Wait Directive under `macros`.

![Which wait story this zettel owns](figure_neighbors.png)

Rendered size: 687.2 × 736 px; fit scale 95.0%. Mermaid CLI 12.0.0, PDF-mirroring config.

```mermaid
---
title: "Which wait story does this zettel own?"
accTitle: "Wait story routing"
accDescr: "Human checkpoints go to the gate record, long commands to single-turn notes, session continuation to fork, and prompt-language launch ordering to The Wait Directive under macros."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Human checkpoint?**`"}}
  Q2{{"`**Long command?**`"}}
  Q3{{"`**Continue a session?**`"}}
  GATE["`**gate**<br/>A Gate Never Blocks`"]
  MON["`**turn notes**<br/>monitor handoff`"]
  FORK["`**turn**<br/>The Fork Macro`"]
  WAIT["`**macros**<br/>The Wait Directive`"]
  Q1 -->|Yes| GATE
  Q1 -->|No| Q2
  Q2 -->|Yes| MON
  Q2 -->|No| Q3
  Q3 -->|Yes| FORK
  Q3 -->|No| WAIT
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class Q1,Q2,Q3 decision
  class GATE,MON,FORK muted
  class WAIT outcome
```

Why `macros` wins:

1. The task already says Prompt Macros. The album key is `macros: 📜 Prompt language (macros)`. Contents §1.1 is the heading this blurb can become, or not, without forcing the outline.
2. Directives are documented as the other half of that language, sitting next to `%model` / `%id` / `%alt`. `model_alias_pools` already used `macros` for `%model`. Wait is the same family.
3. `agent_control_flow` (parent) is already in `macros`. The child instance should sit in the same group so the index reads as thesis then primitive.
4. Fork in `turn` is the correct split, not a reason to move wait. Fork's claim is session continuation, including a future archive of other users' turns. Wait's claim is launch ordering in the prompt you type today.

Rejected section keys:

| Key | Why not |
| --- | --- |
| `turn` | Collides with `agents_are_single_turn` and `the_fork_macro`. Wait is not a turn kind (agent / monitor / gate). |
| `gate` | "The host owns the wait" is already the gate blurb, and that wait is a human. |
| `automation` | That is AXE/jobs/monitors. Round 2 parked "waiting without a live model" there; `^wait-record` is the directive. |
| `tools` | Capacity is `%queue`, not `%wait`. `the_machine_is_the_bottleneck` already owns fleet scarcity. |
| `what` | `mayor_vs_cockpit` already listed waits as boring code. |
| A new schema value | Do not add a section key for one seed. `^merge-service-plugins` may later fold `automation` + `plugins` into configuration; it does not touch `macros`. |

---

## Voice

The album asks for Bryan's own voice. That is not a standing invitation to first person. The December 3 claims that already work as index blurbs are product sentences in his register: present tense, a semicolon or em-dash, a mechanism, a consequence.

- Gate: *Creating a gate ends the agent's turn; the host owns the wait, so a human checkpoint never holds a live model or a runner slot hostage.*
- Single-turn: *A SASE agent run is exactly one provider turn; anything longer — waiting, monitoring, planning, asking me a question — is a mechanical handoff to a new turn, never an agent promising to resume.*
- Mayor: *Gas Town puts an LLM Mayor in charge of dispatch; SASE pushes everything that can be deterministic — waits, queues, gates, finalizers, triggers — into boring code…*

The recommended wait claim is built on that template. Em-dash, fail-closed so-what, then a second sentence that is the blog's own line about Markdown vs YAML. First person is right for `the_prompt_composer` (a time-spent joke) and for `skills_should_be_procedural_memories` (a mistake). This record is a mechanism that exists and works.

"Fail-closed" is SASE English (`decisions:explicit-handoff-fails-closed`, the axe post's "no fail open"). "Pipeline without a YAML workflow" is the macros-in-depth rule of thumb in blurb length. "Named work" keeps beads and hoods out of the index.

---

## Rejected claim shapes

**Title echo.** *The wait directive waits for other agents.* The index would read the title twice.

**Parent reprise.** *Agent control-flow should be specified deterministically in prompts.* `agent_control_flow` already spent that bullet.

**Single-turn steal.** *Waiting is a mechanical handoff to a new turn, never an agent promising to resume.* That is `agents_are_single_turn`. `%wait` is how you *author* one kind of wait, not the single-turn law.

**Gate steal.** *The host owns the wait, so a checkpoint never holds a live model hostage.* Same clause, wrong waiter (human vs agent).

**Mayor steal.** *SASE pushes waits into boring code.* True, already captured.

**Fork steal.** *Wait, then `#fork`, and you can continue any known session.* The second half is `the_fork_macro`'s future. Pairing is draft prose.

**Monitor steal.** *A monitor is a named proc that outlives the turn so nothing burns tokens while it waits.* Round 2's "Waiting Without a Live Model." Different primitive (`sase monitor start`), different section.

**Hold / queue steal.** *`%hold` is reverse-`%wait`; `%queue` is capacity.* Real, and they would smear this blurb. Notes only. `%wait(runners=)` is a migration error on purpose.

**Spec dump.** *`%wait` accepts agent, clan, session, tribe, bead, hood, proc, unit, time, `target=session|turn`, and `for_epic=`.* True, unusable as a blog blurb.

**AXE interval flex.** *The waits lumberjack polls every two seconds.* Evidence for this report; trivia in the album.

**Composer memoir.** *Pane order never sequences agents; a bare `%wait` waits on the pane above.* Distinctive and demoable. It belongs as a dated note on this record *or* on `the_prompt_composer`, because it is a composer fact about the directive, not the directive's thesis.

**Alternations smear.** *`%wait` plus `%alt` fans out a Cartesian pipeline.* That is `^record-alternations`.

**First-person origin.** *I write a DAG in the prompt so I do not need a Mayor.* Fine later in `## Draft`. Weaker as the index blurb, and it re-litigates `mayor_vs_cockpit`.

---

## Runners-up

If the recommended pair of sentences feels long, these keep the same facts.

**One sentence, 28 words (drop the YAML so-what):**

```
`%wait` parks the next agent until named work completes successfully — fail-closed, so a crash never unblocks the next step.
```

Use this if `layers_of_prompt_management` will already carry "stay on Markdown until you need YAML" in the same paragraph. As the album stands, the pipeline sentence is still unsaid.

**Wait-then-fork, 34 words (steals a little from fork):**

```
`%wait` delays a launch until named work succeeds; `#fork` continues that work's conversation. Together they give plan → code → review without a multi-turn agent.
```

True, and the orchestration post already shows `%w:design #fork:design`. Keep it for `## Draft`. The seed blurb should still be sayable if the fork record is cut.

**Composer-tactile, 29 words (too TUI):**

```
Pane order in the prompt composer never sequences agents; a bare `%wait` waits on the pane above, and the host enforces that DAG fail-closed.
```

Great screenshot caption. Weak index blurb for readers who have not seen the composer.

**Stripped-before-the-model, 31 words (true of every directive):**

```
`%wait` is stripped before the model sees the prompt: the host parks the next agent until named work completes successfully, fail-closed.
```

The stripping fact is worth a draft sentence. Leading with it does not distinguish wait from `%model` or `%hide`.

---

## Suggested `## Notes` (not the claim)

Dated bullets the seed can grow without changing the blurb:

- 2026-06-16 land-epic screenshot: `~/tmp/screenshots/20260616_115015.png` — `%w:sase-4q.1,sase-4q.2,sase-4q.3,sase-4q.4`, lander `WAITING` on four phase agents.
- Composer: pane order never sequences; bare `%wait` waits on the pane above.
- Fail-closed: only `done.json` `"completed"`; crashed code never starts review; blocked-wait notice rather than fail-open.
- Distinct from `%hold` (reverse), `%queue` (capacity), `#t` (time shorthand for `%wait(time=…)`), `#fork` (continue), monitors (command), gates (human).
- `%w` alias. Combine with `#fork` for wait-then-continue; `.f@` name wins, wait still orders.
- Do not list `bead=` / `hood=` / `target=` / `for_epic=` in the blurb; mention in draft if §1.1 wants one extra sentence of power.
- Sibling `^record-alternations` owns `%alt`. This record does not.

---

## Recommended claim and section

**Section:** `macros` — Prompt language (macros). Feeds contents §1.1. Confirms `^wait-record`. Do not move it to `turn` to sit next to fork.

**Claim (33 words):**

`%wait` parks the next agent until named work completes successfully — fail-closed, so a crash never unblocks the next step. A Markdown file with `---` and `%wait` is a pipeline without a YAML workflow.

After the title, the new information is *parks*, *fail-closed*, and *Markdown is the pipeline*. The title already supplied "Wait Directive." The parent record already supplied "control-flow belongs in the prompt." This one names the primitive and the consequence.

---

## Sources

- `~/bob/sase_blog.md` `^wait-record`, Screenshots (`20260616_115015.png`), Notes on forks/waits/queues
- `~/bob/sase_blog_zettel.md` album schema (`section.macros`) and generated index
- `~/bob/sase_blog_contents.md` §1.1
- `~/bob/sase_blog_zettel/{agent_control_flow,the_fork_macro,agents_are_single_turn,a_gate_never_blocks_an_agent,mayor_vs_cockpit,layers_of_prompt_management,model_alias_pools,the_prompt_composer}.md`
- bob-cli `glossary:record-note`, `glossary:album-note`, `glossary:record-card`; `docs/records.md`; `decisions:album-tracks-are-stored-projections`
- `lib/chat/sase_blog_drafting_in_records.md`, `lib/chat/sase_blog_zettel_album_guide.md`
- sase `glossary:` Macro, Macro Invocation, Prompt Composer, Sase Monitor, Sase Turn, Sase Gate, Agent Turn
- sase `decisions:` `single-turn-agents`, `gates-never-block`, `handoffs-end-through-host-completion`, `adapters-normalize-harnesses`
- `sase/memory/macros.md`; `docs/reference/macros/directive-launch.md`
- `docs/blog/posts/{macros-in-depth,why-coding-agents-need-orchestration,structured-agentic-software-engineering,axe-background-daemon}.md`
- Prior unrelated research: `research:202612/sase_blog_zettel_album_round2/` (monitor vs `%wait` split); `research:202612/glossary_decisions_webs_zettel_claim/` (claim-field bar)
