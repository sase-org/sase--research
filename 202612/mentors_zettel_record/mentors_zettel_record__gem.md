# Mentors Zettel for `sase_blog_zettel`: Recommended Claim and Section

> **Research question:** What are the best possible **claim** (1–4 sentences) and **section** for the new `Mentors` record note planned for `~/bob/sase_blog_zettel/` (task `^record-mentors` in `~/bob/sase_blog.md`), grounded in the `bob-cli` `"record note"` contract, the current album structure, Bryan's annotations, and SASE `HEAD`?

---

## Executive Summary

- **Recommended section:** `not_ready` (**🛑 Why SASE is still NOT ready?**) — with `project` (**💾 VCS**) as the clear runner-up if you prefer pairing failure stories inside their home §1 abstraction section.
- **Recommended title & stem:** `Mentors` (`mentors.md`) — matching `^record-mentors` (`Add a record for "Mentors" to [[sase_blog_zettel]]!`) rather than locking the title to `"My Reviewers Were Too Noisy"`.
- **Recommended claim (3 sentences, 79 words):**
  > I built Mentors — automated AI code-review agents triggered by file and diff rules, with a dedicated TUI review modal — and eventually turned them off. Review noise costs far more in an agentic loop: a person waves off a nit in seconds, while noisy AI reviewers burn triage time or spin agents into extra commits and fresh review rounds. Without real noise controls — verifier filtering, round caps, and reviewer evals — thousands of lines of mentor code now sit unused in SASE.

Mentors is **not** a currently active SASE workflow you can present straight-faced as part of your daily stack — it is a heavily built, twice-designed (~10K LOC, 234 commits) automated code-review subsystem that you turned off four months ago. Framing the record honestly around *what you built, why review noise broke it, and why it sits dormant today* turns an abandoned feature into one of the most credible, earned lessons in the launch post.

---

## 1. Context From `^record-mentors` and `bob-cli`'s Record Note Contract

### What `^record-mentors` signals

In `~/bob/sase_blog.md`, four record tasks were created during the same 15-minute pomodoro on the morning of 2026-12-04 (`~/bob/2026/20261204.md:79-87`):

- `^wait-record`: `Add "The Wait Directive" to "Prompt Macros" section!`
- `^record-alternations`: `Add record for "Alternations" to "Prompt Macros" section!`
- `^agent-hijack-record`: `Add "Agent Hijack" record to "turns" section of [[sase_blog_zettel]]!`
- `^record-mentors`: `Add a record for "Mentors" to [[sase_blog_zettel]]!`

Two things stand out:

1. **Origin:** Earlier that morning, while finishing `~/bob/ref/chat/sase_blog_zettel_album_additions.md`, you highlighted `My Reviewers Were Too Noisy` (line 168), which traced back to your own comment on Anthropic's code-review post (`~/bob/ref/blogs/solving_code_review_at_anthropic.md:135-140`).
2. **Intentional openness:** Unlike the other three tasks, `^record-mentors` intentionally omits a section — even though the November report had suggested `project` (`💾 VCS`) — and broadens the topic label from `"My Reviewers Were Too Noisy"` to `"Mentors"`. That makes sense: no other record in the 61-zettel album mentions Mentors (or Patches), so the record has to introduce what Mentors are *and* land the lesson.

### Constraints from `bob-cli`'s `Record Note` contract and `sase_blog_zettel.md`

From `bob-cli`'s `glossary:record-note` strand and `docs/records.md`, combined with `~/bob/sase_blog_zettel.md`:

