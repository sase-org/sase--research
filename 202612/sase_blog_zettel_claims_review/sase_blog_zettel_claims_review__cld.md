# SASE Blog Zettel Album: Critique and Revision Plan (cld)

**Question:** Review and critique the content planned so far for the SASE blog post, as
captured in the 65 record notes ("zettels") of the `sase_blog_zettel` album, and
recommend what to change.

**Inputs read:** every record in `~/bob/sase_blog_zettel/` (65), the generated section
and status tracks, the album note (`sase_blog_zettel.md`, schema and index), the project
note `sase_blog.md` (tasks, notes, screenshot list, "Later Posts"),
`sase_blog_contents.md` (outline and intro draft), `sase_blog_drafts.md` (wave plan),
`sase_blog_annotations.md`, `sase_blog_0_legacy_notes.md`, and the linked ref notes
(SASE paper, *Beyond the Agent Harness*, the Satya Nadella and Harjot Gill podcast
refs). The bob-cli glossary web (`album-note`, `album-track`, `album-card`,
`record-note`, `record-card`) gave the album and record semantics.

**Fact-checking:** I checked each feature claim against the `sase` checkout (source,
`docs/`, `pyproject.toml`, git history, glossary), your local `sase footprint` usage
ledger, and public sources for every comparative or "first" claim. I deliberately did not
open earlier swarm outputs under `202612/sase_blog_*`, so this critique stays
independent.

---

## TL;DR

1. **The material is rich, but the post has no thesis yet.** The zettels support at least
   six different "why SASE" stories: pride, the SASE paper, the software factory, the
   next SASE, determinism, and tree shaking. One idea already runs through about 17
   zettels: *push everything that can be deterministic out of the model and into a host
   that owns waits, gates, retries, and records*. Make that the spine.
2. **It is far too long for one post.** 65 seeds across 15 sections works out to roughly
   10–15K words. Published as one post, that is a book chapter. Mark about 25 zettels
   `later` (most already fit the "Later Posts" list in `sase_blog.md`) and cut about 6.
3. **Several claims are stale, contradict each other, or overclaim.**
   - **Stale:** "Agents Launch Agents" is filed under Future, but it shipped on
     2026-07-06 as `LaunchApproval` + `/sase_run`. "Model Alias Pools" says "should",
     but `|` pools, `||` fallbacks, and weights all exist.
   - **Contradictory:** "Delete Stuff" names agent hijacking as a deletion candidate,
     while "Agent Hijack" showcases it. Footprint records **1** human TUI hijack in its
     whole recorded window.
   - **Overclaimed:** the claim that "even those at labs don't have" multi-provider
     swarms runs into GitHub Agent HQ and Karpathy's llm-council.
4. **"Meta-harness" is now a crowded word.** Databricks' Omnigent (2026) calls itself
   "a meta-harness" for Claude Code and Codex, and Lee et al.'s *Meta-Harness* paper
   (Mar 2026) uses the term for automatically optimizing harnesses. The post must say
   how SASE differs, or readers will decide for you.
5. **The voice drifted.** The 34 claims written before Dec 3 contain 0 em-dashes and 0
   semicolons. The 31 written Dec 3–4, during the research-swarm "additions" rounds,
   contain 14 em-dashes and 6 semicolons. Those newer claims are often the sharpest
   ideas, but they don't read like you. The album's own contract is "in my own voice."

---

## 1. State of the album (numbers)

| Metric | Value |
|---|---|
| Records | 65, **all `seed`**; `draft`/`ready`/`placed`/`later`/`cut` are all empty |
| Records with a `## Draft` body | **1** (`skills_should_be_procedural_memories`) |
| Records covered by the `sase_blog_drafts` 7-wave plan | 28. **37 records** (everything added since Nov 23) have no draft/cut task |
| Records missing from `sase_blog_contents.md` | `agent_hijack`, `alternations`, `mentors`, `the_wait_directive` |
| Outline vs album drift | The outline still has separate "1.9 Services" and "1.10 Plugins"; the album merged them into `automation` ("Config + Services + Plugins") |
| Claim length (words) | min 8 / median 28 / max 109 (`bob_task_events`) |
| Claims containing hedges ("should", "seems", "I think", "maybe", "one day", "?") | 17 |
| Section sizes | Intro 3 · What 6 · Macros 6 · Agent CLIs 4 · Memory 3 · Turn 8 · Gates 2 · Artifacts 6 · VCS 4 · Tools 2 · Config 3 · How I use 2 · Not ready 3 · Future 9 · Close 4 |

**What this says about process:** the album has grown for three weeks without anything
moving out of `seed`. The wave plan predates half the album, and its first-wave tasks
already show rotten/kept logs. Collection is not the bottleneck any more. Triage and
drafting are (§9).

---

## 2. The central problem: pick one thesis

These are the candidate theses I found, with the zettels that carry each one:

| Candidate thesis | Carried by |
|---|---|
| A. "I built it out of pride, to take back control" | `sase_blog_contents` intro paragraph |
| B. "SASE realizes the SASE paper's vision" | `inspired_by_the_sase_paper` |
| C. "Our job is now to build the software factory" | `swes_build_the_software_factory`, `swes_only_build_factories_now` |
| D. "SASE's purpose is to build the next SASE" | `recursive_sase_improvement` |
| E. **"Push everything deterministic out of the model; let a host own the control plane"** | `mayor_vs_cockpit`, `agents_are_single_turn`, `a_gate_never_blocks_an_agent`, `plan_mode_is_a_gate`, `finalizers`, `agent_control_flow`, `alternations`, `the_wait_directive`, `model_alias_pools`, `auto_retry_agent_failure`, `jobs_are_deterministic`, `host_owned_completion`, `commit_tags`, `every_command_is_a_record`, `the_machine_is_the_bottleneck`, `audited_artifact_reads`, `glossary_and_decisions_memory_webs` (≈17) |
| F. "Here's some jelly that fell out of the tree" | `tree_shaker_not_a_jelly_maker`, `breadth_and_depth` |

**Recommendation:** use C as the frame, E as the spine, and F as the tone.

> If building the software factory is the job now, the most important design decision
> in that factory is *where the model stops and boring code starts*. SASE is a year of
> experiments on that line. Here's what fell out.

Why E, specifically:

- **It is the most differentiated idea.** Gas Town, Omnigent, the Codex app, and Agent HQ
  all orchestrate agents. Few of them make "agents are single-turn and the host owns
  every wait" a first principle.
- **It fits the vocabulary the field is converging on.** Lei Hua's *Beyond the Agent
  Harness* (already in your refs, still `status: next`) gives you a citable boundary
  test. A mechanism confined to one run belongs to the agent harness; one that
  coordinates runs or hands state between them belongs to the factory harness. SASE's
  single-turn model is that boundary made mechanical.
- **It turns the "not ready" section into an argument instead of a confession.**
  `sase_is_too_complex` says your biggest failure was not designing a complexity policy
  up front. In thesis terms, you applied deterministic guards to agent control flow but
  not to the codebase itself. `symvision`, `toobig_split`, `footprint`, and feature flags
  are the late attempt to do that. That is a lesson readers can take away, not just an
  apology.
- **D stays as a one-liner.** "v1 exists to build v2" also reconciles D with F: SASE v1
  may never be ready, but v2 is the point.
- **A works as the opening paragraph, not the thesis.** It is good, honest writing; keep
  it.

---

## 3. Structure, length, and positioning

### 3.1 Ordering problems

- **Macros come before readers know what an agent turn is.** Alternations "launch one
  agent per branch", `%wait` parks a launch, and `#fork` continues a session. All three
  presuppose the turn/session model, which is introduced three sections later.
- **Coordination ideas are spread across four sections:** `agent_control_flow` and
  `%wait` (Macros), `#fork` and subagents (Turn), `agents_launch_agents` (Future), and
  `research_swarms` (How I use).
- **"How I use SASE" comes 12th of 15.** It is the concrete story readers need first.
  You already have a blocked task to pick a single bob-cli feature to showcase end to
  end, and that should be the worked example right after "What is SASE?". Introduce
  each term just in time as the story reaches it.
- **Several sections are thin or mostly product-tour material.** Gates (2) belongs inside
  Turn: "the host owns the wait." Tools (2) and Agent CLIs (4) are mostly product tour.
  Not ready (3), Future (9), and Close (4) together make 16 zettels of hedging and
  roadmap at the end of the post.
- **The section title "Turn < Session < Clan < Tribe" implies a containment chain that
  doesn't exist.** Per the glossary, a tribe is "a user-facing label for related agents
  across clans and sessions." A hood is a name prefix. Neither contains the others.

### 3.2 Length budget

At about 150–200 words per placed zettel plus transitions, 65 zettels land at 10–15K
words. For comparison, your published launch post is about 2.9K words and the
`[00] Missing Operating Layer` draft is about 5.5K. **Target 5–6K words, with about 30–38
zettels placed.** `sase_blog.md` already lists Later Posts, and most of the overflow
fits them cleanly:

| Later post (already in `sase_blog.md`) | Zettels to mark `later` |
|---|---|
| Beads and SDD | `plans_that_scale`, `bead_lifecycle`, `beads_and_birds`, `artifact_links`, `repos_vs_directories`, `files_not_tracked_by_a_vcs` |
| ChangeSpec / Mentors / Reviewer comments | `mentors`, `host_owned_completion`, `monorepo_tools_are_trending` |
| SASE's architecture (pluggable agent CLI / VCS) | `everything_is_a_plugin`, `agent_cli_installs_and_updates` |
| Memory | (keep a short memory section here; the deep dive goes later) |
| (bob post, not yet on the list) | `bob_task_events` |

### 3.3 Relationship to what's already on sase.sh

`docs/blog/posts/structured-agentic-software-engineering.md` is **published**
(2026-07-08, no `draft:` flag), and the blog index calls it "the launch post." It
already covers `tmux_ai_window` and the Boris Cherny method (your `what_came_before`),
"SASE Wraps Agent CLIs, Not Models" (your `sase_is_a_meta_harness`), Macros, the Agents
tab, and install steps. Nine more series posts (`[00]`–`[09]`) sit in the repo as
`draft: true`.

The new post therefore has to declare its relationship to that one. Is it a replacement
at the same URL, or "SASE, a year in", a retrospective of ideas worth stealing? I
recommend the retrospective framing. It avoids retelling the launch post and matches
the tree-shaker close. Either way, decide what happens to the nine drafts. One of your
own notes already says to remove the blog series page.

