# Audited reads of another project's memory

**Question.** How should an agent read another SASE project's memory, without copying it, so the read is audited and visible on the screens Bryan already uses?

**Date:** 2026-12-29. **Bead:** `sase-27k`. **Evidence:** `sase memory read` and its audit log in this repo, the Rust audit query in sase-core (`crates/sase_core/src/audit_query.rs`), the Agents-tab MEMORY lane, and the 2026-12-21 report `research:202612/opened_project_instruction_loading.md`.

## Recommendation

Keep `sase memory read`. Teach one new flag, `--layer project`, and index the read on the agent that asked. Do not add a command, do not copy notes, and do not inject a second instruction bundle.

After `sase repo open` of another project's checkout, the agent runs one audited project-layer read before it reads or edits anything else there. It then reads a reference note only when that note's own trigger matches the work. Both reads resolve inside the other project's `sase/memory/` and its committed `AGENTS.md`. Home memory stays in the agent's own bundle.

```bash
sase memory read -p fleet --layer project -r "Opened fleet; load its project memory before editing"
sase memory read -p fleet fleet_alerting.md -r "Need the alert routing rules before changing the opened fleet repo"
```

The canonical audit row stays in the source project's `memory_reads.jsonl`, which is where version history and that project's note card already look. A second row, the same metadata and no note body, is appended to the reader project's `memory_read_borrows.jsonl`. The agent's MEMORY lane reads that index. The lane can say `fleet · fleet_alerting.md` without scanning every project.

This is a good idea. The smaller hint work from 2026-12-21 has landed. What remains is the hole that report deferred: the project layer is still a raw file read, and a `-p` read is filed where the agent's own screen does not look.

## What happens today

`sase repo open` of a foreign checkout prints two stderr lines from `_maybe_print_agents_hint` (`src/sase/main/repo_handler_open.py`). The first says to read that checkout's `AGENTS.md` with whatever file tool the agent has. The second, when `sase/memory/` is present and the checkout matches an enabled project, names `sase memory read -p <project> <note>`. The agent's own checkout is skipped. `/sase_repo` and `/sase_memory_read` already teach that `-p` form. Those are the two small recommendations from `research:202612/opened_project_instruction_loading.md`, and they are in the tree.

Three gaps are still open.

**The project layer is unaudited.** Core notes are rejected by `sase memory read` with "always-loaded context" (`src/sase/memory/_read_log_paths.py`). That sentence is true for the launch project. It is false for every other project. The only way to get fleet's core memory, reference index, and web "read when" lines is to open `AGENTS.md` or `CLAUDE.md` as a file. `sase repo log` records the open. Nothing records the read. `sase instructions render` is the wrong substitute: its `-p` is `--parity`, and a render from the other checkout includes the home, package, and provider layers the agent already has (`decisions:instructions-per-invocation`, `decisions:readable-agents-md`).

**A real `-p` read is invisible on the agent who made it.** `handle_memory_read_command` stores the event under `view.project_name`, the target. `append_memory_read_event` writes `~/.sase/projects/<target>/memory_reads.jsonl`. The Agents-tab loader (`src/sase/ace/tui/memory_reads.py`) opens only the log for the agent's own launch project. An agent launched in sase who reads fleet's notes leaves a row Bryan can find with `sase memory log` inside fleet, and a blank MEMORY lane on the agent. Version chips would resolve correctly if the row were shown: `scope_for_event` uses `event.project`, then the read's cwd (`src/sase/ace/tui/widgets/prompt_panel/_agent_memory_versions.py`). The row never reaches that function.

**`-p` still mixes in home.** Selector resolution searches the target project and then home (`resolve_memory_selector_batch`). A note that exists only under `~/sase/memory/` succeeds, is labeled with the other project's name, and is logged in that project's file. The agent already received home in its own bundle. The read duplicates that text and attributes it to the wrong project.

`decisions:corpus-before-mechanism` is why the December 21 report stopped at the hint. The corpus it asked for is now specific: agents are told to read another project's `AGENTS.md` by hand, reference reads already go through an audited command, and that command's row does not reach the surface that means "what this agent read." The mechanism that fits is the audited read, extended. A retriever, a keyword trigger, or a second bundle does not fit.

