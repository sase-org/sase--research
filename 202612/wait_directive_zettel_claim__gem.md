# Claim and Section Analysis for the `%wait` Record Note (`sase_blog_zettel`)

## Executive Summary

- **Recommended `section`:** `macros` (`📜 Prompt language (macros)`)
- **Recommended `title`:** `The Wait Directive`
- **Recommended `claim`:**
  > I shouldn't have to babysit running agents to launch the next step, or reach for YAML just to run B after A. With `%wait`, a prompt declares what must clear first — another agent, a group, a bead, or the clock — and parks without burning tokens, claiming a workspace, or holding a slot; failed blockers never cascade. That one directive lets me stack follow-ups while an idea is fresh and wire pipelines, fan-in joins, and serial loops in plain Markdown.

This recommendation rests on four findings from `~/bob/sase_blog.md` (`^wait-record`), `bob-cli`'s `Record Note` glossary strand and `docs/records.md`, the 61 existing records in `~/bob/sase_blog_zettel/`, and SASE's live `%wait` contract and governing architectural decisions (`decisions:hold-pull-fail-open`, `decisions:single-turn-agents`, `decisions:gates-never-block`, `decisions:handoffs-end-through-host-completion`).

---

## 1. Context & Record-Note Contract

### What `^wait-record` Asks For

In `~/bob/sase_blog.md`, Bryan created four sibling record-addition tasks on 2026-12-04:

- `^wait-record`: `Add "The Wait Directive" to "Prompt Macros" section!`
- `^record-alternations`: `Add record for "Alternations" to "Prompt Macros" section!`
- `^agent-hijack-record`: `Add "Agent Hijack" record to "turns" section of [[sase_blog_zettel]]!`
- `^record-mentors`: `Add a record for "Mentors" to [[sase_blog_zettel]]!`

The same project note preserves an early screenshot lead under `## Screenshots` (2026-06-16):

> `Use ~/tmp/screenshots/20260616_115015.png as excellent example of how %wait can be useful!`

### How `bob-cli` Record Notes Shape Both `claim` and `section`

From `bob-cli`'s `glossary:record-note`, `docs/records.md`, and `~/bob/sase_blog_zettel.md`:

- **Schema:** Every record note in `sase_blog_zettel/` carries `parent: "[[sase_blog_zettel]]"`, `type: "[[record]]"`, `title`, `status` (starts at `seed`), `claim` (required scalar text), `section` (required single-value choice from 16 keys), and `created`, plus optional dated `## Notes` bullets (`dated_notes: true`).
- **Dual projection of `claim`:**
  1. In `sase_blog_zettel.md`'s `[!records]` index (`index_facets: [status, claim]`), the full `claim` renders **inline on a single bullet** right after `🌱 Seed · `.
  2. In `tracks/section/<key>.md` and `tracks/status/seed.md`, Bob promotes `claim` (the first scalar text field without `suggest` whose longest value in the album is >= 80 chars) into the featured `> [!quote] Claim` callout above the note body.
  3. **Implication:** `claim` must be a **single-paragraph, YAML-clean thesis** — punchy enough to scan inline in the album index, load-bearing enough to anchor a topic-sized section of the post, and disciplined enough to push syntax tables, edge cases, and screenshots down into `## Notes`.
- **Dual projection of `section`:** `sase_blog_zettel.md` pairs `walk_by: section` with `index_group_by: section`. Choosing `section` sets both the outline heading in the album index and the `[n` / `]n` ring order inside Obsidian — including which concepts a reader has and has *not* met yet at that point in the post.
- **Exact key vs. task shorthand:** `^wait-record` casually writes `"Prompt Macros"`, which corresponds to the schema key `section: macros` (display label `📜 Prompt language (macros)`).

---

## 2. Ground Truth: What `%wait` Actually Is in SASE (December 2026)

A sharp claim has to describe what `%wait` *actually* does today — and avoid attributing features that now live elsewhere (`%queue`, `%hold`, or `sase monitor`).

### What `%wait` Expresses

