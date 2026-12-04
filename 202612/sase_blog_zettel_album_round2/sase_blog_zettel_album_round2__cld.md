# What the SASE Blog Zettel album still lacks (December pass)

> **Research query:** Help find or think of records to add to the
> `~/bob/sase_blog_zettel.md` album, which is being filled before writing the blog post
> that introduces SASE. Build on the November album-additions research, and end with a
> ranked list of recommended new records.
>
> **Researcher:** cld · **Date:** 2026-12-04 · **Album state read:** 51 records, all 🌱
> Seed, last changed 2026-12-03.

## Bottom line

The November swarm's job is mostly done. Since its report, the album grew from 29 to 51
records, and 11 of its 18 Tier A ideas are now records (several renamed). **Only one
section is still empty: `tools`**, which you renamed four times on 2026-12-03 (Tools →
Tools + Machines → Tools + Capacity → **Tools + Compute**) after folding the old Fleet
section into it. That rename history is the clearest sign of what you want there. The
best record for it is new: **the scarce resource in a ten-agent workflow is the
machine**, not the model.

Beyond `tools`, the useful finds this round came from sources the November pass used
little or not at all:

- **Your own annotations** on the October outline and the Gas Town manual. Two of them
  approve sections that still have no record: "What It Cost" ("I like this!") and "check
  on goals, not individual agents."
- **Git provenance.** Since 2026-11-01, 668 of 671 SASE commits carry a `SASE_AGENT=`
  trailer, meaning an agent landed them. Since the model trailer appeared (2026-10-17),
  the split is Muse 372, Codex 368, Grok 283, Claude 93, agy 1. You can cite that as
  proof without hedging.
- **November's operational research.** That includes the overnight epic-chain audit,
  where every phase sized *large* needed a rescue and every small or medium one landed
  cleanly. It also includes the live-update skew report and the October OOM wipe-outs.
- **The intro.** The lede you have already drafted (the "pride" paragraph in
  `sase_blog_contents.md`) has no record. So it will never come up in a wave review,
  even though `^intro-v1` lists it first.