```mermaid
---
title: "When should an agent read another project's memory?"
accTitle: "When to read another project's memory"
accDescr: "An opened checkout with project memory gets one audited project-layer read, then a reference note only when the task enters that note's domain."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 12
    wrappingWidth: 220
---
flowchart TD
  OPEN["`**Opened a checkout**`"]
  Q1{{"`**Has sase/memory?**`"}}
  SKIP["`**Ordinary repo**<br/>no project memory`"]
  Q2{{"`**Own launch project?**`"}}
  OWN["`**Already loaded**<br/>reference notes by name`"]
  LAYER["`**One layer read**<br/>audited, project only`"]
  Q3{{"`**Note's domain matches?**`"}}
  REF["`**One note read**<br/>-p, no home fallback`"]
  STOP["`**Stop**<br/>do not copy notes`"]
  OPEN --> Q1
  Q1 -->|No| SKIP
  Q1 -->|Yes| Q2
  Q2 -->|Yes| OWN
  Q2 -->|No| LAYER
  LAYER --> Q3
  Q3 -->|Yes| REF
  Q3 -->|No| STOP
  REF --> STOP
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class OPEN,LAYER,REF focus
  class Q1,Q2,Q3 decision
  class OWN,STOP outcome
  class SKIP muted
```

*Figure 1. Read another project's memory at two times: once for its project layer after opening the checkout, and again for a reference note only when that note's domain matches the task. Measured with mermaid-cli 12.0.0 at 662.6×1072.0 px, fit 83.3%.*

## Requirement adjustments

These change the bead's wording. Each one is load-bearing.

1. **Use the existing command.** The bead allows a new command or the current one. Add `--layer project` to `sase memory read`. A new top-level command would split the skill agents already follow.
2. **The project-layer read replaces the raw `AGENTS.md` read.** The open hint stops saying "Read AGENTS.md." Doing both shows the same projection twice. The committed `AGENTS.md` is the layer (`decisions:readable-agents-md`). The command prints that file. It does not call `sase instructions render`, whose `-p` means parity and whose body repeats layers the agent already holds.
3. **A cross-project read does not fall through to home.** Home is already in the launch bundle. If the selector exists only at home, fail with a line that tells the agent to read it without `-p`. This applies whenever the reader's launch project and `-p` name differ, even if the agent omits `--layer project`. Same-project reads keep today's project-then-home order.
4. **Foreign core notes are not separate selectors.** They arrive inside the one layer read. A direct `sase memory read -p fleet gotchas.md` of a core note fails and points at `--layer project`. Current-project core notes stay refused.
5. **The audit of record is one row on the source project.** The reader gets a pointer row so its lane can see the read. The pointer stores the audit metadata. It does not store the note. "Without duplication" means the notes stay in the project that owns them.
6. **Pull, on the two occasions in Figure 1.** Do not inject the other project into the launch bundle, and do not read foreign memory at the start of every turn. The agent's own project is already loaded. A checkout with no `sase/memory/` has nothing to read.
7. **Do not intercept file-tool reads of `sase/memory/`.** The command and the two skills are the enforcement. A provider hook that tries to audit every file open is a second mechanism, and it breaks as soon as the provider adds a tool.

Claude sometimes attaches a nested `CLAUDE.md` under `sase/repos/` on its own (the December 21 report saw this for sase-core, and also saw it fail to attach). `sase_owned_instruction_paths` excludes exact host-root paths and is documented as never a glob. Leave that alone until the new audit and a transcript show the double load happening often. Exact excludes for linked-repo paths known at launch can wait for that evidence.

## The command

```bash
sase memory read -p <project> --layer project -r "<why>"
sase memory read -p <project> <selector> [<selector> ...] -r "<why>"
```

`--layer project` with no selectors prints the target's committed `AGENTS.md`, prefixed by one header in the same family as today's batch headers:

```text
---------- PROJECT LAYER: fleet
```

The header is the boundary. The body is the file, so the reference index and the web "read when" lines arrive with the core notes. Byte count and the file's blob OID are recorded. The path stored on the event is `AGENTS.md`. There is no memory note with that path, so the log stays unambiguous.

On the reader's own launch project, `--layer project` with no selectors fails: "project layer is already in your instructions." Reference notes are unchanged.

Selectors passed with `-p <other>` resolve only under that project's `sase/memory/`. A home target that a project note would have inlined becomes a reference line: "home memory; read it without -p." The batch still fails closed when any requested selector is unknown.

Suggested errors, same voice as today's `sase memory read:` line:

```text
sase memory read: fleet has no memory file fleet_alerting.md.
Home has fleet_alerting.md. Read it from your own project, without -p.

sase memory read: gotchas.md is part of fleet's project layer.
Read it with: sase memory read -p fleet --layer project -r "<why>"

