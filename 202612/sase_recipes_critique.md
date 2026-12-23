# Are "sase recipes" a good idea?

_2026-12-23 · Critique of the `^sase-recipes` task_

## Short answer

**Yes, but build a smaller version.** You already reuse the same few launches, so naming them makes sense. I would change three things:

1. **Call recipes with a plain `#name`.** Skip the new `##name` syntax.
2. **Don't require one per bead type.** Start with the four launches you already repeat.
3. **Add a missing requirement: SASE must expand a recipe before it checks the block.** Without this, a recipe that plans gets filed as a task that doesn't.

## Four recipes cover almost everything you launch

![Bar chart of 69 real sase blocks: 42 plan then build, 13 research swarm, 7 check first, 4 single-agent report, 3 other, with the median length of each](sase_recipes_critique_block_shapes.png)

- **Research launches gain the most.** Their blocks are long, and nearly all of that text is pasted.
- **"Plan, then build" saves little typing.** Its typical block is 18 characters. The gain there is changing your default model or reviewer in one place.
- **Your pasted copies have already drifted.** The `rsa` snippet leaves out `plan=true`, but 12 of your 13 swarm blocks have it.

A snippet pastes a copy, while a recipe is a reference. That difference is the reason to build this.

## The missing requirement: expand first, then check

SASE decides whether a block plans by looking for four macro names: `plan`, `tale`, `epic` and `if_so_plan`. It does not look inside other macros. I ran test recipes through the real block compiler, without launching anything:

| Block | What SASE decides | Correct? |
| --- | --- | --- |
| `%m:opus #grill #plan` | Planning task | Yes |
| `#build`, a macro holding that same text | Direct task, though the agent is still told to plan | **No** |
| `#research_swarm(plan=true, …)` | Swarm with a planner | Yes |
| `#deep`, a macro holding that swarm call | One ordinary worker | **No** |
| `##build` | Plain text, default model, no error | **No** |

The wrong answer matters beyond the label. It sets the bead's size and its delivery instructions. It also skips the check that keeps private tasks out of a public plans repo.

```mermaid
---
title: "What does SASE see when a block says only #build?"
accTitle: "Recipe resolution today and proposed"
accDescr: "Today SASE checks the name build, finds no plan request, and files a direct task even though the agent plans. Proposed: SASE expands the recipe first, runs the same checks on the expanded text, and files a planning task."
config:
  layout: dagre
  flowchart:
    rankSpacing: 26
    nodeSpacing: 28
    wrappingWidth: 320
    subGraphTitleMargin:
      top: 4
      bottom: 18
---
flowchart TB
  BLOCK["`**Block: #build**<br/>stands for %m:opus #grill #plan`"]
  subgraph NEXT["Proposed"]
    direction TB
    P1["`**Expand the recipe**<br/>to its full text`"]
    P2["`**Run today's checks**<br/>on that text, sees #plan`"]
    P3["`**File a planning task**<br/>large, plan store checked`"]
    P4["`**Save name and text**<br/>on the bead`"]
    P1 -.-> P2
    P2 -.-> P3
    P3 -.-> P4
  end
  subgraph TODAY["Today"]
    direction TB
    T1["`**Check the name**<br/>build is not a known planner`"]
    T2["`**File a direct task**<br/>medium, no plan store check`"]
    T3["`**Agent plans anyway**<br/>record and run disagree`"]
    T1 --> T2
    T2 --> T3
  end
  BLOCK -.-> NEXT
  BLOCK --> TODAY
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class BLOCK focus
  class T1,T2,T3 risk
  class P1,P2,P3,P4 outcome
  class P1,P2,P3,P4 proposed
  style TODAY fill:none,stroke:#C0392B
  style NEXT fill:none,stroke:#2E7D4F
