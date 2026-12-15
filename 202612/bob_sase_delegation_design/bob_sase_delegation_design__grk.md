# Should Bob tasks auto-launch SASE agents?

**Date:** 2026-12-15
**Researcher:** grk
**Question:** What is the best way to integrate bob-cli Obsidian tasks with SASE so that simpler work can be delegated to an agent, with the agent visible on the Bob task and evidence flowing back — and is the proposed `#sase`-tag-plus-new-repo plan the right shape?
**Live vault task this serves:** `bob.md` `^bob-sase` (*Implement v1 bob-sase integration!*), Pending as of 2026-12-15, with a Work Log note *apollo research (+sase and +bob-cli?)*.

---

## Bottom line

Build a **delegation bridge**, not a new product, and not a whole-vault tag scanner.

- **Bob task** stays the person's GTD commitment. **Task bead** stays the agent's work unit. **SASE goal** stays a person-owned outcome the host binds. Do not collapse those three nouns.
- The trigger is an explicit capture directive **`%sase`** (and `bob sase take` on an existing task), never a `#sase` tag scan and never a new Bob task type `SASE`.
- Reuse SASE's **identity and close-guard patterns** (`external_ref`, `blocked_reason`, typed task beads). Do not push Bob tasks through GitHub's `vcs_list_issues` mirror. Bob is not an issue tracker.
- Make agent pickup obvious by showing the **bead id on the Bob task**. `sase bead work` already assigns `assignee` and `launch_name` to that id, so the name you print is the name in the Agents tab.
- Agents store evidence **on the bead** (`sase artifact create --bead`, notes, refs). A **Bob-owned reconciler** renders a `- **SASE**` drawer and appends Work Log rows. Agents never write `~/bob`.
- Generic auto-launch belongs in **sase-core / the TaskTriage scan**, as a task-type policy `triage.auto_work`, size-capped and feature-flagged. Creating a `ready` bead is still not a launch.
- **Do not create `bobs-org/bob-sase` as the first move.** Ship `sase-org/sase-bob` (plugin, analog of sase-github), bob-cli commands that exec that plugin, bob-plugins rendering, and a small generic auto-work change in sase/sase-core.

This is a good idea in that narrower shape. The original plan — scan `#sase`, mint beads, auto-launch, stand up a new product repo — would fight both tools' existing contracts and flood runners.

---

## Verdict on the idea

The underlying want is real. Bryan already lives in both tools: `sase.md` is a 68 KB project note full of SASE work, `dash.md` is the daily walk, and `^bob-sase` is itself a Pending Bob task about this integration. The missing gesture is *this GTD row is now an agent's job, and I can see what happened without leaving Obsidian*.

The proposed mechanism is the wrong default.

GitHub issue mirroring is the closest shipped analog, and it was deliberately built **not** to auto-launch. `docs/reference/work-units/bead-mirroring.md` and `src/sase/external_mirror/issues.py` create explicitly `small`, **`open` never `ready`** task beads so a first-pass backlog cannot flood `TaskTriage`. Filters gate creation only. Flag beads are excluded. That is load-bearing, not leftover caution.

A `#sase` scan would be worse than GitHub's full issue listing. On 2026-12-15 the live vault had **636** open `#task` rows (Bob Tasks engine), **0** living open `#sase` tasks, **0** `[type:: SASE]` fields, and **1697** `#sase` hits across the vault — almost all historical project-tag residue in `done/` and old notes. `#sase` already meant "this belongs to the SASE project," not "launch an agent." Reusing it as a launch signal would either do nothing useful (zero open hits) or, if backfilled, create beads for archaeology.

Auto-launch from `ready` is also not how SASE works today. `docs/reference/work-units/bead-triage.md`: `open → ready` raises `TaskTriage`; **Launch** submits a proc that runs `sase bead work <task-id> --yes-to-all`. `%auto` auto-resolves plan/epic gates; it does not answer TaskTriage. Job `proposed_launches` launch freeform prompt+workspace agents; they do not preclaim a task bead or run `work_task_bead`.

So: **yes to a bridge, no to the trigger, no to silent auto-launch as v1, no to a new product repo as the container.**

