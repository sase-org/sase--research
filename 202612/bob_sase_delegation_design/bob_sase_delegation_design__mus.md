# Bob ↔ SASE task bridge: research report

Researcher: mus. Date: 2026-12-15. Scope: whether and how a `#sase`-tagged
Obsidian task in the Bob vault should mint a SASE task bead and auto-launch
an agent, with status visible in Obsidian and agent evidence linked back.

## Verdict

Yes, build it — but not as a new `bobs-org/bob-sase` repo, and not by
bolting auto-launch onto the existing human `TaskTriage` gate. Build it as a
small two-sided bridge that reuses the external-tracker mirror path on the
SASE side and a reconcile-safe field writer on the Bob side, behind an
explicit opt-in tag with a separate auto-launch tag. The new-repo instinct
is understandable and would be the wrong first step: it triples the
versioning surface before the identity, ownership, and launch-policy
contracts are settled. Start in-tree (`bob-cli` + `sase`), extract later if
the bridge stabilizes.

## What I actually verified

- Bob task-line anatomy (`docs/reference/vault-format.md` in
  `~/projects/github/bobs-org/bob-cli`): `- [?] #task <text> [fields...]
  ^block-id`. `#task` is the exact tracked-task token; lanes are checkbox
  symbols (`[ ]` Ready, `[*]` Next, `[/]` Pending/WIP, `[?]` Blocked
  derived, `[x]` Done, `[-]` Cancelled); Next/Pending are sticky and only an
  explicit gesture lowers them. Authored fields (`scheduled`, `due`,
  `priority`, `type`, `root`) are human-owned; `id`/`dependsOn` are derived
  projections that hand edits must not fight.
- `#sase` already has history in the vault: `grep #sase ~/bob` hits old
  done lines such as `- [x] #task Migrate #sase/reads xprompt workflow…`
  and `- [-] #task #sase chez_bd_ready should pick a bead…`. A bare `#sase`
  tag is therefore ambiguous with legacy usage. Any new trigger tag must be
  namespaced (proposal below).
- SASE bead mirroring (`docs/reference/work-units/bead-mirroring.md`,
  `src/sase/external_mirror/issues.py`): the `external_issue_mirror` AXE job
  (15-minute `external_mirror` lane) diffs each enabled project's tracker
  against beads on `external_ref` and creates explicitly `small`, `open`
  (never `ready`) beads, so a first pass never floods `TaskTriage`. Upstream
  close/reopen propagates with guard-skipped note-only cases (reference-only
  `bug:` ref, claimed/in-progress, unclosed descendants, already-matching,
  disappearances). `sase bead sync-external [--project P] [--dry-run]
  [--full]` runs the same pass manually.
- Triage → launch
  (`docs/reference/work-units/bead-triage.md#standalone-task-workflow`):
  `open → ready → in_progress → closed`. `sase bead ready` is
  dependency-aware; the 5-minute `bead_task_triage` scan is not (a blocked
  ready bead can still get a gate). Each ready bead needs its type's
  `triage.min_plus_ones` bar (`0` for `ci`/`feature`/`memory`, `1` for
  `bug`, `3` for `flake`) before a `TaskTriage` gate fires. The gate is
  **human-only**: Launch runs `sase bead work <id> --yes-to-all`, Close
  needs feedback, Snooze needs a wake time. There is no generic
  ready-bead auto-launch today; `sase bead work <id> --yes/--yes-to-all`
  is the direct-launch escape hatch.
- Bead create surface: `sase bead create -T 'task(<slug>)' -t … -w … -d …
  -z {xsmall,…,xlarge} [-x EXTERNAL_REF] [-R REF] [-f k=v]`; `-w/--reason`
  required; `-x` is the project-qualified mirror identity (e.g.
  `bug:sase#42`); `-b/-c` attach Patch context. `sase bead note <id> <text>`
  (`@<path>` snapshots bytes) and `sase artifact link add <src> <rel>
  <tgt> -w …` are the evidence primitives.

## Critique of the proposal as stated

