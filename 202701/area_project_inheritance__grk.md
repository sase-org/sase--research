# How should area and project repos share a parent?

2027-01-01 · researcher grk · bead `sase-2b7` · follows `research:202612/sase_project_family_tree.md` and `research:202612/area_project_note_aliases/area_project_note_aliases.md`

> **Question:** Should SASE turn today's managed repos into area and project repos with a parent, copy shared memories and settings in `sase init` instead of searching the tree at launch, and show that family to people and to agents?

## Short answer

Yes. Build the family. The way Bryan already works is the right shape, and the code does not have it yet.

Copy at `sase init`. Do not walk parents when an agent launches. Share a short allowlist — worker weight first, then memory a parent explicitly offers — and let a child override by writing its own value. Show lineage on the copied file, in `sase role list`, and in one generated family page. Put the human-facing tree in the README and in `sase project family`. Keep the agent-facing summary to two lines inside the core note SASE already generates.

Three changes to the brief are warranted, and they are marked **Adjustment** below. Do not add a third repo type for sub-projects. Do not turn linked repos into the family. Do not require a parent for every SASE user, and do not register public `life` until task routing skips the vault root.

```mermaid
---
title: "When does a child learn its parent's memory?"
accTitle: "Copy at init, read locally at launch"
accDescr: "sase init reads the parent's offered memories and allowlisted settings and writes copies into the child repo with a lineage note. Later, agent launch reads only the child repo. A missing parent is a doctor warning. Launch still uses the copies already there."
config:
  layout: dagre
  flowchart:
    rankSpacing: 36
    nodeSpacing: 28
    wrappingWidth: 220
---
flowchart LR
  P["`**Parent repo**<br/>dev offers weight 4<br/>and named memories`"]
  I["`**sase init**<br/>copies the offer<br/>records who authored it`"]
  C["`**Child repo**<br/>sase holds the copies<br/>and any overrides`"]
  L["`**Agent launch**<br/>reads the child only`"]
  P --> I --> C --> L
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class P,C focus
  class I,L outcome
```

_Draft for the lead. Init is the only moment that reads a parent. Launch never does._

## What is already true

The vault and the repos have already split the idea into three layers. `dev`'s README says so, and it is accurate.

| Layer | What it is | Example today |
| --- | --- | --- |
| Bob note | Area or project note, with a `parent:` wikilink | `sase` is a project under `dev`; `dev` is an area under `life`; `fleet` is an area under `dev` |
| SASE project | A registered project, named by `PROJECT_NAME` | `+dev`, `+sase`, `+bob-cli`, `+sase-bob` |
| Git repo | Where that project's files live | `bugyi-life/dev`, `sase-org/sase`, `bobs-org/bob-cli` |

Bob already generates the child list. `bob projects sync` fills a parent's `## Projects` catalog from each child's `parent:` link. The parent does not store a second copy of that list. Areas nest (`fleet` under `dev`). Projects nest under areas (`sase`, `bob`, and `sase_bob` under `dev`). The vault root `life.md` is untyped and parentless (`decisions:vault-root-file-is-configured` on bob-cli). There is no sub-project type.

SASE has none of this. `repo_type` does not exist. `is_sase_managed` is only the switch that lets SASE write memory, `AGENTS.md`, and sidecars, and only the repo's own `sase/sase.yml` may set it. A registered project can omit it: `sase-bob`'s `sase/sase.yml` is a tools catalog and does not set the switch.

Sharing is a hand copy. Packaged `roles.worker.weight` is `2`. These three project files each set `4`:

- `bugyi-life/dev` (`sase/sase.yml`, `roles.worker.weight: 4`)
- `sase-org/sase` (the same key)
- `bobs-org/bob-cli` (the same key)

`dev` has no Glossary web and no Decisions web. Those live on `sase`: 76 glossary strands, with the roster inlined into every agent, and 43 decisions, with the roster loaded on demand. `dev`'s own memory is one reference note, `public_research_links.md`, plus the generated notes every managed repo gets.

Identity is already split on `dev`. The SASE directory key is still `gh_bbugyi200__dev`. The git remote is already `git@github.com:bugyi-life/dev.git`. `bob-cli-16j` is still open: agent pages, and some other stores, keep the old key after a rename. A parent pointer that stores that key will break on the move that is underway.

