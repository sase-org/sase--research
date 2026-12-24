---
title: Bob task link mirroring
author: research.sase-24k.grk
bead: sase-24k
related_bead: bob-cli-15m
date: 2026-12-24
---

# Mirror Bob task links as labelled context, and snapshot only the rest

Build this. A bob task bead should carry the other tasks its source task points at, as a labelled link when that task already has a bead, and as a one-hop text snapshot when it does not. The goal in `sase-24k` is the right goal: a later agent, and a later audit, should be able to see why the task exists and what it depends on without opening the vault.

The stated mechanism needs six adjustments, called out in [Adjustments](#adjustments). The important ones are: keep Bob's open label vocabulary out of SASE's closed relation registry; keep vault blocking in Bob rather than copying it into `sase bead dep`; put a first-class label and sentence on one new directed `context` relation; and treat a missing body as a visible gap, never as a reason to refuse the bead.

```mermaid
---
title: "What should a linked task become on the bead?"
accTitle: "Routing a linked Bob task onto a bead"
accDescr: "A decision flow sends private and mail targets to an omission, text mentions to a skip, tasks that already have a bead to a labelled context link, and every other task to a one-hop text snapshot."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 16
    wrappingWidth: 220
---
flowchart TD
  START["`**Linked task**<br/>on this Bob task`"]
  QPRIV{{"`**Private or mail?**`"}}
  OMIT["`**Omit the body**<br/>show private link`"]
  QMENT{{"`**Text mention only?**`"}}
  SKIP["`**Skip the body**<br/>it is not context`"]
  QBEAD{{"`**Target has a bead?**`"}}
  LINK["`**Context link**<br/>label plus sentence`"]
  SNAP["`**Text snapshot**<br/>one attachment`"]
  START --> QPRIV
  QPRIV -->|Yes| OMIT
  QPRIV -->|No| QMENT
  QMENT -->|Yes| SKIP
  QMENT -->|No| QBEAD
  QBEAD -->|Yes| LINK
  QBEAD -->|No| SNAP
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class START focus
  class QPRIV,QMENT,QBEAD decision
  class LINK,SNAP outcome
  class OMIT,SKIP muted
```

A linked task becomes a labelled context link when a bead already exists, and a one-hop text snapshot when it does not. Private targets, mail, and text mentions contribute no body. Rendered with Mermaid CLI 12.0.0 at 662.7×848 px, fit 98.5%.

## Verdict

This is a good idea, and the corpus is already here. On 2026-12-24 `bob relations list --all` reported 527 LINKS edges across 17 labels in use (18 rows with the zero-use configured label included). SASE already drafts a bead per `#agent` task, already receives `snapshot.relations[]`, and already writes a bead link for a target it can see. What it writes is too coarse to work from, and what it drops is the actual task.

I would still build link mirroring. I would build the design in [Recommended solution](#recommended-solution), which keeps the requirement's two outcomes and changes the substrate they land on.

## What the bead asks for

`sase-24k` quotes the vault task `sase_bob.md#^bob-task-link-mirroring`:

1. If necessary, improve SASE bead relation labels so they can support Bob. The parenthetical cites `bead:bob-cli-15m`.
2. A task link whose target already has a bob task bead becomes a bead link with the appropriate relation label.
3. A task link whose target has no bob task bead becomes a file snapshot, attached to the bead.
4. The bead then holds the context a later agent or audit needs.

`bob-cli-15m` is a separate in-progress bob-cli bead: every task relation label must have a description, shown wherever a label is shown (Obsidian and the capture panel). The parenthetical is both a citation of that work and a real cross-project bead id. The design below serves both readings. It does not wait on `bob-cli-15m`, and it does not try to close it.

## What already ships

Three layers already touch this, and they disagree.

**Bob stores four different facts under the words "task link".** The glossary is the contract:

| Fact | Where it lives | What it does |
| --- | --- | --- |
| Task dependency | Authored `⛓️ **DEPENDS ON:**` line | Blocks the task while any target is open. `decisions:task-deps-are-depends-on-links` |
| Blocks line | Generated `🧱 **BLOCKS:**` | The other end of Depends-On. Bob never reads it back |
| Task relation | Authored `🪢 **LINKS:**`, optional label of 1–40 characters | Directed and inert, unless the label is configured to cancel, complete, merge, or offer a successor |
| Linked-from line | Generated `🪢 **LINKED FROM:**` | Mirrors incoming relations, and also lists inert text mentions `(💬 mentions)` |
| Inline task link | Title, requirement, or note | A block link in the words the agent must read |

`bob agents requests` already exports the four managed lines as `snapshot.relations[]` with `kind` of `depends-on`, `blocks`, `links`, or `linked-from`, and `origin` of `authored` or `generated` (`docs/reference/json-outputs.md`). `--task` returns one task even when it is not tagged `#agent` and even when it is done or cancelled (`docs/agents.md`, Requests). A snapshot of an unbound task does not need a new bob verb.

**sase-bob already mirrors relations, and then flattens them.** `mirror.py` renders a `Related:` section and collects `(kind, bead id)` pairs. `draft.py` turns every pair into `BeadDraftLink(target=f"bead:{id}", why=f"Bob {kind}")`. `sase_api._ensure_related_link` writes one undirected `related` edge, and returns without writing when `project.show(target)` fails. The comment on that function says a related task in another project must not fail the draft. `tests/test_sase_api.py` locks the behavior: a missing bead is skipped, and the surviving edge is `related` / `Bob depends-on`.

Bead identity today comes from this host's dispatch ledger only (`bound_beads_from_ledger` maps the anchor and the bead id). A target bead that lives in bob-cli, or that another machine drafted, is invisible, so the link is skipped and the task body is not saved either. `bead:bob-cli-15m` is exactly that case: `sase bead read` can see it from the sase project, and the bridge will not link it.

**SASE relation labels are a closed registry with a 240-character why.** The writable slugs are `related`, `supersedes`, `implements`, and `derives-from`. `blocks` and `depends-on` are reserved and must go through `sase bead dep`, because those edges change readiness. `related` is undirected. The why is one line. Plugin rows may be concatenated later; v1 lookup still accepts builtins only. Bead read already prints links from the displayed bead's perspective, with `→`, `←`, and `↔`, and puts the why on the next line (`docs/reference/work-units/bead-cli-inspection.md`).

The lossy edge an agent sees today is:

```text
LINKS
  ↔ related · bead:sase-xxxx
    Bob depends-on
    derived · added …
```

That row does not say "inspired by", does not show the sentence `bob-cli-15m` wants, does not block or unblock anything, and does not exist at all when the other bead is in another project. Unbound targets are worse: `names_target` drops a managed link whose display text is only the note stem, so the bead often omits the target entirely. The title and locator of an unbound task are deliberately kept off the bead.

## What the vault's labels actually are

The catalog on 2026-12-24, from `bob relations list --all -f json`:

| Label | Edges | Inverse phrase | Effect |
| --- | ---: | --- | --- |
| implemented by | 321 | implements | completes the source, moves dependents |
| superseded by | 76 | supersedes | cancels the source, moves dependents |
| inspired by | 53 | inspires | none |
| merged into | 26 | merged from | merges the source |
| verified by | 20 | verifies | completes the source, moves dependents |
| extended by | 9 | extends | completes the source, moves dependents |
| duplicate of | 8 | duplicated by | cancels the source, moves dependents |
| starts after | 4 | starts before | successor offer |
| notes from | 2 | — | none |
| idea for | 1 | — | none |

Eleven labels are undescribed. The one described row, `recurred from`, carries Bob's fixed chain sentence. Six further labels are hidden one-use phrases; several read as leftover prose rather than names. `decisions:relation-label-hide-is-suggestions-only` says hiding removes a label from suggestions only. A mirror still has to keep a hidden label, because the LINKS line still says it.

Two consequences follow.

The vocabulary is open, small, and partly noisy. It is a vault catalog with rename, inverse phrase, and a one-sentence description. It is not a SASE-wide relation slug list. Registering "implemented by" or "picks out good hard-drive" as artifact relations would freeze one vault's words into every project.

The high-count labels collide with SASE slugs and point the other way. Bob authors `implemented by` on the task that gets completed, and the other end reads `implements`. SASE authors `implements` on the plan or agent that does the implementing, with the bead as the target. Bob authors `superseded by` on the old task. SASE authors `supersedes` on the replacement. A string match would reverse the 321 `implemented by` edges and the 76 `superseded by` edges. Those labels also have vault effects (complete, cancel, merge). Copying the effect into SASE would close or merge beads because of a Bob label. The vault already applies the effect, or it has not been committed yet. The bead records the words. It does not replay the gesture.

`decisions:corpus-before-mechanism` is satisfied. The corpus is 527 edges and a bridge that already stores a degraded form of them. The mechanism to add is a label on an existing link type, plus a snapshot the bridge already knows how to render.

## The contract hole

`bob agents requests` drops the label. The fixture in `src/native/agents/requests_tests.rs` (`relations_follow_owned_managed_lines_and_resolve_like_inline_links`) feeds this line:

```text
🪢 **LINKS:** follow-up of [[dup#^x]] • [[mail/thread#^id]]
🪢 **LINKED FROM:** [[#^local]] (💬 mentions)
```

The JSON assertion checks kind, origin, display, locator, lane, and `mail`. It never sees `follow-up of`, and the mention has the same shape as any other linked-from target. `Relation` in `requests/targets.rs` is only `kind`, `origin`, and targets. Display text is the wikilink alias or the note stem. The prefix label, the inverse phrase, the catalog sentence, and the mention marker never leave bob-cli.

Until those four fields exist, sase-bob cannot tell "inspired by" from "implemented by", and cannot tell a mention from a real inverse relation. Stuffing `Bob links` into the why is the best the current payload allows. Improving SASE's relation-label rendering without this payload would produce a prettier header over an empty fact.

Schema 3 can grow these fields without a version bump. sase-bob already keeps unknown request fields, and it rejects a missing or different `schema_version`. Add the fields as optional. An older bob leaves them absent, and the bridge falls back to kind-only links.

Each `relations[].targets[]` item should gain:

| Field | Meaning when present |
| --- | --- |
| `label` | Authored label, already normalized, or absent for a plain link, a dependency, or a mention |
| `inverse` | The other end's phrase, when Bob has one |
| `description` | The catalog sentence, when one is written. Absent while `bob-cli-15m` is unfinished |
| `mention` | `true` for a `(💬 mentions)` entry. Absent or false for a real relation |

Descriptions stay one sentence. The bead link why is capped at 240 characters, which is enough for a sentence and too small for a task body. The body belongs in the attachment, which is what the requirement already says.

## Critique of the stated plan

The split (bead link when a bead exists, snapshot when it does not) is the right split. A live bead is a better record than a copy, because the other task's bead moves through its own generations. A copy is the right record when there is nothing to link, because the agent still needs the words.

Four parts of a literal reading would make the feature reliable-looking and wrong.

**One undirected `related` edge for every Bob kind.** Direction is the meaning of `inspired by` and `starts after`. `related` renders `↔` from either end. The kind survives only as the free-text why, which bead read does not treat as the label. Two Bob edges of different kinds between the same pair would also collapse: dedup is by relation slug plus target.

**`sase bead dep` as the home for Depends-On.** A dependency blocks in the vault, and dispatch already refuses an ineligible blocked task. By the time a bead is drafted, open prerequisites are usually finished, so a SASE dep would point at a closed bead or, if both beads were open, would block a task the vault had already released. Cross-project deps cannot block across stores. `blocks` and `depends-on` are reserved as artifact slugs for this reason: they mean scheduling. Bob's Depends-On line should become context the worker can read, with the vault remaining the scheduler. `decisions:rust-core-required` still applies to the label fields, because every frontend that shows a bead has to show the same label.

**A raw vault excerpt as the snapshot file.** The bead mirror exists specifically so a public or shared bead does not receive vault paths, mail subjects, or unfiltered wikilinks. A file copy of the task block would undo that. The snapshot should be the same bead-policy text mirror, with a header. Private-chain targets and mail targets already become `[private link]` and must never become a file.

**Capture once, inside `bob_task`, and stop.** The `Related:` lines are inside the quoted task text. A redo with the same external ref does not rewrite that text. A linked task's body can change without the source task's digest changing, so a snapshot rots while the bead stays current. Bead links do not rot, because the other bead is the record. Snapshots need a refresh at the moment a worker is about to read them.

The current fail-soft skip is also the wrong failure. Another project's bead is treated like a missing id. The task then has neither a link nor a snapshot. That is the gap `bead:bob-cli-15m` demonstrates.

## Adjustments

These change the written requirements. Each one is load-bearing.

1. **Add a directed `context` / `context-of` relation, plus optional `label` and `inverse_label` on the link row.** The slug stays closed and means "this bead needs that record in order to be understood." The label is Bob's phrase (`inspired by`), shown as the row title. The why remains the one-sentence description. This is the SASE relation-label work the bead allows "if necessary," and it is necessary. Do not add one slug per vault label. Do not map Bob phrases onto `implements` or `supersedes`.

2. **Resolve bead targets across projects.** Use the same lookup `sase bead read` uses. Store `bead:<id>` on the working bead's project. A failed lookup becomes a snapshot, not a silent skip. Do not write the edge into the other project's store. Incoming cross-project edges stay invisible on the target bead until a later index can see every project. The worker reads the source bead, which has the outgoing edge. That is the v1 guarantee.

3. **Keep scheduling in Bob.** Depends-On and Blocks become `context` rows labelled `depends on` and `blocks`, with fixed sentences the bridge owns ("This task waits on that task." / "That task waits on this one."). They do not call `sase bead dep`. Vault effects (complete, cancel, merge, successor) are recorded as words and are not replayed.

4. **The snapshot is the bead-policy text mirror, one hop, no nested media.** Same privacy rules as the task mirror. Header carries locator, kind, label, inverse, lane, digest, and captured time. The linked task's images and attachments stay in the vault. A context file that embedded them would copy someone else's media onto this bead.

5. **Context failure must not hold the draft.** A missing attachment, an unknown future relation kind, or a snapshot over the cap leaves a row in the context note and still creates the bead. The task mirror's existing hold for an unknown relation kind stays as it is for the task body. The new context pass is the tolerant one.

6. **Mentions are not context.** When `mention: true` is present, skip the target. Until bob sends that bit, linked-from targets that have beads become label-less `context` links, and linked-from targets without beads become index lines only. That avoids attaching a file for every casual mention while the bit is missing.

7. **Inline task links in the title, requirements, and notes are in scope.** They are the sentences the worker has to understand. Kind `inline`, empty label, sentence "Named in the task text." The same locator already covered by a managed edge is not snapshotted twice.

8. **Cap the copy.** At most 8 snapshot files, and at most 64 KiB of mirror text each. Prefer managed edges over inline links. Further targets stay on the index as a title and locator, with the reason `over cap`.

9. **Put context beside the quoted task.** A bead note titled Context is the index. It lists every row and the `@attachment:` token for each file. Remove the lossy `Related:` section from `bob_task` in the same change, so the quote stays the task Bryan wrote and the index cannot drift from the edges.

10. **Refresh snapshots when a worker is about to start, and when a new generation is drafted.** Compare digests. Append a note and a new file when the body changed. Leave the previous file in place with a superseded line. A bead that appears later for a snapshotted locator is the same promotion: add the `context` link, mark the index row superseded, keep the file as the text the earlier capture saw. Launch still proceeds if the refresh fails. There is no timer and no vault write.

11. **Show a description when Bob has one.** An undescribed label still mirrors. The row says "No description yet." Hidden labels still mirror. `bob-cli-15m` can land on its own schedule. SASE is another surface that displays the sentence, not a second place that requires one.

12. **Store the task locator as an optional bob task-type field.** The prose `Task:` line and one machine's ledger are a weak join key. New beads record the locator. Lookup order is ledger anchor, then the agent note's bead id from `bob agents show`, then a locator field match across enabled projects, then a snapshot.

13. **The worker prompt carries the index, and inlines a snapshot body only while it is small.** Always include label, title, bead id or attachment name. Inline the mirror text when that file is under 2 KiB and the inlined total is under 8 KiB. Larger bodies stay attachments, with an explicit open line. The durable copy is the bead, which is what an audit reads later.

## Recommended solution

### The row

One `context` edge, always stored on the bead being drafted, source to target:

| Bob fact | Label stored | Why |
| --- | --- | --- |
| Depends-On target | `depends on` | Fixed sentence about waiting |
| Blocks target | `blocks` | Fixed sentence about who is waiting |
| LINKS target | the authored label, or empty | Catalog sentence, or "No description yet." |
| LINKED FROM relation | the inverse phrase | Same sentence |
| Inline task link | empty | "Named in the task text." |
| Mention | no row | — |
| Private chain or mail | no file and no title | Index line `[private link]` |
| No bead after lookup | no edge | Snapshot file plus index line |

`context` is directed: the working bead is the source, the record it needs is the target. `context-of` is what the other bead would show if the edge were read from its side. v1 does not write that reciprocal edge into the other project.

The link row gains `label` and `inverse_label`, both optional, single line, label at most 40 characters to match Bob. Bead read, the hosted page, and the TUI use `label` as the displayed relation when it is set, and the registry slug otherwise. Incoming display uses `inverse_label` when set. The why stays the sentence, still at most 240 characters. Origin stays `derived`.

This is core bead behavior (`decisions:rust-core-required`). The fields and the new builtin live in sase-core, with the Python binding and `sase-core-revision.txt` moved in the same release window. sase-bob calls the binding. It does not invent a second link store.

### The snapshot file

Markdown, bead-policy mirror, one file per uncovered target:

```markdown
# inspired by

No description yet.

- Locator: sase_bob.md#^example
- Lane: ready
- Digest: abcdef123456
- Captured: 2026-12-24T14:00:00Z

<bead-policy mirror of that task>
```

File name `context-inspired-by-1.md`, or `context-depends-on-1.md` when there is no user label. The slug is the label key folded to lowercase letters, digits, and hyphens. The context note is the only prose that references the file:

```markdown
## Context

- **depends on** · bead:bob-cli-15m · Relation labels that explain themselves
  This task waits on that task.
- **inspired by** · @attachment:context-inspired-by-1.md
  No description yet. Lane ready · as of abcdef123456.
- **mail** · [private link]
```

`sase bead read` groups `origin=derived` and `relation=context` under a CONTEXT heading, ahead of ordinary LINKS. Each row is the label, then the bead title and project, or the attachment name. The sentence is the second line. Provenance stays dim and on the third line, the way link rows already work. The Bob bead accent `#D7AFFF` stays the task-type color. Context rows use the existing `→` glyph, so a dependency does not grow a new visual language.

### When it is written

| Moment | What changes |
| --- | --- |
| Draft | Full capture. Links, files, context note, prompt index |
| New generation (digest changed) | Capture again on the new bead. `derives-from` stays the lineage edge |
| Launch, before the worker prompt | Refresh snapshot digests. Append only when a digest changed or a bead has appeared |
| Explicit refresh | Same append, for a human or a later reconcile command |

Same-store dedup stays: repeating an identical `context` edge is an unchanged success. A second Bob kind between the same pair is a second edge, because the label differs. That is a reason the label has to be part of the edge identity for `context`, or two labels between one pair collapse the way `related` collapses them today. Put `(relation, label, target)` in the derived-edge identity for this slug only.

### Lookup

For each task target, in order:

1. This host's ledger, by locator anchor.
2. `bob agents show` on each `agent_stems` entry, read-only, for a recorded bead id.
3. Enabled projects, by the optional `locator` task-type field.
4. Snapshot.

Step 3 is why the field exists. Searching `bob_task` prose for a locator will mis-hit quotes and redo text.

### What the worker sees

The description contract gains one short paragraph: read the Context note, open every context bead, and open every context attachment before planning. The launch prompt prints the index. Small snapshot bodies are inlined under the caps in adjustment 13. The quoted Bob Task section remains quoted data.

### Ownership

| Repo | Change |
| --- | --- |
| bob-cli | Optional `label`, `inverse`, `description`, and `mention` on relation targets, still schema 3. Tests extend the existing relations fixture, including `follow-up of` and `(💬 mentions)` |
| sase-core | Builtin `context` / `context-of`. Optional `label` and `inverse_label` on the link wire. Bead-read and page rendering prefer the label. Edge identity for `context` includes the label |
| sase | Binding pin, bead-read presentation if any Python remains, docs for the new slug and the two new fields |
| sase-bob | Stop collapsing to `related`. Cross-project resolve. Context note, snapshots, caps, privacy, prompt index, launch refresh, optional `locator` field. `Related:` leaves `bob_task` |

Ship the bob-cli fields and the sase-core slug in either order. sase-bob's new behavior turns on when it can read the fields; without them it still writes kind-level `context` links and still snapshots managed unbound targets other than linked-from. That interim is useful, and it is honest about missing labels.

### How Bryan checks it

Draft two `#agent` tasks in a private scratch note. Task A `inspired by` task B, and task A `DEPENDS ON` a third task that has no `#agent` tag.

- After A is drafted, `sase bead read` shows CONTEXT with `inspired by` pointing at B's bead, and a `depends on` attachment whose text is the third task's mirror. The why is the sentence, or "No description yet."
- Retitle the third task, then launch A. The new prompt's index names a refreshed attachment, and the previous file remains with a superseded line.
- Point A at a bob-cli task that already has a bead, such as the task behind `bob-cli-15m`. The row target is `bead:bob-cli-15m`, and the draft succeeds.
- Add a mail link and a private-chain link. The index shows `[private link]` and the attachment list grows no file.
- Confirm A does not `sase bead dep` anything, and a blocked Bob task is still ineligible for dispatch.

### What I would leave out

A global cross-project backlink index. Reciprocal writes into the target project. `sase bead dep` mirroring. One SASE slug per Bob label. Replaying cancel, complete, and merge. Recursive snapshots. Raw vault excerpts. A poller. Holding dispatch because a neighbor task failed to export. Purging a superseded snapshot. Waiting until every label has a description.

Those are real follow-ups if the v1 rows turn out to be hard to walk from the other bead's side. They are the wrong first build.

## Sources

- Bead `sase-24k`, Bob Task section, read 2026-12-24. Bead `bob-cli-15m`, title and Bob Task section.
- sase-bob `src/bob_sase/mirror.py` (`Related:`, `related_beads`, `names_target`), `draft.py` (`_draft_links`, `bound_beads_from_ledger`), `sase_api.py` (`_ensure_related_link`), `tests/test_sase_api.py` (`test_related_bead_links_are_written_and_missing_targets_are_skipped`), `docs/bob-contracts.md` (relations and the `related` write).
- sase-core `artifact_link/relation.rs` (closed registry, reserved `blocks` and `depends-on`) and `artifact_link/wire.rs` (240-character why). sase `docs/reference/artifact-links.md`, `docs/reference/work-units/bead-cli-inspection.md`, `docs/reference/work-units/bead-attachments.md`.
- bob-cli `docs/task-relations.md` §§1–2, `docs/agents.md` Requests, `docs/reference/json-outputs.md` relation kinds, `src/native/agents/requests_tests.rs` relations fixture, `src/native/agents/requests/targets.rs`.
- `sase memory read` for sase `decisions:rust-core-required` and `decisions:corpus-before-mechanism`, and bob-cli `decisions:task-deps-are-depends-on-links`, `decisions:relation-label-hide-is-suggestions-only`, and the glossary strands `task-relation`, `task-link`, `task-dependency-link`, and `task-mention`.
- `bob relations list --all -f json` on 2026-12-24. Counts and label rows only. No task bodies were copied into this report.