There is also a tension to resolve. The close says SASE was never claimed "ready for…
even individual use." The published launch post and the Get Started guide invite
installation. Pick one message.

---

## 4. Per-zettel audit

Verdicts:

- **Lead:** a headline idea.
- **Keep:** fine as is, perhaps tightened.
- **Rewrite:** the idea is good but the claim is wrong, unclear, or off-voice.
- **Merge:** fold into the named zettel.
- **Later:** move to a later post.
- **Cut.**

### Intro, What is SASE?

| Zettel | Verdict | Why |
|---|---|---|
| `inspired_by_the_sase_paper` | **Rewrite** | Turn the bare citation into a mapping (§6.2). You already highlighted "CRP… This is a LOT like gates!" Your TUI package is literally named `ace`, after the paper's Agent Command Environment. Showing the mapping is far stronger than saying "inspired by." |
| `swes_build_the_software_factory` | Merge ↔ `swes_only_build_factories_now` | Intro and close make the same claim at two intensities. Either escalate deliberately (intro: "crucial"; close: "the only job") or keep one. "Software factory" is already a crowded term (§6.1), so define yours. |
| `what_came_before` | **Rewrite** | "The standard stages" are never named. Merge with the 0–4 ladder in `research_swarms` so the post has one progression, not two. Contrast it with Dan Shapiro's well-known "Five Levels" (spicy autocomplete → dark factory), or readers will do it for you. Keep `tmux_ai_window` to one line, since the launch post already tells that story. |
| `breadth_and_depth` | Merge → intro/close | This is a framing remark, not a section claim. "A little attention goes a long ways nowadays" is unclear: attention to what? |
| `mayor_vs_cockpit` | **Lead / Rewrite** | This is the thesis in one line, but "cockpit" is never explained. Be fair to Gas Town: it also rests on non-LLM plumbing (beads as its durable ledger), and Yegge himself warns people off it. Frame the difference as where the line sits, not "LLM vs code." Your notes also want Gas Town analogues "in many sections"; either commit to that as a running device or drop it. |
| `recursive_sase_improvement` | Keep (one line) | Good hook. Use it to reconcile "never ready" with "help shape v2." |
| `sase_is_a_meta_harness` | **Keep / Rewrite** | Must differentiate from Omnigent and acknowledge the term collision (§6.1). The "inherits every lab's auth, tools, and harness velocity" angle is the right differentiator. |
| `sase_is_many_abstractions` | **Cut** (as a zettel) | A transition sentence ("the sub-sections below…"), not a claim. |
| `why_a_tui` | Keep (short) | Add the honest cost: your own note says "the agents tab is the buggiest part of the TUI." Mention Telegram as the pocket escape hatch. |

### Prompt language (macros)

| Zettel | Verdict | Why |
|---|---|---|
| `agent_control_flow` | **Lead** | Show one real prompt: `%wait` plus alternation plus `#fork`. One example beats three paragraphs. |
| `alternations` | **Lead** | Concrete, fun, and demonstrable. Attach `~/tmp/screenshots/20260619_214831.png` (your note calls it "a good example of alternations"). Connect "vibe evals, no eval harness required" to the `evals` confession; they are two halves of one honest point. |
| `the_wait_directive` | Keep / Merge → control flow | Attach `20260616_115015.png` (your "excellent example of how `%wait` can be useful"). |
| `model_alias_pools` | **Rewrite (stale)** | "Should be able to… should go further" understates it. `|` pools, `||` ordered fallbacks, `(A | B) || C` last resorts, and per-member weights exist today (`docs/reference/design-decisions.md`, `launch-control-overrides.md`). Say "SASE does this." |
| `layers_of_prompt_management` | Keep, absorb composer | The "prompts are managed like code, in layers" note is the actual claim. Use the three stash screenshots from 2026-08-02. Footprint shows 140 prompt-stash restores over 34 days, so it is a real habit. |
| `the_prompt_composer` | Merge → layers | "Maybe too much time?" is a joke, not a claim. Keep the joke and the sase-macro-lsp mention inside the layers section. |

### Agent CLIs

| Zettel | Verdict | Why |
|---|---|---|
| `auto_retry_agent_failure` | Keep → move to the meta-harness or "scarcity" section | Good thesis evidence (deterministic retries), and the outage screenshot is already attached. |
| `agent_cli_installs_and_updates` | Later | Feature listing; no idea for readers to take away. |
| `microsoft_ceo_thinks_…` | **Cut, or capture the quote** | This is a TODO, not a claim. The ref note (*The Pragmatic Engineer*, 2026-11-16) has **0 highlights**, so you have no exact quote or timestamp yet. |
| `usage_limits_and_api_costs` | Merge → scarcity section | Phrased as a "must" for "an agentic IDE." SASE already has usage windows, so say what SASE shows and why. |

### Memory

| Zettel | Verdict | Why |
|---|---|---|
| `memory` ("AGENTS.md files are not enough") | **Keep / strengthen** | Cite Gloaguen et al. (ETH Zürich, ICLR 2026). Context files did not improve agent success and raised inference cost by over 20%. Address the obvious objection: SASE itself renders an `AGENTS.md`. The point is that AGENTS.md is a render target, not the source of truth. Keep "I've implemented memory every wrong way possible…" in your voice. |
| `glossary_and_decisions_memory_webs` | **Lead** | Strong and concrete. Add numbers from footprint: agents ran `sase memory read` about 8.9K times across 38 recorded days, almost every call with a logged reason (8,792 `#reason`). |
| `skills_should_be_procedural_memories` | **Rewrite** | The title says skills *should be* procedural memories. The draft says they *are* procedural memory, then doubts they deserve even that. Pick one claim. The strongest version: SASE's reference memory already *is* the skill pattern, a one-line description inlined and the body read on demand. So a skill is just memory with a trigger description, and it doesn't need its own primitive. |