- **File shape:** `~/bob/sase_blog_zettel/<stem>.md` with `parent: "[[sase_blog_zettel]]"`, `type: "[[record]]"`, `title`, `status: seed`, `claim`, `section`, `created`, a Bob-managed walk line, optional `## Draft` (prose pasted into `sase_blog_contents.md`), and optional dated `## Notes` (no checkboxes — checkboxes fail `bob records check` with `record_checkbox`).
- **How `claim` renders everywhere:**
  - Inline in `~/bob/sase_blog_zettel.md`'s `[!records]` index (`[[sase_blog_zettel/mentors|Mentors]] — 🌱 Seed · <claim>`).
  - Automatically promoted to a featured blockquote on the section's generated Album Track page (`tracks/section/<key>.md`) because `claim` is a scalar `Text` field without `suggest` whose longest value in the album exceeds 80 characters (`docs/records.md:232-234`).
  - Displayed as a column in `sase_blog_zettel.base`.
  - Therefore `claim` must be a single clean YAML string (no embedded newlines), self-contained for a first-time reader, written in your first-person voice (never a meta-instruction like "Quote X"), and free of volatile exact counts that rot before publish day.
- **How `section` behaves:** `section` is a required single-value `Choices` field with 16 keys, and the album sets both `walk_by: section` and `index_group_by: section`. The stored key (e.g., `not_ready`, not the emoji label) controls index grouping, `[n`/`]n` walk order, `[N`/`]N` group-head jumps, and track-page membership. Changing a record's `section` later is cheap (`bob records update`), while the article spine (`sase_blog_contents.md`) remains the sole authority for final heading order and transitions.
- **Multi-sentence precedent in this album:** While the original Nov 12 guide suggested one sentence, your recent Dec 3–4 records comfortably use 2–3 crisp sentences when an abstraction needs setup + mechanism + payoff — notably `glossary_and_decisions_memory_webs` (3 sentences, 58 words), `swes_only_build_factories_now` (3 sentences, 44 words), `one_workspace_per_agent` (2 sentences, 43 words), and `remote_machines` (2 sentences, 36 words). Mentors needs that same 3-beat arc: **what I built → why noise broke it → what remains today**.

---

## 2. Factual Ground Truth: What Mentors Actually Are and What Happened to Them

Before drafting a public claim, it helps to verify the exact arc of Mentors against SASE `HEAD`, git history, local telemetry, and your vault notes. One important factual nuance emerges immediately that earlier summaries glossed over.

### Timeline and architecture

1. **Origin (Dec 2025 – Jan 2026, Google / `gai` era):** Inspired by `MentorScript` in Hassan et al.'s SASE paper (`arXiv:2509.06216`; see `~/bob/sase_ideas.md:149`: *"Replace QA agents with parallel MentorScript agents that run after ANY change based on triggers"* and `~/bob/prompts/sase_mentors.md`). Built around CLs / ChangeSpecs (now **Patches**).
2. **v1 (Jan – Feb 2026): Direct-edit proposals.** Matching profiles ran background agents after hooks passed and **directly edited files to create commitless proposals** (`PASSED` = no edits, `FAILED` = edits made). Already in Jan 2026 your notes show noise friction (`~/bob/now_sase.md:120`: *"Add tight guidelines on when each mentor should make NO changes!"*).
3. **v2 Redesign (Mar 21 – Apr 2026): Read-only structured JSON + TUI review modal.** Driven by `~/bob/prompts/better_mentors.md`, this was a major engineering investment — **139 commits in March 2026** and **55 in April** out of **234 total mentor-related commits** in `sase`:
   - Stopped letting mentors directly edit files or create proposals.
   - Config-driven `mentor_profiles` with project scoping, `role`, and typed `focus_areas` matched by `file_globs`, `diff_regexes`, `amend_note_regexes`, or `first_commit` (`docs/reference/automation/mentors.md`).
   - Structured JSON comments (`error` / `warning` / `suggestion` with `file_path`, `line_number`, `description`) self-checked by `sase comments`, plus file snapshots saved at review time (`~/.sase/mentors/...-files.json`).
   - A full TUI **Mentor Review modal** (originally `,m`, moved to `,C` on 2026-06-30 in `0edfb846b2` so Model Overrides could take `,m`) with syntax-highlighted snippets, read-tracking (`■`/`□`), per-comment `Space` partial approvals, batched `#make_mentor_changes` apply (`a` propose / `A` commit), and auto-kill of stale mentors when a newer commit lands.