From `docs/reference/macros/directive-launch.md`, `docs/reference/macros/directives.md`, `docs/reference/macros/multi-agent-prompts.md`, and `docs/reference/macros/directive-composition.md`:

| Target / Form | Example | Semantics |
| --- | --- | --- |
| Named agent / session / clan / workflow | `%wait:planner`, `%w:a,b,c`, bare `%wait` | AND-composed; bare `%wait` targets the last named agent (or previous `---` segment in a multi-agent prompt) |
| Session vs. turn granularity | `%wait(16h, target=turn)`, `%wait:planner--plan` | Whole session by default; `target=turn` pins the session's current turn (e.g., a pending gate); `--plan` unblocks at plan submission while bare session waits for the full chain |
| Epic-follow by default | `%wait(planner)` vs. `%wait(planner, for_epic=false)` | Automatically follows any epic launched by the target until those epic beads close unless opted out |
| Tribe (next-entity) | `%wait:@review` | Resolves to the next eligible standalone agent or full clan generation in `@review` launched after the waiter |
| Hood snapshot | `%wait(hood=research)` | Snapshots current hood members at launch time; later arrivals do not extend the wait |
| Bead closure | `%wait(bead=<id>)` | Waits for closure in the project's bead store and projects `agent:<name> awaits bead:<id>` into artifact links |
| Typed launch units / procs | `%wait(unit=...)`, `%wait(proc=...)` | Coordinates units inside typed launch plans |
| Time floor | `%wait(time=5m)`, `%wait(time=1430)`, `%wait(time=260415/0900)`, `#t:5m` | Dependencies resolve first, then the duration or wall-clock floor applies |

### Runtime Guarantees & Operator Ergonomics

1. **Zero LLM tokens, zero runner capacity, no workspace claim while parked:** A `WAITING` launch hands off to a minimal lean waiter (`src/sase/axe/run_agent_runner_lean_wait.py`) parked on `waiting.json`. It adds `0` load in `sase agent load` (`docs/reference/runner-slots.md`), and primary/linked workspace preparation does not begin until after admission (`docs/reference/macros/directive-launch.md`, `src/sase/axe/run_agent_runner.py`). On wake, the runner refreshes its code identity and re-expands deferred macros and variables (`refresh_runner_code_after_wait`) so post-wait prompts see current definitions and upstream outputs.
2. **Strictly success-gated and fail-closed:** AXE's 2-second `wait_checks` job writes `ready.json` only when every dependency ends with a `done.json` outcome of `"completed"`. Failed, killed, crashed, or missing targets never release the waiter; instead, `wait_checks` posts one grouped red notification (`"Wait dependency can never self-resolve"`) naming the root blocker and every transitively parked waiter, with an `ExpireWaiters` action (`Enter` in the TUI) or manual unblocking.
3. **Interactive stacking and live editing in the TUI:**
   - `W` launches a new agent waiting on the selected agent, clan, or `@tribe` — including stacking waits on top of already-`WAITING` agents.
   - `w` opens the live **Wait Modal** (`docs/reference/tui/agents-tab.md`) to edit agent targets, `turn=<agent>` pins, beads, time floors, epic-follow, capacity, and priority in place — or press `Ctrl-R` to run immediately.
   - Even plan approval (`ApproveOptionsModal`) lets you press `w` to attach a wait to the follow-up coder before approving.
   - Bryan's flagged screenshot (`~/tmp/screenshots/20260616_115015.png`) captures **both** daily patterns in a single frame: an epic lander executing a 4-way fan-in (`%w:sase-4q.1,sase-4q.2,sase-4q.3,sase-4q.4` -> `#bd/land_epic:sase-4q`) alongside a 5-deep interactive chain of follow-up agents stacked on a waiting job (`sase-4q.pretty.w2` -> `.w2.w2` -> `.w2.w2.f1` -> `.w2.w2.f1.f1` -> `.w2.w2.f1.f1.w1`), with `w edit wait · W new w/ wait` right in the footer.