Config merge has five layers, and the project file wins for ordinary keys. `roles` is the exception: user and machine settings beat the project file, and an explicit `%queue` weight beats those. A child override of weight has to live inside that existing order.

Memory notes already use `parent:` for a different tree. `sase/memory/sase_sizes.md` has `parent: sase/memory/sase_beads.md`. Lineage for a copied note cannot reuse that key.

`sase init` already refreshes managed memory and can check drift without writing (`sase init --check`). It does not copy from another project. Agent instructions are rendered per invocation from the files in the project (`decisions:instructions-per-invocation`, `decisions:readable-agents-md`). The generated core note `sase/memory/sase.md` already lists linked repos for agents. The project README is hand-written; `dev`'s is a good one and should survive generation.

sase-bob routes a Bob task by walking the note's `parent_chain` and taking the first note that names an enabled SASE project. It does not know about a SASE parent. `life` is not a registered project. The alias report still stands: registering public `bugyi-life/life` before routing skips the vault root would send unclaimed `mind` and `gtd` tasks into that public repo.

## Is this a good idea?

Yes. It names a structure Bryan already maintains in three places that can drift apart: the vault parent, the area repo, and the copy of `weight: 4`.

The best version is smaller than the benefit list. The win is a single parent pointer, a reviewed copy of a few shared values, and a family view that a person can read. The loss, if the copy is the whole tree of memories, is a second Glossary in every repo and a silent fork of every decision.

The December 28 report said to pass nothing at first, then plain settings, and never memory, and to skip a family table in agent memory. That was right for a speculative tree. It is only half right now. The corpus is real: the same weight is already copied by hand, and the Glossary and Decisions webs are real files a parent can offer (`decisions:corpus-before-mechanism`). The reasons behind "never memory" still hold, and the design below keeps them. Launch does not search. Commands, hooks, tools, plugins, and repo lists do not inherit. Agents do not pay for a new core note.

I would not take a different overall approach. Live inheritance at launch is the alternative, and it is the worse one here. A missing parent must not fail a launch. A public child must not read a private parent at runtime. A committed instruction bundle has to be explainable from the repo that contains it. Weight is also a capacity setting: having `dev` change it and have every child pick that up with no diff is how a machine quietly stops starting workers. A copy that shows up in the child's diff is the review.

## Adjustments to the requirements

Each item is a change from the brief. The rest of the brief stands.

**Adjustment 1 — Two types, not three.** Use `repo_type: area` or `repo_type: project`. Drop `sub-project`. A project whose parent is a project is still a project. An area whose parent is an area is still an area (`fleet` under `dev` is that case in the vault). Depth is the parent pointer.

**Adjustment 2 — Keep `is_sase_managed`.** It stays the authorization switch, consulted only from that repo's own `sase/sase.yml`. `repo_type` says what kind of family member this repo is. A family member sets both. A managed repo with no `repo_type` stays valid, so someone who uses SASE for one repository does not have to invent a parent. `sase doctor` warns when `repo_type` is set and `is_sase_managed` is not, because there is nothing for init to maintain.

**Adjustment 3 — A parent is required only inside a family.** A repo with `repo_type` names a parent, except the single top of a tree, which may omit it. A managed repo with no `repo_type` has no parent and behaves as it does today. An unresolved parent (`parent: life` while `life` is not registered) is a doctor warning. Launch still works and uses whatever copies are already in the repo.

**Adjustment 4 — Do not register `life` in this work.** Top-level areas may name `parent: life` once that project exists. Until sase-bob skips the vault root in `route_request`, registering public `bugyi-life/life` makes it a catch-all for notes that have no project. That fix belongs to the alias follow-up, not here.

**Adjustment 5 — Copy an offer, not the tree.** The parent lists what it shares. Init copies that offer. It does not copy every memory, and it does not copy `tools`, `commit_hooks`, `file_hooks`, `plugins`, `repos`, `dispatch`, or macros. The first settings key is `roles.worker.weight`. Further settings keys join the allowlist one at a time.

**Adjustment 6 — A child's override is its own value.** Omitting the key accepts the copy. Setting `roles.worker.weight` in the child's own `roles` block replaces it for that project. User config, machine overlays, and `%queue` still beat the project afterward, because that is how `roles` already works. A child override is not automatically what that child's children receive. Children receive a value only when an ancestor lists the key in its offer. The nearest ancestor that offers the key wins, and the value copied is that ancestor's project-local value (its own `roles` entry if it set one, otherwise the value it inherited). Machine-only overlays are not baked into the copy.

