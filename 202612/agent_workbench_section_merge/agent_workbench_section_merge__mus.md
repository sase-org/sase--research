# Should the VCS and Tools + Compute sections merge?

> **Research query:** Should the `💾 VCS` (`project`) and `🛠️ Tools + Compute` (`tools`) sections of the `~/bob/sase_blog_zettel.md` album note be merged? If so, what should the merged section be called? If not, what should be done instead?

## Short answer

**Do not merge.** Keep `project` (💾 VCS, 4 records) and `tools` (🛠️ Tools + Compute, 2 records) as separate sections. The two sections answer different reader questions, map onto different code subsystems and glossary concepts, and sit at healthy sizes. The real problems are smaller: the `project` key/label is misnamed, and one card (`host_owned_completion`) lives on the wrong side of the boundary. Fix those instead:

1. Keep both section keys. Relabel `project` from `💾 VCS` to `💾 Workspaces & Commits` (key stays `project` to avoid migrating 4 records during the freeze).
2. Keep `tools` as `🛠️ Tools & Compute` (minor copy fix: `&` instead of `+`, matching the other `X, Y, and Z` labels).
3. Move `host_owned_completion` from `project` to `tools` (3 + 3 balance), because it describes host-owned landing — an execution mechanism, not version control. Optionally move `monorepo_tools_are_trending` to a note on `one_workspace_per_agent` or to Future Work if assembly needs room.
4. If Bryan merges anyway despite this advice, name the merged section `🖥️ Code & Compute` (key `project`, absorbing the 2 `tools` records).

Confidence: **moderate-high.** The album facts below are directly verified; the naming taste is judgment.

## What the two sections actually hold

From `[sase_blog_zettel.md](/home/bryan/bob/sase_blog_zettel.md)` (66 zettels, all 🌱 Seed; `walk_by: section`):

**`project` · 💾 VCS · 4 records** (`[sase_blog_contents.md](/home/bryan/bob/sase_blog_contents.md)` §1.7):

- `commit_tags` — every commit carries SASE commit tags naming the agent and assigned artifacts (plans, beads). Pure provenance metadata.
- `host_owned_completion` — host-owned completion "started as a hack, but has become a powerful asset." No `## Notes` body; the claim is about the host landing work without a live model (the prepared-completion pattern: a green test monitor lets the host commit with no follow-up LLM turn).
- `monorepo_tools_are_trending` — outward-looking industry claim: specialized monorepo maintenance/merge/review tooling is about to get popular. No SASE mechanism; the only `## Notes` pointer is a done-link reference.
- `one_workspace_per_agent` — every agent gets its own workspace; cross-repo work clones into local `sase/repos/`. Isolation plus infrastructure cost (to SASE and GitHub).

**`tools` · 🛠️ Tools + Compute · 2 records** (`sase_blog_contents.md` §1.8):

- `every_command_is_a_record` — every expensive command is a ToolRun with owner, fingerprints, retained output; triage labels failures NEW/KNOWN/FLAKY/UNKNOWN without changing exit codes.
- `the_machine_is_the_bottleneck` — ten agents on one workstation makes the machine the scarce resource; SASE schedules agents and test runs like a cluster schedules batch jobs (runner slots, `%queue`, parked entries, the apollo OOM anecdote).

Walk order makes them adjacent (`one_workspace_per_agent` → `every_command_is_a_record`), so a merge would not scramble the walk. That adjacency is the strongest structural argument *for* merging — and it is still not enough, for the reasons below.

## Why not to merge

### 1. Different reader questions, different glossary concepts

- VCS answers **"where does change live, and who did it?"** Glossary: `Sase Workspace` ("a numbered clone of a project's primary repo… each SASE agent claims exactly one workspace"), `Sase Repo` ("any repository SASE knows: a project's primary repo, an artifact sidecar… or a repo declared through `repos.linked`"), `Stitch` ("the lightweight ordered change record inside a Patch's `STITCHES:` section").
- Tools + Compute answers **"what ran, did it pass, and where did it get a slot?"** Glossary: `Tool Run` ("the durable, machine-local record `sase tool run` writes… owner, lifecycle, exit or signal, stage timeline, before/after fingerprints"), `Job` ("one short, script-only unit of scheduler automation"), `Proc` / `Service Proc`, `Sase Monitor`.

