# Bob ↔ SASE delegation: consolidated design research

> **Research query:** What is the best way to create one or more new repos (`bobs-org/bob-sase`?) that integrate bob-cli's Obsidian tasks with SASE, so that certain tasks (with a `#sase` tag?) create a task bead, perhaps through the existing bug-mirroring infrastructure, that generically triggers an auto-launched SASE agent for simpler tasks, show on the Bob task which agent picked up the work, and render the evidence agents must store on the bead back onto the Obsidian task? Is this a good idea at all: critique the plan, call out any justified requirement changes, be ambitious where extra scope is genuinely useful, and end with a recommended solution that is intuitive, reliable, and beautiful.

![Infographic of the proposed Bob ↔ SASE delegation bridge: the request, track, work, return, and review loop, plus bounded automation, one vault writer, evidence then review, explicit scope, and staged rollout](bob_sase_delegation_design_infographic.png)

## Bottom line

**Build it.** All five researchers independently reached "yes, build" after reshaping
the mechanism, and my verification supports them. The value is not launch speed — you
already launch dozens of agents a day — it is a **closed loop with one identity**: Bob
task → task bead → agent named after that bead → required evidence → your review and
settlement, without copying text between tools or losing track of who did what.

Build it as a **[delegation bridge](#the-recommended-design-in-two-figures)**, not a product, a vault scanner, or a second task
manager. The three reshapes every report converged on:

1. **Delegation is an explicit human gesture**, never an inventory sync. Only tagged
   tasks cross the boundary; nothing scans 636 open tasks into beads.
2. **Auto-launch is a generic SASE launch policy** evaluated by the existing triage
   tick, behind a default-off beta flag with [hard caps](#requirement-adjustments) — never "ready means run".
3. **Only Bryan settles.** An agent's close is a [claim with evidence](#evidence); the Bob checkbox,
   lanes, and requirement ticks stay human.

[Ship the manual loop first](#phasing-and-metrics) (delegate → named agent → evidence → review), then turn on
bounded unattended admission once replay and crash behavior are proven.

## Requirement adjustments

Explicit deltas from your sketch:

1. **"Tasks with a `#sase` tag result in a bead"** → yes, but the tag is a reserved,
   explicit delegation gesture scoped to canonical open tasks after an `enabled_since`
   cutover — never a whole-vault scan, never prose mentions, never backfill.
2. **"Using existing bug mirroring infrastructure"** → reuse its primitives
   (`external_ref` + unique index, reconciliation/backoff/doctor patterns, blocked-
   reason guards), not its pass. Bob is not a VCS issue tracker. Prerequisite: the
   scheme-guard fix (see [ground-truth item 1](#ground-truth-i-verified-myself)).
3. **"Update/create a bead that triggers auto-launch, generically"** → a generic
   `launch` policy (`triage` default | `auto`) on task types, with a human-only
   per-bead override, evaluated inside the existing triage tick with: default-off beta
   flag, one pinned machine, dependency-closed predicate, in-flight cap, daily budget,
   usage windows, pending-review backpressure, batch circuit breaker (>N eligible in
   one tick → pause all, raise one gate), single-shot (no auto-retry after ambiguous
   failure), and fallback to the TaskTriage gate after two failed launches. Auto
   degrades to triage, never to silence; every hold shows a typed reason.
4. **"Immediately clear which agent picked it up"** → the chip on the task line shows
   the bead ID, which *is* the agent name (verified); tooltip shows model, host, store
   visibility, start time; states cover queued/held/running/needs-you/returned/failed/
   refused/settled, each with a reason where applicable.
5. **"Agents store evidence … triggers a link/rendering on the task"** → agents must
   close bridge beads through the evidence contract (see [Evidence](#evidence)); the conductor — not the
   agent — renders it into the run note and the compact wire/chip. Publication
   requires host completion; it survives Bob being offline (retry delivery, never
   rerun the agent).
6. **(Unstated) completion** → return lands in `[/]` with the tag consumed; only you
   settle; close card guards live runs; re-add the tag to rerun.
7. **"One or more new repos (bobs-org/bob-sase?)"** → exactly one new repo, a sase
   plugin, default `sase-org/sase-bob` (see [Repository layout](#repository-layout)).
8. **(Unstated) scope guards** → v1 refuses, with a visible chip reason: unmapped
   notes, Gmail/Event/MEET tasks, `^prj` tasks, recurring tasks, tasks with open
   dependencies, sizes above the cap, and public-store projects without opt-in.

## The recommended design in two figures

**Reader question:** Who may move a delegated Bob task through its lifecycle?

**Caption:** The agent's only outbound moves are "ask" (a SASE question gate) and
"close the bead with evidence"; the conductor's return write parks the task in `[/]`
with the tag consumed; every move into Settled, and every new generation, is Bryan's
gesture. A failed or held launch degrades to the ordinary TaskTriage gate, never to
silence.

Rendered size: 581.3 × 850 px; fit scale 100.0%. Mermaid CLI 12.0.0, PDF-mirroring
config.

![Who may move a delegated Bob task?](delegation_lifecycle.png)

```mermaid
---
title: "Who may move a delegated Bob task?"
accTitle: "Delegated Bob task lifecycle"
accDescr: "Bryan's #sase tag requests a run; the conductor creates the bead and wire; auto-launch or the TaskTriage gate starts the agent; the agent works and either asks a question or closes its bead with evidence; the conductor returns the task to Pending; only Bryan settles it or re-tags for another generation."
config:
  state:
    nodeSpacing: 22
    rankSpacing: 26
---
stateDiagram-v2
  direction TB
  state "Requested (#sase)" as REQ
  state "Queued (bead + wire)" as QUEUED
  state "Running (agent = bead id)" as RUN
  state "Needs you (gate)" as ASK
  state "Held or failed (gate)" as FAIL
  state "Returned ([/] + evidence)" as RET
  state "Settled by Bryan" as DONE

  REQ --> QUEUED: next tick
  QUEUED --> RUN: launch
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

**Reader question:** Who writes what during one delegated run?

**Caption:** The agent never touches the vault, and bob never calls sase. The conductor
(the sase-bob routine on one pinned host) is the only process that reads one side and
writes the other, and every vault write is a single guarded `bob` transaction.

Rendered size: 860 × 596 px; fit scale 75.9%. Mermaid CLI 12.0.0, PDF-mirroring config.

![Who writes what during one delegated run?](write_ownership.png)

```mermaid
---
title: "Who writes what during one delegated run?"
accTitle: "Write ownership in one delegated run"
accDescr: "Bryan tags and settles in Obsidian. The sase-bob conductor reads the vault through bob, creates the bead, and asks bob to write the wire, run note, and return. SASE launches the agent, which writes only to its bead. Bob never calls sase, and the agent never touches the vault."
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
  C->>B: write wire + run note
  Note over S: agent (name = bead id) runs,<br/>adds evidence,<br/>closes bead
  C->>S: read bead
  C->>B: publish evidence, set [/]
  H->>B: verify, close [x]
  C->>B: settle run note
```

### One delegated task end to end

Stored Markdown (plugin-off, GitHub, any editor — also the source of truth):

```markdown
- [ ] #task Make Alt+F work in every terminal #sase ^alt-f
	- [[agents/2026/sase-2ab|🤖 sase-2ab]]
	- [ ] Works in kitty
	- [ ] Works inside tmux
```

Rendered (Live Preview): the exact `#sase` collapses to a small monochrome agent glyph,
the wire wears its registry glyph, and a chip sits at the end of the task line, driven
only by the run note's frontmatter:

| State | Chip |
| --- | --- |
| queued | `◌ sase-2ab · queued` |
| held | `◌ held · budget 12/12` / `◌ held · 10 returns await review` |
| running | `● sase-2ab · 4m` |
| needs you | `? sase-2ab · asks you · 5m` |
| returned | `↩ sase-2ab · 2h · 3 evidence` (amber `no evidence` when thin) |
| failed | `✕ sase-2ab · failed` (TaskTriage gate exists) |
| refused | `⚠ blocked by 2 tasks` / `⚠ no SASE project` / `⚠ public beads, not allowed` |
| settled | `✓ sase-2ab`, closed-owner fade |

Tooltip: `sase-2ab · claude-opus-5-5 (@small) · apollo · +sase 🌐 · started 14:02 ·
⌘↵ open run note`. The chip also appears in Tasks query results and the dash. State
words accompany every mark so color is never the only signal; when the host is
unreachable the chip says "last seen · Nm ago", never a live spinner. Glyph shapes are
design sketches to be drawn in Bob's existing monochrome stroke family.

Routing: walk the residence note's `parent` chain; first note whose stem matches an
enabled SASE project/alias or that carries `sase_project:` frontmatter wins
(`sase*.md` → sase, `bob*.md` → bob-cli, `<area>.md` → `<area>`); a config map
overrides; otherwise refuse with a chip — never guess. The snapshot sent as quoted data
in the bead description: task line minus tags/fields, numbered requirement checkboxes,
note bullets and drawers; excluded: logs, wires, managed links, prior generations'
results (digest feedback-loop guard, per cdx).
[The project-routing diagram](#figure-project-routing) traces the proposed routing precedence: a config-map override first, then the first matching parent-chain note,
otherwise a visible refusal chip.

<div id="figure-project-routing">

```mermaid
---
title: "Proposed: which project gets this task?"
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 20
    wrappingWidth: 220
---
flowchart TD
  OVERRIDE{{"`**Config map overrides?**`"}}
  CONFIG["`**Configured project**<br/>Override wins`"]
  WALK["`**Walk note parent chain**<br/>Check enabled stem/alias or sase_project`"]
  MATCH{{"`**Matching route found?**`"}}
  FIRST["`**First matching project**<br/>Route selected`"]
  REFUSE["`**Refuse visibly**<br/>Chip explains; never guess`"]
  OVERRIDE -.->|Yes| CONFIG
  OVERRIDE -.->|No| WALK
  WALK -.->|Resolve first match| MATCH
  MATCH -.->|Yes| FIRST
  MATCH -.->|No| REFUSE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class OVERRIDE,MATCH decision
  class WALK,REFUSE focus
  class CONFIG,FIRST outcome
  class OVERRIDE,MATCH,WALK,REFUSE,CONFIG,FIRST proposed
```

_A config override wins; otherwise use the first matching parent-chain note, or refuse visibly. Route selection alone does not authorize launch._

</div>

Review: the `↩` chip and the run-note card are what you review in the daily PENDING
walk; `⌘↵` opens the run note (matching the Gmail chip convention); `[x]` settles as
accepted, `[-]` as dismissed; writing notes under the task and re-adding `#sase` starts
generation N+1.

### Reliability contract

*Test these before enabling unattended launch.*

| Failure | Required behavior |
| --- | --- |
| Two machines see the same tag | Only the pinned writer/auto-launch host acts; doctor warns on drift. |
| Crash after bead create, before wire | Next tick finds the live bead by `external_ref` and repairs the wire; the unique index forbids a second bead. |
| Crash after wire, before launch | Bead is `ready` with auto policy; next tick launches. |
| Launch acknowledged but process unknown | Recover from the reservation; never spawn a second worker while the outcome is unknown (cdx). |
| Task moves (Ctrl+Shift+M) / is archived | The wire moves with the block; the conductor follows it, as the Gmail watch does. |
| Task edited mid-run | Result is judged against its snapshot; publication proceeds; digest guard skips the lane change; drift is flagged on the chip. |
| Vault offline / bob write fails | Bead + evidence stay durable in SASE; run note shows `publication pending`; retry delivery only — **never rerun the agent**. |
| Tag removed while queued / running | Withdraw / show `running · untagged` truthfully; never kill on an edit. |
| Bryan completes the task before or during a run | Withdraw, or stop per close-card choice; late evidence lands as history, never overwrites the close. |
| Late event from generation N during N+1 | Append history; never regress newer state. |
| Required evidence missing | Failed-validation state; never a confident success label. |
| Budget / attempt cap reached | Visible hold with typed reason and one recovery action. |
| Legacy `#sase` restored from `done/` | Intake ignores tags predating `enabled_since`; `sase bob scan` lists them. |
| Public leakage | Routing decides the store; public bead stores (sase, bob-cli are public; personal areas private — verified by cld) require one-line opt-in; chip shows 🔒/🌐. |
| Prompt injection | Snapshot is quoted data; never macro-expanded; Gmail-sourced tasks refused in v1. |

## Conflicts between reports and how I resolved them

### Trigger spelling

**Resolved:** reserved `#sase`, consumed on return.

| Report | Proposal |
| --- | --- |
| cdx | `#sase` as explicit gesture + Task Card actions |
| cld | Reserve exact `#sase` at capture edges (like `#off`), add a `%a` capture directive and a Delegate hotkey; the return write removes the tag, so re-adding it is the rerun gesture |
| grk | No tag at all: `%sase` capture directive + `bob sase take` |
| mus | `#sase` / `#sase/auto` / `#sase/no` tag family |
| gem | `#sase_work` / `#sase_triage` + an Obsidian modal + 60s settle window |

**Resolution: cld's shape.** The tag is the one gesture that works identically in
Obsidian on any machine, in capture (once reserved), and in plain Markdown with plugins
off — and it doubles as the visible "this is delegated" marker until the chip exists.
grk's directive-only stance solves a collision that measurement shows barely exists
(zero open `#sase` tasks; cutover guard covers restores), at the cost of making the
Obsidian-side gesture indirect. mus's tag family dies at capture (slashes rejected) and
duplicates policy into spelling; gem's twin tags do the same — **launch mode belongs to
the task type / per-note config, not to tag vocabulary**. Keep from the others: grk's
size suffixes as *optional* gesture arguments, gem's settle/quiet window before the
scan-path fires, and gem's later interactive modal for instant dispatch.

The tag's semantics: "put an agent on this now, against an approved route." Removing it
while queued withdraws; removing it mid-run is shown truthfully but never kills work
(an accidental delete must not destroy a run); the return write removes it, making
re-add = new generation with your intervening notes as feedback.

### Repository layout

**Resolved:** one new sase plugin repo.

cdx and gem want `bobs-org/bob-sase`; cld and grk want `sase-org/sase-bob`; mus wants
no new repo at first. **Resolution: exactly one new repo, a sase plugin, default
`sase-org/sase-bob`.** The connector is structurally identical to sase-github and
sase-telegram (task type, scheduler jobs, `sase bob` command mount, config, doctor),
and those live as separate sase-org plugin repos — mus's "version-lock" worry is
answered by the pattern already working twice. gem's counterpoint (sase-org repos list
as built-in in the public plugin catalog; Bob is personal) is the one real argument for
`bobs-org`; it matters only if you care about catalog placement, so it is an open
question with a default below. Everything personal (note→project routing map, writer
host) lives in your chezmoi-managed config, not in the repo, whichever org it lands in.

Ownership split (consensus of all five once the pass/primitives distinction is made):

| Repo | Owns |
| --- | --- |
| **sase-core** (Rust) | Launch policy wire fields + admission predicates and typed hold reasons; evidence/close contract validation; namespaced `external_ref` normalization (scheme guard). Litmus: every frontend must agree on "why is this still queued", so it is core (`decisions:rust-core-required`). |
| **sase** (Python) | Triage tick honors the policy; `bead_task_triage` stays the single admission surface; beta flag; origin display (Bob glyph on bridge beads in Beads pane / Agents tab); CI pin bump after the core change. |
| **`sase-org/sase-bob`** (NEW) | The `bob` task type (`agent_creatable: false`); the conductor (intake + publish scheduler jobs, pinned to one host); `sase bob status\|scan --dry-run\|doctor\|show`; routing + public-store opt-in config; contract tests against a fake `bob` executable. |
| **bob-cli** | `#sase` edge reservation + `%a` directive; generic, digest-guarded, system-neutral `bob agents scan/wire/update/return/settle` verbs; agent-wire anatomy registry entry + vectors + glyph; run-note species; close-guard predicate; `agents.writer` pin. Zero sase imports — bob never calls sase, exactly as bob calls `gog` for Gmail. |
| **bob-plugins** | Chip, wire glyph, run-note card, Delegate hotkey, agent close card, dash queries. Vectors copied byte-for-byte from bob-cli. |

### Vault representation

**Resolved:** wire + inert run note (not drawer, not inline fields).

cld and gem independently converged on Bob's Gmail pattern ("the link is the wire"):
one Bob-owned inert note per run with facts in frontmatter, one link-only wire bullet
under the task, display-only marks painted from the metadata cache. grk proposed a
`- **SASE**` drawer with status rewrites inside the task block; mus proposed inline
`[sase:: …]` fields and status tags on the task line itself.

**Resolution: wire + run note.** gem's conflict analysis is decisive: the vault
git-syncs every ~15s across three machines, and same-line concurrent edits quarantine
the whole note to `_conflicts/`. A design that rewrites the task block on every
transition (drawer) or the task line itself (inline fields) maximizes that risk; the
run-note design touches the task's note at most twice per delegation (wire insert at
pickup — a same-point insertion vault-sync already merges — and the return write) while
all status churn lands in a file only the pinned writer touches. It also keeps the
closed anatomy registry happy (one new `wire` entry), stays readable with plugins off,
and gives Obsidian's metadata cache free indexing for dash queries — which preserves
the best part of grk's proposal (dash sections) at zero extra write cost.
[The write-isolation diagram](#figure-write-isolation) contrasts the rejected drawer and inline-field designs with the proposed wire and run note,
where all status churn lands in the pinned-writer file.

<div id="figure-write-isolation">

```mermaid
---
title: "Proposed: where do status writes land?"
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 18
    wrappingWidth: 180
---
flowchart TB
  subgraph REJECTED["Rejected: drawer or inline fields"]
    STATUS_A["`**Status transitions**<br/>Every change`"]
    TASK_A["`**Task note**<br/>Repeated status rewrites`"]
    STATUS_A -->|Rewrite| TASK_A
  end
  subgraph PROPOSED["Proposed: wire plus run note"]
    STATUS_B["`**Status transitions**<br/>Pinned writer`"]
    RUN_B["`**Run note**<br/>All status churn`"]
    EVENTS_B["`**Pickup and return**<br/>Task-note writes`"]
    TASK_B["`**Task note**<br/>At most two touches`"]
    STATUS_B -.->|Update| RUN_B
    EVENTS_B -.->|Insert wire; return| TASK_B
  end
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class STATUS_A,TASK_A risk
  class STATUS_B,EVENTS_B focus
  class RUN_B,TASK_B outcome
  class STATUS_B,EVENTS_B,RUN_B,TASK_B proposed
  style REJECTED fill:none,stroke:#C0392B
  style PROPOSED fill:none,stroke:#3B78C2,stroke-dasharray:5 3
```

_The proposed run note receives status churn; the task note is touched at most twice per delegation._

</div>

Run note specifics: `agents/<year>/<bead-id>.md`, `type: [[agent_run]]`, required
`parent:` frontmatter (Bob vault rule), `system: sase` as *data* so the `bob agents`
verbs stay system-neutral, frontmatter carrying status/agent/model/host/outcome/
evidence-count/visibility/url/request-digest; body is the rendered evidence card.
Images imported via `bob attachments` so thumbnails work offline. All agent text
rendered escaped/inert (gem: neutralize stray `#task`, `[k:: v]`, Templater syntax).

### Lane behavior

**Resolved:** no lane change while running; `[/]` + tag removal on return.

grk said never touch lanes; gem said hold the task `[?]` via a `#awaiting_sase` tag
while running and lift to a `[unblocked:: today]` TICKLER on return; cld said return
sets `[/]` Pending and removes `#sase` in the same guarded write.

**Resolution: cld's, on decision-text evidence** (see [ground-truth item 3](#ground-truth-i-verified-myself)): `[/]` is the lane Bryan
already designated for swarm-submitted work awaiting review, and the daily PENDING walk
is the review surface. While the agent runs, the lane stays untouched — the chip
(`● sase-2ab · 4m`) carries the state. The return write is digest-guarded: if you
edited the task line mid-run, the lane change is skipped and the chip still says
`↩ returned`. This needs one new Bob decision record ("the delegation return write may
raise to `[/]`"); gem's gmail-style tagged hold is the fallback shape if you decide
against the lane raise, since it requires no new lane semantics at all (noted as an
[open question](#open-questions) below). Only you ever set `[x]`/`[-]`, and the agent close card (modeled
on the Mail Close Card) guards closing over a live run or an unread return.

### Evidence

**Resolved:** typed evidence + a close contract, validated by the host.

cld proposed `sase bead evidence add` (typed entries over existing note/attachment
storage) + `close.require_evidence` + outcomes + a `--check` line + requirement claims;
gem proposed a `close_evidence` spec block (accepted proofs, min summary length)
enforced at `sase bead close` and re-verified by a finalizer; cdx proposed a fuller
result manifest with request/attempt identity; grk and mus favored existing primitives
only.

**Resolution: merge cld and gem; adopt cdx's two sharpest constraints; defer his full
manifest.** Concretely:

- A generic, typed evidence primitive on beads (kinds: `screenshot`, `demo`, `test`
  receipt, `commit`, `pr`, `report`, `note`), stored on the existing note/attachment
  machinery — nothing new is stored in a new place.
- A task-type close contract: `require_evidence: true`,
  `outcomes: [done, partial, already-done, not-doable]`, a required one-line
  `--check` ("how to verify") — the single most useful line for review — and optional
  `--req N` claims tying evidence to the snapshot's numbered Bob requirements,
  rendered as a checklist of *claims* in the run note (never ticked in Bob).
- Automatic evidence harvested by the conductor so agents record only judgment calls:
  commits carrying `SASE_BEAD=<id>`, the bead's Patch/PR, artifacts created with
  `--bead`.
- **cdx constraint 1:** separate the agent's claim from host-attested facts. "Returned
  · review me" is published to the vault only after host completion succeeded for that
  attempt — a bead-close event alone is not publication; failed finalization shows
  "needs attention", never "review result".
- **cdx constraint 2:** never use task `+1`s as completion evidence; a `+1` is
  corroboration that promotes/reopens, and faking it would corrupt triage semantics.
- `canceled`/`superseded` closes need reasons, not fake success evidence.
- v1 skips cdx's request/attempt manifest and four-tier identity; one bead per
  generation (see [Rerun identity](#rerun-identity)) gives most of that value at a fraction of the schema.

[The publication-gates diagram](#figure-publication-gates) traces how the proposed close-contract,
host-completion, and delivery checks separate a reviewable return from failed validation,
needs attention, and publication pending.

<div id="figure-publication-gates">

```mermaid
---
title: "Proposed: when is a return reviewable?"
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TD
  PROOF{{"`**Close contract valid?**`"}}
  INVALID["`**Validation failed**<br/>No success label`"]
  HOST{{"`**Host completion outcome?**`"}}
  FAILED["`**Needs attention**<br/>Host completion failed`"]
  WRITE{{"`**Vault write succeeds?**`"}}
  PENDING["`**Publication pending**<br/>Evidence stays in SASE`"]
  RETURNED["`**Returned**<br/>Ready for human review`"]
  PROOF -.->|No| INVALID
  PROOF -.->|Yes| HOST
  HOST -.->|Failed| FAILED
  HOST -.->|Succeeded| WRITE
  WRITE -.->|No| PENDING
  WRITE -.->|Yes| RETURNED
  PENDING -.->|Retry delivery only| WRITE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class PROOF,HOST,WRITE decision
  class INVALID,FAILED,PENDING risk
  class RETURNED outcome
  class PROOF,HOST,WRITE,INVALID,FAILED,PENDING,RETURNED proposed
```

_Valid evidence and successful host completion permit publication; an offline vault triggers delivery retries, never another agent run._

</div>

### Rerun identity

**Resolved:** one bead per delegation generation.

cld: each rerun is a **new** bead (`external_ref bob:<note>#^<block>/g<N>`) linked
`derives-from` the previous; gem: reopen/note the same bead for follow-ups. cld wins:
each bead then has exactly one snapshot, one agent name, one evidence set, and one
close — and "which agent picked it up" never becomes "which run of this bead". The new
wire goes above the old one, which fades as settled history. The generation's launch
feedback carries your notes added since the previous generation plus its outcome and
check line.

### Scheduler path

**Resolved:** policy on the bead/type, not job `proposed_launches`.

grk and cld both note AXE job `proposed_launches` launch freeform prompt+workspace
agents and tie identity to a job dedupe key, not a bead; the conductor must not become
a hidden runner (cdx). The declarative launch policy converged on by all five keeps
`sase bead work` the only spawn path and the triage tick the only admission surface.
An inline fast-path launch from the take/delegate command is allowed for immediacy,
with the tick as crash-safe backstop.

## Do not build

- Agents writing the vault (including a write-capable Bob MCP); read-only `bob query`
  context is fine.
- Whole-vault scanning, inventory mirroring of the backlog, or beads for prose
  mentions.
- Auto-launch for `github`/`bug`/`flake`/`ci`/`feature`/`memory` types — they keep
  `triage` and their corroboration bars.
- Auto-complete of `[x]`, ticking requirements, editing Depends-On, freshness stamps,
  or any lane lowering.
- Two-way status sync beyond return→`[/]` and task-closed→settle/cancel.
- Automatic chaining of dependent tasks when a prerequisite returns (`[/]` is
  unverified; successors are offered, not pulled).
- A second spawn path, `proposed_launches` as the bead launch path, or a vault
  file-watcher calling `sase run`.
- cdx's full request/attempt manifest, semantic task dedup, model-chosen routing,
  automatic plan decomposition, recurring-task delegation (needs per-occurrence
  identity first), goal creation from Bob tasks, and any failover cluster — all
  deferred until usage demands them.

## Phasing and metrics

**Phase 0 — dry run (no writes, no core changes).** `sase bob scan --dry-run`
classifies every tagged task: eligible or refused, reason, target project, store
visibility, would-be snapshot. Tag five real tasks; read the output. Also land the
**`external_ref` scheme-guard fix** here — it is a standalone sase bug fix.

**Phase 1 — manual end-to-end loop.** `#sase` reservation + `%a` + hotkey; conductor
creates `bob`-typed `ready` beads (TaskTriage remains the launch valve); agent-wire
registry entry + run note + chip; `bob agents scan/wire/update/return`; return-to-`[/]`
with its new Bob decision record; evidence = whatever the bead carries (close note,
refs, `SASE_BEAD` commits), with the chip truthfully amber when empty. *Success: you
can name the agent from the Bob task without opening SASE, and open its result from
the same line.*

**Phase 2 — generic auto-launch behind the flag.** `launch` policy in sase-core +
triage-tick admission with all the guards in [requirement adjustment 3](#requirement-adjustments); `sase flag new task_auto_work` (beta,
default off); `bob` type gets `auto` at ≤ small; inline fast-path launch from the
gesture with the tick as backstop; origin display in the sase TUI.

**Phase 3 — evidence contract + review quality.** Typed evidence + close contract +
outcomes + `--check` + requirement claims; run-note card with imported images; agent
close card; rerun generations with feedback; `? asks you` chip from pending gates;
pending-cap backpressure; dash sections (working / waiting for me / needs review).

**Phase 4 — power loop (optional, after the loop is loved).** Playbooks from Bob task
type (PLAN→plan gate, READ→report, WRITE→draft, BUILD/FIX→implement, MEET→refuse);
Delegate picker (size/model); deferred delegation on scheduled tasks; in-Obsidian gate
answering via the gateway; Telegram return notifications; goal binding once Goals G2+
ships.

**Pilot metrics (judge after ~30 delegations):** accepted-on-first-return rate (<40% →
narrow scope or better snapshots); minutes from tag to visible `●` chip (≈ vault-sync +
one tick); review minutes per return and days at the pending cap; evidence present at
close and check-line usage; reruns and `not-doable`/`already-done` share; integrity
failures (wrong-target write, duplicate bead, lost text) — target zero, investigate
every one. Your review capacity, not agent throughput, is the binding constraint.

## Open questions

Each with a recommended default.

1. **[New repo name/org](#repository-layout)** → default **`sase-org/sase-bob`** (plugin precedent,
   built-in catalog classification). Choose `bobs-org/bob-sase` only if you want it
   out of the public sase plugin catalog.
2. **Conductor + auto-launch host** → default **apollo** (always-on rendezvous server
   running the sase service and vault-sync). grk's Mac suggestion is rejected (laptop
   sleeps).
3. **[Return lane semantics](#lane-behavior)** → default **return sets `[/]` and removes `#sase`**,
   recorded as a new Bob decision. Fallback if you dislike the managed raise: gem's
   gmail-style `#awaiting_sase` hold + `[unblocked:: today]` TICKLER, which needs no
   new lane semantics.
4. **[Trigger](#trigger-spelling)** → default **reserved `#sase`** + `%a` capture directive + Delegate
   hotkey; consumed on return; `enabled_since` cutover guard.
5. **Run-note home** → default **`agents/<year>/<bead-id>.md`** with system-neutral
   `bob agents` verbs and `system: sase` as data.
6. **Default size & caps** → size **small** (xsmall–small auto-eligible; medium always
   gates; large/xlarge refused toward the plan factory); **3 in flight, 12/day,
   pending-review cap 10**, usage windows respected.
7. **Public bead stores** → default **opt-in per project** before task text may land
   in a public store; personal-area text still goes to model providers — accept per
   area.
8. **[Rerun identity](#rerun-identity)** → default **one bead per generation** (`…/g<N>`,
   `derives-from` link).
9. **Triage corroboration for bridge beads** → default **`min_plus_ones` ignored for
   `auto` policy** — the human gesture is the corroboration; never fabricate `+1`s.
10. **[Evidence primitive shape](#evidence)** → default **typed evidence entries over existing
    note/attachment storage + task-type close contract validated in core**, with
    publication gated on host completion; cdx's full manifest deferred.
11. **Bob decision records needed** → the plan should add records for: the agent-wire
    anatomy entry, the `#sase` reservation + `%a`, the return-write lane raise, and
    the run-note species — before any writer emits them (`task-block-anatomy` requires
    registry-first).

## Where the five reports agreed

Treat these as settled.

| Point | Notes |
| --- | --- |
| Build it, scoped to small, well-bounded tasks | 5/5. "Simpler tasks" is honored structurally: size cap, refuse large/xlarge with a pointer to the plan/epic factory. |
| One task bead per delegated task; the bead is the delegation record | 5/5. The bead already carries ID, lifecycle, attributed notes, attachments, refs, size→model routing, close resolution, and a hosted page. No second ledger. |
| **Agent name = bead ID** answers "which agent picked this up" | 5/5, and I verified it: `src/sase/bead/work_prompt.py:93` emits `%id(!<bead_id>, bead=<bead_id>)`, so the name on the Bob task is exactly the name in the Agents tab. |
| Do not reuse the GitHub issue-mirror *pass*; reuse its *primitives* | 5/5. The mirror is a one-way, VCS-provider-bound inventory pass that creates `small`/`open` (never `ready`) beads and never launches. Reuse `external_ref` idempotency + the unique index, attributed reconciliation notes, backoff, doctor checks, and the blocked-reason close/reopen guards. |
| Generic auto-launch = a launch policy honored by the existing `bead_task_triage` tick submitting the same `sase bead work <id> --yes-to-all` the gate's Launch button runs | 5/5. One admission surface, crash-safe through reconciliation, budgeted, falls back to the ordinary TaskTriage gate. |
| Agents may never set the auto policy (refuse with exit 2 inside agent runs) | 4/5 explicit, none opposed. Mirrors `sase goal new`'s human-only verbs; prevents self-authorizing launch loops. |
| Agents never write the vault; one pinned writer host; every vault write goes through `bob` under its lock | 5/5. Mirrors `gmail.writer` / `machine-link-writes-off-primary`. |
| Never auto-complete `[x]`, never tick Bob requirements | 5/5. Bead close ≠ task done. Requirement-level results are rendered as *claims*. |
| Evidence is required to close a bridge bead as `done`, and the vault gets a pointer, never a paste | 5/5. Full logs stay in SASE storage; the vault carries a compact rendering + links. |
| Goals are not ready (G1 ledger only); keep the bridge goal-ready but off Goals | 4/5 noted, none opposed. |
| Task text is quoted data, never macro-expanded; Gmail-sourced tasks refused in v1 | 3/5 explicit, none opposed. |
| Phase it: dry run → manual loop → gated auto-launch → polish | 5/5 in some order. |

## Ground truth I verified myself

These settle factual disputes or strengthen weakly-evidenced claims from the inputs.

1. **gem's latent `external_ref` bug is real (CONFIRMED by reproduction).**
   `src/sase/external_mirror/_issue_planning.py:203` feeds *every* bead's
   `external_ref` through `sase.bug_links.normalize_external_ref()`, which treats any
   URL-ish scheme as noise. I ran it:
   `normalize_external_ref('bob:z-261215-0a', project='bob-cli')` →
   `'bug:gh_bobs-org__bob-cli#z-261215-0a'`. A `bob:`-schemed bead in a project with
   GitHub mirroring enabled (sase and bob-cli both have it — exactly the projects this
   bridge targets) would be indexed as a mirrored GitHub bead; since no such issue
   exists upstream, `transition_note` would append "The external link is stale." notes.
   **A scheme guard in the mirror's identity index is a mandatory prerequisite** before
   any `bob:` refs exist. The TUI (`beads_data.py`, `beads_filtering.py`) runs the same
   normalization and needs the same guard.
2. **The triage tick has no dependency filtering (cdx/mus CONFIRMED).** The
   `dependencies` dict in `_bead_task_triage_tick.py` is dependency-injection plumbing;
   no bead-dependency predicate exists in the tick, gates, or reconcile modules, and
   `cli_work_task.py` does not reject active blockers either. Auto-launch admission
   must therefore add an explicit **all-dependencies-closed** predicate; it cannot
   inherit one.
3. **`[/]` is the decided home for swarm-submitted work (resolves the [lane dispute](#lane-behavior)).**
   bob-cli `decisions:task-lanes-are-sticky` says, verbatim: "Bryan cancelled a
   separate Submitted status ('WIP status should fill this role'). Swarm work needs a
   quiet place to wait." Stickiness forbids *lowering* Next/Pending automatically; it
   enumerates the existing raises (link→Next, `=x`→`[/]`). A return-write that raises
   to `[/]` rides Bryan's own delegation gesture and matches the decision's intent,
   but it is a **new managed raise and needs its own Bob decision record** in the plan.
4. **gem's hold/tickler citations are real.** `gmail-reply-wait-is-a-tagged-hold`
   (exact `#awaiting_reply` + one scheduled nudge; lift resurfaces through
   `[unblocked::]`) and `unblocked-tasks-resurface-as-ticklers` both exist in bob-cli's
   decision web. cld/grk's `unblocked-tasks-are-offered` is a different, also-real
   decision (successor links from Done gestures are offered, not auto-pulled).
5. **The anatomy registry already has a `wire` role** (closed set per
   `decisions:task-block-anatomy`: subtask, req, drawer, managed link, wire, log,
   note). An *agent* wire is a new registry entry + vectors + glyph, not a new role
   class. And `decisions:capture-reserves-clock-tags` shows edge-tag reservation at
   capture has precedent (that is how `#off` works), supporting cld's `#sase`
   reservation plan; cld's live probes showed `bob capture` currently rejects edge
   `#sase` as an unknown task type and rejects `#sase/do` outright.
6. **Vault state of `#sase`:** cld and grk independently measured **zero open tasks**
   carrying `#sase` (cld: 100 tagged tasks, all archived under `done/`; grk: 1697 raw
   text hits, almost all prose/project-tag residue). The legacy-collision risk is
   restores/backfill only; an `enabled_since` cutover guard covers it.
7. **Task-type spec and plugin surface are as described:** `glyph`, `body_template`,
   `triage.min_plus_ones`, `agent_creatable` exist in `src/sase/task_types/_builtin.py`;
   `sase_commands` entry-point plumbing exists in `src/sase/plugins/`. The plugin shape
   (task type + scheduler job + commands + config) is proven by sase-github.
8. **Flag conventions** (`sase/memory/sase_flags.md`): the auto-launch flag must be
   created with `sase flag new <key>` (kind `beta`, default off, three authored
   sentences, both-states tests), and if it ever becomes a permanent choice it must be
   converted to a config field, not kept as a flag. Flags are a sase-project concern,
   so the flag lives in sase, not the plugin.

## Governing decisions

SASE: `rust-core-required`, `plugin-commands`, `corpus-before-mechanism`,
`host-owned-completion`, `single-turn-agents`, `helpers-return-roots-declare`,
`goals-host-binds`, `goal-ledger`, `machine-link-writes-off-primary`,
`hold-pull-fail-open`, `gates-never-block`, `agents-sync-publish-only`.
bob-cli: `task-block-anatomy`, `task-lanes-are-sticky`, `task-status-is-derived`,
`now-tag-is-user-owned`, `capture-reserves-clock-tags`, `capture-percent-o-writes-off`,
`gmail-reply-wait-is-a-tagged-hold`, `unblocked-tasks-resurface-as-ticklers`,
`unblocked-tasks-are-offered`, `task-reqs-are-met-with-their-task` (cited by cdx/cld),
`mac-capture-is-a-thin-client`.

## Provenance

*Lead consolidation · 2026-12-15. Inputs: five independent swarm reports
(`bob_sase_delegation_design__cdx.md`, `__cld.md`, `__grk.md`, `__mus.md`, `__gem.md`,
all in this directory), plus my own verification passes against the sase checkout at
master `936e015faa`, the bob-cli checkout at head, the SASE and bob-cli decision webs,
and `sase/memory/sase_flags.md`. Where researchers disagreed on a checkable fact, I
checked it myself and say so inline.*

Five swarm reports in this directory (suffixes cdx, cld, grk, mus, gem), researched
independently at sase master `936e015faa`, sase-core `3fcd576d`, and current bob-cli /
bob-plugins heads, with cld and grk running read-only live-vault probes on 2026-12-15.
My own verification ([Ground truth I verified myself](#ground-truth-i-verified-myself)): `sase.bug_links` REPL reproduction; reads of
`src/sase/external_mirror/_issue_planning.py`, `src/sase/bug_links.py`,
`src/sase/scripts/_bead_task_triage_*.py`, `src/sase/bead/cli_work_task.py`,
`src/sase/bead/work_prompt.py`, `src/sase/task_types/_builtin.py`,
`src/sase/plugins/declared_commands.py`; bob-cli decision records
`task-lanes-are-sticky`, `gmail-reply-wait-is-a-tagged-hold`,
`unblocked-tasks-resurface-as-ticklers`, `unblocked-tasks-are-offered`,
`task-block-anatomy`, `capture-reserves-clock-tags`, `now-tag-is-user-owned`; SASE
memory `sase_flags.md`, `obsidian.md`, `sase_beads.md`, and the decisions roster.
External patterns (Linear delegation, GitHub Copilot cloud agent, Obsidian Agent Deck)
are cited in the cld report. Figures rendered with Mermaid CLI 12.0.0 under the
PDF-mirroring config (581.3×850 px at 100% fit; 860×596 px at 75.9% fit) and visually
verified; both depict the proposed design, not existing behavior.