**Adjustment 7 — Re-export is nearest-wins, and the author is named.** Init may walk ancestors. Launch must not. Each copied item records who authored it (the repo whose own file sets it) and who offered it (the nearest ancestor that lists it). An intermediate project that did not edit the copy does not become the author. An intermediate project that changed the value and offers the key does.

**Adjustment 8 — Do not call it a roster, and do not make it core memory.** "Roster" is already the memory-web catalog. Call this the **family**. The full tree is `sase project family` and a marked block in the README. Agents get two lines added to the existing generated `sase/memory/sase.md` (parent, direct children). A new reference note, `sase/memory/family.md`, holds the lineage story. It is not inlined.

**Adjustment 9 — Linked repos stay linked repos.** A child project is a SASE project whose `parent` points here. A related repo is a `repos.linked` entry that is not that. One repo may be both when the parent needs a checkout path, `auto_clone`, or a pin: the link stays, and the family view shows it once, as a child. Do not convert `sase-telegram`, `sase-core`, `chezmoi`, or `sase-bob` in this task. `sase-core` is a pinned library. `chezmoi` is home configuration shared across the tree. `sase_bob` is a sibling project under `dev` in the vault; making it the parent of `sase` and `bob` is the other task.

**Adjustment 10 — A public page names public relatives only.** A public README and a public `family.md` omit private children, private parents, and private siblings. A private repo may name its public parent. If visibility cannot be determined, omit the name and warn. Do not guess.

**Adjustment 11 — Glossary strands are opt-in, and a large copied glossary does not inline its roster.** Share the web's rules (the descriptor) freely. Share a strand only when the parent lists that file. `sase` has 76 glossary strands and `roster: inline`. Copying all of them into every child would put that whole term list into every child's agent instructions. When a copied glossary would contain more than a small set of strands, init sets `roster_loading: on_demand` on the copy. Decisions are already on demand, so sharing their descriptor is cheap; strands are still listed one by one so a public child does not receive a private decision by accident.

**Adjustment 12 — Point at the project name.** `parent: dev` is a `PROJECT_NAME`, resolved the same way as `+dev` (`decisions:project-labels-never-keys`). Do not store `gh_bbugyi200__dev`. That key is already wrong for `dev`'s remote, and `bob-cli-16j` is the repair for stores that captured it. This feature does not wait on that repair.

## Recommended solution

### The fields

On a family repo, in that repo's own `sase/sase.yml`:

```yaml
is_sase_managed: true
repo_type: area          # or project
parent: life             # PROJECT_NAME; omit only at the top of a tree
family:
  share:
    settings:
      - roles.worker.weight
    memory:
      - glossary.md
      - decisions.md
      - decisions/some-decision.md
  skip: []               # child-only: drop an offered path or key
```

`family.share` is the offer. `family.skip` is how a child refuses part of it. A child cannot copy a path the ancestors did not offer. That is what stops a public child from pulling an unlisted note out of a parent.

Init writes and owns this second block. People do not edit it by hand; the next init rewrites it. A local override lives in the normal key, which init does not touch:

```yaml
inherited:
  via: sase init
  settings:
    roles.worker.weight:
      value: 4
      authored_by: dev
      offered_by: dev
      source_sha: abc123
      source_path: sase/sase.yml
roles:
  worker:
    weight: 6            # optional override; wins over inherited for this repo
```

Only this repo's own file is consulted for `inherited`, the same rule as `is_sase_managed`. User config cannot inject a parent.

For `roles`, the effective order becomes:

1. Built-in (`worker` weight `2`)
2. `inherited.settings`, when this repo does not set the key
3. This repo's `roles` block, when it sets the key
4. User config, then the machine overlay
5. An explicit `%queue` weight

Ordinary settings keys, if any are added later, follow the normal layer order with the inherited value filling a hole in the project file. They do not get the roles exception.

### What init does

`sase init` grows a family step, addressable as `sase init family`, with the same `--check` and `--diff` behavior as memory init.

