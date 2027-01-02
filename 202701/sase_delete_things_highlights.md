# `sase_delete_things`: the most useful points so far

> **Question.** While the full critique (`sase-2bb`) finishes, what are its most useful
> points, and do they hold up?

_Interim highlights for `sase-2bd` · 2027-01-01 · sase at `b941cbebc3`. Built from the four
finished swarm reports plus a new usage check on athena, apollo and hypnos._

## Short answer

1. **Start with five small deletions.** `%repeat`, the two `eval_*` macros, and the Files and
   Agent panes. No real use of any of them turned up.
2. **Cancel the hijack task.** You used hijack on 11 days since Nov 3, and reboot now depends
   on it.
3. **Add mentors to the list.** You have never used them on any machine since recording
   began, yet a scheduler job still looks for them.
4. **Do not trust a "never used" claim that only checked apollo.** Three of the four reports
   did that, and athena contradicts them on five features.
5. **Delete for clarity, not for size.** Everything ready to cut is about 86,000 lines.
   December alone added about 179,000.

## What the new check changed

![Days you used each feature, by machine](sase_delete_things_highlights_usage.png)

**Takeaway:** the bottom group is safe to plan around. The top group is not.

- **The `:` console is the biggest correction.** Two reports put it high on their delete
  lists. You opened it 13 times on athena, most recently today.
- **Save marked agents (`s`)** was reported as never used. You used it 12 times on athena,
  though you never opened the browser that restores those saved groups.
- **31 commands, keys, screens and macros** show no use by you on apollo but at least two days
  of use elsewhere.

## Your seven tasks

| Task | What to do | Do the four reports agree? |
| --- | --- | --- |
| Remove `%repeat` | **Delete now** | 3 of 4. The fourth said "not measured". It is now: no real use in athena's saved prompts. |
| Obsolete goals | **Delete** | All 4 say it is unused. There are no goals on any of the three machines. |
| Delete remote machines | **Delete, after moving two things out** | All 4, with limits |
| Artifacts sub-tabs | **Delete Files and Agent now** | Yes on Agent, 3 of 4 on Files. **Split on Plans and Research.** |
| Remove ALL unused macros | **Change to a named list** | All 4 reject "ALL" |
| First footprint review | **Review features, not 1,400 rows** | All 4 |
| Delete agent hijack | **Cancel the task** | 3 of 4 keep the ability. The fourth counted apollo only. |

Two details are easy to miss:

- **The Files pane is behind a beta flag.** The normal way to retire a flag would turn the
  pane on for good. The task has to say "delete the pane".
- **Two accepted decisions protect goals** (`goal-ledger` and `goals-host-binds`). Replace
  them in the same change, or agents will keep citing them.

## What would break

```mermaid
---
title: "What would break if you deleted these as written?"
accTitle: "Hidden dependencies of three delete tasks"
accDescr: "Three delete tasks, the features each would break, and the safer version of each task."
config:
  flowchart:
    rankSpacing: 30
    nodeSpacing: 14
    wrappingWidth: 230
---
flowchart LR
  H["`Delete<br/>**agent hijack**`"]
  M["`Delete<br/>**remote machines**`"]
  X["`Remove ALL<br/>**unused macros**`"]
  H1["`**Reboot**<br/>pauses agents with it`"]
  H2["`**Bead cancel**<br/>uses its records`"]
  M1["`**sudo, screenshot**<br/>use its SSH helpers`"]
  M2["`**Obsidian approvals**<br/>use the mobile gateway`"]
  X1["`**Feedback, answers**<br/>need two of them`"]
  HF["`**Keep it**<br/>cancel the task`"]
  MF["`**Move helpers out**<br/>and keep the gateway`"]
  XF["`**Delete a named list**<br/>not all of them`"]
  H -->|breaks| H1
  H -->|breaks| H2
  M -->|breaks| M1
  M -->|breaks| M2
  X -->|breaks| X1
  H1 -.-> HF
  H2 -.-> HF
  M1 -.-> MF
  M2 -.-> MF
  X1 -.-> XF
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class H,M,X focus
  class H1,H2,M1,M2,X1 risk
  class HF,MF,XF outcome
```

**Takeaway:** hijack should stay, and the other two tasks need a narrower description before
an agent picks them up.

## Where the lines are

![Source lines per feature](sase_delete_things_highlights_lines.png)

**Takeaway:** remote machines is the only large win, and it deserves its own epic. The rest
are small and look independent. `sase migrate` has to wait, because its epic (`sase-x7`) is
still open.

## Suggested order

1. **Now:** the five small deletions. Cancel the hijack task.
2. **Next, as separate small tasks:** mentors, goals, revert and restore, `tmux-agent`,
   `repro`, and saved queries.
3. **Then, as its own epic:** remote machines.
4. **After that:** one feature a week, so the list keeps moving. The daily notes for Dec 30
   and 31 both say no epic was launched for this project.

## Three questions only you can answer

1. **Do you open Plans or Research in the Artifacts tab?** Footprint never records those
   opens, because it rejects the `:` in their names. This decides the one real split between
   the reports.
2. **Do you watch apollo's agents from athena's TUI?** Athena still has apollo enrolled, and
   looking at a row leaves no trace.
3. **What do you use the `:` console for?** If it is one or two commands, a key for each could
   replace it.

## How far to trust this

- **Checked again here:** usage on all three machines, `%repeat` in athena's prompts, goals on
  athena and hypnos, line counts, and the code behind each "breaks" arrow except Obsidian.
- **Taken from the reports:** the Obsidian link, which two of them found separately, and
  goals on apollo.
- **"Used" means recorded as you** between Nov 3 and Jan 1. A few scripts that run as you may
  be included. Use by other people is not measured.
- **Line counts are estimates** from file names, without tests. Agent tribes will cost more
  than its bar suggests, because over 300 other files mention it.
- **This is not the final critique.** The swarm's lead was still writing when this was
  published, and its report should win where the two differ.

### Sources

- `research:202701/sase_delete_things_critique__cld.md` (the only report that measured all
  three machines)
- `research:202701/sase_delete_things_user_workflows__cdx.md`
- `research:202701/sase_delete_things_critique__grk.md`
- `research:202701/critique_sase_delete_things__gem.md`
- Footprint ledgers on athena, apollo and hypnos, read-only
- Code: `src/sase/footprint/ids.py`, `src/sase/reboot/`, `src/sase/agent/bead_stop/`,
  `src/sase/sudo/`, `src/sase/screenshot/remote.py`, `src/sase/main/feedback_prompt.py`,
  `src/sase/main/qa_prompt.py`