Collapsing them tells the reader these are one abstraction. They are not — that is exactly what `sase_is_many_abstractions` argues against.

### 2. Different code subsystems

- VCS side: `src/sase/vcs_provider/` (provider abstraction, `_base.py`, `_hookspec.py`, `_registry.py`, `plugins/`), `src/sase/vcs_log/` (collect/render/filter), `src/sase/workspace_provider/`, and the `sase_vcs` / `sase_workspace` entry-point groups in `src/sase/plugins/inventory.py` (`ENTRY_POINT_GROUPS` lists 13 groups including `sase_vcs`, `sase_workspace`, `sase_commands` separately).
- Execution side: `src/sase/tool/` (admission, executor, recording, triage: `admission.py`, `executor.py`, `executor_recording.py`, `executor_triage.py`, `failures.py`), the Tool Catalog (`tools:` in the project's `sase/sase.yml`), plus scheduler/procs/monitors.

A merged blog section would teach a unity the codebase deliberately does not have. The Rust-core boundary note (`sase_core` owns shared backend/domain behavior) cuts the same way: workspace/repo identity and run/schedule mechanics are separate backend concerns.

### 3. Sizes are healthy; the precedent says two beats one

Elsewhere the album comfortably holds 2-record sections (`gate` 2, `how_i_use_sase` 2, `slop` 2). A 4 + 2 merge yields 6 — the same size as `plan` (6) and `macros` (6) — so the merge buys little: 15 sections → 14, one fewer TOC line in a post already budgeted at 10–16K words.

Direct precedent: the round-2 lead resolution on "one `tools` record or two?" picked **two** (mus, gem over cld/grk/cdx) precisely because "the section title has two halves, both have distinct claims and distinct evidence, and the thinnest sections elsewhere hold 1–2 records comfortably." The same logic applies one level up: VCS and Tools each have distinct claims and distinct evidence.

### 4. The rename trail shows deliberate separation, not convergence

Round-2 verification documents the Dec-3 trail: `tools` was renamed three times (`Tools → Tools + Machines → Tools + Capacity → Tools + Compute`) and **left empty**, then deliberately filled with exactly two records — the Compute half first (`the_machine_is_the_bottleneck`), the ToolRun half second (`every_command_is_a_record`). Bryan declined to highlight plain ToolRuns in November, then renamed the section toward Compute. That is a curation signal *for* a distinct execution section, not for folding it into VCS.

### 5. A merge does not fix the actual misfits; moves do

- `host_owned_completion` is the bridge card that makes a merge tempting — but it is miscategorized, not unplaceable. Host-owned landing (monitor settles green → host commits, no follow-up turn) is the payoff of the ToolRun + monitor machinery, sitting next to `every_command_is_a_record` and `the_machine_is_the_bottleneck`. Moving it to `tools` (3 + 3) fixes the boundary without a schema change.
- `monorepo_tools_are_trending` is industry commentary, not a SASE mechanism. It reads like a `future` or `close` beat (or a note on `one_workspace_per_agent`, which already pays the monorepo cost argument via `sase/repos/` clones). Merging sections keeps this misfit; re-homing it removes it.
- Future cards straddle whatever boundary is drawn (`remote_machines`: shipped `%dispatch` → tools, pooling → future; `files_not_tracked_by_a_vcs`: snapshots of non-VCS files; `agent_archive`: restore any agent that committed). A merged section just relocates the straddle. Targeted placement handles each on its merits.

### 6. Freeze cost

The `sase_blog_from_album_to_v1` consolidation resolved to **freeze the album**: no new schema, no exporter, one bounded rewire (merge Services/Plugins headings, delete the 35-task chain). Merging `project` + `tools` means: delete/retire a section key, migrate up to 6 records' `section:` frontmatter, re-cut the `sase_blog_contents.md` §§1.7–1.8 spine, and rewire any drafts-plan waves keyed by section. Moving one card and relabeling two headings is a smaller diff with the same readability payoff.

## Recommended approach (instead of merging)

1. **Keep both keys** (`project`, `tools`). No migration.
2. **Relabel `project`**: `💾 VCS` → `💾 Workspaces & Commits`. Rationale: the key `project` already collides with the SASE Project concept (a named unit of work, `+<project>` tag); the label `VCS` undersells `one_workspace_per_agent`, which is the section's strongest card. `Workspaces & Commits` names what the four cards share. Keep the `project` key unchanged to respect the freeze (renaming the key migrates 4 records for no reader benefit).
3. **Copy-fix `tools`**: `🛠️ Tools + Compute` → `🛠️ Tools & Compute`. Matches the `Config, Plugins, and Services` style; no semantic change.
4. **Move `host_owned_completion` to `tools`.** New balance 3 + 3. Add one transition sentence in the spine: workspaces isolate work (§1.7); ToolRuns record it and the host lands it (§1.8).
5. **Optionally demote `monorepo_tools_are_trending`** to a `## Notes` bullet on `one_workspace_per_agent` or to `future` at triage time if the section feels thin at 3. Do not decide this before the triage pass — the anchor/fold/later/cut pass already owns it.
6. **Spine edit** (`sase_blog_contents.md` §§1.7–1.8): two headings, six `→` links, one bridging sentence. No wave-plan changes needed beyond re-pointing one card's draft task if it exists.

## If Bryan merges anyway: the name

Do not keep either old name and do not concatenate three nouns (`VCS + Tools + Compute` is unpronounceable and the `+` already looked provisional in the rename trail).

**Recommended merged name: `🖥️ Code & Compute` (key `project`, absorbing the 2 `tools` records).**

- `Code` covers workspaces, clones, commits, tags, and monorepo tooling without the `VCS` jargon or the overloaded `project` word.
- `& Compute` preserves the Dec-3 curation signal (the rename trail settled on Compute deliberately).
- Emoji `🖥️` is unused by neighboring sections (💾, 🛠️, ⚙️ all taken) and reads as "the machine" at TOC-scan distance.
- Runner-up: `🏗️ Substrate` ("where work lives and runs"). More precise for an infrastructure audience, less inviting for a general blog reader. Use it only if the post already uses "substrate" language elsewhere.

Merged order (walk-preserving): `commit_tags`, `host_owned_completion`, `monorepo_tools_are_trending`, `one_workspace_per_agent`, `every_command_is_a_record`, `the_machine_is_the_bottleneck` — provenance → landing → context → isolation → evidence → scheduling. That sequence is the one genuine benefit of a merge: it reads as a single "ground truth" arc.

## What I checked

- Full `~/bob/sase_blog_zettel.md` section roster (15 sections, 66 seeds) and the 6 in-scope records plus `agent_archive`, `files_not_tracked_by_a_vcs`, `remote_machines`, `repos_vs_directories` for boundary cases.
- `~/bob/sase_blog_contents.md` §§1.7–1.8 spine headings and `→` link coverage.
- Prior round-2 / last-call / claims-review / from-album-to-v1 canonical reports (not any current-swarm suffixed drafts): the tools-rename trail, the two-record resolution, the freeze directive, section-size table (intro 3, what 6, macros 6, agent CLIs 4, memory 3, turn 8, gate 2, plan 6, project 4, tools 2, automation 4, how-I-use 2, not-ready 1→3, future 9, close 4).
- Glossary via audited reads: `Sase Workspace`, `Tool Run` (+ `Tool Catalog`, `Proc`, `Sase Monitor`), `Sase Project`, `Sase Repo`, `Job` (+ scheduler/routine/service). Codebase layout: `src/sase/vcs_provider/`, `src/sase/vcs_log/`, `src/sase/workspace_provider/`, `src/sase/tool/`, `src/sase/plugins/inventory.py` `ENTRY_POINT_GROUPS`.
- Did not open any `__cdx` / `__cld` / `__grk` file from this swarm.

## Open questions for the lead

- Whether the `project` key itself should ever be renamed to `vcs` (post-freeze cleanup; requires migrating 4 records + any section-keyed tooling).
- Whether triage folds `monorepo_tools_are_trending` — the one card whose claim is industry commentary rather than SASE behavior.