---

## Requirement adjustments

These change the prompt on purpose. Each is a design choice, not a restatement.

1. **Replace `#sase` with `%sase`.** `#` already picks a Bob task type (`#FIX`, `#BUILD`, `#READ`). `%` already picks a capture *directive* (`%f` fresh, `%s` schedule, `%p` priority, `%o` off-clock). Delegation is an action, not a kind of work. A FIX task can be delegated; a delegated task can still be FIX. `#sase` is also a dead project tag (1697 hits, 0 living open tasks). *Adjustment:* the launch signal is `%sase` on capture and `bob sase take` on an existing row.

2. **Do not add a Bob task type `SASE`.** Types are ALL-CAPS kinds of work with a ledger-derived catalog (`docs/task-types.md`). "Who runs it" is not a type. `[type:: SASE]` does not exist in the vault today; do not mint it.

3. **Do not auto-set `[/]` (Pending) when an agent picks up work.** Next and Pending are sticky human lanes; only Blocked is derived (`decisions:task-lanes-are-sticky` in bob-cli). Hooks undo authored checkboxes that are not those lanes. Agent activity is a drawer and a Work Log, not a lane change. `#now` was already retired for trying to encode "this matters" as automation (`decisions:now-tag-is-user-owned`).

4. **Do not auto-complete the Bob task when the bead closes.** The Bob task is the person's commitment, including "read the evidence and decide." Bead close flips the SASE drawer to `done` and fills evidence; Bryan completes with `!` / Alt+X. A dash query **SASE waiting for me** is the affordance.

5. **Do not start with `bobs-org/bob-sase`.** That is a fourth release train on top of sase, sase-core, bob-cli, and bob-plugins. sase-github and sase-research-artifacts already show the plugin shape. sase-listen is the exception that proves the rule: a standalone binary that *never imports sase*, plus a mounted `sase listen` (`decisions:plugin-commands`). This feature must talk to both ecosystems. Put SASE-facing code in `sase-org/sase-bob`, vault writes in bob-cli, glyphs in bob-plugins, generic auto-work in sase-core.

6. **Do not reuse `external_issue_mirror` as the Bob scanner.** Reuse `external_ref` idempotency, human-facing `refs`, and `blocked_reason` close/reopen guards. Do not list Bob tasks as VCS issues. Polarity is inverted: GitHub is a 15-minute *pull* of a tracker; Bob delegation is a *push* from an explicit gesture, plus a pull of *bead state back into the vault*.

7. **Do not treat creating `ready` as a launch.** The generic auto-launch mechanism is a task-type policy honored by the existing TaskTriage scan (and, for `%sase.xs`, an inline `sase bead work` after create). GitHub, bug, flake, and ci stay `auto_work: never`.

8. **Do not let SASE agents write the vault.** Bob already signs agent notes `*STAMP · 🤖 HOST.NAME*` through `bob records` / capture (`docs/records.md`, `agent.name_env`) and "bob itself has no SASE coupling." Keep that. The reconciler is a bob command. This is the vault analog of `decisions:machine-link-writes-off-primary`.

9. **Cap this bridge at small work.** `%sase` defaults to `small`. `%sase.xs` is the auto-work candidate. `%sase.m` always goes through TaskTriage. `large` / `xlarge` refuse this gesture: use SASE's plan/epic factory. The prompt asked for *simpler* tasks; honor that in the grammar.

10. **Start with a named drawer, not a new anatomy role.** A new managed row needs a closed-registry entry, shared vectors, and a monochrome glyph (`decisions:task-block-anatomy`). `- **SASE**` is already a legal drawer (tray mark, verbatim bold title). Work Log already exists for stamped history. Reopen anatomy only if daily use shows the tray is too quiet to make pickup "immediately clear."

---

## What exists today (the seams this should reuse)

### SASE work units

Task beads: `open` (draft) → `ready` (TaskTriage) → `in_progress` → `closed`. `/sase_new_task` creates drafts. Launch from the gate or `sase bead work`. `src/sase/bead/cli_work_task.py` preclaims with `status=in_progress` and **`assignee=task_id`**, and builds a work slot whose `launch_name` is the same id. The agent in the Agents tab *is* the bead id. That is the visibility trick; do not invent a second name.