### Turn, Session, Clan

| Zettel | Verdict | Why |
|---|---|---|
| `agents_are_single_turn` | **Lead** | The most original principle in the album. Pair it with `a_gate_never_blocks_an_agent`. |
| `finalizers` | Keep (merge with single-turn) | The "choose your own adventure doors" image is good and in your voice. |
| `the_fork_macro` | **Keep** | Your best usage evidence: `#fork` has 425 human and 1,441 agent uses over 86 days. Clearly split present (fork a known session) from future (fork any session from any user or machine). |
| `turn_session_clan_tribe` | **Rewrite** | Five coined terms in one sentence. Keep turn/session/clan and footnote hood and tribe. Fix the "<" section title. |
| `subagents_are_not_enough` | Keep (merge) | Name the needs concretely: durable identity, visibility in a tree, cross-provider members, and waits that outlive a turn. |
| `multi_provider_swarms` | **Rewrite (overclaim)** | "Something even those working at those labs don't have access to" collides with GitHub Agent HQ, Karpathy's llm-council, and Omnigent (§6.1). The defensible claim is narrower: durable, scriptable, critique-and-synthesize swarms across competing providers as an everyday habit. Move it to How I use SASE. (This review is itself a five-provider swarm, which is a nice meta example.) |
| `implemented_before_the_codex_app` | **Rewrite or cut** | The title claims priority while the body says the tab "mirrors" the app, and "the magic is in how it differs" never says how. The Codex app launched 2026-02-02. This repo's history starts 2026-02-14 with the gai→sase migration, so you need dated gai evidence (commit or screenshot) to claim "before." Without it, retitle to "What the Codex App and SASE Agree On" and state the differences. |
| `agent_hijack` | **Later/Cut, and reuse as an example** | It contradicts `delete_stuff`. Footprint records **1** human TUI hijack (Nov 15) and 3 agent CLI hijacks in its whole recorded window. TUI and CLI recording cover about 38 days; the ledger itself started 2026-08-30. Turn the contradiction into the story inside "What I got wrong": "I built an elaborate hijack; my usage census says I used it once; it's first on the chopping block." |

### Gates

| Zettel | Verdict | Why |
|---|---|---|
| `a_gate_never_blocks_an_agent` | **Lead** (merge into Turn) | Pairs with single-turn; it is the thesis made concrete. |
| `plan_mode_is_a_gate` | Keep | Tie it to the paper's Consultation Request Pack. Your notebook quote "Plan mode is the canonical… example of some deeper primitive. I know it. Interrupts?" is better voice than the current claim. |

### Artifacts and VCS

| Zettel | Verdict | Why |
|---|---|---|
| `audited_artifact_reads` | Keep → move to Memory | "Seems valuable" is too hedged; you have evidence. Use the screenshot of an agent reading four related plans (`20260824_141701.png`) and footprint's about 5.9K `artifact read` calls. Generalize: read through a tool you own, with a reason. |
| `artifact_links` | Later | "Immature, but essential I think" carries no information for readers. |
| `bead_lifecycle` | Later | A v2 TODO. |
| `beads_and_birds` | Later / Rewrite | The analogy doesn't decode for readers. Say it plainly, e.g. "beads are what you get when you redesign the bug ticket for a reader that is an agent", and say how SASE's beads relate to Yegge's. |
| `plans_that_scale` | Later (Beads & SDD) | A comparative claim ("scale better than Claude Code's plan mode") with no evidence. Typos: "effect" → "affect", "pla" → "plan". |
| `repos_vs_directories` | Later / Cut | Internal design question. |
| `commit_tags` | Merge → future "fork any agent" | No reason is given for why tags matter. The payoff is that every commit names its agent and artifacts, which is what makes "restore or fork any agent that ever committed" possible. |
| `host_owned_completion` | Rewrite or Later | Never says what it is, what the "hack" was, or why it became an asset. |
| `monorepo_tools_are_trending` | Cut / Later | A prediction with no evidence. It also sits oddly next to SASE's own polyrepo-plus-sidecars design. |
| `one_workspace_per_agent` | Keep (short) | A clean contrast with the Codex app's worktrees. Keep the honest cost to SASE and GitHub. |

### Tools, Config, How I use

| Zettel | Verdict | Why |
|---|---|---|
| `every_command_is_a_record` | **Keep** | A fresh angle that few posts cover. Replace "ToolRun" with plain words on first use. |
| `the_machine_is_the_bottleneck` | **Keep, but reconcile** | It says the scarce resource "isn't tokens or my attention." `out_of_tokens` says it is tokens, and `usage_limits` says limits must be shown. Reconcile them explicitly, e.g. "tokens cap my month, the machine caps my hour, attention caps everything." |
| `jobs_are_deterministic` | Keep | Thesis evidence. |
| `everything_is_a_plugin` | Later (Architecture) or one paragraph | "13 entry-point groups" is verified (`src/sase/plugins/inventory.py`). |
| `mentors` | Later (ChangeSpec post) | Mention it in the paper mapping under mentorship. |
| `research_swarms` | **Lead** (worked example) | The 0–4 ladder mapped to the SWE career ladder (PR → design doc → PRD) is one of the best ideas in the album, and it's in your voice. Make it the progression for the whole post. |
| `types_of_tokens` | Rewrite / Merge | Research, build, fix, refactor is a list, not an insight. What do you do differently per type (model, effort, alternation, swarm)? |

