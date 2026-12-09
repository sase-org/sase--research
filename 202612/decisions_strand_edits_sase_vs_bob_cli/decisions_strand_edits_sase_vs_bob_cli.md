# Can agents edit `decisions` strands directly in sase but not in bob-cli?

> **Research query:** Do we currently allow decisions memory strands to be modified
> directly for this project (sase) but not the bob-cli project?

_Checked 2026-12-09 against sase `4cb2ec9d0c`, bob-cli `e2cfb1cb`, sase-core `master`,
and the chezmoi-deployed agent skills and hooks._

## Short answer

**No.** Both projects have the same rule, and it says not to edit accepted records in place.

- **Same written rule.** Both `sase/memory/decisions.md` descriptors say: _"A record is
  immutable once accepted: if course changes, write a new record and mark the old one
  … never edited in place."_ The only in-place edit allowed is the supersession mark
  on the old record (`metadata.status`, `superseded_by`, and a `[[...]]` back-link).
- **Same permission gate.** Permission to write any memory at all comes from one global
  `/sase_memory_write` skill, with no per-project branches. A write needs one of three
  things: the user's prompt, an accepted plan memory decision, or a bead.
- **Neither project enforces it.** No check compares a record's body before and after
  an edit. The checks that do exist only warn, and they treat sase and bob-cli the same way.
- **In practice it runs the opposite way to your guess.** Since Nov 1, sase edited
  existing records 6 times, and 5 of those were supersession marks. bob-cli made 66
  such edits, and 36 of them changed the record's body.

## The rule, layer by layer

| Layer                                                   | What it does                                                                | sase                 | bob-cli              |
| ------------------------------------------------------- | --------------------------------------------------------------------------- | -------------------- | -------------------- |
| Web descriptor `sase/memory/decisions.md`               | States the rule: accepted records are immutable, so supersede them          | ✅ same sentence     | ✅ same sentence     |
| `/sase_memory_write` skill (one global copy)            | Allows a write only when the prompt, a plan memory decision, or a bead asks | ✅ same file         | ✅ same file         |
| Commit guard `memory_change_uncovered`                  | Warns when a plan-launched agent changes memory without coverage            | ⚠️ warns, project-agnostic | ⚠️ warns, project-agnostic |
| Web validator (`sase memory init`)                      | Warns on a malformed `status` / `superseded_by`; never reads the body        | ⚠️ warns only        | ⚠️ warns only        |
| `sase/sase.yml`, `.claude/` hooks, global Claude hooks  | Any rule about editing memory                                               | — none               | — none               |

```mermaid
---
title: "Can an agent edit an accepted decision record?"
accTitle: "Decision-record edit routing, identical in sase and bob-cli"
accDescr: "An unauthorized change becomes a memory task bead. An authorized change may only add a supersession mark in place; anything else is a new record. An in-place body edit breaks the rule, but no check detects it."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 10
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Is the edit authorized?**`"}}
  Q2{{"`**Only a supersession mark?**`"}}
  BEAD["`**File a memory task bead**<br/>leave the note alone`"]
  MARK["`**Edit in place**<br/>status + superseded_by<br/>+ back-link`"]
  NEW["`**Write a new record**<br/>then mark the old one`"]
  GAP["`**Nothing detects it**<br/>no check compares bodies`"]
  Q1 -->|"No"| BEAD
  Q1 -->|"Yes: user prompt, plan<br/>memory decision, or bead"| Q2
  Q2 -->|"Yes"| MARK
  Q2 -->|"No"| NEW
  Q2 -.->|"rule broken: body<br/>rewritten in place"| GAP
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class Q1,Q2 decision
  class BEAD,MARK,NEW outcome
  class GAP risk
```

_Figure: sase and bob-cli follow this same route. An approved edit should either add a
supersession mark or write a new record. Nothing catches the dashed path, where an
accepted record's body is rewritten in place._

## What actually happens

How often each repo edited an **existing** decision record between 2026-11-01 and
2026-12-09 (`█` = 1 file edit):

```text
             supersession mark (allowed)        other in-place edit (rule says no)
sase     6   █████ 5                            █ 1
bob-cli 66   ██████████████████████████████ 30  ████████████████████████████████████ 36
```

| Since 2026-11-01                       | sase | bob-cli |
| -------------------------------------- | ---: | ------: |
| Records in the web (today)             |   32 |     116 |
| Commits adding a new record            |    2 |      64 |
| Commits editing an existing record     |    3 |      53 |
| Distinct existing records edited       |    5 |      38 |
| File edits that add a supersession mark |    5 |      30 |
| Other in-place file edits              |    1 |      36 |

Some typical "other" edits:

- **sase, the only one:** `ac3f1d2884` rewrote the **Why** paragraph of
  `rosters-load-on-demand`. That commit came from the same epic that created the
  record, as part of landing it.
- **bob-cli:** `8426786c` fixed a commit SHA in `capture-keystrokes-have-latency-budgets`
  and replaced its "Open: … owed" text with new benchmark evidence. `0343abcc`
  ("strand corrections") and `3b04a065` ("correct decision record") also fix records
  in place.

Across all history the pattern holds. sase made 27 file edits to existing records.
Most came from mechanical sweeps, such as authoring `[[links]]`, the xprompt → macro
and `sase_pipe` → `sase_handoff` renames, and the move to on-demand rosters. bob-cli
made 104, many of them substantive corrections. One likely driver, which is an
inference: bob-cli's descriptor also says records _"cite checkable evidence,"_ and
agents tend to update that evidence where it already sits.

_Counting method: `git log --diff-filter=M -- sase/memory/decisions`. An edit counts as
a "supersession mark" when its diff adds a `superseded_by` line. Everything else counts
as "other", which mixes mechanical fixes with real corrections. Some of these edits may
have been covered by plan memory decisions. That would make them authorized writes, but
they still break the descriptor's immutability rule._

## If you want the projects to differ

Today you can't make them differ through configuration. The only switch is wording, and both
descriptors already use the same sentence. A real per-project rule would need a new
mechanism, for example a descriptor field that makes the validator or the commit guard
compare an accepted record's body. Under the Rust core boundary, that logic belongs in
sase-core.

## Sources

- sase `sase/memory/decisions.md`, bob-cli `sase/memory/decisions.md`: the immutability
  sentence. sase added it in `0adb544096` (2026-08-24), bob-cli in `f04377a0` (2026-09-30).
- Global skill `/sase_memory_write` (chezmoi `home/dot_claude/skills/sase_memory_write`,
  source `src/sase/macros/skills/sase_memory_write.md`): one shared copy with no project
  conditionals.
- `src/sase/finalizers/commit_memory_guard.py`: advisory `memory_change_uncovered` that
  never blocks and checks only plan-launched agents.
- `src/sase/memory/web/validation.py`: `_supersession_warnings` checks metadata shape
  only.
- sase-core: no `.rs` check for decision-record immutability. The memory hits under
  `plan/decisions/` are plan memory-decision coverage, not body comparison.
- Neither `sase/sase.yml` has a memory-edit setting. bob-cli has no `.claude/` directory, and
  the global `~/.claude/settings.json` PreToolUse hooks only cover plan mode,
  AskUserQuestion, and raw sudo.