The worker prompt is `bd/work_task` / `work_task_bead` in `src/sase/default_config.yml`: read the bead, do the work, close with a verification note, file follow-ups through `/sase_new_task`. Instruct those workers to `sase artifact create --bead` for anything that should appear on the Bob task.

GitHub mirroring (`sase-github` `sase_task_types` entry, glyph ⑂, `agent_creatable: false`) stamps origin; the mirror refuses to create untyped beads if the plugin is missing. Mirrored beads are `small` + `open`. Close/reopen follows upstream unless `blocked_reason` (in progress, claimed, unclosed descendants, reference-only).

Artifacts already attach to beads: `sase artifact create -p PATH -l LABEL -b ID`. Research reports already use `research:` refs via sase-research-artifacts.

AXE jobs may emit `proposed_launches` (`prompt` + `workspace`, optional `agent_name` / `dedupe_key` / `wait_on`). That path is for job-proposed agents, not for `sase bead work`. Auto-work must call `sase bead work --yes-to-all` (the same proc TaskTriage Launch already submits), not a freeform prompt.

Goals are a separate Rust domain (`decisions:goal-ledger`, `decisions:goals-host-binds`). The host binds every turn to one goal. Agents do not settle goals. Mapping a Bob task onto a goal would couple GTD rows to outcome records; the host already binds the worker's turn.

Generic plugin commands mount `sase <name>` through `sase_commands` (`decisions:plugin-commands`). Shared deterministic behavior belongs in sase-core (`decisions:rust-core-required`): identity, auto-work policy, close guards. Python plugins list, chop, and render.

`decisions:corpus-before-mechanism`: do not build a retrieval engine for "which vault tasks want agents." The corpus is the `%sase` gesture plus the SASE drawer.

`decisions:sase_flags.md`: auto-work that reaches users starts as a **beta flag** (`task_auto_work`, default off). After soak, the *policy* (which types, which sizes) is config, not a forever flag.

### Bob work units

Lanes: Ready `[ ]`, Next `[*]`, Pending `[/]`, Blocked `[?]` (derived), Done `[x]`, Cancelled `[-]`. Capture grammar: `@` routes, `#` types/drawers, `%` directives (`docs/reference/capture-syntax.md`). Anatomy is closed; unrecognized rows are notes; only notes wear the default dot.

Command chips (`run:` / `bob-run`) run **only bob** (`bob-plugins` `command chips run only bob`) and never complete the task. Any "open this bead" control on a Bob task must be `run[open]: bob sase show`, not a raw `sase` argv.

Agent-signed notes already exist. Vault sync is `bob vault-sync` across athena/apollo/mac. `bob task-status-hooks` already reconciles the vault unattended every 15 minutes on the MacBook — the natural cadence sibling for `bob sase sync`.

`dash.md` already has TODAY / NEW / PENDING / NEXT / READY query sections. That is the visual home for SASE working / waiting-for-me.

---

## Design

### Three nouns

**Reader question:** Which noun owns the person's commitment, the agent's work, and the durable outcome?

**Caption:** Keep three nouns. A Bob task is the person's GTD commitment; a task bead is the agent's work unit; a SASE goal is a person-owned outcome. Opt-in `%sase` copies work onto a bead; a Bob reconciler writes evidence back. Goals stay off this bridge unless a later, explicit bind is added.

Rendered size: 478.727 × 488 px; fit scale 100.0%. Mermaid CLI 12.0.0, PDF-mirroring config.

![Which noun owns which kind of work?](three_nouns.png)

