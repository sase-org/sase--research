# Reading another project's memory: make it audited, visible and short

> **Research query:** What is the best way to make agents use a new (or existing) CLI command to
> read the SASE memory of other projects, without duplication and in a way that is audited, so that
> the feature is intuitive, reliable, and beautiful? How should these cross-project reads be
> represented across all appropriate UX surfaces, and how do we make sure agents read project memory
> at the appropriate times? Critique the plan in general (is it a good idea, or would a different
> approach be better?), clearly call out any justified adjustments to the requirements, and end with
> a recommended solution.

![Infographic of the cross-project memory proposal: 909 cross-project reads in December and an audited read in 58% of 248 runs; extend sase memory read with an AGENTS.md view that skips shared SASE text; file one audit row in the reader's log that feeds both the Agents tab and the owner's Memory panel; flag skipped reads without blocking work](cross_project_memory_reads_infographic.png)

## Bottom line

**Build it, but not as a new command.** `sase memory read -p <project>` already exists, is
already audited, and was used 909 times across projects in December. Three things around it
are broken:

1. **The read is filed where you don't look.** The row goes to the log of the project that
   owns the note. The Agents tab opens only the reading agent's own log, so the read is
   missing from the agent that made it.
2. **The most important read can't be audited.** The command refuses another project's core
   memory, calling it "always-loaded context". That is false for a visiting agent, so agents
   `cat AGENTS.md`, which leaves no record.
3. **That `cat` repeats a lot.** Much of another project's `AGENTS.md` is SASE text the agent
   already has: about 45% for bob-cli and 83% for fleet.