4. **Dormancy and removal from config (Jun – Dec 2026):**
   - Commit activity fell off a cliff after May (May: 16, Jun: 2, Jul: 1, Aug: 4, Oct: 2, Nov: 1).
   - On **2026-08-09** (`21da671e2b`), you deleted `mentor_profiles` (`gotchas` and `complete`) from `sase/sase.yml`: `chore: Remove obsolete / old xprompts and mentor_profiles config fields`.
   - **Verified live state on this machine (2026-12-04):**
     - `sase config show -k mentor_profiles`: **not configured anywhere** (`Key not found`).
     - `~/.sase/mentors/`: **0 files**.
     - Local `.sase` Patch files across all projects (including 307 archived `sase` Patches since July 2026): **0 Patches with `MENTORS:`**.
     - `sase footprint` (recording since 2026-07-06): **0 uses** across all 8 cataloged mentor surfaces (`auto:axe.hooks.mentor_checks`, `cli:config.mentor-match`, `macro:mentor`, `macro:make_mentor_changes`, `tui:leader.review_mentors`, `tui:leader.kill_mentors`, `tui:fold.cycle_mentors`, `tui:fold.toggle_mentors`).
     - **Codebase footprint still carried at HEAD:** **5,414 lines** across 20 files in `src/sase/` + **4,543 lines** in mentor test files (**9,957 lines total**), plus Rust query/wire/parser plumbing in `sase-core`, full reference & guide docs, and the `mentor_checks` job still registered in the 5-second `hooks` routine (`src/sase/default_config.yml:1361`).

### The two compounding reasons Mentors stopped earning their keep

1. **Review noise in an agentic loop (your own diagnosis).** Reading Addy Osmani's *How the Claude Code team does code review* (`~/bob/ref/blogs/solving_code_review_at_anthropic.md:135-140`, read 2026-10-23), you highlighted:
   > *"Noise costs more when the author is an agent. A person can wave off a nit in seconds. An agent fixes it, which means another commit and another round of review."*
   And commented: **"This feels like the problem I was having with mentors."**
   Look also at the exact defenses you highlighted in that same article: separate **verifier agents voting on findings** and A/B-tested filters dropping style/cleanup nits (pp. 7–8), a **3-round cap** + **diff-only re-review** + **no repeat findings** (p. 11), short owner-written `REVIEW.md` rubrics (p. 7), and **reviewer evals grown from real incidents** (pp. 10, 16). SASE built the plumbing and UI for mentors, not that signal-filtering and eval layer. External empirical work already cited in your reading-list research corroborates this: Chowdhury et al. (MSR 2026, `arXiv:2604.03196`) found PRs reviewed only by code-review agents merge 45.2% vs. 68.4% for human-reviewed PRs, with 60.2% of closed agent-only PRs sitting in the 0–30% signal band; Lisanne Bainbridge's *Ironies of Automation* (1983) names the leftover triage tax on the human operator.
2. **Workflow shift from PRs/Patches to trunk-based commits.** Mentors only trigger on reviewable Patches (`Ready` or `Mailed`). As verified in the Oct 1 *Harness Engineering* audit (`openai_harness_engineering_vs_sase`), your own `sase` development shifted to pushing straight to `master` (1,897 commits in 30 days, 0 merge commits, 0 configured mentor profiles). So the pendulum swung from *too-noisy PR reviewers* all the way to *no automated review at all on trunk commits*.

### Crucial accuracy check for the claim

An earlier November draft claim wrote: *"Automated reviewers (mentors) hurt more than they helped, because an agent fixes every nit, and each fix means another commit and another review."*

Watch out for a subtle inaccuracy there if an alert reader checks `docs/reference/automation/mentors.md`: **v2 mentors do not autonomously edit files.** In v1 they did (creating direct proposals); in v2 you moved to human-gated `Space` acceptance in the `,C` modal before `#make_mentor_changes` runs. Yet noise still hurt in both versions:
- In **v2**, noisy comments burn **human triage attention** in the review modal, and every accepted batch still triggers another commit and another full mentor pass;
- In **v1** (and any automated apply loop), an agent literally chases nits into extra commits and re-review loops.

Phrase the claim so it stays **100% faithful to both v1 and v2** — *"burn triage time or spin agents into extra commits and fresh review rounds."*