4. **The quiet backbone of prompt-level orchestration:**
   - **Multi-agent `---` prompts and macro swarms** run segments in parallel by default; adding `%wait` turns plain Markdown into pipelines and fan-in joins (e.g., `#three_phase`, `#research_swarm`), fulfilling `docs/blog/posts/macros-in-depth.md`'s rule of thumb (*"Don't reach for workflows first"*).
   - **`%repeat:N`** spawns N slots up front and auto-chains them with `%wait:<prev>`, unwinding cleanly when a slot sets `STOP`.
   - **Cross-agent dataflow** (`{{ agents["build"].report_path }}`, synthesized `plan_file`, `artifacts`, `created_epic`) relies on `%wait` to guarantee producers finish before consumers render.
   - **`#fork`** on a live agent or `@tribe` builds on the same wait resolution before reading parent transcripts.

### Architectural Boundaries (What `%wait` Is *Not*)

- **Not machine-capacity scheduling (`%queue` / `%q`):** `runners=` and `priority=` were permanently moved off `%wait` onto `%queue` (authoring them on `%wait` raises a migration error). The admission pipeline is strictly staged: **dependency waits -> time floor -> `%queue` runner-capacity + `%hold` admission barrier -> workspace prep & LLM start**.
- **Not reverse holds (`%hold`):** `%wait` makes *this* launch wait for other work; `%hold` makes *other* pre-run work wait for this launch via pull-evaluated records with a fail-open TTL (`decisions:hold-pull-fail-open`).
- **Not mid-turn waiting (`sase monitor` / gates):** Once an agent is running, SASE agents are single-turn (`decisions:single-turn-agents`), gates never block an agent (`decisions:gates-never-block`), and turn-ending handoffs stage through host completion (`decisions:handoffs-end-through-host-completion`). `%wait` governs **pre-launch** dependency gating, never an already-running turn blocking in place.

---

## 3. Overlap Audit Against Existing `sase_blog_zettel` Records

To keep the album faithful to *"one claim per record"*, the new `%wait` claim must stake out territory distinct from every adjacent zettel:

| Existing / Planned Record | Section | Core Claim / Scope | How `The Wait Directive` Stays Distinct |
| --- | --- | --- | --- |
| `agent_control_flow` | `macros` | Umbrella principle: deterministic agent coordination belongs in launch prompts. | Moves from principle to the concrete **sequencing & fan-in primitive** (`%wait`), its zero-cost fail-closed semantics, and what it unlocks in daily use. (Pairs cleanly with `^record-alternations` as fan-out.) |
| `^record-alternations` *(planned)* | `macros` | Fan-out: splitting one prompt into parallel branches / Cartesian products / vibe evals (`%{A \| B}`). | Exact dual: `%{...}` fans work **out**; `%wait` chains work **in sequence** and fans it **back in**. |
| `layers_of_prompt_management` | `macros` | Abstraction ladder from prompt composer -> stash -> macros -> macro swarms -> workflows. | Explains the specific directive that keeps sequential/join pipelines in Markdown instead of forcing the jump to YAML workflows. |
| `the_fork_macro` | `turn` | `#fork:<name>` continues a specific session/turn conversation lineage (eventually across users/machines). | `#fork` continues **conversation state**; `%wait` gates **launch eligibility** without inheriting context. |
| `agents_are_single_turn` | `turn` | Running agents never block/sleep; waiting mid-work is a mechanical handoff to a new turn. | Covers **mid-turn** continuation (`sase monitor`, gates). `%wait` covers **pre-launch** dependency gating before a turn ever starts. |
| `a_gate_never_blocks_an_agent` | `gate` | Human checkpoints end the turn so the host owns the wait. | Human decision checkpoints vs. declarative agent/bead/clock prerequisites. |
| `mayor_vs_cockpit` | `what` | Deterministic host code vs. Gas Town's LLM Mayor for dispatch. | Philosophical contrast at the whole-system level vs. the concrete prompt-language mechanism and operator workflow. |
| `the_machine_is_the_bottleneck` | `tools` | Scheduling agents and test runs like cluster batch jobs when workstation compute is scarce. | Owns resource contention (`%queue`, runner slots, ToolRun caps); `%wait` owns logical ordering and time floors. |
| `jobs_are_deterministic` | `automation` | Cheap deterministic scripts watch state and emit proposals. | Owns background daemon automation (`wait_checks` is an implementation detail under `%wait`, not its blog thesis). |