```mermaid
---
title: "Which noun owns which kind of work?"
accTitle: "Bob task, SASE bead, and SASE goal"
accDescr: "A Bob task is the person's GTD commitment. A task bead is the agent's work unit. A SASE goal is a person-owned outcome. Opt-in delegation copies work onto a bead and evidence flows back. Goals stay off this bridge."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TB
  subgraph PERSON["Person-owned"]
    direction TB
    TASK["`**Bob task**<br/>GTD commitment`"]
    GOAL["`**SASE goal**<br/>durable outcome`"]
  end
  subgraph AGENT["Agent-owned"]
    BEAD["`**Task bead**<br/>one agent work unit`"]
  end
  TASK ==>|"opt-in %sase"| BEAD
  BEAD -->|"evidence drawer"| TASK
  BEAD -.->|"optional later bind"| GOAL
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class TASK focus
  class BEAD outcome
  class GOAL muted
  style PERSON fill:none,stroke:#3B78C2
  style AGENT fill:none,stroke:#2E7D4F
```

A 1:1 bead for every delegated Bob task is the right fork. Skipping the bead and calling `sase run` would make pickup and evidence second-class: there would be no `external_ref`, no `sase bead work` name, and no `--bead` attachment point. For *simpler* tasks the bead is cheap and is the whole point of the visibility requirement.

### Trigger and identity

**Capture (new work):**

```text
Fix the capture parser edge case %sase.xs #FIX @sase^fix-parser
```

**Existing work:**

```text
bob sase take sase.md#^rm-stitch-tag --size xsmall
```

Effects of a successful take:

1. Bob writes (or reuses) the `#task` row. Lane is unchanged.
2. Bob writes a nonempty `- **SASE**` drawer in the same capture/take, status `queued`, so the row is visibly delegated before any chop runs.
3. `sase bob take` creates a task bead of type `bob`, size from the gesture, `external_ref=bob:<note>#^block-id` (example `bob:sase.md#^fix-parser`), human-facing ref `bob:sase.md#^fix-parser` in `refs`. Idempotent on that key, same uniqueness rule as `bug:sase#42`.
4. Project comes from a note→project map (sase.md → sase, bob.md → bob-cli), else the current SASE project, else refuse. Do not guess across 636 open tasks.
5. If auto-work policy allows this type+size **and** the beta flag is on, the chop runs `sase bead work <id> --yes-to-all` in the same job. Otherwise the bead is `ready` and TaskTriage fires as today.
6. The drawer updates to `working · <bead-id>` as soon as the preclaim succeeds. That id is the agent name.

Do not scan the vault for `#sase`. Do not create beads for prose mentions. The drawer *is* the corpus the reconciler walks.

### What you see on the Bob task

Plugins-off Markdown, which is also the source of truth:

```markdown
- [*] #task Fix the capture parser edge case #FIX  ^fix-parser
  - **SASE**
    - working · sase-7k2
    - run[open]: bob sase show
    - [research:202612/bob_sase_obsidian_task_bridge/bob_sase_obsidian_task_bridge__grk.md] landed design
  - 🛠️ **WORK LOG**
    - *2026-12-15 00:40* — sase-7k2 picked up
```

Glance test: the drawer title names the system; the first child is status plus the exact Agents-tab name; one command chip opens the bob wrapper; evidence is ordinary child bullets. Glyphs, if added later, are display-only. The tray mark on `- **SASE**` is enough for v1.

Status vocabulary on that first child, one word, stable for queries:

| Word | Meaning |
| --- | --- |
| `queued` | Drawer written, bead not yet created or not yet launched |
| `working` | Bead `in_progress`, agent name = bead id |
| `waiting` | Questions/plan gate pending, or the worker asked for a human |
| `done` | Bead closed with evidence |
| `failed` | Bead closed canceled / launch failed |
| `blocked` | Mirror `blocked_reason` (still in progress on the other side, descendants, …) |

`dash.md` gains three sections next to PENDING/NEXT, same visual language:

- **SASE working** — drawer status `working` or `queued`
- **SASE waiting for me** — `waiting` or `done` while the Bob task is still open
- **SASE needs review** — `failed`, or `done` with no evidence children

Those queries are the beauty feature that will actually get used. They are cheap once the drawer contract is stable.

### Evidence backflow

Contract for the worker (add to `work_task_bead` when the bead type is `bob`, or to a thin wrapper macro):

- Close with a verification note, as today.
- Attach every user-visible deliverable with `sase artifact create --bead <id>`.
- Do not edit `~/bob`.

