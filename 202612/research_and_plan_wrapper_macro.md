# Can `#research_and_plan` wrap `#research_swarm`?

Research report · 2026-12-27 · bead `sase-26b` · tested on sase `670db69ab5`

> **Question:** Can I define `#research_and_plan` today as a `#research_swarm(…)::` call with my usual options, the text to the right of the macro, and some fixed text, so that a few short labels launch the whole swarm?

## Answer

**Yes, in a SASE prompt.** Give the macro a `prompt` input and end its body with a `---` line. Without that line, one agent launches instead of eight, and nothing warns you.

**No, in a Bob task's `sase` block.** Use the full `#research_swarm(…)` call there.

## The macro

Add this under `macros:` in `~/.config/sase/sase.yml` (edit it through chezmoi):

```yaml
research_and_plan:
  description: Research swarm with my usual models, then a plan for review.
  input:
    prompt: text
  content: |-
    #research_swarm(lead_model=@xxlarge,gemini=true,image=true,image_model=codex/gpt-6.3-astra,grok=true,plan=true):: {{ prompt }} Some other text here...
    ---
```

Then type:

```text
+sase #research_and_plan:: #beau
```

`{{ prompt }}` is your "text to the right of the macro". The `::` after the macro name is what captures it, across blank lines too. I read `#+sase` in the question as the project tag `+sase`, which goes first.

```mermaid
---
title: "What does your macro launch?"
accTitle: "Wrapper macro with and without a closing separator"
accDescr: "Without a closing --- line the wrapper launches one confused agent. With it, all eight swarm agents launch."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 40
    wrappingWidth: 260
---
flowchart TD
  T["`**You type**<br/>+sase<br/>#35;research_and_plan:: #35;beau`"]
  Q{{"`**Does the macro body<br/>end with a --- line?**`"}}
  BAD["`**1 agent**<br/>Briefed as researcher cdx only`"]
  SW["`**#35;research_swarm runs**<br/>with your options, your text,<br/>then your fixed text`"]
  R["`**4 researchers**<br/>cdx, cld, grk, gem`"]
  L["`**Lead**<br/>@xxlarge`"]
  P["`**Planner**<br/>Plan for your review`"]
  I["`**Image, then linker**<br/>Published report`"]
  T --> Q
  Q -->|"No"| BAD
  Q ==>|"Yes"| SW
  SW -->|"starts"| R
  R -->|"all report to"| L
  L -->|"then"| P
  L -->|"then"| I
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class T,Q focus
  class SW,R,L,P,I outcome
  class BAD risk
```

*The closing `---` line decides whether you get the full swarm or one agent.*

**Why `---` matters.** At launch, SASE only looks inside a macro for a swarm if that macro is itself a swarm, and a `---` line is what makes it one. The empty part after the line is dropped, so it adds no agent.

## Which form to use

```mermaid
---
title: "Which form should you use?"
accTitle: "Choosing a form by where you type it"
accDescr: "In a SASE prompt use the wrapper macro. In a Bob task's sase block use a snippet or the full call."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 40
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Where are you typing?**`"}}
  Q2{{"`**Where does your<br/>fixed text go?**`"}}
  A["`**Wrapper with an input**<br/>#35;research_and_plan:: #35;beau`"]
  B["`**Wrapper with no input**<br/>#35;research_and_plan #35;beau`"]
  C["`**Full #35;research_swarm call**<br/>Type it, or insert it<br/>with a snippet`"]
  Q1 -->|"SASE prompt"| Q2
  Q1 -->|"Bob task's<br/>sase block"| C
  Q2 -->|"After your text"| A
  Q2 -->|"Before your text"| B
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class Q1,Q2 decision
  class A,B outcome
  class C muted
```

*Use the wrapper in SASE prompts, and the full call in Bob blocks.*

**To skip the `::`**, drop the input and put the fixed text first:

```yaml
research_and_plan: |-
  #research_swarm(lead_model=@xxlarge,gemini=true,image=true,image_model=codex/gpt-6.3-astra,grok=true,plan=true):: Some other text here...
  ---
```

`+sase #research_and_plan #beau` then sends `Some other text here... #beau`. Your text can only come last in this form.

In both forms, type `+sase` in the prompt. If you put it inside the macro, only the first agent gets the project (`sase-1y2`).

**In a Bob block**, SASE looks for a macro that declares `task_dispatch`, and it does not look inside a wrapper for one. A Snipstop snippet saves the typing, because it inserts the full call as text:

```bash
sase snippet add rap '#research_swarm(lead_model=@xxlarge,gemini=true,image=true,image_model=codex/gpt-6.3-astra,grok=true,plan=true):: $1 Some other text here...$0'
```

## What I tested

I ran SASE's own expansion code on each form. No agents were launched, and your config is unchanged.

| Form | Where | Result |
| --- | --- | --- |
| Wrapper with `---` | SASE prompt | ✅ 8 agents, same prompts as the full call, all in `+sase` |
| No-input wrapper with `---` | SASE prompt | ✅ 8 agents, fixed text first |
| Wrapper without `---` | SASE prompt | ❌ 1 agent, briefed as researcher `cdx` of a swarm that never starts |
| Full `#research_swarm` call | Bob block | ✅ 8 agents |
| Wrapper with `---` | Bob block | ❌ Treated as a single worker, then invalid: two `%id` directives |
| Wrapper with `---` and `task_dispatch` | Bob block | ❌ Refused: "no concrete owner" |

- "Same prompts" ignores the unique ID that each launch generates.
- The Bob rows used `@xlarge` as the lead model, because the test setup does not load `@xxlarge`.
- I checked what the snippet inserts, but did not add it or try it inside Obsidian.
- A full copy of `research_swarm.md` with new defaults also works in a Bob block, but it would miss later plugin updates.

## Recommendation

Add the first macro for SASE prompts. Add the `rap` snippet if you also want this in Bob tasks.

## Follow-ups

- `sase-26c` (new): a wrapper without `---` should launch the swarm or stop with an error.
- `sase-245` (already open): Bob blocks should see a swarm inside a wrapper. I added this evidence to it.

## Sources

- `src/sase/agent/macro_swarm.py:257`: only macros with a `---` line count as swarms; nested swarms are expanded from there.
- `src/sase/macro/segment_separators.py:13`: the `---` check.
- `src/sase/bead/work_sase_block.py:123` and `src/sase/bead/work_sase_swarm.py`: how a Bob block picks and expands a swarm.
- `docs/reference/macros/arguments.md`: what `::` captures.
- `docs/reference/macros/multi-agent-prompts.md`: macro swarms.
