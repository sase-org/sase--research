---
title: Keep VCS and Tools + Compute as separate album sections
researcher: research.7u.grk
date: 2026-12-05
---

# Keep VCS and Tools + Compute as separate album sections

> **Researcher:** `research.7u.grk` · **Date:** 2026-12-05 · **Independent of this swarm's peer reports.**
>
> **Query:** Help decide whether merging the "VCS" and "Tools + Compute" sections of
> `~/bob/sase_blog_zettel.md` is the right approach. If it is, recommend a new section
> name. If it is not, recommend a different approach. Bob-cli glossary context:
> Album Note, Record Note, Album Track, and the stored-projection rule for tracks.

## Bottom line

**Do not merge the album sections.** Keep the required Choices keys `project`
(label 💾 VCS) and `tools` (label 🛠️ Tools + Compute). They are adjacent
layers of the software factory, with different locality, different glossary
clusters, and different TUI/docs homes. A merge would flatten a stack the
product still draws as two layers.

The itch is real: `tools` has two 🌱 seeds, `sase_blog.md` already has a WIP
task `^merge-vcs-tools`, and yesterday's plugins/services merge trained the
habit of collapsing thin neighbors. That analog does not transfer. Plugins
and services were two names for the configuration layer, and
`five_layers_of_yaml` then supplied the unifying noun. VCS and Tools + Compute
still lack that noun.

**Recommended approach, in order:**

1. **Keep both album choices.** `walk_by: section` and `index_group_by: section`
   already walk them as two groups; the generated tracks
   `sase_blog_zettel/tracks/section/project.md` and
   `…/tools.md` are the readable chapters of those groups
   (`glossary:album-track`, `decisions:album-tracks-are-stored-projections`).
2. **If the pain is too many H3s under "What is SASE?"**, combine them only in
   `sase_blog_contents.md`: one `###` with two `####` subheads. Album keys,
   tracks, and `[n` / `]n` group jumps stay. The spine is a prose outline;
   the album is a claim taxonomy.
3. **Rename the `project` display label** from 💾 VCS to **Projects, workspaces, and commits**.
   The YAML key has been `project` since the album was born (it once displayed
   as 📁 Project / 📁 Projects). "VCS" overfits git and underfits workspaces.
4. **Move cards only when a card is in the wrong layer.** The two honest
   candidates: `host_owned_completion` can sit next to `finalizers` under
   `turn` (host-owned completion is a finalizer door that often commits);
   `monorepo_tools_are_trending` can stay as VCS color or park as `later`.
   Leave the four core cards where they are.
5. **Grow Tools + Compute later**, when `remote_machines` becomes present-tense,
   by promoting that Future card into `tools`. Deleting `tools` two days after
   a three-rename hunt to land on "Compute" would throw that work away.

If a merge is forced anyway, the least-bad name is **Workspaces and machines**,
surviving key `project`, `tools` removed after retargeting its two records.
That name is still a list of two. It is a last resort, not the recommendation.

## The question in album terms

`sase_blog_zettel.md` is an [Album Note](glossary:album-note): a vault-root
note with `type: "[[album]]"` that owns one record-note schema and the folder
`sase_blog_zettel/`. Each zettel is a [Record Note](glossary:record-note) with
required `section:` pointing at a single Choices value. `walk_by: section` and
`index_group_by: section` make those values the walk groups and the generated
`[!records]` headings, in YAML declaration order. Each choice also has an
[Album Track](glossary:album-track) at
`sase_blog_zettel/tracks/section/<key>.md`. `bob albums sync` is the only
writer of those pages (`decisions:album-tracks-are-stored-projections`).

Merging two sections is therefore a schema change, not a heading edit:

- remove or retarget a Choices key (`project` and/or `tools`)
- rewrite `section:` on the affected records (`bob records update` or capture)
- run `bob albums sync` so the index, walk lines, and tracks rebuild
- reconcile `sase_blog_contents.md` (the live spine still has `### 1.7 VCS`
  and `### 1.8 Tools + Compute`)
- leave tracks alone by hand; an `edited` track is left intact until deleted
  and regenerated

[Annotation Section](glossary:annotation-section) is a different object
(Highlights grouping inside a reference note). The album's `section` field is
a record Choices key. This report uses "section" only in the album/spine sense.

## What the two sections actually hold

All six records are 🌱 Seed, claim-only (except a dated note on
`monorepo_tools_are_trending`). Counts from the live album index: **💾 VCS · 4**,
**🛠️ Tools + Compute · 2**, of 66 seeds across 16 required choices.