sase memory read: gotchas.md is core memory of this project and is already in your instructions.
```

The open hint becomes two lines and drops the file-tool instruction:

```text
For fleet's project memory, run `sase memory read -p fleet --layer project -r "<why>"` before reading or editing other files.
For a reference note, run `sase memory read -p fleet <note> -r "<why>"`.
```

When the checkout cannot be verified as an enabled project, keep today's `(cd <path> && sase memory read …)` form and add `--layer project` to it. The lane chip below is guaranteed for a resolved `-p`. The `cd` form keeps today's best-effort log.

Update the skill sources `src/sase/macros/skills/sase_memory_read.md` and `src/sase/macros/skills/sase_repo.md` in the same change. The generated copies follow `sase skill init` after the source lands.

## One event, two screens

```mermaid
---
title: "Where does one cross-project read show up?"
accTitle: "Cross-project read audit routing"
accDescr: "The canonical event stays in the source project's log. A pointer row in the reader project's borrow index feeds the agent lane. Version chips use the source repo."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 10
    wrappingWidth: 200
---
flowchart TD
  CMD["`**memory read -p fleet**`"]
  SRC["`**fleet log**<br/>canonical event`"]
  BOR["`**sase borrow index**<br/>pointer row`"]
  CARD["`**fleet note card**`"]
  LANE["`**MEMORY lane**<br/>fleet · path`"]
  CHIP["`**Version chip**<br/>fleet history`"]
  CMD ==> SRC
  CMD -.-> BOR
  SRC --> CARD
  SRC --> CHIP
  BOR --> LANE
  LANE --> CHIP
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class CMD,SRC focus
  class CARD,LANE,CHIP outcome
  class BOR muted
```

*Figure 2. The solid arrow is the audit of record. The dashed arrow is a pointer row in the reader's project. Neither file stores the note body. Version chips follow `event.project`, which remains the source. Measured with mermaid-cli 12.0.0 at 466.4×454.0 px, fit 100%.*

Write the canonical row first, under the source project, schema version still 3. Print the body only after that write succeeds. That is the contract `sase memory read` already has. Then append the same JSON object to `~/.sase/projects/<reader>/memory_read_borrows.jsonl`. If the pointer write fails, print the body anyway and warn on stderr. The source log is the record. A missed index is a display bug, and it must not hide the note the agent asked for.

The reader's project comes from `SASE_AGENT_PROJECT_FILE`, then from the launch workspace recorded for the agent. It does not come from the current directory. Agents `cd`. When the launch project cannot be resolved, skip the pointer and skip the home cut. The canonical row is still written on the target.

Add `reader_project` as an extra JSON key. Leave `schema_version` at 3 and leave `kind` as `note`, `web`, or `strand`. The project-layer event uses `kind: "note"` and `canonical_path: "AGENTS.md"`. This constraint is mechanical. sase-core's `memory_row_from_mapping` drops a row whose schema is outside 1..=3, and drops a `kind` other than `note`, `web`, or `strand`. A schema 4 row or an `instructions` kind would never appear on the MEMORY lane until a core pin moved. Unknown keys are ignored, so `reader_project` survives in the file and is stripped when the lane rehydrates through the Rust wire. The lane therefore treats "this row came from `memory_read_borrows.jsonl`" as the borrowed signal. Python's own log parser should keep `reader_project`, because `sase memory log` reads the file in Python.

A later core change can pass `reader_project` through `MemoryReadWire` when a second client needs it. The TUI does not need that to ship. `decisions:rust-core-required` still holds for the query itself: v1 calls the existing `query_memory_audit` twice.

Two reads of the same note are two events. The skill says to read the layer once. If an agent reads it twice, the lane shows both, which is the point of an audit.

## How it should look

The MEMORY lane already speaks in one voice: a `◇` glyph in `#5FD7FF`, the path in `#87D7FF`, the reason on the next line, at most five rows, and a version chip at the end (`≡ now`, `v3 ⟲ 1 newer`, `◌ uncommitted at read`). Borrowed rows join that voice. They add the source project's `PROJECT_NAME` in a dim prefix (`decisions:project-labels-never-keys`). A new glyph or a new hue would make a memory read look like a different kind of object.

```text
MEMORY  2 reads · 2 files · 1 borrowed
  14:02  ◇  [1] generated_skills.md                         ≡ now
         why: Need the skill workflow before editing sources
  14:06  ◇  [2] fleet · AGENTS.md                           ≡ now
         why: Opened fleet; load its project memory before editing
```

`fleet ·` is dim. `AGENTS.md` stays the cyan path. The header's `· 1 borrowed` is dim and disappears when the count is zero, so a normal agent looks exactly as it does today. Truncate the path before the project name. The numbered hint still opens the version the agent saw, and the chip resolves against fleet's history because `event.project` is fleet. The lane merges the local log and the borrow index by event id, keeps the newest 50, and reuses the existing identity cache and half-second throttle. It stats two files. It does not walk other projects. That walk would put I/O back on the j/k path the loader was written to avoid.

