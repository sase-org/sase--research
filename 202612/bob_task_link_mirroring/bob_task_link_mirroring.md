# Carrying a Bob task's links onto its bead

> **Research query:** What is the best way to implement Bob task bead link mirroring, designed
> to be intuitive, reliable, and beautiful? Critique the plan in general: is it a good idea,
> and would a different approach be better? Clearly call out any justified changes to the
> requirements, and end with a recommended solution.

![Infographic: every visible linked task gets one line, plus a bead link when it has a bead or a Markdown snapshot when it has text or media, with hourly checks until 3 days after the run ends](bob_task_link_mirroring_infographic.png)

## Bottom line

**Build it, but smaller than any of the [four reports](#sources-and-method) propose.** The
goal is right, and a broken half of the feature already exists.

**Recommended solution:** approve [all five phases](#order-of-work) with
[the seven changes to the plan](#critique-of-the-plan). Every linked task gets a readable
line, a bead link when it has a bead, and a file when it has more than a title. Links keep
arriving until three days after the run. **If you want only one thing now, do phases 5 and
1**: they repair a feature that looks finished but has never worked.

Three findings shape the design:

1. **The bridge already tries to write these bead links and never succeeds.** It passes
   `bead:<id>` to a lookup that accepts only `<id>`, then treats the error as "not found".
   The 78 `bob` beads in the sase and bob-cli stores have no link written this way. See
   [what is wrong today](#what-is-wrong-today).
2. **SASE needs no new relation labels yet.** Across the whole vault,
   [no labelled link joins two tasks that both have beads](#which-links-carry-a-label).
   Bob's label and its sentence fit in the text SASE already stores with every link.
3. **Most links arrive after dispatch.** [17 of 26 did](#when-links-arrive). A mirror that
   runs only when the bead is drafted would miss them.

The work is mostly in sase-bob, with small additions in bob-cli and sase. sase-core does not
change. The [questions for Bryan](#questions-for-bryan) each have a default, so none blocks
the plan.

## What is wrong today

`sase-24k` shows the problem. Its requirement links to a task titled "Start requiring that
all task relation labels have a description!". The bead says only "bob (bead:bob-cli-15m)",
and it has no bead link to `bob-cli-15m`.

| Gap | Detail |
| --- | --- |
| Bead links always fail | `_draft_links` adds a `bead:` prefix that `project.show` rejects. The test passes a bare ID, so it stays green |
| Other projects are skipped | The lookup reads only the bead's own store |
| Links inside a title, requirement or note are ignored | Only the managed lines (Depends On, Blocks, Links, Linked From) are considered |
| Redo drafts find no beads | `reactions.py` calls the mirror without the ledger |
| Beads drafted on another machine are not found | The lookup reads only this machine's ledger |
| Titles are dropped | Bob sends the title, but the bead shows the note name. All 26 links have no alias |
| Labels are never sent | Bob's JSON leaves out the label, its sentence, and the mention marker |
| Targets without a bead vanish | An unaliased one is dropped from `Related:` with no sign that it existed |

## What the vault shows

This is a small sample from about two weeks of use. The direction is clear, but the shares
will move.

### When links arrive

This covers the 73 tasks with beads that Bob can still read. 20 of them have a task link, 26
links in all.

| Link | Before dispatch | While running | Run not ended yet | After the run ended |
| --- | ---: | ---: | ---: | ---: |
| Written inside the task | 4 | 0 | 0 | 0 |
| Depends On | 2 | 0 | 0 | 0 |
| Blocks | 3 | 3 | 0 | 0 |
| Linked From | 0 | 4 | 5 | 5 |

The five that arrived after the run ended came 1 to 21 hours later. This confirms the
[cld](bob_task_link_mirroring__cld.md) report's finding with a separate script, and shows
that a short follow-up window is enough.

### Which links carry a label

I scanned every note, including archived ones.

| Link between | Labelled | Plain | Depends On |
| --- | ---: | ---: | ---: |
| Two tasks with beads | **0** | 2 | 3 |
| A task without a bead → a task with one | 29 | 2 | 7 |

The 29 are `implemented by` (22), `extended by` (5) and `superseded by` (2). They are mostly
older ideas that Bryan closed by pointing them at the dispatched task. My scan matches
loosely and overcounts tasks with beads, so the zero is a safe reading.

### How big linked tasks are

19 distinct linked tasks have no bead. 14 are only a title. The other five have 1 to 5 rows
and at most 315 characters of text. None has media.

## Critique of the plan

The split you chose is right. A bead is a better record than a copy, and a copy is the only
record when there is no bead. I would change these parts:

| # | You asked for | I recommend | Why |
| --- | --- | --- | --- |
| 1 | Better SASE relation labels, if necessary | Not necessary yet. Show Bob's label and sentence as text | No labelled link joins two beads today |
| 2 | A snapshot file for every linked task without a bead | One line for every linked task, plus a file when it has more than a title | 14 of 19 files would repeat the title |
| 3 | (not stated) | Keep checking for new links until 3 days after the run ends | 17 of 26 arrive after dispatch |
| 4 | (not stated) | Include links written inside the title, requirements and notes | Your own example is one |
| 5 | (not stated) | Show a linked task only where it could have been dispatched itself | 88 of 100 `bob` beads are public |
| 6 | (not stated) | A linked task can never hold or fail a dispatch | It is context, not scope |
| 7 | (not stated) | Follow links one step only | Every linked task links back to its source |

## Recommended design

### Linked Tasks section on the bead

This replaces the `Related:` block inside the quoted task. It is a new section field on the
`bob` task type, so `sase bead read`, bead pages and the TUI already know how to show it.
[The linked-task output diagram](#figure-linked-task-output) shows how the proposal gives
each visible task a line, then uses bead status, existing links and extra content to decide
what else to add.

<div id="figure-linked-task-output">

```mermaid
---
title: "What does a visible linked task add at dispatch?"
accTitle: "What does a visible linked task add at dispatch?"
accDescr: "The proposal gives each visible task a line. Keep existing links or add a local link. Without a bead, only extra rows or media call for a snapshot."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  LINE["`**Linked Tasks proposal**<br/>One line per visible task`"]
  TARGET{{"`**Target has a bead?**`"}}
  EXISTS{{"`**Link on either bead?**`"}}
  BODY{{"`**Rows or media?**`"}}
  KEEP["`**Keep link**<br/>Preserve reason`"]
  CREATE["`**Link locally**<br/>Use Bob’s words`"]
  COPY["`**Second note**<br/>Attach snapshot`"]
  TITLE["`**Title only**<br/>Line is enough`"]
  LINE -.-> TARGET
  TARGET -.->|Yes| EXISTS
  TARGET -.->|No| BODY
  EXISTS -.->|Yes| KEEP
  EXISTS -.->|No| CREATE
  BODY -.->|Yes| COPY
  BODY -.->|No| TITLE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class LINE focus
  class TARGET,EXISTS,BODY decision
  class KEEP,CREATE,COPY,TITLE outcome
  class LINE,TARGET,EXISTS,BODY,KEEP,CREATE,COPY,TITLE proposed
```

_The proposal preserves existing links and attaches a snapshot only when a task without a bead has rows or media._

</div>

The first row below is real; the others are examples.

```text
LINKED TASKS
  Other tasks, for context. They are not part of this one.

  this task — mentions → “Start requiring that all task relation labels have a description!”
    in progress · bead:bob-cli-15m

  “Show label sentences on hover” — implemented by → this task
    The other task does everything it asked for.
    done

  “Group links by label” — extended by → this task
    Its own work is done; the other task takes it further.
    ready · snapshot: linked-group-links.md

  1 more linked task is private and is not shown.
```

- **The task that holds the link is always on the left.** Bob writes each label's sentence
  from that side, so nothing has to be reworded.
- **Nothing disappears silently.** Hidden, unreadable and over-limit tasks are counted.
- **Titles replace note names** in the task text too. An alias still wins.
- **It stays out of the mirror digest.** Today `Related:` is in it, so a linked task changing
  lane makes this task look edited.
- **The worker instructions gain one line:** linked tasks are context; open one when it bears
  on the work.

### Bead links

**Find the bead** by matching the target's agent link to `bob agents list`. One call covers
every machine and returns each bead, project and visibility. Use the local ledger as a
fallback for a bead drafted moments ago. [The bead-lookup diagram](#figure-bead-lookup) sets
today's path, where a rejected bead ID is treated as missing, beside the proposed match
across machines and its local fallback.

<div id="figure-bead-lookup">

```mermaid
---
title: "How would the bridge find a linked task’s bead?"
accTitle: "How would the bridge find a linked task’s bead?"
accDescr: "Today a prefixed ID fails the local lookup. The proposed lookup matches the agent link across machines and can fall back to the local ledger for a new draft."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TD
  subgraph NEXT["Proposed"]
    direction TB
    NEW["`**Draft link**<br/>Target’s agent link`"]
    LIST["`**Bead lookup**<br/>bob agents list`"]
    RESULT["`**Match**<br/>Bead, project, visibility`"]
    LEDGER["`**Local ledger**<br/>Check recent draft`"]
    NEW -.->|match across machines| LIST
    LIST -.->|found| RESULT
    LIST -.->|fallback for new draft| LEDGER
  end
  subgraph TODAY["Today"]
    direction TB
    NOW["`**Draft link**<br/>Adds bead: prefix`"]
    LOCAL["`**Bead lookup**<br/>Bare IDs only`"]
    MISS["`**Treated as missing**<br/>No link written`"]
    NOW -->|checks own store| LOCAL
    LOCAL -->|rejects prefixed ID| MISS
  end
  style TODAY fill:none,stroke:#3B78C2
  style NEXT fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class NOW,LOCAL focus
  class MISS risk
  class NEW,LIST,RESULT,LEDGER outcome
  class NEW,LIST,RESULT,LEDGER proposed
```

_The proposed lookup checks Bob’s agent list across machines and can use the local ledger for a newly drafted bead._

</div>

**Choose the relation:**

| Bob says | SASE stores |
| --- | --- |
| A — implemented by → B | `B implements A` |
| A — superseded by → B | `B supersedes A` |
| Anything else, including Depends On, Blocks and mentions | `related` |

**Put Bob's words in the link's reason**, naming both beads:

```text
LINKS (1)
  ↔ related · bead:bob-cli-15m
    sase-24k — mentions → bob-cli-15m
```

SASE shows one shared reason on both beads, so "this task" would be wrong on one of them.
A 40-character label, a 140-character sentence and two IDs fit the 240-character limit.

**Three rules keep it safe:**

- **Never touch an existing link.** `related` has no direction, so SASE stores one copy per
  pair, and a second write replaces its reason and origin. `bob` beads already have 13
  hand-made `related` links. If either bead already has the link, write nothing.
- **Write only to the bead's own store.** The other bead needs no remote write, because Bob
  generates the reverse line and that bead's own check picks it up. `bob-cli-15m` already
  lists `sase-24k` this way.
- **Leave `derives-from` and `sase bead dep` alone.** The first records redo history, and a
  redo is refused if it points anywhere else. Bob already decides when a task is blocked.

### Snapshots

- **When:** the linked task has no bead and has rows or media.
- **What:** one Markdown file per task, named for its block ID, such as
  `linked-group-links.md`. The existing bead renderer produces the body. A linked task's own
  links appear by title, and its media is named but not copied.
- **Header:** "Context only. This is a copy of another task and may be out of date."
- **Where:** a second bead note, added after the bead exists. Crash recovery compares the
  first note and its files exactly, so a linked task that changed in between would otherwise
  hold the dispatch. `draft_manifest_matches` must also stop failing when a bead drafted
  without files gains one.
- **Limits:** 20 lines, 8 files, and 32 KB per file. The most seen on one task is 2 links.

### Links that arrive later

Harvest re-reads each tracked task once an hour, from dispatch until 3 days after its run
ends. It only adds. Reading 99 tasks took under 2 seconds.

| New link | While an agent is running | Otherwise |
| --- | --- | --- |
| Target has a bead | Add the bead link | Add the bead link |
| Target has no bead | Wait | Add one "Linked since dispatch" note, with any files |

An agent must read every new note before it can finish, but bead links are exempt
(`decisions:live-bead-not-snapshot`). So links can land quietly at any time. The same check
adds a link when a target gets its bead later; the earlier snapshot stays.

### Privacy

One rule: **a linked task appears on a bead only if it could have been dispatched to that
bead's project itself.** Run the existing exposure check on the linked task. On a public
bead, also hide it if it would route to a private or unknown project, or to none.
[The public-bead privacy diagram](#figure-public-bead-privacy) separates the failures that
would hide a whole linked task from a raw link, which would omit only the line or file that
contains it.

<div id="figure-public-bead-privacy">

```mermaid
---
title: "What may a public bead show?"
accTitle: "What may a public bead show?"
accDescr: "Under the proposal a failed exposure check or a nonpublic, unknown or missing route hides a task. A raw link excludes the affected line or file."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 30
    wrappingWidth: 260
---
flowchart TD
  EXP{{"`**Passes the exposure check?**`"}}
  ROUTE{{"`**Routes to a public project?**`"}}
  RAW{{"`**Raw link in line or file?**`"}}
  HIDE["`**Hide and count task**<br/>Either privacy failure`"]
  OMIT["`**Omit and count**<br/>Affected line or file`"]
  SHOW["`**Allowed by proposal**<br/>Linked title or text`"]
  EXP -.->|No| HIDE
  EXP -.->|Yes| ROUTE
  ROUTE -.->|"Private, unknown<br/>or no project"| HIDE
  ROUTE -.->|Yes| RAW
  RAW -.->|Yes| OMIT
  RAW -.->|No| SHOW
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class EXP,ROUTE,RAW decision
  class HIDE,OMIT risk
  class SHOW outcome
  class EXP,ROUTE,RAW,HIDE,OMIT,SHOW proposed
```

_Either privacy failure would hide the task, while a raw link would exclude the affected line or file._

</div>

This reverses a written rule in `bob-contracts.md`, which says a linked task's title never
reaches the bead. Approving the plan approves that change.

**One hazard needs its own test.** Harvest scans every prose field for raw links such as
`[[`, and one match turns off all intake. A linked title containing `[[` would stop every
dispatch. Check each line and file first, and leave out and count any that fail.

## Order of work

| # | Repo | Work | Size |
| --- | --- | --- | --- |
| 1 | sase-bob | Fix the lookup, find beads through `bob agents list`, cover links in the text and other projects, show titles, never overwrite a link, apply the privacy rule | medium |
| 2 | bob-cli | Send each link's label, inverse, sentence and mention marker; read archived tasks | medium |
| 3 | sase-bob | Linked Tasks section, snapshots, and the same output in `sase bob mirror` | large |
| 4 | sase-bob | Hourly check for late links, plus a count in `sase bob doctor` | medium |
| 5 | sase | Bead pages link to the right repo for another project's bead; the link health check stops calling such links dangling | small |

- **Phase 1 is useful alone.** Its [privacy rule](#privacy) must ship with it, because it is
  the first to put titles on beads.
- **Phase 2 only adds fields**, so schema 3 stays. Without them, sase-bob names the kind of
  link and shows no label.
- **Phase 4 needs phase 2's archive support.** Bob cannot read 26 of the 99 tasks with beads,
  mostly because they were archived.
- **Phase 5 is independent**, but should land before phase 1 so public pages never show a
  broken link.
- **Handle a missing sentence.** `bob-cli-15m.1` is still writing them.
- **Add an off switch**, `bob_sase.linked_tasks.enabled`, on by default.

## How to check it

1. Once phases 1 and 4 are live, `sase-24k` gains its link to `bob-cli-15m` with no manual
   step, if it is still inside [its window](#links-that-arrive-later).
2. `sase bob mirror 'sase_bob.md#^bob-task-link-mirroring'` shows the linked task's title.
3. The contract test builds links with `_draft_links`, so it can no longer pass on a shape
   production never sends.
4. A hand-made `related` link keeps its reason after both beads are checked twice.
5. A public bead whose task links to a private or email task shows only the count.
6. A linked title containing `[[` does not turn intake off.
7. A linked task that is missing, too large, or fails to upload still lets the bead dispatch.
8. A bead link added during a run does not cost the agent a turn.
9. A redo works on a bead with `implements` links and on one with snapshots.

## Questions for Bryan

Each has a default, so none blocks the plan.

1. **May public beads show the titles and text of linked tasks that pass the
   [privacy rule](#privacy)?** Default: yes. Otherwise the feature does little on most beads.
2. **Is a line enough for a title-only task?** Default: yes. The alternative is a file for
   every one, as you wrote it.
3. **Should a linked task added mid-run interrupt the agent?** Default: no. You can still add
   a bead note when you want that.
4. **Is Bob's label as text enough for now?** Default: yes. The alternative is the
   [`label` field](#where-the-reports-disagreed), which adds a sase-core change and a sase
   display change.

## Where the reports disagreed

| Question | Positions | Decision |
| --- | --- | --- |
| New SASE relations | [gem](bob_task_link_mirroring__gem.md): 7 plus a plugin registry. [cdx](bob_task_link_mirroring__cdx.md): 3. [grk](bob_task_link_mirroring__grk.md): 1. [cld](bob_task_link_mirroring__cld.md): none, plus a label field | None, and no label field yet. An older sase refuses to load a bead whose history has an unknown relation, so each one needs every machine upgraded first |
| `implemented by` → `implements` | cld, gem: map it. cdx, grk: do not, the direction is easy to reverse | Map these two exactly, with a direction test. SASE already uses both words this way |
| Depends On → `sase bead dep` | gem: yes. Others: no | No. It would create a second scheduler that could disagree with Bob |
| Title-only tasks | cdx, grk: file. cld, gem: line | Line |
| Late links | cld: hourly for 7 days. grk: at launch. gem, cdx: when the other task is drafted | Hourly for 3 days |
| Backlinks in other projects | gem: write them. Others: no | No. Each bead records its own side |
| Public output | cdx: separate opt-in. Others: filter | Filter, with the [rule above](#privacy) |

**If labelled links between beads become common**, add cld's optional `label` field to links
rather than new relations, because older versions ignore an unknown field. I would revisit
this at about ten such links.

## Alternatives I would not choose

- **Put small linked tasks' full text in the section, with no files.** This is less code, and
  every body seen so far would fit. I kept files because you asked for them and because they
  keep another task's requirements out of this task's scope. It is the best fallback if
  phase 3 proves too large.
- **Fix the bug and stop.** Good value, but only 6 of 26 links point to a task with a bead.
- **Create a bead for every linked task.** This fills the store with work nobody asked to run.

## What I did not test

I ran no live dispatch, upload or crash recovery. The cost of the hourly check is estimated
from read times. That the unreadable link targets are all archived tasks is cld's finding,
which I did not repeat.

## Sources and method

- **Question:** What is the best way to mirror the task links on a Bob task onto its `bob`
  bead, and is the plan a good idea?
- **Bead:** `sase-24k`.
- **Lead report**, 2026-12-24, merging four independent reports
  ([cdx](bob_task_link_mirroring__cdx.md), [cld](bob_task_link_mirroring__cld.md),
  [grk](bob_task_link_mirroring__grk.md), [gem](bob_task_link_mirroring__gem.md)) with new
  measurements.
- **Read at:** sase `fca90e5a91`, sase-core `1f8ebdab`, sase-bob `f4851c6`, bob-cli
  `f4ceee3f8`. Vault and bead facts come from read-only commands.
