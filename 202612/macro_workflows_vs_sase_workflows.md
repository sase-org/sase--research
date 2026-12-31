# Should macro workflows become "SASE workflows" with their own prefix?

> **Research query:** Would it be a good idea to make "macro workflows" a related but independent concept, by renaming
> them to "sase workflows" and giving them a different prefix in prompts? Why or why not?
>
> Bead: `sase-29n` · Checked against sase `3602067333` on 2026-12-30

## Answer

**No. Keep the name, and keep `#`.**

- **The split would fall in the wrong place.** 18 of the 22 macro workflows expand inside your prompt, just like any
  other macro. `#gh`, `#pr`, `#commit` and `#fork` are all workflows.
- **The workflows that really are different already have their own prefix.** The other 4 run on their own and use `#!`,
  as in `#!sync`. On athena, no saved prompt has used `#!` since July.
- **"SASE workflow" would be a less clear name.** Claude Code and GitHub both have their own "workflows" for running
  agents.

The idea does have something right: "workflow" is a real concept, and its definition is weak. **I'd fix the glossary
entry instead** (wording below).

## Where the real line is

![Grid of the 22 macro workflows, 18 inline and 4 standalone, above bars showing how many saved prompts use each kind](macro_workflows_vs_sase_workflows.png)

*Workflows that expand inside a prompt are everywhere; workflows that run on their own are rare.*

The 99% is inflated: automated launches are included, and a `+sase` tag can be saved as `#gh:`. Even without `#gh` and
`#git`, inline workflows appear in about 75 times as many prompts as `#!`.

## Why not

### 1. They aren't independent today

```mermaid
---
title: "When does SASE know a reference is a workflow?"
accTitle: "How SASE resolves a macro reference"
accDescr: "A reference goes through one shared lookup. The definition's contents then decide whether it is a text macro, an inline workflow, or a standalone workflow."
config:
  flowchart:
    rankSpacing: 30
    nodeSpacing: 24
    wrappingWidth: 260
---
flowchart TD
  REF["`**Reference**<br/>typed in a prompt`"]
  LOOK["`**One shared lookup**<br/>same names, same arguments`"]
  Q{{"`**What is inside?**`"}}
  MD["`**Text macro**<br/>#plan<br/>adds text`"]
  subgraph YML["Macro workflows (.yml files)"]
    INL["`**Inline workflow**<br/>#pr<br/>adds text, runs steps`"]
    STA["`**Standalone workflow**<br/>#!sync<br/>runs on its own`"]
  end
  REF -->|"is looked up"| LOOK
  LOOK -->|"finds a definition"| Q
  Q -->|"only text"| MD
  Q -->|"text and steps"| INL
  Q -->|"only steps"| STA
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class MD,INL focus
  class STA decision
  class REF,LOOK,Q muted
  style YML fill:none,stroke:#6B7280
```

*SASE finds a macro first and learns whether it is a workflow second. The new prefix would split at the grey outline.
The difference you notice in a prompt is blue versus yellow, and `#!` already marks that.*

- **They share everything around the call:** names, arguments, search order and completion. SASE even turns each text
  macro into a one-step workflow internally.
- **You'd have to know how a macro is built before you could call it.** Adding one cleanup step to a Markdown macro
  makes it a `.yml` file. Today callers don't notice. With a new prefix, every call would have to change.

### 2. SASE tried a wider split and took it back

| When | What changed |
| --- | --- |
| 30 April | `#!` added for workflows that run on their own |
| 4 May | `#!` also required for macro swarms (one macro that starts several agents) |
| 17 June | Swarms moved back to `#` |
| 11 July | A research report recommended dropping `#!` completely; that hasn't happened |
| 15–18 July | Five of the nine standalone workflows removed, four of them in favour of scheduler jobs |

The group that would best justify a separate concept is shrinking: 9 in July, 4 now, and 2 of those only exercise the
workflow engine.

### 3. The name is already taken

- **Claude Code:** a "dynamic workflow" is a script that runs many subagents. SASE agents running on Claude can see
  that feature, so "write a SASE workflow" could send one to the wrong tool.
- **GitHub:** Actions workflows, and now Agentic Workflows, which are Markdown files that run agents.
- **SASE's code:** `workflow_type` means the workspace provider, such as `gh` or `git`.

"Macro workflow" avoids all three.

### 4. It would cost a lot for little gain

Renaming xprompts to macros took 11 phases, a follow-up epic and at least 26 commits in the sase repo, and touched
seven other repos. This would be smaller, but it would still change the most-used syntax in saved prompts, plugins, editors and
docs.

## The best case for doing it

| Argument | My view |
| --- | --- |
| Workflows have their own file format, docs page and row in the TUI. | True, but that matters to people writing them, not people calling them. |
| "Macro" is an odd word for something that only runs steps. | True for 4 of 22. Macros in Excel and Vim also run steps. |
| `#pr` has side effects and `#plan` doesn't, yet they look alike. | The strongest point. The completion menu already labels each entry's kind, and a new prefix would still miss swarms, which start several agents from a Markdown file. |

## What I'd do instead

**Rewrite the glossary entry.** It currently defines a macro workflow by its file type: "`.yml` file -> multiple steps".
Suggested text:

> A macro workflow is a macro made of ordered steps, written as a `.yml` file. An **inline workflow** has a
> `prompt_part` step, expands inside your prompt, and is called with `#name`. A **standalone workflow** has no
> `prompt_part`, runs on its own, and is called with `#!name`.

In everyday writing, plain "workflow" is fine once the context is clear.

**Look at this again if** standalone workflows become common, or people mostly start them from somewhere other than a
prompt. Even then, rename only that group and keep `#!`.

## How I checked

- **Catalog:** `sase macro list` on athena, which gives 134 entries, including plugins and home macros.
- **Usage:** all 13,114 prompts saved on athena from 6 July to 27 December, read with SASE's own reference pattern.
  Code blocks and inline code were skipped. Other machines aren't included.
- **Decisions:** none of the 43 recorded decisions covers macro naming or prefixes.
- **Limits:** scheduler runs that never reach prompt history aren't counted. The "wrong tool" risk with Claude Code is
  my judgement; I didn't test it.

## Sources

- Code: `src/sase/macro/workflow_models.py` (`prompt_kind`), `src/sase/macro/loader.py` (`get_all_prompts`),
  `src/sase/macro/models.py` (`macro_to_workflow`),
  `src/sase/ace/tui/widgets/_prompt_input_bar_completion_rows_simple.py`
- History: `1ea4c04cbd`, `03b5367e68`, `a2771d3bc8`, `22654f82b6`, `d383322e76`; bead `sase-1eq`
- Earlier research: [xprompt to macro naming verdict](../202610/xprompt_to_macro_naming_verdict.md),
  [should `#!` be removed?](../202607/standalone_xprompt_final_research_20260711.md),
  [separating standalone workflows](../202604/standalone_workflow_xprompt_split.md),
  [SASE terminology renames](../202609/sase_terminology_renames/sase_terminology_renames.md)
- Claude Code, [Dynamic workflows](https://code.claude.com/docs/en/workflows)
- GitHub, [About GitHub Agentic Workflows](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/about-github-agentic-workflows)