1. "Certain types of tasks (tasks with a `#sase` tag?)" — direction right,
   spelling wrong. Bare `#sase` collides with legacy vault usage and says
   nothing about autonomy. Use a family: `#sase` (eligible, human-triaged)
   vs `#sase/auto` (eligible + auto-launch), with `#sase/no` as an escape.
   Tag hierarchy keeps Obsidian tag-pane grouping free.
2. "Using existing bug mirroring infrastructure" — right instinct, wrong
   layer to copy literally. The GitHub-issue mirror assumes a remote
   tracker with `state="all"` listing and `external_ref` shaped like
   `bug:proj#n`. The Bob vault is a local Markdown tree queried by `bob
   query` (Dataview DQL / Tasks v8). Reuse the *reconciliation pattern*
   (identity index → create-capped pass → transition planning →
   note-only guards) and the `external_ref` idempotency column, but write
   a new `bob` mirror source, not a GitHub-shaped adapter. Do not shoehorn
   vault lines into the `vcs_list_issues` seam.
3. "Update/create a task bead that triggers auto-launch of a sase agent…
   figure out how to make this work generically" — this is the load-bearing
   gap and the proposal understates it. Today auto-launch does not exist
   generically: the only path from `ready` to agent is a human answering a
   `TaskTriage` gate or a human running `sase bead work`. A generic
   mechanism is genuinely needed and genuinely risky (unattended spend,
   wrong-project launches, prompt-injection from vault text). It must be an
   explicit, allowlisted, auditable scheduler capability — not "ready means
   run" — or one compromised vault line becomes a standing agent budget.
4. "Immediately clear from looking at the bob task which sase agent picked
   up the work" — agreed, but it constrains the writer: the SASE→vault
   writeback must be a derived, reconcile-safe annotation (field + status
   tag), never a rewrite of the human's line. Bob's authored/derived split
   exists precisely to stop automation clobbering prose.
5. "Agents store evidence to that bead which triggers a link/rendering in
   the Obsidian task" — agreed with a correction: agents already must close
   task beads with verification evidence (`work_task_bead` macro
   instruction). The new work is the *mirror-back* step (bead note/artifact
   → vault annotation), not a new agent obligation. Making every worker
   learn vault syntax would leak Bob specifics across the SASE boundary;
   keep workers on beads, let the mirror render.

## What to build

### 1. Identity and trigger contract (both sides)

- Vault identity: `bob:<vault-relative-note>#^<block-id>`, stored in the
  bead's `external_ref`. Block IDs are the only stable per-task anchor
  (`^queue` in the anatomy example); note paths move (archive!), text
  edits constantly. If a task lacks a block ID, the bridge mints one
  (`bob task`-adjacent writer) before mirroring — never mirror on
  fuzzy text match.
- Trigger: `#sase` (mirror + human triage) and `#sase/auto` (mirror +
  auto-launch candidate). Both imply `#task`. `#sase/no` suppresses even
  when a parent note carriesistr `#sase` by inheritance.
- Type mapping: default new beads to `task(feature)` `small` `open` with
  `-w` citing the vault line; allow inline overrides `[sase-type:: bug]`
  / `[sase-size:: medium]` parsed from the trailing metadata run. Unknown
  values fall back to defaults with a `repair`-style marker, mirroring how
  `[type::]` handles invalid values.

### 2. SASE side: a `bob` mirror source + a generic auto-launch policy

- New mirror module beside `src/sase/external_mirror/issues.py`, reusing
  its budget/backoff/state-file patterns, listing via `bob query`
  (`--tasks` / DQL, JSON format) instead of `vcs_list_issues`. Creation cap
  and wall-clock budget per pass, same as the GitHub path (25 creates / 50
  notes precedent). `sync-external`-equivalent manual command for the vault
  (`sase bead sync-bob --dry-run`).