---

## 3. Section Evaluation

The album currently holds **61 seeds across 16 required sections** (`~/bob/sase_blog_zettel.md`). Every plausible home for Mentors is evaluated below against (a) what the section argues in `sase_blog_contents.md`, (b) truthfulness to `HEAD`, (c) scope boundaries with `## Later Posts`, and (d) active restructuring tasks in `sase_blog.md`.

| Section key (label) | Current count | Fit verdict | Why it works — or why it doesn't |
| --- | ---: | --- | --- |
| **`not_ready`** (🛑 Why SASE is still NOT ready?) | 3 | **#1 Recommended** | Matches HEAD truth (turned off, ~10K LOC dormant, 0 Footprint hits since July); directly honors the spark (`My Reviewers Were Too Noisy`); requires zero Patch/ChangeSpec detour; bridges `ai_slop` ("unused features") and a genuine unsolved engineering gap (low-noise automated code review at agent velocity). |
| **`project`** (💾 VCS) | 4 | **#2 Runner-up** | Domain home for diffs/PRs/code review (sits near `monorepo_tools_are_trending`, which mentions "reviewing code changes"), and mirrors your habit of placing honest caveats inside §1 subsections (`skills_should_be_procedural_memories` in `memory`, `the_prompt_composer` in `macros`). **Friction:** all 4 current `💾 VCS` records are active trunk/workspace mechanics; none introduces Patches (deferred to `## Later Posts` → `ChangeSpec`), and putting a turned-off feature inside §1 *What is SASE?* invites confusion about what SASE actively does today. |
| **`automation`** (⚙️ Services) | 1 | **#3 Weak fit** | Docs put Mentors under `docs/reference/automation/mentors.md` and `mentor_checks` is a scheduler job — **but** `sase_blog.md:33` has an active task (`^merge-service-plugins`) to merge *Services* and *Plugins* into a new **"Configuration"** section. Placing a code-review-noise story in `automation` fights your own pending restructure. |
| **`future`** (🔮 Future Work) | 9 | **Not recommended** | Already the heaviest section in the album (9 records); Mentors is a twice-built, 234-commit shipped subsystem, not hypothetical future work; `delete_stuff` already owns the "delete unused features" angle there. |
| **`how_i_use_sase`** (🔍 How I use SASE) | 2 | **Not recommended** | Factually misleading — you do not use Mentors today (0 profiles, 0 runs since July). |
| **`gate`** (🚦 Gates) | 2 | **Not recommended** | Technically wrong: Mentors do not use SASE's durable gate bundle (`~/.sase/interaction_requests/`); they write to `~/.sase/mentors/` and use a dedicated modal. |
| **`plan`** (🎨 Artifacts) | 6 | **Not recommended** | Covers plans, beads, links, audited reads, and sidecar storage — not automated code review. |

### Why `not_ready` beats `project` (`💾 VCS`)

1. **Radical honesty with zero misrepresentation:** `§1 What is SASE?` introduces what SASE *is* (`sase_is_many_abstractions`: *"an aggregate of useful abstractions"*). `§3 Why SASE is still NOT ready?` is your confession-and-lessons section (`sase_is_too_complex` = *"My biggest failure in building SASE..."*, `ai_slop`, `fighting_slop`). Mentors is both an unsolved hard problem in SASE *and* Exhibit A of `ai_slop`'s "unused features" category confirmed by `sase footprint`.
2. **Protects `§1.7 VCS` from Patch/ChangeSpec scope creep:** `sase_blog.md:205-208` explicitly parks `ChangeSpec` (`Hooks`, `Mentors`, `Reviewer Comments`) under `## Later Posts` (and `docs/blog/posts/changespecs-in-practice.md` already holds that deep dive). Keeping Mentors in `not_ready` lets you tell the crisp, universal AI-code-review lesson in one paragraph without first having to teach the reader what a Patch is or why Mentors don't run on trunk commits.
3. **Sharp contrast with `^agent-hijack-record`:** On `sase_blog_zettel_album_additions.md:177`, you commented *"This might be ready now"* on Agent Hijack and placed it in `turns`. By contrast, you highlighted **"My Reviewers Were Too Noisy"** for Mentors, left the section open, and have 0 active mentor profiles at `HEAD`.
4. **Strengthens `not_ready` itself:** Today all 3 records in `not_ready` are about codebase complexity and slop. Adding Mentors elevates `not_ready` from "my code got messy" to "here is a concrete, non-obvious systems lesson about agentic software engineering that SASE still hasn't solved."

