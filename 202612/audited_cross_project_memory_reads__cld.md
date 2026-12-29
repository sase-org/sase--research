# Audited reads of another project's memory

**Question.** How should SASE make agents read other projects' memory through an audited
CLI command, without duplication, and show those reads well everywhere? Is the idea sound?

**Date:** 2026-12-29 · **Bead:** `sase-27k` · **Researcher:** cld · **Code read at:**
sase `095228b070`, sase-core `a08d086c` · **Data:** audit logs and tool-call logs on athena

## Bottom line

- **The idea is good, but the command already exists.** `sase memory read -p <project>`
  works, is audited, and is used heavily: 1,285 cross-project reads so far, 909 of them in
  December. Do not build a new command.
- **Three things are broken around it.**
  1. **The audit is invisible where you look.** A cross-project read is filed in the
     *other* project's log. The Agents tab reads only the agent's own project's log, so
     these reads are missing from the MEMORY lane of the agent that made them.
  2. **The most important read cannot be audited.** The command refuses another project's
     *core* memory, saying it is "always-loaded context". For a visiting agent that is
     false. So agents `cat AGENTS.md`, which leaves no record.
  3. **That `cat` is mostly duplication.** For 11 of the 12 other
     projects, 75–86% of `AGENTS.md` repeats text a sase agent already has.
- **Recommendation.** File each audit row under the project of the agent that *made* the
  read. Add one new behaviour: `sase memory read -p fleet -r "<why>"` with no selector
  prints a short, de-duplicated **project brief**. Show both with the existing `+fleet`
  project chip. Do not block agents yet; make misses visible and measure first.

## 1. What exists today

| Piece | State |
| --- | --- |
| `sase memory read -p REF <selector>` | Works for reference notes, webs, strands and rosters of enabled projects. Falls back to home memory. |
| `sase repo open X` | Since 2026-12-21 (`8a9be0ea51`, bead `sase-22p`), prints on stderr: read `X/AGENTS.md` now, then use `-p X` for its reference notes. |
| `/sase_repo`, `/sase_memory_read` skills | Teach both steps, plus a `(cd <path> && …)` fallback. |
| Prior research | `research:202612/opened_project_instruction_loading.md` proposed the hint and deferred an "audited project-layer read" until transcripts showed agents skipping it. Section 2 supplies that evidence. |

## 2. What the data says

### Agents do use the command, and rarely bypass it for reference notes

I looked at every agent that opened another registered project's repo after the hint
landed, and that has a tool-call log (433 agent × project pairs).

| After opening another project | All (433) | Committed there (40) | Read-only (393) |
| --- | ---: | ---: | ---: |
| Opened its `AGENTS.md` by hand (unaudited) | 159 (37%) | 27 (68%) | 132 (34%) |
| Made an audited read of its memory | 165 (38%) | 32 (80%) | 133 (34%) |
| **Neither** | **214 (49%)** | **6 (15%)** | **208 (53%)** |

A slightly looser pass over 439 pairs found raw reads of the other project's `sase/memory/*.md`
in 3% of them, and in 1% with no audited read alongside. **So your note is half right:**
reference notes are already audited. What is not audited is `AGENTS.md`, meaning the other
project's core memory, its index of notes, and its "read this when…" rules.

*Limits.* I matched paths in logged commands, so an agent that changed directory in one
call and read in the next is missed. Claude also sometimes auto-loads a nested `CLAUDE.md`
(114 of 878 recent transcripts show some nested load). Treat "neither" as an upper bound.
Many read-only opens are sweeps across all projects that need no memory.

### Six defects, each reproduced