| Record | `section` key | Claim, compressed | Locality |
| --- | --- | --- | --- |
| `commit_tags` | `project` | Every commit carries SASE tags naming the agent and assigned artifacts | Repo-global (git trailer) |
| `host_owned_completion` | `project` | Host-owned completion started as a hack and became an asset | Turn/finalizer, often a commit |
| `monorepo_tools_are_trending` | `project` | Specialized monorepo tools are about to get popular | Industry color, weakly VCS |
| `one_workspace_per_agent` | `project` | Every agent gets a numbered workspace; extra isolation vs worktrees, infrastructure cost | Project workspace store |
| `every_command_is_a_record` | `tools` | Expensive commands are ToolRuns with owner, fingerprints, retained output, triage labels | Machine-local |
| `the_machine_is_the_bottleneck` | `tools` | With ten agents on one workstation the scarce resource is the machine; schedule like a cluster | Machine / runner slots |

Walk neighbors confirm the stack, not a blob: Artifacts
(`repos_vs_directories`) → VCS → Tools + Compute → Config, Plugins, and
Services (`everything_is_a_plugin`). Future still holds `files_not_tracked_by_a_vcs`
and `remote_machines`. Those two are the natural growth edges of *each* section
(`project` and `tools`), which is further evidence they are two stories.

The drafting plan `sase_blog_drafts.md` still has no Tools wave. Wave 5 is
Artifacts; Wave 6 already owns `host_owned_completion` and
`monorepo_tools_are_trending`. `commit_tags`, `one_workspace_per_agent`, and
both Tools records are newer than that seven-wave plan. Homelessness in the
*drafts* project is a wave-plan bug. Merging album Choices does not add draft
tasks.

## They fail the "same layer" test

SASE's own glossary and docs already split the two clusters.

**`project` cluster (repo-global change):**

- [Sase Project](glossary:sase-project) — named unit of work with a ProjectSpec
- [Sase Repo](glossary:sase-repo) — primary, sidecar, or linked repository
- [Sase Workspace](glossary:sase-workspace) — numbered clone of the primary repo;
  "Workspace directories are not repos"
- [Patch](glossary:patch) / [Stitch](glossary:stitch) — "Every VCS commit made
  through the tracked workflow has an associated numeric stitch"
- Docs: `docs/reference/vcs/` (providers and commit workflows) and
  `docs/reference/agents/workspaces.md`, which keep a **VCS provider**
  (commit, diff, checkout) distinct from a **workspace provider** (isolation,
  refs, directory management)

**`tools` cluster (machine-local execution):**

- [Tool Catalog](glossary:tool-catalog) — named argv under the project's `tools:`
- [Tool Run](glossary:tool-run) — "the durable, **machine-local** record
  `sase tool run` writes"; it is not the Agents-tab LLM Calls card
- [Job](glossary:job) / [Sase Scheduler](glossary:sase-scheduler) — deterministic
  automation that *proposes* launches
- [Machine Tab](glossary:machine-tab) — derived Agents-tab placement per
  dispatch machine (`⌨ local`, `⌨ apollo`, …)
- Docs: `docs/contribute/tool-run-receipts.md`, Agents-tab tool-run deck,
  `docs/reference/integrations/remote-dispatch.md`

The load-bearing distinction is locality. A commit tag is a fact about a
shared repository. A ToolRun is a fact about one machine's execution. Host-owned
completion sits on the seam (the host finalizes a turn, and the default
finalizer commits), which is why it can move to `turn` without dragging ToolRuns
into VCS.

<div id="figure-layers">

![Two stacked factory layers: project-scoped commits and workspaces above machine-local ToolRuns and scheduling, connected because agents run commands in workspaces](figure_layers.png)

```mermaid
---
title: "Are VCS and Tools + Compute the same factory layer?"
accTitle: "VCS versus Tools plus Compute layers"
accDescr: "Two stacked factory layers. Commit tags and workspaces are repo-global. ToolRuns and machine scheduling are machine-local. Agents run commands in workspaces, so the layers touch without being one section."
config:
  flowchart:
    rankSpacing: 10
    nodeSpacing: 10
    wrappingWidth: 220
---
flowchart TB
  subgraph VCS["Projects and commits · key project"]
    CT["`**Commit Tags**<br/>repo-global identity`"]
    WS["`**One Workspace Per Agent**<br/>numbered clone`"]
  end
  subgraph TOOLS["Tools and compute · key tools"]
    TR["`**Every Command Is a Record**<br/>machine-local ToolRun`"]
    MB["`**The Machine Is the Bottleneck**<br/>cluster scheduling`"]
  end
  VCS -->|"agents run commands in workspaces"| TOOLS
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class CT,WS focus
  class TR,MB outcome
  style VCS fill:none,stroke:#3B78C2
  style TOOLS fill:none,stroke:#2E7D4F
```

