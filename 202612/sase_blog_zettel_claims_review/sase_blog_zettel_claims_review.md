# SASE blog zettel album: consolidated review and critique

> **Research query:** Review and critique the content planned so far for the SASE blog
> post, whose claims are written as record notes in `~/bob/sase_blog_zettel/` (with the
> bob-cli project's glossary memory web as context on albums and records), and end with
> next steps or a ranked list of changes to consider.

![Infographic "SASE blog: from claims to story": the material is strong and triage is the bottleneck; narrow the scope, make the thesis explicit, repair credibility, let one real example lead, and keep the author's voice, then triage, correct, resequence, capture the example, and draft](sase_blog_zettel_claims_review_infographic.png)

## Bottom line

No, and [all five reviewers independently agree](#where-all-five-reviewers-agree) on
why: the album is a healthy claim inventory, but the editorial half of the machine has
never run. All 65 records are still `status: seed` (lead-verified); nothing has moved to
draft, ready, placed, later, or cut in three weeks of collection. The material is
unusually good — an honest voice, a genuinely differentiated thesis, and real evidence
nobody else can publish — but as planned it is a 10–16K-word, 15-section feature manual
with [roughly a dozen stale, overclaimed, or self-contradicting
claims](#claims-to-fix-before-drafting-a-word) that readers who open the repo would
catch immediately. [Triage](#ranked-changes), not collection, is the bottleneck.

## Review scope and inputs

Lead researcher synthesis, 2026-12-04. Merges five independent swarm reports — cdx,
cld, grk, mus, gem (filed beside this report as `sase_blog_zettel_claims_review__<suffix>.md`)
— plus the lead's own verification pass against the sase checkout, the decisions
memory roster, the bob-cli glossary web, and the album itself.

**Question.** Is the planned SASE blog content — the 65 record notes ("zettels") in
`~/bob/sase_blog_zettel/` — ready to write from, and what should change?

## Where all five reviewers agree

These findings appeared independently in every (or nearly every) report. Treat them as
settled.

1. **All 65 records are `seed`; the status machine is unused.** The album schema
   (seed → draft → ready → placed, with later/cut as parking) is exactly the right
   triage tool, and none of it has been exercised. The one record with real drafted
   prose (`skills_should_be_procedural_memories`, a `## Draft` body) still says
   `status: seed`. Meanwhile `sase_blog_drafts.md` — the old 7-wave drafting plan —
   covers only 28 of 65 records, has ~35 blocked tasks with rotting logs, and should be
   retired in favor of driving the work from the album's own status tracks.
2. **The post has no thesis yet, but one is sitting in the album.** About 17 zettels
   already carry one differentiated idea: *push everything deterministic — control
   flow, waits, gates, finalizers, workspaces, command records, scheduling — out of the
   model and into boring host code, and reserve LLMs for judgment and creation*
   (`agents_are_single_turn`, `a_gate_never_blocks_an_agent`, `host_owned_completion`,
   `jobs_are_deterministic`, `every_command_is_a_record`, `mayor_vs_cockpit`, …).
   Recommended frame (cld's formulation, echoed by the others): the software-factory
   claim as the frame, the deterministic-host line as the spine, the tree-shaker
   honesty as the tone. The pride paragraph already drafted in `sase_blog_contents.md`
   stays as the opening, not the thesis.
3. **It is far too long for one post.** 65 placed zettels ≈ 10–16K words; the published
   July launch post is ~2.9K. Reviewers' targets ranged from ~12–18 placed records
   (cdx, grk, mus) to ~30–38 (cld, gem). The reconciliation: triage to at most ~30–35
   *active* records in one sitting, then let a 4.5–6K word budget cut further during
   drafting — expect ~15–20 claims to actually survive as beats. Most overflow maps
   cleanly onto the "Later Posts" list already in `sase_blog.md`.
4. **The worked example is the missing centerpiece.** "How I use SASE" has 2 of 65
   records, yet it is the section that earns every abstraction. Unblock the existing
   `^one-bob-e2e-feature` task (or use this very five-provider research swarm as the
   example — a nice meta-move) and walk one feature end to end: research swarm →
   validated plan gate with `decisions:` → epic clan → mentor review → host-owned
   commit. Introduce each coined term only when the story reaches it.
5. **Future Work is the most inaccurate section.** Several of its nine records describe
   shipped behavior (details in [claims to fix](#claims-to-fix-before-drafting-a-word)).
   Readers who try SASE will notice within minutes.
6. **A handful of records are not claims at all.** `microsoft_ceo_…` is a TODO ("Quote
   the CEO… Link to podcast!"), `sase_is_many_abstractions` is table-of-contents glue,
   `the_prompt_composer` is a shrug ("Maybe too much time?"), `beads_and_birds` is a
   metaphor without a referent. Rewrite, fold, or cut before they train the outline to
   treat reminders as paragraphs.
7. **The voice is the post's biggest asset — protect it.** The pride paragraph, the
   slop self-indictment, and the tree-shaker close are what will make readers trust the
   piece. Two risks, both fixable: (a) **voice drift** — cld measured that the 34
   claims written before Dec 3 contain 0 em-dashes and 0 semicolons, while the 31
   written Dec 3–4 (during research-swarm addition rounds) contain 14 em-dashes and 6
   semicolons and read like polished launch-post register (the lead's spot-checks
   confirm the cadence). Rewrite the Dec 3–4 claims from memory in your own words.
   (b) **self-deprecation saturation** — roughly a dozen self-undercutting lines
   ("~1 user", "every wrong way possible", "likely never will be", …) stacked together
   tell readers not to take the ideas seriously. Keep at most one per section, each
   paired with a lesson; concentrate the rest in one "What I got wrong" section.
8. **The jargon budget is blown.** The album leans on 25–40 coined terms. Allow ~6–10
   in the post, glossed in plain English at first use; translate the rest ("command
   record" for ToolRun, "label" for tribe). Do not make readers learn
   turn/session/clan/hood/tribe before they have seen one useful workflow.

## Fact disputes resolved by lead verification

The swarm disagreed on several checkable facts. The lead verified each directly in the
sase checkout (master @ `394ad95ba2`), the decisions roster, and the album.

| Dispute | Resolution (lead-verified) |
| --- | --- |
| **Plugin entry-point groups: 13 (grk, gem, cld) vs 6 (mus)** | **Both counted real things.** `src/sase/plugins/inventory.py` `ENTRY_POINT_GROUPS` lists **13** groups SASE *scans* (`sase_llm`, `sase_vcs`, `sase_commands`, `sase_macros`, `sase_finalizers`, …); `pyproject.toml` *registers implementations* into only 6 of them. The zettel's "13 entry-point groups" is correct — phrase it as "13 plugin entry-point groups SASE scans" so repo-divers don't repeat mus's miscount. |
| **Alternations shipped? (mus found no expander)** | **Shipped.** The canonical fan-out grammar lives in the Rust core (`sase_core::agent_launch`, exposed via the `alternation_scan` binding); `src/sase/macro/alt_inspect.py` documents three forms — `%{A \| B}`, `%alt(A, B)`, `%(A, B)` — plus `name=` branch naming. mus searched `src/sase/macros/` (the templates dir) instead of `src/sase/macro/`. The post should cite the brace form and show one screenshot; keep cdx's caveat that combinatorial fan-out multiplies launches. |
| **Mentors shipped? (mus unsure; cdx/cld parked it)** | **Shipped and documented.** `docs/reference/automation/mentors.md` ("Mentors are automated AI code review agents for Patches"), `mentor_profiles` config, `sase config mentor-match`, and a TUI Mentor Review Modal all exist. Whether mentors make v1 or the ChangeSpec follow-up post is purely a word-budget call. |
| **Model alias pools shipped?** | **Shipped.** `default_config.yml` documents five built-in aliases (`@xsmall`–`@xlarge`), `A \| B` round-robin, `A \|\| B` ordered fallback, parenthesized combinations, and `decisions:size-alias-effort-ladder` governs the effort ladder. Rewrite the zettel's "should be able to" in the present tense. |
| **"Implemented before the Codex app"** | **Unproven as stated.** The Codex app launched 2026-02-02; this repo's first commit is 2026-02-14 ("chore: Init beads" / gai→sase migration). The "before" claim needs dated gai-era evidence (commit or screenshot) or a retitle to a differences comparison. |
| **Cross-user fork/restore (`agent_archive`, `the_fork_macro` tail)** | **Conflicts with an accepted decision.** `decisions:agents-sync-publish-only`: epic sase-ws deleted the entire agents-sync import leg (v1, v2, and the ACE import UI); the module is publish-only. gem alone caught this; the roster confirms it. Either drop the cross-user promise or — better — tell the deletion as a slop story ("we built an import leg, realized three overlapping sync special cases were a maintenance trap, and deleted the whole thing"). |
| **Gate wording ("creating a gate ends the turn immediately")** | **Needs the staged-handoff correction** (cdx, grk; roster confirms). `decisions:gates-never-block` and `decisions:single-turn-agents` are both marked *partly superseded by* `decisions:handoffs-end-through-host-completion`: a turn-ending handoff is **staged**, the turn completes through host completion, and the host then adopts it. The no-live-wait principle stands; "ends immediately" does not. Defensible short version: "The agent stages a continuation and finishes its turn; once finalization succeeds, the host owns the wait." |
| **Album shape (grk said 14 sections)** | **15 sections, 65 records, all `seed`** — lead-verified by direct count. Section sizes match cld's table exactly (intro 3, what 6, macros 6, agent CLIs 4, memory 3, turn 8, gate 2, plan 6, project 4, tools 2, automation 3, how-I-use 2, not-ready 3, future 9, close 4). |
| **LOC / commit stats** | cld and gem independently agree: ~17.3K sase commits + ~1.8K sase-core ≈ 19K; ~3.43M tracked Python lines of which ~1.8M are tests, plus ~717K lines of Rust. **Publish the breakdown**, not the bare "4.2M lines" — the test share pre-empts the "bet it's generated junk" reply and makes `sase_is_too_complex` land harder. |

## Claims to fix before drafting a word

### Overclaims that are credibility hazards

- **`multi_provider_swarms`** — "something even those working at those labs don't have
  access to" is unknowable and collides with public prior art (GitHub Agent HQ assigns
  Claude/Codex/Copilot to one task; Karpathy's llm-council does multi-model
  answer + anonymous peer review + chairman synthesis; Databricks' Omnigent wraps
  Claude Code and Codex). All five reviewers said to cut the speculation. The
  defensible, still-strong claim: durable, scriptable, critique-and-synthesize swarms
  across competing providers *as an everyday habit*, with repo access and artifacts.
  Supply the one concrete example the note already asks for (Neon and Opus catching
  different things that changed a design).
- **`swes_only_build_factories_now`** — "the ONLY job left" is a profession-wide
  prediction a personal experiment cannot establish (and the album itself shows you
  still debugging, reviewing, validating). The swarm split here: mus would cut it,
  cdx would soften it to personal uncertainty, cld/gem would keep it as the close *if*
  it gets one paragraph of actual argument plus one honest counterargument
  (verification, product judgment). Resolution: keep it as the closing claim only on
  those terms; otherwise keep the intro's weaker `swes_build_the_software_factory` and
  drop this one.
- **Quantifier discipline** — `every_command_is_a_record` ("every expensive command" →
  commands routed through `sase tool run`; the recording policy has fail-open cases per
  `decisions:record-before-admit` and kin), `commit_tags` ("every commit" → every
  SASE-authored commit), `the_fork_macro` ("ANY known session… other users on other
  machines" → conflicts with publish-only, see
  [fact disputes](#fact-disputes-resolved-by-lead-verification)), `everything_is_a_plugin`
  ("everything" → integrations; and per gem, say "pluggy hooks, Python entry points,
  and companion packages" since sase-telegram and sase-nvim are not pluggy plugins).
- **`plans_that_scale`** — "scale better than Claude Code's plan mode" is comparative
  with no metric. Keep the mechanism claim (schema-validated plans with explicit
  `decisions:` blocks, rendered as Decision Sheets in TUI/Telegram/CLI — verified in
  docs); drop "better" until there is a baseline. Fix the typos (`effect`→`affect`,
  `pla`→`plan`).

### Stale shipped-vs-future boundaries

Rewrite in the present tense, or split shipped from wished:

| Record | Reality |
| --- | --- |
| `agents_launch_agents` ("should one day…") | Shipped 2026-07-06: `LaunchApproval` + `sase launch request` + `/sase_run`. The real future is *ungated/policy-governed* spawning. |
| `model_alias_pools` ("should be able…") | Shipped ([fact disputes](#fact-disputes-resolved-by-lead-verification)). |
| `remote_machines` (filed under future) | First half shipped: `%dispatch` across apollo/athena/Mac via tailnet, remote stop/retry/fork, TUI visibility. Move the shipped half next to `the_machine_is_the_bottleneck` ("one workstation saturates → dispatch across the fleet"); keep only machines-as-a-pool as future. |
| `goals` | The Rust goal ledger ships (`decisions:goal-ledger`, `goals-host-binds`, ⌖ records with lifecycle states). State what exists vs the bigger scope you want. |
| `agent_archive` | Archive/restore of dismissed agents exists; cross-user restore conflicts with publish-only ([fact disputes](#fact-disputes-resolved-by-lead-verification)). Fold into `the_fork_macro`'s future half. |
| `bead_lifecycle`, `repos_vs_directories`, `files_not_tracked_by_a_vcs` | v2 design questions parked in current-feature sections. Bead lifecycles and triage are already extensively documented; artifact snapshots already exist (this report is registered as one). Name the actual remaining gap or move to Later. |
| `agent_control_flow` ("should be able to be specified deterministicly") | This is macros + `%wait` + alternations + clans, which ship. Merge into the macros beats; fix the spelling. |

### Internal contradictions the post cannot print unresolved

1. **Hijack vs delete-stuff.** `agent_hijack` (Dec 4) showcases hijack; `delete_stuff`
   (Nov 29) names hijacking as the first deletion candidate. cld's footprint census
   gives the resolution for free: **1 human TUI hijack** in the entire recorded window
   (~38 days of CLI/TUI coverage). Best move (cld, gem concur): make it the "What I got
   wrong" story — "I built an elaborate hijack; my own usage census says I used it
   once; it's first on the chopping block." If instead hijack stays as a feature,
   `delete_stuff` needs a different example.
2. **What is actually scarce?** `the_machine_is_the_bottleneck` ("isn't tokens or my
   attention") vs `out_of_tokens` vs `usage_limits_and_api_costs`. Reconcile
   explicitly — cld's line works: "tokens cap my month, the machine caps my hour,
   attention caps everything."
3. **Evals vs vibe evals.** `evals` ("SASE lacks evals") vs `alternations` ("vibe
   evals, no harness required"). Merge into one honest paragraph: alternations are the
   eval story today; here is what real evals would measure.
4. **"Never ready for individual use" vs the published install guide** (and "help
   shape v2"). The live launch post and Get Started page invite installation. Name the
   tension ("I use it daily; I would not hand it to you yet") or soften one side.
5. **Single-turn naming.** "A SASE agent run is exactly one provider turn" vs "an agent
   owns a sequence of turns" vs the `Turn < Session < Clan < Tribe` title implying a
   containment chain that does not exist (tribe is a cross-cutting label; hood is a
   name prefix, and the record sneaks it in as a fifth term). Teach turn → session →
   clan once, with one diagram; footnote hood and tribe; fix the `<` title.
6. **Finalizers metaphor vs host-owned completion.** The doors are real, but the host —
   not the model — walks through them (`decisions:host-owned-completion`). Merge
   `finalizers` into `host_owned_completion` and keep the metaphor only as "the host
   picks the door." `host_owned_completion` itself is currently a 12-word teaser —
   name the hack it started as and the asset it became (agents never touch branches or
   PRs; commits are uniform and receipt-backed).
7. **The paper, unread.** `inspired_by_the_sase_paper` claims lineage from Hassan et
   al. (arXiv:2509.06216) while the ref is still `queued`/blocked. Either finish it or
   hedge precisely: name the version that influenced you (current is v4, first
   submission 2025-09-07), map concepts instead of claiming realization (ACE → the
   `sase/ace/` TUI; CRP → gates — your own highlight says "This is a LOT like
   gates!"; MRP → host-owned completion + commit tags + mentor comments), and
   disambiguate Hassan-SASE / this-SASE / Secure Access Service Edge.
8. **Poll issues that don't exist.** `out_of_tokens` promises `type:poll` GitHub
   issues; none exist (grk searched), and GitHub polls are native to *Discussions*,
   not Issues (cld). File them (as Discussions) before the sentence ships, or write it
   as intention.

[The hijack-resolution diagram](#figure-hijack-editorial-choice) traces both exits from
the first contradiction: the usage census supports a "What I got wrong" story; keeping
hijack means `delete_stuff` needs another example.

<div id="figure-hijack-editorial-choice">

```mermaid
---
title: "How should the post resolve hijack versus deletion?"
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 18
    wrappingWidth: 210
---
flowchart TD
  subgraph CURRENT["Current contradiction"]
    SHOW["`**agent_hijack note**<br/>Showcase hijack`"]
    DELETE["`**delete_stuff note**<br/>Delete hijack first`"]
  end
  CHOICE{{"`**Keep the feature showcase?**`"}}
  LESSON["`**Recommended: lesson**<br/>What I got wrong`"]
  CENSUS["`**Tell the usage story**<br/>One recorded human hijack`"]
  FEATURE["`**Alternative: feature**<br/>Keep hijack as showcase`"]
  REPLACE["`**Change delete_stuff**<br/>Choose another deletion example`"]
  SHOW -->|"both require a choice"| CHOICE
  DELETE -->|"both require a choice"| CHOICE
  CHOICE -.->|"No: proposed"| LESSON
  LESSON -.->|"proposed content"| CENSUS
  CHOICE -.->|"Yes: alternative"| FEATURE
  FEATURE -.->|"required if chosen"| REPLACE
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class SHOW,DELETE,FEATURE,REPLACE muted
  class CHOICE decision
  class LESSON,CENSUS outcome
  class LESSON,CENSUS,FEATURE,REPLACE proposed
  style CURRENT fill:none,stroke:#6B7280
```

_The census supports an unused-feature lesson; keeping hijack as a showcase requires a different deletion example._

</div>

### Positioning against prior art

Name the neighbors before readers do.

- **"Meta-harness" is now a crowded term** (cld): Databricks' **Omnigent** (2026)
  self-describes as a meta-harness over Claude Code/Codex; Lee et al.'s *Meta-Harness*
  paper (arXiv:2603.28052) uses the word for harness-optimizing outer loops. One
  footnote and one contrast sentence (Omnigent governs sessions for teams; SASE gives
  one operator a prompt language, single-turn host-owned control flow, and durable
  memory/artifacts) prevents readers deciding the difference for you.
- **Gas Town / `mayor_vs_cockpit`**: keep the contrast but be generous and dated —
  Gas Town also rests on non-LLM plumbing (beads as ledger, daemon, durable records).
  Frame it as *where each system draws the model/code line*, not "LLM vs code," and
  quote the actual Mayor-dispatch sentence you mean.
- **Cite**: Hassan et al. (SASE paper), Hua's *Beyond the Agent Harness*
  (arXiv:2611.06946 — the closest genre match; its agent-harness vs factory-harness
  boundary test is citable support for single-turn), Gloaguen et al.'s *Evaluating
  AGENTS.md* (arXiv:2602.11988, ICLR 2026 — context files didn't generally improve
  success and raised inference cost >20%; supports `memory` but note SASE itself
  renders an AGENTS.md, so the point is "AGENTS.md is a render target, not the source
  of truth"), GitHub Agent HQ, llm-council, the Codex app, Dan Shapiro's Five Levels
  (define "software factory" in one sentence so the close reads as your claim, not an
  echo). The Nadella ref is finished in the library but has **0 highlights** — capture
  the exact quote + timestamp or cut that record.

### Missing beats smart readers will ask about

Raised by gem, corroborated.

1. **The Bitter Lesson / commoditization objection.** Say which parts labs will
   swallow (single-provider subagents, plan mode, worktrees, skills) and which no
   single lab is incentivized to build (cross-provider swarms, weighted alias pools
   across rivals, usage-window steering, vendor-independent audit trails).
2. **The Rust core.** The intro stat includes ~717K lines of Rust and no zettel
   mentions it. One beat with the litmus test from `rust_core_backend_boundary` /
   `decisions:rust-core-required`.
3. **The safety model.** Ten concurrent skip-permissions agents sound reckless until
   you frame isolation (one workspace per agent), non-blocking human gates
   (`LaunchApproval`, `sase_sudo`), host-owned commits, and human-only global installs
   (`decisions:global-install-is-human-only`) as one containment story.
4. **Real numbers.** One honest paragraph of cost/concurrency orders of magnitude will
   be the most-quoted paragraph in the post.
5. **Two decision-record stories only weakly present in the album** (cdx):
   `decisions:corpus-before-mechanism` (three speculative retrieval mechanisms built,
   then removed — a concrete arc for the memory/complexity sections) and
   `decisions:receipts-prove-before-they-skip` (a measured recount of 527 fingerprinted
   runs found zero skip opportunities, so automatic reuse was withheld — evidence
   changing what you built). Verify the underlying numbers before quoting them.

## Evidence you already have but have not attached

- **Screenshots already listed in `sase_blog.md`**, unattached to their zettels:
  `20260616_115015.png` → the wait directive; `20260619_214831.png` → alternations;
  `20260824_141701.png` (agent reading four plans) → audited artifact reads; the three
  2026-08-02 stash images → layers of prompt management; `20260616_140429.png` (Claude
  outage) → auto-retry; `20260624_074728.png` → single-turn/finalizers.
- **Footprint census** (cld; ledger started 2026-08-30, ~38 recorded CLI/TUI days):
  `#fork` 425 human + 1,441 agent uses over 86 days; ~8.9K `sase memory read` calls
  (nearly all with logged reasons); ~5.9K `artifact read`; ~6.0K `repo open`; 140
  prompt-stash restores; **1** human hijack. A small "SASE by its own census" box
  replaces a dozen hedges with facts — and the same lens should decide which features
  the post features at all.
- **The LOC breakdown** ([fact disputes](#fact-disputes-resolved-by-lead-verification)),
  framed as a caution, not a flex.
- **grk's two figures** (in this directory: `figure_pipeline.png`, `figure_triage.png`)
  visualize the stalled pipeline and the triage rule; the triage flowchart doubles as a
  usable checklist.

## The recommended structure

Points of agreement: the worked example moves up front; Turn/Gates teach before (or
just-in-time within) Macros; Gates folds into the Turn story; the four Agent-CLI
records collapse to one short cluster; Not-ready stays sharp; Future shrinks to real
futures; the close sequences `swes_only_build_factories_now` →
`tree_shaker_not_a_jelly_maker` → `out_of_tokens` (CTA), with
`optimal_experience_not_optimal_performance` rewritten and moved up into design
principles (its title, claim, and placement currently all disagree).

Two structural traps caught once each, both worth fixing:

- **The alphabetical walk-order trap** (gem): `walk_by: section` sorts records
  alphabetically within each section, and `sase_blog_contents.md` inherited that order
  (hijack before single-turn; the taxonomy record last in its own section; gates
  reversed). Sequence every link in the contents file by pedagogy, not alphabet.
- **Don't remake the July launch post** (grk): the published post already spent tmux,
  wrapping-CLIs, macros-exist, the Agents tab, and install. Those become one paragraph
  of "what you already know" plus a link; the new post spends its words on what July
  couldn't: single-turn/gates/host completion, hijack-with-census, alternations +
  `%wait`, memory webs + audited reads, ToolRuns, mentors, the factory close. Decide
  the relationship explicitly (recommended: a one-year retrospective, "SASE, a year
  in") and decide the fate of the nine `draft: true` series posts in `docs/blog/posts/`.

Also reconcile `sase_blog_contents.md` with the album: four records are missing from
the outline (`alternations`, `the_wait_directive`, `agent_hijack`, `mentors` — among
the strongest recent additions), the outline still splits Services/Plugins where the
album merged them into `automation`, and the intro's `[1]`/`[2]` footnote markers
don't match the `[a]`/`[b]` definitions (gem).

## Consensus per-record disposition for all 65 records

Merged from the five reports' tables; where reviewers split, the verdict follows the
majority plus the lead's fact-checks. "Fold" = absorb into the named sibling.

| Record | Verdict | Key note |
| --- | --- | --- |
| `agents_are_single_turn` | **Keep (lead)** | The album's most original principle; pair with gates. |
| `a_gate_never_blocks_an_agent` | **Keep (lead)** | Fix wording to staged handoff ([fact disputes](#fact-disputes-resolved-by-lead-verification)). |
| `host_owned_completion` | **Keep (rewrite)** | Currently a teaser; name the hack → asset. Merge `finalizers` + `commit_tags` into it. |
| `sase_is_a_meta_harness` | **Keep (lead)** | Differentiate from Omnigent; add the adapter-maintenance tax; absorb the Nadella quote. |
| `mayor_vs_cockpit` | **Keep (rewrite)** | Generous, dated Gas Town comparison; explain "cockpit." |
| `research_swarms` | **Keep (lead)** | The worked example; promote the 0→4 ladder + SWE-career mapping from the notes into the claim. |
| `alternations` | **Keep (lead)** | Shipped (Rust core, [fact disputes](#fact-disputes-resolved-by-lead-verification)); attach screenshot; add fan-out cost caveat; absorb `evals`. |
| `the_wait_directive` | **Keep (merge)** | Into the control-flow beat; mention `%w`; attach screenshot. |
| `layers_of_prompt_management` | **Keep (lead, macros)** | Name the layers; absorb `the_prompt_composer`; 140 stash restores. |
| `glossary_and_decisions_memory_webs` | **Keep (lead)** | Best-written claim in the album; add the 8.9K-reads number and the immutability clause. |
| `memory` | **Keep (rewrite)** | Cite Gloaguen et al.; answer the "SASE renders AGENTS.md too" objection. |
| `skills_should_be_procedural_memories` | **Keep (fix)** | Promote `status: draft`; reconcile title vs draft ("should be" vs "are"). |
| `every_command_is_a_record` | **Keep (lead)** | Narrow "every"; show one triage transcript; KNOWN-needs-a-witness is the persuasive detail. |
| `the_machine_is_the_bottleneck` | **Keep** | Scope to hardware/workload; reconcile the scarce-resource story ([contradictions](#internal-contradictions-the-post-cannot-print-unresolved)). |
| `jobs_are_deterministic` | **Keep** | Thesis evidence; cite the scheduler + one job script. |
| `agent_hijack` | **Keep only if resolved** | With `delete_stuff` ([contradictions](#internal-contradictions-the-post-cannot-print-unresolved)); the 1-hijack census is the better story. |
| `turn_session_clan_tribe` | **Rewrite** | Three terms + one diagram; footnote hood/tribe; fix the `<` title. |
| `the_fork_macro` | **Keep (short)** | Best usage numbers (425/1,441); split present from the publish-only-conflicting future. |
| `plan_mode_is_a_gate` | **Keep** | Tie to the paper's CRP; the notebook "deeper primitive. Interrupts?" line is better voice. |
| `audited_artifact_reads` | **Keep** | Drop "seems valuable"; use the screenshot + ~5.9K reads. |
| `one_workspace_per_agent` | **Keep (short)** | Define the isolation; mention `share_git_objects`; add one cost number. |
| `mentors` | **Keep (short) or Later** | Shipped ([fact disputes](#fact-disputes-resolved-by-lead-verification)); include iff the word budget allows; else ChangeSpec post. |
| `why_a_tui` | **Keep (short)** | Add the honest cost ("buggiest part of the TUI") + Telegram escape hatch. |
| `sase_is_too_complex` | **Keep** | Reframe as the thesis applied too late (deterministic guards for agents, none for the codebase). |
| `ai_slop` | **Keep (rewrite)** | Promote the 4 categories (incl. prompt debt) into the claim; fix grammar. |
| `fighting_slop` | **Keep** | One caught-slop example per tool; add bead triage; tie to `delete_stuff`. |
| `delete_stuff` | **Move to not-ready** | Resolve vs hijack ([contradictions](#internal-contradictions-the-post-cannot-print-unresolved)). |
| `swes_build_the_software_factory` | **Keep** | Intro frame; define "software factory" in one sentence. |
| `swes_only_build_factories_now` | **Keep (close) with argument** | Or cut; see [overclaims](#overclaims-that-are-credibility-hazards). |
| `tree_shaker_not_a_jelly_maker` | **Keep (close)** | Reconcile "never ready" with the install guide + "shape v2." |
| `out_of_tokens` | **Keep (CTA)** | After filing the polls (as Discussions). |
| `inspired_by_the_sase_paper` | **Keep (hedged)** | Mapping table, exact version, name disambiguation ([contradiction 7](#internal-contradictions-the-post-cannot-print-unresolved)). |
| `what_came_before` | **Rewrite (personal)** | Your progression, not "standard stages"; one ladder shared with `research_swarms`; don't retell July's tmux story. |
| `multi_provider_swarms` | **Rewrite (narrow)** | [Overclaims](#overclaims-that-are-credibility-hazards); fold into `research_swarms`; supply the Neon-vs-Opus example. |
| `agents_launch_agents` | **Rewrite (shipped)** | LaunchApproval exists; future = ungated spawn. |
| `model_alias_pools` | **Rewrite (shipped)** | Present tense ([fact disputes](#fact-disputes-resolved-by-lead-verification)). |
| `remote_machines` | **Split** | Shipped `%dispatch` → tools section; pooling → future. |
| `goals` | **Rewrite or defer** | Ledger ships; state shipped vs wished. |
| `agent_archive` | **Fold → fork future** | Publish-only caveat ([fact disputes](#fact-disputes-resolved-by-lead-verification)). |
| `agent_control_flow` | **Fold** | Into layers/alternations/wait; fix "deterministicly." |
| `subagents_are_not_enough` | **Merge** | Name the concrete limits (durable identity, visibility, cross-provider, waits beyond a turn). |
| `finalizers` | **Merge** | Into `host_owned_completion`; host picks the door. |
| `commit_tags` | **Merge** | Into `host_owned_completion`; scope to SASE-authored commits. |
| `usage_limits_and_api_costs` | **Merge** | Into the scarcity/agent-CLI cluster; show SASE's usage windows. |
| `auto_retry_agent_failure` | **Keep (short)/fold** | Outage screenshot; name the retried failure classes. |
| `evals` | **Merge** | Into alternations ([contradiction 3](#internal-contradictions-the-post-cannot-print-unresolved)). |
| `recursive_sase_improvement` | **Fold** | One-liner in the factory thesis or close; needs one outward-facing outcome. |
| `breadth_and_depth` | **Merge or cut** | Vague as written; reframe as "agents let one dev go wide — which is also why it got complex." |
| `optimal_experience_not_optimal_performance` | **Rewrite + move** | Out of close; fix title/claim mismatch + typo; own the token cost vs five-provider swarms. |
| `types_of_tokens` | **Rewrite or cut** | Only if it says what you do differently per type (model, effort, fan-out). |
| `everything_is_a_plugin` | **Keep (one paragraph) or Later** | "13 groups SASE scans" ([fact disputes](#fact-disputes-resolved-by-lead-verification)); pluggy/entry-point/companion precision. |
| `plans_that_scale` | **Rewrite** | Drop the comparative; show one `decisions:` block; fix typos. |
| `implemented_before_the_codex_app` | **Retitle or cut** | No pre-2026-02-02 evidence in this repo ([fact disputes](#fact-disputes-resolved-by-lead-verification)). |
| `agent_cli_installs_and_updates` | **Cut or fold** | One sentence on the meta-harness tax of wrapping 7 fast-moving CLIs. |
| `microsoft_ceo_…` | **Cut record; capture quote** | 0 highlights on the ref; quote + timestamp into meta-harness/intro. |
| `sase_is_many_abstractions` | **Cut** | TOC glue. |
| `the_prompt_composer` | **Fold** | Into layers; keep the joke, add the LSP/placeholders substance. |
| `beads_and_birds` | **Cut or rewrite plainly** | "Beads are the bug ticket redesigned for an agent reader"; relate to Yegge's. |
| `bead_lifecycle` | **Later** | Present lifecycle already documented; name the actual defect. |
| `repos_vs_directories` | **Later** | Internal design question; poll candidate. |
| `files_not_tracked_by_a_vcs` | **Later/rewrite** | Snapshots exist; the gap is policy/auto-capture. |
| `artifact_links` | **Merge or later** | Into audited reads. |
| `bob_task_events` | **Later (bob post)** | Three claims in one record; too much context. |
| `monorepo_tools_are_trending` | **Cut** | Unanchored prediction; sits oddly next to SASE's polyrepo design. |

Copy-edit backlog (fix before pasting any claim into prose): `deterministicly`×2,
`scalabiliity`, `effect`→`affect` + `pla`→`plan`, "each of this slop categories",
`compatability`, `unconcious`, "starting to attempting to adopt", "a long ways",
"effected the design", SASE/sase capitalization, straight-vs-smart quotes.

## Ranked changes

1. **Triage all 65 in one sitting — before writing any prose.** Retire
   `sase_blog_drafts.md` and drive from the album's own statuses. Use the
   four-question test (cld/grk, merged): Will the post print this sentence? Could a
   smart reader disagree with it? Is it true today (or labeled future)? Does it carry
   one piece of evidence? Apply the
   [per-record disposition](#consensus-per-record-disposition-for-all-65-records):
   ~30–35 stay active, the rest to `later` (mapped to the existing Later Posts list) or
   `cut`. Flip `skills_should_be_procedural_memories` to `draft` while you're there.
2. **Fix the credibility hazards.** The [overclaims](#overclaims-that-are-credibility-hazards)
   (lab-access speculation, "ONLY job left", the every/any quantifiers, the plan-mode
   comparative) and the [stale shipped-vs-future records](#stale-shipped-vs-future-boundaries).
   These are one-edit fixes that each avert a public fact-check loss.
3. **Resolve the five contradictions**
   ([contradictions](#internal-contradictions-the-post-cannot-print-unresolved)):
   hijack/delete, scarce resource, evals/vibe-evals, never-ready/install-guide,
   single-turn naming — plus the staged-handoff gate wording and the
   finalizers/host-completion merge.
4. **Write the thesis sentence at the top of `sase_blog_contents.md`** (factory frame,
   deterministic-host spine, tree-shaker tone) and resequence the outline:
   worked example after "What is SASE?", Turn before Macros (or terms just-in-time),
   Gates inside Turn, Agent CLIs collapsed, pedagogical (not alphabetical) link order,
   the four missing records added.
5. **Build the centerpiece.** Unblock `^one-bob-e2e-feature` (or narrate this
   five-provider swarm), with real token/cost/concurrency numbers and the
   Neon-vs-Opus disagreement example.
6. **Attach the evidence you already own**
   ([evidence](#evidence-you-already-have-but-have-not-attached)): six screenshots, the
   footprint census box, the LOC breakdown, and the two decision-record stories
   (corpus-before-mechanism; receipts-prove-before-they-skip).
7. **Position against prior art in one paragraph**
   ([positioning](#positioning-against-prior-art)) and hedge or finish the SASE paper;
   capture the Nadella quote or cut the record; file the poll Discussions or soften
   `out_of_tokens`.
8. **Add the three missing beats**
   ([missing beats](#missing-beats-smart-readers-will-ask-about)): commoditization
   answer, Rust core, safety model.
9. **Do the voice pass**: rewrite the 31 Dec 3–4 claims from memory in your own
   cadence; enforce the ~8-term jargon budget; cap self-deprecation at one per
   section and concentrate the rest in "What I got wrong."
10. **Decide the July-post relationship** (retrospective recommended), the fate of
    the nine `draft: true` series posts, and reconcile the contents-file drift
    (missing records, Services/Plugins split, footnote markers). Then draft
    section-by-section, flipping statuses as sections land, and finish with a
    comprehension test on one developer who has never seen SASE.

### Immediate next steps

1. One 30–45 min triage session over the album ([ranked change 1](#ranked-changes)) —
   zero prose.
2. One editing session over the stale/contradictory records
   ([ranked changes 2–3](#ranked-changes)) — they interact, so do them together.
3. Rewrite the outline header: thesis sentence + resequenced sections
   ([ranked change 4](#ranked-changes)).
4. Pick and capture the worked example + numbers ([ranked change 5](#ranked-changes)),
   attach the evidence ([ranked change 6](#ranked-changes)).
5. Draft the spine first (how-I-use → not-ready → what → close), then the pillars,
   promoting statuses as you go; final pre-publish pass = fact/link/typo sweep plus
   re-running the LOC/commit numbers at the publish revision.

## Sources

The five swarm reports beside this file (each lists its own full source trail).
Lead verification: sase checkout at `394ad95ba2` (`src/sase/plugins/inventory.py`,
`pyproject.toml`, `src/sase/macro/alt_inspect.py` and `_directive_alt.py`,
`src/sase/default_config.yml`, `docs/reference/automation/mentors.md`, `git log
--reverse`), `sase memory read obsidian.md roster:decisions`, bob-cli glossary web
(`album-note`, `record-note`, `album-track`) via the opened bob-cli checkout, and
direct counts/reads of `~/bob/sase_blog_zettel/` (65 records, 15 sections, all seed;
six records spot-checked verbatim).

External references (full URLs in the cld report's Sources section): Hassan et al.
arXiv:2509.06216; Hua arXiv:2611.06946; Gloaguen et al. arXiv:2602.11988 (ICLR 2026);
Lee et al. arXiv:2603.28052; Databricks Omnigent; GitHub Agent HQ; Karpathy
llm-council; Yegge's Gas Town essays; the Codex app launch; Shapiro's Five Levels.
