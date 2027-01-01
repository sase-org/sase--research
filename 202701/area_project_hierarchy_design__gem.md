# SASE Area / Project / Sub-Project Hierarchy: Critique & Recommended Design

2027-01-01 · bead `sase-2b7` · researcher `gem` · builds on `bob-cli` `research:202612/sase_project_family_tree.md`, `bob-cli` `research:202612/area_project_note_aliases/area_project_note_aliases.md`, and `sase` `research:202612/leaf_projects_and_aliases.md`

---

## 1. Executive Summary & Verdict

**Is this a good idea? Yes — strongly, with six targeted design adjustments.**

Since `bob-cli-19u` (2026-12-28) evaluated a project family tree in the abstract, concrete corpora and friction points have crystallized across Bryan's repositories:

1. **Duplicated settings**: `dev`, `sase`, and `bob-cli` independently hard-code `roles: worker: { weight: 4 }`; `body`, `cash`, `gtd`, `love`, and `fleet` repeat nearly identical `repos.sidecar` blocks.
2. **Duplicated memory-web rules and cross-cutting strands**: Both `sase` (43 decisions, 76 glossary terms) and `bob-cli` (196 decisions, 107 glossary terms) maintain `decisions` and `glossary` webs with largely duplicated ADR/glossary conventions, and Bryan needs a canonical home (`sase-bob`) to author cross-cutting SASE+Bob decisions and glossary terms once and share them downward to both `sase` and `bob-cli`.
3. **Overloaded `repos.linked`**: Today `repos.linked` mixes three distinct relationships — unmanaged sub-repos (`sase-core`, `sase-telegram`, `bob-plugins`), registered SASE projects (`sase-bob`, `roost`), and user-global shared repos (`chezmoi`).
4. **Hand-maintained, drifting README catalogs**: `dev/README.md`, `bob-cli/README.md`, and `body/README.md` all hand-maintain project/component tables and diagrams that go stale whenever repos move or re-parent.
5. **Blocked downstream work**: Area-agent delegation (`Area sase agents should be instructed to assign a child '+project' to their worker agents?!`), sidecar README badges (`Start adding sase--<name> badges for <name> sidecar repos!`), and `sase-bob` re-parenting all depend on SASE understanding `area` vs `project` and parent/child edges.

**Headline Design Recommendations:**