_Commit tags and workspaces are repo-global project change. ToolRuns and
machine scheduling are machine-local execution. The arrow is adjacency, which
is why they walk next to each other, and why they still want two headings._

Rendered size: 618 × 655 px; fit scale: 100%. Mermaid CLI 12.0.0.

</div>

A merged H2 would have to hold both of these sentences at once:

- "Every commit names the agent that landed it."
- "Once ten agents share one workstation, the scarce resource is the machine."

Those are consecutive paragraphs in a factory tour. They are not one claim
cluster. The album's own capture rule (one claim per record, one section per
record) wants the section to be a cluster, not a tour stop.

## The plugins/services analog does not transfer

Yesterday's completed task `^merge-service-plugins` (completion 2026-12-05)
is the obvious template. Vault history:

| When | What happened |
| --- | --- |
| 2026-12-04 11:51 | `choice.remove section/plugins` (`70b89d5e8`) |
| 2026-12-04–05 | `automation` relabeled ⚙️ Services → ⚙️ Config + Services + Plugins → ⚙️ Config, Plugins, and Services |
| 2026-12-04 | `five_layers_of_yaml` captured as the unifying record ("a plugin is mostly a config layer and a service is a config entry") |
| 2026-12-05 | `^merge-service-plugins` closed; `^merge-vcs-tools` opened the same day |

That merge worked because both thin sections were **the same layer**
(how SASE is assembled) and a unifying noun was already in hand (config),
then a record was written that *is* that noun. Mentors and jobs could ride
along as members of the configuration/automation layer.

VCS (4 records) is not a 1-record leftover. Tools + Compute (2) is the same
size as Gates (2) and How I use SASE (2). Round 2's consolidated research
already judged that "the thinnest sections elsewhere hold 1–2 records
comfortably" and recommended **two** Tools records rather than folding
ToolRuns into the machine claim
(`research:202612/sase_blog_zettel_album_round2/sase_blog_zettel_album_round2.md`).

A concatenation name ("VCS, Tools, and Compute") would repeat the early
automation label "Config + Services + Plugins" *before* the unifying noun
was found. Automation only settled once "Config" was the head noun. This pair
has no equivalent head noun today.

## The `tools` key was hunted into existence, then filled

Vault history of the `tools` choice (all on 2026-12-03, then filled 2026-12-04):

1. `choice.add section/Tools` — 🛠️ Tools (`f7089296e`)
2. 🛠️ Tools + Machines (`08bb02628`)
3. 🛠️ Tools + Capacity (`16250f893`)
4. 🛠️ Tools + Compute (`609cbc8b4`)
5. Next morning: `the_machine_is_the_bottleneck` created (`6ab54c27c`)
6. Then `every_command_is_a_record`

Round 2, written while `tools` was still empty, treated that rename trail as
"the clearest statement of intent for the one remaining gap" and ranked the
machine record first, ToolRuns second. Last-call (round 3) then described
the same pattern as "rename-then-empty," which produced both Tools records
the same day.

Deleting `tools` on 2026-12-05 would reverse a three-rename hunt and a
deliberate two-record fill, two days later, without a new noun as clear as
"config." The earlier deletion of `fleet` and `demos` (2026-12-03) is the
better analog for a *wrong* key: those keys were removed and their claims
relocated (`remote_machines` under `future`). Round 2's instruction was "Do
not revive either key." `tools` is the key that *survived* that culling.

The `project` key's display label moved the other way: 📁 Project / Projects
→ 💾 VCS. The key never became `vcs`. A display-label rename back toward
projects and workspaces is cheap and honest. Collapsing the key into `tools`
(or the reverse) is not.

## Section 1's H3 count is a spine problem

`sase_blog_contents.md` currently has nine `###` headings under
`## 1. What is SASE?` (1.1 macros … 1.9 config). Merging 1.7 and 1.8 yields
eight. That is an 11% cut of a long part, not a new shape.

Gates (1.5, two records) is the comparison class: a thin heading is allowed
when the primitive is sharp. Tools + Compute's primitive is equally sharp
once named as **execution is scheduled and recorded**. VCS's primitive is
**change is isolated and named**. Those are two primitives.