**Editorial observation for Wave 2 (`sase_blog_drafts`):** Once both `The Wait Directive` and `Alternations` exist in `macros`, `Agent Control Flow` becomes a crisp framing thesis for the pair — `Agent Control Flow` states *why* deterministic coordination belongs in prompts, `Alternations` shows **fan-out**, and `The Wait Directive` shows **sequencing and fan-in**.

---

## 4. Section Analysis

Current counts across the 16 sections in `~/bob/sase_blog_zettel.md`: `macros` has **4** records (`Agent Control Flow`, `Layers of Prompt Management`, `Model Alias Pools`, `The Prompt Composer`), `turn` has **7** (heading to 8 with `^agent-hijack-record`), `tools` has **2**, and `automation` has **1** (with `^merge-service-plugins` proposing to merge Services and Plugins into Configuration).

### Candidate Evaluation

1. **`macros` (`📜 Prompt language (macros)`) — Recommended**
   - **Direct conceptual home:** `%`-directives are one of the two halves of SASE's prompt language (alongside `#`-macros). In SASE's own blog drafts (`docs/blog/posts/structured-agentic-software-engineering.md`, `docs/blog/posts/macros-in-depth.md`), `%wait` lives squarely inside the prompt-language section alongside `%model`, `%{...}`, and `---` segments.
   - **Pays off `Agent Control Flow` in walk order:** Right now `macros` asserts that control flow belongs deterministically in prompts, but has zero concrete control-flow zettels backing it up. Adding `The Wait Directive` and `Alternations` turns `macros` into a cohesive 6-record arc (`Agent Control Flow`, `Alternations`, `Layers of Prompt Management`, `Model Alias Pools`, `The Prompt Composer`, `The Wait Directive`).
   - **Matches Bryan's structural split across the Dec 4 tasks:** Bryan put `The Fork Macro` and `^agent-hijack-record` in `turn` (session/turn lifecycle mechanics) and paired `^wait-record` + `^record-alternations` in `macros` (prompt-language composition primitives). That split is architecturally sound and worth preserving.
   - **Reading-order constraint to honor in the claim:** Because `macros` sits at **section 3** of the album — *before* `turn` (section 6), `gate` (section 7), `plan` (section 8), `tools` (section 10), and `automation` (section 11) — the claim should use plain, self-evident nouns (*another agent, a group, a bead, or the clock*) rather than front-loading later-section jargon (`target=turn`, `hood=`, `for_epic`, `waiting.json`, `wait_checks`, `%hold`).

2. **`turn` (`🔁 Turn < Session < Clan < Tribe`) — Rejected**
   - *Case for:* `The Fork Macro` lives in `turn`, and `%wait` can target every level of the hierarchy (turn, session, clan, tribe).
   - *Why it loses:* Unlike `#fork`, `%wait` does not depend on conversation-lineage concepts to be understood; it is equally about `---` prompt segments, macro swarms, `%repeat`, beads, and wall-clock time. Putting `%wait` in `turn` also crowds an already-heavy section (7 -> 9 records) and blurs the clean boundary between **pre-launch dependency waits** (`%wait`) and **mid-turn single-turn handoffs** (`Agents Are Single-Turn`).

3. **`tools` (`🛠️ Tools + Compute`) — Rejected**
   - *Case for:* `%wait` precedes `%queue` in the admission pipeline and prevents parked work from consuming runner slots.
   - *Why it loses:* SASE deliberately separated `%wait` (logical dependencies & time floors) from `%queue` (machine capacity, weights, priorities). `tools` is about workstation compute scarcity (`The Machine Is the Bottleneck`, `Every Command Is a Record`), not prompt-language control flow.