| Design Axis | Recommended Choice | Core Reason |
| --- | --- | --- |
| **Repo classification** | Replace `is_sase_managed` with `repo_type: area \| project` (keep `is_sase_managed: true` as a deprecated alias for `repo_type: project`). | Clean two-value recursion: root areas are `area` with no `parent`; sub-areas are `area` under `area`; sub-projects are `project` under `project`. |
| **Parent requirement** | **`parent:` optional in schema**, enforceable for Bryan via user config `hierarchy.require_parent_for_projects: true` (default `false`). | Keeps public SASE welcoming for single-repo users and offline CI, while giving Bryan strict enforcement on his own machines. |
| **Parent identifier** | Canonical provider repo ref (`parent: gh:bugyi-life/dev`), matching `projects:` config. | Globally unambiguous on GitHub, machine-independent, generates direct README links, and obeys `decisions:project-labels-never-keys`. |
| **Memory inheritance** | **Materialize/copy via `sase init`** (Bryan's instinct is right!), opt-in via `inherit: none \| children \| descendants`, with structured `inherited_from:` frontmatter + content hash. | Preserves `decisions:readable-agents-md`, offline CI (`sase validate`), `memory_history`, and partial-machine reliability (`hypnos`), while preventing silent clobbering or leakage. |
| **Settings inheritance** | **Materialize via `sase init` into a dedicated committed `sase/inherited.yml` layer** sourced from ancestors' explicit `shared:` blocks, restricted to a strict **non-command allowlist**. | Beats both runtime walks (breaks CI/offline/TUI perf) and inline rewriting of `sase/sase.yml` (destroys override provenance & comments). Integrates natively into `sase-core`'s `config::provenance` (`sase config layers` & Config Center) and keeps `local_config_command_trust` airtight. |
| **Linked-repo migration** | **Three-way split**: upward `parent:` (managed child projects, snapshotted in `sase/hierarchy.json`), downward `repos.children` (unmanaged companion repos like `sase-core`, `sase-telegram`, `bob-plugins`), and `repos.related` (cross-tree links like `fleet` → `roost` and user-level `chezmoi`). | Avoids forcing 35–40 unnecessary sidecar repos onto lightweight plugins while preserving `auto_clone` and `revision_pin` and keeping `chezmoi` out of public repo files. |
| **Terminology & surfaces** | Call it **Project Map** in `sase/memory/sase.md` (upgrading `## Repositories`), **Ecosystem** + optional **Lineage** in `README.md` (opt-in HTML markers), and `sase project tree` in CLI. | Avoids colliding with Memory Web "roster" (`roster:decisions`), keeps token footprint flat (~0 bloat), shows only 1-hop neighborhood, and enforces fail-closed public/private visibility rules. |
| **Core & cross-repo boundaries** | Graph, validation, topological `sase init --all` ordering, and config provenance live in **`sase-core`** (`decisions:rust-core-required`). `bob-cli` stays SASE-free; `sase-bob` stays the bridge (`sase bob doctor` tree-drift check + `life` vault-root skip before registering `life`). | Respects every repo's architectural boundary with zero cross-tool lock-in. |

---

## 2. Grounded Evidence From the Current Codebases

Before proposing changes, we audited the live state across `sase`, `sase-core`, `bob-cli`, `sase-bob`, Bryan's registered projects, and the Bob vault.

### 2.1 Existing Project & Config Landscape

- **Registered enabled projects** (`sase project list`): 14 enabled (`actstat`, `bob-cli`, `body`, `cash`, `dev`, `fleet`, `gtd`, `job`, `love`, `roost`, `sase`, `sase-bob`, `sase-spotify`, `snipstop`) + 2 disabled (`bob-sase`, `tailnet-old`).
- **Configured `projects:` in `~/.config/sase/sase.yml`**: Already points `body`, `cash`, `dev`, `fleet`, `gtd`, `job`, and `love` at `gh:bugyi-life/*` (the org migration from `bob-cli-19s` is already reflected in user config, even though legacy local directory keys on this host are still `gh_bbugyi200__*`). `bugyi-life/life` is **not yet registered**.
- **Real `sase/sase.yml` patterns verified across repos**:
  - `dev/sase/sase.yml`: `is_sase_managed: true`, `roles: { worker: { weight: 4 } }`, public sidecars (`plans`, `beads`, `agents`, `research` with `auto_sync: true`).
  - `sase/sase.yml`: `is_sase_managed: true`, `roles: { worker: { weight: 4 } }`, `commit_hooks`, `vcs_provider.default_hooks`, `plugins.required`, `bead.task_types` (`flag`), `tools` (5 guarded recipes), 7 `repos.linked` entries (`sase-core` with `auto_clone: true` + `revision_pin: sase-core-revision.txt`, `sase-github`, `sase-telegram`, `sase-nvim`, `sase-research-artifacts`, `sase-listen`, `sase-bob`), plus sidecars.
  - `bob-cli/sase/sase.yml`: `is_sase_managed: true`, `roles: { worker: { weight: 4 } }`, 2 `repos.linked` (`bob-plugins`, `bob-mac-capture`), `tools.check`, plus sidecars.
  - `fleet/sase/sase.yml`: `is_sase_managed: true`, 2 `repos.linked` (`nut`, `roost`), private sidecars.
  - `body/sase/sase.yml`: `is_sase_managed: true`, private sidecars only.
  - `roost/sase/sase.yml`: `is_sase_managed: true`, `tools.check`, public sidecars — notably **no** `roles.worker.weight` override.
  - `sase-core/sase/sase.yml` and `sase-bob/sase/sase.yml`: **No `is_sase_managed: true`**, **no `sase/memory/`**, only `tools.check`!
  - `sase-telegram/`: **No `sase/` directory at all** — only a hand-written `AGENTS.md`.
  - User `~/.config/sase/sase.yml`: Declares `repos.linked: [{ name: chezmoi, path: ~/.local/share/chezmoi, ... }]` and `roles.worker.capacity: 0.75x` (without overriding `weight`).

### 2.2 Existing SASE Infrastructure That Directly Shapes This Design

1. **`is_sase_managed` footprint**: Checked in `src/sase/project_management.py`, `src/sase/main/_init_memory_{support,apply}.py`, `src/sase/main/_repo_init_config.py`, `src/sase/_linked_repo_config_entries.py`, `src/sase/sdd/{store,_store_link}.py`, `src/sase/feature_flags/{managed,cli_new,cli_list}.py`, `src/sase/doctor/checks_flags.py`, `src/sase/project_onboarding/{facts,_manage_ops,_manage_origin,init_pending,setup}.py`, `src/sase/config/sase.schema.json`, and `sase-core/crates/sase_core/src/project_onboarding/plan.rs`. Every caller already funnels through `project_management_status()` or local YAML reads.
2. **Config merging, provenance, and `roles` precedence (`src/sase/config/loading.py`, `sase-core/crates/sase_core/src/config/{merge,provenance,trust}.rs`)**:
   - Five layers today: `default` → `plugin:*` → `user` (`list_strategy: replace`) → `overlay:*` → `local`.
   - **`roles` is special**: `sase_core::config::merge::role_priority` puts `user`/`overlay` (priority `2`) *above* `local` (priority `1`), so a user's machine overlay can cap `capacity` or `weight` for a weaker host.
   - **Project-local command trust (`local_config_command_trust`, `trust.rs`)**: `commit_hooks`, `file_hooks`, and executable `macros` are digest-pinned per checkout (`~/.sase/local_config_trust/records.json`). `tools` is in `PROJECT_ONLY_TOP_LEVEL_KEYS` and cannot merge across layers.
3. **CI and offline validation (`Justfile`, `.github/workflows/ci.yml`, `src/sase/main/validate_handler.py`)**:
   - `just validate` runs `sase validate`, which invokes `sase init memory --check` and `sase init repo --check` on a clean GitHub Actions runner where **only `sase` (plus `sase-core`) is checked out**. Neither `dev`, `sase-bob`, nor `life` exists on CI.
   - SASE already commits machine-generated snapshots under `sase/` (`sase/task_types.json`, `sase/artifact_relations.json`) specifically so `--check` is deterministic offline.
   - `sase init skills --check` sets an explicit precedent for external deploy drift: it emits a **non-fatal warning** in `sase validate` instead of breaking unrelated PR checks.
4. **Memory webs & generated instruction rendering (`src/sase/memory/web/`, `src/sase/main/init_memory/`, `src/sase/instructions/`)**:
   - `decisions:readable-agents-md`: Committed `AGENTS.md` + `CLAUDE.md` stay full, readable projections; CI gates drift.
   - `decisions:webs-render-in-their-own-section` & `decisions:rosters-load-on-demand`: Web descriptors render in `## Memory Webs`; on-demand webs project a pointer while keeping the full `<!-- sase:strands -->` roster on disk.
   - `src/sase/memory/web/validation.py`: Currently requires every file-backed web descriptor to have a sibling strand directory on disk (`memory web descriptor has no strand directory`).
   - `bob-cli/sase/memory/decisions.md` vs `sase/sase/memory/decisions.md`: `bob-cli`'s descriptor mixes generic ADR rules with project-specific scope (`bob-cli, bob-plugins, Bob Mac Capture, and the Bob vault...`). A blind full-file overwrite from `dev` would clobber `bob-cli`'s project-specific prose.
   - `sase/memory/sase.md` (core note, `priority: 10`): Already renders `## Repositories` from project-local `repos.linked` and non-hidden sidecars.
   - `sase init --all` (`src/sase/main/_init_onboarding_batch.py`): Currently visits enabled projects in flat inventory order, not parent-before-child topological order.
5. **Bob vault & `sase-bob` (`bob areas`, `bob-cli/src/native/areas/`, `sase-bob/src/bob_sase/{scan,visibility}.py`)**:
   - Live vault has 20 areas under `life.md` (which has no `type: "[[area]]"` — it is the vault root), including `dev` → `fleet`. `sase.md`, `bob.md`, and `sase_bob.md` are currently siblings under `dev.md`.
   - `bob areas` demonstrates a proven UX Bryan likes: `summary:` one-liners, colored tree display, and fail-closed machine-owned catalog regions (`Missing` / `Stale` / `Current` / `Damaged`).
   - `sase-bob/src/bob_sase/scan.py` walks `parent_chain` up to `life.md` (currently emitted as `kind: "note"`). Per `bob-cli-19x`, registering public `bugyi-life/life` before adding a vault-root skip in `bob-cli` + `sase-bob` would route unclaimed `mind` tasks to public `life`.

---

## 3. Critique of the Draft Plan & Explicit Requirement Adjustments

The core thesis — formalizing `area` and `project` repos with `sase init`-materialized inheritance, clear lineage, and generated hierarchy views — is **architecturally sound and fits SASE's existing idioms remarkably well**. However, six aspects of the draft brief need deliberate adjustment to avoid brittleness, privacy leaks, or OSS regressions.

### Summary of Justified Requirement Adjustments

| # | Draft Requirement / Note | Proposed Adjustment | Justification |
| --- | --- | --- | --- |
| **A1** | *"migrating what we now call sase managed repos to 'project repos' that **always** have either an area repo or another project repo as their 'parent repo'"* | Make `parent:` **optional in the `sase/sase.yml` schema** for both `area` and `project`. Add a user-config policy flag `hierarchy.require_parent_for_projects: true` (default `false`) enforced by `sase doctor` / `sase init`. | SASE is public open-source software; single-repo users must not be forced to create a dummy `area` repo. Root areas (`life`) also have no parent. A user-level policy knob gives Bryan strict enforcement across his machines with zero friction for standalone users or CI. |
| **A2** | *"The `is_sase_managed` field in `sase.yml` files with `repo_type: area\|project`"* | Replace `is_sase_managed` with `repo_type: area \| project` as the canonical management marker, **keeping `is_sase_managed: true` as a deprecated alias** (warning in `sase doctor` / `sase config layers`) during migration, and failing closed on conflicts (`is_sase_managed: false` + `repo_type: project`). | 20+ code paths, external repos, and older `sase` versions depend on `is_sase_managed`. Unmanaged repos that only declare `tools:` (`sase-core`, `sase-bob` today) omit `repo_type` entirely and stay unmanaged. |
| **A3** | *"have `sase init` copy memories in? Should we do the same thing for shared settings?"* | Materialize **both** memories and shared settings via `sase init`, **but materialize settings into a separate committed `sase/inherited.yml` file** (not inline into `sase/sase.yml`) from an explicit `shared:` block in ancestors, restricted to a **strict non-command allowlist**. | Runtime cross-repo config walks break CI, offline hosts, and `tui_perf.md`. Copying inline into `sase/sase.yml` destroys override-vs-inherited provenance and fights with human comments. `sase/inherited.yml` yields native `sase-core` layer provenance, clean child overrides, and airtight `local_config_command_trust`. |
| **A4** | *"share memories and memory webs across dev projects... Glossary and Decisions"* | Make sharing **strictly opt-in** (`inherit: none \| children \| descendants`), support **partial descriptor inheritance** (managed `<!-- sase:inherited -->` block inside `<web>.md` + `inherit_when: has_strands`) alongside **per-strand inheritance**, and enforce a **private-parent → public-child firewall**. | Bulk copying would leak parent-specific notes (`public_research_links.md`, `body_hub.md`), clobber `bob-cli`'s custom `decisions.md` scope prose, clutter tiny repos with 0-strand webs, and risk leaking private health/fleet notes into public repos. |
| **A5** | *"one clear, auto-generated parent/child roster in sase memory (a core memory?) and in the README... migrating most linked repos to 'child projects' (e.g. `sase-telegram`) and 'related projects' (e.g. `chezmoi`)"* | 1. Retire the word "roster" here → use **Project Map** in `sase/memory/sase.md` and **Ecosystem** / **Lineage** in `README.md`.<br>2. Show **1-hop local neighborhood only** (never the global forest).<br>3. Split `repos.linked` **three ways**: upward `parent:` (managed child projects), downward `repos.children` (unmanaged companion repos like `sase-telegram` & `sase-core`), and `repos.related` (cross-tree links like `fleet`→`roost` and user-global `chezmoi`).<br>4. Keep README injection **marker-driven & visibility-gated**. | "Roster" already names Memory Web strand catalogs. Global trees cause commit churn in every repo on any addition. Making `sase-telegram`/`sase-core` full managed projects would spawn ~35–40 pointless sidecar repos. `chezmoi` lives in `~/.config/sase/sase.yml` and must never leak into public project repos. Public READMEs must never accidentally expose private children. |
| **A6** | Implicit assumption that `sase-bob` becomes parent of `sase` and `bob-cli`, and `life` becomes root area | Support `sase-bob` as parent cleanly, **but make `<!-- sase:lineage -->` opt-in in `README.md`** and **gate `bugyi-life/life` registration on the `bob-cli-19x` vault-root routing fix**. | Architecturally, `sase-bob` is a bridge plugin that depends on `sase` and `bob-cli`; displaying `Part of dev › sase-bob › sase` at the top of `sase-org/sase`'s public GitHub README would confuse external contributors even though inheriting shared SASE+Bob decisions/glossary strands under the hood is genuinely useful. And registering `life` without skipping the vault root in `sase-bob` leaks `mind` tasks to a public repo. |

### Two Subtle Failure Modes Worth Calling Out Explicitly

1. **The "Red PR Storm" Trap in `sase validate` / CI**:
   Suppose Bryan edits a shared ADR rule in `dev` at 4:00 PM. At 4:01 PM, an unrelated coding agent in `sase` finishes a bugfix and runs `just check` (`sase validate`). If `sase validate` failed because `dev` is 1 commit ahead of `sase`'s inherited copy, **every in-flight agent across every child repo would immediately fail verification**.
   - **Fix**: Split validation cleanly:
     - `sase validate` (and CI) fails on **internal inconsistency** (e.g., `AGENTS.md` out of sync with `sase/memory/*`, malformed `sase/inherited.yml`, broken local links), and reports **parent-ahead inheritance staleness as a non-fatal Warning** (identical to `sase init skills --check`).
     - `sase init --check` and `sase doctor` surface parent-ahead drift as actionable sync work, resolved cleanly by `sase init --all` or `sase init -p <child>`.
2. **The "Partial-Machine Amnesia" Trap (`hypnos`)**:
   Bryan's MacBook only clones a subset of area repos. If `sase init` in `life` naively regenerated `life`'s child list solely from local checkouts present on that machine, running `sase init` on the Mac would **delete** `body`, `cash`, `job`, and `love` from `life/README.md` and `life/sase/memory/sase.md`!
   - **Fix**: Commit a machine-owned `sase/hierarchy.json` snapshot (like `sase/task_types.json`). When `sase init` runs in a parent repo, it updates records for children whose local checkouts ARE present (and prunes a child only when its local checkout explicitly declares a different parent, or when explicitly pruned via `sase project hierarchy prune`), while **preserving** recorded entries for children not cloned on the current machine.

---

## 4. Recommended Solution

### 4.1 Repo Identity & Hierarchy Schema (`sase/sase.yml`)

Introduce three cohesive top-level fields for project-local `sase/sase.yml` (ignored if placed in global/overlay config, enforced in `sase-core`):

```yaml
# Example: dev/sase/sase.yml (a public area repo under life)
repo_type: area
parent: gh:bugyi-life/life
summary: Software projects (SASE, Bob) and personal dev tooling.

shared:
  roles:
    worker:
      weight: 4
  repos:
    sidecar:
      custom:
        research:
          auto_sync: true
```

```yaml
# Example: sase/sase.yml (a public project repo under sase-bob)
repo_type: project
parent: gh:bobs-org/sase-bob
summary: Structured Agentic Software Engineering framework for coordinating coding agents.

# Child override of dev's shared weight would simply be:
# roles:
#   worker:
#     weight: 2

# Optional explicit opt-out of specific inherited items:
# inherit:
#   settings:
#     exclude: [roles.worker.weight]
#   memory:
#     exclude: [sase/memory/some_note.md]

repos:
  children:
    - name: sase-core
      repo: gh:sase-org/sase-core
      path: ../sase-core
      description: Shared Rust core backend for SASE domain behavior and cross-frontend APIs.
      auto_clone: true
      revision_pin: sase-core-revision.txt
    - name: sase-github
      repo: gh:sase-org/sase-github
      path: ../sase-github
      description: GitHub VCS and workspace provider plugin for repository, issue, and PR workflows.
    - name: sase-telegram
      repo: gh:sase-org/sase-telegram
      path: ../sase-telegram
      description: Telegram integration plugin for chat-driven SASE workflows and notifications.
    # ... sase-nvim, sase-research-artifacts, sase-listen
  sidecar:
    # unchanged
```

#### Domain Invariants (Enforced in `sase-core`)

1. **Management semantics**: `repo_type in {"area", "project"}` authorizes SASE management (`is_sase_managed` becomes a deprecated alias for `repo_type: project`). Omitting both leaves a repository unmanaged (so `sase-core` can keep `tools:` without SASE-managed memory or sidecars). Setting `is_sase_managed: false` alongside `repo_type: area|project` is a validation error.
2. **Valid parent edges**:
   - `area` → `null` (a root area, e.g., `life`) OR another `area` (e.g., `dev` → `life`, `fleet` → `dev`). An `area` **cannot** have a `project` as its parent.
   - `project` → `null` (standalone project), an `area` (e.g., `sase-bob` → `dev`), or another `project` (sub-project, e.g., `sase` → `sase-bob`).
3. **Acyclicity & depth cap**: Self-parenting and cycles (`A → B → A`) fail closed before init or config merge, naming the exact cycle. Maximum ancestor depth capped at 16.
4. **Canonical `parent:` ref format**: Uses the same provider ref grammar already accepted by `projects:` and `sase project add` (`gh:owner/repo`, `owner/repo` normalized to `gh:owner/repo`, or `git:<name>`). Never uses local display names or internal `gh_owner__repo` keys.
   - Local resolution maps a `parent:` ref to an enabled registered project by matching parsed provider `identity_key` (via existing `sase_core::project_onboarding` origin matching — so even if a local directory key is still `gh_bbugyi200__dev` with origin `bugyi-life/dev`, it resolves cleanly!).
5. **Optional strict-parent policy for Bryan**: User config supports:
   ```yaml
   hierarchy:
     require_parent_for_projects: true   # default: false
     root_areas: [gh:bugyi-life/life]    # optional: warns if an area doesn't terminate at a declared root
   ```
   Evaluated in `sase doctor` and `sase init` on Bryan's machines only — never in CI for standalone contributors.
6. **Onboarding CLI (`sase project add` / `create` / `init -M`)**:
   - `sase project add REF --setup [--type project|area] [--parent REF]` writes `repo_type: <type>` (and `parent: <ref>` if given) instead of `is_sase_managed: true`.
   - `sase init -M` writes `repo_type: project` (with optional `--type area` and `--parent REF`).

---

### 4.2 Settings Inheritance: `shared:` + Generated `sase/inherited.yml`

#### Why Materialized `sase/inherited.yml` Beats Every Alternative

| Criterion | Runtime Ancestor Walk | Inline Copy into `sase/sase.yml` | **Materialized `sase/inherited.yml` (Recommended)** |
| --- | --- | --- | --- |
| Works offline / in CI / on `hypnos` | **No** — missing parent silently changes effective config | Yes | **Yes** |
| Zero TUI / startup I/O regression (`tui_perf.md`) | **No** — cross-repo stat & YAML load on every config load | Yes | **Yes** (one small local file, skipped when absent) |
| Preserves child hand-authored comments & formatting | Yes | **No** — `sase init` mutates hand-edited YAML | **Yes** — `sase/sase.yml` is never rewritten by sync |
| Clear override vs inherited distinction | Yes | **No** — ambiguous once merged into one file | **Yes** — `local` overrides `inherited:<ancestor>` natively |
| `sase config layers` & TUI Config Center provenance | Complex | **Broken** — squashed into `local` | **Native** — each ancestor is its own `inherited:<project>` layer |
| `local_config_command_trust` safety | Risky | Risky | **Airtight** — non-command allowlist enforced on `shared:` & `inherited.yml` |
| Symmetry with memory inheritance | Asymmetric | Symmetric | **100% Symmetric** — same `sase init` sync, SHA pinning, and `--check` |

#### Exact File Format of `sase/inherited.yml`

Generated and owned exclusively by `sase init` (not created at all if no ancestor shares settings):

```yaml
# Generated by `sase init` from ancestor `shared:` settings — DO NOT EDIT DIRECTLY.
# To change a shared default, edit the source repo's `sase/sase.yml` and rerun `sase init`.
# To override a value for this project only, set it in `sase/sase.yml` (or exclude it under `inherit.settings.exclude`).
schema_version: 1
lineage:
  - project: dev
    repo: gh:bugyi-life/dev
    commit: 8f3a1c2d4e5b6a7c8d9e0f1a2b3c4d5e6f7a8b9c
    settings:
      roles:
        worker:
          weight: 4
      repos:
        sidecar:
          custom:
            research:
              auto_sync: true
```

#### Config Merge Stack & `roles` Precedence Fix (`sase-core`)

The merged config stack becomes seven deterministic layers (lowest → highest priority):

1. `default` — bundled `default_config.yml`
2. `plugin:*` — installed plugin defaults
3. `user` — `~/.config/sase/sase.yml` (`list_strategy: replace`)
4. `overlay:*` — `~/.config/sase/sase_*.yml` (ordinary + selected machine overlay)
5. `inherited:<ancestor>` — one sub-layer per entry in `sase/inherited.yml`'s `lineage:` list (root → ... → direct parent), filtered by `inherit.settings.exclude` in child's `sase/sase.yml`
6. `local:shared` — this repo's own `sase/sase.yml` `shared:` block (so a parent writes `shared: { roles: { worker: { weight: 4 } } }` **once** and gets it for itself too!)
7. `local` — this repo's own `sase/sase.yml` top-level keys (minus `shared:` and hierarchy metadata)

**Critical `sase-core` fix for `roles` (`crates/sase_core/src/config/merge.rs`)**:
Today `role_priority` puts `user`/`overlay` above `local` so per-machine capacity caps win. With `inherited` and `local:shared` layers, update `role_priority` to:

| Layer kind | `role_priority` | Ordering within tier |
| --- | :---: | --- |
| `user`, `overlay` | `3` | Existing order (user/machine overrides always win for `roles`) |
| `local` | `2` | Child's own `sase/sase.yml` top-level `roles` beats parent! |
| `local_shared` | `1` | Parent's own `shared.roles` beats grandparent! |
| `inherited` | `1` | Root → grandparent → parent order (nearest ancestor wins) |
| `builtin`, `plugin` | `0` | Shipped defaults |

Trace Bryan's concrete example through this table:
- `default`: `roles.worker.weight: 2` (priority `0`)
- `user` (`~/.config/sase/sase.yml`): `roles.worker.capacity: 0.75x` (priority `3`, does not set `weight`)
- `inherited:dev` (from `dev`'s `shared:`): `roles.worker.weight: 4` (priority `1`)
- In `sase` (no local weight): effective `roles.worker` = `{ weight: 4, capacity: 0.75x }` (`weight` provenance = `inherited:dev`!).
- In `roost` (sets `roles: { worker: { weight: 2 } }` in `roost/sase/sase.yml`): effective `roles.worker` = `{ weight: 2, capacity: 0.75x }` (`weight` provenance = `local`, overriding `inherited:dev`!).
- On `hypnos` (if `sase_hypnos.yml` sets `roles: { worker: { weight: 1 } }`): effective `roles.worker.weight` = `1` (`overlay:sase_hypnos.yml` still wins!).

#### Strict Non-Command Inheritable Allowlist (Security Boundary)

Per `local_config_command_trust` (`sase-core/crates/sase_core/src/config/trust.rs`), **executable or identity-bearing keys are never inheritable**, statically rejected both when authored under `shared:` in a parent and when read from `sase/inherited.yml` in a child:

- **Explicitly ALLOWED in `shared:` (v1 allowlist, tagged `"inheritable": true` in `sase.schema.json` and mirrored in `sase-core`)**:
  - `roles` (`weight`, `capacity`, `description`)
  - `repos.sidecar.builtin.<role>` and `repos.sidecar.custom.<role>` policy fields (`auto_clone`, `auto_sync`, `ref`, `description` — **never** `repo` pin or relaxing `visibility: private` → `public`!)
  - `bead.task_types` (keyed by `task_type`, merged by identity so children can inherit shared custom task types or override one by name!)
  - `plugins.required` (merged by package name, highest version spec or child wins)
  - `autonomy`, `escalation`, `monitor`, `markdown`, `vcs_provider.use_project_pr_prefix`, `external_mirror`, `default_linked_repos`, `max_agent_pipe_chain`
- **Explicitly FORBIDDEN in `shared:` (hard error in `sase doctor` / `sase init` / config load)**:
  - **Command-bearing / trust-gated**: `tools`, `commit_hooks`, `file_hooks`, `macros`, `macro_aliases`, `vcs_provider.default_hooks`, `axe`, `procs`, `service`
  - **Machine / user / identity**: `id`, `machine_name`, `projects`, `dispatch`, `use_chezmoi`, `telegram`, `mobile_gateway`, `llm_provider`, `ace`, `feature_flags`
  - **Repo-local identity**: `repo_type`, `parent`, `summary`, `is_sase_managed`, `shared`, `inherit`, `memory.h1_title`, `repos.linked`, `repos.children`, `repos.related`

#### Uniform Override & Opt-Out Mechanism (All Inheritable Fields)

1. **Scalars & nested dicts**: Simply declare the overriding value in the child's `sase/sase.yml`.
2. **Resetting to default / dropping an inherited key or keyed entry**: Declare `inherit.settings.exclude` in child's `sase/sase.yml`:
   ```yaml
   inherit:
     settings:
       exclude:
         - roles.worker.weight
         - repos.sidecar.custom.research.auto_sync
   ```
   `sase-core` strips excluded paths from `inherited:*` layers before merging, so the field cleanly reverts to `user`/`overlay`/`default` — working identically for scalars, dicts, keyed maps (`bead.task_types.<name>`), and lists (`plugins.required`).

---

### 4.3 Memory & Memory-Web Inheritance With Unmistakable Lineage

#### Opt-In Sharing Frontmatter (Authoring Side)

Nothing is inherited unless explicitly marked by its author in the parent repo. Three values on any flat note, web descriptor, or strand:

- `inherit: none` (default when omitted) — local to this repo only.
- `inherit: children` — copied to direct children only.
- `inherit: descendants` — copied transitively to all descendants (e.g., `dev` → `sase-bob` → `sase` and `bob-cli`).

For **memory web descriptors** (`web: true`), add one optional companion key:
- `inherit_when: has_strands | always` (default `has_strands`): a child materializes the inherited web descriptor only if it has at least one local or inherited strand in that web (preventing empty 0-strand `decisions`/`glossary` webs from cluttering tiny repos like `roost`!). Also allow a parent web descriptor with `inherit: children|descendants` and 0 local strands (template-only descriptor in `dev`) to pass `validate_memory_webs` without requiring an empty strand directory or rendering a 0-strand section in `dev`'s own `AGENTS.md`.

#### How Each Memory Kind Flows & Preserves Child Customizations

1. **Flat notes (`type: core` or `type: reference`)**:
   - Copied as `sase/memory/<name>.md` into eligible children with an injected `inherited_from:` frontmatter block (and the `inherit:` key stripped or retained only for transitive forwarding — specifically, `sase init` tracks forwarding from `inherited_from.mode: descendants` so transitive copies never look locally authored!).
   - Generated notes (`sase.md`, `sase_artifacts.md`, `sase_beads.md`, `sase_sizes.md`, `task_types.md`, `README.md`) are **never** inheritable; each managed repo generates its own.
2. **Memory web descriptors (`sase/memory/<web>.md`)**:
   - Solves the real `bob-cli` vs `sase` case we observed: `dev/sase/memory/decisions.md` defines the shared ADR policy rules and default frontmatter (`roster: list`, `roster_loading: on_demand`, `roster_read_when`), while `bob-cli/sase/memory/decisions.md` retains its own project-specific intro paragraph (*"spanning bob-cli, bob-plugins, Bob Mac Capture, and the Bob vault..."*) and custom `description` / `roster_read_when` overrides!
   - When a child already has (or later customizes) a descriptor for an inherited web, `sase init` merges **unset frontmatter keys** from the inherited descriptor and synchronizes a marked managed region inside the body:
     ```markdown
     <!-- sase:inherited from="dev" path="sase/memory/decisions.md" commit="8f3a1c2d" -->
     A decision record is not a design doc or a subsystem overview — those go stale
     as the code changes underneath them. A record is immutable once accepted...
     <!-- /sase:inherited -->
     ```
     Child-authored prose outside that marker (and outside `<!-- sase:strands -->`) is preserved untouched. If the child has no local descriptor yet, `sase init` creates one pre-populated with `inherited_descriptor_from:` and both marker regions.
3. **Individual memory strands (`sase/memory/<web>/<slug>.md`)**:
   - Strands marked `inherit: children|descendants` in `sase-bob` (e.g., `sase/memory/decisions/bob-owns-the-vault.md`, `sase/memory/glossary/agent-card.md`) are copied into `sase/memory/<web>/<slug>.md` in `sase` and `bob-cli`, sitting side-by-side with each child's locally authored strands!
   - **Collision rules (fail-closed)**:
     - Two ancestors sharing the same `<web>/<slug>`: nearest ancestor wins (logged).
     - Child has a locally authored strand with the same `<slug>` or colliding keyword/alias as an inherited strand: `sase init` **fails closed** with an actionable error naming both files, unless the child strand sets `override_inherited: true` or excludes the slug via `inherit.memory.exclude` in `sase/sase.yml`.
   - **Cross-link validation in parent**: When validating a parent repo, `sase memory init` / `sase doctor` checks every `inherit: children|descendants` note and strand:
     - An `![[target]]` inline embed pointing to a **non-inherited** local note/strand is a **blocker** (it would break in children).
     - A `[[target]]` reference link pointing to a non-inherited local note/strand is a **warning** (or authors can write a cross-project reference explicitly).

#### Exact Lineage Schema (`inherited_from:`) & Surfacing Across SASE

Every copied flat note and copied strand carries a canonical `inherited_from:` frontmatter mapping:

```yaml
---
keyword: Agent Card
aliases:
  - card
summary: The Obsidian property card that renders a live or finished SASE agent on a Bob task.
inherited_from:
  project: sase-bob
  repo: gh:bobs-org/sase-bob
  path: sase/memory/glossary/agent-card.md
  commit: 54071b5e9a1c2d3f4a5b6c7d8e9f0a1b2c3d4e5f
  via:
    - sase-bob
  mode: descendants
  sha256: 9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08
---
```

Lineage is visible **everywhere a human or agent looks**:

| Surface | How Lineage Appears |
| --- | --- |
| **On disk (GitHub / `$EDITOR`)** | `inherited_from:` block at top of frontmatter (for notes/strands) and `<!-- sase:inherited from="dev" ... -->` marker (for web descriptors). |
| **`sase memory read` / `show`** | Provenance line under title: `*Requested · project · inherited from sase-bob@54071b5 (via sase init)*` (plus `inherited_from` object in `-f json`). |
| **Web roster (`AGENTS.md` / `roster:<web>`)** | Subtle origin tag on inherited strands: `14. **Agent Card** (`agent-card`) _[from sase-bob]_ — ...` (compact, zero noise on local strands). |
| **`sase memory list` & `sase/memory/README.md`** | `Origin` column (`local` vs `inherited: sase-bob@54071b5`), with clear note explaining that `sase init` copied it and where the canonical source lives. |
| **TUI Memory Panel** | Muted `↳ sase-bob` badge on rail rows; pressing `o` warns/offers to open the canonical source in `sase-bob` instead of editing the copy. |
| **`/sase_memory_write` skill** | Detects `inherited_from:` and refuses in-place edits in children, directing the agent to edit the canonical source via `sase repo open <origin>` or explicitly detach/override. |

#### Safety Guards (Reliability)

1. **Hash-verified local-edit protection**: `inherited_from.sha256` hashes the canonical copied content (excluding the `sha256` field itself). On re-sync:
   - Current content matches `sha256` → unmodified inherited copy; `sase init` updates it cleanly (or deletes it if the parent removed/unshared it).
   - Current content differs from `sha256` → **refuse to clobber**! Report exact diff and offer three clear paths: (a) move edit to parent and revert child copy, (b) add `override_inherited: true` to detach, or (c) `sase init --force-inherited` to reset to parent.
2. **Commit-before-inherit guard**: Borrowing `sase skill init`'s source-integrity discipline (`docs/reference/agents/initialization.md`), `sase init` reads inherited memories and `shared:` settings from the parent's **committed `HEAD`** (warning/refusing if the parent has uncommitted edits to shared files, with `--allow-dirty` only as an explicit escape hatch). Every stamped `commit:` SHA is guaranteed truthful.
3. **Private-to-public firewall (Fail-Closed)**:
   - Public parent → public child: **allowed**.
   - Public parent → private child (e.g., `dev` → `fleet`): **allowed**.
   - Private parent → private child (e.g., `job` → `interview`): **allowed**.
   - Private (or unknown-visibility) parent → public child: **REFUSED**! Neither memories nor `shared:` settings ever copy across a private → public boundary.
4. **Offline CI determinism**: `sase init memory --check` in CI validates committed files (including `inherited_from` schema, web rosters, `AGENTS.md`, `CLAUDE.md`) completely offline without needing any parent repo cloned. Only when the parent's local checkout exists does `--check` compare against parent `HEAD` — and `sase validate` reports parent-ahead drift as a **non-fatal Warning**, while `sase init --check` / `sase doctor` flag it as actionable sync drift.

---

### 4.4 Migrating `repos.linked`: The Three-Way Taxonomy

Today `repos.linked` conflates three distinct concepts. Splitting them cleanly eliminates ambiguity without forcing sidecar bloat onto lightweight companion repos:

| Relationship | Where Declared | Sidecars / Own `sase/memory/`? | Examples in Bryan's Ecosystem |
| --- | --- | --- | --- |
| **1. Managed Child Project** | Child's own `sase/sase.yml`: `repo_type: area\|project` + `parent: gh:<owner>/<repo>` + `summary: ...` (snapshotted into parent's `sase/hierarchy.json` by `sase init`) | Yes (full SASE project with its own `+tag`, beads, plans, memory) | `life` → `{dev, body, cash, gtd, job, love}`; `dev` → `{sase-bob, fleet, roost, snipstop, actstat}`; `sase-bob` → `{sase, bob-cli}` |
| **2. Unmanaged Companion Child Repo** | Parent's `sase/sase.yml`: `repos.children:` (keeps `name`, `repo`, `path`, `description`, `auto_clone`, `revision_pin`) | **No** (stays lightweight — 0 sidecars, optional plain `AGENTS.md` / `tools:`) | `sase` → `{sase-core, sase-github, sase-telegram, sase-nvim, sase-research-artifacts, sase-listen}`; `bob-cli` → `{bob-plugins, bob-mac-capture}` |
| **3. Related Repo (Non-Hierarchical)** | Project-local `repos.related:` (cross-tree link) OR user-global `~/.config/sase/sase.yml` `repos.related:` (personal/machine-wide) | Independent (may be another SASE project or plain repo) | `fleet` → `{nut, roost}` (project-local); `~/.config/sase/sase.yml` → `{chezmoi}` (user-global — stays in home memory, never committed into public repos!) |

#### Key Operational Details

- **Backward compatibility**: `repos.linked` remains accepted as a deprecated alias (mapped into `repos.related` with a non-fatal migration notice in `sase doctor` / `sase config layers`), mirroring how `linked_repos` / `sibling_repos` were migrated to `repos.linked`.
- **Automatic `/sase_repo` availability**: Both managed children (when locally registered or via `gh:` ref), `repos.children`, `parent`, and `repos.related` are first-class targets for `sase repo open <name>` and `sase repo list`!
- **Parent-side overrides for managed children**: If a parent wants a managed child to have `auto_clone: true`, `revision_pin:`, a custom description in the parent's README, or `expose_in_public_parent: true` (e.g., `dev` intentionally naming private `fleet` with a `🔒 private` badge), the parent can optionally add an override entry under `repos.children` matching the child's `repo:` ref.
- **`sase-bob` under `sase`**: Once `sase` sets `parent: gh:bobs-org/sase-bob`, `sase-bob` disappears from `sase`'s `repos.linked` — it now appears automatically in `sase`'s **Parent** slot in `sase/memory/sase.md` and opens cleanly via `sase repo open sase-bob`!
- **Committed `sase/hierarchy.json` snapshot**: Maintained by `sase init` (just like `sase/task_types.json`), storing resolved parent metadata (`name`, `repo`, `summary`, `visibility`) and resolved managed + companion children (`name`, `repo`, `kind: area|project|companion`, `tag`, `summary`, `visibility`, `expose_in_public_parent`). Preserves entries for uncloned children on partial machines (`hypnos`) and keeps CI 100% deterministic offline.

---

### 4.5 Beautiful, Intuitive Human & Agent Surfaces

#### A. Terminology Decision (Retiring "Roster" Here)

- **Do NOT call it a "roster"** — `roster` is already an established SASE term for a Memory Web's strand list (`roster:decisions`, `roster_loading: on_demand`).
- Use three complementary, self-explanatory names:
  1. **Lineage**: the upward breadcrumb chain (`life › dev › sase-bob › sase`) and the `inherited_from:` provenance of copied memories/settings.
  2. **Project Map** (in `sase/memory/sase.md`): the agent-facing structured map of this repo's type, lineage, parent, direct children, related repos, and sidecars.
  3. **Ecosystem** (in `README.md`): the human-facing GitHub section showing parent lineage, child projects/companion repos, sidecar badges, and related repos.

#### B. Agent-Facing Memory Surface: Upgraded `sase/memory/sase.md` (Core Memory)

Instead of adding a second core memory file, upgrade the existing `## Repositories` section of `sase/memory/sase.md` (`priority: 10`) into **`## Project Map`**, scoped strictly to the **1-hop local neighborhood** (compact lineage line + parent + direct children + project-local related repos + non-hidden sidecars):

```markdown
## Project Map

- **Repo type:** `area` · **Lineage:** `life` › **`dev`**
- **Parent:** `life` (`+life`) — Root hub for Bryan's life areas.

**Child projects & areas** (open with `/sase_repo`; delegate work to a child `+project` when scoped there):
- `sase-bob` (`+sase-bob`, `project`): Bob↔SASE bridge plugin and shared SASE+Bob contracts.
- `fleet` (`+fleet`, `area`, _private_): Host config, monitoring, and private operational work.
- `roost` (`+roost`, `project`): Bounded closed-lid awake sessions for macOS.
- `snipstop` (`+snipstop`, `project`): Shared text-snippet engine.
- `actstat` (`+actstat`, `project`): Activity statistics tooling.

**Sidecar repositories** (use `sase artifact read` or `/sase_repo`):
- `dev--research`: Durable SASE research reports and generated media.
```

Look at what this buys with **essentially zero extra tokens** compared to today's `## Repositories` section:
1. Gives agents immediate spatial awareness (is this an `area` or `project`? what is its parent? which repos are children vs related vs sidecars?).
2. On `repo_type: area`, naturally carries child `+project` tags — directly enabling the blocked follow-up task (`Area sase agents should be instructed to assign a child '+project' to their worker agents?!`).
3. Never bloats every agent's context with unrelated branches (`body`, `cash`, `love` never appear in `sase`'s `AGENTS.md`).
4. Respects the **visibility gate**: in a public repo like `dev`, private children (`fleet`) are emitted only if explicitly opted in with `expose_in_public_parent: true` (and marked `_private_`), never leaked by default!