| # | Defect | Evidence |
| --- | --- | --- |
| 1 | **Reads vanish from the reader's view.** | Agent `sase-26s.cdx` made 7 audited reads. The TUI loader returned 6; the `fleet` read was missing. Cause: `memory_reads.py` opens one log, chosen from the agent's workspace, while `append_memory_read_event` writes to the log of the project that owns the note. |
| 2 | **Core memory is refused across projects.** | `sase memory show -p roost roost_safety.md` → "always-loaded context and cannot be read with this command". `roost_safety` is a safety note, and there is no audited way for a visiting agent to get it. |
| 3 | **Follow-up commands point at the wrong project.** | `sase memory show -p bob-cli decisions` suggests `sase memory show roster:decisions`, without `-p`. sase also has a `decisions` web, so the suggestion succeeds and returns the wrong project's decisions. "Linked References" footers have the same gap. |
| 4 | **Home notes are credited to the wrong owner.** | `-p fleet tailnet.md` falls back to home memory but is logged as `fleet`. 74 cross-project rows have this error. |
| 5 | **Same-named notes merge.** | Usage statistics group by bare path, and so does the clan view once these rows reach it. sase and bob-cli both have a `cli_rules.md` and a `decisions` web. |
| 6 | **`-p` can be stale.** | It reads the project's primary checkout, not the one the agent opened. 2 of 6 primaries I checked (bob-cli, fleet) differed from origin. An agent that edits a note in its checkout and re-reads with `-p` sees the old text. |

### How much of `AGENTS.md` is duplication

"New text" is the bytes in paragraphs that do not appear word for word in sase's own
`AGENTS.md`. "Brief" is a prototype I built from the existing `collect_memory_root_units`
API, leaving out everything SASE generates identically for every project. Sizes cover its
content, not the short header and footer.

| Project | `AGENTS.md` | New text | Brief | Brief contains |
| --- | ---: | ---: | ---: | --- |
| gtd | 6.9 KB | 0.9 KB | **0.1 KB** | one linked repo |
| dev | 7.2 KB | 1.3 KB | **0.4 KB** | 1 reference note |
| roost | 7.4 KB | 1.5 KB | **0.6 KB** | 1 core safety note |
| fleet | 8.0 KB | 2.0 KB | **1.1 KB** | 1 reference note, 3 linked repos |
| sase | 14.0 KB | – | **7.0 KB** | 2 core notes, 12 reference notes, 2 webs |
| bob-cli | 14.6 KB | 8.0 KB | **7.8 KB** | 1 core note, 2 reference notes, 2 webs |

Four reference and descriptor notes (`sase_beads`, `sase_artifacts`, `sase_sizes`,
`task_types`) are byte-identical in all 13 projects with memory. Five projects (actstat,
gtd, job, snipstop, sase-spotify) have **no authored notes at all**, yet agents are told to
stop and read about 7 KB of boilerplate for them.

## 3. Critique of the plan

**Is it a good idea?** Yes. Agents already work across projects every day (337 runs made a
cross-project read in December), and a missed rule there is expensive because nobody is
watching for it. It also clears the `decisions:corpus-before-mechanism` bar: the usage came
first.

**What I would push back on:**

- **"Make agents use a command" is mostly done.** The value now is in fixing what the
  command refuses, where it records, and what it shows.
- **More audit rows alone will not change behaviour.** An audit helps only if someone sees
  the gap. The useful view is "this agent changed fleet and never read fleet's memory".
- **"Always read" is the wrong target.** Half of the opens are quick looks or sweeps.
  Forcing memory on them spends tokens and teaches agents to write junk reasons.

### Adjustments to the requirements

| # | You asked | I suggest | Why |
| --- | --- | --- | --- |
| **A1** | New or existing command | **Existing command, one new behaviour**: no selector = brief | One thing to learn, and `-p` already means this |
| **A2** | Read "sase memory" | **Include core memory**, which is refused today | It is the largest unaudited read |
| **A3** | "Without duplication" | Apply it to three things: no copied notes, no repeated boilerplate, **no duplicated audit rows** | The request does not say which; all three matter |
| **A4** | Audited | **Audited under the reader**, with the owner named on the row | Otherwise the audit exists but the reader's view stays empty |
| **A5** | Read at the appropriate times | **Define the times** (section 5), make misses visible, and hold off on blocking | 15% of committing agents show no read; measure after the fix before adding a gate |
| **A6** | Other projects | **Also cover opened linked repos such as `sase-core`** | It is not a registered project, so `-p sase-core` fails, yet it was opened 1,057 times in the week after the hint |