4. **`automation` (`⚙️ Services`) — Rejected**
   - *Case for:* AXE's `wait_checks` job resolves `waiting.json` -> `ready.json`.
   - *Why it loses:* `wait_checks` is invisible plumbing beneath an author-facing prompt directive, and `^merge-service-plugins` is likely folding `automation` into Configuration.

---

## 5. Claim Design & Candidate Comparison

Studying the strongest recent zettels in `~/bob/sase_blog_zettel/` — especially `glossary_and_decisions_memory_webs` (3 sentences, 66 words, 374 chars), `sase_is_a_meta_harness` (1 sentence, 41 words), `mayor_vs_cockpit` (1 sentence, 35 words), and `the_machine_is_the_bottleneck` (1 sentence, 33 words) — reveals a consistent winning formula in Bryan's voice:

1. **Hook with the real operator friction or contrast** (no throat-clearing, first-person where natural).
2. **Name the concrete primitive and its load-bearing guarantees** (no vague hype; accurate to December 2026 SASE).
3. **Land on what actually changes for the workflow** (why the reader should care).
4. **Stay readable at section 3 (`macros`) and crisp inline in `sase_blog_zettel.md`.**

### Candidate Claims Evaluated

| Option | Draft Claim | Length | Strengths | Trade-offs |
| --- | --- | --- | --- | --- |
| **A (Recommended — Balanced 3-Sentence Arc)** | I shouldn't have to babysit running agents to launch the next step, or reach for YAML just to run B after A. With `%wait`, a prompt declares what must clear first — another agent, a group, a bead, or the clock — and parks without burning tokens, claiming a workspace, or holding a slot; failed blockers never cascade. That one directive lets me stack follow-ups while an idea is fresh and wire pipelines, fan-in joins, and serial loops in plain Markdown. | 3 sentences · 82 words · 470 chars | Mirrors the 3-beat Problem -> Mechanism -> Payoff rhythm of `glossary_and_decisions_memory_webs`; captures all 4 target families, zero-cost parking, fail-closed safety, interactive `W`-stacking, and no-YAML Markdown pipelines without forward-jargon overload. | Slightly longer than a 1-sentence aphorism (about 15 words longer than `glossary_and_decisions_memory_webs`). |
| **B (Compact 2-Sentence Variant)** | I shouldn't have to babysit running agents to launch the next step, or reach for YAML just to run B after A. `%wait` lets a prompt park without tokens, a workspace, or a runner slot until every named agent, group, bead, or clock time clears — letting me stack follow-ups while the idea is fresh and wire Markdown pipelines without failing forward on dead blockers. | 2 sentences · 67 words · 367 chars | Right at `glossary_and_decisions_memory_webs`'s exact word/char footprint; super scannable in the `[!records]` index. | Packs both runtime guarantees and both workflow payoffs into one loaded second sentence. |
| **C (Prompt-Language / DAG Focus)** | `%wait` turns plain Markdown prompts into deterministic dependency graphs: a launch declares which agents, groups, beads, or clock times must clear first and parks at zero token or slot cost until every blocker succeeds. Together with `---` segments and macro swarms, it covers almost every "run A, then B, then C" workflow without ever touching YAML. | 2 sentences · 57 words · 344 chars | Ultra-tight fit with `macros-in-depth.md` ("Don't reach for workflows first") and crisp symmetry with `Alternations`. | Underplays the interactive TUI follow-up stacking (`W` / `w` + screenshot `20260616_115015.png`), which is one of `%wait`'s most memorable real-world superpowers. |
| **D (Operator-Habit Focus)** | When ten agents are running, my best follow-up ideas arrive mid-run — not politely after a terminal exits. `%wait` lets me queue that next prompt immediately behind any running or already-waiting agent, group, bead, or clock time, parking with zero tokens or runner slots and refusing to fire if an upstream blocker fails. | 2 sentences · 53 words · 318 chars | Vivid, human, and immediately pays off `20260616_115015.png`. | Drops the Markdown pipeline / fan-in / no-YAML prompt-language thesis, making the tie to `section: macros` weaker. |