`bob sase sync` (Mac cadence next to `task-status-hooks`, plus on-demand):

- Resolve `external_ref` / the drawer bead id.
- Rewrite **only** the SASE drawer children (live status, chip, evidence links). Idempotent.
- **Append** Work Log rows for pickup, waiting, close, fail. Never rewrite history. Sign through bob (`🤖 HOST.NAME`) when the writer is an agent-facing command; the Mac reconciler can sign as the host.
- Never tick the `#task` checkbox.

Evidence children are artifact refs the chip can open: `run[open]: bob sase open research:…` shells to `sase artifact open`. Bob does not need to parse `research:` itself.

If a bead closes with no artifact and no verification note, drawer goes `failed` or `done` with an empty evidence list, and **SASE needs review** lights up. No silent complete.

Close/reopen guards copy GitHub's `blocked_reason`: in_progress, claimed, unclosed descendants, or already matching → note-only. Completing the Bob task does not close an in_progress bead. Cancelling the Bob task may close a still-open bead as `canceled` when those guards allow.

### Generic auto-launch (the sase-side mechanism)

This is independent of Bob and is the answer to "how do we update/create a task bead that triggers an auto-launch."

**Today:** no such update exists. `ready` raises a gate. `sase bead work` launches.

**Add** to the task-type spec (sase-core, consumed by the Python registry):

```yaml
triage:
  min_plus_ones: 0
  auto_work: never          # or on_ready
  auto_work_max_size: small # ignored when never
```

The TaskTriage scan (`src/sase/scripts/_bead_task_triage_tick.py`) already knows how to submit the Launch proc with a deterministic `agent_name`. When `auto_work: on_ready`, size ≤ cap, dependencies closed, and flag `task_auto_work` is on, it submits that proc **instead of** raising the gate. `sase bead work` remains the primitive; the scan is one more caller of it.

Defaults:

| Type | `auto_work` |
| --- | --- |
| `github`, `bug`, `flake`, `ci`, `feature`, `memory`, `flag` | `never` |
| `bob` | `on_ready` with `auto_work_max_size: small`, still behind the beta flag |

Creating `open` stays quiet. Creating `ready` of a `never` type stays gated. A bob-typed `xsmall`/`small` with the flag on launches. Medium bob-typed beads still gate. Direct `sase bead work` always works.

Inline launch from `sase bob take` is an allowed fast path for the capture gesture so pickup is immediate; the scan is the backstop for anyone who only flipped `--status ready`.

Do not extend `%auto` to all TaskTriage gates. A global auto-answer would auto-launch ready bugs. Type policy is the generic mechanism; `%auto` stays for plan/epic shells (`decisions:gates-never-block`).

Do not invent a second spawn path. Single-turn agents, host-owned completion, and LaunchApproval stay as they are (`decisions:single-turn-agents`, `decisions:host-owned-completion`). The worker still ends through `/sase_final`.

### Where the code lives

```
sase-core          identity, close guards, auto_work policy, size checks
sase               TaskTriage scan honor auto_work; work_task_bead bob clause;
                   required-plugin wiring; beta flag task_auto_work
sase-org/sase-bob  NEW plugin: task type bob (agent_creatable: false, glyph TBD),
                   sase_commands → `sase bob` (take, show, sync-status, open),
                   chop that creates/updates beads from take
bob-cli            `%sase` / `%sase.xs` / `%sase.m` capture directive;
                   `bob sase` execs `sase bob` when installed;
                   drawer + Work Log writers; `bob sase sync` reconciler
bob-plugins        dash queries; chip faces; optional later SASE-drawer glyph
chezmoi            install sase-bob, enable plugin, Mac cron for bob sase sync
```

`bob sase` must not import sase. It execs the plugin CLI, same split as listen: sase owns discovery and `sase bob`; bob-cli owns vault bytes. Plugin-mounted subtrees are exempt from sase CLI rules; still give `sase bob` excellent help.

A later standalone `bobs-org/bob-sase` binary is only justified if this outgrows both CLIs the way listen outgrew a sase subtree. That is not v1.

### Beauty budget (ambitious extras that earn their keep)

These are in scope because Bryan lives in both tools daily, and they are small once the drawer contract exists:

1. **dash.md SASE sections** (working / waiting for me / needs review). Highest leverage surface in the vault.
2. **`bob sase` / `sase bob` pair** so chips stay legal and the TUI stays one CLI.
3. **Command chip `run[open]: bob sase show`** on the drawer. Chips already refuse non-bob argv and already refuse to complete the task.
4. **Size suffixes on `%sase`** so the grammar teaches the cap.
5. **`waiting` when a questions/plan gate is pending**, so the Bob task is the place you learn the agent is stuck, not only the SASE notification inbox.
6. **Replay chip** `run[retry]: bob sase take --force` when status is `failed` or `done` with empty evidence.
7. **Refuse `%sase` at large/xlarge** with a pointer to `sase plan`. Protects the factory loop.
8. **Notify on pickup and on `waiting`** through existing sase notifications / Telegram. Do not invent a Bob notifier.
9. **Note→project map** in sase-bob config, seeded with sase.md and bob.md.
10. **Optional later:** bind the worker's already-required host goal to a named goal at take time. Do not create goals from Bob tasks.

Out of even this ambitious budget: auto-creating goals, scanning 636 tasks, a new anatomy role, auto-completing GTD rows, a product repo, treating `#sase` as a launch tag, `proposed_launches` freeform workers, SASE-as-Bob-type.

---

## Launch path

**Reader question:** When does a Bob task launch a SASE agent?

**Caption:** Only an explicit `%sase` (or `bob sase take`) creates a bob-typed bead. Size-capped auto-work calls `sase bead work`; everything else waits on TaskTriage. The worker is named after the bead id. A Bob-owned reconciler renders the SASE drawer.

Rendered size: 487.668 × 1050 px; fit scale 85.0%. Mermaid CLI 12.0.0, PDF-mirroring config.

![When does a Bob task launch a SASE agent?](launch_path.png)

```mermaid
---
title: "When does a Bob task launch a SASE agent?"
accTitle: "Opt-in capture to bead to launch"
accDescr: "Only an explicit percent-sase gesture creates a bob-typed bead. Size-capped auto-work calls sase bead work. Everything else waits on TaskTriage. The worker is named after the bead id. A Bob-owned reconciler renders evidence back onto the task."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Explicit %sase?**`"}}
  STAY["`**Stay a Bob task**<br/>no bead`"]
  MIRROR["`**Create bob-typed bead**<br/>external_ref identity`"]
  Q2{{"`**Auto-work allowed?**`"}}
  TRIAGE["`**TaskTriage gate**<br/>human Launch`"]
  WORK["`**sase bead work**<br/>agent name = bead id`"]
  EV["`**Evidence on the bead**<br/>artifact plus notes`"]
  RENDER["`**Bob reconciler**<br/>SASE drawer on the task`"]
  Q1 -->|No| STAY
  Q1 -->|Yes| MIRROR
  MIRROR --> Q2
  Q2 -->|No| TRIAGE
  Q2 -->|"Yes, size cap"| WORK
  TRIAGE -->|Launch| WORK
  WORK ==> EV
  EV --> RENDER
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class Q1,Q2 decision
  class STAY,MIRROR,TRIAGE focus
  class WORK,EV,RENDER outcome
```

---

## What to implement, and what to refuse

**Implement**

- `%sase` / `%sase.xs` / `%sase.m` and `bob sase take`
- `sase-org/sase-bob` plugin: type `bob`, `sase bob`, take/show/open
- `external_ref=bob:<note>#^block-id` plus matching `refs`
- `- **SASE**` drawer + Work Log append + `bob sase sync`
- Evidence from `sase artifact create --bead`
- Generic `triage.auto_work` in sase-core + TaskTriage scan + beta flag
- dash.md SASE sections
- Command chips that call `bob sase …`
- Close/reopen guards copied from GitHub mirroring
- Size cap; refuse large from this gesture

**Refuse**