## 4. Options

### Which command

| Option | Verdict | Reason |
| --- | --- | --- |
| Leave as is, improve wording | No | Cannot fix invisible rows or refused core memory |
| New command (`sase memory peek`, `sase project memory`) | No | A second way to do the same thing |
| Have `repo open` print or inject the memory | No | Pays the cost on every open, and half need none. Injecting a second bundle breaks `decisions:instructions-per-invocation`. |
| Qualified selectors (`+bob-cli/docs.md`) | Later | Only 14 December commands named two or more projects. Adds grammar to links, completion and validation. |
| **`-p X` with no selector prints a brief** | **Yes** | Small, audited, de-duplicated, one command to teach |
| Refuse to finish without a read | Later | Needs clean data first |

### Where the audit row lives

| Option | Agents tab cost | Verdict |
| --- | --- | --- |
| Owner's log (today) | Cheap but wrong | The defect |
| Owner's log, and the tab searches every log | About 950 ms per uncached load, against about 13 ms for a `dev` agent today | No |
| Write the row to both logs | Cheap | No: statistics and readouts scan every log and would count it twice |
| **Reader's log, owner named on the row** | **Unchanged** | **Yes.** Matches how repo opens are already filed |

```mermaid
---
title: "Where does a cross-project read get recorded?"
accTitle: "Audit routing today and proposed"
accDescr: "Today the audit row is filed under the project whose memory was read, but the Agents tab looks only in the agent's own project, so it misses the row. The proposal files the row under the reading agent's project and the owner looks it up."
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
    D2["`**dev log**<br/>one row, owner = bob-cli`"]
    T2["`**Agents tab**<br/>shows +bob-cli`"]
    P2["`**Memory panel**<br/>shows read by +dev`"]
    A2 -->|writes| D2
    D2 -->|feeds| T2
    D2 -.->|"owner lookup"| P2
  end
  subgraph NOW["Today"]
    direction TB
    A1["`**dev agent**<br/>reads bob-cli memory`"]
    L1["`**bob-cli log**<br/>row filed here`"]
    D1["`**dev log**<br/>no row`"]
    T1["`**Agents tab**<br/>read is missing`"]
    P1["`**Memory panel**<br/>bob-cli note shows it`"]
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

*Figure 1. Today the row goes to the project that owns the note, so the reading agent's own
view stays empty. Filing it under the reader fixes that view at no extra cost, and the
owner's Memory panel finds the same single row by looking up its own name.*

## 5. Design

### 5.1 The brief

```console
$ sase memory read -p fleet -r "Change an alert route from a sase plan"
---------- PROJECT BRIEF: +fleet

You are reading another project's memory. Left out because you already have it:
the SASE contract, home memory, and 4 notes SASE generates for every project.

## Core memory
(none)

## Reference notes: read before working in their area
- fleet_alerting.md: Change fleet alerting only through fleet.toml and alertctl.

## Linked repos
- nut: Rust CLI that manages NUT UPS protection …

