# Cross-Project Audited SASE Memory Reads: Architecture, CLI, and Multi-Surface UX Design

**Bead:** `sase-27k` · **Date:** 2026-12-29 · **Researcher:** `gem`
**Governing Decisions:** `decisions:corpus-before-mechanism`, `decisions:instructions-per-invocation`, `decisions:readable-agents-md`, `decisions:rosters-load-on-demand`, `decisions:project-labels-never-keys`, `decisions:rust-core-required`, `decisions:memory-webs`, `decisions:webs-render-in-their-own-section`
**Prior Context:** `research:202612/opened_project_instruction_loading.md`, `plan:202612/opened_project_memory_hint.md` (bead `sase-22p`, landed 2026-12-21 at `8a9be0ea51`)

---

## Executive Summary & Bottom Line

**Verdict: Build it — and fix the broken cross-project audit pipeline at the same time.**

Nine days ago, `research:202612/opened_project_instruction_loading.md` deferred an audited project-layer read under `decisions:corpus-before-mechanism`. Seven days of live post-`sase-22p` telemetry (2026-12-22 through 2026-12-28) now decisively establish the corpus and expose three concrete failures in the current design:

1. **Cross-project memory access is already large, and standing-memory reads are 100% unaudited and heavily duplicated.** In 7 days, agents recorded **350 distinct `(agent_run, opened_sase_memory_project)` opens** (58.6% with zero audited target memory reads), **2,360+ opens of hand-written `AGENTS.md` repos** (`sase-core`, `sase-bob`, `bob-plugins`, `bob-mac-capture`), and **431 genuine cross-project audited reference/web reads** (10.7% of all 4,010 weekly memory reads; **1,211 genuine cross-project reads across 493 distinct agents all-time**). Reading another SASE project's `AGENTS.md` directly wastes **~6.6–6.7 KB (~1,650 tokens) per open** on duplicated SASE boilerplate — **45.3% of `bob-cli/AGENTS.md`**, **48.2% of `sase/AGENTS.md`**, and **83.0% of `fleet/AGENTS.md`**.
2. **Every existing cross-project audited read is completely invisible on the reading agent's TUI surfaces.** `sase memory read -p <target>` writes its audit row *only* to the target project's `memory_reads.jsonl`, while `src/sase/ace/tui/memory_reads.py` reads *only* the agent's own project log. All 1,211 historical cross-project reads are missing from the reading agent's Agents-tab `MEMORY` lane, Clan `SASE CONTEXT` section, and `V` metadata pager.
3. **Falling back to `(cd <opened-repo> && sase memory read ...)` pollutes `~/.sase/projects/` with rogue directories and misroutes Home memory reads.** Running `sase memory read tailnet.md` while `cwd` is inside a linked repo or `/home/bryan` writes to bogus `~/.sase/projects/{bob-mac-capture,bob-plugins,dotfiles,bryan,bob}/memory_reads.jsonl` files (**74 misrouted Home reads** and **52 rogue-directory rows** observed on this host).

**Recommended solution at a glance:**

