# `#sase` Bob tasks as wired agent runs: a design for the bob ↔ SASE delegation bridge

*Researcher `cld` · 2026-12-15. Sources: the sase, sase-github, bob-cli, and bob-plugins checkouts at their current heads; read-only `bob query` / `bob capture --dry-run` probes against the live vault; the SASE and Bob decision webs; the prior consolidated report `research:202610/sase_task_system_delegation_layer/sase_task_system_delegation_layer__final.md`; and a few external product docs. This repository is public, so no personal task contents appear here beyond software task titles. I changed nothing in the vault or in any code repository.*

---

## Bottom line

1. **Yes, build it.** The most valuable part is not a faster launch: you already launch dozens of prompts a day. The value is a **closed loop with one identity**: Bob task → bead → named agent → evidence → your review in Bob's PENDING walk. Today you copy task text into a prompt by hand, and results reach the task by hand or not at all.
2. **Bob already has the right shape for this. Copy it.** Bob's Gmail integration ("the link is the wire") is a working, beautiful template:
   - one inert, Bob-owned note per external object (`mail/…`), with facts in its frontmatter;
   - a **direct link-only child bullet** under the task, which the task-anatomy registry now classifies as a `wire`;
   - one pinned writer host;
   - display-only marks (badge, pill, chip) that read the linked note's frontmatter;
   - a close card that tells the truth before you close.

   A delegated task should become a **SASE Task** in exactly that sense: the `#sase` request, an **agent wire** `- [[agents/2026/sase-2ab|🤖 sase-2ab]]`, and a **run note** that holds status and evidence.