If the reader-facing outline still feels busy, nest them in the spine:

```markdown
### 1.7 Workspaces, commits, and machines

#### Commits and workspaces
→ commit_tags, one_workspace_per_agent, (optionally host_owned_completion)

#### Tool runs and capacity
→ every_command_is_a_record, the_machine_is_the_bottleneck
```

Album `section:` values stay `project` and `tools`. Tracks stay two pages.
`[N` / `]N` still jump from the VCS group head to the Tools group head. The
prose post is allowed to group; the album is required to classify.

<div id="figure-decision">

![Three tests route the merge question: same product layer (the only album-merge path), too many spine headings (combine in the spine only), or a misplaced card (move that card). Otherwise keep both album sections.](figure_decision.png)

```mermaid
---
title: "Should the album merge VCS with Tools + Compute?"
accTitle: "Album merge routing"
accDescr: "Three yes-or-no tests: same product layer, too many spine headings, or a misplaced card. Same-layer is the only merge path. Heading count combines in the spine only. A misplaced card moves. Otherwise keep both album sections."
config:
  flowchart:
    rankSpacing: 10
    nodeSpacing: 10
    wrappingWidth: 200
---
flowchart TD
  Q1{{"`**Same product layer?**`"}}
  Q2{{"`**Too many spine H3s?**`"}}
  Q3{{"`**One card misplaced?**`"}}
  MERGE["`**Merge album choices**`"]
  SPINE["`**Combine in the spine only**`"]
  MOVE["`**Move that card**`"]
  KEEP["`**Keep both album sections**`"]
  Q1 -->|Yes| MERGE
  Q1 -->|No| Q2
  Q2 -->|Yes| SPINE
  Q2 -->|No| Q3
  Q3 -->|Yes| MOVE
  Q3 -->|No| KEEP
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class Q1,Q2,Q3 decision
  class SPINE,MOVE,KEEP outcome
  class MERGE risk
```

_Same-layer is the only album-merge path, and this pair fails it. Heading
count is a spine edit. A misplaced card moves. The default is keep both._

Rendered size: 799 × 736 px; fit scale: 81.7%. Mermaid CLI 12.0.0.

</div>

## Alternatives considered

| Approach | What it does | Verdict |
| --- | --- | --- |
| **A. Keep both album sections** (recommended) | Leave `project` and `tools`; optionally relabel `project` | Matches glossary, tracks, spine, and the Dec 3–4 fill of `tools` |
| **B. Spine-only combine** | One `###` in `sase_blog_contents.md`, two `####` | Use if the H3 count is the actual itch |
| **C. Redistribute two borderline VCS cards** | `host_owned_completion` → `turn`; `monorepo_tools_are_trending` → `later` or stay | Optional hygiene; VCS then has 2–3 cards, Tools stays 2; still no merge |
| **D. Promote `remote_machines` into `tools` later** | Grow the thin section when the claim is present-tense | The right way to make Tools less thin |
| **E. Full album merge** | Remove `tools` (or `project`), retarget records, sync tracks | Last resort; see names below |

Approach C is the only card-level change worth making *now*, and only for
`host_owned_completion`. The workspaces doc already describes completion as
the host running finalizers "including committing changes under the default
configuration." That sentence is a Turn claim with a VCS consequence. Moving
it next to `finalizers` tightens VCS without touching Tools.

Last-call still wanted a **No Pull Requests** record under `project`. That
card was not created. If it lands, VCS grows, which makes a merge even less
attractive. Do not merge in order to hide a section you are still filling.

## If a merge is forced: names

Only use this section if Approaches A–D are rejected. Ranked:

| Rank | Name | Surviving key | Why it is still a compromise |
| --- | --- | --- | --- |
| 1 | **Workspaces and machines** | `project` (retarget the two `tools` records here) | Honest about locality; still a two-noun list; "commits" and "ToolRuns" go unnamed |
| 2 | **The factory floor** | new key `factory`, or `project` | Fits the SWE-factory thesis (`swes_build_the_software_factory`); vague for `[n` walking and for capture (`section: factory` says little) |
| 3 | **Projects and compute** | `project` | Matches the two YAML keys; "compute" drops ToolRuns; "projects" drops commits |
| — | VCS, Tools, and Compute | either | Concatenation; the automation label only settled once a head noun existed |
| — | Isolation and capacity | either | Clever, opaque, unusable as a capture value |

Procedure if merging:

1. Retarget `every_command_is_a_record` and `the_machine_is_the_bottleneck`
   to `section: project` (or the new key) with `bob records update`.
2. `choice.remove section/tools` on the album schema (same move as
   `choice.remove section/plugins`).
3. Relabel `project` to the chosen display name.
4. `bob albums sync` (dry-run `-d` first). Confirm
   `tracks/section/tools.md` is dropped as an obsolete Bob-owned page and
   `tracks/section/project.md` now lists six records.
5. Reconcile `sase_blog_contents.md` 1.7 / 1.8 in the same sitting
   (yesterday's spine reconcile was a separate task and lagged the album).
6. Add draft-or-cut tasks for the two Tools records; merging the album does
   not enroll them in Wave 6 by itself.

Hand-editing track files would violate
`decisions:album-tracks-are-stored-projections`.

## Operational cost of merging, even when the name is good

- **Required field.** `section` is `required: true`. A removed choice leaves
  records under `⚠️ Needs section` until retargeted.
- **Tracks duplicate bytes.** Each track inlines matching record bodies.
  Sync will rewrite `project.md` and should delete Bob-owned `tools.md`.
  An `edited` tools track would be left intact and warn `album_track_edited`.
- **Walk lines.** Every record's first body line is a Bob-owned neighbor
  rail. Sync rewrites them; do not hand-edit.
- **`.base` and capture.** `@sase_blog_zettel/` still works; new records must
  pick the surviving choice. Bases grouped by section follow the new labels.
- **Stale track titles already exist.** The automation track title still
  reads "Config + Services + Plugins" while the album label is "Config,
  Plugins, and Services" (tracks last written 2026-12-05 11:24, album
  11:55). A merge without an immediate `bob albums sync` will leave the same
  kind of lag on VCS/Tools.

## What I would do on the WIP task

Close `^merge-vcs-tools` as cancelled or rewrite it to:

- Relabel `project` → **Projects, workspaces, and commits** (schema
  `choice.set` only).
- Optionally move `host_owned_completion` to `turn`.
- Optionally nest 1.7 / 1.8 in `sase_blog_contents.md` without touching
  album keys.
- Leave `tools` in place; attach its two records to a later drafts wave
  rather than Wave 6.

That is a smaller, reversible sitting, and it keeps the Dec 3–4 work on
`tools` as a section Bryan spent three renames to name.

## Sources

- Live album `~/bob/sase_blog_zettel.md` and the six record notes listed above
  (read 2026-12-05). Tracks `tracks/section/project.md` and
  `tracks/section/tools.md`.
- Spine `~/bob/sase_blog_contents.md` §§1.7–1.8; parent project `~/bob/sase_blog.md`
  tasks `^merge-vcs-tools` (WIP) and `^merge-service-plugins` (done 2026-12-05).
- Drafts plan `~/bob/sase_blog_drafts.md` Waves 5–6 (no Tools wave).
- Bob vault git: `f7089296e`, `08bb02628`, `16250f893`, `609cbc8b4` (tools
  rename trail); `70b89d5e8` (plugins removal); `dc7e22e8e` (automation
  label); `6ab54c27c` (machine-bottleneck capture).
- Bob-cli glossary, audited: `album-note`, `record-note`, `album-track`,
  `album-card`, `property-card`; decision `album-tracks-are-stored-projections`.
  Docs: `docs/records.md` (albums, `index_group_by`, tracks, sync).
- SASE glossary, audited: Sase Project, Sase Repo, Sase Workspace, Tool Run,
  Tool Catalog, Job, Proc, Sase Service, Machine Tab, Patch, Stitch, Artifact.
  Docs: `docs/reference/vcs/index.md`, `docs/reference/agents/workspaces.md`,
  `docs/reference/glossary.md` (Tool Run), `docs/contribute/tool-run-receipts.md`.
- Prior related research (canonical consolidations, not this swarm):
  `research:202612/sase_blog_zettel_album_round2/sase_blog_zettel_album_round2.md`
  (two Tools records; do not revive deleted keys);
  `research:202612/sase_blog_zettel_album_last_call/sase_blog_zettel_album_last_call.md`
  (No Pull Requests as a VCS record; rename-then-empty filled Tools).

No new reading is required to make this decision. Hua, *Beyond the Agent
Harness* (arXiv:2611.06946), is already in the library (queued) and is
useful when *drafting* the factory-floor metaphor, not when choosing album
Choices.

Library check: 0 of 0 new candidates recommended (Hua already queued; 0 finished).