### Not ready, Future, Close

| Zettel | Verdict | Why |
|---|---|---|
| `ai_slop` | **Keep / Rewrite** | Put the four categories into the claim: unnecessary backward compatibility, unused features, duplicated logic, and **prompt debt**. "Prompt debt" is your freshest coinage, so lead with it. |
| `fighting_slop` | Keep | Footprint enables data-driven deletion, so tie it to `delete_stuff` and the hijack example. Add bead triage, as your own note asks. |
| `sase_is_too_complex` | Keep | Reframe it as the thesis applied too late (§2). Your notebook line "I'm bad at naming things but I worry that indicates a deeper problem with the design" belongs here. |
| `delete_stuff` | **Keep → move to Not ready** | It is a confession, not future work. The hijack data makes it concrete. |
| `agents_launch_agents` | **Rewrite or cut (stale)** | Shipped 2026-07-06 (`LaunchApproval`, `/sase_run`, "feat: add approved agent launch requests (sase-5g.8)"). The open question is what *more* you want, e.g. launches without a human gate or straight from macros. |
| `agent_archive` | Merge with `#fork` + `commit_tags` | Archive and restore of dismissed agents exists (2026-05 commits). Cross-user restore is the future part. |
| `goals` | **Rewrite** | Goals exist today: person-owned `goal:<id>` (⌖) records with active/review/done/dropped states. The claim reads as if they don't. State what is shipped versus the bigger and smaller scopes you want. |
| `memory_and_docs_are_the_same` | **Rewrite** | The key sentence is garbled ("documentation alone can be sufficient in favor of agent instruction files"). Cite Gloaguen et al. 2026 and Gao & Chen 2026 (already in your refs). The title promises "the same" while the claim only says "unify the policies"; match them. |
| `remote_machines` | **Split** | The first sentence is shipped (`%dispatch` across apollo, athena, and the Mac) and belongs in the machine section. "Machines as a pool" is the future half. |
| `evals` | Merge → alternations | One honest paragraph: vibe evals are what you have, and here is what real evals would measure. |
| `bob_task_events` | Later (bob post) | A 109-word internal design note about bob's GTD-as-issue-tracker; readers lack the context. |
| `files_not_tracked_by_a_vcs` | Later / Cut | Internal design. |
| `optimal_experience_not_optimal_performance` | **Rewrite** | The title says "experience"; the body says "code quality, scalability, token efficiency." "Token efficiency" also sits awkwardly next to five-provider swarms and combinatorial alternations. Say what you actually optimize for (your experience as the operator?) and own the token cost. |
| `out_of_tokens` | Keep | Practical note: GitHub *Discussions* has native polls; Issues do not. If `type:poll` is meant to be a label, say so. Otherwise use Discussions polls. |
| `swes_only_build_factories_now` | **Lead (close)** | The most contestable claim in the post, so it needs one paragraph of argument and one honest counterargument (verification, product judgment). Without that it reads as a slogan. |
| `tree_shaker_not_a_jelly_maker` | Keep | Great voice. Reconcile "likely never will be [ready]" with "help shape v2" and with the published install guide. |

---

## 5. Fact-check summary

| Claim | Status | Evidence |
|---|---|---|
| "current support for Claude, Codex, Muse, Grok, and three others" | ✅ | `pyproject.toml` `sase_llm`: agy, claude, codex, grok, muse, opencode, qwen (plus a test `fakey`) |
| "~19K commits" | ✅ | 17,346 in `sase` + 1,798 `sase-core` per your 2026-12-04 measurement ≈ 19.1K |
| "~4.2 million lines of Python and Rust" | ✅ but **caveat** | About 3.43M tracked Python lines, of which roughly **1.8M are in `tests/`** by a quick `git ls-files` count. Say so, or readers will read 4.2M LOC as slop. The caveat strengthens "prototype gone wild" rather than weakening it. |
| 13 plugin entry-point groups | ✅ | `src/sase/plugins/inventory.py` `ENTRY_POINT_GROUPS` |
| `%wait`, `%dispatch`, `#fork`, alternations, `sase footprint`, `symvision`, mentors, tribes/clans/hoods, ToolRun triage labels | ✅ exist | source and docs |
| `toobig_split` routine | ⚠️ | Only referenced in `docs/contribute/development.md` in this repo; confirm it is still live before naming it twice |
| Model alias pools "should" exist | ❌ stale | `|`, `||`, weights implemented |
| Agents launch agents is future | ❌ stale | `LaunchApproval`, 2026-07-06 |
| Remote machines is future | ⚠️ half-stale | `%dispatch` shipped |
| Goals are future | ⚠️ half-stale | Goal records (⌖) exist |
| Agent archive is future | ⚠️ half-stale | Dismissed-agent archive exists (May 2026) |
| Agents tab "implemented before the Codex app" | ❓ unproven | Codex app launched 2026-02-02; this repo starts 2026-02-14 (gai migration) |
| Multi-provider swarms are something lab insiders lack | ❌ overclaim | GitHub Agent HQ: assign Copilot, Claude, and Codex to one task and compare. Karpathy's llm-council: multi-model answers, anonymous peer ranking, chairman synthesis. |
| "Recent research suggests…" (AGENTS.md and docs) | ✅ needs citation | Gloaguen et al., *Evaluating AGENTS.md* (arXiv 2602.11988, ICLR 2026) |
| Satya Nadella quote | ❓ missing | Ref has 0 highlights |

