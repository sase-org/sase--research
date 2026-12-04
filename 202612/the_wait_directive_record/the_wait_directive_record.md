# The Wait Directive — consolidated claim and section for the `^wait-record` zettel

> **Research query:** What is the best possible claim (one or two sentences, up to three or
> four) and section for the new `~/bob/sase_blog_zettel/` record note planned by the
> `^wait-record` task in `~/bob/sase_blog.md`, read against the bob-cli project's "record note"
> glossary strand?

![Infographic: The Wait Directive — agents never wait on each other, their prompts do. A %wait line parks the next launch with no model, workspace, or runner slot; only recorded success releases it while failed, crashed, or missing runs stay blocked; the same line scales from follow-ups to epics, research swarms, and %repeat chains; the record belongs in the macros section; %wait answers what must succeed first, %queue how much may run at once.](the_wait_directive_record_infographic.png)

## Bottom line

- **Title:** `The Wait Directive` · **Slug:** `the_wait_directive` (no `wait` stem exists in the album folder today)
- **Section:** [`macros`](#why-the-macros-section) — 📜 Prompt language (macros)
- **Status:** `seed`
- **Claim ([3 sentences](#why-this-claim), ~70 words, [no backticks](#disagreements-resolved)):**

> In SASE, agents never wait on each other; their prompts do. One %wait line parks the next launch, holding no model, workspace, or runner slot, until the work it names has succeeded — fail-closed, so a crash never unblocks the next step. The same line queues my follow-ups the moment I think of them and builds epics, research swarms, and %repeat chains: pipelines in plain Markdown, without a YAML workflow.

**One-sentence fallback** if a tighter blurb is preferred:

> One %wait line parks the next agent, holding no model, workspace, or runner slot, until the work it names has succeeded — fail-closed, so a crash never unblocks the next step.

### Suggested frontmatter

Suggested frontmatter (matches `agent_control_flow.md` shape exactly; claim on one line, double-quoted):

```yaml
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "The Wait Directive"
status: seed
claim: "In SASE, agents never wait on each other; their prompts do. One %wait line parks the next launch, holding no model, workspace, or runner slot, until the work it names has succeeded — fail-closed, so a crash never unblocks the next step. The same line queues my follow-ups the moment I think of them and builds epics, research swarms, and %repeat chains: pipelines in plain Markdown, without a YAML workflow."
section: macros
```

## Why this claim

The three sentences are the strongest beat from each researcher, merged:

1. **Hook (cld):** *"agents never wait on each other; their prompts do"* is quotable, arguable, and
   SASE-specific. In subagent/orchestrator designs an LLM does the waiting (polls, sleeps, holds a
   session open); in SASE the dependency is declared in the follower's launch prompt and the host
   enforces it before the follower's model turn ever starts (cdx: "without an LLM supervising the
   wait"; mus: the directive is stripped before the model sees the prompt, so the model *cannot*
   ignore a wait). It restates neither `agent_control_flow` (the principle this record proves by
   example) nor `agents_are_single_turn` (mid-turn continuation; `%wait` is pre-launch).
2. **Mechanism + guarantee (cld/mus/gem + grk):** "holding no model, workspace, or runner slot" is
   the verified cost story — admission order is dependencies → time floor → runner-capacity gate,
   and primary/linked workspace preparation starts only after admission
   (`docs/reference/macros/directive-launch.md`; workspace claiming for WAITING agents deferred
   since commit `828677c314`, 2026-03-10). "Until the work it names has succeeded — fail-closed" is
   the success-only contract: a named wait unblocks only when the newest matching run's `done.json`
   outcome is `"completed"`; failed, killed, crashed, still-running, malformed, or missing records
   never satisfy it, and AXE's `wait_checks` posts a red "Wait dependency can never self-resolve"
   notice instead of failing open.
3. **Payoff + scale (cld/grk/gem/cdx):** The follow-up clause is grounded in measured usage, not
   aspiration — cld counted ~19% of Bryan's typed prompts in Oct–Nov 2026 carrying `%wait`/`%w`,
   91% of them planning prompts of the shape `#plan %m:@xlarge %w:research.<id>.linker` ("plan from
   that research as soon as it lands"). The scale clause is verified in source: epic phase prompts
   emit `%w(...)` lines (`src/sase/bead/work_prompt.py`), `%repeat` chains slots with
   `%wait:<prev>` (`src/sase/agent/repeat_launcher.py`), and `#research_swarm` joins researchers,
   image, and linker agents with `%wait`. "Pipelines in plain Markdown, without a YAML workflow" is
   the blog's own rule of thumb (`docs/blog/posts/macros-in-depth.md`: don't reach for workflows
   first).

[The parked-launch admission diagram](#figure-parked-launch-admission) shows the order a parked
follower clears — recorded completion, time floor, runner capacity, workspace prep, model turn —
and where any other outcome keeps it blocked.

<div id="figure-parked-launch-admission">

```mermaid
---
title: "What releases a parked launch?"
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TD
  RUN["`**Named dependency**<br/>Newest matching run`"]
  DONE{{"`**Outcome is completed?**`"}}
  WAIT["`**Stay blocked**<br/>No model, workspace, runner slot`"]
  NOTICE["`**Red notice**<br/>Wait cannot self-resolve`"]
  TIME["`**Time floor**<br/>After dependency success`"]
  CAPACITY["`**Runner capacity**<br/>After time floor`"]
  PREP["`**Workspace prep**<br/>After admission`"]
  MODEL["`**Follower model turn**<br/>Wait directive removed`"]
  RUN -->|Check outcome| DONE
  DONE -->|Yes| TIME
  DONE -->|No| WAIT
  WAIT -.->|If unable to self-resolve| NOTICE
  TIME -->|Then| CAPACITY
  CAPACITY -->|Admitted| PREP
  PREP -->|Then| MODEL
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class RUN,DONE,WAIT,TIME,CAPACITY focus
  class PREP,MODEL outcome
  class NOTICE risk
```

_Only recorded completion satisfies a named wait; time and capacity gates precede workspace preparation and the follower's model turn._

</div>

It deliberately omits: the keyword catalog (`bead=`, `hood=`, `target=session|turn`, `for_epic=`,
time floors — [notes material](#notes-seeds-for-the-record), per grk's "spec dump" rejection and mus's own second-sentence
weakness), counts that go stale (cld's option D), `%queue`/`%hold` boundaries, TUI `W`/`w` keys
(gem), and any novelty claim over Airflow/Prefect-style dependency declaration (cdx: the
distinctive part is that the mechanism lives in the text used to launch coding agents, not that
SASE invented dependency graphs).

## Why the macros section

Section: `macros`, unanimously. All five researchers independently landed on `section: macros`,
and the lead verification agrees:

- The task itself names "Prompt Macros"; the album key is `macros: 📜 Prompt language (macros)`
  (`sase_blog_zettel.md`), currently 4 records: `agent_control_flow`,
  `layers_of_prompt_management`, `model_alias_pools`, `the_prompt_composer`.
- `agent_control_flow` states the principle (coordination specified deterministically in launch
  prompts) with zero concrete control-flow records backing it; this record is the primitive that
  delivers on it. With the planned `^record-alternations` (fan-out dual), `macros` becomes a
  coherent arc: principle → fan-out → sequencing/fan-in (gem).
- Rejected alternatives (grk/gem tables agree): `turn` is identity/lifecycle and already heavy —
  fork belongs there because its claim is session *continuation*, while `%wait`'s claim is launch
  *ordering*; `gate` owns the human wait; `automation` owns AXE plumbing (`wait_checks` is
  implementation, not thesis); `tools` owns capacity, which is `%queue`'s job since the 2026-09-08
  split.

## Disagreements resolved

| Question | Positions | Resolution |
| --- | --- | --- |
| Backticks in the claim? | grk/mus/cdx used them; cld said they render escaped | **cld verified correct.** The live `[!records]` index shows `` \`#research_swarm\` `` and `` \`#fork:\<name\>\` `` with literal escapes. Plain `%wait` reads fine unformatted; the recommended claim has no backticks. |
| Voice: first person vs product sentence | gem/cld first-person hook; grk argued the Dec-3 winners are product sentences | **Hybrid.** The album index shows both in band; the strongest recent claims are product sentences with first-person touches ("my attention", "choices I've already made"). Sentence 3's "my follow-ups" carries the personal register without a confessional opener. |
| Length | grk 33 words ↔ gem 82 words | ~70 words / 3 sentences, matching the longest recent strong claim (`glossary_and_decisions_memory_webs`, 66 words, same problem→mechanism→payoff rhythm). The [one-sentence fallback](#bottom-line) is provided. |
| Lead emphasis | cdx submit-ahead; cld prompts-wait hook; grk fail-closed + no-YAML; mus stripped-before-model; gem babysitting pain | All five survive, one per beat: hook (cld), park-at-zero-cost + fail-closed (mus/gem + grk), follow-ups + scale + no-YAML (cdx/cld/gem/grk). |

## Verified facts the claim rests on

Cross-checked by at least two independent reports and re-verified by the lead against the current
checkout (HEAD `dc4887d32f`) and the live vault on 2026-12-04:

- **Task:** `sase_blog.md:38` — `[/] #task Add "The Wait Directive" to "Prompt Macros" section! ^wait-record`
  (in progress, work-logged "apollo research"), one of four sibling record tasks created 2026-12-04;
  `^record-alternations` owns `%alt` fan-out and must not be smeared into this claim.
- **Record contract** (bob-cli `glossary:record-note`, album note): required `status`, `claim`,
  `section` (16 fixed keys); `claim` is an `index_facets` member rendered inline in the
  `[!records]` index and promoted to the `> [!quote] Claim` callout in section/status tracks —
  it must be a single-paragraph, YAML-clean standalone thesis; evidence goes in dated `## Notes`
  (`dated_notes: true`).
- **Directive semantics** (`docs/reference/macros/directive-launch.md`, `sase/memory/macros.md`):
  `%wait:<name>` / `%w`; bare `%wait` = last named agent (after a fan-out segment that means the
  last launched child, not every sibling — teach joins with explicit comma lists, per cdx);
  comma list = AND join; success-only release; blocked waiters alarm rather than expire;
  `%queue` took `runners=`/`priority=` (migration error on `%wait`); `%hold` is the reverse;
  `#t:5m` ≡ `%wait(time=5m)`; `#fork` implies `%wait`.
- **Zero-cost parking:** lean waiter process only; `0` load in `sase agent load`; workspace prep
  deferred until after admission.
- **History (cld):** `%wait` landed 2026-02-21 (`1425bcf831`), one week after SASE's first commit —
  one of its oldest directives; grew `bead=`, `hood=`, `for_epic=`, `target=` and shed capacity
  keywords to `%queue`.

## Notes seeds for the record

Seeds for the record's `## Notes` (keep out of the claim):

- PROOF: `~/tmp/screenshots/20260616_115015.png` — already flagged in `sase_blog.md` as an
  "excellent example"; one frame shows a 4-way epic fan-in (`%w:sase-4q.1,…,sase-4q.4` → land) *and*
  a 5-deep chain of interactively stacked WAITING follow-ups, with `w edit wait · W new w/ wait` in
  the TUI footer. Re-shoot before Ready (per the directed-zettelkasten review).
- DATA: ~1 in 5 prompts I typed in Oct–Nov 2026 carried a `%wait`; nine in ten of those were "plan
  once that research lands" (`#plan … %w:research.<id>.linker`).
- STRICT: never fails open — a dead blocker raises "Wait dependency can never self-resolve"
  instead of letting the next step run on bad output; success is a recorded outcome, not proof the
  upstream work is *correct* (cdx).
- BOUNDARIES: `%queue` = capacity (briefly lived on `%wait` as `runners=`/`priority=` before the
  2026-09-08 split — "what must finish first" and "how much runs at once" are different questions);
  `%hold` = reverse wait; monitors/gates = mid-turn; `#fork` = continue (and implies `%wait`).
- COMPOSER: pane order never sequences agents; a bare `%wait` waits on the pane above.
- LINKS: `[[sase_blog_zettel/agent_control_flow]]` (principle), `[[sase_blog_zettel/the_fork_macro]]`,
  `[[sase_blog_zettel/mayor_vs_cockpit]]`, `[[sase_blog_zettel/turn_session_clan_tribe]]` (clan
  waves are drawn from waits), future `alternations` record (fan-out dual).
- HONEST EDGE: cross-machine waits (`%wait:athena.foobar` after `%dispatch`) are still open work.
- PRECEDENT: Airflow/Prefect already do declarative task dependencies; the blog's angle is the
  mechanism living in the launch prompt itself, not novelty of dependency graphs (cdx).

## Request and provenance

**Date:** 2026-12-04 · **Lead researcher** (consolidating `__cdx`, `__cld`, `__grk`, `__mus`, `__gem` plus own verification)

> **Research query:** Best possible `claim` (one to four sentences) and `section` for the new
> `~/bob/sase_blog_zettel/` record note requested by `sase_blog.md#^wait-record`
> ("Add 'The Wait Directive' to 'Prompt Macros' section!"), read against the bob-cli
> `glossary:record-note` contract.

Peer reports consolidated here (moved beside this file): `the_wait_directive_record__{cdx,cld,grk,mus,gem}.md`
(grk's Mermaid figures `figure_pipeline.*` / `figure_neighbors.*` moved alongside to keep its image
references resolving). All five independently recommended `section: macros`; claim texts differed
as analyzed [above](#disagreements-resolved). Lead verification touched `~/bob/sase_blog.md`, `~/bob/sase_blog_zettel.md` and
its generated index, `~/bob/sase_blog_zettel/{agent_control_flow,the_fork_macro}.md`, bob-cli
`glossary:record-note`, sase `obsidian.md` reference memory, and
`docs/reference/macros/directive-launch.md` at HEAD `dc4887d32f`.