**When to override and choose `project` (`💾 VCS`) instead:** Only if, during spine assembly, you decide `§1.7 VCS` should explicitly cover the *commit + review* lifecycle alongside `monorepo_tools_are_trending` and `host_owned_completion` — and you're comfortable telling the reader inside §1 *"I built this for PRs, hit the noise wall, and turned it off."*

---

## 4. Claim Options Compared

All variants below are written in your first-person voice, stay accurate to both v1 and v2, avoid undefined Patch jargon, and avoid hard-coding volatile exact line counts inside the claim itself.

| Option | Length | Best section | Claim text | Trade-off |
| --- | --- | --- | --- | --- |
| **A (Recommended)** | 3 sentences (79 words) | `not_ready` | *I built Mentors — automated AI code-review agents triggered by file and diff rules, with a dedicated TUI review modal — and eventually turned them off. Review noise costs far more in an agentic loop: a person waves off a nit in seconds, while noisy AI reviewers burn triage time or spin agents into extra commits and fresh review rounds. Without real noise controls — verifier filtering, round caps, and reviewer evals — thousands of lines of mentor code now sit unused in SASE.* | Complete 3-beat arc (what → why it failed → honest current state + missing layer). Mirrors `glossary_and_decisions_memory_webs` in cadence and density. |
| **B (Tighter 2-sentence)** | 2 sentences (56 words) | `not_ready` or `project` | *I built Mentors — automated AI code-review agents with file/diff triggers and a TUI review modal — and eventually turned them off because they were too noisy. Review noise costs far more in an agentic loop, where nits either burn human triage time or spin agents into extra commits and fresh review rounds.* | Punchier in the `[!records]` index table; leaves the missing defenses (verifier voting, round caps, evals) and unused-code payoff for `## Notes` and `## Draft`. |
| **C (1-sentence zettel purist)** | 1 sentence (35 words) | `not_ready` or `project` | *I built automated AI code reviewers ("mentors") into SASE and eventually turned them off: in an agentic loop, noisy nits don't get waved off in seconds — they burn triage time or trigger whole new commit-and-review rounds.* | Maximum index scannability; slightly undersells how substantial the subsystem was (v2 modal, structured JSON, ~10K LOC) and omits what's needed to fix it. |
| **D (`💾 VCS`-angled)** | 3 sentences (76 words) | `project` | *SASE includes Mentors — profile-matched AI code-review agents that inspect diffs and surface structured findings in a TUI review modal — though I eventually turned them off. Review noise costs far more when the author is an agent: nits burn triage time or trigger extra commits and fresh review rounds, and mentors only ran on PRs once my own workflow moved to trunk commits. Getting automated review right takes verifier filtering, round caps, and evals that SASE doesn't have yet.* | Smoothly fits `§1.7 VCS` by leading with what SASE includes and naming the PR-vs-trunk workflow gap directly in the claim. |

**Why Option A wins:** Compared to Option B/C, Option A earns its third sentence by naming the exact architectural missing pieces (verifier filtering, round caps, reviewer evals — straight from your Anthropic highlights) *and* landing the `not_ready` punchline (thousands of lines sitting unused in SASE), which immediately connects to `ai_slop` and `fighting_slop` (`sase footprint`). Compared to Option D, it avoids cramming the PR-vs-trunk workflow explanation into the headline claim (keeping that clean supporting context in `## Notes`).

---

## 5. Supporting Material for `## Notes` (Ready to Capture)

Everything below belongs in dated `## Notes` on the record — not crammed into `claim:`:

- **Lineage & scale:** Inspired by `MentorScript` in Hassan et al. (`arXiv:2509.06216`; `sase_ideas.md:149`). Two full generations across 234 commits (139 in March 2026 alone): v1 directly edited files into commitless proposals; v2 (`prompts/better_mentors.md`) switched to config rubrics (`role` + `focus_areas`), read-only JSON checked by `sase comments`, file snapshots, and a full TUI review modal (originally `,m`, bumped to `,C` on 2026-06-30 so Model Overrides could take `,m`) with `Space` partial approvals and batched `#make_mentor_changes` apply.
- **Receipt of dormancy (re-verify on publish day):** Deleted `mentor_profiles` (`gotchas`, `complete`) from `sase/sase.yml` on 2026-08-09 (`21da671e2b`). At `HEAD` (2026-12-04): 5,414 lines across 20 files in `src/sase/` + 4,543 lines in mentor tests (~9,957 LOC), 0 configured profiles, 0 files in `~/.sase/mentors/`, 0 `MENTORS:` entries across 307 archived `sase` Patches since July, and 0 uses across all 8 mentor surfaces in `sase footprint`. Connects directly to `ai_slop` ("unused features") and `fighting_slop` (`sase footprint`).
- **Primary citation (already read):** Addy Osmani, *How the Claude Code team does code review* (`[[ref/blogs/solving_code_review_at_anthropic]]`, read 2026-10-23) — highlight *"Noise costs more when the author is an agent. A person can wave off a nit in seconds. An agent fixes it, which means another commit and another round of review."* + comment *"This feels like the problem I was having with mentors."* Also highlights Anthropic's fixes: parallel bug hunters + separate verifier voting + A/B-tested nit filters, 3-round cap, diff-only re-review, no repeats, short `REVIEW.md`, incident-grown reviewer evals.
- **Compounding workflow shift:** Mentors only run on reviewable Patches (`Ready` / `Mailed`); once SASE development shifted to direct trunk commits on `master` (Oct 1 *Harness Engineering* audit: 1,897 commits in 30 days, 0 merge commits), commits stopped getting automated review altogether.
- **Secondary evidence:** Chowdhury et al. (MSR 2026, `arXiv:2604.03196`: 45.2% vs. 68.4% merge rate; 60.2% of closed agent-only PRs in 0–30% signal band); Bainbridge (1983, *Ironies of Automation*, triage tax).
- **Later-post boundary:** Keep the full Patch/profile/modal mechanics out of this launch post; link to or defer to the planned ChangeSpec/Patches post (`docs/blog/posts/changespecs-in-practice.md`).

---

## 6. Recommended Claim and Section

### Recommended Section

**`not_ready`** (**🛑 Why SASE is still NOT ready?**)

*(Runner-up: `project` / **💾 VCS**, only if you want `§1.7 VCS` to pair commit mechanics with your code-review lesson inside §1.)*

### Recommended Claim

> I built Mentors — automated AI code-review agents triggered by file and diff rules, with a dedicated TUI review modal — and eventually turned them off. Review noise costs far more in an agentic loop: a person waves off a nit in seconds, while noisy AI reviewers burn triage time or spin agents into extra commits and fresh review rounds. Without real noise controls — verifier filtering, round caps, and reviewer evals — thousands of lines of mentor code now sit unused in SASE.

### Ready-to-preview `bob capture` payload

```text
Mentors @sase_blog_zettel/^mentors
- status:: seed
- section:: not_ready
- claim:: I built Mentors — automated AI code-review agents triggered by file and diff rules, with a dedicated TUI review modal — and eventually turned them off. Review noise costs far more in an agentic loop: a person waves off a nit in seconds, while noisy AI reviewers burn triage time or spin agents into extra commits and fresh review rounds. Without real noise controls — verifier filtering, round caps, and reviewer evals — thousands of lines of mentor code now sit unused in SASE.
```

After creating the record, add `→ [[sase_blog_zettel/mentors|Mentors]]` under `## 3. Why SASE is still NOT ready?` in `~/bob/sase_blog_contents.md` (and wire it into `sase_blog_drafts.md` when `^plan-sase-blog-drafts` runs).