1. Resolve `parent` by project name. A missing project warns. A cycle refuses the write.
2. Walk ancestors. For each offered settings key and each offered memory path, the nearest offer wins.
3. Read the winning ancestor's project-local file, not its machine-merged config.
4. Write `inherited` and the memory copies. Record `authored_by` as the ancestor whose own file contains the value, and `offered_by` as the ancestor that listed it.
5. If a copied memory file was edited after the last copy (its body no longer matches the recorded source hash), leave the file and report it. Do not clobber.
6. Refuse to copy a generated note (`sase.md`, `sase_beads.md`, `sase_artifacts.md`, `sase_sizes.md`, `task_types.md`, the memory `README.md`).
7. Run the existing memory validator so a copied strand cannot duplicate a keyword already in the child.
8. Refresh the README marker block, `sase/memory/family.md`, and the two lines in `sase.md`.

`--check` reports a stale copy, a diverged copy, an unresolved parent, a cycle, a `repo_type` without `is_sase_managed`, a share path that is not allowlisted, and a public file that would name a private relative. It writes nothing.

### Lineage a person can see

Requirement 2 is the sentence on the thing that was copied, not a log line.

On a copied memory file, frontmatter uses `copied_from`, never `parent:`:

```yaml
---
type: reference
copied_from: dev
copied_path: sase/memory/decisions.md
copied_sha: abc123
offered_by: dev
---
```

Under the title, one sentence: "Copied from **dev** by `sase init` (source `sase/memory/decisions.md` at `abc123`). Edit this file to keep your own version. Init will not overwrite that edit."

`sase role list` already names the file that set each role field. Extend that line: `weight 4, inherited from dev, copied by sase init at abc123`, or `weight 6, overrides dev's 4`.

`sase/memory/family.md` is a reference note. Its one-line description tells agents to read it before changing a parent, an inherited setting, or a copied memory. The body is prose, for example: "This project is a child of **dev**. Worker weight is 4 because dev shares it. This repo does not override that. Glossary rules were copied from dev; this repo adds no glossary strands of its own."

### The family, for people and for agents

Children are computed by reading other repos' `parent` fields. The parent does not keep a list. That is the same single-writer rule Bob uses for `## Projects`.

`sase project family` prints the tree for a project: parent, this repo, direct children, and related links. `sase project family --json` is the machine form. Names are `PROJECT_NAME`. Kinds are `area` and `project`.

The README keeps its hand-written introduction. Init fills one marked region and leaves the rest alone. `dev`'s README already explains the vault, the project, and the repo in plain sentences; that prose stays.

```markdown
<!-- sase-family:start -->
## Family

| | |
| --- | --- |
| Kind | Project |
| Parent | [dev](https://github.com/bugyi-life/dev) · area |
| Children | — |
| Related | [sase-core](https://github.com/sase-org/sase-core) · pinned library |

<!-- sase-family:end -->
```

A public repo's table drops private rows. Related descriptions come from the existing `repos.linked` description, shortened to one line. A linked repo that is also a child appears only in Children.

Agents see this added to the generated repositories section of `sase.md`, and nowhere else in core memory:

```text
Parent: dev (area).
Child projects: none.
```

When there are children, name them. That two-line list is the hook for the blocked follow-up that wants an area agent to assign `+project` to a worker. This task does not write that assignment policy.

### What the first adoption should change

After the mechanism exists, adopt it on the repos that are already managed projects. Do not create new projects for linked plugins.

| Repo | `repo_type` | `parent` | Notes |
| --- | --- | --- | --- |
| `dev` | `area` | `life`, unresolved until that project exists | Offer `roles.worker.weight`. Offer glossary and decisions descriptors only when those files actually live on `dev`. Today they do not. |
| `sase` | `project` | `dev` | Remove the hand-copied `roles.worker.weight: 4` once init records the inherited 4. Keep `sase`'s own Glossary and Decisions as this repo's webs. Offer specific strands downward only when a child exists to receive them. |
| `bob-cli` | `project` | `dev` | Same weight adoption. Its decisions web stays its own until someone explicitly offers a strand. |
| `body`, `cash`, `gtd`, `job`, `love`, `fleet` | `area` | `life` for the top-level areas, `dev` for `fleet` | Match the vault. Copy weight from the ancestor that offers it, instead of keeping identical files in sync by hand. |
| `sase-bob` | unset until it opts into `is_sase_managed` | — | It is a registered project and a linked repo of `sase`. It is not a managed family member today. Leave the re-parent (`sase_bob` as parent of `sase` and `bob`) to that task. |

