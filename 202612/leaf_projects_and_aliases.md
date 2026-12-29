# Can project aliases give you leaf projects?

2026-12-29 · bead `sase-26v` · follows `research:202612/sase_project_family_tree.md` in `bob-cli`

> **Question:** Would it be enough to alias every `bbugyi200/` side project to `dev`, so `+roost` launches in the `dev`
> repo? Does every project fit under `dev`? And should "leaf" projects run on their parent's instructions?

## Short answer

- **Leaf projects are a good idea, but aliases can't provide them.** An alias is a second name for the same project.
  `+roost` would start an agent in `dev` without ever telling it you said "roost".
- **Aliases would also behave differently on each machine.** `roost` is already its own project on athena and the Mac,
  so SASE refuses the alias there.
- **Almost everything fits under `dev`.** The exception is your interview project. It belongs under `job`, and it is
  private while `dev` is public.
- **Try it with a small macro first.** Then build a real `leaf` setting if you find yourself using it.

## What an alias does, and what you want

```mermaid
---
title: "What happens when you type “+roost fix the lid timer”?"
accTitle: "Alias versus leaf project"
accDescr: "With an alias, SASE swaps +roost for dev, and the agent starts in dev seeing only fix the lid timer, so it never learns that you meant roost. With a leaf project, the agent also starts in dev, but roost is already open, roost's memory is added to dev's instructions, and a short note names roost. Its plans and beads are saved under dev."
config:
  layout: dagre
  flowchart:
    rankSpacing: 26
    nodeSpacing: 30
    wrappingWidth: 330
---
flowchart TB
  subgraph LEAF["Leaf project (proposed)"]
    direction TB
    L1["`**Look up roost**<br/>dev lists it as a leaf`"]
    L2["`**Start in dev**<br/>roost already open`"]
    L3["`**Agent reads**<br/>both memories, and a note naming roost`"]
    L4["`**Code goes to roost**<br/>plans and beads go to dev`"]
    L1 --> L2 --> L3 --> L4
  end
  subgraph ALIAS["Alias (works today)"]
    direction TB
    A1["`**Swap the name**<br/>+roost becomes +dev`"]
    A2["`**Start in dev**<br/>dev's instructions only`"]
    A3["`**Agent reads**<br/>“fix the lid timer”`"]
    A4["`**Which repo?**<br/>roost is never mentioned`"]
    A1 --> A2 --> A3 --> A4
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class A1,A2,A3,L1,L2,L3 focus
  class A4 risk
  class L4 outcome
  style ALIAS fill:none,stroke:#C0392B
  style LEAF fill:none,stroke:#2E7D4F
```

_Both start in `dev`. Only the leaf project tells the agent which repo you meant._

You had the field name right: it is `aliases`, under `projects.dev` in your `sase.yml`. (The vault has a separate one,
`project_name_aliases`, which only matches a note to a SASE project.) I tried the aliases on copies of your project
files:

| Alias on `dev` | apollo      | athena      | Mac (not tested) |
| -------------- | ----------- | ----------- | ---------------- |
| `roost`        | works       | **refused** | **refused**      |
| `snipstop`     | works       | **refused** | works            |
| `actstat`      | works       | **refused** | works            |
| `nut`          | **refused** | works       | works            |

"Refused" means the name already belongs to a project on that machine, so `+roost` would start in `roost` on athena and
in `dev` on apollo. The Mac column is what its project list implies.

There is a second trap. Once `roost` is an alias, an agent in `sase` that runs `sase repo open roost` **gets the `dev`
repo, with no warning**.

## Does everything fit under `dev`?

```mermaid
---
title: "Which repos would be main projects, and which leaves?"
accTitle: "Main projects and leaves in the family tree"
accDescr: "dev is a main project. Under it, bob-cli, sase and fleet are main projects too. dev's leaves are roost, snipstop, actstat and nut. sase's leaves are sase-telegram and its other public plugins. The job area is separate from dev and is the parent of a private interview project."
config:
  layout: dagre
  flowchart:
    rankSpacing: 34
    nodeSpacing: 18
    wrappingWidth: 190
---
flowchart TD
  D["`**dev**<br/>public`"]
  S["`**sase**`"]
  BF["`**bob-cli, fleet**`"]
  DL(["`**roost, snipstop,<br/>actstat, nut**`"])
  SL(["`**sase-telegram**<br/>and other public plugins`"])
  J["`**job**<br/>private`"]
  Y["`**interview project**<br/>private, not under dev`"]
  D --> DL
  D --> S
  D --> BF
  S --> SL
  DL ~~~ J
  J --> Y
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class D,S,BF,J focus
  class DL,SL outcome
  class Y risk