- Close/reopen propagation both directions with the existing guard set
  (claimed/in-progress/note-only etc.), plus one vault-specific guard:
  never mark a vault task Done from a bead close while the line still
  carries `#sase/auto` blockers (open `dependsOn`, future `scheduled`) —
  write the outcome as a note/annotation and let Bob's own Blocked
  derivation release it.
- Generic auto-launch done right: a per-project allowlist
  (`bob_bridge.auto_launch: {projects, max_size, tags}`) plus a new `bob`
  task type with `triage.min_plus_ones: 0` and an `auto_launch: true`
  attribute the scheduler honors by submitting `sase bead work <id>
  --yes-to-all` as a detached proc — the same command the human gate runs
  — with `dedupe_key` on the bead ID so retries are idempotent. Every
  auto-launch records who/what/when on the bead. Anything above the size
  cap or outside allowlisted projects falls back to the human `TaskTriage`
  gate. This closes the proposer's "generically" requirement without
  turning every `ready` bead into an unattended launch.

### 3. Vault side: derived writeback that is obvious and beautiful

- Machine-owned annotation only, appended to the trailing metadata run:
  `[sase:: sase-a1]` (bead), `[sase-agent:: NAME]` while running,
  `[sase-status:: triaged|working|done|failed]` — plus a status tag the
  eye catches at a glance: `#sase/working`, `#sase/done`, `#sase/failed`.
  Human text, lanes, and schedule fields are never rewritten; on conflict
  (human edited the line mid-run) the mirror appends a sub-bullet result
  line instead of touching the task line.
- Beauty: extend the existing `bob-task-tag-marks` CSS approach (which
  already collapses `#task` into a glyph) with status chips for the
  `#sase/*` tags, and ship one Dataview dashboard note (SASE queue: working
  / awaiting triage / recently done with bead links). Obsidian shows state;
  the vault file stays clean.
- Evidence rendering: on bead close, the mirror appends a compact result
  sub-bullet under the task line: `sase-a1 · done · <one-line summary> ·
  [evidence](artifact-ref)`. Full logs stay in `sase artifact` / bead
  notes; the vault carries a pointer, not a paste.

### 4. Do not build (yet)

- No new repo. A `bob-sase` repo today would version-lock two fast-moving
  contracts (vault format, bead wire) behind a third release cadence.
  Revisit extraction once the `external_ref` shape and writeback fields are
  stable for a quarter.
- No bidirectional full-task sync (all `#task` ↔ beads). Start trigger-only.
- No vault→bead description live-edit sync after creation; bead notes carry
  later context. No bead→vault prose edits beyond the derived annotation.
- No auto-launch for `large`/`xlarge`, no cross-project launches, no
  silent `ready→run` default. The default for `#sase` is human triage; only
  `#sase/auto` within caps runs unattended.

## Adjusted requirements (explicit deltas)

1. Trigger tags changed from `#sase` to the `#sase` / `#sase/auto` /
   `#sase/no` family (legacy-collision + autonomy-clarity reasons).
2. "Reuse bug mirroring" narrowed to reusing its reconciliation pattern
   and `external_ref` semantics via a new `bob` source; the GitHub listing
   seam is not reused.
3. "Auto-launch" split into a generic scheduler capability with
   project/size allowlists and idempotent `dedupe_key`, defaulting to human
   `TaskTriage` — not an implicit property of creating a bead.
4. "Evidence to the bead triggers Obsidian rendering" reassigned: workers
   keep writing beads; a mirror-back step renders into the vault. No new
   worker obligation.
5. "New repo" deferred: implement in-tree, extract only on stability.

## Recommended solution

Ship in three slices: (a) read-only mirror — `#sase` tasks appear as
`open` beads with vault-shaped `external_ref`, manual `sync` + dry-run,
no writeback; (b) writeback + dashboard — derived `[sase::*]` fields,
`#sase/*` status chips, result sub-bullets, Dataview queue note;
(c) gated auto-launch — `bob` task type + allowlisted scheduler
auto-launch for `#sase/auto` within size caps, every launch attributed on
the bead. Each slice is independently useful and independently killable,
which is the reliability property an unattended agent launcher must have.
