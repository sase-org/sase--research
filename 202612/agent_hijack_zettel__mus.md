# Agent Hijack — record-note claim and section (independent research)

> **Research query:** Best possible claim (1–4 sentences) and `section` for a new
> `~/bob/sase_blog_zettel/` record note for the `^agent-hijack-record` task in
> `~/bob/sase_blog.md` ("Add 'Agent Hijack' record to 'turns' section of
> `[[sase_blog_zettel]]!"), read against the bob-cli `record note` glossary strand.
> Prior peer reports in this swarm (`__cdx`, `__cld`, `__grk`, `__gem`) were not
> consulted.

**Date:** 2026-12-04 · **Researcher:** `mus` (independent swarm member)

## Scope and method

- Read the task line itself: `~/bob/sase_blog.md`, Next & In Progress,
  `- [*] #task Add "Agent Hijack" record to "turns" section of [[sase_blog_zettel]]!
  [created::2026-12-04] ^agent-hijack-record`.
- Read the album contract: `~/bob/sase_blog_zettel.md` (album note, `record:` block
  with required `claim` + `section`, 16-value `section:` enum, `walk_by: section`)
  and the generated section tracks under `~/bob/sase_blog_zettel/tracks/section/`.
- Read the bob-cli glossary strand `record-note` via audited read from the bob-cli
  checkout (`sase memory read glossary:record-note`): durable item in an album-note's
  folder, frontmatter `type: "[[record]]"` + `parent` linking the album,
  schema-defined fields hold facts, optional dated `## Notes`, generated index
  catalogs it, walk line maintained by `bob albums sync`.
- Read the SASE glossary strand `glossary:hijack` via audited read
  (`sase memory read glossary:hijack`): full hijack/latch/recover contract.
- Sampled existing record shape directly: `agents_are_single_turn.md`,
  `finalizers.md`, `a_gate_never_blocks_an_agent.md`, `subagents_are_not_enough.md`,
  `turn_session_clan_tribe.md`, `the_fork_macro.md`, plus `delete_stuff.md`
  (the only existing record that mentions hijacking).
- Grounded mechanics in this workspace at SASE HEAD:
  `docs/reference/cli/agent.md` (`sase agent hijack` / `recover`),
  `docs/reference/agents/agent-sessions.md` ("Hijack recovery"),
  `docs/reference/agents/workspaces.md` (held claims, 14-day TTL),
  `docs/reference/tui/agent-statuses.md` (HIJACKED / HIJACK PENDING),
  `docs/reference/tui/keymaps.md` (`,k` hijack), `src/sase/agents/cli_hijack.py`.

No files under `research/202612/` beyond a directory listing (to avoid overwrite)
were opened for this swarm's peers; only existence was checked.

## What a record note must be

From the bob-cli `record-note` strand and the `sase_blog_zettel` album definition:

- Location: a file in `~/bob/sase_blog_zettel/` (e.g. `agent_hijack.md` — verified
  absent on 2026-12-04).
- Frontmatter: `parent: "[[sase_blog_zettel]]"`, `type: "[[record]]"`,
  `title:`, `status:` (all 61 current zettels are `🌱 Seed`), `claim:` (required,
  one topic-sized assertion in Bryan's voice), `section:` (required, one of the
  16 enum values), `created:`.
- Body: one Bob-owned walk line (`‹ prev · ↑ index · next ›`); optional dated
  `## Notes` (the album sets `dated_notes: true`).
- The `claim` is the unit of value: a blog-usable hook, not a man page. Existing
  turn-section claims are short, declarative, and structural
  ("A SASE agent run is exactly one provider turn…", "Finalizers are like a guided
  'choose your own adventure'…", "A turn is one provider run, a session a
  sequential chain…").

## What Agent Hijack actually is (verified)

The glossary and docs agree on a tight contract:

- **Stop the turn, keep the claim.** `sase agent hijack NAME` (TUI `,k` on a member
  row, session container, or `sase agent hijack --explain` for a dry-run decision)
  stops the session's occupying turn — `RUNNING`/`STARTING`/`RETRYING` agent turns,
  running monitors (via the monitor adapter), and `WAITING`/`QUEUED`/booting turns
  that hold a numbered workspace — while retaining the numbered workspace claim,
  the Agents-tab node, and recovery evidence (diffs, snapshots, model details,
  recent tool context). Exit 0 = HIJACKED; 2 = refused, nothing changed.
- **Visible state.** The turn settles as `hijacked` and shows as
  **⏏ HIJACKED** in the Stopped bucket (`agent-statuses.md`). Waiters stay parked
  while the workspace is held. Held claims use `workspace.held_claim_ttl_days`
  (14 days default, measured from `hijacked_at`).
- **Latch, don't interrupt, at boundaries.** Finalizing turns
  (`provider_done`/`finalizing`/handoff, finalizer declaring/executing),
  staged-but-unadopted handoffs, executing gates, and settled monitors with a
  pending follow-up latch instead of stopping: **⏏ HIJACK PENDING · after \<boundary\>**.
  `‑c` cancels the latch, `‑n` forces it after the 120s bound (recovery then carries
  "effect uncertain — finalizer interrupted"). A latch mooted by clean completion
  reports `finished_first` and holds nothing.
- **Resolve exactly once, never resume.** `sase agent recover NAME` prints the
  recovery menu; keep-work actions (continue, escalate, rerun-for-monitors) relaunch
  in the held workspace, release actions (restart fresh workspace, dismiss) verify
  the snapshot first. Continue/escalate accept a full replacement prompt and an
  optional model override — same workspace, possibly different model. It never
  resumes the killed process; suppressed handoff payload is retained
  unreadably-by-default and labelled untrusted.
- **Distinct from its neighbours.** Not a kill (SIGTERM with no recovery menu),
  not auto-restart, not `sase agent hold` (reverse-wait admission), not `sase pipe`,
  not the `STALLED` wait label. Claimless waiters, gates awaiting a decision, clan
  containers, remote rows, and already-hijacked rows redirect or refuse with a code
  — never a generic toast.

In one line: hijack is SASE's operator preemption primitive — the thing that makes
"agents are single-turn" safe to operate, because any turn can be stopped without
losing its work.

## Section analysis

The task names the section ("turns"), and the album's controlled vocabulary confirms
the mapping: `section: turn` = "🔁 Turn < Session < Clan < Tribe". All 7 existing
siblings carry exactly `section: turn`. There is no real ambiguity, but I checked
the neighbours to be sure:

- `turn` (Turn < Session < Clan < Tribe) is about turn/session/clan/tribe identity
  and lifecycle — single-turn runs, finalizers that end turns, sessions vs. clans,
  fork/continue, swarms of provider runs. Hijack is a lifecycle operation on the
  occupying turn of a session. It belongs here.
- `gate` (🚦 Gates) is about human checkpoints that *don't* hold a live model
  ("A gate never blocks an agent" — creating a gate ends the turn; the host owns
  the wait). Hijack is the inverse direction: the human stops a live turn and the
  host holds the workspace. Citing that contrast in the post makes sense, but the
  record itself is not a gate.
- `automation` (⚙️ Services) and `tools` cover monitors/services and ToolRuns.
  Hijack *can* stop a monitor, but only as one case of stopping the workspace
  holder; the monitor-stop detail belongs in a `## Notes` bullet, not the section.
- `future` (🔮 Future Work) already mentions hijacking exactly once — in
  `delete_stuff` ("I should probably delete a bunch of features like agent
  hijacking before implementing anything new"). That record is about scope/complexity
  triage, not about what hijack is or why it matters. A `turn`-section mechanism
  record and a `future`-section deletion-candidate record can coexist; if Bryan
  later cuts hijack, the `turn` record is what gets cut. No conflict.

**Section recommendation: `turn`.** Exactly what the task says, and the mechanics
confirm it.

## Claim analysis

What the claim must do in this section:

1. Name the operation the section is missing. `agents_are_single_turn` owns
   "one provider run + mechanical handoff"; `finalizers` owns "doors that end the
   turn"; `turn_session_clan_tribe` owns the taxonomy; `the_fork_macro` owns
   continuation; none owns preemption/recovery. "Stop the turn, keep the
   workspace" is unowned.
2. Carry the two facts that make it SASE-specific rather than generic "kill -9":
   the workspace/node/evidence is retained and snapshotted, and recovery is a
   first-class menu (continue in place with same or different model / restart /
   dismiss) — stopping the work never means losing the work.
3. Sound like Bryan: first-person where he has skin in the game, concrete key
   (` ,k `) over abstraction, opinionated about operability. The `delete_stuff`
   tension ("should I even keep this?") is real but belongs in the post's
   connective tissue or a dated note — not inside the claim, which should state
   what hijack *is*.

Candidates considered and rejected:

- Pure-manual phrasing ("`sase agent hijack NAME` exits 0/2/3/1…") — reads like
  `docs/reference/cli/agent.md`, not a record claim; no sibling enumerates exit
  codes.
- Latch-first phrasing ("hijacks latch at finalizer boundaries…") — accurate and
  distinctive, but it is the edge case, not the hook. It fits as a dated
  `## Notes` bullet (finalizing turns latch to HIJACK PENDING; `-n` forces after
  120s) alongside the monitor-stop note.
- Kill-contrast phrasing ("hijack is not kill…") — useful disambiguation, but
  negative claims age badly as the index grows; the positive formulation
  ("stop the turn, keep the workspace") implies the contrast without spending the
  claim on it.
- Deletion framing ("hijack is the kind of feature I should probably delete…") —
  that is `delete_stuff`'s claim in `future`. Repeating it here wastes the one new
  slot in `turn` and confuses mechanism with triage.

Length judgement: two sentences. One sentence crams stop + keep + three recovery
options + the moral into an unreadable line; three-plus drifts into manual. Two
sentences — operation first, resolution + moral second — matches the longest
siblings (`agents_are_single_turn`, `model_alias_pools`) and stays blog-quotable.

## Recommended claim and section

**Section:** `turn` (🔁 Turn < Session < Clan < Tribe)

**Title:** `Agent Hijack` · **Stem:** `agent_hijack` · **Status:** `seed`

**Claim:**

> Any agent can be hijacked: `,k` stops its occupying turn but keeps its numbered workspace, its Agents-tab row, and a recovery snapshot. I then resolve it exactly once — continue in place (even with a different model), restart fresh, or dismiss — so stopping the work never means losing the work.

Frontmatter sketch for the implementer (not part of the claim):

```yaml
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "Agent Hijack"
status: seed
claim: "Any agent can be hijacked: `,k` stops its occupying turn but keeps its numbered workspace, its Agents-tab row, and a recovery snapshot. I then resolve it exactly once — continue in place (even with a different model), restart fresh, or dismiss — so stopping the work never means losing the work."
section: turn
```

Suggested dated `## Notes` bullets to attach (album has `dated_notes: true`):

- Finalizing turns, staged handoffs, and executing gates latch to ⏏ HIJACK PENDING
  instead of interrupting; `-n` forces after 120s with "effect uncertain".
- Also stops running monitors via the monitor adapter; waiters stay parked while
  the workspace is held (14-day held-claim TTL).
- Contrast line for the post: gates are the human checkpoint that never holds a
  live model; hijack is the human preemption that never loses the work — inverses
  of each other in the `turn`/`gate` sections.