---

## 6. Prior art and positioning

### 6.1 Name the neighbors before readers do

- **Omnigent (Databricks, 2026).** Self-described "meta-harness" giving a unified
  interface to Claude Code, Codex, Pi, and custom agents, with YAML agent definitions,
  sandboxed sessions, and policy and cost governance. It is the nearest neighbor to
  `sase_is_a_meta_harness`, and your contents note already plans to link it. The
  contrast I would draw: Omnigent governs sessions for teams; SASE gives one operator a
  prompt language, single-turn host-owned control flow, and durable memory and artifacts.
- ***Meta-Harness* (Lee, Nair, Zhang, Lee, Khattab, Finn; arXiv 2603.28052).** Uses
  "meta-harness" to mean an outer loop that *optimizes harness code*. One footnote
  avoids confusion.
- **GitHub Agent HQ / Mission Control (2025–26).** Claude and Codex alongside Copilot,
  with multiple agents assignable to one task. This undercuts both the "even lab
  insiders don't have it" claim and the novelty of side-by-side vibe evals. Your
  differentiators are the prompt syntax, combinatorial fan-out, and critique rounds.
- **Karpathy's llm-council (Nov 2025).** Multi-model answer, anonymous peer review, and
  chairman synthesis. This is the closest prior art to "multi-provider research swarms
  with critiques." Cite it and say what SASE adds: durable agents, repo access,
  artifacts, and synthesis by a lead researcher with tools.
- **Gas Town (Yegge, open-sourced 2026-01-01).** Mayor, polecats, and Refinery, with
  beads as its ledger. Keep `mayor_vs_cockpit` generous and specific.
- **Codex app (2026-02-02).** Threads per project, built-in worktrees, review queue.
  This is relevant to both `implemented_before_the_codex_app` and
  `one_workspace_per_agent`.
- **"Software factory" / "dark factory".** Dan Shapiro's *Five Levels* (Jan 2026),
  StrongDM's dark-factory claims, your Harjot Gill podcast ref, and *Beyond the Agent
  Harness*'s "factory harness" all use this vocabulary. Define your usage in one sentence
  so `swes_only_build_factories_now` lands as your claim rather than an echo.

### 6.2 Make "Inspired by the SASE paper" concrete with a mapping

Hassan et al. (arXiv 2509.06216) split the field into SE for Humans and SE for Agents.
They name an **Agent Command Environment (ACE)**, where humans orchestrate and mentor
agents, and an **Agent Execution Environment (AEE)**, where agents work and ask for help,
with **Merge-Readiness Packs (MRPs)** and **Consultation Request Packs (CRPs)** as
outputs. A small table in the intro would do more than any paragraph:

| Paper concept | SASE's concrete answer (my proposed mapping; please verify) |
|---|---|
| ACE | sase's TUI (the package is literally `sase/ace/`) and the Telegram "pocket cockpit" |
| AEE | One workspace per agent plus wrapped agent CLIs |
| CRP | Gates and `sase questions` (your own highlight: "This is a LOT like gates!") |
| MRP | Host-owned completion, commit tags, ToolRun evidence, mentor comments |
| Briefing engineering | Plans (tales and epics) with `goal:` and `decisions:` frontmatter |
| Agentic loop engineering | Macros, directives, workflows |
| Mentorship / guidance | Mentors, the decisions and glossary memory webs |
| Infrastructure / lifecycle | Scheduler, jobs and routines, runner slots, `%dispatch` |

The roadmap-area names came from a secondary course deck, so check them against the
paper before publishing.

---

## 7. Voice, tone, and jargon

**Voice drift.** Every claim written before Dec 3 is plain, first-person, sometimes typo'd
and hedged, which is unmistakably you. The Dec 3–4 batch, written during the
research-swarm "album additions" rounds per the `sase_blog` work logs, has a different
cadence: em-dash appositives, "X, not Y" aphorisms, and triads. Examples are "test runs
should be data, not scrollback," "never holds a live model or a runner slot hostage," and
"keeps them from relitigating choices I've already made." Those lines are good, but they
read like the same polished register as the July launch post.

Recommendation: during drafting, rewrite each Dec 3–4 claim from memory without looking
at it. Keep the idea and drop the cadence.

**Self-deprecation saturation.** I count about a dozen self-undercutting lines across the
album:

- "~1 user"
- "prototype gone wild"
- "maybe too much time?"
- "mistake?"
- "every wrong way possible"
- "immature"
- "fallen victim to each"
- "biggest failure"
- "delete a bunch of features"
- "still NOT ready"
- "likely never will be"
- "out of time, money, and tokens"

