# Agent Hijack zettel: consolidated claim and section recommendation

> **Research query:** What is the best possible claim (one or two sentences, or three or
> four, by best judgement) and section for the new `~/bob/sase_blog_zettel/` Agent Hijack
> record note planned by the `^agent-hijack-record` task in `~/bob/sase_blog.md`, read
> against bob-cli's "record note" glossary strand, ending with a recommended claim and
> section?

![Agent Hijack infographic: hijack ends the occupying turn while the workspace stays held, the next turn can be Continue, Instruct, or Escalate/Switch, the record goes in section turn, and Delete Stuff must be resolved before Ready](agent_hijack_record_claim_infographic.png)

## Bottom line

**Section:** `turn` — the album schema key whose label is **🔁 Turn < Session < Clan <
Tribe**. [All five researchers independently converged
here](#what-the-swarm-unanimously-agreed-on), and the task line already names it
("turns" is that chip, not a new value). Capture as `section: turn` (singular).

**Recommended claim (2 sentences, ~61 words):**

> Stopping an agent and giving up its work should be two different buttons. A hijack
> ends the session's occupying turn but keeps its workspace — the half-finished diff and
> its place in the session — so I choose who takes the next turn: the same model, the
> same model with a nudge, or a smarter one, even from another lab.

[Why this wording won](#where-the-reports-disagreed-and-how-i-resolved-it), [the
strongest alternates](#alternates-if-the-register-feels-off), and [the one hygiene
catch](#the-delete-stuff-tension) (`delete_stuff`) follow.

## What the swarm unanimously agreed on

Despite working independently, all five reports converged on every structural question:

1. **Section is `turn`.** Hijack is defined entirely in turn/session vocabulary: it
   stops the *occupying turn*, settles it as `hijacked`, latches at turn boundaries
   (finalizing turns, staged handoffs, executing gates), and its keep-the-work recovery
   launches the *next turn of the same session*. gem resolved Bryan's own 2026-12-04
   highlight annotation ("the_agent_clis? This might be ready now.") in favor of `turn`:
   hijack wraps no CLI capability (SASE never pauses or resumes a provider process), and
   placing it in `the_agent_cli` (outline §1.2) would force forward references to turns,
   sessions, and finalizers that §1.4 hasn't introduced yet. `gate`, `project`,
   `not_ready`, and `future` were each considered and rejected across the reports —
   notably, the original 2026-11-02 design research itself rejected modeling hijack as a
   gate turn.
2. **The free sentence is the custody split.** Among the seven existing `turn` records,
   *Agents Are Single-Turn* owns "the runner dies," *The Fork Macro* owns "a later
   launch can continue a session," *Finalizers* owns "the doors that end a turn," and
   *One Workspace Per Agent* (in `project`) owns isolation. None says: *I can make the
   process die and keep the work.* That separation — stop the turn ≠ give up the
   workspace — is the record's unowned thesis, and it answers the question *Agents Are
   Single-Turn* plants in the reader: what happens when a turn goes off the rails 40
   minutes in?
3. **The claim is the blurb.** `index_facets: [status, claim]` renders the claim after
   the title in the album's `[!records]` index, record cards, Base views, and the
   generated track pages' `[!quote] Claim` callout. It must stand alone as a dek. And
   because "Agent Hijack" sorts alphabetically first in the section (before "Agents Are
   Single-Turn"), it is the *first* blurb readers meet there — it cannot lean on a
   neighbor having introduced single-turn semantics (gem).
4. **Mechanics stay out of the claim.** Keybindings (`,k`), the recovery-menu inventory,
   the latch boundary list, snapshot TTLs, exit codes, and reliability hedges all belong
   in [dated `## Notes` bullets](#suggested-dated-notes-bullets-for-the-record) (the
   album sets `dated_notes: true`), per bob-cli's record-note contract: schema fields
   hold the fact, notes hold observations.
5. **No overclaiming.** Never say "pause and resume" (the killed process never comes
   back; the successor is a new turn), never promise losslessness or reliability
   (`~/bob/sase.md ^fix-agent-hijacking` is still open, P1, scheduled 2026-12-08), and
   don't claim bulk/remote/home-mode hijacks (open beads `sase-1t7`–`sase-1ta`).

## Where the reports disagreed and how I resolved it

### The five candidate claims

The five recommended claims split on register and length:

| Report | Shape | Distinctive angle |
| --- | --- | --- |
| cdx | 3 sentences, cautious | Preserve the user's recovery *choices*; explicit about snapshot-gated restart/dismiss |
| cld | 2 sentences, voice-first | Headless agents have no Esc key; "I choose who takes the next turn … even from another lab" |
| grk | 1 sentence, index-register | "Ends the occupying turn and holds its numbered workspace, so … the work stays for a successor turn" |
| mus | 2 sentences, mechanism+menu | Put `,k` and the exactly-once resolution contract in the claim |
| gem | 3 sentences, complete | Separation thesis up front; includes the safe-boundary latch and the snapshot branch |

### Resolutions

- **Length: two sentences.** One sentence (grk) is the cleanest index entry but drops
  the payoff that makes this a *blog* claim rather than a glossary line — choosing the
  successor, including cross-lab. Three sentences (cdx, gem) spend blurb space on the
  latch and the snapshot-release branch, which four of five reports judged
  notes-material: the latch is an edge case, and restart/dismiss is what kill already
  gave you. Two sentences is also the modal choice and matches the album's multi-beat
  precedents (*Glossary and Decisions Memory Webs* at 414 chars).
- **Open with the principle, not the panel.** gem's "separates stopping an agent from
  giving up its work" and cld's runner-up "two different buttons" state the same thesis;
  "buttons" is the more Bryan-voiced of the two and stays affirmative (grk's point that
  the gate blurb doesn't open by complaining). cld's main headless/no-Esc opener is the
  best *prose* framing but is better spent as the draft paragraph's lead-in — as a blurb
  read cold it takes 20 words to reach the mechanism.
- **Keep first person.** grk argued mechanism records use third-person product
  sentences, but the album summary is "one claim per record, **in my own voice**," and
  first person appears across existing claims (including *Agents Are Single-Turn*'s
  "asking me a question"). "I choose who takes the next turn" also encodes that recovery
  is the operator's move — the human's turn in the glossary's transcript metaphor.
- **Keep the cross-lab payoff.** cld and gem both verified it: Escalate climbs
  `escalation_ladder` (`@large` → `@xlarge`) and becomes Switch at the top rung, picking
  the first alias candidate from a different provider/model; the default `@xlarge` pool
  spans Claude, Codex, and Grok. "Even from another lab" states it as a possibility, not
  a guarantee, and it is the meta-harness punchline no single-vendor CLI's `/model` can
  match. cdx's restraint ("different model") underplays a verified, load-bearing
  differentiator.
- **Drop mus's keybinding and backticks.** The `,k` mnemonic ("kill, keep") is a great
  dated note; four of five reports kept ingress out of the thesis, and a plain-prose
  single line renders cleanly across YAML, the index callout, track quotes, and Base.

### Accuracy check of the final wording

Accuracy check on the final wording against `glossary:agent-hijack` and
`docs/reference/agents/agent-sessions.md`: "ends the session's occupying turn" ✓;
"keeps its workspace" ✓ (retains the numbered workspace claim, agent node, and recovery
evidence); "half-finished diff" ✓ (uncommitted work held); "its place in the session" ✓
(waiters stay parked and follow the successor; goal, bead claim, and commit baseline are
inherited); "who takes the next turn" ✓ (Continue / Instruct / Escalate–Switch launch a
successor turn; nothing resumes); "even from another lab" ✓ (Switch semantics above). No
reliability, state-coverage, or losslessness promises.

## Alternates if the register feels off

1. **grk's one-liner** — the most section-native, if the index should stay terse:
   > Hijacking an agent ends the occupying turn and holds its numbered workspace, so the
   > stalled process dies and the uncommitted work stays for a successor turn.
2. **cld's problem-first** — if the blurb should teach why SASE needs this:
   > A SASE agent runs headless, so there's no Esc key to hit when one stalls, and
   > killing it gives up the work along with the process. A hijack stops the turn but
   > keeps the work — its workspace, half-finished diff, and place in the session — so I
   > choose who takes the next turn: the same model, the same model with a hint, or a
   > smarter one, even from another lab.
3. **gem's complete three-sentence** — if the latch and the snapshot branch belong in
   the blurb after all:
   > Agent hijacking separates stopping an agent from giving up its work. Unlike a kill,
   > SASE stops the session's occupying turn (or latches at the next safe boundary if it
   > is finalizing) while holding its workspace, uncommitted diff, and waiters. Then I
   > decide once: launch the next turn in that same workspace — on the same model, a
   > stronger one, a competing provider, or with a nudge — or snapshot the work and
   > start over.

## The Delete Stuff tension

The `delete_stuff` tension: resolve before Ready.

Verified today: `~/bob/sase_blog_zettel/delete_stuff.md` (`section: future`) still
claims *"I should probably delete a bunch of features like agent hijacking before
implementing anything new."* Shipped unchanged, the post would define hijack proudly in
§1.4 and volunteer it for deletion in Future Work. The swarm's two live options (cld):

1. Swap `delete_stuff`'s example for a feature the post doesn't defend elsewhere — the
   simplest fix.
2. Keep both and make the contradiction the point: hijack is the best recovery story
   *and* the most expensive keypress in SASE (gem measured ~31.3k non-test source lines
   and ~27.3k test lines across sase and sase-core; v1 shipped ~11k lines with zero
   successful production hijacks before the Nov 15–17 dependability overhaul). cld leans
   this way — the post is candid about complexity, and this is its most concrete
   exhibit, pairing naturally with *SASE Is Too Complex*.

Either way, keep the judgment out of the new record's claim; it stays single-argument.

## Suggested dated Notes bullets for the record

Suggested dated `## Notes` bullets for the record:

- Origin, in Bryan's words (Keep, 2026-10-30): "kill a running agent and then run a
  smarter agent in the same workspace to finish up the work when necessary."
- Ingress: `,k` ("kill, keep") on the Agents tab, or **h Hijack instead** in the kill
  dialog — discoverable at the moment you reach for `x`.
- Safe boundaries: finalizing turns, staged handoffs, executing gates, and settling
  monitors latch to **⏏ HIJACK PENDING · after \<boundary\>** instead of interrupting
  mid-commit; `-n` forces only after the 120s bound.
- Resolution is exactly once: keep-the-work (Continue / Instruct / Escalate–Switch)
  stays in the held clone; Restart / Edit / Dismiss verify a recovery snapshot first;
  held claims expire after 14 days.
- Pairs with *Auto-Retry Agent Failure* (predictable failures retry automatically;
  hijack covers the ones you can't predict) and *The Fork Macro* (the successor inherits
  the hijacked turn's transcript via fork by default).
- Honesty ledger as of 2026-12-04: `^fix-agent-hijacking` still open (scheduled
  2026-12-08); one real hijack on athena still `held`; escalation used in anger on Dec 3
  (`dcfe8c6e3b` fixed soft-disabled recovery targets the same morning). Reconcile with
  [*Delete Stuff*](#the-delete-stuff-tension) before promoting past Seed.

## Capture

cld dry-ran the record cleanly with `bob records new`; same shape with the final claim:

```bash
bob records new zettel 'Agent Hijack' \
  --set status=seed --set section=turn \
  --set claim="Stopping an agent and giving up its work should be two different buttons. A hijack ends the session's occupying turn but keeps its workspace — the half-finished diff and its place in the session — so I choose who takes the next turn: the same model, the same model with a nudge, or a smarter one, even from another lab."
```

Or capture from Bob with `Agent Hijack @sase_blog_zettel/`. Verified today: no
`agent_hijack.md` exists yet in the album folder, so the default stem is free.

## Corrections and verification notes

- grk located the manuscript hole at "§1.2 What is an 'agent turn'?"; the current
  `~/bob/sase_blog_contents.md` has the turn section at **§1.4 Turn < Session < Clan <
  Tribe** (still TODO), with §1.2 being Agent CLIs. The placement argument is unchanged.
- grk's report includes a rendered Mermaid figure (keep-vs-release decision flow); its
  assets (`figure.mmd/png/svg`) were moved alongside `agent_hijack_record_claim__grk.md`
  so the reference still resolves. The figure is a good candidate for the eventual draft
  section, not for the record note itself.
- cdx's external calibration (Microsoft human-AI interaction guidelines on easy
  correction/recovery; Anthropic on long-running-agent artifacts; LangGraph interrupts)
  supports the framing while warning against novelty claims: recoverable interruption
  exists elsewhere — SASE's specific contribution is the held-workspace custody split
  plus cross-provider succession, which is what the recommended claim states.

## Scope and sources

**Question as scoped by the lead:** Find the best possible `claim` (one to four
sentences) and `section` for the new `~/bob/sase_blog_zettel/` record note for Agent
Hijack — task `^agent-hijack-record` in `~/bob/sase_blog.md` ("Add 'Agent Hijack' record
to 'turns' section of [[sase_blog_zettel]]!"), read against bob-cli's `record-note`
glossary strand.

**Date:** 2026-12-04 · **Lead researcher**, consolidating five independent reports
(`__cdx`, `__cld`, `__grk`, `__mus`, `__gem`) plus my own verification against the vault,
both projects' memory, and SASE HEAD (`dc4887d32f`).

### Sources

- Task and album: `~/bob/sase_blog.md` `^agent-hijack-record`; `~/bob/sase_blog_zettel.md`
  (schema: required `status`/`claim`/`section`, 16 section keys, `walk_by: section`,
  `dated_notes: true`); `~/bob/sase_blog_zettel/delete_stuff.md`;
  `~/bob/sase_blog_contents.md` §1.4; `~/bob/sase.md` `^fix-agent-hijacking` (all
  re-verified directly today).
- Memory (audited reads): sase `glossary:hijack` (+ depth-1 terms), `roster:decisions`;
  bob-cli `glossary:record-note`.
- The five swarm reports in this directory, whose own source trails cover SASE docs
  (`docs/reference/agents/agent-sessions.md`, `agents-tab-modes.md`, `glossary.md`),
  `src/sase/default_config.yml` (escalation ladder, successor context), hijack
  code/tests, prior research (`agent_hijack_held_workspace_recovery`,
  `sase_blog_zettel_album_additions`, `sase_blog_zettel_album_round2`), hijack ledgers
  on apollo/athena, and the external sources named above.

## Recommended claim and section

**Section:** `turn` (🔁 Turn < Session < Clan < Tribe)

**Claim:**

> Stopping an agent and giving up its work should be two different buttons. A hijack
> ends the session's occupying turn but keeps its workspace — the half-finished diff and
> its place in the session — so I choose who takes the next turn: the same model, the
> same model with a nudge, or a smarter one, even from another lab.