#### C. Human-Facing `README.md`: Beautiful, Marker-Driven, Tailored by Repo Type

`sase init` **never** invades or rewrites prose in a hand-crafted `README.md`. Instead, authors place one or both opt-in HTML comment markers wherever they look best in their `README.md` (mirroring `<!-- sase:strands -->` and `bob areas sync`):

1. **Optional top strip (`<!-- sase:lineage --> ... <!-- /sase:lineage -->`)** — ideal right beneath the H1 / badges row on area repos and repos that want to show their parent & public sidecar badges (directly supporting `linked-sidecar-repo-badges.md`!):

   ```markdown
   <!-- sase:lineage -->
   > **Area:** [life](https://github.com/bugyi-life/life) › **dev** ·
   > [![dev--beads](https://img.shields.io/badge/sase--beads-dev--beads-3b82f6?style=flat-square)](https://github.com/bugyi-life/dev--beads)
   > [![dev--plans](https://img.shields.io/badge/sase--plans-dev--plans-3b82f6?style=flat-square)](https://github.com/bugyi-life/dev--plans)
   > [![dev--research](https://img.shields.io/badge/sase--research-dev--research-3b82f6?style=flat-square)](https://github.com/bugyi-life/dev--research)
   <!-- /sase:lineage -->
   ```

   *(Only verified-public sidecars get public badges; `agents`, `attachments`, `attachments-private`, and private sidecars are never badged on public READMEs. Product repos like `sase` or `roost` can omit `<!-- sase:lineage -->` or pass `readme.lineage.show_parent: false` so only sidecar badges appear without exposing Bryan's personal `life › dev` tree!)*

2. **Main table (`<!-- sase:ecosystem --> ... <!-- /sase:ecosystem -->`)** — tailored cleanly to `area` vs `project`:

   **For an Area repo (`dev/README.md`)**:
   ```markdown
   ## Ecosystem

   <!-- sase:ecosystem -->
   ### Sub-areas

   | Area | Tag | Purpose |
   | --- | --- | --- |
   | [fleet](https://github.com/bugyi-life/fleet) `🔒 private` | `+fleet` | Host config, monitoring, alerts, and private operational work. |

   ### Projects

   | Project | Tag | Purpose |
   | --- | --- | --- |
   | [sase-bob](https://github.com/bobs-org/sase-bob) | `+sase-bob` | SASE↔Bob agent loop plugin and shared SASE+Bob contracts. |
   | [roost](https://github.com/bbugyi200/roost) | `+roost` | Bounded closed-lid awake sessions for macOS. |
   | [snipstop](https://github.com/bbugyi200/snipstop) | `+snipstop` | Shared text-snippet engine and host profiles. |
   | [actstat](https://github.com/bbugyi200/actstat) | `+actstat` | Activity statistics tooling. |
   <!-- /sase:ecosystem -->
   ```

   **For a Project repo with companion children (`sase/README.md` or `bob-cli/README.md`)**:
   ```markdown
   ## Ecosystem

   <!-- sase:ecosystem -->
   | Repository | Role | Purpose |
   | --- | --- | --- |
   | [sase-core](https://github.com/sase-org/sase-core) | companion · pinned | Shared Rust core backend for SASE domain behavior and cross-frontend APIs. |
   | [sase-github](https://github.com/sase-org/sase-github) | companion | GitHub VCS and workspace provider plugin for repository, issue, and PR workflows. |
   | [sase-telegram](https://github.com/sase-org/sase-telegram) | companion | Telegram integration plugin for chat-driven SASE workflows and notifications. |
   | [sase-nvim](https://github.com/sase-org/sase-nvim) | companion | Neovim integration plugin for SASE syntax, completion, and editor support. |
   | [sase-research-artifacts](https://github.com/sase-org/sase-research-artifacts) | companion | Artifact-reference plugin providing `@research` and `#research*` macros. |
   | [sase-listen](https://github.com/sase-org/sase-listen) | companion | Standalone text-to-speech CLI for chaptered audio editions. |
   <!-- /sase:ecosystem -->
   ```

   - **Fail-closed damaged-marker handling** (borrowed from `bob areas sync`): unbalanced or duplicated `<!-- sase:ecosystem -->` markers fail closed with the exact line number instead of corrupting `README.md`.
   - **Fail-closed visibility**: on any public repo, a child with `private` or `unknown` visibility is **excluded** from `README.md` unless explicitly opted into `expose_in_public_parent: true` (and even then renders only its name, `🔒 private` chip, and public summary — never internal links).

#### D. CLI Discovery UX: `sase project tree`

Borrow the crisp visual polish of `bob areas` using SASE's existing per-project `accent` colors (`sase project list --json`):

```text
Projects · 14 registered · 8 companion repos
● life (area, 🌐) — Root hub for Bryan's life areas.
├─ ● body (area, 🔒) — Health and self-care.
├─ ● cash (area, 🔒) — Money, purchases, and paperwork.
├─ ● dev (area, 🌐) — Software projects (SASE, Bob) and dev tooling.  [shares: roles.worker.weight=4, 2 webs]
│  ├─ ● fleet (area, 🔒) — Host config, monitoring, and private ops.  ✓ synced  (related: nut, roost)
│  ├─ ● sase-bob (project, 🌐) — Bob↔SASE bridge & shared contracts.  ✓ synced  [shares: 3 decisions, 4 terms]
│  │  ├─ ● bob-cli (project, 🌐) — GTD vault CLI.  ↻ behind sase-bob@54071b5
│  │  │  ├─ ○ bob-plugins (companion)
│  │  │  └─ ○ bob-mac-capture (companion)
│  │  └─ ● sase (project, 🌐) — Agent coordination framework.  ✓ synced
│  │     ├─ ○ sase-core (companion, auto_clone, pinned)
│  │     ├─ ○ sase-github (companion)
│  │     └─ … (+4 companions)
│  ├─ ● roost (project, 🌐) — Bounded closed-lid awake sessions.  [overrides: roles.worker.weight=2]
│  ├─ ● snipstop (project, 🌐) — Shared snippet engine.  ✓ synced
│  └─ ● actstat (project, 🌐) — Activity stats.  ✓ synced
├─ ● gtd (area, 🔒) — Running Bryan's GTD practice.
├─ ● job (area, 🔒) — Job search and interview prep.
└─ ● love (area, 🔒) — Family and relationships.
```

Supports `sase project tree [--json] [--branch <project>] [--show-inherited]`!

---

### 4.6 Multi-Project Sync Ordering & Cross-Repo Boundaries

#### 1. Topological `sase init --all` (and Branch Sync!)

Today `sase init --all` visits enabled projects in flat alphabetical order — which would sync `bob-cli` *before* `dev` and `sase-bob`!
- **`sase-core`** computes the topological order (roots first, then parents, then children; alphabetical tie-break within each depth).
- Add **`sase init --branch <project>`** (or `sase init -p dev --descendants`) so after updating a shared note or setting in `dev` or `sase-bob`, Bryan can sync just that subtree in one command (`dev` → `sase-bob` → `sase` & `bob-cli`)!
- Add a clean `sase project add --branch gh:bugyi-life/dev` follow-up option (or `sase project list -s not-set-up` showing hierarchy) for bootstrapping a new machine from a root area.

#### 2. `sase-core` vs `sase` (Python) Boundary (`decisions:rust-core-required`)

| Owned by `sase-core` (Rust + PyO3 `sase_core_rs`) | Owned by `sase` (Python) |
| --- | --- |
| `project_hierarchy` module: `repo_type` + `is_sase_managed` parsing/conflict rules, parent-graph construction, cycle/area-parent/depth validation, topological sort for `init --all`, and inheritable-key allowlist enforcement | Filesystem I/O: reading parent `HEAD` via `git show` / clean checkout reads, writing `sase/inherited.yml`, `sase/hierarchy.json`, copied memory files, `AGENTS.md`, and `README.md` markers |
| `config::merge` & `config::provenance`: `inherited` and `local_shared` layer kinds, updated `role_priority`, `inherit.settings.exclude` filtering | `sase init` planner/runner orchestration (`init_memory`, `init_hierarchy` / `repo_init`), `--branch`, `--force-inherited`, interactive prompts |
| `project_onboarding::plan`: `repo_type` write step (`project` or `area`) replacing `is_sase_managed` | Rich rendering (`sase project tree`, `sase memory list/show/read` lineage tags, TUI Memory Panel & Config Center display) |
| Pure Markdown/frontmatter lineage digest helpers & visibility-gating policy (`private → public` refusal) | GitHub visibility probing (reusing existing provider hooks + `sase doctor` checks) |

Remember: per `AGENTS.md` §1.3, ratchet `sase-core-revision.txt` in `sase` once the `sase-core` bindings land.

#### 3. `sase-bob` & `bob-cli` Integration

- **`bob-cli`**: Keeps **zero SASE coupling**. Only needs the already-planned `bob-cli-19x` prerequisite (`kind: "root"` on the vault root entry in `bob agents requests -f json`) before `bugyi-life/life` is registered in SASE.
- **`sase-bob`**:
  1. **Prerequisite before registering `life`**: Skip `kind == "root"` in `route_request` (`src/bob_sase/scan.py`) so unclaimed `mind` tasks never route to public `bugyi-life/life`.
  2. **Decode `repo_type` and `parent` from `sase project list --json`** in `src/bob_sase/sase_client.py`.
  3. **Two-tree drift check in `sase bob doctor`**: For every enabled SASE project that maps to a Bob note, check whether its SASE `parent:` agrees with its nearest SASE-mapped ancestor in Bob's `parent_chain`, and emit a clear non-fatal **warning** when they disagree (e.g., reminding Bryan when `sase.md` and `bob.md` haven't yet been re-parented under `sase_bob.md`, or vice versa).
  4. **Unblocks area-agent delegation**: Because `SaseProject.repo_type` is now `"area"` or `"project"`, the follow-up task (*"Area sase agents should be instructed to assign a child '+project' to their worker agents?!"*) has an authoritative, machine-readable signal from SASE without guessing from note names.

---

## 5. Alternatives Considered & Rejected

| Alternative | Why Rejected |
| --- | --- |
| **Runtime inheritance lookup for memories & settings at launch time** | Breaks `decisions:readable-agents-md` (committed `AGENTS.md` becomes incomplete on GitHub and in `agy`), breaks offline CI (`sase validate` runs without parent repos), degrades partial machines (`hypnos`), violates `tui_perf.md` (cross-repo I/O on config load), and hides parent changes from `sase memory history`. |
| **Copying inherited settings directly into child's `sase/sase.yml`** | Destroys the distinction between inherited defaults and intentional child overrides, fights with human YAML comments/formatting, breaks `sase config layers` / Config Center per-layer provenance, and mixes machine-owned lines into hand-edited config. |
| **Three-value `repo_type: area \| project \| sub-project` (or `root \| area \| project`)** | Encodes tree depth into a type enum, forcing edits whenever a repo is re-parented. Two values (`area \| project`) plus optional `parent:` express roots, sub-areas, projects, and sub-projects cleanly by recursion. |
| **Migrating every `repos.linked` plugin (`sase-telegram`, `sase-core`, `bob-plugins`) to full managed `repo_type: project` repos** | Forces 35–40 unnecessary sidecar GitHub repos (`--plans`, `--beads`, `--agents`, `--research`, `--attachments-private`) onto tiny plugins that deliberately have no sidecars or `sase/memory/`. `repos.children` keeps them lightweight while giving them first-class child status in the Project Map and README Ecosystem. |
| **Rendering the full global project forest in every repo's `AGENTS.md` and `README.md`** | Causes O(N) commit churn across every repo whenever any unrelated project is added/renamed, bloats agent token budgets with irrelevant areas, and multiplies private-to-public leakage surfaces. A 1-hop neighborhood + 1-line lineage breadcrumb touches at most 2 repos on any change. |
| **Making `parent:` required in the schema for all `project` repos** | Hostile to public open-source SASE users who only have one repo, and breaks standalone tests/CI. Optional in schema + opt-in user policy `hierarchy.require_parent_for_projects: true` gives Bryan identical safety with zero OSS penalty. |
| **Inheriting command-bearing config (`commit_hooks`, `tools`, `default_hooks`)** | Violates SASE's per-project `local_config_command_trust` security contract and `PROJECT_ONLY_TOP_LEVEL_KEYS`. Commands must always be explicitly authored and reviewed per repository. |

---

## 6. Recommended Phased Implementation & Rollout Plan

Each phase leaves the tree green, ships independently, and delivers immediate value without a risky big-bang cutover:

### Phase 1: Core Model & Schema (`sase-core` + `sase`)
1. Add `project_hierarchy` module in `sase-core` (`repo_type: area | project`, `parent`, `summary`, `is_sase_managed` compatibility alias, conflict/cycle/area-parent validation, topological sort, inheritable-key allowlist).
2. Extend `sase_core::config` (`merge.rs`, `provenance.rs`) with `inherited` and `local_shared` layer kinds, updated `role_priority`, and `inherit.settings.exclude`.
3. Update `sase_core::project_onboarding` to write `repo_type: project` (or `area`) instead of `is_sase_managed: true`.
4. Ratchet `sase-core-revision.txt` in `sase`; update `project_management.py`, `sase.schema.json`, `sase project list/show --json`, `sase config layers`, `sase doctor`, and `sase project tree`.

### Phase 2: Materialized Settings (`shared:` → `sase/inherited.yml`) & Topological `sase init`
1. Wire `sase/inherited.yml` generation and `--check` drift into `sase init` (reading from clean parent `HEAD`, enforcing private → public firewall and non-command allowlist).
2. Update `sase init --all` to traverse in topological order (parents before children) and add `sase init --branch <project>`.
3. Wire `sase/inherited.yml` into `sase.config.loading` so `sase config layers`, `sase config show`, and TUI Config Center display `inherited:<ancestor>` provenance natively.
4. Make `sase validate` treat parent-ahead staleness as a non-fatal warning while failing on internal inconsistency.

### Phase 3: Materialized Memory & Web Inheritance With Lineage
1. Add `inherit: none | children | descendants`, `inherit_when: has_strands | always`, `override_inherited: true`, and `inherited_from:` support across `sase.memory.notes`, `sase.memory.web`, and `sase.main.init_memory`.
2. Support template-only parent web descriptors (`inherit_when: has_strands`), `<!-- sase:inherited ... -->` managed blocks inside web descriptors, per-strand copying with collision checks, and parent cross-link validation.
3. Surface lineage in `sase memory read`/`show`, web rosters, `sase memory list`, `sase/memory/README.md`, TUI Memory Panel, and `/sase_memory_write` edit guard.

### Phase 4: Three-Way `repos.linked` Migration, Project Map & Beautiful READMEs
1. Add `repos.children` and `repos.related` (with `repos.linked` deprecated alias), committed `sase/hierarchy.json` snapshot (preserving uncloned children), and visibility-gated resolution.
2. Upgrade `sase/memory/sase.md` `## Repositories` → `## Project Map`.
3. Add marker-driven `README.md` synchronization (`<!-- sase:lineage -->` with public sidecar badges + `<!-- sase:ecosystem -->` tailored to `area` vs `project`), with fail-closed damaged-marker detection.

### Phase 5: `sase-bob` Bridge & Bryan's Live Repo Migration
1. **Prerequisite**: Land `bob-cli-19x`'s vault-root skip (`kind: "root"` in `bob-cli` + skip in `sase-bob`'s `route_request`).
2. Update `sase-bob` to parse `repo_type`/`parent` from `sase project list --json` and add the two-tree drift warning to `sase bob doctor`.
3. Migrate Bryan's repositories in topological order:
   - Register `bugyi-life/life` (`repo_type: area`, `parent: null`).
   - Migrate `dev`, `body`, `cash`, `gtd`, `job`, `love` (`repo_type: area`, `parent: gh:bugyi-life/life`), moving `dev`'s `roles.worker.weight: 4` and `research.auto_sync: true` into `dev`'s `shared:` block and adding shared `decisions.md` + `glossary.md` descriptors in `dev`.
   - Migrate `fleet` (`repo_type: area`, `parent: gh:bugyi-life/dev`, `repos.related: [nut, roost]`).
   - Promote `sase-bob` (`repo_type: project`, `parent: gh:bugyi-life/dev`) and author shared SASE+Bob decisions/glossary strands with `inherit: descendants`.
   - Migrate `sase` and `bob-cli` (`repo_type: project`, `parent: gh:bobs-org/sase-bob`), removing duplicated `roles.worker.weight: 4`, converting plugin `repos.linked` → `repos.children`, and removing `sase-bob` from `sase`'s `repos.linked`.
   - Migrate `roost`, `snipstop`, `actstat` (`repo_type: project`, `parent: gh:bugyi-life/dev`, with `roost` explicitly overriding `roles.worker.weight` if desired) and user `~/.config/sase/sase.yml` (`chezmoi` → `repos.related`, `hierarchy.require_parent_for_projects: true`).
   - Run `sase init --all --yes` and verify `sase project tree`, `sase doctor`, and `sase bob doctor` are all green.

### Open Questions for Bryan to Confirm Before Planning

1. **Public README lineage for `sase` & `bob-cli`**: If `sase-bob` becomes the parent of `sase` and `bob-cli`, should `sase/README.md` and `bob-cli/README.md` omit `<!-- sase:lineage -->` (or hide the personal `life › dev › sase-bob` parent breadcrumb) while keeping `<!-- sase:ecosystem -->` focused on their own plugins/companions? *(Recommended: yes — keep public OSS product READMEs focused on their own ecosystem, while `dev/README.md` and `sase-bob/README.md` show the full visible hierarchy.)*
2. **Allowlist scope for `shared:` settings in v1**: Does the initial non-command allowlist (`roles`, safe `repos.sidecar` defaults, `bead.task_types`, `plugins.required`, `autonomy`, `escalation`, `monitor`, `markdown`, `vcs_provider.use_project_pr_prefix`, `external_mirror`) cover everything Bryan expects to share from `dev` and `life`, or are there additional keys (e.g., specific `sdd` or `bead` policies)?
3. **Private children in public area READMEs**: Should `dev/README.md` keep listing `fleet` with a `🔒 private` chip via explicit `expose_in_public_parent: true` (matching today's hand-written `dev/README.md`), while keeping `life/README.md` strictly public-only so `body`/`cash`/`job`/`love` stay hidden? *(Recommended: yes — fail closed by default, explicit opt-in per child.)*

---

## 7. Verification & Sources

- **Codebases inspected**:
  - `sase`: `sase/sase.yml`, `README.md`, `Justfile`, `.github/workflows/ci.yml`, `src/sase/project_management.py`, `src/sase/config/{loading,layers,edit}.py`, `src/sase/config/sase.schema.json`, `src/sase/main/{validate_handler,init_registry,_init_memory_apply,_init_onboarding_batch,_repo_init_config}.py`, `src/sase/main/init_memory/{config,root_planning,root_rendering,root_rendering_notes}.py`, `src/sase/main/init_memory/templates/*`, `src/sase/memory/{notes,selector_render}.py`, `src/sase/memory/web/{discovery,frontmatter,roster,scope,validation}.py`, `src/sase/amd/{init,_memory}.py`, `src/sase/instructions/sections_assemble.py`, `src/sase/_linked_repo_config_entries.py`, `src/sase/sdd/store.py`, `src/sase/project_onboarding/configured.py`, `docs/reference/config/{files-and-merging,repositories-behavior,repositories}.md`, `docs/reference/agents/{initialization,memory-initialization}.md`, `docs/reference/memory/memory.md`.
  - `sase-core`: `sase/sase.yml`, `crates/sase_core/src/config/{merge,provenance,trust}.rs`, `crates/sase_core/src/project_onboarding/plan.rs`, `crates/sase_core/src/project_spec.rs`, `crates/sase_core/src/memory_history/subjects.rs`.
  - `bob-cli`: `sase/sase.yml`, `README.md`, `src/native/areas/catalog.rs`, `bob-cli` `AGENTS.md`, `bob-cli` `glossary` (`area-note`, `project-note`, `root-note`, `root-parent`, `top-level-project`, `leaf-project`), `bob-cli` `decisions` roster.
  - `sase-bob`: `sase/sase.yml`, `README.md`, `src/bob_sase/{scan,visibility,sase_client,default_config.yml}`.
  - Representative repos opened via `/sase_repo`: `dev`, `fleet`, `body`, `roost`, `sase-telegram`.
- **Live read-only queries verified**:
  - `sase project list --state all --json`, `sase repo list --all --json`, `sase config layers`, `sase config show -k {projects,roles,bob_sase,repos}`, `sase memory list`, `sase memory web list -f json`.
  - `bob areas` and `bob query` over Bryan's live vault (20 areas, `life.md` vault root, current `parent:` links for `dev`, `fleet`, `sase`, `bob`, `sase_bob`).
- **Governing decisions & prior research consulted**:
  - `sase` decisions: `decisions:rust-core-required`, `decisions:readable-agents-md`, `decisions:instructions-per-invocation`, `decisions:memory-webs`, `decisions:webs-render-in-their-own-section`, `decisions:rosters-load-on-demand`, `decisions:memory-links-are-authored`, `decisions:corpus-before-mechanism`, `decisions:project-labels-never-keys`, `decisions:audit-rows-belong-to-the-reader`.
  - Linked beads & prior reports: `bob-cli-19u` (`research:202612/sase_project_family_tree.md`), `bob-cli-19x` (`research:202612/area_project_note_aliases/area_project_note_aliases.md`), `sase-26v` (`research:202612/leaf_projects_and_aliases.md`), `bob-cli-19s`, plus `sase-2b7` linked task snapshots (`linked-sidecar-repo-badges.md`, `linked-project-area-tree.md`, `linked-re-parent-sase-and-bob-cli.md`).
- **Not modified**: No source code, config, memory, or Bob vault files were edited; this turn produced and registered this design research report only.