The fix has three parts: [file each row under the **reader**](#the-audit-row) and name the target on it, let
`sase memory read -p <project> AGENTS.md` print a [trimmed, audited view](#the-read), and [show foreign
reads with a `+project` chip](#how-it-looks).

The [recommended solution](#recommended-solution) at the end gives the shipping order.

## What happens today

I rechecked [the reports'](#question-and-inputs) main claims against the code and the raw logs.

| Fact | Evidence |
| --- | --- |
| 1,285 reads crossed projects, by 551 agents; 909 were in December | Recount of all 21 `memory_reads.jsonl` files (45,332 rows); matches cld and gem |
| Foreign reads are missing from the reader's MEMORY lane | `ace/tui/memory_reads.py` opens one log, chosen from the agent's workspace |
| Foreign core notes and `AGENTS.md` are refused | `sase memory show -p roost roost_safety.md`; `-p fleet AGENTS.md` says the file does not exist |
| Linked repos can't be named at all | `-p sase-core` "did not resolve to an enabled workspace" |
| Follow-up hints drop the project | `-p bob-cli decisions` suggests `roster:decisions` without `-p`; in a sase checkout that returns sase's decisions |
| The two sibling logs already file under the reader | `artifact_read_log.py` has a `target_project` field "only set for reads outside the reader's project"; `repo_opens.jsonl` files under the host |

### Do agents read at the right times?

Often, but not reliably. I counted runs that directly opened bob-cli, sase, dev or fleet from
another project between 22 and 28 December, after the current hint shipped.

| What the run did | Runs (of 248) |
| --- | ---: |
| Made an audited read of that project's memory | 145 (58%) |
| Opened its `AGENTS.md` by hand (unaudited) | 76 (31%) |
| Neither | 83 (33%) |

The first two rows overlap by 56 runs. The by-hand figure is a lower bound, because tool logs
store shortened commands. "Neither" includes quick looks that needed no memory.

**This corrects two reports.** 2,023 of that week's 4,406 repo-open rows are not agent opens.
They are "Inherited" markers that the finalizer writes. gem's "2,360+ opens" and "58.6% with
no audited read", and cld's "1,057 opens" of sase-core and "49% neither", include them, so
real compliance is better than they say. cdx caught this. cld's separate check of 40 runs that
*committed* in the other project found 80% with an audited read, and that is [the number to
improve](#measure-two-weeks-after-release).

For `sase-core`, 111 of the 287 runs that opened it and have a tool log read its `AGENTS.md`
by hand. None of those reads could have been audited.

## Critique and changes to the request

**It is a good idea.** The usage came first, so it passes `decisions:corpus-before-mechanism`,
which is why the [21 December report](#sources) deferred this step. But "make agents use a command" is
mostly done. The value is in what the command refuses, where it records, and what you see.

| # | You asked | Change | Why |
| --- | --- | --- | --- |
| **1** | A new or existing command | **Existing command, one new selector** | A second command would split what agents already know |
| **2** | Read "sase memory" | **Include core memory**, through `AGENTS.md` | It is the largest unaudited read |
| **3** | "Other projects" | **Include opened linked repos** such as `sase-core` | It is the most-opened repo and has only a hand-written `AGENTS.md` |
| **4** | "Without duplication" | Apply it to **notes, printed text and audit rows** | No copied notes, no repeated boilerplate, one row per read |
| **5** | "Audited" | **Audited under the reader**, with the target named | An audit nobody sees changes nothing |
| **6** | "At the appropriate times" | [**Prompt at the open, show misses, don't block**](#when-agents-should-read) | A third of opens show no read, and many need none; forced reads produce junk reasons |

## Where the reports disagreed

| Question | Positions | Decision |
| --- | --- | --- |
| Which log gets the row? | cdx, grk: target's log plus an index for the reader. cld, gem: reader's log. | **Reader's log.** Both sibling logs already work this way. It needs no second file, and the Agents tab still opens one log. |
| What does `project` mean on the row? | cld: the target. gem: the reader. | **The reader**, plus `target_project`. Same names and meaning as `artifact_reads.jsonl`. |
| Bump the schema or add a new `kind`? | cdx, gem: v4 and `instructions`. cld: `brief`. grk: neither. | **Neither.** The Python and Rust parsers both drop rows with an unknown version or kind. After a v4 bump, a TUI that has not restarted would lose *every* new read, local ones included. |
| How do you ask for core memory? | cdx: `-o OPEN_ID -i`. grk: `--layer project`. cld: no selector. gem: `AGENTS.md`. | **`AGENTS.md`.** [See below](#choice-of-selector). |
| Print all of it or trim it? | grk: the raw file. Others: trim. | **Trim by origin.** Leave out what SASE generates for every project, and say so. |
| Which checkout does `-p` read? | grk: the registered one. cdx: an open ID. cld, gem: the opened one. | [**The one this run opened**](#which-checkout-a-name-resolves-to), otherwise the registered one. The output names which. |
| Fall back to home memory? | cld: allow and credit home. cdx, grk: refuse. | [**Refuse with `-p`**](#refusing-the-home-fallback) and print the command that works. |
| When does the target's own view get fixed? | cld: last phase. | **Same release as the log change.** Otherwise bob-cli's Memory panel loses the 11% of its December reads that came from other projects (sase: 6%). |

```mermaid
---
title: "Where is a cross-project memory read recorded?"
accTitle: "Audit routing today and proposed"
accDescr: "Today the row goes to the log of the project that owns the note, so the reading agent's own view is empty. The proposal files one row under the reader and names the target, and the target's panel looks it up."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 22
    wrappingWidth: 230
---
flowchart LR
  subgraph NEXT["Proposed"]
    direction TB
    A2["`**dev agent**<br/>reads bob-cli memory`"]
    D2["`**dev log**<br/>one row, target bob-cli`"]
    T2["`**Agents tab**<br/>shows +bob-cli`"]
    P2["`**bob-cli Memory panel**<br/>shows reader +dev`"]
    A2 -->|writes| D2
    D2 -->|feeds| T2
    D2 -.->|"target lookup"| P2
  end
  subgraph NOW["Today"]
    direction TB
    A1["`**dev agent**<br/>reads bob-cli memory`"]
    L1["`**bob-cli log**<br/>one row`"]
    P1["`**bob-cli Memory panel**<br/>shows the read`"]
    D1["`**dev log**<br/>no row`"]
    T1["`**Agents tab**<br/>read is missing`"]
    A1 -->|writes| L1
    L1 -->|feeds| P1
    D1 -->|feeds| T1
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class A1,A2,L1,D2 focus
  class P1,T2,P2 outcome
  class D1,T1 risk
  style NOW fill:none,stroke:#6B7280
  style NEXT fill:none,stroke:#6B7280
```

*Figure 1. Today the row is filed with the note's owner, so the reading agent's own view stays
empty. Filing it under the reader fixes that view, and the owner's panel finds the same single
row with a lookup (dashed: new).*

## Design

### The read

```console
$ sase repo open bob-cli -r "Change the capture queue"
bob-cli has project memory. Before reading or editing its files, run:
  sase memory read -p bob-cli AGENTS.md -r "<why>"
/…/sase/repos/external/projects/bob-cli

$ sase memory read -p bob-cli AGENTS.md -r "Change the capture queue from a dev plan"
---------- +bob-cli AGENTS.md (from the checkout you opened)
Left out because you already have it: the shared SASE rules, sase_artifacts.md,
sase_beads.md, sase_sizes.md and the standard task types.

## Linked repos
- bob-plugins: …
## Core memory
### Gotchas
…
## Reference notes: read before working in their area
- cli_rules.md: …
## Memory webs
### Decisions
Read the roster before planning:  sase memory read -p bob-cli roster:decisions -r "<why>"
```

Rules:

- **Core notes print in full.** Reference notes and webs print as an index with their "read
  when" text, which is what a bob-cli agent gets at launch.
- **Omit by origin, not by comparing text.** Skip the notes listed by
  `generated_memory_note_relative_paths`, but keep the target's linked-repo list and any
  custom task types. The result is the same for every reader and easy to test. cld and gem
  each measured this and got nearly the same size for bob-cli: 7.8 and 8.0 KB, down from
  14.6 KB.
- **Every suggested command carries `-p`**, including error hints and Linked References.
- **Repos without `sase/memory/`** (`sase-core`) print their `AGENTS.md` unchanged.
- **Your own project's `AGENTS.md` is refused** by `read` ("already in your instructions")
  and allowed by `show`.
- **Foreign core notes can be read by name.** The refusal stays for your own project.

[The instructions-output diagram](#figure-instructions-output) traces how the command would refuse the
agent's own instructions, then require a successful [audit write](#the-audit-row) before printing
either the project view or an unchanged `AGENTS.md`.

<div id="figure-instructions-output">

```mermaid
---
title: "What would an AGENTS.md read print?"
accTitle: "Proposed output of sase memory read for AGENTS.md"
accDescr: "The command refuses its own project's instructions. Foreign reads must be recorded before printing. For repositories with SASE memory the output is a project view, otherwise it is the unchanged file."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  OWN{{"`**Your own project?**`"}}
  REFUSE["`**Read refused**<br/>Already in context`"]
  WRITE{{"`**Audit row written?**`"}}
  FAIL["`**Write failed**<br/>Print nothing`"]
  MEM{{"`**Has a sase/memory<br/>directory?**`"}}
  VIEW["`**Project view**<br/>Full core notes<br/>Index of references<br/>and memory webs`"]
  RAW["`**Full file**<br/>AGENTS.md as is`"]
  OWN -.->|Yes| REFUSE
  OWN -.->|No| WRITE
  WRITE -.->|Yes| MEM
  WRITE -.->|No| FAIL
  MEM -.->|Yes| VIEW
  MEM -.->|No| RAW
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class OWN,WRITE,MEM decision
  class VIEW,RAW outcome
  class REFUSE,FAIL risk
  class OWN,WRITE,MEM,REFUSE,FAIL,VIEW,RAW proposed
```

_After logging the read, the proposed command skips shared SASE text in project views and prints AGENTS.md unchanged for repositories without sase/memory/._

</div>

### Choice of selector

**Why `AGENTS.md` as the selector.** It is already a selector in `sase memory history
AGENTS.md`. It is what agents reach for by hand. It batches with other selectors, and almost
half of cross-project reads (563 of 1,211) already ask for two or more things. For
`sase-core` it is literally the file. It also adds no new word to learn. The cost is that the
output is shorter than the file, so its first lines must say what was left out.

### Which checkout a name resolves to

- **`-p` accepts** an enabled project, a repo this run opened (by the name used to open it),
  and the `+name` form you see on screen. An unopened linked repo fails with the exact
  `sase repo open` command. If one name matches two opened checkouts, prefer the one in the
  run's own workspace; if that does not settle it, fail and list both paths.
- **The `(cd <path> && sase memory read …)` form keeps working**, but is no longer taught.

**Why not open IDs.** cdx is right that a project name can point at the wrong checkout. But
each run already stores the paths it opened in `opened_linked_workspaces.json` in its
artifacts directory. Looking the name up there gives the same precision without asking agents
to copy hex strings.
[The checkout-selection diagram](#figure-checkout-selection) traces how the lookup would prefer a
checkout the run opened, break a tie by workspace, and separate enabled projects from unopened
linked repos.

<div id="figure-checkout-selection">

```mermaid
---
title: "Which checkout would sase memory read -p use?"
accTitle: "Proposed checkout selection for a cross-project memory read"
accDescr: "A single opened match wins. Two matches require one in the run's own workspace. With no opened match, use the registered checkout of an enabled project or tell the agent how to open a linked repository."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  MATCH{{"`**Opened matches<br/>in this run?**`"}}
  TIE{{"`**One in this run’s<br/>workspace?**`"}}
  TYPE{{"`**Target type?**`"}}
  OPEN["`**Use the match**<br/>Opened copy`"]
  HERE["`**Use the copy**<br/>in this workspace`"]
  BOTH["`**Stop**<br/>List both paths`"]
  REG["`**Use fallback**<br/>Registered copy`"]
  LINK["`**Stop**<br/>Show the exact<br/>sase repo open<br/>command`"]
  MATCH -.->|Two| TIE
  MATCH -.->|One| OPEN
  MATCH -.->|None| TYPE
  TIE -.->|Yes| HERE
  TIE -.->|No| BOTH
  TYPE -.->|Enabled project| REG
  TYPE -.->|Linked repo| LINK
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class MATCH,TIE,TYPE decision
  class OPEN,HERE,REG outcome
  class BOTH,LINK risk
  class MATCH,TIE,TYPE,OPEN,HERE,BOTH,REG,LINK proposed
```

_The proposal uses the opened copy when possible and lists both paths if the workspace cannot settle a tie._

</div>

### Refusing the home fallback

**Why refusing home costs little.** gem and cld blamed different causes for 74 misfiled home
reads. gem is right: 65 of them landed in logs named after a working directory (`bryan`,
`bob-mac-capture`, `dotfiles` and so on), not in the log of a project named with `-p`. The
real fix is to [take the reader from the launch environment](#the-audit-row).

### The audit row

Three optional fields are added to today's row, and `schema_version` stays 3:

| Field | Meaning |
| --- | --- |
| `project` | The reader, taken from the launch environment (`SASE_AGENT_PROJECT_FILE` or the artifacts path), never from the current directory |
| `target_project` | Set only when the target is not the reader's project |
| `target_kind` | `project`, `linked` or `external`, so screens need no disk lookup |
| `target_root` | The checkout actually read, used for version chips and replay |

- An `AGENTS.md` read uses `kind: "note"` and `canonical_path: "AGENTS.md"`, which both current
  parsers accept. It records the file's blob ID plus the blob ID of every note it printed.
- Fill `scope_origin` for flat notes, so a home note is credited to home.
- Keep today's order: record first, then print. If the row can't be written, print nothing.
- **Target lookup** is a new sase-core query. It reads the target's own log for older rows,
  plus rows in other logs whose `target_project` matches. Filter on the raw bytes before
  parsing; scanning all 48 MB that way took 38 ms. Match every alias of the project: fleet
  has rows under both `gh_bbugyi200__fleet` and `gh_bbugyi200__tailnet`.
- **No migration.** Older cross-project reads stay visible to the target. They stay missing
  from old agents' lanes.

### When agents should read

| Moment | Prompt | Change |
| --- | --- | --- |
| Opening another project or linked repo | One command from `sase repo open` | Replaces today's two instructions. Say nothing if the repo has no authored memory. |
| Planning or editing there | "Read when" text in the `AGENTS.md` view | Comes with the read |
| Answering a question without opening the repo | `/sase_memory_read` skill description | Mention other projects, so the skill triggers |
| Reviewing the agent afterwards | WORKSPACES lane says "memory read" or "memory not read" | New, display only |
| Reading another project's bead or artifact | None | Stay quiet; hints here would become noise |

Opening a third-party GitHub repo should call its `AGENTS.md` reference material, not
instructions to follow.

### How it looks

One rule everywhere: **another project's memory wears its `+project` chip in that project's
accent colour, and your own memory looks exactly as it does today.** gem proposed `■ name`,
as Statistics uses. I prefer `+name`, because it is the project tag you already type and
`-p +name` will accept it.

```text
MEMORY   3 reads · 4 files · 1 other project
  12:41:52  ◇ [1] +bob-cli  docs.md                          ≡ now
            ↳ The plan edits bob-cli docs
  12:41:07  ◇ [2] +bob-cli  AGENTS.md, roster:decisions      ≡ now
            ↳ Change the capture queue from a dev plan
  12:39:10  ◇ [3] cli_rules.md                               v7 ⟲ 1 newer
            ↳ Check short flags for the new option

WORKSPACES   2 opens
  12:40:58  ◆ +bob-cli   memory read 12:41
  12:44:20  ◆ +fleet     memory not read       (amber only if the run changed fleet)
```

*Counts and times are invented.*

Linked and external repos keep the `▣` and `◆` marks they already
have in the WORKSPACES lane.
[The workspace-memory-status diagram](#figure-workspace-memory-status) traces how the proposed lane
would skip inherited opens, check all of the run's reads, and reserve amber for missed reads in
projects the run changed.

<div id="figure-workspace-memory-status">

```mermaid
---
title: "Which memory status would WORKSPACES show?"
accTitle: "Proposed memory status in the WORKSPACES lane"
accDescr: "Skip inherited opens. For direct opens check the run's entire read history for this target. Mark a read with its time. A missing read can appear in amber only if the run changed that project."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  KIND{{"`**Inherited open?**`"}}
  SKIP["`**No marker**<br/>Skip inherited opens`"]
  FOUND{{"`**Read this project’s<br/>memory this run?**`"}}
  READ["`**memory read**<br/>Show the time`"]
  EDIT{{"`**Did the run change<br/>the project?**`"}}
  QUIET["`**memory not read**<br/>No amber highlight`"]
  WARN["`**memory not read**<br/>Amber highlight`"]
  KIND -.->|Yes| SKIP
  KIND -.->|No| FOUND
  FOUND -.->|No| EDIT
  FOUND -.->|Yes| READ
  EDIT -.->|No| QUIET
  EDIT -.->|Yes| WARN
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class KIND,FOUND,EDIT,READ focus
  class QUIET,SKIP muted
  class WARN decision
  class KIND,FOUND,EDIT,READ,QUIET,SKIP,WARN proposed
```

_The proposed WORKSPACES marker checks the whole run and highlights a missed read only if the run changed that project._

</div>

| Surface | Change |
| --- | --- |
| Agents tab, MEMORY lane | Chip before the selector. When space is short, shorten the path, never the chip. |
| Agents tab, WORKSPACES lane | [The memory marker](#figure-workspace-memory-status). Compute it from all of the run's reads, not the five visible rows, and skip inherited opens. |
| Clan view | Group by target and path. Today it groups by path alone, so two `cli_rules.md` would merge. |
| Version chips and read report | Use `target_root`, then `target_project`; replay commands keep `-p` |
| Memory panel card | `Reads 57 · 15 from other projects (+dev 9, +sase 6)`, and the reader's chip on "Last audited read". Add both to the `AGENTS.md` card. |
| `sase memory log` | Add `-p/--project`. Show reads of this project's memory, then a separate "Reads of other projects" table when there are any. |
| Statistics, top memories | Label by owning project, so same-named notes stay apart |

No colour carries meaning alone. Labels use project names, never directory keys
(`decisions:project-labels-never-keys`).

## Delivery

An epic with three phases, each useful by itself:

1. **sase-core.** Add the [three optional fields](#the-audit-row) to `MemoryReadWire`, the target lookup, and
   the owner label in `agent_stats/activity.rs`. Then move `sase-core-revision.txt`. Without
   this step the Rust query strips the new fields before the TUI sees them.
2. **True and visible audit.** Write rows under the reader, credit home reads correctly, and
   update the MEMORY lane, clan view, read report, Memory panel and `sase memory log`
   together.
3. **The right read, made easy.** Add the [`AGENTS.md` selector](#the-read), the new `-p` lookup, foreign
   core notes and `-p` in every hint. Then change the `repo open` message, both skills, the
   docs and the WORKSPACES marker.

**No feature flag.** No phase exposes a half-built feature, and old commands keep working.
The one behaviour removed is [`-p` falling back to home](#refusing-the-home-fallback), which is rarely used.

**Watch `sase-277`** (open). The MEMORY lane already rechecks each listed note with git on a
timer. Foreign rows add notes from a second repo and would make that worse. Fix it before or
alongside phase 2.

### What to leave out

**Leave out:** a new command, open IDs, copied notes, a second instruction bundle, a second
log file, selectors that span projects in one call, and blocking agents.

### Acceptance checks

- A `dev` agent reading `-p bob-cli docs.md` adds one row to dev's log and none to bob-cli's.
  The row shows in the agent's lane and on bob-cli's note card.
- The same read from the workspace root, from inside the opened checkout, and from `~` files
  under `dev` each time, and no new project directory appears.
- With different text in the opened and registered checkouts, `-p` returns the opened one and
  says so.
- Every authored core note, reference entry, web, linked repo and custom task type in a
  fixture project appears in its `AGENTS.md` view. No generated note does.
- Every command printed by the view, by errors and by footers runs unchanged and stays in the
  target project.
- A home-only note requested with `-p` fails with a command that works.
- If the audit row can't be written, nothing prints.
- Rows from schema 1–3 without the new fields look exactly as they do today.
- `sase repo open` still prints only the path on stdout.

### Measure two weeks after release

Count direct opens only, and skip inherited rows.

| Measure | Now | Target |
| --- | ---: | ---: |
| Runs that commit in another project with an audited read of it | 80% | 95% |
| Runs that open its `AGENTS.md` by hand | 31% | under 10% |

If the first target is missed, add a one-line reminder before the final turn. Consider a hard
gate only after that.

## Open questions and defaults

| Question | Default |
| --- | --- |
| Is `AGENTS.md` the right name for a trimmed view? | Yes. If you dislike a filename that prints less than the file, cld's form with no selector is the runner-up. |
| Add `-F/--full` for the untrimmed file? | No. The file is on disk, and the view says what it left out. |
| Record a decision? | Yes: "audit rows belong to the reader". It needs your approval, so the plan should ask. No glossary term is needed. |
| Stop Claude auto-loading an opened repo's `CLAUDE.md`? | Not yet. `claudeMdExcludes` accepts globs, so it is possible. But that load is the only safety net when an agent skips the read. Revisit once the [95% target](#measure-two-weeks-after-release) is met. |
| Clean up the stray log folders (`bryan`, `bob`, `dotfiles` and others)? | Separate task. This change only stops new ones. |

## Evidence and sources

### Question and inputs

**Question.** How should SASE agents read another project's memory so that the read is
audited, nothing is duplicated, and Bryan can see it on every screen where it matters? Is
this a good idea?

**Date:** 2026-12-29 · **Bead:** `sase-27k` · **Code read at:** sase `095228b070` ·
**Data:** audit logs on athena · **Merges:** the cdx, cld, grk and gem reports in this
directory, plus the lead's own checks

### Limits of this evidence

- All counts come from one machine, and most cross-project traffic involves bob-cli or sase.
- I reproduced the refusals, the hint that loses its project, and the counts. I did not build
  the design, and the screens are mockups.
- The 80% commit figure is cld's; I did not recount it.
- In a separate check, 7 of 10 bob-cli checkouts under other workspaces had different memory
  from the registered one. Some are old clones, so this shows the risk of reading the wrong
  copy, not how often it happens.

### Sources

- **Reports:** `cross_project_memory_reads__cdx.md`, `__cld.md`, `__grk.md` and `__gem.md` in
  this directory; `research:202612/opened_project_instruction_loading.md`.
- **sase:** `src/sase/memory/{cli_read,cli_common,selector,_read_log_events,_read_log_paths}.py`,
  `src/sase/artifact_read_log.py`, `src/sase/repo_open_log.py`,
  `src/sase/main/{repo_handler_open,parser_memory}.py`,
  `src/sase/main/init_memory/root_rendering_notes.py`, `src/sase/amd/memory_units.py`,
  `src/sase/ace/tui/{memory_reads,memory_panel_catalog}.py`,
  `src/sase/ace/tui/widgets/prompt_panel/{_agent_memory_reads,_agent_memory_versions,_agent_clan_disk_aggregation}.py`.
- **sase-core:** `crates/sase_core/src/audit_query.rs`,
  `crates/sase_core/src/agent_stats/activity.rs`.
- **Decisions:** `corpus-before-mechanism`, `readable-agents-md`,
  `instructions-per-invocation`, `rosters-load-on-demand`, `project-labels-never-keys`,
  `rust-core-required`.
- **Claude Code docs:** [memory and `claudeMdExcludes`](https://code.claude.com/docs/en/memory).

## Recommended solution

**Extend `sase memory read`.** File each cross-project read once, under the agent that made
it, with the target named. Let `sase memory read -p <project> AGENTS.md -r "<why>"` print that
project's own rules without the SASE text the agent already has, and make it the one command
`sase repo open` suggests. Show foreign reads with a `+project` chip, and show "memory not
read" where an agent skipped it. Ship the sase-core fields first, then the audit and screens,
then the new read. If only one part ships, make it [phases 1 and 2](#delivery): they repair a feature
agents used 909 times this month.