| Surface | What changes | What stays |
| --- | --- | --- |
| MEMORY lane | Borrowed rows as `name · path`, dim `N borrowed` in the header | `◇`, cyan path, reason line, five-row cap, version chips |
| Memory panel note card | Last-read line gains `borrowed · <reader project>` when `reader_project` is set | Local reads keep agent, reason, and age |
| Memory panel scope ring | Nothing | `p` / `P` already visits every enabled project by `PROJECT_NAME` |
| `sase memory log` | `-p <project>`, and a Reader line on drill-down when `reader_project` is set | Path and agent summaries count the canonical log only |
| `sase memory read` output | `---------- PROJECT LAYER: <name>` before a layer body | Batch headers, frontmatter stripping, children, fail-closed batches |
| Repo-open stderr | The two command lines above | Stdout remains the checkout path alone |
| Deferred read report | Reproduced command keeps `-p <source>` | Built from the canonical event, still non-auditing |

The memory panel card reads Python's summary of the source log, which already updates when a foreign agent reads a note. The new words are only the borrowed marker. A local read does not grow a badge.

`sase memory log` has no `-p` today, unlike `read`, `show`, and `web`. Add it, resolved the same way as those commands. A borrowed section is unnecessary on the source project: the canonical rows are already there. The drill-down (`--id`) is where `Reader: sase` belongs, beside the cwd that is already printed.

Empty states stay quiet. Omit the borrowed count, the Reader line, and any "none" panel when there is nothing to say.

## What I would not build

- **A new command family.** `sase project memory`, `sase instructions render -p`, and a reserved selector named `instructions` all collide with something that already exists. `--layer project` is one flag on the command agents run.
- **Copying notes into the reader project, or caching bodies.** Two copies drift. The blob OID on the event is the version the agent saw.
- **Injecting the other project's bundle at open.** The December 21 measurement on tailnet was 8,982 bytes for a full bundle and 7,962 for `AGENTS.md`. The difference was home plus the provider contract. A second bundle repeats those and breaks the one-bundle-per-invocation rule.
- **Printing `AGENTS.md` on stderr.** Repeat opens would dump it every time. The hint names the command. The command prints the file once, audited.
- **Scanning every project's log to paint one lane.** The borrow index is one extra file next to the log the lane already opens.
- **A schema bump or a new `kind` in v1.** Both current parsers drop those rows. The lane would go blank for the reads this work exists to show.
- **Retrieval.** No keyword trigger, no automatic "you might want fleet's notes," no cross-project link graph. Figure 1 is the whole policy.

## Acceptance

- A `-p fleet` read from an agent launched in sase appends one row to fleet's `memory_reads.jsonl` and one pointer to sase's `memory_read_borrows.jsonl`. The pointer has the same id and no note body.
- That agent's MEMORY lane shows `fleet · <path>` and a version chip resolved in fleet's repository.
- Fleet's note card counts the read. With `reader_project` set, the last-read line says it was borrowed.
- `--layer project` on fleet prints fleet's `AGENTS.md` and records `canonical_path: AGENTS.md`. The same flag on the launch project fails before any write.
- A home-only note requested with `-p fleet` fails and names the home path. A same-project read of that note still succeeds.
- A core note of the launch project is still refused. A core note of fleet, requested by name, points at `--layer project`.
- An unattributed `sase memory read` still exits before printing.
- Rows with schema 1–3 and no `reader_project` still load, and the lane shows them as local.
- `sase repo open` stdout is still only the path. Stderr names the two commands and does not say to open `AGENTS.md`.
- `sase memory log -p fleet --id <id>` shows the reader project.

## Sources

- `src/sase/main/repo_handler_open.py` — `_maybe_print_agents_hint`, `_verified_memory_project`.
- `src/sase/memory/cli_read.py`, `selector.py`, `_read_log_paths.py`, `_read_log_events.py` — resolve, reject core, append under `event.project`. Schema stays in `{1, 2, 3}`.
- `src/sase/ace/tui/memory_reads.py` — the lane opens the launch project's log only.
- `src/sase/ace/tui/widgets/prompt_panel/_agent_memory_reads.py` and `_agent_memory_versions.py` — lane shape and `scope_for_event`.
- `src/sase/main/parser_memory.py` — `log` has no `-p`. `src/sase/main/parser_instructions.py` — render's `-p` is `--parity`.
- sase-core `crates/sase_core/src/audit_query.rs` — `memory_row_from_mapping` drops unknown schemas and unknown kinds, and ignores unknown keys.
- `src/sase/llm_provider/instruction_delivery.py` — `sase_owned_instruction_paths` is exact paths.
- Decisions: `corpus-before-mechanism`, `instructions-per-invocation`, `readable-agents-md`, `project-labels-never-keys`.
- Prior report: `research:202612/opened_project_instruction_loading.md` (2026-12-21). Its hint and skill edits are in the tree. Its deferred audited project-layer read is this design.