Read a note:  sase memory read -p fleet <note> -r "<why>"
```

Rules:

- **Core notes print in full.** Reference notes and webs print as an index with their "read
  when" text. That is what the agent would have had at launch in that project.
- **What to omit is decided by origin, not by comparing texts.** Skip what SASE generates.
  The output is then the same for every reader, provider and run, and easy to test. Name
  what was skipped.
- **Every printed command carries `-p`.** This covers the brief, Linked References footers,
  and error hints (defect 3).
- **Nothing to say is a valid answer:** `gtd has no project-specific memory.`
- **Repos without SASE memory** (`sase-core`) print their `AGENTS.md` unchanged, audited.
- `AGENTS.md` stays committed and readable, per `decisions:readable-agents-md`.

### 5.2 Smaller command changes

| Change | Behaviour |
| --- | --- |
| Core notes with `-p` | Allowed when the owner is not the reader's project. Still refused for your own project and for home. |
| What `-p` reads | The checkout this run opened, if any; otherwise the primary. Retires the `(cd … && …)` form. 849 of the 1,285 reads ran from inside an opened checkout. |
| `-p +fleet` | Accepted, so the chip you see is something you can type. Fails today. |
| Missing note | Names where it looked. If a repo this run opened has the note, prints the exact command. 13 December errors were `docs.md` requested without `-p`. |
| Output header | Any read from another owner starts with `MEMORY FILE: +bob-cli docs.md`, even for a single note. |
| `sase memory log` | Add `-p/--project` and `-A/--all-projects`. `--agent` covers all owners. Give the existing long options short aliases, as `cli_rules.md` requires. |

### 5.3 The audit row

- Write to the **reader's** project log. Take the reader from the agent's launch
  environment, never from the current directory.
- `project` keeps meaning the **owner**. Version chips already depend on that.
- Add an optional `reader_project`, and fill the existing `scope_origin` field for flat
  notes so home fallbacks are credited to home.
- A brief is one row: `kind: "brief"`, listing the notes it included and their blob ids.
- **Order matters.** Both the Python and Rust parsers drop rows with an unknown `kind`. The
  sase-core change must land, and `sase-core-revision.txt` must move, before sase writes one.
- **No migration.** Old rows already sit in the owner's log, where the owner lookup finds
  them. Old agents' lanes stay incomplete.
- The owner lookup is shared behaviour, so it belongs in sase-core
  (`decisions:rust-core-required`). A plain text filter over all 50 MB of logs took 53 ms,
  so a filter-before-parse scan is cheap enough for the Memory panel's worker.

### 5.4 When agents should read

| Moment | What prompts it | Change |
| --- | --- | --- |
| Opening another project's repo | One stderr line from `sase repo open` | Replace two instructions with one command. **Say nothing when there is no authored memory.** |
| Planning work that lands there | The brief carries "read this roster before planning" rules | Comes with the brief |
| Editing a covered area | The brief's reference index | Comes with the brief |
| Answering a question without opening the repo | `/sase_memory_read` skill description | Mention other projects, so the skill triggers |
| Finishing after changing that repo | WORKSPACES lane shows **memory not read** | New, display only |

```console
$ sase repo open fleet -r "Change an alert route"
fleet has project memory. Before reading or editing its files, run:
  sase memory read -p fleet -r "<why>"
/home/…/sase/repos/external/projects/fleet
```

### 5.5 How it looks

One rule everywhere: **another project's memory wears its `+project` chip in that project's
accent colour; your own memory looks exactly as it does now.** The chip and its colours
already exist in the prompt and top bar, so there is nothing new to learn. Labels use
project names, never directory keys (`decisions:project-labels-never-keys`).

**Agents tab, MEMORY lane**

```text
MEMORY   4 reads · 5 files · 2 projects
  12:41:52  ◉ +bob-cli  docs.md                                 ≡ now
            ↳ The plan edits bob-cli docs
  12:41:07  ◉ +bob-cli  brief                                   ≡ now
            ↳ Change the capture queue from a dev plan
  12:40:31  ◉ ~  tailnet.md                                     ≡ now
  12:39:10  ◉ roster:decisions, cli_rules.md               v7 ⟲ 1 newer
```

**Agents tab, WORKSPACES lane.** This answers "did it read the memory?" at a glance, using
data the panel has already loaded.

```text
  12:40:58  +bob-cli   memory read
  12:44:20  +fleet     memory not read      (amber only if the agent changed fleet)