**Why Option A wins:** Option C misses the interactive cockpit habit (`W` chaining on live/waiting agents), Option D misses the prompt-language payoff (`---` pipelines, fan-in joins, `%repeat`, no YAML), and Option B compresses them into a single breath. Option A gives each beat its own clean sentence — matching the exact structure that worked in `glossary_and_decisions_memory_webs` — while keeping every single word concrete, verifiable, and jargon-safe for section 3 (`macros`).

---

## 6. Suggested `## Notes` Bullets (Details to Keep Out of the Claim)

To keep the `claim` razor-sharp while capturing the best drafting material for later waves:

- **Flagship screenshot:** Embed `~/tmp/screenshots/20260616_115015.png` — one frame proves both patterns at once: a 4-way epic fan-in (`%w:sase-4q.1,sase-4q.2,sase-4q.3,sase-4q.4` -> `#bd/land_epic:sase-4q`) and a 5-deep interactive follow-up chain (`sase-4q.pretty.w2.w2.f1.f1.w1`) queued on an already-waiting agent, with `w edit wait · W new w/ wait` in the footer.
- **Interactive TUI surface:** Mention `W` (new agent waiting on the selected agent/clan/`@tribe`), `w` (live Wait Modal with `Ctrl-R` run-now and in-flight editing), and pressing `w` inside plan approval before launching the coder.
- **Richer `%wait` targets & cross-agent plumbing (body material):**
  - `target=session|turn` (pinning a pending gate turn vs. whole session) and `--plan` unblocking at plan submission.
  - Default `for_epic=true` (automatically following any epic a waited planner launches, opt-out with `for_epic=false`).
  - `@tribe` next-entity semantics, `hood=` launch-time snapshots, `bead=` closure (projecting `awaits` artifact links), and `#t:5m` time-floor shorthand.
  - Cross-agent dataflow (`{{ agents["build"].report_path }}`, `plan_file`, `artifacts`, `created_epic`) + post-wait code refresh and macro re-expansion.
  - Grouped red `wait_checks` blocked-wait notifications with one-key `ExpireWaiters`.
- **Primitives built on `%wait`:** Multi-agent `---` prompts, macro swarms (like `#research_swarm` and `#three_phase`), `%repeat:N` (with `STOP` cascade), and `#fork` on live agents. Echo `docs/blog/posts/macros-in-depth.md`: *don't reach for YAML workflows first*.
- **Clean boundaries to cross-link, not cram in:** `%queue` (`%q`) took over capacity, priority, and weight (belongs in `tools` / `The Machine Is the Bottleneck`); `%hold` is reverse `%wait` (`decisions:hold-pull-fail-open`); mid-turn waits use `sase monitor` and gates (`decisions:single-turn-agents`, `decisions:gates-never-block`).
- **Honest sharp edge:** Waiting across machines (`%wait` for remote `%dispatch` agents) is still an open limitation worth owning candidly (aligns with `remote_machines`).

---

## 7. Final Recommendation

- **Section:** `macros` (`📜 Prompt language (macros)`)
- **Title:** `The Wait Directive`
- **Recommended Claim:**
  > I shouldn't have to babysit running agents to launch the next step, or reach for YAML just to run B after A. With `%wait`, a prompt declares what must clear first — another agent, a group, a bead, or the clock — and parks without burning tokens, claiming a workspace, or holding a slot; failed blockers never cascade. That one directive lets me stack follow-ups while an idea is fresh and wire pipelines, fan-in joins, and serial loops in plain Markdown.

### Ready-to-Use Frontmatter Preview

```yaml
---
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "The Wait Directive"
status: seed
claim: "I shouldn't have to babysit running agents to launch the next step, or reach for YAML just to run B after A. With `%wait`, a prompt declares what must clear first — another agent, a group, a bead, or the clock — and parks without burning tokens, claiming a workspace, or holding a slot; failed blockers never cascade. That one directive lets me stack follow-ups while an idea is fresh and wire pipelines, fan-in joins, and serial loops in plain Markdown."
section: macros
---
```