Each one is charming on its own; stacked together, they tell readers not to try SASE or
take its ideas seriously. Keep at most one per section and pair each with a lesson.
Concentrate the rest in a single "What I got wrong" section. If the post doubles as a
portfolio piece (the old release task once depended on a job-application project), this
calibration matters even more.

**Jargon budget.** The album coins or uses 40+ project terms: macros, directives,
alternations, turn, session, clan, hood, tribe, gate, finalizer, hijack, fork, artifact,
bead, tale, epic, sidecar, memory web, core and reference memory, ToolRun, jobs,
routines, mentors, stitches, footprint, symvision, model aliases, stash, composer, goal
(⌖), host-owned completion, and more. Allow about 8–10 coined terms in the main post,
each introduced once with a plain-English gloss at first use, and replace the rest with
ordinary words ("label" for tribe, "command record" for ToolRun).

---

## 8. Evidence you already have but haven't attached

- **Screenshots listed in `sase_blog.md` but not yet on the matching zettels:**
  - `20260616_115015.png` → `the_wait_directive`
  - `20260619_214831.png` → `alternations`
  - `20260824_141701.png` (four plans read) → `audited_artifact_reads`
  - the three 2026-08-02 stash images → `layers_of_prompt_management`
  - `20260624_074728.png` (questions, retries, tales) → `agents_are_single_turn` or
    `finalizers`
- **Footprint numbers** (local and privacy-preserving; the ledger started 2026-08-30, and the CLI/TUI surfaces have about 38 recorded days):
  - `#fork`: 425 human and 1,441 agent uses on 86 days
  - `memory read`: about 8.9K agent calls
  - `artifact read`: about 5.9K
  - `repo open`: about 6.0K
  - prompt-stash restores: 140 on 34 days
  - hijack: 1 human TUI use

  A small "SASE by its own census" box would replace several hedges with facts, and the
  same lens can decide which features the post should feature at all.
- **The LOC breakdown** (§5), framed as a caution rather than a flex.

---

## 9. Process critique

- **The wave plan in `sase_blog_drafts` is obsolete.** It orders drafting by creation
  date, covers only 28 of 65 records, and its first-wave tasks are already rotting.
  Your in-progress tasks ("Delete or re-wire `sase_blog_drafts`", "Reconcile
  `sase_blog_contents`") point the same way. Replace it with a two-pass process:
  1. **Triage in one sitting.** Set every record to `placed`, `later`, or `cut` using
     the test below.
  2. **Draft section by section in outline order.** Write each section's prose in
     `sase_blog_contents.md` and mark its zettels `draft` → `ready` → `placed` as they
     land.
- **A four-question test for moving a zettel out of `seed`:**
  1. Is the claim one sentence a smart reader could *disagree* with?
  2. Is it true today, or clearly labeled future?
  3. Does it have one piece of evidence: a screenshot, a number, a link, or a dated
     commit?
  4. Can someone who will never install SASE still take something away from it?
- **Optional schema tweak.** An `evidence:` field on the album schema would make
  question 3 visible in the generated index and tracks. That is cheap, but your call;
  you cancelled a similar "require zettel type" idea before.
- **Housekeeping.**
  - The section keys `plan` (titled Artifacts), `project` (VCS), and `automation`
    (Config) no longer match their labels. That is harmless, but it is a symptom of
    drift.
  - The outline is missing four zettels and still splits Services from Plugins.

---

## 10. Proposed outline (about 5–6K words)

1. **Intro (about 600 words).** The pride paragraph (already drafted) → one progression
   ladder (`what_came_before` + `research_swarms`, contrasted with Shapiro) → the
   software factory, defined → the SASE paper mapping table → thesis sentence.
2. **What SASE is (about 600).** `sase_is_a_meta_harness` (vs Omnigent; the boundary
   criterion from *Beyond the Agent Harness*) · `mayor_vs_cockpit` · `why_a_tui` (short)
   · `recursive_sase_improvement` (one line).
3. **One feature, end to end (about 800).** The bob-cli worked example from your blocked
   task, running plan → gate → epic → clan waves → review → commit. Introduce terms just
   in time.
4. **Agents are single-turn; the host owns the wait (about 900).**
   `agents_are_single_turn` · `a_gate_never_blocks_an_agent` · `plan_mode_is_a_gate` ·
   `finalizers` · `turn_session_clan_tribe` (trimmed) · `the_fork_macro` ·
   `subagents_are_not_enough`.
5. **A prompt language for control flow (about 800).** `agent_control_flow` ·
   `alternations` (+ `evals`) · `the_wait_directive` · `model_alias_pools` ·
   `layers_of_prompt_management` (+ composer and stash).
6. **Memory you read on purpose (about 600).** `memory` (with Gloaguen et al.) ·
   `glossary_and_decisions_memory_webs` · `audited_artifact_reads` ·
   `skills_should_be_procedural_memories`.
7. **Tokens, machines, and me (about 500).** `the_machine_is_the_bottleneck` ·
   `every_command_is_a_record` · `usage_limits_and_api_costs` ·
   `auto_retry_agent_failure` · `jobs_are_deterministic` · `remote_machines` (shipped
   half).
8. **What I got wrong (about 600).** `sase_is_too_complex` · `ai_slop` (prompt debt) ·
   `fighting_slop` · `delete_stuff` (with the hijack example).
9. **What's next, and the close (about 600).** At most three future items
   (`memory_and_docs_are_the_same`, `goals`, fork or restore any agent) ·
   `out_of_tokens` · `swes_only_build_factories_now` · `tree_shaker_not_a_jelly_maker`.

That places about 38 zettels, sends about 21 to `later`, and cuts or merges about 6.

---

## Ranked changes / next steps

1. **Write the one-sentence thesis** (frame C + spine E + tone F, §2) at the top of
   `sase_blog_contents.md`. Then run every zettel through the four-question test (§9).
2. **Do the triage pass in one sitting.** Set all 65 statuses using §4 as the starting
   point: about 38 placed, about 21 later (mapped to the existing Later Posts), and about
   6 cut. This unblocks everything else and makes the wave plan obsolete. Retire it.
3. **Fix the stale and false claims before drafting a word:**
   - Rewrite as shipped: `agents_launch_agents`, `model_alias_pools`.
   - Split shipped from future: `remote_machines`, `goals`, `agent_archive`.
   - Narrow the overclaim in `multi_provider_swarms`.
   - Prove or retitle `implemented_before_the_codex_app`.
   - Capture or cut the Nadella quote.
4. **Resolve the four internal contradictions:**
   - hijack versus delete stuff (use footprint);
   - which resource is scarce (tokens, the machine, or attention);
   - "token efficiency" versus five-provider swarms;
   - "never ready for individual use" versus the published install guide and "help
     shape v2."
5. **Reorder the outline.** Put the worked example right after What is SASE, Turn before
   Macros, and Gates inside Turn. Dissolve the Agent CLIs section and collapse Not ready,
   Future, and Close into "What I got wrong" plus a short close (§10).
6. **Decide the relationship to the published July launch post and the nine draft
   series posts.** Replace them, or frame the new post as a one-year retrospective. Then
   update the blog index.
7. **Position against prior art in one paragraph or inline cites:** Omnigent and the
   *Meta-Harness* naming collision, Agent HQ, llm-council, Gas Town, the Codex app,
   Shapiro's Five Levels, and *Beyond the Agent Harness* (finish reading it; it is the
   closest genre match to your post). Add the SASE-paper mapping table.