3. **The task bead is the right delegation record, but not through the issue-mirror pass.**
   - The bead already gives you an ID, a lifecycle, the agent (a task worker's agent name *is* the bead ID), attributed notes, attachments, refs, a size that picks the model, and a close resolution.
   - The external issue mirror is the wrong engine. It is a one-way, GitHub-shaped *inventory* pass that never makes beads `ready` and never launches them.
   - Reuse its bead-level primitives instead: `external_ref` idempotency, the unique index on that key, attributed reconciliation notes, backoff state, and doctor checks.
4. **Make "auto-launch" a generic sase policy, not a bob special case.**
   - A task type (or, for humans and trusted jobs, one bead) declares `launch: auto`.
   - The existing `bead_task_triage` tick then submits the same `sase bead work <id> --yes-to-all` that the TaskTriage **Launch** button runs, instead of raising a gate.
   - Guards: default-off flag, one pinned machine, an in-flight cap, a daily budget, and usage windows.
   - After two failed launches, it **falls back to the ordinary TaskTriage gate**. Auto-launch degrades to triage, never to silence.
5. **Make evidence a sase-wide primitive, not a bob convention.**
   - Add `sase bead evidence add` (a typed note on the existing note and attachment storage).
   - Add a task-type `close.require_evidence` guard and an `outcome` (`done`, `partial`, `already-done`, `not-doable`).
   - Evidence can name the Bob **requirement** it satisfies, so the run note renders your requirements as an acceptance checklist.
6. **Your `#sase` tag needs one Bob change before anything else.** Today `bob capture` *rejects* `#sase` at an item edge as an unknown task type (`` `#sase` is not one of your task types ``) and rejects `#sase/do` outright. Reserve `#sase` the way Bob already reserves clock tags (`#off`), and add a `%a` capture directive that writes it, mirroring `%o` → `#off`.
7. **Returned work lands in Pending `[/]`, and only you settle it.** Your own decision `task-lanes-are-sticky` already says "Swarm work needs a quiet place to wait" and that WIP fills the role of a Submitted status. The return write also removes `#sase`, so **re-adding `#sase` is the "run it again" gesture**.
8. **Create one new repo, `sase-org/sase-bob`, not `bobs-org/bob-sase`.**
   - The glue is a sase plugin (task-type hook, scheduler jobs, config layer, `sase bob` command), exactly like `sase-github` and `sase-telegram`.
   - The Bob side needs no new repo: generic `bob agents …` verbs go in bob-cli, and marks go in the existing bob-plugins monorepo.
   - The conductor calls `bob`; bob never calls `sase`, just as bob calls `gog` for Gmail.
9. **Ship it in four phases, starting with a no-write dry run.** Measure acceptance rate and review minutes, not agents launched. Your review capacity is the binding constraint.

---

## 1. Is this a good idea? (critique)

### 1.1 Why it is worth building

- **Your corpus is ready for it.**
  - The vault holds **635 open tasks**: 553 Blocked, 57 Ready, 15 In Progress, 10 Next. Of these, 384 live in `sase*` notes and 104 in `bob*` notes.
  - A full `bob query --tasks 'not done'` scan takes **0.41 s**, so a one-minute poll costs nothing.
  - **376 of 635 (59%)** open tasks already carry a block ID; Bob can mint the rest (`bob capture-task-id`).
- **Bob grew the needed structure since the October research.** bob-cli has about 1,770 commits since 2026-10-25. Three of them matter here:
  - the task-anatomy contract (`docs/task-anatomy.md`: a closed role registry with a `wire` role, shared vectors, and a stroke-glyph mark family);
  - agent-signed notes (`🤖 apollo.research.91.grk`);
  - the Gmail watch, hold, close-card, and marks stack.

  The October report had none of these to stand on. Together they make an in-vault "this task is being worked by an agent" surface cheap and consistent.
- **SASE already routes by area.** Besides `sase` and `bob-cli`, SASE has eight enabled personal-area projects whose names match Bob area notes. A task's residence note can therefore pick its project without a mapping table for the common case.
- **The industry converged on the same split.** In each product the human stays the owner, the agent is a visible delegate, and live status sits on the work item:
  - **Linear** keeps the human as primary assignee and adds the agent as a delegate with session states. A May 2026 update added a delegation footer that shows the agent's name and live status. Triage rules can auto-delegate. *([Linear: assign and delegate][linear-assign], [AI agents][linear-agents])*
  - **GitHub Copilot** acknowledges an assigned issue at once (an 👀 reaction), opens a draft PR, and posts a "finished work" event. It does not see issue comments made after assignment. *([GitHub docs][gh-copilot])*
  - **Agent Deck** for Obsidian delegates by writing a link line under the task; deleting that line unbinds it. *([Agent Deck][agentdeck])* That is the wire pattern, from the outside.

### 1.2 What could make it a bad idea, and the mitigation

| Risk | Why it is real here | Mitigation in this design |
| --- | --- | --- |
| **Review overload.** Agents return work faster than you verify it | Bob's `plan.max_pending` (10) is reported, never enforced | The conductor pauses new admissions while Pending is at the cap. The chip says why: `◌ held · 10 returns await review` |
| **Terse tasks make poor prompts** | Many tasks are one line written for you | Send the requirement checkboxes and notes as the snapshot, and let the agent return `not-doable` or ask through a gate instead of guessing. Phase 3 adds a "make it delegable" proposal |
| **Vault write races across three machines** | Vault-sync is git; you edit on the Mac while the conductor writes on Linux | One writer host. Every write goes through `bob` under its lock with a task-block digest guard. Inserting a wire is a same-point insertion, which vault-sync already merges |
| **Leaking task text into public bead stores** | `sase-org/sase--beads` and `bobs-org/bob-cli--beads` are **public**; the personal-area stores are **private** (checked with `gh repo view`) | Route by note. Public projects need a one-line opt-in. The chip tooltip shows `🔒`/`🌐` |
| **Accidental mass launch** | Tags are cheap to type and easy to bulk-edit | Edge-triggered on tags without a wire, a default-off flag, a daily budget, an in-flight cap, and a dry-run phase first |
| **Task text acting as instructions** | 11 open tasks contain backticked macro-like tokens such as `` `#research_swarm` `` | Task text is quoted data in the bead description and is never macro-expanded. Gmail Tasks (untrusted email bodies) are refused in v1 |

### 1.3 Where I disagree with the October consolidated report

I read it as unrelated prior research, and these points differ deliberately:

1. **It said "no bead per task." I recommend one bead per *delegation request*.**
   - Its objection was blanket mirroring of 341 tasks into a duplicate backlog. Explicit `#sase` tagging is not blanket.
   - It also proposed eventually building a separate "delegation record" in sase-core. A task bead already *is* that record: ID, status machine, assignee = agent, notes, refs, attachments, size → model, close resolution, close history, and a hosted page.
   - Building a second ledger would duplicate beads. The real gaps are three small, generic features: launch policy, evidence, and origin display.
2. **It proposed a namespaced tag family (`#sase/research`, `#sase/plan`, …).** Live probes show `bob capture` rejects `#sase/do` and edge `#sase` alike. More importantly, Bob already has a curated "kind of work" vocabulary: your configured task types are PLAN, BUILD, READ, WRITE, FIX, CHORE, MEET, CLEAN, and TEST. Derive the playbook from the **Bob task type** (Phase 3) instead of inventing a second tag taxonomy.
3. **It worried about legacy `#sase` meaning.** Today **zero open tasks** carry `#sase`. All 100 tagged tasks are archived under `done/` (43 done, 57 cancelled). A cutover-date guard covers restores (§7).
4. **It agreed write-back belongs to the conductor tick rather than a per-turn finalizer.** I agree, for the same reason: publication must survive Bob being offline without rerunning the agent.

---

## 2. What exists today (verified)

### 2.1 SASE

| Building block | Verified behavior | Role in this design |
| --- | --- | --- |
| **External issue mirror** (`src/sase/external_mirror/issues.py`) | Lists issues through the VCS provider's `list_issues`. It diffs on `external_ref` (normalized `bug:<project>#<n>`) and creates beads that are `small` and `open`, **never `ready`**. It caps each pass at 25 creations and 50 notes. It is one-way (close and reopen only) | **Not reused as a pass.** Reuse the `external_ref` key and its unique index, attributed notes, backoff, and doctor patterns |
| **Task types** (`sase_task_types` hook; `github` in sase-github) | Declarative spec: `fields`, `body_template`, `glyph`, `accent_color`, `agent_creatable`, `triage.min_plus_ones`. The type is immutable after create | A `bob` type (`agent_creatable: false`). Extend the spec with `launch:` and `close:` blocks |
| **Task triage** (`bead_task_triage` job, every 5 minutes) | Raises one TaskTriage gate per ready task bead above its +1 bar. **Launch** submits `sase bead work <id> --yes-to-all` as a detached proc. It defers while a launch is in flight or a live agent owns the bead | The natural home for `launch: auto`: the same reconcile loop, a different action |
| **Task worker launch** (`render_task_prompt`) | `%id(!<bead>, bead=<bead>)`, so **the agent's name is the bead ID**. Size selects the model alias; `large` and above adds `#plan`. Launch feedback text is supported | "Which agent picked it up" is answered by the bead ID itself. Feedback carries your notes on a rerun |
| **Bead notes and attachments** | Attributed, append-only notes. `@path` attaches content-addressed snapshots with private-by-default visibility. `sase bead attachment path` resolves the bytes | Evidence storage already exists. The publisher imports images into the vault |
| **Bead JSON** (`sase bead read/show --format json`) | `status`, `assignee`, `notes[]` (with attachments), `refs`, `resolution`, `close_reason`, `task_type_fields`, `external_ref`, `page_url` | Everything the publisher needs in one call |
| **Scheduler jobs** | Structured results, `proposed_launches` with `dedupe_key`, `for_each`, per-job timeouts, routines restarted by the service | The conductor runs as a sase-bob routine on one machine |
| **Goals** | Only G1 has shipped (ledger and CLI, epic closed 2026-09-28). The docs still list binding and claims as "coming next" | Not usable yet. Design the run note so a goal can attach later |

### 2.2 Bob

| Need | Exists today | Gap |
| --- | --- | --- |
| Find tagged tasks | `bob query -f json --tasks …` returns block ID, status, path, line, `dependsOn`, `originalMarkdown` | Needs a single `bob agents scan` that returns anatomy-classified children and a digest |
| Typing the trigger | Obsidian accepts `#sase` anywhere. **`bob capture` (and therefore Mac Capture) rejects edge `#sase`**; mid-line works | Reserve `#sase` like a clock tag, and add a `%a` directive |
| A child that "is" the external object | The Gmail wire, already a closed-registry role | Add an **agent wire** registry entry, vectors, and glyph *before any writer emits one* (decision `task-block-anatomy`) |
| Inert per-object note with facts | Mail notes (`type: [[mail]]`, `turn`, `who`, `turn_since`, `gmail_url`) | Add a run-note species (`type: [[agent_run]]`) |
| Display-only marks from frontmatter | `bob-ledger-tools` mail reply badge, archive chip, no-reply pill, open-hint chip | Add the agent chip and wire glyph |
| A truthful close | Mail Close Card (a Rust predicate plus JS twins sharing vectors) | Add an agent close card |
| Return to Pending | **No automation verb.** `[/]` comes only from a Pomodoro `=x` close | Add `bob agents return` (never touches the Pomodoro ledger) |
| Agent attribution | `agent.name_env` signing: `🤖 HOST.NAME`; "bob itself has no SASE coupling" | Reuse it unchanged |
| Images into the vault | `bob attachments` copies into `img/` and records origins | Reuse it for evidence screenshots |
| Single-writer pattern | `gmail.writer` pin; `bob tick` steps; per-step locks; recovery evidence | Copy the pattern: `agents.writer`, with the conductor on that host |

---

## 3. Adjustments to your requirements (called out)

| # | You proposed | I recommend instead | Why |
| --- | --- | --- | --- |
| **A1** | A `#sase` tag triggers delegation | Keep `#sase`, but make it a **reserved Bob token**: allowed at capture item edges like `#off`, written by a new `%a` directive, toggled by an Obsidian hotkey. The tag means "I want an agent on this now" and is **removed by the return write** | Today `bob capture` refuses it. Consuming it on return makes "re-add `#sase`" the rerun gesture, with no edge detection or hidden state |
| **A2** | Create a task bead per tagged task | **One bead per delegation request (generation).** A rerun creates a new bead linked `derives-from` the previous one | Each bead then has exactly one request snapshot, one agent, one evidence set, and one close. That is simpler than reopening a closed bead and reusing its agent name |
| **A3** | Use the existing bug-mirroring infrastructure | Use its **bead primitives**, not its pass. The pass is VCS-provider-bound, one project per tracker, never `ready`, never launches, and one-way | Bob spans projects, needs `ready` plus launch, and needs write-back |
| **A4** | Evidence on the bead triggers "a link / rendering" on the Obsidian task | Evidence renders into a **Bob-owned run note** linked by **one wire line** under the task. The task line wears a **live chip**. Requirement-level claims render as a checklist in the run note | Keeps the task block clean and honors the closed anatomy registry and Gmail precedent. Works with the plugin off (plain link plus readable note) |
| **A5** | "Auto-launch" when the bead is created or updated | **Launch policy** (`triage` or `auto`) on the task type or bead, enforced by the existing triage tick with guards. **Agents may never set `auto`** | One admission surface, crash-safe through reconciliation, budgeted, and it falls back to the TaskTriage gate |
| **A6** | Agents store evidence | **Required** for `bob`-typed beads. `sase bead close` refuses without at least one evidence entry, and the publisher also gathers automatic evidence (commits with `SASE_BEAD=`, Patches, receipts, artifacts created with `--bead`) | "Done" without evidence is the failure mode you named |
| **A7** | (unstated) what happens on return | **`[/]` Pending**, plus a `↩` chip. Only you close `[x]` or cancel `[-]`. Agents never write the vault; only the conductor does, through `bob` | Your sticky-lanes decision. This is SASE's host-owned completion applied to Bob |
| **A8** | (unstated) scope | v1 refuses, with a visible reason: unmapped notes; Gmail, Event, and MEET tasks; `^prj` tasks; recurring tasks; tasks blocked by open dependencies; and public-store projects without opt-in | Truthful chips beat silent skips |
| **A9** | "One or more new repos (`bobs-org/bob-sase`?)" | **One new repo, `sase-org/sase-bob`.** Everything else lands in sase(-core), bob-cli, and bob-plugins | See §6 |

---

## 4. The design

### 4.1 Objects and who owns them

| Object | Example | Owner and writer | Answers |
| --- | --- | --- | --- |
| **Bob task** (commitment) | `- [ ] #task Make Alt+F work in every terminal ^alt-f` | You | What did I commit to? |
| **Request** | `#sase` on that line | You; removed by the return write | Do I want an agent on it now? |
| **Task bead** (delegation) | `sase-2ab`, type `bob` | sase (the conductor creates it; the agent adds evidence and closes it) | What work was authorized, against which snapshot, at what size? |
| **Agent** | `sase-2ab` (name = bead ID) | sase runner | Who is doing it? |
| **Agent wire** | `- [[agents/2026/sase-2ab\|🤖 sase-2ab]]` | bob (`bob agents wire`) | Which run belongs to this task? |
| **Run note** | `agents/2026/sase-2ab.md` | bob (`bob agents update`), inert and append-only | What is the state, and what is the evidence? |
| **Evidence** | screenshot, test receipt, commit, report | The agent (`sase bead evidence add`) plus automatic collection | How do I check it? |

### 4.2 Lifecycle

```mermaid
---
title: "Who may move a delegated Bob task?"
accTitle: "Delegated Bob task lifecycle"
accDescr: "Bryan's #sase tag requests a run; the conductor queues it and sase launches it; the agent works and either asks a question or returns evidence; the host returns the task to Pending; only Bryan settles it or asks for another run."
config:
  state:
    nodeSpacing: 24
    rankSpacing: 28
---
stateDiagram-v2
  direction TB
  state "Requested (#sase)" as REQ
  state "Queued (wire written)" as QUEUED
  state "Running (sase-2ab)" as RUN
  state "Needs you (gate)" as ASK
  state "Failed (triage gate)" as FAIL
  state "Returned ([/] + evidence)" as RET
  state "Settled by Bryan" as DONE

  REQ --> QUEUED: next tick
  QUEUED --> RUN: auto-launch
  RUN --> ASK: asks
  ASK --> RUN: answered
  RUN --> FAIL: fails twice
  FAIL --> RUN: relaunch
  RUN --> RET: evidence + close
  RET --> DONE: verifies
  RET --> REQ: re-add #sase

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class REQ,QUEUED,RUN,ASK focus
  class RET,DONE outcome
  class FAIL risk
```

*Figure 1. The agent's only outbound moves are "ask" (a sase question gate) and "close the bead with evidence". Every move into Settled, and every new run, is your gesture. Closing the Bob task while a run is live is also your gesture: the close card warns first, and the conductor then stops the agent and closes its bead `canceled`. Rendered with Mermaid CLI 12.0.0 using the PDF-mirroring config: 581×826 px, 100% fit.*

### 4.3 Who writes what

```mermaid
---
title: "Who writes what during one run?"
accTitle: "Write ownership in one delegated run"
accDescr: "Bryan tags and settles in Obsidian. The sase-bob conductor reads the vault through bob, creates the bead, and asks bob to write the wire, run note, and return. sase launches the agent, which writes only to its bead."
config:
  sequence:
    actorMargin: 12
    width: 90
    messageMargin: 18
    boxMargin: 4
---
sequenceDiagram
  autonumber
  participant H as Bryan
  participant B as bob
  participant C as conductor
  participant S as sase
  H->>B: add #35;sase
  C->>B: scan requests
  C->>S: create bead (ready)
  C->>B: write wire + note
  Note over S: sase-2ab runs,<br/>adds evidence,<br/>closes bead
  C->>S: read bead
  C->>B: publish, set [/]
  H->>B: verify, close [x]
  C->>B: settle run note
```

*Figure 2. The agent never touches the vault, and bob never calls sase. The conductor (the sase-bob routine on one pinned host) is the only process that reads one side and writes the other, and every vault write is a single guarded `bob` transaction. Rendered with Mermaid CLI 12.0.0 using the PDF-mirroring config: 748×596 px, 87.3% fit.*

### 4.4 The gesture: requesting an agent

- **In Obsidian:** type `#sase` anywhere on the task line, or press a **Delegate to SASE** hotkey (bob-plugins) that toggles the exact tag.
- **In capture (CLI or Mac):** `Make Alt+F work in every terminal %a @sase`, or a trailing `#sase` once it is reserved like `#off`. This follows decisions `capture-reserves-clock-tags` and `capture-percent-o-writes-off`: `%a` writes canonical `#sase`, byte-identical to typing it.
- **Rendering of the tag itself:** following `docs/task-tag-marks.md`, the plugin draws an exact `#sase` as a small monochrome agent glyph instead of an accent tag pill. The cursor reveals the raw text.

**Routing to a project.**

1. Walk the residence note's `parent` chain. Use the first note whose stem matches an enabled sase project name or alias, or that carries `sase_project:` frontmatter. Typical results: `sase*.md` → `sase`, `bob*.md` → `bob-cli`, `<area>.md` → `<area>`.
2. A `sase-bob` config map can override this.
3. If nothing matches, refuse with a chip: `⚠ no SASE project for gtd_daily.md`.

**Snapshot sent to the agent** (as quoted data inside the bead description):

- the task line, minus tags and fields;
- the requirement checkboxes, numbered;
- note bullets and drawers;
- **excluded:** logs, managed link lines, wires, and anything Bob's anatomy classifier calls a log or link.

The bead's `body_template` adds the evidence contract and the ceiling ("implement directly; if this is larger than *small*, return `not-doable` with a one-paragraph plan instead").

### 4.5 Pickup: "which agent took this?"

Within one conductor tick (60 s) after vault-sync delivers the edit to the conductor host:

1. The conductor creates the bead:
   - `sase bead create -T "task(bob)" -x "bob:<note>#^<block>/g<N>" -z small -f bob_task=<note>#^<block> -f generation=<N> -f request_digest=<sha> …`;
   - title = task text; status `ready`.
2. **In one bob transaction** (guarded by `--if-digest`), the conductor:
   - mints the block ID if it is missing;
   - creates `agents/2026/sase-2ab.md`;
   - inserts the wire as a direct child in the "authored" zone, newest generation first.
3. sase's auto-launch admits `sase-2ab` on the next triage pass. An optional fast path lets the conductor call the same launch right away, with the tick as backstop.

What you see. The glyphs below are described in words; the real ones are monochrome stroke marks from Bob's anatomy family.

```text
stored (plugin-off, GitHub, any editor):
- [ ] #task Make Alt+F work in every terminal #sase ^alt-f
	- [[agents/2026/sase-2ab|🤖 sase-2ab]]
	- [ ] Works in kitty
	- [ ] Works inside tmux

rendered (Live Preview):
[ ] ⌗ Make Alt+F work in every terminal (agent glyph)        ● sase-2ab · 4m
    (wire glyph) sase-2ab
    ◇ Works in kitty
    ◇ Works inside tmux
```

**Chip states.** The chip sits at the end of the task line, like the Gmail reply badge, and is driven only by run-note frontmatter:

| State | Chip | Ink |
| --- | --- | --- |
| queued | `◌ sase-2ab · queued` | muted |
| held | `◌ sase-2ab · held · budget 12/12` or `· 10 returns await review` | muted |
| running | `● sase-2ab · 4m` | accent |
| needs you | `? sase-2ab · asks you · 5m` | attention |
| returned | `↩ sase-2ab · 2h · 3 evidence` | "your turn" |
| returned, thin | `↩ sase-2ab · no evidence` | warning |
| failed | `✕ sase-2ab · failed` (a TaskTriage gate exists) | error |
| refused | `⚠ blocked by 2 tasks` / `⚠ no SASE project` / `⚠ public beads, not allowed` | warning |
| settled | `✓ sase-2ab` | closed-owner fade (×0.58), as anatomy marks already do |

- **Tooltip:** `sase-2ab · claude-opus-5-5 (@small) · athena · +sase 🌐 · started 14:02 · ⌘↵ open run note`.
- **Where the chip shows:** in Tasks query results and the dash as well, so a delegated task is never mistaken for one you still need to start.
- **Plugin off:** the stored bytes already say `#sase` and show a `🤖 sase-2ab` link.

### 4.6 Evidence: the contract and the rendering

**In sase (generic, sase-core):**

```bash
sase bead evidence add sase-2ab --kind screenshot -s "Alt+F inside tmux" --req 2 @./tmux-alt-f.png
sase bead evidence add sase-2ab --kind test -s "just check passes" -R receipt:<id>
sase bead close sase-2ab --outcome done -n "Alt+F decodes ESC-f, Meta-f, and CSI-u" --check "Press Alt+F in kitty and in tmux"
```

- **Evidence entries** are typed notes. They reuse note storage, attachments, and visibility, so nothing new is stored in a new place.
- **Kinds:** `screenshot`, `demo`, `test` (a `sase tool` receipt), `commit`, `pr`, `report`, `note`.
- **`--req N`** ties evidence to the snapshot's numbered requirement.
- **`close.require_evidence: true`** on the `bob` type makes `sase bead close` refuse with zero entries. The error teaches the `evidence add` command.
- **`close.outcomes`** declares `done | partial | already-done | not-doable`. "Already done" and "not doable" are legitimate returns ("negative work"), not failures.
- **`--check`** stores a one-line "how to verify". It is the single most useful line for your review.
- **Automatic evidence**, which the conductor folds in so the agent records only what needs judgment:
  - commits carrying `SASE_BEAD=<id>`;
  - the bead's Patch or PR;
  - artifacts created with `--bead`.
- The worker prompt does not change shape. The `bob` type's `body_template` puts the contract in the bead description, which `#work_task_bead` already tells the agent to read.

**In the vault (run note, Bob-owned, inert):** frontmatter facts drive the chip; the body is rendered by bob-plugins as a card.

```yaml
---
type: "[[agent_run]]"
parent: "[[bob]]"            # residence note; every new vault note needs a parent
system: sase
run: sase-2ab
project: sase
visibility: public
task: "[[bob#^alt-f]]"
generation: 1
status: returned             # queued | held | running | asking | returned | failed | settled
turn: yours                  # yours | theirs, as in mail notes
agent: sase-2ab
model: claude-opus-5-5
host: athena
outcome: done
evidence: 3
requirements_claimed: 2/2
url: https://github.com/sase-org/sase--beads/blob/main/pages/sase-2ab/README.md
request_digest: sha256:…
---
```

*Illustrative card (Reading view and Live Preview). The commit shown is a real recent sase commit, used only as an example.*

```text
╭─ (agent glyph) sase-2ab · returned 2h ago ─────────────────────────╮
│ Make Alt+F work in every terminal                     bob.md ^alt-f │
│ +sase 🌐 · claude-opus-5-5 @small · athena · 14:02 → 14:31 (29m)    │
│                                                                     │
│ OUTCOME   done — Alt+F decodes ESC-f, Meta-f and CSI-u              │
│ CHECK     Press Alt+F in kitty and inside tmux                      │
│                                                                     │
│ REQUIREMENTS                                                        │
│   ◇ Works in kitty          claimed · test receipt                  │
│   ◇ Works inside tmux       claimed · screenshot                    │
│                                                                     │
│ EVIDENCE                                                            │
│   ▣ screenshot   tmux-alt-f.png                [thumbnail]          │
│   ✓ test         just check · receipt (pass)                        │
│   ⑂ commit       534c897 fix(prompt): make Alt+F work …            │
│   ↗ bead page    sase-2ab                                           │
╰─────────────────────────────────────────────────────────────────────╯
```

- **Requirement claims are claims.** Automation never ticks a Bob requirement (decision `task-reqs-are-met-with-their-task`); you do, by closing the task.
- **Images** are imported with `bob attachments` into `img/`, recording their origin, so the card's thumbnails work offline.
- **Private bytes:** the publisher never widens a private attachment, and the private vault is where they land.

### 4.7 Return, review, settle, rerun, stop

- **Return.**
  - When the bead closes, the conductor appends the evidence section (append-only per generation), sets `status: returned` and `turn: yours`, and calls `bob agents return sase-2ab --if-digest D`.
  - That call sets `[/]`, removes `#sase` in the same write, and never touches the Pomodoro ledger.
  - **If you edited the task line meanwhile,** the digest guard skips the lane change. The chip still says `↩ returned`, and nothing is lost.
- **Review.** PENDING is walked daily. The `↩` chip and the card are what you review. **⌘↵** opens the run note, matching the `⌘↵ Gmail` chip convention.
- **Settle.**
  - Closing `[x]` settles the run as `accepted`; `[-]` settles it as `dismissed`. The next tick writes `status: settled`.
  - An **agent close card**, modeled on the Mail Close Card with "Muscle memory keeps the task" and the same `y`-only confirm, warns in two cases:
    - when a run is still live: "sase-2ab is running (12m). Closing stops it and keeps partial work.";
    - when a return has unclaimed requirements.
- **Rerun.**
  - Write feedback as ordinary notes under the task, then type `#sase` again.
  - The conductor creates generation N+1. Its launch feedback contains your notes added since generation N, plus generation N's outcome and check line.
  - The new wire goes above the old one, which fades as settled.
- **Needs you.** When the agent raises a sase question gate, the chip turns `? asks you` and the tooltip quotes the question. You answer in sase's usual surfaces (TUI, Telegram, mobile). Answering from Obsidian is a later nicety, not v1.
- **Stop.** The close card is the supported way to stop. Removing `#sase` from a *queued* run withdraws it. For a *running* agent, tag removal is shown truthfully (`running · untagged`) but never kills it, because an accidental delete must not destroy work.

### 4.8 Generic auto-launch in sase (the part you asked to make generic)

Spec (task type) and config:

```yaml
# task-type spec (sase-bob's `bob` type)
launch:
  policy: auto                 # triage (default) | auto
  fallback_after_failures: 2   # then raise the ordinary TaskTriage gate
close:
  require_evidence: true
  outcomes: [done, partial, already-done, not-doable]

# sase config (user or machine overlay)
bead:
  auto_launch:
    enabled: false             # feature flag, default off
    machine: athena            # the only host that auto-launches
    max_in_flight: 3
    max_per_day: 12
    respect_usage_windows: true
```

**Behavior.**

1. `bead_task_triage` already scans ready task beads every 5 minutes. Put the auto-launch rule in sase-core so the TUI, CLI, and any web view show the same "why it is still queued". The rule: for a ready bead whose effective policy is `auto`, and only on `machine`, submit the exact Launch action (`sase bead work <id> --yes-to-all`) when every guard passes.
2. Otherwise record a typed hold reason on the bead (`budget`, `in_flight`, `usage_window`, `flag_off`). The bob chip shows it.
3. Reuse the existing launch rollback: a failed launch restores `ready` and increments a failure count. At `fallback_after_failures`, raise a TaskTriage gate whose preview says "auto-launch failed twice: <last error>".
4. **Per-bead override:**
   - `sase bead create … --launch auto` and `sase bead update --launch auto|triage` set the policy on one bead.
   - **Refused inside agent runs** (exit 2, like goal human verbs), so agents cannot self-authorize agent launches.
   - Allowed for humans and trusted scheduler jobs, which is how other automation (Telegram, other plugins) gets the same power.
5. The per-type `triage.min_plus_ones` bar is ignored for `auto`, since the human gesture is the corroboration.

**Why this shape.** The alternatives are worse:

- **The conductor calls `sase bead work` itself:** imperative, so a crash between create and launch leaves an orphan, and every integration would need its own budget logic.
- **The conductor emits scheduler `proposed_launches`:** this ties launch identity to a job's dedupe key rather than to the bead.
- **A file hook on the vault:** no admission control at all.

A policy on the bead is declarative desired state that one tick converges, under one admission surface.

---

## 5. What should and should not be built

### 5.1 Build (in phase order)

| Feature | Why it earns its place |
| --- | --- |
| **`#sase` reservation + `%a` + Delegate hotkey** | The gesture must work on every surface you capture from |
| **Agent wire + run note + chip** (anatomy registry entry first) | Answers "which agent?" at a glance, on every surface, in Bob's existing visual grammar |
| **Generic `launch: auto` policy with guards and triage fallback** | Your "generically" requirement; useful to every future integration |
| **Generic `sase bead evidence` + `close.require_evidence` + outcomes** | Your evidence requirement. It also improves ordinary bug and CI task closes |
| **Return to `[/]` without Pomodoro side effects** (`bob agents return`) | The review lands where you already review |
| **Requirement-level claims** | Turns Bob requirements into acceptance criteria for free |
| **Agent close card** | Prevents closing over a running agent or an unread return |
| **Rerun with feedback** (re-add `#sase`) | The natural correction loop; same gesture, new generation |
| **Pending-cap backpressure** | Guards the binding constraint, your review time |
| **`sase bob status / scan --dry-run / doctor`** | You can see the bridge's view and health in one place, and Phase 0 needs it |
| **Origin display in sase** (Beads pane and Agents tab: `⌗ bob.md ^alt-f`; the `bob` type glyph `⌗` in Bob teal) | Symmetry: Bob shows 🤖 for sase, and sase shows ⌗ for Bob |

### 5.2 Later, and worth it

- **Playbook from Bob task type:**

  | Bob task type | Playbook |
  | --- | --- |
  | PLAN | stop at the plan gate |
  | READ | research report |
  | WRITE | draft |
  | BUILD, FIX, CLEAN, TEST, CHORE | implement |
  | MEET | refused, or a prep pack |

- **A Delegate picker** for size or model. It records request options in a Bob-owned `.bob/agents/requests-<host>.jsonl` journal, the same pattern as the relation and theme journals, so the task line stays clean.
- **Deferred delegation:** `#sase` on a date-scheduled task runs the night before the date.
- **"Make it delegable" proposals** through a gate for tasks that come back `not-doable`.
- **Goal binding** once Goals G2 ships: the Bob task becomes the goal's origin, and the bead is work under it.
- **Telegram completion messages** that carry the Bob task title and the check line.

### 5.3 Do not build

- Agents writing to the vault, including a Bob MCP server with write tools. Read-only `bob query` context is fine.
- Mirroring all tasks, or any inventory sync of the Bob backlog into beads.
- Two-way status sync between the checkbox and bead status beyond *return → `[/]`* and *task closed → settle or stop*. `bob task reconcile` owns Bob lanes.
- Agents closing `[x]`, ticking requirements, stamping `[fresh::]`, linking into Today, or editing Depends-On. These are all Bob decisions, and all stay human.
- Macro expansion from task text, or "tag = prompt" (a `#research` in task text is never a command).
- Automatic chaining of dependents when a prerequisite returns, because `[/]` is unverified (decision `unblocked-tasks-are-offered`).
- A vault file-watcher that calls `sase run`.

---

## 6. Where the code lives (repos)

| Repo | New? | Owns |
| --- | --- | --- |
| **sase-core** (Rust) + **sase** (Python, TUI) | existing | Launch policy (`triage`/`auto`), guards, hold reasons, and fallback; the evidence primitive, close guard, and outcomes; namespaced `external_ref` normalization beyond `bug:`; origin display. All of these pass the rust-core-boundary litmus test, because any frontend must agree on them |
| **`sase-org/sase-bob`** | **NEW** | The `bob` task type (`sase_task_types`); the conductor routine (intake + publish jobs) and defaults (`sase_config`); `sase bob status/scan/doctor/rerun/stop` (`sase_commands`); project routing and public-store opt-in config; contract tests against a fake `bob` executable |
| **bob-cli** | existing | `#sase` edge reservation and `%a`; generic `bob agents scan / wire / update / return / settle` (digest-guarded, `-d` previews, `-f json`); the agent-wire anatomy registry entry, vectors, and glyph; the run-note species; the close-guard predicate and vectors; the `agents.writer` pin |
| **bob-plugins** | existing | `bob-ledger-tools`: tag glyph, chip, wire glyph, run-note card. `task-status-cycler` and `bob-navigation-hotkeys`: close card, ⌘↵ open, Delegate hotkey. Vectors copied byte for byte from bob-cli |

**Why one new repo, and why in sase-org.**

- **It is a sase plugin.** The conductor uses sase's plugin API (task-type hook, scheduler job, config layer, command mount, doctor). It is a Python distribution that projects list under `plugins.required`, named like `sase-github`, `sase-telegram`, and `sase-listen`.
- **The Bob side needs no new repo.** Its pieces belong in the two existing Bob repos: the bob-plugins monorepo already hosts the Gmail marks this mirrors.
- **The dependency points one way.** sase-bob depends on sase and on bob's CLI contract; bob depends on nothing.

**Why generic `bob agents`, not `bob sase`.** Bob's agent signing was deliberately built with no sase coupling. Keeping the verbs, note species, and marks system-neutral (`system: sase` is data) costs nothing and keeps bob's contract testable.

**Cost to note.** Every project that receives `bob` beads (sase, bob-cli, and the personal-area projects you enable) must list `sase-bob` under `plugins.required` and regenerate `sase/task_types.json`. That is about ten one-line config changes, checked by `sase validate`.

**Why not inside bob-cli as `bob sase sync`, like `bob gmail sync`?** It would work, but launches and admission belong to sase. The bead store would become the message bus between the vault-writer host and the agent host, which adds git-sync latency to every launch. Keeping the conductor on a sase host puts bead creation and launch on the same machine. Only the display leg waits for vault-sync.

---

## 7. Reliability and safety

| Failure | Required behavior |
| --- | --- |
| Two machines see the same tag | Only `agents.writer` / `bead.auto_launch.machine` (the same host) acts. Others are read-only, and doctor warns on drift |
| Crash after bead create, before the wire | The next tick finds a live bead with `external_ref bob:<note>#^<block>/gN` and no wire, then repairs the wire. It never creates a second bead; the store's unique index forbids it anyway |
| Crash after the wire, before launch | The bead is `ready` with `launch: auto`, so the next triage pass launches it |
| The task moves (Ctrl+Shift+M) or is merged | The wire moves with the block, and the conductor follows the wire, as the Gmail watch follows moves |
| You edit the task during the run | The result is judged against its snapshot. Publication still happens, but the lane is left alone if the digest changed |
| Vault offline or a bob write fails | The bead and evidence are durable in sase. The run note shows `publication pending`, the conductor retries only delivery, and **never reruns the agent** |
| Agent dies | sase marks it. The chip turns `✕`, and the fallback gate appears after N failures |
| Review overload | Pending-cap hold, daily budget, and in-flight cap. The chip states the reason |
| Legacy `#sase` on an archived task restored later | Intake ignores tasks whose `#sase` predates `sase_bob.enabled_since` (compared with `created`, the done date, or the restore record), and `sase bob scan` lists them |
| Public leakage | Routing decides the store. Public stores need opt-in. Bead text = task snapshot, never Gmail bodies |
| Prompt injection | The snapshot is quoted data. Gmail Tasks are refused in v1. Clipped content (Highlights, Keep) carries a provenance marker in the snapshot |

---

## 8. Recommended phasing and what to measure

**Phase 0: dry run (no writes, no core changes).**
- Ship `sase bob scan --dry-run`. It classifies every `#sase` task (eligible or refused, the reason, the target project, store visibility, the would-be snapshot).
- Tag five real tasks and look at the output.

**Phase 1: end-to-end MVP.**
- *bob-cli:*
  - `#sase` reservation, `%a`, the agent-wire registry entry and vectors, and the run-note species;
  - `bob agents scan/wire/update/return`.
- *sase(-core):* `launch: auto` with the flag, machine pin, budget, in-flight cap, and fallback.
- *sase-bob:* the type, the conductor, status, and doctor.
- *bob-plugins:* chip and wire glyph.
- Evidence in this phase is whatever the bead carries (close note, refs, attachments, `SASE_BEAD` commits). The chip shows `no evidence` in amber when it is empty, which keeps it truthful before the guard exists.

**Phase 2: evidence and review quality.**
- `sase bead evidence`, `close.require_evidence`, outcomes, `--check`, and requirement claims;
- the run-note card with image import;
- the agent close card;
- rerun with feedback;
- `? asks you` detection;
- Pending-cap backpressure;
- origin display in the sase TUI.

**Phase 3: playbooks and reach.**
- Task-type → playbook mapping and the Delegate picker;
- deferred delegation;
- "make it delegable" proposals;
- goal binding (after G2).

**Pilot metrics** (start on day one; stop or reshape after about 30 delegations):

| Metric | Read it as |
| --- | --- |
| Accepted on first return (`[x]` without a rerun), per project | Below about 40% means narrower scope or better snapshots |
| Minutes from `#sase` to the visible `●` chip | Should be about vault-sync plus one tick. A slow pickup kills trust |
| Review minutes per return; days at the Pending cap | Throughput must not outrun review |
| Evidence present at close; share of returns whose check line you actually used | The evidence contract is working |
| Reruns per task; `not-doable` and `already-done` share | Prompt quality and negative-work value |
| Integrity failures (wrong-target write, duplicate bead, lost text) | Target zero; investigate every one |

---

## 9. Decisions only you can make

1. **Conductor host.** athena or apollo. It must run the sase service and vault-sync.
2. **Public stores.** Do you allow `#sase` from `sase*`/`bob*` notes to publish task text in public beads? (I recommend yes, opt-in per project.)
3. **Default size and model** for `#sase` (I recommend `small`) and the initial budget (I suggest 3 in flight and 12 a day).
4. **Return lane.** Is `[/]` Pending right (recommended), or do you want a dedicated "returned" walk tier later?
5. **Personal-area tasks.** Opt in per area. Their text goes to model providers, though their stores are private.

---

## 10. Recommended solution

Build a **SASE Task** on Bob's own Gmail-wire pattern, with sase task beads as the delegation record:

1. **Gesture.** `#sase` on a Bob task, reserved in capture (`%a`) and toggled by a hotkey, means "put an agent on this now".
2. **Conductor.** A new **`sase-org/sase-bob`** plugin runs one routine on one pinned host. It scans with `bob agents scan`, routes by residence note, and creates one `bob`-typed task bead per request with a quoted snapshot. Through bob, it writes an **agent wire** (`🤖 sase-2ab`) and a **run note**.
3. **Launch.** A new, generic sase **`launch: auto`** task-type policy has sase's triage tick launch the bead. It is guarded by a flag, machine pin, budget, in-flight cap, usage windows, and the Pending cap, and it falls back to the TaskTriage gate. The agent's name is the bead ID, so the chip on the Bob task names it at a glance.
4. **Evidence.** The agent records evidence with a new, generic **`sase bead evidence`** primitive, which can be tied to Bob requirements. It cannot close a `bob` bead without evidence, an outcome, and a check line.
5. **Return.** The conductor publishes the evidence into the run note, shown as a card with thumbnails, claims, links, and the check line. It returns the task to **`[/]` Pending** and removes `#sase` in the same write.
6. **Settlement.** You review in the daily PENDING walk and settle with `[x]` or `[-]` (a close card guards both), or re-add `#sase` with notes for another run.
7. **Boundaries.** bob-cli gains only generic, digest-guarded `bob agents` verbs and an anatomy registry entry; bob-plugins gains the marks; bob never calls sase. Ship it in four phases, starting with a no-write dry run, and judge it by accepted outcomes and review minutes.

---

## Provenance

**SASE (sase checkout at master `936e015faa`):**
- `docs/reference/work-units/bead-mirroring.md` and `src/sase/external_mirror/issues.py`: GitHub-bound `list_issues`; `small`/`open`, never `ready`; one-way reconciliation; caps of 25 creations and 50 notes.
- `docs/reference/work-units/bead-triage.md` and `default_config.yml` (`bead_task_triage`): the Launch path `sase bead work <id> --yes-to-all`, deferral while launching, per-type `triage.min_plus_ones`.
- `src/sase/bead/work_prompt.py`: `%id(!<bead>, bead=<bead>)` (agent name = bead ID) and size → model / `#plan`.
- `default_config.yml` `work_task_bead`: the close-with-verification prompt.
- `src/sase/task_types/_builtin.py`, sase-github `task_types.py`: the spec shape and `agent_creatable: false`.
- `docs/reference/work-units/bead-attachments.md` and `bead-pages.md`: attachment visibility, `page_url`, `SASE_BEAD=` commit footers.
- `docs/reference/integrations/plugins.md`: the 13 entry-point groups.
- `docs/reference/automation/scheduler-jobs.md`: `proposed_launches`, `dedupe_key`.
- `docs/reference/work-units/goals.md` and bead `sase-1bu`: only G1 shipped.
- Decisions `goal-ledger`, `goals-host-binds`, `host-owned-completion`.
- `sase project list` and `gh repo view`: bead store visibility. The sase and bob-cli stores are PUBLIC; the personal-area stores are PRIVATE.

**Bob (bob-cli checkout at `2f5437d2`; bob-plugins checkout):**
- `docs/task-anatomy.md` and decision `task-block-anatomy`: the closed role registry, the `wire` role, and the stroke-glyph grammar.
- `docs/gmail.md` (Watch, Where it runs), `docs/mail-link-marks.md`, `docs/mail-close-card.md`.
- `docs/capture.md`, grammar table and directives (`%o`, reserved edge tags).
- `docs/task-types.md` (PT1, typed captures) and `docs/task-tag-marks.md`.
- `docs/records.md`, "Agent-signed notes".
- `docs/tick.md` and `docs/attachments.md`.
- `bob --help` and `bob task --help`: no show, return, or annotate verbs exist yet.
- Decisions `task-lanes-are-sticky`, `capture-percent-o-writes-off`, `gmail-reply-wait-is-a-tagged-hold`, `unblocked-tasks-are-offered`, `task-reqs-are-met-with-their-task`.

**Live vault, read-only (2026-12-15):**
- `bob query -f json --tasks 'not done'`: 635 open (553/57/15/10 by lane); 376 with block IDs; 11 with backticked `#macro` tokens; 0.41 s.
- `--tasks 'tags include #sase'`: 100 tasks, all under `done/` (43 done, 57 cancelled).
- `bob types -f json`: the configured types.
- `bob capture -d` probes: edge `#sase` refused, mid-line `#sase` accepted, `#sase/do` refused.

**Prior research (unrelated swarm):** `research:202610/sase_task_system_delegation_layer/sase_task_system_delegation_layer__final.md`.

**External (checked 2026-12-15; vendor docs show patterns, not outcomes):**
- [Linear: assign and delegate issues][linear-assign]
- [Linear: AI agents][linear-agents]
- [GitHub Copilot: use cloud agent on GitHub][gh-copilot]
- [Obsidian Agent Deck][agentdeck]

**Figures:** rendered with Mermaid CLI 12.0.0 using the PDF-mirroring config. Figure 1 is 581×826 px (100% fit); Figure 2 is 748×596 px (87.3% fit). I viewed both PNGs and traced every node and edge to the design text above. Both are proposals, not existing behavior.

[linear-assign]: https://linear.app/docs/assigning-issues
[linear-agents]: https://linear.app/docs/agents-in-linear
[gh-copilot]: https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-on-github
[agentdeck]: https://community.obsidian.md/plugins/agent-deck
