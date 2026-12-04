# Claim and section for an Agent Hijack zettel

**Date:** 2026-12-04
**Researcher:** grk
**Question:** What `claim` and `section` should the new `~/bob/sase_blog_zettel/` record for Agent Hijack carry?
**Task:** `~/bob/sase_blog.md` `^agent-hijack-record` — *Add "Agent Hijack" record to "turns" section of [[sase_blog_zettel]]!*

---

## Bottom line

The claim is not a recovery-panel tour, a reliability confession, or a vote to keep the feature. It is the durable thesis of one album record: a topic-sized piece of the SASE post, in Bryan's voice, shown as the blurb after the title in the generated album index.

Hijack's still-unsaid payload is the split no neighboring turn zettel owns: **stopping the occupying process is a different act from giving up the numbered workspace.** Kill already releases the clone. Single-turn already says the runner dies. Fork already says a later launch can continue a named session. Hijack is the operator interrupt that does both halves in one gesture — the process dies, the clone stays, a successor turn inherits the work.

The album schema key is `turn` (label *🔁 Turn < Session < Clan < Tribe*). The task's "turns" is that chip, not a new value.

**Recommended `claim` value:**

```
Hijacking an agent ends the occupying turn and holds its numbered workspace, so the stalled process dies and the uncommitted work stays for a successor turn.
```

**Recommended `section` value:** `turn`

---

## What the `claim` field is for

The parent album (`sase_blog_zettel.md`) states the contract in its summary: *Topic-sized pieces of my SASE posts, one claim per record, in my own voice.* `claim` is a required free-text field and an index facet. The generated Records callout prints `Title — status · claim`, so the sentence is the blurb under the title, not a hidden YAML note.

bob-cli's glossary is the right lens. A **Record Note** (`glossary:Record Note`) is a durable item in an **Album Note**'s folder, with `type: "[[record]]"` and `parent` linking to the album. Schema-defined fields hold facts about the item; optional `## Notes` bullets hold dated observations. The album's generated index catalogs those facts. This zettel *is* such a record. The claim is the fact.

The 2026-11-12 drafting research (`lib/chat/sase_blog_drafting_in_records.md`) is stricter still: *one record per topic/claim, never one per outline section. The outline is explicitly unstable; claims are not. A section can draw on several records, and a record can feed one paragraph or nothing.* The manuscript (`sase_blog_contents.md`) still has `### 1.2 What is an "agent turn"?` as TODO. This record should be able to become one paragraph of that section, or to be dropped, without rewriting the album.

The November album-additions swarm distilled a capture test this record has to pass:

1. It is already a one-sentence claim (ideally in Bryan's words).
2. This post will actually use it.
3. No existing record owns that sentence.

Implications for the sentence:

- It has to stand after the title *Agent Hijack* without repeating it.
- One dense sentence, or two short ones, matches the December claims that already work in the index (gate 26 words, single-turn 34, turn/session/clan 28). Land in the 25–40 word band.
- Present tense, concrete mechanism, a so-what. Hedging, key chords, ledger fields, and the open FIX task belong in this report or in later `## Notes`, not in the album blurb.
- Do not steal *Agents Are Single-Turn*, *The Fork Macro*, *One Workspace Per Agent*, or *Delete Stuff*.

---

## What hijack actually is

Canonical definition, audited from `glossary:Agent Hijack` (depth 0) and checked against `docs/reference/agents/agent-sessions.md` (Hijack recovery) and `docs/reference/tui/agents-tab-modes.md` (Hijack recovery panel):

An Agent Hijack stops a session's occupying turn while retaining its numbered workspace claim, agent node, and recovery evidence. Ingress is `,k`, **h Hijack instead** in the kill confirmation, or `sase agent hijack NAME`. The occupant is the claim holder, else the newest in-flight turn, else the earliest waiter. The turn settles as `hijacked` and appears as **⏏ HIJACKED** in the Stopped bucket. Waiters stay parked while the workspace is held.

Immediate hijacks stop `RUNNING`/`STARTING`/`RETRYING` agent turns, running monitors that hold the numbered workspace, and `WAITING`/`QUEUED`/booting turns that hold a numbered workspace. Finalizing turns, staged-but-unadopted handoffs, executing gates, and settled monitors with a pending follow-up **latch**: the row shows pending, the owner keeps running, and the latch applies at the next safe boundary. That latch is real and worth a dated note. It is not the claim.

Resolution is exactly once, through `sase agent recover` / Enter on the row:

| Keep the work (same clone) | Release after a verified snapshot |
| --- | --- |
| Continue — same model, new turn | Restart — relaunch the stored prompt in a **fresh** workspace |
| Escalate / Switch — different model, same clone | Edit — Restart with a replacement prompt |
| Instruct — edit the continuation prompt first | Dismiss — retire the row, no successor |
| Re-run command — monitor only | |

Continue / Escalate / Instruct inherit goal, bead, repo obligations, commit-finalizer baseline, and autonomy. The successor is a new turn. Hijack never resumes the killed process. It is distinct from a kill, auto-restart, `sase agent hold`, `sase pipe`, and the `STALLED` wait label.

The original design research (`research:202611/agent_hijack_held_workspace_recovery/agent_hijack_held_workspace_recovery.md`) named the primitive in six words: **Stop the Turn, Keep the Work.** Every cleanup path in SASE had assumed that a dead process meant its claim could be released. Hijack is the exception that makes a stalled run's uncommitted diff a held asset instead of an accident of retention.

**Reader question:** What does a hijack stop, and what does it keep?

**Caption:** A hijack stops the occupying process and holds the numbered workspace until a successor continues in that clone or a snapshot-backed restart or dismiss releases it.

```mermaid
---
title: "What does a hijack stop, and what does it keep?"
accTitle: "Agent hijack stops the process and holds the workspace"
accDescr: "A hijack stops the occupying process and holds the numbered workspace until a successor continues in that clone or a snapshot-backed restart or dismiss releases it."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TD
  OCC["`**Occupying turn**<br/>Live process holds the clone`"]
  STOP["`**Hijack**<br/>Stop the process, pin the claim`"]
  HELD["`**HIJACKED**<br/>Workspace still held`"]
  Q{{"`**Keep the work?**`"}}
  KEEP["`**Continue or Escalate**<br/>New turn in the same clone`"]
  SNAP["`**Restart or Dismiss**<br/>Snapshot, then release`"]
  OCC ==> STOP
  STOP ==> HELD
  HELD ==> Q
  Q -->|Yes| KEEP
  Q -->|No| SNAP
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class OCC,STOP focus
  class Q decision
  class HELD,KEEP,SNAP outcome
```

Rendered size: 525.4 × 676 px; fit scale 100%. Mermaid CLI 12.0.0, PDF-mirroring config.

![What a hijack stops, and what it keeps](figure.png)

---

## Why `turn`, and why not the other chips

The album's required `section` values are a closed choice list. `walk_by: section` and `index_group_by: section` mean the new record will sit in `tracks/section/turn.md` on the next `bob albums sync`. The schema key is `turn`, not `turns`. Capture as `section: turn`.

| Candidate | Why it loses |
| --- | --- |
| **`turn` (recommended)** | Hijack is a turn-lifecycle settlement (`outcome: hijacked`) on a session member. It is the human interrupt in the same transcript metaphor the glossary already uses: agent turn = assistant, monitor = tool result, gate = human move, hijack = human taking the slot back. Contents §1.2 is the manuscript hole. The task names this chip. |
| `gate` | Original design research rejected modelling hijack as a gate turn: it would force session promotion on Restart and Dismiss, and Edit is not an argv command. *A Gate Never Blocks an Agent* already owns "the host owns the wait." Hijack is the cousin on the workspace axis, not a second gate record. |
| `project` | *One Workspace Per Agent* already owns isolation. Hijack *uses* the numbered clone as the asset it holds. The user-facing idea is the occupying turn, not VCS layout. |
| `not_ready` | November's album-additions consolidation parked hijack here as a limitation bullet inside *A Prototype Gone Wild* ("broken hijack and remote machines") because `^fix-agent-hijacking` was the top open FIX. That is still an honest note. It is a different sentence from "what hijack is." Bryan's 2026-12-04 task puts the record in turns. |
| `future` | *Delete Stuff* already owns "I should probably delete a bunch of features like agent hijacking before implementing anything new." Keep that record. Do not make the definitional zettel a deletion vote. |
| `how_i_use_sase` | A usage anecdote (`,k` on a wedged Opus run, escalate to `@xlarge`) can live as a dated note. The claim itself is a primitive, not a workflow diary. |
| `macros` | Fork is the prompt-language attach. Hijack is the operator interrupt. They pair; they do not share a section. |
| `the_agent_cli` | Auto-retry already owns predictable provider failures. Hijack is a human settlement, not a CLI-vendor retry. |

`turn` currently holds seven seeds. Adding an eighth is dense, but every one of those seven owns a different sentence (see neighbors below). Empty-chip filling is not the test. Sentence uniqueness is.

---

## Neighbors: the sentence that is still free

Turn-section claims today:

| Record | Words | Sentence it owns |
| --- | ---: | --- |
| *Agents Are Single-Turn* | 34 | A run is one provider turn; longer work is a mechanical handoff. |
| *Finalizers* | 25 | The agent walks through host-owned doors that end the turn. |
| *The Fork Macro* | 45 | A launch can continue a named session/turn. |
| *Turn, Session, Clan, Tribe* | 28 | The vocabulary for agents that other agents run. |
| *Subagents Are Not Enough* | 16 | Coordination and visualization needs that subagents cannot fill. |
| *Multi-provider Swarms* | 32 | Frontier models from competing labs on one task. |
| *Implemented Before the Codex App* | 29 | The Agents tab's resemblance to, and difference from, Codex. |

Related claims outside `turn`:

- *A Gate Never Blocks an Agent* (`gate`, 26): creating a gate ends the turn so a human checkpoint never holds a live model or a runner slot.
- *One Workspace Per Agent* (`project`, 41): every agent gets its own clone.
- *Delete Stuff* (`future`, 15): maybe delete hijacking before building more.
- *Agent Archive* (`future`): restore any agent that has committed, including other users' runs.

The free sentence is the **custody split**. Single-turn says the runner dies. One-workspace says the clone is the unit of isolation. Fork says a later launch can reattach. None of them say: *I can make the runner die and keep the clone.* Gate is the parallel on a different axis (don't hold a *runner slot* for a human wait). Hijack is: don't let a stalled *process* take the *workspace* with it.

That also fits the governing decisions, audited at depth 0:

- `decisions:single-turn-agents` — continuation is a successor, never the same process resuming.
- `decisions:handoffs-end-through-host-completion` — the hijacked turn settles; the successor is host-adopted.
- `decisions:host-owned-completion` — recovery launches a new turn through the host, not a revived runner.
- `decisions:gates-never-block` — same no-blocking principle; hijack is not a gate.

There is still no dedicated hijack decision record. The glossary strand is the canonical definition. The claim should speak glossary English (*occupying turn*, *numbered workspace*, *successor turn*), not epic-phase English (`done.json`, `hijacked_at`, force bound).

---

## Voice: match the gate and single-turn blurbs

The album asks for Bryan's own voice. For mechanism records in `turn` and `gate`, that voice is a product sentence: present tense, a comma or semicolon, a mechanism, and a consequence. First person is for memoir records (*Delete Stuff*, *Skills should be Procedural Memories*, *I'm Out of Tokens*).

The two blurbs this one should sit next to:

- Gate: *Creating a gate ends the agent's turn; the host owns the wait, so a human checkpoint never holds a live model or a runner slot hostage.*
- Single-turn: *A SASE agent run is exactly one provider turn; anything longer — waiting, monitoring, planning, asking me a question — is a mechanical handoff to a new turn, never an agent promising to resume.*

Hijack in that register:

*Hijacking an agent ends the occupying turn and holds its numbered workspace, so the stalled process dies and the uncommitted work stays for a successor turn.*

- 26 words, one sentence, comma-split the way the gate claim uses a semicolon then a *so*.
- After the title *Agent Hijack*, the new information is the split (ends the turn **and** holds the workspace) and the so-what (process dies, work stays, successor is a new turn).
- "Occupying turn" and "numbered workspace" are glossary words the turn section already teaches.
- "Successor turn" reuses single-turn's vocabulary instead of inventing "resume."
- Leaves `,k`, the latch, Escalate-never-downgrades, the 14-day hold TTL, and the open FIX out of the blurb.

---

## The honesty problem, and why it is not this claim

Three prior sources argued *against* a brag-shaped hijack zettel. They are still right about honesty, and they own different sentences.

1. **November album-additions** (`research:202611/sase_blog_zettel_album_additions/sase_blog_zettel_album_additions.md`) ranked Agent Hijack as a Tier B candidate, section `turn` *or* `not_ready`: great UX story (freeze at a safe boundary, keep the workspace, continue on a stronger model), but `^fix-agent-hijacking` was the top open FIX, so the launch post should treat it as a limitation bullet inside *A Prototype Gone Wild*, not a brag.
2. **Round 2** (`research:202612/sase_blog_zettel_album_round2/`): mus wanted a note inside *Delete Stuff*; the prior grk report called "agent hijack as a brag" a reject because *Delete Stuff* already says delete it; cld noted the irony that 11-15 to 11-17 alone landed 41 hijack commits, 18 of them features, while the future-work zettel still says cut it.
3. **Live tasks.** `sase.md` `^fix-agent-hijacking` is still open, P1, scheduled 2026-12-08, rotten-logged. `^fix-hijack-provider-disabled` closed 2026-12-04 — Bryan is using Escalate *today*. CHANGELOG shows the beta flag retired and end-to-end coverage landed. The feature is shipped, used, and still sharp-edged.

The 2026-12-04 task `^agent-hijack-record` is new evidence that overrides the "don't mint the record" advice. It does not override the "don't brag that it is polished" advice. The way to honor both:

- This record states the primitive (what hijack *is*).
- *Delete Stuff* keeps the complexity-cost judgment (maybe cut it).
- *A Prototype Gone Wild*, if captured, can still list hijack among the sharp edges.
- Dated `## Notes` on this record can carry: pending latch, the open FIX, `,k` / kill-dialog ingress, and the Continue-vs-Restart workspace split.

One album, three sentences, no collision.

---

## Rejected claim shapes

These fail one of the constraints above.

**Title echo.** *SASE has agent hijack.* The index would read the title twice.

**Panel dump.** *Enter opens a chooser: Escalate, Continue, Instruct, Restart, Edit, View, Shell, Dismiss.* True, and unusable as a blog blurb. The figure already carries the keep-vs-release split.

**Key-chord flex.** *`,k` hijacks the occupant.* Ingress is a note, not the thesis.

**Reliability hedge.** *Hijack is the right idea and it is still buggy.* That is two claims. The second is *Delete Stuff* plus the open FIX.

**Kill contrast as the whole sentence.** *Killing a stalled agent throws away the workspace; hijacking keeps it.* The album's better blurbs state the mechanism in the affirmative and let the so-what land. Gate does not open with "waiting is bad."

**Escalate-as-definition.** *Hijack lets me continue a stuck run on a bigger model.* Escalate is the headline recovery action from the 2026-11-02 research. It is one branch of keep-the-work, not the primitive.

**Latch tour.** *Finalizing turns latch until a safe boundary.* Essential for docs. Too sharp for the index blurb.

**First-person origin.** *Sometimes an agent is stuck in a workspace I still want.* Fine as a later `## Notes` lead; weaker as the blurb next to single-turn and gate.

**Fork steal.** *Hijack continues a session in the same workspace.* Fork already owns "continue a named session/turn." Hijack's new fact is the stop-and-hold, not the continue.

**Resume.** *Hijack resumes the agent with a better model.* Glossary: it never resumes the killed process. "Successor turn" is the word.

---

## Runners-up

If the recommended sentence feels too cool, these keep the same facts in a slightly different register.

**Recovery verbs in the blurb (32 words):**

```
Hijacking an agent ends the occupying turn and holds its numbered workspace, so a stalled run can die while the uncommitted work stays for a successor that continues, escalates, or starts over.
```

Use this if Wave drafting will not give the record a body paragraph. It spends the extra five words on the menu the figure already shows.

**Colon, original-research pith (28 words):**

```
Stop the occupying turn, keep the numbered workspace: a hijack pins the clone until a successor continues or escalates in place, or starts over from a recovery snapshot.
```

Punchy, and it slightly overclaims "in place" for Restart (fresh workspace after snapshot). The recommended sentence lets "successor turn" cover Continue/Escalate and leaves Restart to the body.

**Two-sentence, gate-parallel (34 words):**

```
Hijacking an agent ends the occupying turn and holds its numbered workspace. A successor turn continues or escalates in that clone, or a snapshot-backed restart or dismiss releases it.
```

More complete, and it puts Dismiss in the blurb. The index gets noisier. Prefer one sentence.

---

## Why the recommended sentence

*Hijacking an agent ends the occupying turn and holds its numbered workspace, so the stalled process dies and the uncommitted work stays for a successor turn.*

- **26 words**, one sentence, comma then *so*, in the same band as gate (26) and turn/session/clan (28).
- After the title, the new information is the and-split (end the turn **and** hold the workspace) and the so-what (process dies, work stays, next step is a successor turn).
- True of HEAD: Continue/Escalate inherit the held clone; Restart/Dismiss snapshot then release; the successor is always a new turn; the killed process never comes back.
- Leaves skills of ingress, latch, escalation policy, TTL, the open FIX, and the deletion vote to the records and notes that own them.
- Can become the opening of §1.2, or a single supporting sentence under single-turn, without forcing the outline.
- Passes the capture test: already a claim, this post has a hole for it, no existing record owns that sentence.

YAML for the record (quoted because of the comma):

```yaml
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "Agent Hijack"
status: seed
claim: "Hijacking an agent ends the occupying turn and holds its numbered workspace, so the stalled process dies and the uncommitted work stays for a successor turn."
section: turn
```

Suggested first `## Notes` bullets, not for the claim field:

- Pending latch at finalizer / handoff / executing-gate / pending-monitor-follow-up boundaries; Cancel hijack / Hijack now after the force bound.
- Keep-the-work (Continue, Escalate, Instruct) stays in the held clone; Restart and Edit snapshot, then relaunch in a fresh workspace; Dismiss snapshots and releases.
- Open FIX: `sase.md` `^fix-agent-hijacking`. Closed the same week: `^fix-hijack-provider-disabled`.
- *Delete Stuff* still argues for cutting the feature. This record states the primitive; that one states the cost.

---

## Sources

- Task and album: `~/bob/sase_blog.md` `^agent-hijack-record`; `~/bob/sase_blog_zettel.md` schema (`section` values, `walk_by: section`); neighbors listed above; `~/bob/sase_blog_contents.md` §1.2; `~/bob/sase.md` `^fix-agent-hijacking`.
- Record-note contract: bob-cli `glossary:Record Note`, `glossary:Album Note`, `glossary:Album Track`, `glossary:Record Card` (project `bob-cli`, depth 1); `docs/records.md` in the opened bob-cli checkout.
- Drafting rule: `~/bob/lib/chat/sase_blog_drafting_in_records.md` (one record per claim; outline is unstable).
- Hijack definition (audited): `glossary:Agent Hijack`, `glossary:Sase Turn`, `glossary:Agent Turn`, `glossary:Sase Agent Session`, `glossary:Sase Workspace`, `glossary:Sase Monitor`, `glossary:Gate Turn` (depth 0).
- Governing decisions (audited, depth 0): `decisions:single-turn-agents`, `decisions:handoffs-end-through-host-completion`, `decisions:host-owned-completion`, `decisions:gates-never-block`.
- HEAD docs: `docs/reference/agents/agent-sessions.md` (Hijack recovery), `docs/reference/tui/agents-tab-modes.md` (Hijack recovery panel), `docs/reference/config/agents.md` (`agent_hijack`), `docs/reference/agents/workspaces.md` (held claims).
- Prior research (audited): `research:202611/agent_hijack_held_workspace_recovery/agent_hijack_held_workspace_recovery.md`; `research:202611/sase_blog_zettel_album_additions/sase_blog_zettel_album_additions.md`; `research:202612/sase_blog_zettel_album_round2/sase_blog_zettel_album_round2.md`; claim-field quality bar from `research:202612/glossary_decisions_webs_zettel_claim/glossary_decisions_webs_zettel_claim__grk.md`.

Library check: 0 of 0 new URL candidates. *Beyond the Agent Harness* is already in the library (queued, parent `sase_blog`); this claim does not depend on it.

---

## Recommended claim and section

**Section:** `turn` (🔁 Turn < Session < Clan < Tribe)

**Claim:**

```
Hijacking an agent ends the occupying turn and holds its numbered workspace, so the stalled process dies and the uncommitted work stays for a successor turn.
```