8. **Attach the evidence you already have:** the five unattached screenshots, the
   footprint numbers, and the LOC breakdown with its test-code share.
9. **Do a voice pass** on the 31 Dec 3–4 claims, and impose a jargon budget of about 8–10
   coined terms, glossed at first use.
10. **Small fixes:**
    - typos in `plans_that_scale`;
    - the garbled sentence in `memory_and_docs_are_the_same`;
    - the title/claim mismatches in `optimal_experience_…` and
      `skills_should_be_procedural_memories`;
    - polls via GitHub Discussions, not Issues;
    - reconcile `sase_blog_contents.md` with the album (four missing zettels, the
      Services/Plugins split).

---

## Sources

- Hassan et al., *Agentic Software Engineering: Foundational Pillars and a Research
  Roadmap*: https://arxiv.org/abs/2509.06216 (HTML: https://arxiv.org/html/2509.06216v2;
  secondary roadmap summary:
  https://danny.cs.colorado.edu/courses/csci7000-005_Sp26/pdfs/W2_L2_Roadmap.pdf)
- Lei Hua, *Beyond the Agent Harness*: https://arxiv.org/abs/2611.06946 (from your ref
  note; highlight quoted)
- Gloaguen et al., *Evaluating AGENTS.md*: https://arxiv.org/abs/2602.11988 · ICLR
  listing: https://iclr.cc/virtual/2026/10018749
- Databricks Omnigent:
  https://www.databricks.com/blog/introducing-omnigent-meta-harness-combine-control-and-share-your-agents
  · Thoughtworks Radar: https://www.thoughtworks.com/es-es/radar/platforms/omnigent
- Lee et al., *Meta-Harness*: https://arxiv.org/abs/2603.28052
- GitHub Agent HQ: https://github.blog/news-insights/company-news/welcome-home-agents/ ·
  https://github.blog/news-insights/company-news/pick-your-agent-use-claude-and-codex-on-agent-hq/
- Karpathy llm-council: https://github.com/karpathy/llm-council
- Codex app launch: https://openai.com/index/introducing-the-codex-app/ ·
  https://9to5mac.com/2026/02/02/openai-launches-codex-app-for-macos-here-are-the-details
- Gas Town: https://maggieappleton.com/gastown ·
  https://steve-yegge.medium.com/gas-town-from-clown-show-to-v1-0-c239d9a407ec ·
  https://softwareengineeringdaily.com/2026/02/12/gas-town-beads-and-the-rise-of-agentic-development-with-steve-yegge/
- Dan Shapiro's Five Levels (via Simon Willison):
  https://simonwillison.net/2026/Jan/28/the-five-levels/
- Local: `sase` checkout (`pyproject.toml`, `src/sase/plugins/inventory.py`,
  `docs/reference/agents/agent-launches.md`, `docs/reference/design-decisions.md`,
  `docs/reference/tui/launch-control-overrides.md`, `docs/blog/posts/*`, git history),
  the `sase` glossary web (Agent Clan, Tribe, Hood, Hijack, Goal), the bob-cli glossary
  web (Album Note, Album Track, Album Card, Record Note, Record Card), and the
  `sase footprint` ledger (`hot` lens and `show` cards, all-time window).
