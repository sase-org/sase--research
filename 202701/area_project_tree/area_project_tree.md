# Area and project repos: a project tree with copied inheritance

> **Research query:** What is the best way to implement the new area/project/sub-project concept in SASE, where every
> project repo has an area or project repo as its parent, shows clear lineage for the memories and settings it inherits,
> and appears in one parent/child list? Is this a good idea, or would you take a different approach, and which
> adjustments to the requirements are justified? The design should be intuitive, reliable and beautiful, and the
> analysis should end with a recommended solution.

![Infographic titled Build the project map first. 88% of 737 cross-project memory reads went to a child or grandchild and only 1% went to a parent, on Athena from Dec 30, 2026 to Jan 1, 2027. A small tree shows the dev area above the sase and bob-cli projects. Step 1, map the projects: show the same tree in agent instructions and selected READMEs; a parent is optional. Step 2, share settings: start with a worker weight of 4 from dev; local settings in sase.yml override inherited values. Step 3, share memory: mark individual notes, rules or glossary entries for sharing and label each copy with its source. Copy at setup, read locally: sase init copies shared items from the parent, and agents launch using only local files. Private parents never pass content to public children.](area_project_tree_infographic.png)

## Bottom line

**Build it, in [three steps](#recommended-solution) that each stand alone: the tree and its map, then shared settings,
then shared memory.**

- **You were right about copying, and settings should work the same way.** [`sase init` copies both](#copying). Nothing
  looks up the tree when an agent launches.
- **Copied settings get their own file,** `sase/inherited.yml`. Your `sase.yml` holds only what you wrote, and
  [it wins](#overrides-and-order).
- **Parents share item by item.** Nothing leaves a repo unless it is [marked as shared](#shared-memory).
- **Call the parent/child list a ["project map"](#the-project-map).** "Roster" already means the index of a memory web.
- **The map is worth the most today.** Shared settings and memory are [real but small](#whether-this-is-a-good-idea).
  They would grow if `sase-bob` became the parent of `sase` and `bob-cli`.

See also [the changes to your requirements](#changes-to-your-requirements) and [four questions for
you](#questions-for-you). Each question has a default, so none blocks the plan.

_2027-01-01 · bead `sase-2b7` · lead report, merging the `cdx`, `cld`, `grk` and `gem` reports with
[my own checks](#what-i-checked)_

## Whether this is a good idea

Yes. All four researchers said so independently, and my checks agree. But your three benefits are not equally strong.

### How strong each benefit is

| Benefit | Verdict | Evidence |
| --- | --- | --- |
| Parent/child list | **Strongest** | You keep one by hand in the `life` and `dev` READMEs. Agents already work this way (chart below) |
| Shared settings | **Real, but one setting** | `roles.worker.weight: 4` is repeated in `dev`, `sase` and `bob-cli`. Nothing else is a choice `dev` makes for its children |
| Shared memory | **Real, but narrow** | Of 13 managed projects, only `sase` and `bob-cli` have a Glossary or Decisions web |

![Bar chart of cross-project memory reads. Its own child 578, a grandchild 70, elsewhere in the tree 50, the shared dotfiles 31, its own parent 7.](area_project_tree__final-reads.png)

_88% of cross-project memory reads go down the tree and 1% go up. Athena only, 30 December to 1 January, placing each
project where [the next figure](#the-tree) puts it._

Copying memory down doesn't help those downward reads. [A map](#the-project-map) does: it tells a `dev` agent which
project to open.

### What happens to copies

**Copies nobody updates drift apart.** SASE generated the Glossary rules for both `sase` and `bob-cli` until 24 August,
then stopped. Six days later `sase` updated the settings beside its rules, and `bob-cli` never got the change. Its rules
still call its own terms "SASE terms".

**Copies with an owner stay fresh.** SASE still copies its own notes, such as `sase_beads.md`, into every managed repo.
I traced 113 of those updates: half arrived within 14 hours and 80% within a day. Today all 13 repos match exactly.

## Changes to your requirements

| # | You asked for | Change | Why |
| --- | --- | --- | --- |
| 1 | Every project has a parent | **Optional.** `sase project tree` lists projects without one | SASE is public. Someone with one repo shouldn't have to invent a `life` |
| 2 | `is_sase_managed` and `repo_type` | **`repo_type` replaces it** once every machine is upgraded | Two keys could contradict each other |
| 3 | Area, project, sub-project | **Two types.** A sub-project is a project whose parent is a project | Moving a repo then changes one line |
| 4 | Linked repos become child projects | **They become [children](#the-tree), but not SASE projects** | None of `sase`'s seven linked repos is managed. Managing them would give each its own sidecars |
| 5 | Share the Glossary and Decisions webs | **[Share a web's rules](#shared-memory), plus entries you mark** | `task-type` means different things in `sase` and `bob-cli` |
| 6 | Share settings across all projects | **Only settings on an approved list, never commands** | SASE asks you to trust commands one project at a time |
| 7 | _(not mentioned)_ | **Nothing passes from a private parent to a public child** | Copies are committed, so a leak is permanent |
| 8 | A core memory for the list | **[Replace the repo list](#the-project-map) already in `sase.md`** | No extra note to load on every turn |

**A test for what to share:** if any SASE user would want it, make it a SASE default. If it is your choice, put it in
`dev`. All 13 projects set `plans.auto_clone: true`, so that should be a default, not an inherited value.
The Glossary rules could go either way. Sharing them from `dev` is simpler than teaching SASE to generate them again.

## The design

### The tree

```mermaid
---
title: "What would your tree look like on day one?"
accTitle: "Proposed area and project tree"
accDescr: "life is the public top area. Under it is the public dev area. dev shares a worker weight of 4 and some memory with its children: sase, bob-cli, and a group made of the private fleet area and four small projects. sase has six plain child repos and bob-cli has two. Plain repos are listed by their parent and inherit nothing."
config:
  layout: dagre
  flowchart:
    rankSpacing: 46
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TD
  L["`**life**<br/>top area, public`"]
  D["`**dev**<br/>public area`"]
  S["`**sase**<br/>project`"]
  B["`**bob-cli**<br/>project`"]
  O["`**fleet** area and<br/>**4 small projects**`"]
  SC["`**6 plain repos**<br/>such as sase-core`"]
  BC["`**2 plain repos**<br/>such as bob-plugins`"]
  L --> D
  D ==> S
  D ==> B
  D ==> O
  S --> SC
  B --> BC
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class L,D focus
  class S,B,O outcome
  class SC,BC muted
```

_Thick arrows pass down `dev`'s weight of 4. Plain repos (gray) are listed by their parent and inherit nothing. Not
shown: `life`'s five private areas (`body`, `cash`, `gtd`, `job` and `love`). The small projects are `roost`,
`snipstop`, `actstat` and `sase-spotify`. They have no vault note, so their place under `dev` is my guess._

```yaml
# dev: sase/sase.yml
repo_type: area                   # or: project
parent: gh:bugyi-life/life
summary: Software projects and the tools behind them.
roles:
  worker: { weight: 4 }
share: [roles.worker.weight]      # children get this value
```

- **`parent` is a repo address, not a project name.** Readers can follow it, and it survives the move to `bugyi-life`.
  SASE's existing matcher already links `gh:bugyi-life/dev` to the project stored as `gh_bbugyi200__dev`, so this
  doesn't have to wait for `bob-cli-16j`.
- **Plain children** stay under `repos.linked` with `relation: child`. Everything else there is `related`, the default.
- **An area can't sit under a project,** and loops are refused.

### Copying

```mermaid
---
title: "When does a child read its parent?"
accTitle: "Copy at init, read locally everywhere else"
accDescr: "sase init is the only step that reads the parent. If dev is on this machine, it copies dev's shared items into bob-cli and commits them. If not, it leaves bob-cli's existing copies alone and says they were not checked. Agent launches, CI and GitHub readers then use bob-cli's own files."
config:
  layout: dagre
  flowchart:
    rankSpacing: 36
    nodeSpacing: 40
    wrappingWidth: 260
---
flowchart TD
  P["`**dev**<br/>items it marked as shared`"]
  I{{"`**sase init**<br/>Is dev here?`"}}
  C["`**Copy and commit**<br/>into bob-cli`"]
  K["`**Keep old copies**<br/>and say so`"]
  U["`**Launches, CI, GitHub**<br/>read only bob-cli's files`"]
  P -->|"read once"| I
  I ==>|"Yes"| C
  I -->|"No"| K
  C ==> U
  K --> U
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class P focus
  class I decision
  class C,K,U outcome
```

_Only `sase init` reads the parent. A missing parent never breaks a launch._

`sase init` writes one generated file per child, plus the memory copies:

```yaml
# bob-cli: sase/inherited.yml
# Generated by `sase init`. Do not edit.
# Change it here only:       set the value in sase/sase.yml.
# Change it for every child: edit bugyi-life/dev, then run `sase init --all`.
parent: gh:bugyi-life/dev
parent_commit: 3f2c9ab
lineage: [life, dev, bob-cli]
settings:
  roles: { worker: { weight: 4 } }
from:                             # the real file adds a checksum for each memory item
  roles.worker.weight: dev
  memory/decisions.md: dev
```

- **Each repo reads only its direct parent.** That parent's committed files already hold what it inherited, so items
  reach grandchildren without anyone re-sharing them.
- **`parent_commit` changes only when a shared item does,** so ordinary commits in `dev` cause no churn.

### Overrides and order

- **To override a setting, set it in `sase.yml`.** This works the same for every shareable setting. Your override stays
  yours; your children get it only if you `share` it too.
- **To refuse an item,** list it under `skip:`, for example `skip: [decisions:some-entry]`.
- **Order, weakest first:** built-in, plugins, user, machine, **inherited**, `sase.yml`. `roles` keeps its exception:
  your user and machine settings beat both project layers.

### Shared memory

- A note or web entry opts in with `share: true` in its own frontmatter, where anyone editing it will see it.
- On a web's main file, `share: true` shares the **rules text** only. The child gets it in a marked block and can write
  its own rules below.
- A web appears in a child only once it has an entry there, so small projects don't collect empty webs.
- Copies go in the normal `sase/memory/` folder, so agents, links and GitHub need no new lookup path.
- **The child wins a clash** of file name, term or alias, and `sase init` reports what it skipped.

### How inherited items show their source

**"Why is this here?"**

| Where you are | What you see |
| --- | --- |
| The copied file | `inherited_from: dev`, and a comment saying where to edit it |
| `AGENTS.md` | `### House Rules · from dev` |
| `sase memory read` | _Requested · from dev_ |
| `sase role list` | `4 (from dev)`, where it says `4 (project)` today |
| Editing a copy | Refused, naming the repo to open instead |

`sase project show` gains one section that answers it for the whole project:

```text
$ sase project show bob-cli
…
Inherited                             up to date with dev@3f2c9ab
  roles.worker.weight    4            from dev
  decisions.md           rules        from dev
  glossary:task-type     not copied   bob-cli defines its own
```

### The project map

**For agents,** it replaces the repo list in `sase.md`:

```text
You are in dev, an area. life › dev
Children (give work to the child it belongs to):
- +sase: agent framework. Memory: `sase memory read -p sase AGENTS.md`
- +bob-cli: command line for an Obsidian vault. Memory: …
Related:
- chezmoi: dotfiles and global SASE config. Open with /sase_repo.
```

Today's list leaves out repos that are cloned automatically. That hides `sase-core`, the repo `sase` agents read most,
so the map must include them.

**For people,** it is a marked block in the README. It would look like this in `dev`:

> **[life](https://github.com/bugyi-life/life)** › **dev**
>
> | Project | What it is |
> | --- | --- |
> | **[sase](https://github.com/sase-org/sase)** | Runs and tracks teams of coding agents |
> | **[bob-cli](https://github.com/bobs-org/bob-cli)** | Command line for an Obsidian vault |
> | **[roost](https://github.com/bbugyi200/roost)** | Keeps a MacBook awake with its lid closed |
>
> **Related:** [dotfiles](https://github.com/bbugyi200/dotfiles)

- Each child's own `summary` fills its row. `sase init` writes only between its markers, and only where you added them.
- Project READMEs list children and related repos but skip the `life › dev` line, which means little to outsiders.
- In a public repo, every committed file (README, `AGENTS.md`, `children.yml`) leaves out private repos unless the
  private repo sets `list_publicly: true`.
- `chezmoi` is linked in your user config, so agents see it at launch. It reaches a README only if that repo links it
  too.

## Where the researchers disagreed

| Question | I chose | Why |
| --- | --- | --- |
| Where do copied settings live? | `inherited.yml` (`cld`, `gem`), not a JSON lock (`cdx`) or a block in `sase.yml` (`grk`) | Readable, and SASE never rewrites a file you edit |
| How is the parent named? | Repo address, not project name (`grk`) | I checked that the address already resolves |
| What refreshes copies? | Plain `sase init`, not a separate update flag (`cdx`) | It is what you asked for, and today's copies show it works |
| How far do items travel? | All the way down, not re-shared at each level (`cdx`) | Less to maintain. `skip` covers exceptions |
| Which settings qualify? | Role weights only. `gem` listed over ten, including sidecar settings | The sidecar ones are SASE defaults, and inheriting visibility is risky |
| Does dropping the old key need a flag? | Yes, a `sunset` flag. `grk` said no flag | SASE's flag rules require one for old behavior kept during a migration |

## What could go wrong

| Risk | What to do |
| --- | --- |
| **Your machine's role settings stop [winning](#overrides-and-order).** They are reapplied only if the project's own file has `roles`. I reproduced it: a user-level weight of 1 lost to an inherited 4 | Reapply them after the inherited layer, in both Python and Rust |
| **An older SASE on another machine** ignores `repo_type` and treats the repo as unmanaged | Keep both keys, and the hand-written weights, until every machine is upgraded |
| **The scheduler misses a new weight,** because it watches only `sase.yml` and your user config | Watch `inherited.yml` too |
| **`sase init --all` runs alphabetically,** so `bob-cli` updates before `dev` | Run parents before children |
| **A commit in `dev` turns every child's checks red** | Being behind is a warning. Checks fail only if a copy was edited by hand |
| **A child vanishes from the map** because this machine doesn't have it | Save known children in a generated `sase/children.yml`. Remove one only when it names another parent |
| **Registering `life` sends stray tasks to a public repo.** `sase-bob` still has no rule to skip the vault's top note | Name `life` as a parent, but don't register it until that is fixed. Its README stays handwritten |

## What I checked

**The question I answered:** How should SASE support area and project repos that have parents, share memory and
settings, and show who belongs to whom? Is it a good idea, and what should change?

- **Code:** `sase` at `2d92de7087`, plus `sase-core`, `sase-bob` and `bob-cli`, and the committed config and memory of
  all 13 managed projects.
- **Ran:** SASE's real merge function for the role problem, and its project matcher for the address.
- **Counted:** 737 cross-project reads (one fits no group in [the chart](#how-strong-each-benefit-is)). For freshness,
  145 updates were due across 12 repos. The 113 I timed arrived; the other 32 were replaced by a newer version first.
- **From the other reports, not rechecked:** `cld` found that today's `sase memory init` accepts an `inherited_from`
  field. `cdx` and `cld` cite Cargo, Maven and ESLint as tools that made similar choices.
- **Not done:** nothing was built, and I looked only at athena.

### Sources

`decisions:corpus-before-mechanism`, `decisions:readable-agents-md`, `decisions:project-labels-never-keys`,
`decisions:rust-core-required`; memory notes `sase_flags.md` and `cli_rules.md`;
`research:202612/sase_project_family_tree.md` (in `bob-cli`); `src/sase/config/loading.py`,
`src/sase/core/runner_slots/_queue_weight.py`, `src/sase/main/init_project_scope.py`,
`src/sase/main/init_memory/config.py`, `src/sase/sdd/repo_visibility.py`; `crates/sase_core/src/config/merge.rs` in
`sase-core`; `src/bob_sase/scan.py` in `sase-bob`. The four drafts sit beside this file. `cdx` has the most detail on
safe writes and edge cases.

## Questions for you

Each has a default, so none blocks the plan.

1. **Should `sase-bob` become the parent of `sase` and `bob-cli`?** _Default: not in this work._ It has its own task,
   and `sase-bob` isn't a managed project yet. Later it means setting up `sase-bob` and changing one `parent` line in
   each child. Shared memory should pay off more then, because those two share Bob terms that `dev` has no reason to
   hold.
2. **Should every project under `dev` get weight 4?** _Default: yes, as you asked._ `fleet` and the four small projects
   use 2 today. On an otherwise idle athena, that cuts each from 12 workers at once to 6.
3. **Which private repos may public repos name?** _Default: `fleet` and the areas._ `life`'s README already names them.
4. **Where do the four small projects belong?** _Default: under `dev`._ `roost` can't inherit from `fleet`, because
   `fleet` is private and `roost` is public.

## Recommended solution

**Build one epic in three steps.** You can stop after any of them.

1. **[The tree](#the-tree) and [the map](#the-project-map)**
   - Add `repo_type`, `parent` and `summary`, and `relation` for linked repos.
   - Add `sase project tree`, and put the map in `sase.md` and the READMEs you choose.
   - Set up `dev`, the other areas and `dev`'s projects. This unblocks the task about area agents handing work to child
     projects.
2. **Shared settings** ([copying](#copying), [overrides](#overrides-and-order))
   - Add `share`, `skip`, `inherited.yml`, parent-first `sase init --all` and the "Inherited" section.
   - Share `dev`'s weight of 4. Once every machine is upgraded, delete that line from `sase` and `bob-cli`.
3. **[Shared memory](#shared-memory)**
   - Add `share: true` for notes, web rules and single entries.
   - Start with three things in `dev`: the Decisions rules, the Glossary rules and the four basic CLI rules that
     `sase` and `bob-cli` both repeat.

Rules for the tree, sharing and precedence belong in `sase-core`. Python handles git, files and display.

**It is done when:**

- changing the weight in `dev` and running `sase init --all` once updates every child that doesn't override it
- a child with its own weight keeps it, and your machine settings still beat both
- every inherited item names its source in the file, in `AGENTS.md` and in `sase project show`
- a child's checks pass without its parent, and fail if a copy was edited by hand
- a test with a private parent and a public child copies nothing
- running `sase init` on a machine with fewer projects removes no child from any map