```

_Expanding the recipe first lets every existing check work unchanged. Red is today, dashed green is proposed._

## Your requirements, one by one

| You wrote | Verdict | What I would write instead |
| --- | --- | --- |
| Recipes are what sase blocks should contain | **Loosen** | A block *may* call one recipe. Free text and one-off blocks still work. |
| Use the new `##foo` syntax | **Drop** | Use `#foo`, and put `recipe: true` in the macro's definition. |
| A workflow with a `bead` kwarg gets the bead automatically | **Mostly done** | Recipes use `{{ bead_id }}`, which already works in every block. Don't add a second name. |
| Add a glossary strand | **Keep, rename** | Call it **Launch Recipe**, with "sase recipe" as an alias. |
| Every task bead type has a recipe | **Defer** | Types share one default. A type can name its own recipe once it needs one. |

**Why not `##foo`?** I found no sign that it exists yet: SASE's parser accepts only `#` and `#!`. Adding it means teaching the terminal app, Neovim, Obsidian and the capture panel a third marker. `#research_swarm` already shows the simpler pattern: its definition says it is special, and you call it like any other macro.

**Why not one per bead type?** All types already share one worker prompt, `#bd/work_task`. Of the 665 non-Bob task beads created in `sase` and `bob-cli` in the last 30 days, only 1 is recorded as worked by its own agent. Per-type recipes would sit unused.

**Why rename it?** "Recipe" already means two other things: what a recurring Bob task carries forward, and a `just` command in SASE. Bob's docs already call a block's contents a "launch recipe".

## Three rules to add

- **The block beats the recipe.** `#build %m:sonnet` should use Sonnet. Today, setting the model twice is refused, and one of your 69 blocks does exactly that.
- **Save both the name and the expanded text on the bead.** Then editing a recipe never changes a task you already launched.
- **One recipe per block, and recipes can't call recipes.** This keeps it easy to see what will run.

## The task, rewritten

```text
Add support for launch recipes ("sase recipes")!
  - A recipe is a macro marked `recipe: true` whose body is a complete sase block.
  - Call it like any macro (`#build`). A block may use one recipe or none.
  - SASE expands the recipe first, then runs all of today's block checks on the result.
  - Anything set in the block (model, project, queue) beats the recipe.
  - The bead stores both the recipe name and the expanded text.
  - `{{ bead_id }}` works inside a recipe, just as it does in a block.
  - Ship four: plan then build, research swarm, check first, single-agent report.
  - Refuse an unknown `##name` in a block instead of launching it as plain text.
  - Add a "Launch Recipe" glossary strand that rules out the two other meanings.
  - Later, only if needed: let a task bead type name its own recipe.
```

**Size: large.** The expansion belongs in `sase-core`, with smaller changes in `sase` and `sase-bob`, and the recipes themselves in your dotfiles.

**If you want something today:** add `plan=true` to the `rsa` snippet. Don't wrap planning or swarm launches in ordinary macros until expansion lands.

## What would change my mind

- **On `##`:** you want Bob to recognize a recipe without asking SASE. Bob treats block text as opaque today, so a distinct marker would help there.
- **On bead types:** you start launching agents straight from bug, CI or flake beads, and they need different setups.

## How I checked

- **Blocks:** all 84 `bob` beads in the project stores I could read, 69 of them with a block, from Dec 21 to 23. That is only three days, so the mix may shift.
- **Compiler:** installed SASE's `compile_sase_block_task_prompt` in dry-run mode, with test macros added in memory. `build` and `deep` are my example names.
- **Name list:** `PLANNING_MARKERS` in sase-core's `sase_block/analyze.rs`.
- **`##`:** searched the code in `sase`, `sase-core`, `sase-bob` and `bob-cli`, SASE's plans and beads, and every open vault task outside reference notes. The only other hit was an unrelated capture idea.
- **Bead types:** counted a bead as "worked by its own agent" when its assignee is its own ID. Work done under an epic is not counted.
- **Revisions:** sase `ef744258fc`, sase-core `7d6e2daffb`, sase-bob `e315fd70ba`, bob-cli `0ef190b339`.
