# Area and project repos: one tree, copied inheritance, and a project map

2027-01-01 · bead `sase-2b7` · researcher `cld` · follows `research:202612/sase_project_family_tree.md` (in `bob-cli`)
and `research:202612/leaf_projects_and_aliases.md`

> **Question:** How should SASE support area and project repos with parents, shared memory and settings, and a generated
> parent/child list? Is it a good idea, and what should change?

## Short answer

**Build it, in this order: the tree and its map, then shared settings, then shared memory.**

- **Copy with `sase init`, for both memory and settings.** You were right about memory, and settings should work the
  same way. Nothing looks up the tree when an agent launches.
- **Keep copied settings in their own file,** `sase/inherited.yml`. Your `sase.yml` then holds only what you wrote, and
  anything in it wins.
- **Share by choice, item by item.** A parent marks what it shares. Nothing else leaves the repo.
- **Call the list a "project map".** "Roster" already means a memory web's index.
- **The map is worth the most.** Agents mostly read *down* the tree, from `dev` into its projects. Almost none read up.

## Is it a good idea?

Yes, but the three benefits are not equally strong today.

| Benefit you listed | Agree? | What I found |
| --- | --- | --- |
| Parent/child list | **Yes, strongest** | You already keep these by hand in the `life`, `dev` and `fleet` READMEs |
| Shared settings | **Yes, but small** | One setting qualifies today: `roles.worker.weight: 4`, repeated in `sase`, `bob-cli` and `dev` |
| Shared memory | **Yes, narrowly** | Share the *rules* of a web and chosen entries, never whole webs |

**Who reads whose memory.** Cross-project reads have been logged by reader since 30 December, so this covers three days
on athena. It counts each note read.

| Reader → owner | Notes read |
| --- | ---: |
| `dev` → `sase` (parent reads child) | 592 |
| `dev` → `bob-cli` (parent reads child) | 375 |
| `sase` → `bob-cli` (siblings) | 81 |
| `sase` → `dev` (child reads parent) | 6 |
| `bob-cli` → `dev` or `sase` | 0 |

Copying memory down the tree helps with none of the top three rows. A map that tells a `dev` agent which project to open,
and how to read its memory, helps with the first two.

**How much memory is really shared.** I compared `sase` and `bob-cli`:

- **Decisions:** no entries in common. The rules text says the same things in different words.
- **Glossary:** two entries in common out of 76 and 107. One of them, `task-type`, **means something different** in each
  project. Sharing a whole glossary would give `bob-cli` agents the wrong definition.
- **CLI rules:** a common core, plus long sections that only make sense in one project.

This matters because `decisions:corpus-before-mechanism` says not to build memory machinery before there is content that
needs it. The rules text meets that test. Whole-web sharing does not.

## Changes to your requirements

| # | You asked for | I'd change it to | Why |
| --- | --- | --- | --- |
| 1 | Every project always has a parent | **A parent is optional.** `sase project tree` lists projects without one | SASE is public. Someone with one repo shouldn't have to invent a `life` |
| 2 | `is_sase_managed` gains `repo_type` beside it | **`repo_type` replaces it.** The old key reads as `project` until it is retired | Two keys could contradict each other |
| 3 | area / project / sub-project (the title) | **Two types.** A sub-project is a project whose parent is a project | It can be worked out, so it can't be wrong |
| 4 | `sase-telegram` and others become child projects | **They become children, but not SASE projects** | None of `sase`'s seven linked repos is managed. Managing them would give each its own sidecar repos |
| 5 | Share the Glossary and Decisions webs | **Share the web's rules, plus entries you mark** | See `task-type` above |
| 6 | Share settings across all projects | **Only settings on an approved list, never commands** | SASE makes you trust commands one project at a time |
| 7 | *(not mentioned)* | **Nothing passes from a private parent to a public child** | Copies are committed, so a leak would be permanent |
| 8 | A core memory for the list | **Replace the repo list already in `sase.md`** | No new note, and little extra text on every turn |

## The main decision: copy or look up?

| | Look up at launch | Use home config | Copy into `sase.yml` | **Copy into separate files** |
| --- | --- | --- | --- | --- |
| Works if the parent isn't on this machine | No | Yes | Yes | **Yes** |
| Works in CI and for outside readers | No | No | Yes | **Yes** |
| Changes show up in a diff | No | Elsewhere | Yes | **Yes** |
| A child can override it | Yes | No, for `roles` | Yes | **Yes** |
| You can tell inherited from your own | Needs a tool | Needs a tool | No | **Yes** |
| Can fall behind the parent | No | No | Yes | **Yes, but it says so** |

Home config looks like the cheap way to share the weight, since one line in your user `sase.yml` would do it. But `roles`
is the one setting where user config beats the project, so no child could override it.

The cost of copying is staleness, which the design has to handle openly.

**Others have landed in similar places.** ESLint's new config format stopped merging files up the directory tree. Cargo
makes each package opt in to each shared key. Cruft copies a template into a repo, records the source commit, and has a
command to check for drift. Maven keeps "inherits from" and "contains" as separate declarations, and Backstage separates
"part of" from "depends on". Renovate fetches shared config at run time, which suits a hosted service better than repos
that must work offline.