```

_Blue boxes are main projects and green ones are leaves. Being under `dev` doesn't make a project a leaf: `sase`,
`bob-cli` and `fleet` stay main projects._

- **The interview project goes under `job`.** All seven vault notes named after it are filed there. (I've left its name
  out because this report is public.)
- **`roost` and `nut` could go under `fleet`,** which links to both today. I'd pick `dev`, where your vault files them.
  `fleet` can keep its links.
- **A leaf must not be more private than its parent.** Its plans, beads, research and prompts are saved with the
  parent's, and `dev`'s are public. So `sase-spotify`, which is private, should stay a main project too.

## How a leaf project should work

|                         | Main project           | Leaf project                                        |
| ----------------------- | ---------------------- | --------------------------------------------------- |
| Examples                | `sase`, `bob-cli`      | `roost`, `snipstop`, `sase-telegram`                |
| The agent starts in     | its own repo           | the parent's repo, with the leaf **already open**   |
| Instructions            | its own                | the parent's, plus the leaf's memory and a note     |
| Plans, beads, research  | its own sidecar repos  | the parent's                                        |
| Where it's declared     | on each machine        | one line in the parent's `sase.yml`                 |

**This flips one part of your idea.** You pictured the agent starting in `roost`, with `dev` within reach. Starting in
`dev` is much simpler, because SASE works out settings, memory, plans and beads from the repo an agent starts in. All of
that is then correct with no changes, and only `roost` has to be added.

It could look like this:

```yaml
# dev's sase/sase.yml
repos:
  linked:
    - name: roost
      path: ../roost
      description: Closed-lid awake sessions for the MacBook.
      leaf: true # proposed
```

And the note to the agent:

> You were launched as `+roost`, a leaf of `dev`. Make your code changes in `sase/repos/linked/roost`, which is already
> open. Plans, beads and research belong to `dev`.

**The parallel with Bob holds.** In Bob, "leaf" means a project's time is counted under the project above it. Here it
would mean its work is recorded there. The difference is that Bob works it out from the note tree, while SASE has to be
told.

## Is it worth building?

Yes for tidiness, but **it would barely change what agents read today**:

| What I measured                                     | Result                                                                    |
| --------------------------------------------------- | ------------------------------------------------------------------------- |
| `roost`'s instructions compared with `dev`'s        | The same, except for the project's name and one 541-byte safety note      |
| Memory notes written for `snipstop`, `actstat`, `nut` | None                                                                    |
| Sidecar repos kept for `roost`, `snipstop`, `actstat` | 19. `roost` has no saved plans; `snipstop` and `actstat` have no beads  |
| `dev` agents opening one of the four leaves         | 74 of 2,489 repo opens (3%), and 55 of those were `snipstop`              |
| `sase` agents opening `sase-telegram`               | 149 times, on apollo alone                                                |

So for `dev`'s leaves, the gain is a shorter prompt and 19 fewer repos to look after. That upkeep is real: in November a
half-set-up `roost` project sent you hourly alerts overnight. **The bigger gain is under `sase`,** which has a lot of
memory of its own and leaves that agents open often.

Size isn't a problem. `sase`'s instructions plus `sase-telegram`'s come to about 17 KB, and the tightest limit, Codex's,
is 32 KB.

## What I'd do

1. **Now: add a macro, not aliases.** Then type `+dev #leaf:roost fix the lid timer`. A macro can't choose the project
   itself, so you still need `+dev`.

   ```yaml
   macros:
     leaf:
       input:
         repo:
           type: word
       content: |-
         This task is about the {{ repo }} repo. Before anything else, open it with `/sase_repo` as
         `gh:bbugyi200/{{ repo }}` and read its AGENTS.md. Make your code changes there. Plans, beads and
         research stay in this project.
   ```

2. **If you use it often, build `leaf: true`.** It doesn't have to wait for the family tree, because the parent lists
   the leaf. It needs work in both `sase` and `sase-core`:
   - make `+roost` find the leaf, open it before the agent starts, and add its memory and the note
   - keep the name `roost` on the run, so you can still filter by it
   - refuse a leaf that is more private than its parent
   - fetch the leaf from GitHub if it isn't on the machine; today a linked repo with no local copy fails to open
3. **Then convert `roost`, `snipstop` and `actstat`.** Even a disabled project keeps its name, so rename each one first,
   as you did with `tailnet-old`. Leave the old sidecar repos in place until you've checked them for anything you want.

The last report said a parent should never pass memory to its children. This doesn't break that rule: a leaf's agent _is_
a `dev` agent, so nothing is inherited.

## What I checked, and what I didn't

- **Aliases:** tested on copies of apollo's and athena's project files. Nothing real was changed.
- **Macro:** I checked that the text expands correctly. I didn't launch an agent with it.
- **Repo opens:** from `sase repo log` for `dev` on all three machines, and for `sase` on apollo only.
- **Not done:** I built nothing, and I didn't look for every place in SASE that would need to know about leaves.

## Sources

- SASE at `14c543784c`: `src/sase/project_alias_records.py` (names must be unique), `src/sase/main/repo_open_external.py`
  (aliases when opening repos), `src/sase/instructions/sections_assemble.py` (how instructions are put together)
- SASE docs: `docs/reference/macros/reference-syntax.md` (project tags) and
  `docs/reference/config/repositories-behavior.md` (linked repos)
- `decisions:corpus-before-mechanism`, the reason to try the macro first, and `decisions:instructions-per-invocation`
- Bob's glossary entry for "Leaf Project"
