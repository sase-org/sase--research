# Standing agent instructions on Bob area and project notes

> **Research query:** What is the best way to implement support for a `bob_bead_task_instructions` field on Bob area and project notes, with a design that is intuitive, reliable and, last but not least, beautiful? Is this plan a good idea, or would a different approach be better? Make any adjustments to the requirements that are justified, call them out clearly, and end with a recommended solution.

![How Bob tasks inherit agent instructions: where the property goes, what the bead keeps, and the rules for dispatch](bob_inherited_agent_instructions_infographic.png)

## Bottom line

**Build it, and keep it small.** Add one list property, **`agent_instructions`**, to area and project notes. When a task becomes a bead, copy the instructions from every area and project above it into a separate **Instructions** section that names each source note.

```yaml
agent_instructions:
  - "Make sure you explore the sase, bob-cli, and sase-bob repos before deciding on your plan."
```

All four researchers said to build it. This report settles [where they disagreed](#where-the-reports-disagreed), using the code, the live bridge, and an in-memory render.

The [recommended solution](#recommended-solution) is one epic with four phases, and it includes several [changes to your requirements](#changes-to-your-requirements). The [open questions](#open-questions-with-defaults) each have a default if you don't answer.

## Is this a good idea?

Yes, for one strong reason: **no other place has the right scope.** On this host, the dispatch ledger shows seven tasks from `sase_bob.md`. They went to three different SASE projects: `dev` (3), `sase` (2) and `bob-cli` (2). Instructions stored in any one repo's memory would have missed most of them, and would have reached many unrelated agents.

Two cautions:

- **You rarely type this today.** Of the 37 `bob` beads in the `sase` store, a text search found hand-written "explore these repos" guidance on one: this one. The gain is not having to remember it. That justifies a small feature, not a framework.
- **An instruction on `dev.md` reaches almost everything.** All 32 of those beads that record a parent chain sit under `dev`. Put an instruction on the lowest note where it is true.

| Put it in… | When it is true for… |
| --- | --- |
| Repo memory (`AGENTS.md`, `sase/memory/`) | anyone working in that repo |
| **`agent_instructions`** | any agent on a task under that note |
| A task's `sase` block | how to launch that one task |
| The task's own notes | that task only |

## Changes to your requirements

| # | You asked for | I recommend | Why |
| --- | --- | --- | --- |
| 1 | `bob_bead_task_instructions` | **`agent_instructions`** | `bob_` is redundant inside the vault, and "bead" is SASE's word. "Agent" is already Bob's word (`#agent`, `bob agents`). |
| 2 | Instructions as text | **A list of one-line items.** A single string also works. | Clean bullets and simple merging. One-line items also can't imitate a bead heading. |
| 3 | Any parent file | **Only area and project notes contribute.** Notebooks and other notes pass the walk through. `root.md` is skipped. | Matches how Bob treats its other note settings. |
| 4 | Pull from several parents | **Add them all, broadest first, each under its note's name.** | You can see which note to edit. The nearest note comes last and wins a conflict. |
| 5 | Bob task beads | **Also `#bob(...)` prompts and `sase bob claim`.** | Otherwise guidance depends on how the task was started. |
| 6 | Not mentioned | **Agents may not write this property.** | It is a standing prompt. Bob already stops agents from editing `sase` blocks. |
| 7 | Not mentioned | **Ship the `=` editor row in the same epic.** | A Bob decision requires it (see [Disagreements](#where-the-reports-disagreed)). |
| 8 | Agents add the first instruction | **You add it.** | Agents may not edit the vault. |

## How it works

### Which notes contribute

The walk is the `parent_chain` that `bob agents requests` already returns. Only the note holding the checkbox and its `parent:` links count, not links or mentions.

```mermaid
---
title: "Which notes give a task its standing instructions?"
accTitle: "Collecting agent_instructions along the parent chain"
accDescr: "A task in sase_bob.md collects agent_instructions from its own project note and from the dev area. The vault root is walked but skipped. The result is copied to the bead at draft, broad note first."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 26
    wrappingWidth: 240
---
flowchart TD
  TASK["`**Tagged task**<br/>any #agent task`"]
  PROJ["`**sase_bob.md**<br/>project: contributes`"]
  AREA["`**dev.md**<br/>area: contributes`"]
  ROOT["`**root.md**<br/>vault root: skipped`"]
  BEAD["`**Instructions section**<br/>dev first, sase_bob last`"]
  READ["`**Bead readers**<br/>worker, swarm, planner`"]
  TASK -->|"lives in"| PROJ
  PROJ -->|"parent"| AREA
  AREA -->|"parent"| ROOT
  PROJ ==>|"copied at draft"| BEAD
  AREA ==>|"copied at draft"| BEAD
  BEAD -->|"read by"| READ
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class TASK,PROJ,AREA focus
  class BEAD,READ outcome
  class ROOT muted
```

*A task collects instructions from its own note and each area or project above it. The bead keeps the copy made when it was drafted.*

### When the text is copied

A bead keeps the instructions it was drafted with. A redo reads them fresh. To change a bead already in flight, add a bead note, which running agents must read before they finish. [The note-edit diagram](#figure-edits-after-drafting) separates what a retry, a redo and a running agent would each see after you edit a note.

<div id="figure-edits-after-drafting">

```mermaid
---
title: "Which instructions apply after a Bob note edit? (proposed)"
accTitle: "Proposed handling of standing instructions after a note edit"
accDescr: "A retry reuses the draft. A running agent keeps that copy and must read any bead note before finishing. A redo reads the notes again."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TD
  EDIT["`**Bob note**<br/>You edit an instruction`"]
  RETRY["`**Same bead**<br/>Keeps the draft copy`"]
  LIVE["`**Running agent**<br/>Keeps the draft copy`"]
  REDO["`**Fresh read**<br/>Uses current notes`"]
  NOTE["`**Add a bead note**<br/>Agent must read it<br/>before finishing`"]
  EDIT -.->|"Retry"| RETRY
  EDIT -.->|"In flight"| LIVE
  EDIT -.->|"Redo"| REDO
  LIVE -.->|"To change the guidance"| NOTE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class EDIT focus
  class RETRY,LIVE muted
  class REDO,NOTE outcome
  class EDIT,RETRY,LIVE,REDO,NOTE proposed
```

_A retry keeps the draft, a redo reads current instructions, and a bead note can redirect work in progress._

</div>

**Editing a note never disturbs existing work.** The text stays out of the task's intent digest and the mirror digest, so changing `dev.md` does not hold or flag the tasks below it.

### Precedence

The task and its Feedback win over instructions. Instructions never relax the bridge's own rules.

## What you will see

### The Instructions section

In the TUI, using the lavender rail that Bob Task already has (the `dev` line is an invented example):

```text
INSTRUCTIONS
│ From dev:
│ - Check the relevant tests first.
│
│ From sase_bob:
│ - Make sure you explore the sase, bob-cli, and sase-bob
│   repos before deciding on your plan.
```

**Section order: Bob Task → Feedback → Instructions → Description.** Bob Task must stay first, because the Agents tab uses the first section as its one-line preview (`agent_session_preview_cache.py:307`).

### The description pointer

**The description gains one paragraph, only when instructions exist:**

> Follow this bead's Instructions section too (`task_type_fields.agent_instructions`). Bryan wrote them for every task under the notes they name. If two conflict, the later one wins, and the task and any Feedback win over both. They never relax the rules below. If you write a plan, include what its workers need.

The last sentence matters: 25 of the 37 beads were plan tasks, and an epic's phase workers read their own beads, not this one.

### Every surface

| Surface | Work |
| --- | --- |
| `sase bead show`, `read`, JSON | None |
| TUI bead lane and swarm card | **Fix two details.** "From dev:" renders bold but "From sase_bob:" does not, because the heading pattern rejects `_` (`section_presentation.py`). The swarm card also calls the Description "agent instructions" (`sase_clan_summary_task.py:363`); say "worker rules" instead. |
| TUI detail and preview, triage gates, bead pages, mobile, Telegram | None expected. They use the shared section list or `bead show` text. |
| Research swarm brief | **Reword.** It puts every section under "quoted as data". Give this one its own lead-in: "Instructions to follow (fenced so macro-like text stays literal)". Keep the fence. |
| `#bob(...)` prompt | **Add** the same fenced block, outside the quoted task |
| `sase bob claim` | **Add** the pointer to the bead. Its output carries no note text today, so keep it that way. |
| `sase bob mirror` | **Add** the exact text, so you can check before launching |
| `sase bob preview` | **Add** one line: `instructions from dev, sase_bob` |
| `bob agents requests -t` | **Add** the items by source note |
| Area and Project Cards | **Add** an `=` row and a quiet chip such as `2 agent instructions` |

"None" rests on my render for the section list, the rail and the swarm brief, and on code reading for the rest. Nobody ran the live TUI, a hosted page, mobile or Telegram with this field.

## Recommended solution

### Four phases

One epic with four phases. The feature is usable after phase 3.

1. **`sase`** (independent): the swarm lead-in, the heading pattern and the swarm card wording (see [Every surface](#every-surface)). None should mention Bob. No `sase-core` change.
2. **`bob-cli`:** parse and validate the property, return it on each `parent_chain` entry (additive, still schema 3), show it in `bob agents requests -t`, block agent writes, and document it.
3. **`sase-bob`:** the section field, [description pointer](#the-description-pointer), refusal, `#bob` and claim changes, and `mirror` and `preview` output. An older `bob` simply yields no instructions. On a `sase` without sections, put the text in the description.
4. **`bob-plugins`, then `bob-cli`:** first a plugin that accepts the new row, with its list editor and chip, then the settings row itself (see [Editor rollout](#editor-rollout)).

[The older-versions diagram](#figure-older-versions) follows a bead through both version checks, showing where its instructions would appear if Bob or SASE is older.

<div id="figure-older-versions">

```mermaid
---
title: "Where would Bob instructions appear? (proposed)"
accTitle: "Proposed bead output with older versions of Bob or SASE"
accDescr: "An older Bob or an unset property gives no instructions. With instructions, SASE displays a separate section if supported and otherwise puts the text in the description."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 22
    wrappingWidth: 260
---
flowchart TD
  TEXT{{"`**Does Bob supply instructions?**`"}}
  NONE["`**Unchanged bead**<br/>No instructions added`"]
  SECTIONS{{"`**Does SASE support sections?**`"}}
  DIRECT["`**Description**<br/>Contains the full text`"]
  POINTER["`**Instructions section**<br/>Description points here`"]
  TEXT -.->|"No, older Bob<br/>or unset property"| NONE
  TEXT -.->|"Yes"| SECTIONS
  SECTIONS -.->|"No"| DIRECT
  SECTIONS -.->|"Yes"| POINTER
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class TEXT,SECTIONS decision
  class NONE muted
  class DIRECT,POINTER outcome
  class TEXT,SECTIONS,NONE,DIRECT,POINTER proposed
```

_Bob determines whether the bead receives instructions, and SASE section support determines where the reader finds them._

</div>

**Then you** add the sentence to `sase_bob.md` and run `sase bob mirror` on any task there to confirm it appears.

### Tests that matter most

- Two contributing notes appear in the right order, and a sibling project sees only `dev`.
- A task in a notebook inherits through it.
- With no property set, today's bead is byte-for-byte unchanged.
- A bad value is refused, and the refusal clears after the fix.
- A retry after a note edit adopts the same bead.
- Macro-like text stays literal in the swarm and `#bob` prompts.
- An agent's attempt to write the property is refused.

### Left out of version one

Leave out an "ignore my parent" switch, instructions on `root.md`, inherited `sase` blocks, automatic de-duplication, and any search or color change.

## Open questions with defaults

| Question | Default if you don't answer |
| --- | --- |
| Is `agent_instructions` the right name? | Yes. Runner-up: `sase_instructions`, which sorts beside `sase_project`. |
| Should one bad value on `dev.md` block new dispatches under it? | Yes, with the self-clearing row. Beads already drafted are unaffected. |
| Should the first sentence also name `bob-plugins`? | Keep your wording. Consider adding it, since this feature touches that repo. |
| Should searches skip this text? | No. Revisit if searching `bob-cli` returns too many `sase_bob` beads. |

## Traps for the implementer

### Parsing and matching

- **YAML can change an instruction silently.** I confirmed both cases:
  - `- Note: explore the repos` becomes a mapping. Refuse it.
  - `- Run #plan before you start` becomes just `Run`. Bob's property parser keeps the original bytes, so it should be able to spot the dropped comment and refuse that too.

  Name the note and the fix in both: "put quotes around each item in dev.md". The `=` editor should always write quotes.
- **Use the real property parser** (`props/document.rs`). The helper that reads `sase_project` handles only one-line values.
- **Add the field to `PROSE_FIELDS`** in `sase-bob`. That one tuple keeps retries matching their bead and runs the leak check.

[The YAML-error diagram](#figure-yaml-dispatch-errors) traces how an unquoted item that becomes a mapping or loses its text at a comment would block new dispatches under that note.

<div id="figure-yaml-dispatch-errors">

```mermaid
---
title: "When would a Bob note block dispatch? (proposal)"
accTitle: "Proposed checks for unquoted YAML items and long notes"
accDescr: "If YAML produces a mapping or drops a comment, new dispatches under that note stop. Quoting the items fixes these errors. Length alone warrants a warning."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 22
    wrappingWidth: 260
---
flowchart TD
  MAP["`**Unquoted item**<br/>Note: explore the repos`"]
  CUT["`**Unquoted item**<br/>Run #plan before you start`"]
  LONG["`**Length alone**<br/>Over about 1,000<br/>characters per note`"]
  BLOCK["`**Either error blocks**<br/>new dispatches<br/>under that note`"]
  FIX["`**Quote each item**<br/>The refusal clears`"]
  WARN["`**Warn only**<br/>No hard limit`"]
  MAP -.->|"Becomes a mapping"| BLOCK
  CUT -.->|"Only “Run” remains"| BLOCK
  LONG -.->|"Valid text"| WARN
  BLOCK -.->|"Task warning names the note"| FIX
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class MAP,CUT,LONG,WARN decision
  class BLOCK risk
  class FIX outcome
  class MAP,CUT,LONG,WARN,BLOCK,FIX proposed
```

_Quoting each item clears these errors, while valid instructions over about 1,000 characters per note trigger only a warning._

</div>

### Privacy and inheritance

- **The text may be published.** 21 of 28 requests on this host went to public stores. Say so in the setting's help. When a private note is in the chain, leave out the "From …" names, as the task's location line already does.
- **Moving a note changes what its tasks inherit.** Two older `sase_bob` beads show `sase` as its parent; it is now `dev`. The `preview` line makes that visible.

### Editor rollout

- **The plugin rejects unknown rows.** It checks the exact number and order of settings, so a new row from `bob` would turn off typed settings on every area and project note. Release a plugin that accepts the new row first.
- **Nothing will force the editor row.** Bob's coverage test only checks keys already in the settings contract, so a new key can slip past it, as `sase_project` did.

## Where the reports disagreed

| Topic | Positions | Decision and evidence |
| --- | --- | --- |
| **Name** | `agent_instructions` (cld, gem); `sase_task_guidance` (cdx); `task_instructions` (grk) | **`agent_instructions`**, labelled **Instructions**. `task_instructions` could be read as instructions for you. |
| **Quoted as data?** | Yes (cdx); no (cld, grk, gem) | **No.** `bead read` would print "not instructions … to run" directly under the heading INSTRUCTIONS. This is about clarity: all four researchers followed this task's own quoted "explore the repos" note, so quoting did not stop them here. |
| **Refresh at launch?** | Yes (grk); freeze at draft (others) | **Freeze.** Across 27 launches on this host, a request waited a median of 5.6 minutes and at most 19. The bridge also has no way to edit a drafted bead's fields. |
| **Bad value** | Refuse (cdx, cld, grk); warn and skip (gem) | **Refuse.** A bad `sase_project` already writes a `⚠️ AGENT:` row that clears itself once fixed. Skipping would silently run agents without your guidance. |
| **`=` editor** | Defer (cdx, grk, gem); same epic (cld) | **Same epic.** Bob's `decisions:card-editors-cover-authored-type-fields` requires that, or a filed task plus a read-only row, which needs plugin work anyway. |
| **Links in the text** | Reject (cdx); strip (cld, grk, gem) | **Neither.** Have `bob` return the same resolved text parts it returns for task lines. The bridge's existing link rules then hide private targets. |
| **Length** | Hard caps (cdx, grk); warn (cld) | **Warn** past about 1,000 characters per note. A cap adds another way to block work. |
| **Separate color; hide from search** | gem only | **Skip both.** They are the only reasons to touch `sase-core`. |

## Evidence and limits

- **Question answered:** How should an area or project note give standing instructions to every agent that works on a task beneath it, and is that a good idea? (Bead `sase-24e`, task `sase_bob.md#^bob-bead-task-instructions`.)
- **Sources merged:** the [cdx](bob_inherited_agent_instructions__cdx.md), [cld](bob_inherited_agent_instructions__cld.md), [grk](bob_inherited_agent_instructions__grk.md) and [gem](bob_inherited_agent_instructions__gem.md) reports. cdx has the fullest recovery analysis, and gem the longest surface list.
- **Checked directly:** current checkouts of `sase`, `sase-core`, `sase-bob`, `bob-cli` and `bob-plugins`; live `bob agents requests`, `sase bob mirror` and `sase bob preview` output; and the relevant SASE and Bob decision records.
- **Rendered in memory:** the proposed section through the installed SASE renderers, covering the section list, the rail and the swarm brief.
- **Small samples:** bead counts cover only the `sase` store. Routing and timing come from one host's ledger of 28 requests.
- **Not proven:** that `bob` can cheaply resolve links inside frontmatter, or that agents follow unquoted instructions more reliably than quoted ones.