- Whole-vault `#sase` or `[type:: SASE]` scanners
- Auto-launch of github/bug/flake/ci/memory/feature
- Auto-complete of Bob tasks, auto-Pending, auto-Next
- Agents writing vault files
- `proposed_launches` as the task-bead launch path
- A v1 product repo `bobs-org/bob-sase`
- New anatomy role before the drawer is shown to be too quiet
- Creating SASE goals from Bob tasks
- Mirroring all 636 open tasks
- Beads for prose `#sase` mentions
- Bypassing `/sase_final` / host-owned completion for "simple" work

---

## Phased delivery

**v0 — identity, no auto-launch (ship this first).** `%sase` / `bob sase take` creates a bob-typed `ready` small bead, writes the SASE drawer with the bead id, leaves TaskTriage as the human valve. `bob sase show` and the open chip work. Evidence reconciler writes the drawer when the worker attaches artifacts and closes. Dash sections light up. *Success:* looking at `^bob-sase` after a take, you can name the agent without opening SASE.

**v1 — auto-work behind a flag.** `task_auto_work` beta on, `bob` type `on_ready` for ≤ small. Inline `sase bead work` from take so pickup is immediate. Scan is the backstop. *Success:* `%sase.xs` from capture becomes a working drawer before you put the phone down, and github/bug still never auto-launch.

**v1.5 — waiting and replay.** Drawer `waiting` from pending gates; retry chip; notify on pickup/waiting.

**v2 — only if v0/v1 are loved.** Dedicated anatomy glyph; optional goal bind at take time; extract a standalone binary *if* the plugin pair is genuinely in the way (unlikely).

Do not flag the drawer or the take command; those are the product. Flag only auto-work, because that is the user-reaching behavior that can flood runners.

---

## Risks

- **Two-writer races on the drawer.** Mitigate: bob is the only vault writer; sase-core owns the bead; sync is idempotent; Work Log is append-only.
- **Vault-sync conflicts** if apollo and the Mac both rewrite the drawer. Mitigate: one reconciler host (Mac, next to `task-status-hooks`), other machines take/show only.
- **Capture `%sase` without sase-bob installed.** Fail closed with an install message, same as GitHub mirroring requiring sase-github.
- **Bead id vs display.** Always print the raw bead id. Pretty titles drift; the Agents tab does not.
- **Scope creep into the epic factory.** The large/xlarge refusal is the guardrail. If `%sase` becomes the way all SASE work is filed, this bridge has failed.
- **corpus-before-mechanism regression.** A "smart" classifier that infers which Ready tasks want agents is the `#now` lesson again. Do not build it.

Governing SASE decisions: `plugin-commands`, `rust-core-required`, `goal-ledger`, `goals-host-binds`, `machine-link-writes-off-primary`, `corpus-before-mechanism`, `gates-never-block`, `single-turn-agents`, `host-owned-completion`. Governing bob-cli decisions: `task-block-anatomy`, `task-lanes-are-sticky`, `task-status-is-derived`, `now-tag-is-user-owned`.

---

## Recommended solution

Ship a **delegation bridge** across four existing codebases and one new plugin, in this order:

1. **sase-core + sase:** `triage.auto_work` on task types; TaskTriage scan calls `sase bead work --yes-to-all` when policy and beta flag `task_auto_work` allow; github/bug/flake stay `never`. Creating `ready` remains a triage signal, not a launch.
2. **sase-org/sase-bob:** plugin analog of sase-github. Type `bob`, `agent_creatable: false`. Commands `sase bob take|show|open`. Identity `bob:<note>#^block-id`. Chop creates the bead and may launch inline.
3. **bob-cli:** `%sase` / `%sase.xs` / `%sase.m`; `bob sase` execs `sase bob`; `- **SASE**` drawer + Work Log writer; `bob sase sync` on the Mac. No sase imports in the bob library.
4. **bob-plugins:** dash.md SASE working / waiting for me / needs review; chips stay bob-only.

v0 has no auto-launch. v1 turns auto-work on for small bob-typed beads only. The person still completes the Bob task after reading evidence. Pickup is obvious because the drawer shows the bead id, which is already the agent name.

That is the intuitive, reliable, and beautiful version of the request. The `#sase`-tag scanner and the `bobs-org/bob-sase` product repo are the versions that would make both tools worse.