## How it would work

### In the repos

```yaml
# bob-cli: sase/sase.yml
repo_type: project              # or: area
parent: gh:bugyi-life/dev
```

```yaml
# dev: sase/sase.yml
repo_type: area
parent: gh:bugyi-life/life
roles:
  worker: { weight: 4 }
share: [roles.worker.weight]    # children get this value
```

Use the repo address for `parent`, not a project name or SASE's internal key. The name `dev` means nothing to an outside
reader, and the key is already out of date: on athena, `dev` is still `gh_bbugyi200__dev` although the repo moved to
`bugyi-life`. SASE should match the address against each project's git remote. That also means this work **doesn't have to
wait for the project ID fix** (`bob-cli-16j`), which the December report put first.

### What `sase init` writes

```yaml
# bob-cli: sase/inherited.yml
# Generated by `sase init` from bugyi-life/dev. Do not edit.
# Change it here only:       set the value in sase/sase.yml.
# Change it for every child: edit bugyi-life/dev, then run `sase init --all`.
parent: gh:bugyi-life/dev
parent_commit: 3f2c9ab
lineage: [life, dev, bob-cli]
settings:
  roles: { worker: { weight: 4 } }
from:
  roles.worker.weight: dev
  memory/decisions.md: dev
  memory/glossary/area-repo.md: life
```

The real file also stores a checksum for each memory item. `parent_commit` changes only when inherited content does, so
unrelated parent commits cause no churn.

**Each repo reads only its direct parent.** The parent's committed files already include what it inherited, so `bob-cli`
gets `life`'s items through `dev` and never needs access to `life`.

**Precedence:** built-in → plugins → user → machine → **inherited** → `sase.yml`. `roles` keeps its exception, where
user and machine settings win over both. In v1, share single values and maps only. Lists join together when config merges,
so a child couldn't remove an inherited item.

### Shared memory

- A note or web entry opts in with `share: true`.
- On a web's main file, `share: true` shares its **rules text**, not its entries. The child gets that text in a marked
  block and can write its own rules below it.
- Copies go in the normal `sase/memory/` folder with an `inherited_from: dev` line. Agents, links and GitHub then need no
  new lookup path.
- **The child wins a clash** of file name, term or alias. `sase init` reports what it skipped.
- If a shared entry links to one that isn't shared, `sase init` in the parent warns you.

### "Why is this here?"

This is your second requirement, and it should have an answer wherever someone might ask.

| Where | What you see |
| --- | --- |
| The copied file | `inherited_from: dev`, and a comment saying where to edit it |
| `AGENTS.md` | `### House Rules · from dev` |
| `sase memory read` | *Requested · from dev*, where it says *Requested · project* today |
| `sase role list` | `4 (from dev)`, where it says `4 (project)` today |
| `sase config layers` | An `inherited` layer with its path |
| Editing an inherited note | Refused, with the parent repo to open instead |

One command shows the whole picture:

```text
$ sase project inherited
bob-cli  ‹ dev ‹ life                               up to date with dev@3f2c9ab

SETTINGS
  roles.worker.weight      4         from dev
MEMORY
  decisions.md             rules     from dev
  glossary:area-repo       entry     from life
  glossary:task-type       skipped   bob-cli defines its own
```

### The project map

**For agents,** it replaces the repo list in `sase.md`. In `dev` it would read:

```text
You are in dev, an area. life › dev
Children (give work to the child it belongs to):
- +sase: agent framework. Memory: `sase memory read -p sase AGENTS.md`
- +bob-cli: Obsidian vault CLI. …
Related:
- chezmoi: dotfiles and global SASE config. Open with /sase_repo.
```

`sase`'s current list costs about 230 tokens of a 3,500-token `AGENTS.md`, so size isn't a concern there.

**For people,** it is a marked block in the README:

> **[life](https://github.com/bugyi-life/life)** › **dev**
>
> | Child | What it is |
> | --- | --- |
> | **[sase](https://github.com/sase-org/sase)** `+sase` | Runs and tracks teams of coding agents |
> | **[bob-cli](https://github.com/bobs-org/bob-cli)** `+bob-cli` | Command line for an Obsidian vault |
>
> **Related:** [dotfiles](https://github.com/bbugyi200/dotfiles)

`sase init` writes only between its own markers and never adds the block without asking. Your hand-written "How it relates
to `dev`" and "Choosing a project" text stays yours.

**Where the links come from.** A managed child names its parent, and the parent's `sase init` finds it. A plain repo such
as `sase-telegram` may have no `sase.yml` at all, so its parent lists it under `repos.linked` with `relation: child`.
Everything else linked there is `related`, which is the default.

**Private repos.** A public repo's map leaves out private relatives unless the private repo sets `list_publicly: true`.
`life` and `dev` already name private repos on purpose, so you need that switch.

## What could go wrong

The first three are traps in today's code.

| Risk | What to do |
| --- | --- |
| **Your machine's `roles` settings stop winning.** They are reapplied only when the project's own file has `roles`, so an inherited weight would beat them | Reapply them after the inherited layer too |
| **A new weight isn't noticed.** The roles cache refreshes when `sase.yml` or your user config changes, and wouldn't know about a new file | Watch `inherited.yml` as well |
| **One `sase init --all` isn't enough.** It runs alphabetically, so `bob-cli` updates before `dev` | Run parents before children |
| **A parent's commit breaks every child's CI** | In CI, check only that copies match their checksums. Being behind the parent is a warning, never a failure |
| **A child vanishes from the map** because you ran `sase init` on a machine without it | Never drop a child that can't be seen. Drop it only when it names another parent |
| **Someone edits a copy by hand** | Stop and say so. Deleting the `inherited_from` line makes it the child's own |
| **A private parent leaks into a public child** | Refuse if visibility is private or unknown. SASE already has this check for sidecar repos |
| **Heavier workers everywhere.** On an otherwise idle athena, weight 4 allows 6 workers at once, while the built-in 2 allows 12 | Fine for Rust and Python builds. Consider `weight: 2` in `fleet` |

## Questions only you can answer

1. **Should `sase-bob` really be the parent of `sase` and `bob-cli`?** I'd hold off. The shared words are real:
   `sase-block` and `agent-log` are among the `bob-cli` terms other projects read most. But they live in `bob-cli`, and
   `sase-bob` has no memory yet. The public framework's README would also read `life › dev › sase-bob › sase`, as if it
   belonged to its own plugin. Letting a project borrow named entries from a non-parent would reuse the same copying and
   keep the tree honest. The design works either way.
2. **Does `actstat` belong under `sase` or `dev`?** Your vault says `sase`, but your routing config sends its tasks to
   its own project.
3. **Which private repos may public READMEs name?** I'd allow `fleet` and the areas, since they are already named.

## What I checked

- **Code:** `sase` at `2d92de7087`, plus `sase-core`, `sase-bob`, `bob-cli`, `dev`, `fleet`, `life`, `chezmoi` and
  `sase`'s other linked repos.
- **Tried in a throwaway project:** today's `sase memory init` accepts an `inherited_from` field and keeps a marked block
  in a web's main file. The block's markers do leak into `AGENTS.md`, so they need stripping.
- **Tried with the real merge function:** a layer below `sase.yml` passes on 4, and a child's own value replaces it. Lists
  join.
- **Not done:** I built nothing. Read counts are athena only and cover three days. December's wider count, in the
  cross-project memory report, was 909 cross-project reads, without this breakdown by direction.

**Sources:** `decisions:corpus-before-mechanism`, `decisions:readable-agents-md`, `decisions:rosters-load-on-demand`,
`decisions:rust-core-required`; `research:202612/cross_project_memory_reads/cross_project_memory_reads.md`;
`src/sase/config/loading.py`, `src/sase/core/runner_slots/_queue_weight.py`, `src/sase/main/init_project_scope.py`,
`src/sase/sdd/repo_visibility.py`; [Maven](https://maven.apache.org/guides/introduction/introduction-to-the-pom.html),
[Cargo](https://doc.rust-lang.org/cargo/reference/workspaces.html),
[ESLint](https://eslint.org/docs/latest/use/configure/migration-guide), [Cruft](https://cruft.github.io/cruft/),
[Backstage](https://backstage.io/docs/features/software-catalog/well-known-relations),
[Renovate](https://docs.renovatebot.com/config-presets/)

## Recommended solution

Build one epic in three parts. Each is useful alone, so you can stop after any of them.

**1. The tree and the map**
- Add `repo_type: area | project` and an optional `parent`. Migrate `is_sase_managed: true` to `repo_type: project`.
- Add `relation: child | related` to linked repos.
- Add `sase project tree`. Put the project map in `sase.md` and, if you accept it, the README.
- Roll out to `life`, the areas, `dev` and its projects. This unblocks the task about area agents handing work to child
  projects.

**2. Shared settings**
- Add `share:`, `sase/inherited.yml`, the inherited layer and `sase project inherited`.
- Allow only `roles` at first. `plans.auto_clone` is the same in all four projects I compared, but something every
  project sets should be a SASE default, not an inherited value.
- Share `dev`'s weight of 4, then delete the line from `sase` and `bob-cli`.

**3. Shared memory**
- Add `share: true` for notes, web rules and single entries.
- Start with three things in `dev`: the Decisions rules, the Glossary rules and the common CLI rules. Trim the copies in
  `sase` and `bob-cli` to what is theirs.

Tree, sharing and checksum rules belong in `sase-core`. Python handles git, files and display.

**It is done when:**
- changing the weight in `dev` and running `sase init --all` once updates every child that doesn't override it
- a child with its own weight keeps it, and your machine settings still beat both
- every inherited item names its source in the file, in `AGENTS.md` and in `sase project inherited`
- a child's CI passes with no access to its parent, and fails if a copy was edited by hand
- a test with a private parent and a public child copies nothing
- running `sase init` on the Mac removes no child from any map