- **CLI:** Extend the *existing* `sase memory read` / `sase memory show` — do **not** invent a separate command or overload `sase instructions render`. Add an **`AGENTS.md`** standing-memory selector (matching `sase memory history AGENTS.md`), unlock cross-project individual `type: core` note reads, add 3-tier target resolution (`-p` checks workspace-opened clones → enabled projects → linked repos, plus `-C/--dir <path>` for unregistered checkouts), and default to a **deduplicated project-memory render** (~45%–83% smaller, with `-p <target>` pre-filled in follow-up hints, plus `-F/--full` when raw output is needed).
- **Audit storage (zero duplication):** Mirror `ArtifactReadEvent` (`src/sase/artifact_read_log.py`). Write every read **once** to the **reader agent's** canonical project log (`~/.sase/projects/<reader>/memory_reads.jsonl`) with additive v4 fields (`target_project`, `target_repo_kind`, `target_root`, `deduplicated`, and `kind: "instructions"`). Reader-centric TUI hot paths stay **O(1) single-file** via `sase-core`'s `memory_audit_query`; target-centric views (`MemoryPane`, `sase memory log`) use a new Rust byte-prefiltered `query_memory_target_audit` in `sase-core` that skips 97%+ of local lines without JSON parsing. Zero dual-writes, zero double-counting in `agent_stats` or `instructions readout`.
- **UX language:** Silence for local reads; crisp, WCAG-calibrated project badges for cross-project reads (`■ bob-cli` in the project's canonical OKLCH accent, `▣ sase-core` for linked repos, `◆ owner/repo` for external repos) plus the `◇` glyph echoing the host `◇ launch` row across all 7 UX surfaces.

---

## 1. Critique of the Plan & Justified Requirement Adjustments

Bryan's Bob task asks:

> Make agents use new (or existing?) CLI command to read sase memory of other projects (without duplication) in a way that is audited.
> - Think hard about the best way to represent these cross-project across all appropriate UX surfaces!
> - We should make sure agents read project memory at the appropriate times (they might already be doing this , but it is not audited).

### Overall Assessment

The core idea is **strongly justified** — and actually solves a larger set of live reliability problems than the brief alone implies. Wait-and-see (`decisions:corpus-before-mechanism`) was the right call on Dec 21, when the gap was unproven. Today, cross-project reads are over 10% of weekly memory traffic, cross-project opens exceed 350/week for SASE-memory projects and 2,360/week for hand-written `AGENTS.md` repos, and the current implementation silently drops cross-project audit visibility from the Agents tab.

However, implementing the brief naively would hit five traps. Below are **five explicit requirement adjustments** that make the design dramatically cleaner, more reliable, and cheaper to maintain.

### Explicit Requirement Adjustments

| # | Original framing / prior idea | Recommended adjustment | Justification |
|---|---|---|---|
| **A1** | *"new (or existing?) CLI command"* (Dec 21 research floated `sase instructions render -p X --layer project`) | **Extend existing `sase memory read` (and symmetric unaudited `sase memory show`)** with an `AGENTS.md` selector and `-C/--dir`. Do **not** add a new command or audit `sase instructions render`. | `sase instructions` is a human/CI diagnostic family (`list`, `render`, `show`, `verify`, `readout`) with no agent-audit semantics. Keeping one audited memory-read verb preserves SASE's universal `read` (audited) vs `show` (unaudited) split, lets agents batch `AGENTS.md roster:decisions` in one call, and reuses `/sase_memory_read`, `memory_read_report.py`, version chips, and `audit_query.rs`. |
| **A2** | *"read sase memory of other projects"* (implies SASE-memory projects only) | **Unify SASE-memory projects AND hand-written `AGENTS.md` repos** (`sase-core`, `sase-bob`, `bob-plugins`, `bob-mac-capture`, external GitHub repos) behind the exact same `sase memory read -p/-C AGENTS.md` command. | Live 7-day telemetry shows **2,360+ opens** of hand-written `AGENTS.md` repos vs **350 opens** of SASE-memory projects. Excluding `sase-core` and `sase-bob` leaves 87% of cross-repo instruction reads unaudited and forces `sase repo open` to teach two contradictory workflows. |
| **A3** | *"(without duplication)"* — naive reading might strip all generated webs/sections or inject a second bundle | **Deduplicate surgically:** omit *only* content already in the host agent's launch bundle (`sase.md` contract boilerplate, Home memory, provider directives, identical generated `sase_artifacts`/`sase_beads`/`sase_sizes`, and unchanged default `task_types`). **Keep** project-authored `glossary`, `decisions`, core notes, project-configured linked repos, and any custom `task_types`. | `bob-cli`'s `glossary` web holds 104 Bob-specific domain terms (4,212 B) and its `pkg.sase.repos` holds its linked repo inventory (`bob-plugins`, `bob-mac-capture`, 1,014 B). Blindly dropping `pkg.sase.repos` or `glossary` would blind agents to critical project context. |
| **A4** | Focuses on the read command + UX | **Also fix audit log ownership (reader-owned single write with `target_project`) and eliminate rogue `~/.sase/projects/<basename>/` log pollution.** | Without fixing where cross-project events are written, every new cross-project `AGENTS.md` read would suffer the same bug that currently hides all 1,211 existing cross-project reads from the reading agent's TUI! |
| **A5** | *"make sure agents read project memory at the appropriate times"* — temptation to hard-block `Read`/`cat` of `AGENTS.md` | **Do not hard-block raw `AGENTS.md` file reads in v1.** Lead with superior UX (shorter, cleaner output + point-of-action `sase repo open` hint + pre-open skill guidance + Claude `nested_memory` suppression check), then **measure compliance** from `repo_opens.jsonl` vs `memory_reads.jsonl` with an explicit reopen threshold. | Hard-blocking file reads breaks legitimate `AGENTS.md` diff inspection and hand-written edits (e.g., `sase-core/AGENTS.md`) and cannot be enforced uniformly across all 5 providers. SASE's own `decisions:rosters-load-on-demand` proved that audited social compliance + telemetry works first and keeps enforcement evidence-driven. |

---

## 2. Empirical Diagnosis: Live Corpus & Current Failures

All measurements below were collected on this host (`athena`) on 2026-12-29 from `~/.sase/projects/*/memory_reads.jsonl`, `~/.sase/projects/*/repo_opens.jsonl`, and live checkouts of `sase`, `bob-cli`, `fleet`, and `sase-core` (excluding all `sase-27k.*` swarm activity).

### 2.1 Cross-Project Traffic Is Already Substantial

- **All-time audited memory reads:** 45,298 across 21 `memory_reads.jsonl` files (**48.14 MB total**; `sase` = 30.79 MB, `bob-cli` = 18.42 MB).
- **Cross-project memory reads (reader's `artifacts_dir` project ≠ log project):** **1,285 all-time** (**1,211 genuine cross-project reads** across **493 distinct agents**, plus **74 misrouted Home memory reads**).
- **Last 7 days (2026-12-22 to 2026-12-28, immediately post-`sase-22p`):**
  - **4,010 total audited memory reads**, of which **431 (10.7%)** were genuine cross-project reads (`dev → bob-cli`, `sase → bob-cli`, `bob-cli → sase`, `dev → sase`, etc.) and **10** were misrouted Home notes.
  - **350 distinct `(agent_run, opened_sase_memory_project)` pairs:** **145 (41.4%)** recorded at least one audited reference/web read in the target project; **205 (58.6%)** recorded zero audited memory reads in the target (we have no audit record of whether they read `AGENTS.md` at all).
  - **2,360+ opens of hand-written `AGENTS.md` repos:** `sase → sase-core` (881), `bob-cli → bob-mac-capture` (479), `sase → sase-bob` (440), `bob-cli → bob-plugins` (289), `bob-cli → sase-bob` (95), `bob-cli → sase-core` (79), `dev → sase-bob` (59), `dev → sase-core` (40).

### 2.2 Exact Duplication Inside Committed `AGENTS.md` Files

Using `sase.instructions.compile.compile_bundle` and `linked_entries_from_config` across four real repositories, every SASE-managed project's `AGENTS.md` carries **~6.6–6.7 KB of identical SASE boilerplate**:

| Repository | `sase/memory/`? | On-disk `AGENTS.md` | Unique project content (core + repos + refs + webs + header) | Duplicated boilerplate omitted | Byte savings |
|---|---:|---:|---:|---:|---:|
| **`sase`** | Yes | 13,955 B | 7,234 B (`core` 1,206 + `repos` 842 + `refs` 1,728 + `webs` 3,238 + `hdr` 220) | 6,721 B | **48.2%** |
| **`bob-cli`** | Yes | 14,612 B | 7,990 B (`core` 552 + `repos` 1,014 + `refs` 216 + `webs` 5,988 + `hdr` 220) | 6,622 B | **45.3%** |
| **`fleet`** | Yes | 7,952 B | 1,353 B (`core` 0 + `repos` 1,034 + `refs` 99 + `webs` 0 + `hdr` 220) | 6,599 B | **83.0%** |
| **`sase-core`** | No | 7,286 B | 7,286 B (100% hand-written repo guidance) | 0 B | 0% (audited verbatim) |

Where the ~6.6 KB of duplication comes from (identical across `sase`, `bob-cli`, and `fleet`):
- `sase/memory/sase.md` boilerplate (`pkg.sase.heading` 59 B + `pkg.sase.memory` 1,436 B + `pkg.sase.workspaces` ~555 B + generic `/sase_repo` prose inside `pkg.sase.repos` ~1,550 B + `pkg.root.final_declaration` 745 B) = **~4,345 B**.
- Generated reference index entries (`sase_artifacts.md` 162 B + `sase_beads.md` 283 B; on-disk bodies are 100% byte-identical across all three repos: 4,463 B, 8,839 B, and 2,572 B for `sase_sizes.md`) = **445 B**.
- Generated `task_types` web (`sase/memory/task_types.md` 1,155 B; byte-identical 5 built-in types across all three repos) = **1,155 B**.
- Frame headings & intro prose (`frame.title`, `frame.core`, `frame.reference`, `frame.webs`) = **~767 B**.

### 2.3 Three Structural Bugs in Today's Pipeline

1. **Reader-side invisibility (`src/sase/memory/cli_read.py:55`, `src/sase/ace/tui/memory_reads.py:137`):** `build_memory_read_event_for_view` stamps `event.project = view.project_name` (the *target*), and `append_memory_read_event` appends to `memory_read_log_path(event.project)`. The TUI's `load_memory_reads_for_agent_context` queries *only* `memory_read_log_path(_project_name_for_agent(agent))` (the *reader*). Thus, when `bob-cli-15w--review` ran `sase memory read -p dev public_research_links.md`, the event landed in `gh_bbugyi200__dev/memory_reads.jsonl` and never appeared on `bob-cli-15w--review`'s Agents-tab card.
2. **Rogue project directories & misrouted Home reads (`src/sase/main/init_memory/config.py:114`):** When `bob-cli-18t--code` ran `sase memory read tailnet.md` (a Home note at `~/sase/memory/tailnet.md`) from inside `sase/repos/linked/bob-mac-capture`, `project_memory_name(cwd)` returned `"bob-mac-capture"`, creating `~/.sase/projects/bob-mac-capture/memory_reads.jsonl`. Likewise, reads from `/home/bryan`, `/home/bryan/bob`, and `chezmoi` created four non-project log directories (`bryan`: 40 rows, `dotfiles`: 7, `bob`: 3, `project`: 2).
3. **Clan `MEMORY` lane target collisions (`src/sase/ace/tui/widgets/prompt_panel/_agent_clan_disk_aggregation.py:165`):** Clan aggregation keys memory entries solely by `target` (e.g., `cli_rules.md`, `roster:decisions`). Both `sase` and `bob-cli` have `cli_rules.md` and `roster:decisions`; once cross-project reads reach the clan aggregator, bare keys would merge distinct projects' files into one mislabeled row.
4. **Bonus inconsistency in `_read_log_paths.py:166`:** Core notes are unconditionally rejected with `"is always-loaded context and cannot be read with this command"` — which is factually false when `-p <other-project>` targets another project whose core notes were *never* loaded into the caller's bundle.

---

## 3. CLI Design: Extending `sase memory read` & `sase memory show`

### 3.1 Why `sase memory read -p/-C AGENTS.md` Beats Alternatives

| Option | Example invocation | Pros | Cons / Verdict |
|---|---|---|---|
| **A. Extend `sase memory read` with `AGENTS.md` selector + `-C/--dir` (Recommended)** | `sase memory read -p bob-cli AGENTS.md -r "<why>"`<br/>`sase memory read -C "$P" AGENTS.md -r "<why>"` | Reuses existing audited verb, `/sase_memory_read` skill, batching (`AGENTS.md roster:decisions`), `show` parity, and `sase memory history AGENTS.md` selector grammar; zero collision with `sase/memory/` note or web names; works identically for SASE-memory projects and hand-written `AGENTS.md` repos. | Output for SASE projects is a deduplicated view rather than raw bytes — solved cleanly by a 2-line provenance header plus `-F/--full`. |
| **B. Reserved bare keyword `project` in `sase memory read`** | `sase memory read -p bob-cli project -r "<why>"` | Reads naturally for registered SASE projects. | Awkward for non-SASE linked/external repos (`sase-core`, `gh:pallets/click`) that only have `AGENTS.md`; reserves another bare word against future web slugs; diverges from `sase memory history AGENTS.md`. |
| **C. Prefix selector `project:<ref>`** | `sase memory read project:bob-cli -r "<why>"` | Mirrors `roster:<web>`; can read two projects in one call. | Batching footgun: `sase memory read project:bob-cli roster:decisions` resolves `roster:decisions` in the *host* project unless `-p bob-cli` is also passed. |
| **D. New subcommand `sase memory context` or `sase instructions render --layer project`** | `sase instructions render -p bob-cli --layer project` | Reuses `instructions/compile.py` directly. | Splits audited memory reads across two commands/skills; violates `instructions` being an unaudited diagnostic family; breaks for hand-written `AGENTS.md` repos. |

### 3.2 Three-Tier Target Resolution (`-p/--project` and `-C/--dir`)

Today's `resolve_memory_cli_project` (`src/sase/memory/cli_common.py`) only queries `enabled_project_records()` and always points at the target's primary checkout — so `-p sase-core` fails, disabled projects fail, and `-p bob-cli` ignores an opened clone with newer commits.

Replace it with a 3-tier resolver shared by `read`, `show`, `web`, `history`, and `log`:

1. **`-C/--dir <path>` (explicit checkout root, mutually exclusive with `-p`):** Resolves `<path>` directly (e.g., an unregistered external GitHub repo or disabled project opened with `sase repo open`). Never relies on `cd` and never invents a project name from the directory basename for audit log placement.
2. **`-p/--project <ref>` Tier 1 — workspace-opened checkout match:** If the current host workspace already has an opened checkout matching `<ref>` (a configured linked repo under `sase/repos/linked/<name>` such as `sase-core` or `sase-bob`, or an opened external project checkout matching `<ref>`), read from that checkout so branch-local or in-flight edits are visible.
3. **`-p/--project <ref>` Tier 2 — enabled registered project or configured linked repo primary:** Otherwise resolve `<ref>` against `enabled_project_records()` (by canonical key, `PROJECT_NAME`, or alias such as `tailnet` → `fleet`), then against the host project's configured `repos.linked` primary paths. This works *before* `sase repo open` is ever called.

### 3.3 Target Resolution & Deduplication Flow

```mermaid
---
title: "How does AGENTS.md resolution avoid duplicating SASE context?"
accTitle: "Cross-project target resolution and deduplication"
accDescr: "A three-tier lookup resolves opened clones, registered projects, or explicit paths; SASE-memory repos render a deduplicated project view while hand-written repos return AGENTS.md verbatim."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 12
    wrappingWidth: 220
---
flowchart TD
  REQ["`**sase memory read**<br/>-p ref or -C path AGENTS.md`"]
  QOWN{{"`**Same as host?**`"}}
  REFUSE["`**Refuse on read**<br/>Already in launch bundle`"]
  QMEM{{"`**Has sase/memory/?**`"}}
  QFULL{{"`**-F/--full passed?**`"}}
  DEDUP["`**Deduplicated view**<br/>Core, repos, refs, webs<br/>Omits ~6.6 KB boilerplate`"]
  FULL["`**Verbatim AGENTS.md**<br/>Full file + blob OID`"]
  QFILE{{"`**Has AGENTS.md?**`"}}
  ERR["`**Fail closed**<br/>No memory or AGENTS.md`"]

  REQ --> QOWN
  QOWN -->|"Yes"| REFUSE
  QOWN -->|"No: 3-tier lookup"| QMEM
  QMEM -->|"Yes (SASE project)"| QFULL
  QFULL -->|"No (default)"| DEDUP
  QFULL -->|"Yes"| FULL
  QMEM -->|"No (linked/external)"| QFILE
  QFILE -->|"Yes"| FULL
  QFILE -->|"No"| ERR

  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class QOWN,QMEM,QFULL,QFILE decision
  class DEDUP,FULL outcome
  class REFUSE,ERR risk
```

*Figure 1. Target resolution and deduplication routing for the `AGENTS.md` selector. Converging arrows into **Verbatim AGENTS.md** mean **any** (either `-F/--full` on a SASE project or a repo without `sase/memory/`). `sase memory show` follows the same path except it permits the host project for human preview.*

### 3.4 Surgical Deduplication Contract

When resolving `AGENTS.md` for a target repository that has `sase/memory/`, compile directly from `collect_memory_root_units` (`src/sase/amd/memory_units.py`) and `linked_entries_from_config` (`src/sase/main/init_memory/config.py`) — reusing SASE's single source of truth with no parallel markdown parser:

| Component | Default (`AGENTS.md`) | `-F/--full` | Notes |
|---|---|---|---|
| **Home memory** (`~/sase/memory/`) & **provider directive** | Omitted | Omitted (matches `AGENTS.md`) | Already in the host agent's launch bundle. |
| **Generated `sase.md` contract** (SASE Memory, Ephemeral workspaces, generic `/sase_repo` rules, Final Declaration) | Omitted (~4.3 KB saved) | Included | Byte-identical across every SASE project. |
| **Target's configured linked & sidecar repos** (`project` config only, excluding `home` config entries) | **Included** | Included | Crucial project map (`bob-plugins`, `bob-mac-capture`, etc.) without repeating home repos or generic rules. |
| **Project-authored Core Memory** (`type: core`, excluding `sase.md`) | **Included in full** | Included | Also unlock individual cross-project core-note reads (`sase memory read -p sase rust_core_backend_boundary.md -r "..."`); still refuse own-project core notes and `sase.md`. |
| **Project-authored Reference Memory index** | **Included** (with `-p <target>` / `-C <path>` read command pre-filled!) | Included (with generated notes) | Omits `sase_artifacts.md`, `sase_beads.md`, `sase_sizes.md` *only when their content matches the packaged generated template*; customized overrides stay included. |
| **Project-authored Memory Webs** (`decisions`, `glossary`, custom webs) | **Included** (descriptors + `always` rosters; `on_demand` pointers rewritten to include `-p <target>` / `-C <path>`) | Included | Preserves `bob-cli`'s 104-term domain glossary and 183-ADR `decisions` pointer; follow-up commands work on the first try. |
| **Generated `task_types` web** | **Diff-filtered:** omitted when identical to the built-in 5 task types (~1.2 KB saved); renders *only* project-custom task types when present | Included | Zero duplication on standard projects, zero lost custom types. |
| **Non-SASE repo** (`sase-core`, `sase-bob`, external GitHub) | **Verbatim `AGENTS.md`** (`deduplicated: false`) | Same | Full file audited with exact `blob_oid`; also optionally accept `<subdir>/AGENTS.md` (validated inside target root, no traversal or symlink escape). |

**Sample Markdown output (`sase memory read -p bob-cli AGENTS.md -r "..."`):**

```markdown
# bob-cli — Project Memory

> Deduplicated for cross-project use (omitted shared SASE contract, Home memory,
> generated sase_artifacts/sase_beads, and default task_types). Pass `-F`/`--full`
> for the full AGENTS.md.

## Linked & Sidecar Repositories

- `bob-plugins`: ...
- `bob-mac-capture`: ...

## Core Memory

### Gotchas (`gotchas.md`)
...

## Reference Memory

Read on demand with `sase memory read -p bob-cli <note> -r "<why>"`:

1. **`cli_rules.md`** — ...
2. **`docs.md`** — ...

## Memory Webs

Read rosters or strands with `sase memory read -p bob-cli <selector> -r "<why>"`:

### Decisions (`decisions`)
... (pointer rewritten to `sase memory read -p bob-cli roster:decisions -r "<why>"`) ...

### Glossary Terms (`glossary`)
... (104 Bob-specific terms) ...
```

**CLI rules compliance (`cli_rules.md`):** Add `-C/--dir PATH` and `-F/--full` to both `sase memory read` and `sase memory show`, keeping all options sorted alphabetically and every public long option paired with a short alias.

---

## 4. Audit Data Model & Storage Architecture

### 4.1 Choosing the Right Storage Topology

Because `sase`'s log is already **30.8 MB** and `bob-cli`'s is **18.4 MB** (**48.14 MB across 21 files**), storage topology directly determines TUI responsiveness (`tui_perf.md`, bead `sase-277`) and metric correctness.

| Architecture | Agents tab hot path (j/k) | MemoryPane / `memory log` (target view) | `agent_stats` / `readout` | Consistency & Complexity |
|---|---|---|---|---|
| **1. Reader-owned single log + Rust byte-prefiltered target scan (Recommended)** | **O(1) — reads 1 file** (`<reader>/memory_reads.jsonl` via `memory_audit_query`) | Streams target log + Rust `memchr`/byte-prefilter for `"target_project"` over foreign logs (**~15–20 ms cold, 0 ms cached**, skipping 97%+ of lines without JSON parse) | **Zero double-counting** — every event exists in exactly one file | Single atomic append; matches `ArtifactReadEvent` (`src/sase/artifact_read_log.py`); works cleanly for linked/external targets (`sase-core`, `gh:acme/tool`) that have no `~/.sase/projects/<key>/` directory! |
| **2. Dual-write (reader log + target log)** | O(1) — 1 file | O(1) — 1 file | **Double-count hazard!** Every scanner (`activity.rs`, `_readout_build.py`, ad-hoc scripts) must dedupe by `id` or filter `log_role` | Breaks "without duplication" in storage; partial-failure drift; still fails for linked/external repos without a project dir. |
| **3. Centralized single JSONL or SQLite store** | Scans all 48 MB or requires new SQLite index + shadow indexer | Fast if indexed | Single source | High migration cost across 45K existing rows; breaks per-project locks, GC census, and per-project isolation. |

```mermaid
---
title: "How does one cross-project read reach every UX surface?"
accTitle: "Cross-project memory audit architecture"
accDescr: "A single write to the reader project log serves reader-centric TUI surfaces directly and target-centric surfaces through a Rust byte-prefiltered scan, avoiding dual-writes and double-counting."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 12
    wrappingWidth: 200
---
flowchart TB
  CMD["`**sase memory read**<br/>-p bob-cli AGENTS.md`"]
  LOG["`**Reader project log (single write)**<br/>dev/memory_reads.jsonl<br/>target_project=bob-cli`"]
  subgraph RUST["sase-core audit queries"]
    direction LR
    Q1["`**memory_audit_query**<br/>O(1) single log`"]
    Q2["`**target_audit_query**<br/>byte-prefilter scan`"]
    Q3["`**agent_stats**<br/>one pass, no dupes`"]
  end
  subgraph UX["UX surfaces"]
    direction LR
    RUX["`**Reader views**<br/>Agents tab, Clan, pager`"]
    TUX["`**Target views**<br/>MemoryPane, memory log`"]
    SUX["`**Fleet views**<br/>Statistics, readout`"]
  end
  CMD ==>|"1 append"| LOG
  LOG -->|"by agent"| Q1
  LOG -.->|"proposed scan"| Q2
  LOG -->|"aggregate"| Q3
  Q1 --> RUX
  Q2 -.-> TUX
  Q3 --> SUX
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class CMD,LOG focus
  class Q1,Q2,Q3 muted
  class Q2 proposed
  class RUX,TUX,SUX outcome
  style RUST fill:none,stroke:#6B7280
  style UX fill:none,stroke:#2E7D4F
```

*Figure 2. Single-write audit pipeline. Every read appends once to the reader's project log (`dev/memory_reads.jsonl`), eliminating dual-write drift and double-counting while serving reader-centric, target-centric, and fleet-wide surfaces through `sase-core`.*

### 4.2 Schema v4 (`MemoryReadEvent` & `MemoryReadWire`)

Extend `MemoryReadEvent` (`src/sase/memory/_read_log_models.py`) and `MemoryReadWire` (`sase-core/crates/sase_core/src/audit_query.rs`) to **schema v4** with purely additive optional fields (omitted when `None`/false, so v1–v3 readers and historical logs stay 100% compatible):

- `project: str` — **Reader's** canonical owning project (never a rogue `cwd.name`!).
- `target_project: str | None = None` — Set **only** when the read targeted a project/repo different from `project`. Stores the canonical project key (`gh_bobs-org__bob-cli`) for registered projects (projected to `PROJECT_NAME` at render time per `decisions:project-labels-never-keys`), the configured name (`sase-core`) for linked repos, or the canonical ref (`gh:pallets/click`) for external repos. `None` for local and Home reads.
- `target_repo_kind: Literal["project", "linked", "external"] | None = None` — Drives icon/color styling (`■`, `▣`, `◆`) and target resolution without filesystem probes on render paths.
- `target_root: str | None = None` — Resolved checkout root actually read (enables git history version chips and report replay for linked/external repos not in `enabled_project_records`).
- `kind: Literal["note", "web", "strand", "instructions"]` — Adds `"instructions"` for `AGENTS.md` standing-memory reads.
- `deduplicated: bool = False` — Records whether shared SASE boilerplate was stripped (`True` for default SASE-project `AGENTS.md` reads; `False` for `-F/--full` or hand-written `AGENTS.md`).
- `blob_oid` / `included_blob_oids` — For hand-written `AGENTS.md`, `blob_oid = git_blob_oid(agents_bytes)`. For deduplicated SASE-project `AGENTS.md`, `included_blob_oids` captures `AGENTS.md` plus each included project core/web source file, enabling `≡ now` / `v14 ⟲ 2 newer` / `⟲ 1 of 3 changed` version chips through the existing `AceMemoryHistory.version_for_blob` pipeline!

### 4.3 Fixing Reader-Project Resolution (Ending Rogue Log Directories)

Add one shared helper `resolve_reader_project(agent, cwd)` in `src/sase/memory/_read_log_events.py`:

1. **Primary (infallible for all SASE agents):** Parse `agent.artifacts_dir` — if it matches `~/.sase/projects/<project_key>/...`, return `<project_key>` regardless of where the agent `cd`'d.
2. **Fallback (interactive / non-standard env):** If `cwd` is inside `<workspace>/sase/repos/<kind>/...`, strip back to `<workspace>` before consulting the checkout marker (`find_marker_from_cwd`), falling back to `project_memory_name(cwd)` only outside any SASE workspace.

This permanently fixes both rogue directories (`bryan`, `bob-mac-capture`, `dotfiles`, `bob`) and the 74 misrouted Home memory reads.

### 4.4 Rust Core Boundary (`decisions:rust-core-required`)

Per `rust_core_backend_boundary.md` and `sase-core/AGENTS.md`:

- **In `sase-core` (`crates/sase_core` + `crates/sase_core_py`):**
  1. `audit_query.rs`: Accept `schema_version` 1..=4, `kind == "instructions"`, and optional `target_project` / `target_repo_kind` / `target_root` / `deduplicated` on `MemoryReadWire` (with `#[serde(default, skip_serializing_if = "Option::is_none")]`).
  2. `audit_query.rs`: Add `query_memory_target_audit(projects_dir, target_keys, ...)` (exposed as `memory_target_audit_query` in `sase_core_py/src/memory_history/`): streams `<target>/memory_reads.jsonl` (local + legacy pre-v4 inbound rows, excluding outbound rows where `target_project != None && target_project != target`) plus all sibling `*/memory_reads.jsonl` using a fast literal byte prefilter (`"target_project"`) before JSON parsing. Returns per-path summaries (`total_reads`, `local_reads`, `cross_project_reads`, `reader_projects`, `last_reader_project`, `last_agent`, `last_read_at`, `last_reason`), optional filtered events, and a multi-file `(dev, ino, mtime_ns, size)` identity token for zero-I/O cache revalidation.
  3. `agent_stats/activity.rs`: Preserve single-pass non-double-counting and qualify cross-project rows cleanly (optional `target_project` metadata on `AgentActivityCountWire` or qualified label) so `cli_rules.md` and `AGENTS.md` don't collide across projects.
- **In `sase` (Python):** CLI target resolution, deduplicated `AGENTS.md` compilation, v4 event writing, `sase repo open` hints, skills, and TUI rendering. Move `sase-core-revision.txt` past the landed `sase-core` commit via `just ratchet-core-revision`.

---

## 5. Cross-Project UX Representation Across Every Surface

### 5.1 One Shared Visual Language

To feel cohesive, calm, and unmistakable across the entire app, cross-project memory follows four rules drawn directly from SASE's existing design system:

1. **Silence for local, color for cross-project.** Reads of the agent's own project look **100% identical** to today — zero visual tax on the 90% local case.
2. **Canonical project labels & OKLCH accents (`decisions:project-labels-never-keys`).** Never render raw directory keys (`gh_bobs-org__bob-cli`). Project labels come from `ProjectDisplaySnapshot` (`project_display_name_for`), paired with the project's deterministic OKLCH swatch from `sase.project_accents.project_accent` — matching the `■ <project>` convention already used in Admin Center Statistics (`statistics_pane_views.py:100`).
3. **1:1 repo-kind glyph parity with the `WORKSPACES` lane (`_agent_context_common.py`):**
   - Registered SASE project: **`■ <project>`** in that project's canonical OKLCH accent (e.g., `■ bob-cli` in `#8B7B02`, `■ fleet` in `#B46817`).
   - Configured linked repo (no registered project record): **`▣ <repo>`** in `COLOR_WORKSPACE_GLYPH` (`#FF87D7`, e.g., `▣ sase-core`).
   - Unregistered external repo: **`◆ <owner/repo>`** in `COLOR_EXTERNAL_REPO_GLYPH` (`#FFAF00`, e.g., `◆ pallets/click`).
4. **Standing-memory glyph symmetry (`◇`):** Cross-project `AGENTS.md` reads use **`◇`** (`LAUNCH_GLYPH`), visually linking them to the host's `launch ◇ Instructions as launched` row, while reference/web/strand reads keep **`◎`** (`MEMORY_GLYPH`).

### 5.2 Surface-by-Surface Design

#### Surface 1 — Agents Tab: Prompt Panel Header (`SASE CONTEXT` → `MEMORY` lane)
*Files:* `src/sase/ace/tui/memory_reads.py`, `src/sase/ace/tui/widgets/prompt_panel/_agent_memory_reads.py`, `_agent_memory_versions.py`, `_agent_display_header_memory_versions.py`

```text
▸ MEMORY · 4 reads · 3 files · 2 other projects · Instructions as launched
  launch    ◇ [1] Instructions as launched · root-00  claude.append_system_prompt_file · 14,963 · bytes match
  12:34:18  ◎ [2] ■ bob-cli · roster:decisions  ≡ now
                ↳ Check Bob dispatch decisions before changing handoff payload
  12:34:05  ◇ [3] ■ bob-cli · AGENTS.md  dedup · ≡ now
                ↳ Opened bob-cli to inspect task-dispatch integration
  12:33:40  ◇ [4] ▣ sase-core · AGENTS.md  v12 ⟲ 1 newer
                ↳ Review Rust core conventions before modifying audit_query.rs
  12:31:50  ◎ [5] cli_rules.md  ↩ frontmatter  ≡ now
                ↳ Verify short-flag rules for new CLI option
```

- **Header summary:** Appends `· N other project(s)` *only* when cross-project reads are present.
- **Leading badge + truncation safety:** Placing `■ bob-cli · ` *before* the selector aligns target scopes down the left edge and keeps the right edge clean for `↩ frontmatter`, `dedup`, and version chips (`≡ now`, `v12 ⟲ 1 newer`). When truncating to `PATH_LIMIT` (64 cells), preserve the project prefix and truncate only the selector tail.
- **Version chips & hints:** Update `scope_for_event` (`_agent_memory_versions.py:137`) to resolve `event.target_root` / `event.target_project` before `event.project` / `event.cwd`. Pressing hint `[3]` opens the deduplicated read report (showing versions read + reproduced command); pressing `[4]` opens `sase-core/AGENTS.md` pinned to `v12` in the pager!
- **Performance (`tui_perf.md`):** Zero UI-thread I/O; `memory_reads.py` still queries **only one file** (`<agent_project>/memory_reads.jsonl`); project display names and accents come from memory-only tick-refreshed snapshots.

#### Surface 2 — Agents Tab: Clan View (`SASE CONTEXT` → `MEMORY` lane)
*Files:* `src/sase/ace/tui/widgets/prompt_panel/_agent_clan_disk_aggregation.py`, `_agent_display_clan_sections_context.py`

- **Fixes the live key collision bug:** Key entries by `(event.target_project or "", target)` instead of bare `target`.
- **Expanded (triage digest):** `MEMORY: cli_rules.md, ■ bob-cli · AGENTS.md, ■ bob-cli · cli_rules.md, ▣ sase-core · AGENTS.md`
- **Full fold level:**
  ```text
  MEMORY
    • [1] cli_rules.md ×2 · plan, code
    • [2] ■ bob-cli · AGENTS.md · plan, code
    • [3] ■ bob-cli · cli_rules.md · code
    • [4] ▣ sase-core · AGENTS.md ×3 · plan, code, review
  ```

#### Surface 3 — Agents Tab: `V` Metadata Pager
*File:* `src/sase/ace/tui/actions/agents/_metadata_pager_document.py`

- Automatically inherits the upgraded `append_agent_memory_reads_section`.
- Bonus polish: run `enrich_memory_versions` on the summary in `build_agent_metadata_document` (off-thread, where it already executes) so the `V` pager displays the same cross-project version chips and launch row as the prompt panel.

#### Surface 4 — Memory Panel Modal (`m` / `MemoryPane`)
*Files:* `src/sase/ace/tui/memory_panel_catalog.py`, `modals/memory_panel_rendering_card.py`, `modals/memory_panel_web_rendering.py`, `modals/memory_pane_instructions.py`

Replace the pure-Python `read_memory_read_events` call in `_read_summaries_for` with `sase-core`'s Rust `memory_target_audit_query` (making `MemoryPane` faster *even for local-only scopes* by eliminating 30 MB Python JSON parsing!). Surface cross-project provenance right in the property grid:

```text
Audited reads       57 total · 42 local · 15 cross-project (■ dev, ■ sase)
Last audited read   dev-3m.plan (from ■ dev) · Check dispatch decisions · 2h ago
```

- **Reference notes, webs, rosters, strands:** Show cross-project split + `(from ■ <reader>)` whenever external agents read them.
- **Core notes (`gotchas.md`, `rust_core_backend_boundary.md`):** Now show `Audited reads` / `Last audited read` from cross-project readers (local agents don't read core notes via CLI, so any reads here prove cross-project value!).
- **`INSTRUCTIONS` → `AGENTS.md` card (`memory_pane_instructions.py`):** Add `Audited reads` and `Last audited read` rows for cross-project `AGENTS.md` reads — giving Bryan direct visibility into how often external agents load this project's standing instructions.

#### Surface 5 — CLI: `sase memory log`
*Files:* `src/sase/main/parser_memory.py`, `src/sase/memory/cli_log.py`

- Add **`-p/--project REF`** (inspect any project from any directory) and **`-D/--direction {all,local,inbound,outbound}`** (default `all`), plus missing short aliases (`-a/--agent`, `-i/--id`, `-I/--include`, `-j/--json`, `-P/--path`) per `cli_rules.md`.
- **Rich dashboard layout:**
  - `SASE Memory Read Log` summary panel: shows `Project`, `Direction`, `Local reads`, `Inbound cross-project`, `Outbound cross-project`, `Agents`.
  - `Memory Paths` table (local + inbound reads of this project): adds a `Cross-proj` count column and shows `agent (■ dev)` when the latest reader was external.
  - `Outbound Cross-Project Reads` panel (rendered when `--direction all|outbound` and outbound reads exist): groups by `(■ Target project, Memory path)` with reads, agents, last read, last agent, and last reason.
  - Event detail (`--id <id>`): explicitly shows `Reader project`, `Target project`, `Target kind`, `Target root`, and `Deduplicated`.
- **JSON (`--json`):** Purely additive keys (`cross_project_reads`, `outbound_summary`, and v4 event fields) preserving backward compatibility.

#### Surface 6 — Admin Center → Statistics (`Activity` → `Top memories`) & `sase instructions readout`
*Files:* `sase-core/crates/sase_core/src/agent_stats/activity.rs`, `src/sase/ace/tui/modals/statistics_pane_views.py`, `src/sase/instructions/_readout_build.py`

- **Statistics (`Activity` → `Top memories`):** Zero double-counting because each event exists once. When `target_project` is present on a row, qualify its label with the target project swatch (`■ bob-cli · AGENTS.md`, `■ bob-cli · cli_rules.md`) so cross-project memories stand out and never collide with local files of the same name. Add a one-line cross-project read count/share in the `Top memories` panel subtitle (e.g., `Top memories · 11% cross-project`).
- **`sase instructions readout`:** Note that `_readout_build.py` currently globs `*/memory_reads.jsonl` across all projects; with reader-owned single writes, it automatically counts every agent's local + cross-project reads with zero double-counting — and can optionally add a `cross-mem` compliance column comparing `repo_opens.jsonl` (opens of repos with `AGENTS.md`) against audited `kind == "instructions"` reads per run.

#### Surface 7 — Memory Read Reports (`~/.sase/memory_read_reports/`)
*File:* `src/sase/memory/memory_read_report.py`

- Resolve `_resolve_report_view` from `event.target_project` / `event.target_root` (falling back to `event.project` / `event.cwd` for v1–v3 events).
- Title: `# Memory read: bob-cli · AGENTS.md` (with `deduplicated` metadata and `Reader project` vs `Target project` rows).
- Reproduced command: `sase memory show -p bob-cli AGENTS.md --format markdown` (or `-C <target_root>` for unregistered repos).

---

## 6. Ensuring Agents Read Project Memory at the Right Times

Audited reads only pay off if agents reliably invoke them at every cross-project boundary.

| Trigger moment | Action in recommended design | Why this tier? |
|---|---|---|
| **1. `sase repo open <X>`** (`src/sase/main/repo_handler_open.py`) | Replace `Read <path>/AGENTS.md now...` with exact copy-pasteable audited commands:<br/>• Registered project / linked repo with `sase/memory/`:<br/>`Read bob-cli's project memory now, before reading or editing other files:`<br/>`  sase memory read -p bob-cli AGENTS.md -r "<why>"`<br/>`For bob-cli's reference notes or webs, run sase memory read -p bob-cli <selector> -r "<why>".`<br/>• Linked repo with hand-written `AGENTS.md` (`sase-core`):<br/>`  sase memory read -p sase-core AGENTS.md -r "<why>"`<br/>• Unregistered external repo (`gh:acme/tool`):<br/>`  sase memory read -C '/path/to/checkout' AGENTS.md -r "<why>"`<br/>(Removes the fragile `(cd <path> && ...)` fallback entirely!) | Highest-leverage nudge: fires at the exact moment an agent touches another repo, and gives a command that is *shorter and cleaner* than reading raw `AGENTS.md`. |
| **2. Pre-open cross-project planning, research & fan-out** (`src/sase/macros/skills/sase_memory_read.md`, `sase_repo.md`, `sase_project.md`, `src/sase/main/init_memory/templates/memory-sase.template.md`) | Document clearly: *"Whenever your task reads, edits, plans against, or depends on another project or linked repo, run `sase memory read -p <target> AGENTS.md -r "<why>"` first — do not open `AGENTS.md` directly. Works even before `sase repo open`."* | Catches planning/research turns (like `dev` agents planning `sase`/`bob-cli` changes) that consult another project's memory without needing a full checkout. |
| **3. Cross-project `sase bead read` / `sase artifact read`** | **Keep stderr quiet.** Do not emit memory hints on every bead/artifact read. | Agents routinely inspect 5–10 cross-project beads for status; per-bead hints create alert fatigue without proportional benefit. |
| **4. Claude's silent `nested_memory` auto-load** (`src/sase/llm_provider/_claude_instruction_delivery.py`) | **Implementation verification item:** Verify whether Claude CLI's `claudeMdExcludes` supports workspace-scoped globs (`<ws>/sase/repos/**/{AGENTS,CLAUDE}.md`). If yes, exclude SASE's gitignored `sase/repos/` tree so Claude never silently double-loads 14.6 KB of duplicated `CLAUDE.md` alongside an audited read. (Never glob outside `sase/repos/`, preserving `instruction_delivery.py`'s safety rule for host subdirs.) | Eliminates silent provider-specific duplication and un-audited bypass on Claude. |
| **5. Compliance loop & reopen trigger** | Measure `audited_cross_project_agents_md_reads / opens_of_agents_md_repos` in `sase instructions readout` / `sase memory log`. **Reopen condition:** If measured compliance stays below 85% after 14 days of live runs post-skill-deploy, add a non-blocking soft advisory in `/sase_final` context (or `sase plan validate` for cross-project plans). Never hard-block raw `AGENTS.md` reads. | Mirrors `decisions:rosters-load-on-demand` and `decisions:corpus-before-mechanism`: measure real misses before adding enforcement friction. |

---

## 7. Recommended Solution & Phased Implementation Roadmap

Because this work spans `sase-core` and `sase` (two coordinated commits under `decisions:rust-core-required`) plus generated skills (`generated_skills.md`), implement it in **five clean, independently verifiable phases**:

1. **Phase 1 — `sase-core` audit schema & target query (`crates/sase_core`, `crates/sase_core_py`):**
   - Extend `MemoryReadWire` in `crates/sase_core/src/audit_query.rs` (schema v1..=4, `kind == "instructions"`, optional `target_project`, `target_repo_kind`, `target_root`, `deduplicated`).
   - Add `query_memory_target_audit` with literal `"target_project"` byte prefiltering on foreign logs + legacy pre-v4 inbound detection + multi-file source identity token; expose `memory_target_audit_query` in `sase_core_py/src/memory_history/`.
   - Update `crates/sase_core/src/agent_stats/activity.rs` to qualify cross-project memory categories without double-counting.
   - Pass `just check` in `sase-core`, land, and ratchet `sase-core-revision.txt` in `sase` (`just ratchet-core-revision`).
2. **Phase 2 — Python CLI target resolution, deduplicated `AGENTS.md` reader & v4 reader-owned audit log (`src/sase/memory/`):**
   - Upgrade `cli_common.py` to 3-tier resolution (`-p` opened clone → enabled project → linked repo primary; plus `-C/--dir <path>`).
   - Add `AGENTS.md` selector + `src/sase/memory/project_memory.py` deduplicated renderer (reusing `collect_memory_root_units`, `linked_entries_from_config`, `generated_memory_note_relative_paths`, `task_types` diff, `-p`/`-C` hint rewriting, `-F/--full` opt-out, hand-written `AGENTS.md` verbatim fallback) and unlock cross-project individual `type: core` reads in `_read_log_paths.py`.
   - Update `_read_log_models.py`, `_read_log_events.py`, `cli_read.py`, `memory_read_report.py`, and `_read_log_query_facade.py` to resolve `reader_project` from `artifacts_dir`/host marker (eliminating rogue dirs & Home misrouting) and write single canonical v4 rows.
   - Upgrade `sase memory log` (`cli_log.py`, `parser_memory.py`) with `-p/--project`, `-D/--direction`, short aliases, and outbound/inbound Rich panels.
3. **Phase 3 — TUI UX surfaces (`src/sase/ace/tui/`):**
   - Upgrade Agents-tab `MEMORY` lane (`_agent_memory_reads.py`, `_agent_memory_versions.py`, `_agent_display_header_memory_versions.py`) with `■`/`▣`/`◆` badges, `◇` standing-memory glyph, `dedup` chip, cross-project version chips, and working `[N]` hints.
   - Fix Clan `MEMORY` lane aggregation key collisions (`_agent_clan_disk_aggregation.py`) and wire version chips in `V` metadata pager (`_metadata_pager_document.py`).
   - Switch `MemoryPane` (`memory_panel_catalog.py`, `memory_panel_rendering_card.py`, `memory_panel_web_rendering.py`, `memory_pane_instructions.py`) onto `memory_target_audit_query` and show inbound cross-project read stats on notes, webs, core notes, and `INSTRUCTIONS → AGENTS.md`.
   - Update Admin Center Statistics (`statistics_pane_views.py`) to render cross-project memory accents and share.
4. **Phase 4 — Agent triggers, hints, skills, and docs (`src/sase/main/repo_handler_open.py`, `src/sase/macros/skills/`, `docs/`):**
   - Rewrite `_maybe_print_agents_hint` in `repo_handler_open.py` to emit `sase memory read -p <name> AGENTS.md -r "<why>"` or `-C <path>` (dropping `(cd <path> && ...)`).
   - Update `sase_memory_read.md`, `sase_repo.md`, `sase_project.md`, `memory-sase.template.md`, and CLI/workspaces docs; run `sase memory init` to regenerate committed `AGENTS.md`.
   - Verify Claude `claudeMdExcludes` glob support for `sase/repos/**/{AGENTS,CLAUDE}.md`; add cross-project compliance metrics to `sase instructions readout`.
   - **Post-landing deploy note (`generated_skills.md`):** After the PR lands on `master`, run `sase skill init --force` from a clean landed checkout so deployed provider skills pick up the new workflow.
5. **Phase 5 — Optional hygiene follow-up (separate small task if desired):**
   - Add a `sase doctor` check (or one-shot migration) to clean up the 4 legacy rogue directories (`bryan`, `bob`, `dotfiles`, `project`) and optionally backfill the 1,211 pre-v4 cross-project rows into reader logs. (Keep out of the critical path so Phases 1–4 stay lean.)

---

## 8. Sources & Verification Notes

- **Codebase inspected (`sase`):** `src/sase/memory/{cli_read.py,cli_show.py,cli_common.py,cli_log.py,cli_list.py,read_log.py,_read_log_models.py,_read_log_events.py,_read_log_paths.py,_read_log_query_facade.py,selector.py,selector_models.py,selector_notes.py,selector_render.py,render.py,memory_read_report.py,inventory.py}`, `src/sase/main/{parser_memory.py,memory_handler.py,repo_handler_open.py,parser_instructions.py,instructions_handler.py}`, `src/sase/main/init_memory/{config.py,root_rendering.py,root_rendering_notes.py,root_rendering_task_types.py,templates/memory-sase.template.md}`, `src/sase/instructions/{compile.py,sections.py,sections_assemble.py,sections_package.py,sections_units.py,_readout_build.py}`, `src/sase/amd/memory_units.py`, `src/sase/artifact_read_log.py`, `src/sase/artifact_cli/read.py`, `src/sase/project_accents.py`, `src/sase/project_display_names.py`, `src/sase/llm_provider/{instruction_delivery.py,_claude_instruction_delivery.py}`, `src/sase/ace/tui/{memory_reads.py,opened_workspaces.py,artifact_reads.py,memory_panel_catalog.py}`, `src/sase/ace/tui/modals/{memory_panel_load.py,memory_panel_view_card.py,memory_panel_rendering_card.py,memory_panel_web_rendering.py,memory_pane_instructions.py,statistics_pane_views.py}`, `src/sase/ace/tui/widgets/prompt_panel/{_agent_context.py,_agent_context_common.py,_agent_memory_reads.py,_agent_memory_versions.py,_agent_display_header_memory_versions.py,_agent_display_header_summary.py,_agent_clan_disk_aggregation.py,_agent_display_clan_sections_context.py,_agent_opened_workspaces.py}`, `src/sase/ace/tui/actions/agents/_metadata_pager_document.py`.
- **Codebase inspected (`sase-core`):** `crates/sase_core/src/audit_query.rs`, `crates/sase_core/src/agent_stats/activity.rs`, `crates/sase_core_py/src/memory_history/mod.rs`.
- **Prior SASE artifacts read:** `research:202612/opened_project_instruction_loading.md`, `plan:202612/opened_project_memory_hint.md`, `bead:sase-22p`, `bead:sase-27k`.
- **Governing decisions consulted:** `decisions:corpus-before-mechanism`, `decisions:instructions-per-invocation`, `decisions:readable-agents-md`, `decisions:rosters-load-on-demand`, `decisions:project-labels-never-keys`, `decisions:rust-core-required`, `decisions:memory-webs`, `decisions:webs-render-in-their-own-section`, `decisions:memory-links-are-authored`.
- **Diagram verification:** Both Mermaid figures were rendered with `@mermaid-js/mermaid-cli@12.0.0` under the Highlights PDF-mirroring strict neutral config (`DejaVu Sans`), visually inspected from exported PNGs for label legibility and zero crossings, and measured above the 75% PDF fit floor (Figure 1: 817.5 × 896 px, 79.9% fit; Figure 2: 795.0 × 908.1 px, 82.1% fit).