```

| Surface | Change |
| --- | --- |
| Clan view | Group by owner and path, so two `cli_rules.md` stay separate |
| Memory read report | `+project` chip in the title |
| Memory panel, note card | `Reads: 214 · 31 from other projects (+dev 22, +sase 9)`; chip on "Last audited read" |
| `sase memory log` | Owner column, shown only when it differs from the reader |
| Usage statistics | Label notes from other projects with their owner |
| Docs and skills | One recipe replaces the two-step instructions |

Counts in these mockups are invented. No colour carries meaning alone: the chip text and the
words "not read" always appear.

## 6. Risks, checks and follow-ups

| Risk | Mitigation |
| --- | --- |
| The brief drops something that matters | Test: every authored core note, reference entry and web in a fixture project appears in its brief |
| Reader is misidentified inside an opened checkout | Test the same read from the host root, the opened checkout, and home |
| Older sase installs share the logs | Additive fields only. An older install skips `brief` rows and does not crash. |
| Claude auto-loads the nested file *and* reads the brief | Accept for now, and measure. At most one extra copy. |
| Agents stop at the brief and skip the notes | Track how often a brief is followed by a note read |

**Measure two weeks after release,** with the same method as section 2:

- Agents that commit in another project with an audited read: **80% → at least 95%**.
- By-hand `AGENTS.md` reads of projects with SASE memory: **37% → under 10%**.
- If the first target is missed, add a one-line reminder to the final-turn context. Consider
  a hard gate only after that.

**Found along the way, outside this task:**

- A sase agent's own MEMORY query takes about 620 ms uncached, because it parses a 31 MB
  log. That will keep growing.
- `sase memory read lint_and_test`, without `.md`, says "unknown memory web". A "did you
  mean `lint_and_test.md`" would help.
- `sase repo open` tells agents to read `AGENTS.md` in **any** repo, including third-party
  GitHub repos. Those should be labelled as reference material, not instructions.

## 7. Open questions for Bryan

1. **Is "brief" the right word?** I prefer it to "core", which already has a narrower
   meaning here.
2. **Should `sase-core` be covered now (A6)?** I say yes. It is the most-opened repo, and
   leaving it out keeps two different instructions alive.
3. **May the implementation add memory notes?** I suggest one decision record ("audit rows
   belong to the reader") and one glossary term ("project brief"). Both need your approval.

## 8. Recommended solution

**Extend `sase memory read`; do not add a command.** Build it as an epic with three phases,
in this order:

1. **Make the audit true and visible.** File rows under the reader, name the owner, fix home
   credit, and show the `+project` chip in the MEMORY lane, clan view, report and
   `sase memory log`. This alone repairs a feature used 909 times in December, and is
   worth shipping even if nothing else is.
2. **Make the right read easy.** Add the project brief, allow core notes across projects,
   have `-p` prefer the opened checkout, and put `-p` in every suggested command. Then
   shrink the `repo open` hint and both skills to that one command, and add the "memory not
   read" marker.
3. **Give owners the other half of the picture.** Add the sase-core owner lookup, then the
   Memory panel's "from other projects" count and owner labels in statistics.

The sase-core parts of phases 1 and 2 (the `reader_project` field and the `brief` kind) land
before the sase code that writes them.

**Leave out for now:** qualified selectors, automatic injection, a finishing gate, log
migration, and links between projects' notes. Each can be added later without undoing this.

## Sources

- **Code (sase):** `src/sase/memory/cli_read.py`, `_read_log_events.py`,
  `_read_log_paths.py`, `cli_common.py`, `selector.py`, `link_render.py`;
  `src/sase/main/repo_handler_open.py`; `src/sase/ace/tui/memory_reads.py`,
  `memory_panel_catalog.py`; `…/prompt_panel/_agent_memory_reads.py`,
  `_agent_clan_disk_aggregation.py`; `src/sase/amd/memory_units.py`;
  `src/sase/project_accents.py`.
- **Code (sase-core):** `crates/sase_core/src/audit_query.rs`, `agent_stats/activity.rs`.
- **Data:** `~/.sase/projects/*/memory_reads.jsonl` (45,304 rows, 2026-07-06 to
  2026-12-29), `*/repo_opens.jsonl`, and per-run `tool_calls.jsonl`. A read counts as
  cross-project when the run's artifact directory belongs to a different project than the log
  holding the row. A few of the 1,285 are unregistered directories or renamed projects.
- **Prior work:** `research:202612/opened_project_instruction_loading.md`; bead `sase-22p`;
  commit `8a9be0ea51`.
- **Decisions:** `corpus-before-mechanism`, `instructions-per-invocation`,
  `readable-agents-md`, `rosters-load-on-demand`, `rust-core-required`,
  `project-labels-never-keys`.