Moving the shared Glossary and Decisions rules up onto `dev` is a content migration, separate from the mechanism. Do it only when `dev` is ready to author those rules. Until then, `sase` keeps them, and siblings do not receive a copy of all 76 terms.

### Where it lives

The parent graph, cycle check, nearest-wins merge, and visibility filter are shared backend behavior. They belong in `sase-core`, with the Python side as the adapter that writes files and renders text (`decisions:rust-core-required`). The sase checkout's `sase-core-revision.txt` pin moves with that change. Instruction prose stays in Python, beside the existing `sase.md` template.

No feature flag. A repo without `repo_type` and without `family` is the off state, and it stays available. A flag would hide a permanent configuration choice behind a temporary switch.

### What this task should leave alone

- Bob vault files. The SASE parent is authoritative for repos. A later sase-bob check can warn when the note's parent chain and the repo's parent disagree. SASE itself does not read the vault to find its parent.
- The vault-root skip in `route_request`, and registering `life`.
- Promoting `sase-telegram` and the other plugins to projects, and the `sase--<name>` sidecar badges.
- Telling area agents how to pick a `+project` for a worker.
- Re-parenting `sase` and `bob` under `sase_bob`.
- A repair for `bob-cli-16j`. Avoiding the directory key is enough here.

### Order of work

1. Schema, doctor, and `sase project family` for repos that already set `parent`. No copying yet. A missing parent warns.
2. `sase init family` for the settings allowlist and the memory copies, including `--check`, divergence, and lineage text.
3. README marker, `family.md`, and the two lines in `sase.md`.
4. Adopt `dev`, `sase`, and `bob-cli`, and drop the duplicated weight on the children once the inherited value matches.

Step 1 is useful on its own. The copy can wait until the tree reads correctly.

## Sources

- Bead `sase-2b7`, including the linked snapshots for the superseded parent-tree task, the `sase_bob` re-parent, and sidecar badges. Those tasks were treated as context.
- `research:202612/sase_project_family_tree.md` (`bob-cli-19u`) and `research:202612/area_project_note_aliases/area_project_note_aliases.md` (`bob-cli-19x`).
- `bob-cli-16j`, still open, for why a parent must not store the directory key.
- SASE: `sase/sase.yml`, `src/sase/default_config.yml` (`roles.worker.weight: 2`, `is_sase_managed: false`), `docs/reference/config/core-behavior.md`, `files-and-merging.md`, `agents-and-runners.md`, `repositories-behavior.md`, `docs/reference/agents/memory-initialization.md`, `docs/reference/cli/init.md`, `docs/reference/memory/memory.md`, `docs/reference/work-units/project-spec.md`.
- Decisions: `instructions-per-invocation`, `readable-agents-md`, `project-labels-never-keys`, `corpus-before-mechanism`, `rust-core-required`.
- Live projects on this machine: 14 enabled, including `dev`, `sase`, `bob-cli`, `sase-bob`, and the area repos. `life` is not one of them.
- `dev` checkout: `is_sase_managed: true`, worker weight 4, remote `bugyi-life/dev`, directory key `gh_bbugyi200__dev`, memory limited to `public_research_links.md` plus generated notes. README already explains note, project, and repo.
- `bob-cli` `sase/sase.yml`: managed, worker weight 4. `sase-bob` `sase/sase.yml`: tools only, no `is_sase_managed`.
- sase-bob `src/bob_sase/scan.py`: route by walking the note parent chain. No SASE parent.
- Bob vault, read-only query: `dev`, `body`, `cash`, `gtd`, `job`, and `love` are areas under `life`; `fleet` is an area under `dev`; `sase`, `bob`, and `sase_bob` are projects under `dev`; `life` has no type and no parent.
- bob-cli vault format for area and project notes, and bob-cli decisions `areas-hang-from-the-vault-root` (partly superseded) and `vault-root-file-is-configured`.
- Glossary: `sase-project`, `sase-repo`. Strand counts on `sase`: 76 glossary, 43 decisions.

This report did not change product code, config, or vault notes. Figure polish is left to the lead. Peer reports from this swarm were not read.
