# Claim and Section for the "Agent Hijack" SASE Blog Zettel Record

> **Research query:** Recommend the best possible `claim` (one to four sentences, length left to judgment) and `section` for the new `Agent Hijack` record note planned for `~/bob/sase_blog_zettel/`, grounded in `~/bob/sase_blog.md` (`^agent-hijack-record`), `bob-cli`'s `record-note` glossary strand, the existing album, and SASE's shipped implementation.

## Bottom line

- **Recommended `section`:** `turn` (`🔁 Turn < Session < Clan < Tribe`) — confirming `^agent-hijack-record` and resolving your 2026-12-04 annotation (`the_agent_clis?`) in favor of `turn`.
- **Recommended `claim`** (3 sentences · 420 characters · 74 words):

```text
Agent hijacking separates stopping an agent from giving up its work. Unlike a kill, SASE stops the session's occupying turn (or latches at the next safe boundary if it is finalizing) while holding its workspace, uncommitted diff, and waiters. Then I decide once: launch the next turn in that same workspace — on the same model, a stronger one, a competing provider, or with a nudge — or snapshot the work and start over.
```

- **Key hygiene catch before drafting:** `~/bob/sase_blog_zettel/delete_stuff.md` (`section: future`, created 2026-11-29) still says `"I should probably delete a bunch of features like agent hijacking before implementing anything new."` Reconcile that tension (update `delete_stuff`, or explicitly frame hijack's ~31.3k non-test source lines as the deliberate trade-off between UX value and complexity), and verify `~/bob/sase.md ^fix-agent-hijacking` before promoting this zettel from `🌱 Seed` to `✅ Ready`.

---

## 1. Record-note contract and album calibration

From `bob-cli`'s `glossary:record-note` strand, `docs/records.md`, `~/bob/sase_blog_zettel.md`, and `~/bob/sase_blog_zettel.base`:

- **Schema & role:** A record note lives directly under `~/bob/sase_blog_zettel/` (`agent_hijack.md`) with `type: "[[record]]"`, `parent: "[[sase_blog_zettel]]"`, required `status` (`seed`), required scalar text `claim`, and required single-choice `section` (one of 16 declared keys). Facts and the thesis belong in schema fields; dated observations, war stories, keybindings, and evidence belong in `## Notes` (`dated_notes: true`).
- **Editorial contract:** The album's own summary is *"Topic-sized pieces of my SASE posts, one claim per record, in my own voice."*
- **Every surface where `claim` renders:**
  1. Inline in `~/bob/sase_blog_zettel.md`'s `[!records]` callout (`index_facets: [status, claim]`): `[[sase_blog_zettel/agent_hijack|Agent Hijack]] — 🌱 Seed · <claim>`.
  2. In Obsidian Record Cards and `~/bob/sase_blog_zettel.base` (`📇 All Zettels` and `🧭 By section` table views).
  3. Automatically promoted into a `[!quote] Claim` callout beneath each record's H2 in generated Album Track pages (`sase_blog_zettel/tracks/section/<key>.md` and `tracks/status/seed.md`), because `claim` is the first non-`suggest` scalar text field whose album-wide maximum exceeds 80 characters.
- **Formatting hygiene:** Keep `claim` on one plain-text line with no embedded double quotes, backticks, markdown emphasis, keybindings (`,k`, `⏎⏎`), CLI flags, file paths, or volatile counts. Bob escapes active Markdown in index facets, so plain prose renders cleanly across YAML, the index, tracks, and Base tables.
- **Walk order & adjacency:** Both `walk_by: section` and `index_group_by: section` order sections in declared YAML order and records alphabetically by `title_order` within each section. Because `"agent hijack"` sorts before both `"agents are single-turn"` (`' '` < `'s'`) and `"auto-retry agent failure"` (`'g'` < `'u'`), **`Agent Hijack` will sit first in either section**. The claim therefore needs to stand on its own without assuming a preceding neighbor already introduced single-turn semantics.
- **Length calibration across all 61 existing records** (measured 2026-12-04):
  - Min: 41 chars (8 words) · Median: 179 chars (28 words) · Mean: 185 chars (30 words) · p90: 302 chars · Max: 619 chars (109 words).
  - Recent multi-beat records that introduce a non-obvious mechanism plus its payoff sit comfortably in the ~400-char range — notably `Glossary and Decisions Memory Webs` (**414 chars / 71 words / 3 sentences**) and `Tree Shaker Not a Jelly Maker` (**401 chars / 77 words**). Single-invariant records (like `Agents Are Single-Turn` at **193 chars / 34 words**) take 1 sentence. Agent Hijack introduces a separation principle, a custody/latch mechanism, and a multi-option recovery contract — earning 2–3 sentences (~340–420 chars), with a tighter 1–2 sentence fallback below if you want to stay closer to the album median.

---

## 2. Section analysis: `turn` vs `the_agent_cli` (and other candidates)

Two signals from your vault on 2026-12-04 put two sections in play:
1. `~/bob/sase_blog.md` (`^agent-hijack-record`, created 2026-12-04): *"Add 'Agent Hijack' record to 'turns' section of `[[sase_blog_zettel]]`!"*
2. `~/bob/ref/chat/sase_blog_zettel_album_additions.md` (`^h-e84fe0345416`, synced 2026-12-04): highlight on *Agent Hijack* with comment *"the_agent_clis? This might be ready now."*

### Head-to-head: `turn` vs `the_agent_cli`

| Dimension | `turn` (`🔁 Turn < Session < Clan < Tribe`) | `the_agent_cli` (`🤖 Agent CLIs`) |
| --- | --- | --- |
| **Why the feature exists** | Only necessary *because* SASE agents are headless single-turn runs in pooled workspaces (unlike an interactive CLI where you press `Esc` and keep typing). | Model escalation (`@large` → `@xlarge`) and cross-provider switching (`Switch`) are the headline *user payoff* and pair loosely with `Auto-Retry Agent Failure`. |
| **How it actually works** | Purely SASE's turn/session control plane: resolves the session's occupying turn (agent turn, running monitor, or claim-holding waiter), latches across finalizing turns / staged handoffs / executing gates, preserves `%wait`ers, and spawns the **next turn in the same session** via `#fork`. Works *without* CLI cooperation. | Does **not** wrap a CLI capability — SASE explicitly never pauses or resumes a provider CLI process (`glossary:agent-hijack`, `decisions:single-turn-agents`). Existing `the_agent_cli` records are all about operating the wrapped CLIs themselves (installs/updates, usage limits, deterministic auto-retry, model-agnosticism). |
| **Position in the album outline** | Section 6 — **after** `macros` (model alias pools already introduced) and `the_agent_cli` (multiple CLIs already introduced). Every concept hijack depends on is either already established or right next door. | Section 4 — **before** `memory` and **before** `turn`. Explaining "stop an occupying turn, latch across a finalizer, and launch the next turn in the same session" before the reader knows what a turn, session, or finalizer is creates premature forward-references. |
| **Direct neighbors** | `Agents Are Single-Turn`, `Finalizers` (the exact boundary hijack latches across), `The Fork Macro` (the exact default continuation context), `Turn, Session, Clan, Tribe`, `Implemented Before the Codex App` (the Agents-tab UI where `⏏ HIJACKED` lives), `Multi-provider Swarms` (the parallel counterpart to hijack's sequential cross-lab switch). | `Auto-Retry Agent Failure` (automatic retry of predictable errors vs manual intervention for stalls), `Installs and Updates`, `Usage Limits and API Costs`, `Microsoft CEO thinks model-agnostic architecture is good`. |
| **Section balance** | Currently 7 records → becomes 8 (second-largest after `future`'s 9). | Currently 4 records → becomes 5. |

**Verdict: `turn` wins decisively.** Section balance is the only point where `the_agent_cli` leads; on architectural identity, reading order, and neighbor cohesion, `turn` is where Agent Hijack actually lives. In the `turn` section, Agent Hijack directly answers the first skeptical question a reader forms after reading `Agents Are Single-Turn`: *"If agents are non-interactive single-turn runs, what happens when one stalls 40 minutes in? Do I just kill it and lose the diff?"* Meanwhile, the cross-provider `Switch` payoff naturally echoes `macros` (`Model Alias Pools`) and `the_agent_cli` (model-agnostic architecture) without needing to live in `the_agent_cli`.

### Other sections considered and ruled out

- **`project` (`💾 VCS`, 4 records):** Workspace custody and snapshot-verified release (`one_workspace_per_agent`, `host_owned_completion`) are load-bearing *mechanisms* underneath hijack, not its user-facing concept. VCS can cross-reference hijack as a payoff of isolated workspaces and recovery snapshots.
- **`gate` (`🚦 Gates`, 2 records):** The original design research (`ref/chat/agent_hijack_held_workspace_recovery.md`, 2026-11-02) explicitly rejected modeling hijack as a gate turn. A gate is agent-initiated when work must pause for a decision; a hijack is user-initiated intervention on an occupying turn, and gates awaiting a decision actually redirect *away* from hijack to gate review.
- **`not_ready` (`🛑 Why SASE is still NOT ready?`, 3 records) / `future` (`🔮 Future Work`, 9 records):** The November 25 swarm parked hijack as a limitation bullet only because `^fix-agent-hijacking` was still unverified and v1 had never worked in production. Since then, epic `sase-1t2` overhauled dependability (Nov 15–17), you actively used hijack escalation on Dec 3 and fixed the soft-disabled target bug (`dcfe8c6e3b`), and you explicitly concluded *"This might be ready now."* Keeping the record in `turn` honors what the feature *is*, while its engineering cost (~31.3k source lines) can stay honest in `## Notes` and in `delete_stuff` / `sase_is_too_complex`.

---

## 3. Verified SASE ground truth (at `sase` `dc4887d32f`, `sase-core` `9311bc4b`)

### Governing decisions & glossary

- **`glossary:agent-hijack`**: Stops a session's occupying turn while retaining its numbered workspace claim, agent node, and recovery evidence. Resolves to the occupant (claim holder → newest in-flight turn → earliest waiter). Settles as `hijacked` (`⏏ HIJACKED`, Stopped bucket); waiters stay parked. Never resumes the killed process. Resolved **exactly once**.
- **`decisions:single-turn-agents`** + **`decisions:handoffs-end-through-host-completion`** + **`decisions:host-owned-completion`**: Every agent run is one provider turn; continuation is always a mechanical handoff to a new turn. Hijack preserves this invariant — keep-work recovery spawns the next turn in the same session, inheriting workspace claim, diff, bead claim, goal binding, finalizer baseline, and opened repos, and delivering predecessor context via `#fork` (falling back to an evidence brief if over budget).
- **`decisions:hold-pull-fail-open`**: Why the feature is named *hijack* rather than *hold* (`sase agent hold` is already an admission-time scheduling hold).
- **`decisions:size-alias-effort-ladder`**: Underlies `agent_hijack.escalation_ladder` (default `["@large", "@xlarge"]`). Escalation never downgrades; at `@xlarge`, **Escalate** becomes **Switch** (first candidate of that alias from a different provider/model).

### Shipped behavior (`docs/reference/agents/agent-sessions.md`, `agents-tab-modes.md`, `monitor-operations.md`, `workspaces.md`)

- **Ingress:** `,k` on Agents tab, `h` (*Hijack instead*) in the kill confirmation dialog, or `sase agent hijack NAME`.
- **Immediate hijacks:** `RUNNING`/`STARTING`/`RETRYING` agent turns (launched with hijack support), running **monitors** holding a numbered workspace (via `stop_monitor`), and `WAITING`/`QUEUED`/booting turns holding a numbered workspace (processless stop branch).
- **Durable latches (`⏏ HIJACK PENDING · after <boundary>`):** Finalizing turns (`provider_done`/`finalizing`/`handoff`, finalizer `declaring`/`executing`), staged-but-unadopted handoffs, executing gates, and settled monitors with a pending follow-up. The owner finishes cleanly and commits land; the latch applies at the next safe hand-off (`-c` cancels; `-n` forces only after a 120s bound with an *"effect uncertain"* warning; clean completion with no handoff reports `finished_first` and holds nothing).
- **Explicit redirects/refusals (never a generic toast):** Pending gates redirect to gate review; clan containers redirect (auto-retargeting a single live member); remote rows copy `sase agent hijack NAME` for the owning host; claimless waiters redirect to kill/edit; home-mode turns, named procs, and bulk selections refuse with a code and next action.
- **Recovery panel (`Enter` on `⏏ HIJACKED`) / `sase agent recover NAME`:**
  - *Keep the work* (same workspace, next session turn): **Escalate** / **Switch**, **Continue** (same concrete model), **Instruct** (edit continuation prompt/model in composer; hidden for monitors), **Re-run command** (monitor-only). Predecessor settles as `ESCALATED` or `CONTINUED`; `%wait` dependents follow the successor.
  - *Start over / Leave* (verified recovery snapshot of primary + opened linked/sidecar repos first; snapshot failure keeps the hold): **Restart** (fresh workspace, same prompt/name; hidden for monitors), **Edit** (replacement prompt; releases nothing until submit; hidden for monitors), **Dismiss**.
  - *Inspect* (stays hijacked): **View diff**, **Shell** (tmux at workspace).
  - *Hold expiry:* 14 days (`workspace.held_claim_ttl_days`) from `hijacked_at`, snapshot-verified before release.

### Evolution, real-world status, and code cost (great `## Notes` material)

- **Timeline:** Born Oct 30 (`^agent-hijack-turns`) → Nov 2 design swarm (*Stop the Turn, Keep the Work*) → Nov 3–7 v1 epic `sase-1qz` (beta flag retired `f5124b3310`) → Nov 15 dependability audit found **6 stacked integration defects (`D1–D6`)** and **0 successful production hijacks** on apollo despite ~11k Python lines because tests faked the broken production inputs → Nov 15–17 overhaul epic `sase-1t2` added session occupant resolution, durable latches, monitor hijacks, processless waiter hijacks, real-pipeline canaries, chaos tests, and fixed a TUI hijack-decision compute storm (`75ed2a1239`) → Dec 3 real escalation caught and fixed soft-disabled provider targets (`dcfe8c6e3b`, `^fix-hijack-provider-disabled` closed Dec 4).
- **Dedicated code footprint at HEAD:**
  - `sase` Python source: `19,403` lines in `src/sase/agent/hijack/` (73 files) + `5,156` lines in other `*hijack*.py` modules = **24,559 lines**.
  - `sase-core` Rust source (excluding tests): `6,150` lines in `crates/sase_core/src/agent_hijack/` + `602` lines in `crates/sase_core_py/src/agent_hijack/mod.rs` = **6,752 lines**.
  - Dedicated tests: `25,541` Python test lines (81 files) + `1,735` Rust test lines (`tests.rs` across `sase_core` and `sase_core_py`) = **27,276 lines**.
  - **Total: 31,311 non-test source lines (58,587 lines including tests) across two repos.**
- **Still open (do not overclaim in the `claim`):** `~/bob/sase.md ^fix-agent-hijacking` (scheduled 2026-12-08), plus four feature beads: `sase-1ta` (resume suppressed hand-off), `sase-1t9` (bulk hijack), `sase-1t8` (home-mode custody), and `sase-1t7` (owner-host routed remote hijack).

### Facts the `claim` must NOT get wrong

1. **Never say "pause and resume an agent."** Hijack kills the occupying turn and launches a *new* turn in the same session; it never resumes a dead process or provider conversation.
2. **Never claim "any agent in any state" or bulk/remote/home-mode hijacks.** Those redirect or refuse today.
3. **Never reduce hijack to LLM turns only.** Saying "the session's occupying turn" stays truthful for running agent turns, running monitors, and claim-holding waiters while keeping prose clean.
4. **Never imply hijack interrupts commits mid-flight.** Mentioning the safe-boundary latch ("or latches at the next safe boundary if it is finalizing") is both accurate and one of SASE's sharpest engineering details.

---

## 4. Why the recommended claim works (and alternatives)

### Recommended `claim` (3 sentences · 420 chars · 74 words)

> Agent hijacking separates stopping an agent from giving up its work. Unlike a kill, SASE stops the session's occupying turn (or latches at the next safe boundary if it is finalizing) while holding its workspace, uncommitted diff, and waiters. Then I decide once: launch the next turn in that same workspace — on the same model, a stronger one, a competing provider, or with a nudge — or snapshot the work and start over.

Why this beats shorter and longer alternatives:
- **Sentence 1 — Standalone thesis (68 chars):** States the core separation in 11 plain words. Reads cleanly as the very first bullet in `turn` (before `Agents Are Single-Turn`), in the album index, and in the Track `[!quote]` callout.
- **Sentence 2 — Accurate turn/session mechanism (171 chars):** Contrasts with kill, uses exact SASE turn vocabulary ("the session's occupying turn"), captures the safe-boundary latch without enumerating every state, and names all three custody pillars (workspace, uncommitted diff, waiters).
- **Sentence 3 — Single-turn payoff + cross-lab punch (179 chars):** Preserves the single-turn invariant ("launch the next turn in that same workspace"), encodes the exact-once contract ("I decide once"), covers Continue / Escalate / Switch / Instruct in natural language — highlighting **a competing provider**, which no single-vendor CLI's `/model` command can match — and ends on snapshot-verified release ("or snapshot the work and start over").
- **Resilient to future edits:** Describes the architectural separation and operator loop without hyped adjectives or volatile counts, so it stays truthful whether hijack grows or eventually gets trimmed.

### Alternatives if you prefer a different length or framing

1. **Tight 2-sentence version (343 chars · 61 words)** — closer to the album's p90 while keeping every mechanism beat except "same model" and "if it is finalizing":
   > Agent hijacking separates stopping an agent from giving up its work: SASE stops the occupying turn (or latches at the next safe boundary) while holding its workspace, diff, and waiters. From there, I launch the next turn in that same workspace — on a stronger model, a competing provider, or with a nudge — or snapshot the work and start over.
2. **Ultra-tight 1-sentence seed (257 chars · 46 words)** — if you want `turn` to stay punchy alongside `Agents Are Single-Turn` (193 chars) and `Turn, Session, Clan, Tribe` (144 chars), sacrificing the safe-boundary latch to `## Notes`:
   > Agent hijacking separates stopping a stalled turn from giving up its work: SASE holds the workspace, diff, and waiters so I can hand that same checkout to a stronger model or competing provider as the next session turn — or snapshot the work and start over.
3. **Interactive-CLI contrast framing (486 chars · 79 words · 3 sentences)** — strongest if you want the claim itself to answer "isn't this just pressing `Esc` in Claude Code?" (longer and slightly less standalone as the alphabetical head of `turn`; this angle probably works even better as the opening paragraph of `## Draft`):
   > Interactive CLIs let you hit Escape and steer when an agent stalls; in a single-turn, pooled-workspace harness, killing an agent normally drops its checkout. Agent hijacking fills that gap without breaking the single-turn model: SASE stops the occupying turn (or latches at the next safe boundary) while holding the workspace, diff, and waiters. Then I decide once whether to continue in place on a stronger model or competing provider, add a nudge, or snapshot the work and start over.

---

## 5. Paste-ready capture and suggested `## Notes` for drafting

Ready for `bob capture` (or `bob records new zettel 'Agent Hijack' ...`):

```text
Agent Hijack @sase_blog_zettel/
- status:: seed
- section:: turn
- claim:: Agent hijacking separates stopping an agent from giving up its work. Unlike a kill, SASE stops the session's occupying turn (or latches at the next safe boundary if it is finalizing) while holding its workspace, uncommitted diff, and waiters. Then I decide once: launch the next turn in that same workspace — on the same model, a stronger one, a competing provider, or with a nudge — or snapshot the work and start over.
- Contrast with interactive CLIs: Claude Code / Codex let you hit Esc and steer (or run /model inside one lab); in a headless single-turn meta-harness, hijack is that escape hatch, plus cross-provider Switch at @xlarge.
- UX details for draft: `,k` (or `h` in the kill modal) → pink `⏏ HIJACKED` in Stopped bucket → `Enter` opens recovery panel (`⏎⏎` escalates); Inspect (`v` diff, `t` shell) keeps it held; Restart/Edit/Dismiss verify recovery snapshots first; 14-day TTL from `hijacked_at`.
- Safe-boundary latching: finalizing turns, staged handoffs, executing gates, and settling monitors show `⏏ HIJACK PENDING · after <boundary>` and apply at the next safe hand-off instead of interrupting mid-commit; running monitors and claim-holding waiters hijack immediately.
- Honest engineering-cost war story: v1 (epic `sase-1qz`, ~11k Python lines) had zero successful production hijacks due to 6 stacked integration bugs (`D1–D6`) hidden by tests that faked the broken inputs; epic `sase-1t2` fixed it with real-pipeline canaries; total dedicated footprint is now ~31.3k non-test source lines (~58.6k with tests) across sase and sase-core — directly connected to `[[sase_blog_zettel/delete_stuff]]` and `[[sase_blog_zettel/sase_is_too_complex]]`.
- Verify `[[sase#^fix-agent-hijacking]]` and reconcile `[[sase_blog_zettel/delete_stuff]]` before moving to Ready; do not claim remote/bulk/home-mode hijacks (open beads `sase-1t7`, `sase-1t8`, `sase-1t9`, `sase-1ta`).
```

---

## 6. Final recommendation

- **`section`:** `turn` (`🔁 Turn < Session < Clan < Tribe`)
- **`claim`:**

```text
Agent hijacking separates stopping an agent from giving up its work. Unlike a kill, SASE stops the session's occupying turn (or latches at the next safe boundary if it is finalizing) while holding its workspace, uncommitted diff, and waiters. Then I decide once: launch the next turn in that same workspace — on the same model, a stronger one, a competing provider, or with a nudge — or snapshot the work and start over.
```