**Recommendation:** capture the top 7 of
[the ranked list](#ranked-list-of-recommended-new-records) before the Wave 1 review. Treat
8–15 as optional and decide during the wave reviews. Everything in
[Notes for existing records](#notes-for-existing-records-not-new-records) is an append
to a record you already have, not a new record.

## What changed since the November swarm

### Adoption of the November Tier A list

| Nov rank | November proposal | Status now |
| --- | --- | --- |
| 1 | Plan Mode Is a Gate | ✅ `plan_mode_is_a_gate` |
| 2 | A Gate Never Blocks an Agent | ✅ `a_gate_never_blocks_an_agent` |
| 3 | Agents Are Single-Turn | ✅ `agents_are_single_turn` |
| 4 | "Sub-agent" Doesn't Cut It (turn/session/clan/tribe) | ❌ not captured; `subagents_are_not_enough` is a different claim (needs, not vocabulary) |
| 5 | SASE Is a Meta-Harness | ✅ `sase_is_a_meta_harness` |
| 6 | I Need Your Help — I'm Out of Tokens | ✅ `out_of_tokens` |
| 7 | A Prototype Gone Wild (limitations) | ❌ not captured |
| 8 | Research Swarms | ✅ `research_swarms` |
| 9 | Deterministic Scripts Propose | ✅ `jobs_are_deterministic` |
| 10 | Every Command Is a Record (ToolRuns) | ❌ not captured; `tools` still empty |
| 11 | Every Agent Gets Its Own Workspace | ✅ `one_workspace_per_agent` |
| 12 | The Core Doesn't Know GitHub Exists | ✅ as `everything_is_a_plugin` |
| 13 | One Fleet, Three Machines | ✅ as `remote_machines`, moved to `future` (your annotation: "future") |
| 14 | The Demos Are the Proof | ➖ moot; you removed the `demos` section on 2026-12-03 |
| 15 | Motion Isn't Progress | ❌ not captured |
| 16 | Mayor vs. Cockpit | ✅ `mayor_vs_cockpit` |
| 17 | Naming Things | ❌ not captured |
| 18 | Mechanism Follows Corpus | ❌ not captured as a record; its joke lives as a note on `memory` |

From Tier B you adopted **Optimal Experience** (`optimal_experience_not_optimal_performance`).
The outage-retry screenshot is now a note on `auto_retry_agent_failure`.

Your reading of that report is still marked *started* (2026-11-25). Its one annotation
sits on the Fleet item. You adopted items both before and after the six that are
missing, so I treat those six as *skipped, possibly on purpose*. I only bring one back
when new evidence changes the case, and I say so each time.

### Section coverage today

| Section | Records | Gap worth filling? |
| --- | ---: | --- |
| 🪝 `intro` | 3 | **Yes.** The lede in `sase_blog_contents.md` (pride) has no record. |
| 🧱 `what` | 6 | No |
| 📜 `macros` | 4 | Minor (vibe evals, loop engineering → notes) |
| 🤖 `the_agent_cli` | 3 | Minor |
| 🧠 `memory` | 3 | No (notes only) |
| 🔁 `turn` | 6 | Vocabulary record still missing (carried #4) |
| 🚦 `gate` | 2 | **Yes.** Nothing answers "is this safe?" |
| 🎨 `plan` (Artifacts) | 5 | **Yes.** No record about plans themselves (tales/epics) |
| 💾 `project` (VCS) | 3 | Optional (commit provenance) |
| 🛠️ `tools` (Tools + Compute) | **0** | **Yes. The only empty section.** |
| ⚙️ `automation` | 1 | Optional |
| 🔌 `plugins` | 1 | No |
| 🔍 `how_i_use_sase` | 1 | **Yes.** One workflow record for the section that sells the post |
| 🛑 `not_ready` | 2 | **Yes.** "What It Cost" = slop + limitations; only slop exists |
| 🔮 `future` | 9 | No (already the largest section) |
| 🏁 `close` | 2 | Check whether `swes_build_the_software_factory` belongs here |

## Sources and method

- **Album and project notes:** the album, all 51 record bodies (`## Notes` and
  `## Draft`), `sase_blog.md`, `sase_blog_contents.md`, `sase_blog_drafts.md`,
  `sase_pre_blog.md`, `sase_blog_0_legacy_notes.md`, `done/sase_blog_done.md`,
  `ref/notes/sase_blog_261116.md`, and daily notes from 2026-11-20 to 2026-12-04.
- **Your annotations,** read with `bob ref show -c` on: the October outline report, the
  intro report, the November album-additions report, the Gas Town Emergency User
  Manual, and the Hassan et al. SASE paper. *Beyond the Agent Harness* has no
  annotations yet (queued 2026-12-03).
- **Project memory:** the decisions roster (32 records), plus full reads of
  `two-speed-verification`, `guarded-recipes`, `hold-pull-fail-open`,
  `goals-host-binds`, and `adapters-normalize-harnesses`. Also 15 glossary strands
  (Tool Run, Receipt, Usage Window, Goal, and others).
- **Repo evidence:** `git log` since 2026-11-10 (feature commits); commit-trailer counts;
  monthly commit counts; `docs/reference/{runner-slots,agent-auto-restart,footprint}.md`,
  `docs/reference/work-units/{plans,goals}.md`; and the in-tree `[00]` draft
  (`docs/blog/posts/why-coding-agents-need-orchestration.md`).
- **Research sidecar,** read through `sase artifact read`: the November album-additions
  consolidation, the October outline, the overnight epic-chain audit (2026-11-18), the
  Athena live-update skew report (2026-11-03), and the Apollo OOM root cause (October).
- **Live counts** from `sase bead list` and `sase project list` on 2026-12-04.

All numbers below were measured at this checkout on 2026-12-04. Re-derive them on
publish day.

## New candidates

Each candidate has a draft claim in your register, a section, why it earns a record
under the album's capture rule (already a claim, this post uses it, and no record owns
it), and the evidence you can paste into `## Notes`.

### 1. The Machine Is the Bottleneck — `tools` (new)

**Claim (draft):** Once ten agents share one workstation, the scarce resource isn't
tokens or my attention. It's the machine. So SASE schedules agents and their test runs
the way a cluster schedules batch jobs.

**Why a record:** It fills the only empty section, and it is the "Compute" half of the
name you settled on yesterday. No record owns it: `remote_machines` is about *where*
agents run, and `usage_limits_and_api_costs` is about provider quotas. It is also
counterintuitive to readers who picture agents as API calls that cost only tokens.

**Evidence for `## Notes`:**

- The `two-speed-verification` decision (since superseded, but the measurement is the
  point): the host admitted "roughly 200–400 full-suite runs per day against about
  46,000 worker-minutes of gated capacity, at roughly 61 worker-minutes per run". That
  is a quarter to a half of the machine's capacity on the full suite alone. "An agent
  that 'just runs the full suite to be safe' is not being careful; it is taking capacity
  from every sibling workspace."
- Runner slots (`docs/reference/runner-slots.md`): `max_running_agents` defaults to 10.
  `%q(w=…)` weights an agent's load and `%queue(priority=N)` orders admission. The
  Agents header shows `cap 5/8`, and holds pause admission with a fail-open TTL
  (`hold-pull-fail-open`).
- The October wipe-outs: one agent's unscoped `bob query` grew about 25 GiB in under 50
  s on a 31 GiB, swapless apollo. Every TUI-launched agent shared the TUI's tmux scope
  under `OOMPolicy=stop`, so the kernel's one kill took down **every** agent. Follow-ups
  landed on 2026-11-21: `feat(scope): launch agent, monitor, and proc scopes into a
  configurable slice` and `feat(tool): gate capped named ToolRuns behind host-wide FIFO
  admission`. Apollo ran out of memory again on 2026-12-02
  (`ref/chat/apollo_oom_2026_12_02_agent_actions`).
- The capacity inspector (`,l`) gained per-row model and role columns on 2026-12-02.
- A hook in your voice: "My laptop has a job scheduler now."

**Caveat:** Keep it to one paragraph and one anecdote (the OOM). Runner-slot depth
belongs in a later post.

### 2. A Prototype Gone Wild — `not_ready` (carried #7, new evidence)

**Claim (draft):** SASE is a prototype gone wild with about one user, so expect sharp
edges.

**What changed:** In the October outline you annotated the "What It Cost" section with
"I like this! It makes the 'what all that motion cost' line pay off!" That section was
exactly three parts: **4.1 The Slop I Shipped** (now `ai_slop`), **4.2 AI Broccoli**,
and **4.3 Limitations**. The slop half has a record and the limitations half doesn't.
You have also asked for a limitations list three times in `sase_blog.md`:
"Create list of limitations!" (06-07), "Mention that the agents tab is the buggiest part
of the TUI!" (06-18), and the `sase_pre_blog` task "Do thorough security audit before
releasing the blog post".

**Bullets ready to paste, all measured today:**

- 449 open task beads in `sase` alone, against 1,099 closed. Agents
  file bugs faster than agents fix them.
- 23 feature flags past their sunset date (the `⧗ 23 due flags` line in `sase bead
  list`).
- No security audit yet.
- The Agents tab is the buggiest part of the TUI.
- POSIX only.
- Seven provider CLIs (agy, claude, codex, grok, muse, opencode, qwen), so SASE inherits
  every lab's pricing, policy, and CLI churn.
- The vocabulary is still moving: the prompt input widget became the prompt composer on
  2026-11-25.

**Optional:** Fold in cdx's November fit sentence (*for developers who already run
coding-agent CLIs and want an opinionated way to supervise them*), and the AI Broccoli
paragraph once you recover the Keep note's meaning.

### 3. It Was Just My Pride — `intro` (new)

**Claim (draft):** SASE didn't come from some grand vision of a better way to work. It
may have just been my pride: an attempt to take back some control from the thing that
seemed to be coming for a core part of my identity.

**Why a record:** This is the post's actual lede, and its prose already sits at the top
of `sase_blog_contents.md`. `^intro-v1` lists "pride paragraph" first, but no record
carries it. So the wave reviews (Wave 1 is the `intro`/`what` wave) will never put it in
front of you. `what_came_before` is the progression ladder and `swes_build_the_software_factory`
is the thesis. Neither is the confession.

**Evidence and notes:**

- Your edit requests on the intro report: "s/I could tell you/I was going to tell
  you/", "Replace [dolla dolla bills] with cash and cool 😎", and "This needs a sentence
  before it in order to justify the 'Well, I've tried'."
- The open decision from `^intro-v1` belongs in this record's notes: whether to say
  **why** or only **that** you left Google. Your `job_2026` "Why did you leave Google?"
  answer is the source. Keep the two consistent, because hiring managers will read this
  post.

### 4. Guardrails, Not Permission Prompts — `gate` (new framing)

**Claim (draft):** My agents run with permission prompts turned off, so SASE puts the
human back in at the few choke points that actually matter: root, reinstalling SASE
itself, and trusting a repo's config commands. Each of those is a gate.

**Why a record:** `research_swarms` lists `--dangerously-skip-permissions` as step (1)
of your progression, so the post raises the safety question itself. Right now nothing
answers it. Every Hacker News thread about autonomous agents asks it first. The two
`gate` records explain what a gate *is* and what it *doesn't block*. This one is about
*where gates go*.

**Evidence:**

- `global-install-is-human-only`: `just install` refuses inside agents, and agents
  propose reinstalls through `/sase_gate`. In plain words, my agents have to ask
  permission to reinstall themselves.
- The `/sase_sudo` typed sudo gate.
- `feat(config): add human-reviewed local command trust CLI` (2026-11-12). It records a
  digest-pinned review of a project's config commands, so a cloned repo's `sase.yml`
  can't run anything until you `sase config trust allow` it.
- The November caveat (cdx) belongs here too: a workspace per agent is *not* a sandbox.
  Say plainly which kind of isolation SASE provides.

**Caveat:** This is the most HN-sensitive record. Draft it after the pre-blog security
audit, or say outright that the audit hasn't happened (that also feeds #2).

### 5. Every Commit Names Its Agent — `project` (new)

**Claim (draft):** Since October, more than 99% of SASE's commits were landed by SASE
agents, and every one of them names the agent session and model that wrote it.

**Why a record:** It is the single most citable proof stat for the post, and it ties
together four existing records: `host_owned_completion` (the host writes the commit),
`agent_archive` (the trailer links to a published session page),
`multi_provider_swarms`, and `microsoft_ceo_…` (a model-agnostic architecture shown in
practice).

**Evidence (measured 2026-12-04):**

- Since 2026-11-01, 668 of 671 commits carry `SASE_AGENT=`. Since 2026-10-01, all but 11
  of 1,841 do. For comparison, Jul–Sep had 302 commits without the trailer.
- Since `SASE_MODEL=` first appeared (2026-10-17): **Muse 372 · Codex 368 · Grok 283 ·
  Claude 93 · agy 1.** Claude, the harness most readers would assume, lands the
  *fewest* commits. That is a nice jab at the "SASE is just a Claude Code wrapper"
  reading.
- Example trailer from HEAD: `SASE_AGENT=[bbugyi200.athena.1jp]` linking to
  `sase--agents/…/sessions/bbugyi200.athena.1jp.md`, plus `SASE_MODEL=codex/gpt-6-luna`.

**Caveat:** Landing a commit isn't the same as designing the change. Say "landed".
Re-run the counts on publish day.

### 6. Tales, Epics, Legends, and Myths — `plan` (new)

**Claim (draft):** SASE sizes plans like stories. A tale is one agent's plan. An epic is
a graph of phased agents. A legend groups epics (my answer to milestones). The first
myth is building the next SASE.

**Why a record:** The `plan` section (🎨 Artifacts) has five records about links, reads,
beads, and sidecars, and none about plans themselves. That is the section's namesake.
You have come back to this vocabulary at least four times:

- "Label section that talks about these 'A Tale of Epics, Legends and Myths'?" (10-20)
- "No goal milestones. Use legends, which are a group of epics, instead." (10-19)
- The legacy outline's §4, "Beads and SDD (tales, epics, legends, and myths)"
- `recursive_sase_improvement` already claims the first myth.

It also completes the "Gates → Plans → Epics" chain that `plan_mode_is_a_gate` starts.

**Evidence:**

- Tales and epics are implemented (`docs/reference/work-units/plans.md`). Epics can nest
  under task or phase beads. Legends and myths are not implemented yet, so mark them
  future inside the record.
- `sase bead list`: 1,166 plans recorded, 1,036 closed.
- Your Hassan-paper annotation, "Tale/epic plan frontmatter is missing 'why'?"
- The questions/retries/tales screenshot, `~/tmp/screenshots/20260624_074728.png`.

### 7. Supervise Goals, Not Agents — `how_i_use_sase` or `future` (new)

**Claim (draft):** Steve Yegge says to stop everything and read every finished agent's
response. With dozens of agents running, that doesn't scale. I should be checking on
goals, not on individual agents.

**Why a record:** These are your own words, from your annotation on the Gas Town manual:
"This feels wrong! You need to check on goals, not individual agents!" It answers the
problem every multi-agent post has to face, which is that human attention doesn't
scale. It is also a cleaner disagreement with Gas Town than the beads comparison.
`goals` (future) is about goal *sizes*. This record is about who, or what, gets your
attention.

**Evidence:**

- The goal ledger exists (`⌖<id>`; `docs/reference/work-units/goals.md`).
- `goals-host-binds`: "The host binds every LLM turn to exactly one goal before spawn …
  only a human settles."
- The `review` status is reserved for later workflows, so the attention UX is partly
  future work. Section it by how true the claim is today.

## Re-evaluated carry-overs and other candidates

### 8. Every Command Is a Record (ToolRuns) — `tools` (carried #10)

**Claim (draft):** When an agent tells me the tests passed, I want the receipt. Every
expensive command is a ToolRun with an owner, fingerprints, and output. Triage labels
failures NEW, KNOWN, or FLAKY without ever changing the exit code.

**New evidence since November:** The `guarded-recipes` decision says "instruction-led
adoption plateaued near 90% wrapped, and the remaining gap is structural". That is a
measured number behind the `memory` thesis that AGENTS.md files are not enough.
`receipts-prove-before-they-skip` makes ToolRuns the proof that host completion
consumes.

**When to skip it:** If you want only one record in `tools`, fold this into #1 as its
mechanism. Capacity is the more novel claim, and ToolRuns are how SASE enforces it.

### 9. Different Types of Tokens — `how_i_use_sase` (carried from Tier B, strengthened)

**Claim (draft):** Tokens aren't interchangeable. I spend frontier tokens on plans,
cheaper ones on code, and the cheapest on cleanup routines, and each lab's usage
windows decide who gets which job.

**What changed:** You wrote your own gloss next to the outline's "different types of
tokens" line: "cleanup (routines) · plan/code · size model aliases?". In `sase_blog.md`
you also asked to "Explain how you use the 'different types of tokens'!" Separately,
the "REFERENCE: AI daily brief" note (08-11) is the source of the `[00]` draft's
"Scarcity Is Coming For Our Robot Budgets" section, and no record uses it yet.

**Evidence:**

- Usage windows (glossary): Claude's five-hour, weekly, and weekly Fable windows, which
  are never merged.
- The `size-alias-effort-ladder` decision.
- A real anecdote from your `dev` work log on 2026-12-01: "Stashed research prompt on
  apollo (7m until Gemini 5h window resets)".

**Overlap:** `usage_limits_and_api_costs` is about *displaying* limits, and this record
is about *spending* them. Keep both, or merge them if Wave 3 drafting shows they say the
same thing.

### 10. Big Phases Lie — `how_i_use_sase` or `not_ready` (new)

**Claim (draft):** My agents are reliable on small work and overconfident on big work.
Every phase my planners sized *large* needed a rescue after claiming it was done.

**Evidence:** The overnight audit of the two "fix the next five most important task
beads" chains started 2026-11-17:

- All 3 *large* phases needed rescue. All 14 *small* and *medium* phases landed cleanly.
- The `sase` chain closed 0 of 5 target beads in 22 hours, while the `bob-cli` chain
  closed 15 of 20.

That is an honest second lesson: SASE works better on simpler codebases than on itself.
It pairs with `sase_is_too_complex`.

**Why it's worth a record:** It is a lesson with a scorecard, not a feature, and it
shows the overnight-chain workflow in one paragraph.

### 11. Naming Things — `not_ready` (carried #17, new motif)

**Claim (draft):** I'm bad at naming things, and I worry that points to a deeper
problem with the design.

**What changed:** The rename question now runs through three places: your
`recursive_sase_improvement` note ("With a different name than SASE?"), the draft first
line of §3 in `sase_blog_contents.md` ("And might never be… At least in its current form
and name."), and contents footnote [1], which is still TODO (pronunciation, and the
collision with Gartner's Secure Access Service Edge). The rename ledger also grew on
2026-11-25. A record lets the "might rename it" thread pay off in one place.

### 12. Turn < Session < Clan < Tribe — `turn` (carried #4)

**Claim (your 2026-08-01 note):** The term "sub-agent" doesn't cut it when referring to
agents that other agents run.

The section heading is a hierarchy that no record defines. If you think the section
intro will define it, append this as a dated note on `subagents_are_not_enough` instead
of making a record.

### 13. Changing the Engine Mid-Flight — `not_ready` (new)

**Claim (draft):** SASE is built by agents running on SASE, so every commit they land
can upgrade the tool underneath twenty other agents mid-turn.

**Evidence:**

- On 2026-11-03, a routine `sase update` fast-forward silently crashed three agents
  (Muse, Claude, and Codex) within 2.5 minutes. Downstream epic phases then waited about
  six hours with no error shown anywhere.
- The fixes: `docs/reference/agent-auto-restart.md` (a W1–W4 skew classifier), and
  launches, finalizers, and scheduler jobs that defer when they overlap a code swap
  (2026-11-20).

**Alternative:** Use it as a note on `recursive_sase_improvement`, the cost side of
"SASE's purpose is to build the next SASE".

### 14. Motion Isn't Progress — `not_ready` or `close` (carried #15, new data)

**Claim (draft):** SASE's commit and line counts are a lot of motion, and motion isn't
progress.

**New data:** Monthly commits went Feb 769 → Mar 1,659 → Apr 1,642 → **May 3,428** →
Jun 1,812 → Jul 2,191 → Aug 2,095 → Sep 1,890 → Oct 1,183 → **Nov 643**. You built a
commit-pace sparkline on 2026-12-02, so you are already watching this. Only capture the
record if you can say *why* the pace fell 80% (bigger landings? capacity? tokens?
deliberate?). The drop shouldn't go in the post without an explanation. The total is
17,340 commits at this checkout, so contents footnote [b] needs an update.

### 15. SASE Isn't Just for Code — `how_i_use_sase` (new, privacy-sensitive)

**Claim (draft):** Some of my SASE projects aren't software. Each area of my Obsidian
vault has a private SASE project that serves as the agent hub for that area's
questions, research, and tasks.

**Evidence:**

- `sase project list` shows `body`, `cash`, `dev`, `job`, `love`, and `nut` next to
  `sase` and `bob-cli`, all created between 2026-10-11 and 2026-11-07.
- `body/README.md`: "the agent hub for questions, research, and tasks concerning
  `~/bob/body.md`".

It pairs with `bob_task_events` (future).

**Caveat:** Name no areas in the post if you'd rather not. "Health, money, job search"
is already plenty.

### Tier B: capture only if a wave review shows a gap

- **Instructions Plateau at 90%** (`memory`). The `guarded-recipes` number as its own
  claim ("telling agents gets you to 90%; the last 10% needs a guard in code").
  Probably better as the evidence note on `memory` (AGENTS.md files are not enough) and
  on `mayor_vs_cockpit`.
- **Harnesses Disagree; Adapters Normalize** (`the_agent_cli`). Muse's wake is "an
  invisible, unbounded keep-alive", so each adapter turns off the CLI's own background
  features and enforces the single-turn contract (`adapters-normalize-harnesses`). It
  would also make you answer your own outline question about why SASE generalizes
  "skills, memory, provider interface, NOT hooks": "Why is that again?"
- **Alternations Are Vibe Evals** (`macros`). You answered "Yes to all of this!" on the
  outline's prompt-language bullet list. A note on `evals` or `agent_control_flow` is
  enough unless `evals` wants the screenshot (`~/tmp/screenshots/20260619_214831.png`).
- **Fighting Slop Mechanically** (`not_ready`). gem's November find, still unused:
  sunset feature-flag beads (23 overdue today), `toobig_split`, and `sase footprint`.
  The pre-blog tasks "Put all of the unstable stuff … behind feature flags!" and "Fully
  explore `sase footprint`!" show it is still on your mind.

## Notes for existing records (not new records)

1. **`agent_control_flow`:** Your note "Mention loop engineering and graph engineering
   at some point!" (08-11) has no home. The outline offered it as a lesson, and you
   approved the whole list ("Yes to all of this!"). Sources: Addy Osmani, *Loop
   Engineering* (2026-06-07), and Feng et al., *Graph Engineering in the Era of LLM
   Agents* (arXiv 2608.21156). Add the `%wait` screenshot
   (`~/tmp/screenshots/20260616_115015.png`) here too.
2. **`the_prompt_composer`:** The Vim-mode joke is **still lost**. Its annotation task
   was checked off on 2026-11-21, but no record contains "Vim". Paste the joke from
   `sase_blog.md` line 119.
3. **`jobs_are_deterministic`:** The open `sase_pre_blog` design question, "Routine jobs
   should never launch agents, only create beads?!", is a sharper version of this
   record's claim.
4. **`delete_stuff`:** Be honest about the irony. The record says hijacking should be
   deleted, yet 11-15 to 11-17 alone landed 41 hijack commits, 18 of them features
   (latch, recovery, canary). `sase footprint` is the tool that would justify
   the deletions.
5. **`audited_artifact_reads`:** Your outline annotation asks to "point to future work
   section for `sase artifact write/validate`!"
6. **`out_of_tokens`:** The legacy sign-off "No weasels; just work."
7. **`memory`:** Add the dated deletions from the November report, which are the
   evidence for "every wrong way possible": keyword memory (04-12 → 05-31), episode
   recall (05-23 → 06-15), and `keywords:` metadata (removed 07-13). Add
   `corpus-before-mechanism` as the lesson.
8. **`sase_is_a_meta_harness`:** The full provider list for the intro is agy, claude,
   codex, grok, muse, opencode, and qwen (`docs/reference/providers/`). The contents
   draft still says "Claude, Codex, Muse, Grok, and three others", and Pi and Hermes
   are queued.

## Hygiene findings

1. **`swes_build_the_software_factory` is sectioned `intro`.** The task that created it
   (completed 2026-12-03) says "The **conclusion** of the blog post should include my
   idea…". Either move it to `close`, or keep it in `intro` and add a note that the
   conclusion calls back to it.
2. **`microsoft_ceo_thinks_model_agnostic_architecture_is_good` is still in `turn`.**
   With #5's provider split as evidence, it fits better in `the_agent_cli` or `what`.
3. **`layers_of_prompt_management` still says "prompt input widget"** in its claim. It
   was renamed to prompt composer on 2026-11-25.
4. **`sase_blog_contents.md` still has the old eight-subsection spine** and the stale
   "~17K commits, ~2.9 million lines" footnote. It needs reconciling with the album's
   16 sections before the intro is drafted.
5. **The album snapshot for annotation** (`ref/notes/sase_blog_zettel_261203`) is
   blocked on `bob#^fix-ref-album-notes`. Regenerate it after you add new records, so
   the annotation pass sees them.

Library check for references cited above: 1 of 4 is already in your library, and none
are finished. *Beyond the Agent Harness* (arXiv 2611.06946) has been queued since
2026-12-03. Osmani's *Loop Engineering*, the Pragmatic Engineer "What is loop
engineering?" issue, and Feng et al. (arXiv 2608.21156) are not in `ref/`. If you want
them there: `bob ref create https://addyosmani.com/blog/loop-engineering/` and
`bob ref create https://arxiv.org/abs/2608.21156`.

## Ranked list of recommended new records

Format: **Title** (`stem`) · section · new or carried. Capture 1–7 before the Wave 1
review. Decide on 8–15 during the wave reviews.

1. **The Machine Is the Bottleneck** (`the_machine_is_the_bottleneck`) · `tools` ·
   new. Fills the only empty section and matches its "Compute" name. The OOM story
   makes it vivid.
2. **A Prototype Gone Wild** (`prototype_gone_wild`) · `not_ready` · carried. You
   approved the "What It Cost" section, and its Limitations half is the only part
   without a record. It has fresh numbers: 449 open task beads and 23 overdue flags.
3. **It Was Just My Pride** (`just_my_pride`) · `intro` · new. The drafted lede has no
   record, so no wave review will ever show it to you.
4. **Guardrails, Not Permission Prompts** (`guardrails_not_permission_prompts`) ·
   `gate` · new. Answers the safety question that `--dangerously-skip-permissions`
   raises. Draft it after, or alongside, the security audit.
5. **Every Commit Names Its Agent** (`every_commit_names_its_agent`) · `project` · new.
   668 of 671 commits since November were agent-landed. Muse 372, Codex 368, Grok 283,
   Claude 93.
6. **Tales, Epics, Legends, and Myths** (`tales_epics_legends_myths`) · `plan` · new.
   It is the Artifacts section's missing namesake, and the vocabulary has run through
   your notes since August.
7. **Supervise Goals, Not Agents** (`supervise_goals_not_agents`) · `how_i_use_sase` or
   `future` · new. Your own Gas Town annotation, backed by `goals-host-binds`.
8. **Every Command Is a Record** (`every_command_is_a_record`) · `tools` · carried. The
   ToolRun mechanism plus the 90% instruction plateau. Fold it into #1 if you want one
   `tools` record.
9. **Different Types of Tokens** (`different_types_of_tokens`) · `how_i_use_sase` ·
   carried. You asked for it twice and wrote your own gloss.
10. **Big Phases Lie** (`big_phases_lie`) · `how_i_use_sase` or `not_ready` · new.
    Every large phase needed a rescue, and every small or medium phase landed cleanly.
11. **Naming Things** (`naming_things`) · `not_ready` · carried. It now carries the
    "might rename SASE" thread that recurs in three notes.
12. **Turn < Session < Clan < Tribe** (`sub_agent_doesnt_cut_it`) · `turn` · carried.
    Or append it as a note on `subagents_are_not_enough`.
13. **Changing the Engine Mid-Flight** (`engine_mid_flight`) · `not_ready` · new. Or
    use it as the cost note on `recursive_sase_improvement`.
14. **Motion Isn't Progress** (`motion_isnt_progress`) · `not_ready` or `close` ·
    carried. Only capture it if you can explain the 80% drop in commit pace from May to
    November.
15. **SASE Isn't Just for Code** (`not_just_code`) · `how_i_use_sase` · new. It is
    privacy-sensitive, so describe the areas generically.
