# SASE Blog Zettel album: last call before drafting (round 3, consolidated)

> **Research query:** Find or think of records that should be added to the
> `~/bob/sase_blog_zettel.md` Obsidian album note in preparation for writing the blog
> post that introduces SASE to the world, building on the prior
> `sase_blog_zettel_album_round2.md` research, and end with a ranked list of recommended
> new records.

![Infographic summarizing the last capture pass: the evidence, the five records to capture now, how to keep the album focused, and what to fix before drafting](sase_blog_zettel_album_last_call_infographic.png)

## Bottom line

The album holds **65 records, all 🌱 Seed, across 15 sections, none empty**. Round 2 is
spent: Bryan read it this morning and captured 14 records in one day, so this round's
value is not re-ranking — it is the handful of claims that are **new, newly verifiable,
or newly homeless**. Three findings dominate:

1. **The reader's first question has no record.** Since 2026-08-10, **5,219 commits
   landed on master with no code-review pull request** (last substantive PR: #290,
   merged 2026-08-09); 97.2% of them carry a `SASE_AGENT=` tag, and both the code repo
   and the prompts sidecar (`sase-org/sase--agents`) are **public**. All
   [lead-verified](#lead-verification-of-the-numbers-the-reports-disagreed-on) at HEAD.
   No record says any of this.
2. **A structural gap opened today.** At ~11:53 AM the `automation` section became
   "⚙️ Config + Services + Plugins", and its three records (`jobs_are_deterministic`,
   `everything_is_a_plugin`, `mentors`) cover services and plugins but **zero config**
   — the same rename-then-empty signal that produced both Tools records in round 2.
   Two researchers found this independently.
3. **The album has an honesty blind spot.** Across all 65 records there are **zero
   hits** for `security`, `sandbox`, `sudo`, `trust`, `rust`, `bundle`, and `stitch`
   (lead-verified), while `research_swarms` openly publishes
   `--dangerously-skip-permissions` as step 1 of Bryan's progression. Whether this
   becomes records or notes is the main disagreement between the five reports,
   [resolved below](#the-capture-rule).

**Recommendation:** capture [ranked records **1–5**](#capture-now) now (that puts the
album at 70 seeds), pick **at most two or three of [6–12](#decide-at-capture-time)** at
capture time, and park **[13–17](#default-to-later)** as `⏭️ Later`. The
[corrections](#corrections-where-two-records-now-claim-less-than-what-shipped) and
[notes](#notes-instead-of-records) sections are higher leverage than most new seeds,
and the [hygiene list](#hygiene-to-fix-alongside-capture) will bite assembly if
skipped — especially deciding what happens to the **already-live July launch post** on
sase.sh.

## The capture rule

All five reports agree the danger has flipped from under-capture to album bloat: every
new seed is another card to draft or cut, and `sase_blog_drafts.md` still only tracks
the original ~28 records. grk's test (figure below, carried over) is the consensus
filter; cdx adds a fourth question worth keeping — *can the record's paragraph
distinguish implemented behavior, design intent, and unmeasured benefit?*

<div id="figure-capture-rule">

![When should a leftover idea become a new zettel? Three yes-or-no tests: already a one-sentence claim, this post will use it, and no existing record owns that sentence](sase_blog_zettel_capture_rule__grk.png)

```mermaid
---
title: "When should a leftover idea become a new zettel?"
accTitle: "Album capture rule"
accDescr: "Three yes-or-no tests decide whether an idea becomes a new album record, a dated note, a later seed, or stays on an owned task."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 16
    wrappingWidth: 240
---
flowchart TD
  Q1{{"`**Already a one-sentence claim?**`"}}
  Q2{{"`**Will this post use it?**`"}}
  Q3{{"`**Does a record own that sentence?**`"}}
  REQ["`**Keep in Requirements**<br/>sase_blog.md notes`"]
  LATER["`**Park later or leave**<br/>on the owning task`"]
  NOTE["`**Append a dated note**<br/>to that record`"]
  NEW["`**Mint a new seed**<br/>one claim, one section`"]
  Q1 -->|No| REQ
  Q1 -->|Yes| Q2
  Q2 -->|No| LATER
  Q2 -->|Yes| Q3
  Q3 -->|Yes| NOTE
  Q3 -->|No| NEW
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class Q1,Q2,Q3 decision
  class REQ,LATER,NOTE muted
  class NEW outcome
```

_Mint a zettel only when the idea is already a one-sentence claim this post will use
and no existing record owns that sentence._

</div>

One disagreement had to be refereed before ranking: grk and mus re-pitch records Bryan
skipped during today's round-2 capture pass (`prototype_gone_wild`,
`guardrails_not_permission_prompts`, `supervise_goals_not_agents`), while gem and cdx
treat those skips as curation verdicts and hunt elsewhere. The lead's resolution: a
skip the same morning is real evidence, so no twice-passed pitch ranks "capture now" —
but where the *underlying gap* is objective (the security/limitations blind spot is a
measured zero, not an opinion), the idea stays on the
[decide list](#decide-at-capture-time) with its pass history stated, and with a floor:
**if it is passed a third time, its caveats must land as notes instead** (consensus
across all five).

## Ranked recommended new records

Format: **Title** (`stem`) · section · status · [which reports]. Claims are drafting
prompts in Bryan's register, to be rewritten in his voice.

### Capture now

1. **No Pull Requests** (`no_pull_requests`) · `project` (💾 VCS) · seed · [cld,
   lead-verified; mus and round 2 proposed the adjacent commit-stat record].

   *Since August 9, more than 5,000 commits have landed on SASE's master branch
   without a single code-review pull request. My review moved upstream to the plan
   gate and downstream to the tests, and I don't yet know what that costs.*

   **Why first:** it answers the first question any engineer will ask of an
   agent-built codebase — *does anyone review this code?* — it is measured, and no
   record states it (`host_owned_completion` covers who commits, `commit_tags` what
   the commit says, `mentors` automated review comments, `monorepo_tools_are_trending`
   the prediction). What stands in for diff review is concrete: 66% of recent commits
   carry `SASE_BEAD=` (an approved epic or triaged task upstream), every agent runs
   `just check`, and every master SHA runs the fast CI gate
   (`decisions:ci-two-speed-split`, `decisions:check-full-is-explicit`).
   **Close with the line Bryan highlighted himself** in *How the Claude Code team does
   code review*: "If machines do most of the reading, how does anyone learn the code?"
   (cld's separate `who_learns_the_code` candidate folds in as this closing sentence.)
   **Honest gap:** only Bryan can write the sentence about what he *does* still review
   (e.g. skimming diffs in the Files deck).

2. **Five Layers of YAML** (`five_layers_of_yaml`; alt title "Layered Config with
   Provenance and Trust") · `automation` (⚙️ Config + Services + Plugins) · seed ·
   [cld + gem independently].

   *A plugin is mostly a config layer and a service is a config entry. One deep-merged
   YAML stack — package, plugins, me, this machine, this project — declares SASE's
   models, routines, services, tools, and macros; the TUI can tell me which layer won
   every field and write diffs back to chezmoi; and a cloned repo's command-bearing
   config stays inert until I review its digest (`sase config trust allow`).*

   **Why:** the section renamed itself around a noun with zero records this morning,
   and `^merge-service-plugins` implies Bryan already sees services and plugins as
   kinds of config — this record is that task's thesis. Evidence:
   `docs/reference/config/files-and-merging.md` (five layers, machine overlays,
   project config highest priority, TUI ignores project-local config for its own
   process), the trust digest covering commit hooks / file hooks / executable macros
   (refused to agents and monitors), and the Admin Center's provenance-aware editor
   (gem). The **1,769 schema paths** figure (Scheduler 631, TUI 360) works here *or*
   in `sase_is_too_complex` — use it once.

3. **Rules Become Code** (`rules_become_code`; gem's title "Enforce Invariants in
   Code, Not Prompts") · `automation` or `memory` · seed · [cdx + gem independently;
   mus/grk as notes].

   *Prompt instructions plateau around 90% compliance no matter how loudly you
   capitalize them: when an invariant actually matters, I stop instructing and start
   enforcing — the tool refuses the wrong invocation and tells the caller how to do it
   right.*

   **Why:** the most transferable engineering lesson in the codebase, useful even to a
   reader who never installs SASE, and backed by **five separate shipped mechanisms**:
   `decisions:guarded-recipes` (instruction-led adoption of the check wrapper
   plateaued near **90%**, so a guard now exits 2 on raw runs),
   `decisions:global-install-is-human-only` (banner warnings didn't stop stray
   reinstalls clobbering sibling agents), `decisions:adapters-normalize-harnesses`
   (prompting Muse to use monitors couldn't control its harness's invisible
   keep-alive; the adapter disables it mechanically), goal mutation verbs refusing
   inside agents, and `sase config trust` refusing agents. In `memory` it forms a
   two-step with `AGENTS.md Files are Not Enough` (structure isn't enough either —
   hard invariants belong in the execution path). **Do not** present the 90% figure as
   a before/after performance result (cdx): it is an adoption plateau, and the guards
   are explicitly *guardrails against habit, not a security boundary* — keep that
   caveat in the record.

4. **Swarms Research, I Write** (`swarms_research_i_write`) · `how_i_use_sase` · seed
   · [cld + grk + cdx, three distinct framings merged].

   *About half the records behind this post were first proposed by five-model research
   swarms. I read each report as a PDF, highlighted what rang true, and only
   highlights became records: the swarm finds, argues, and cites; I choose and
   write.*

   **Why:** `how_i_use_sase` has two records, and this is the timed, real,
   end-to-end usage story that already happened — today: ~70 focused minutes reading
   round 2 → 13 highlights → 5 records + 1 task; four single-record claim swarms
   launched in 15 minutes, synthesized within an hour, captured by 12:28 (cld's
   timeline). It is also the honest disclosure an "in my own voice" post owes its
   readers. Fold in grk's album-method angle (*I'm assembling this post the way I now
   assemble software: one claim per Bob-album record, walk by section, draft or cut*)
   and cdx's method point (independent investigation **before** synthesis is
   deliberate — several search paths exist before any answer shapes the others; a
   preserved disagreement that a source settled makes the best example). Label cld's
   "about half" as an estimate (~32 of 65). **Coordination:** if
   `^one-bob-e2e-feature` (Dec 10) picks the album/tracks feature as its bob-cli
   showcase, this record *is* that showcase — don't mint two.

5. **Open Source Down to the Prompts** (`open_source_down_to_the_prompts`) ·
   `project` (or `what`) · seed · [cld, lead-verified].

   *SASE's code is open source, and so are the prompts that wrote it: every agent
   commit links to a public page holding that agent's prompt, macros unexpanded,
   plus content-addressed copies of the external files it referenced.*

   **Why:** a launch-day differentiator any reader can verify in one click —
   `sase-org/sase--agents` is public, and every commit's `SASE_AGENT=` tag links into
   it. Include the honest, funny caveat: publication fails closed on anything
   resembling a secret, and in early November the scanner's unanchored `sk-` rule
   matched the `task-` in agent filenames, withholding four runs and filling 1,515
   error-digest entries — nothing leaked; the scanner was jumpy. Opt-outs exist
   (`visibility: private`, consent at `sase repo init`). **Fallback:** if it feels too
   close to `commit_tags`, make it that record's payoff note instead.

### Decide at capture time

6. **One gate record, two candidate framings** · `gate` · seed · [gem's positive
   framing vs grk + mus's defensive framing; Bryan passed the defensive one once].

   The gates section (2 records) defines what a gate is and that it never blocks an
   agent, but the post publishes `--dangerously-skip-permissions` in
   `research_swarms` and currently answers the obvious safety question nowhere —
   gem's blind-spot scan (zero `security`/`sandbox`/`sudo` hits) makes that
   objective. Pick **one**:

   - **Gates Are Generative Just-in-Time Interfaces** (`gates_are_jit_interfaces`) —
     gem's reframe using **Bryan's own phrase** from `sase_completion.md`: a gate is a
     declarative bundle (12 kinds, `AND`/`OR` branches, typed inputs with secret
     redaction, hash-verified repeatable actions) rendered identically across TUI,
     Telegram, mobile, and CLI, with `/sase_sudo`'s PAM-in-a-real-terminal flow as the
     coolest specialized proof. Never pitched before; not a re-pitch of anything
     skipped. (grk's `same_gate_from_my_phone` folds in as the Telegram sentence.)
   - **Guardrails, Not Permission Prompts**
     (`guardrails_not_permission_prompts`) — grk/mus's direct answer: *my agents run
     with permission prompts off, so SASE puts me back in at the few choke points
     that matter — root, reinstalling SASE itself, trusting a repo's config — and
     each one is a gate.* Skipped once today; most HN-sensitive record; draft with or
     after the security audit.

   Either way, state plainly that these are judgment choke points, not a sandbox
   (that caveat's home is record 8 or [the notes](#notes-instead-of-records)).

7. **Model Independence Has a Maintenance Bill** (`model_independence_has_a_cost`;
   gem's title "Chasing Seven Moving Targets") · `the_agent_cli` or `not_ready` ·
   seed · [cdx + gem independently].

   *Wrapping seven labs' agent CLIs means maintaining one operational contract across
   seven fast-moving, undocumented harnesses — instruction channels that double-load
   or drop context, waits that are secretly keep-alives, billing payloads that change
   shape. Model independence is useful because SASE does that compatibility work, and
   costly because it keeps having to do it.*

   **Why:** makes `sase_is_a_meta_harness` concrete and candid, and balances the
   `not_ready` section, whose three records are all about internal slop rather than
   this external tax. Pick **one** story for the post (the Muse invisible keep-alive
   from `decisions:adapters-normalize-harnesses` is the best), not a provider matrix.
   **Fallback:** a war-story note on `sase_is_a_meta_harness`.

8. **A Prototype Gone Wild** (`prototype_gone_wild`) · `not_ready` · seed · [grk #1 +
   mus #1 vs gem/cdx "respect the pass"; **Bryan has passed this twice**].

   *SASE is a prototype gone wild with about one user, so expect sharp edges.*

   The November annotation pass highlighted it with its full claim; it was never
   created; today's pass skipped it again. grk and mus argue the limitations *list*
   is still genuinely homeless: no security audit yet (the pre-blog audit task is
   still open), workspace isolation is a working-tree boundary not a security domain,
   the Agents tab is the TUI's buggiest surface (Bryan's own 2026-06-18 note), POSIX
   only, ~1 user. `not_ready`'s three records diagnose slop; none states adoption
   honesty. **Lead call:** decide-at-capture, not capture-now, because two passes are
   two passes — but if it is passed a third time, the isolation-≠-sandbox caveat
   *must* land on `one_workspace_per_agent` and the no-audit disclaimer must find a
   home (`^intro-v1` owns the pride lede, not the limitations). All five reports
   agree on that floor.

9. **Check on Goals, Not Agents** (`check_on_goals_not_agents`) · `how_i_use_sase` ·
   seed · [grk + mus; passed once in round 2].

   *Steve Yegge says to stop and read every finished agent's response; with dozens of
   agents that doesn't scale — I check on goals, not individual agents: which
   decision needs me next.*

   Bryan's verbatim Gas Town annotation ("This feels wrong! You need to check on
   goals, not individual agents!"), now backed by shipped machinery: the Rust-owned
   goal ledger (`decisions:goal-ledger`) and the `NEEDS ATTENTION` rollups. Distinct
   from the future-tense `goals` record (which needs its own shipped-reality rewrite
   — [see notes](#notes-instead-of-records)). Section it by how true it is today: the
   ledger shipped; binding/claims/attention UX (`decisions:goals-host-binds`) is still
   future.

10. **Instruction Bundles and Delivery Verification**
    (`instruction_bundles_and_verification`) · `memory` · seed · [gem + mus; grk says
    note].

    *Putting rules in AGENTS.md doesn't guarantee an agent CLI loads them — we caught
    double-loads, dropped home memory, and vendor auto-memory leaks — so SASE renders
    a manifested bundle per invocation through each CLI's explicit channel and audits
    the transcript afterwards (`sase instructions verify`) to prove it arrived.*

    **Why it might earn the fourth memory slot:** 4 of SASE's 7 active feature flags
    and 2 of its 32 decision records exist for this subsystem, and `bundle` has zero
    album hits; it is the *how* behind `memory`'s "AGENTS.md files are not enough."
    cdx's caution applies: a rendered bundle is intended context — delivery still
    needs the verification step; keep those claims separate. **Fallback:** fold the
    manifest/verify sentence into `memory`'s notes.

11. **Unknown Is a Real State** (`unknown_is_a_real_state`) · `tools` · seed ·
    [cdx alone, but distinct and well-evidenced].

    *SASE should show me what it cannot establish: a missing measurement, a lost
    command, stale shared state, or a test failure without enough evidence to blame
    elsewhere. An honest unknown beats a reassuring status inferred from incomplete
    evidence.*

    The cross-cutting honesty policy behind ToolRun triage (`UNKNOWN` until evidence;
    `KNOWN` needs an independent witness and never changes an exit code —
    `decisions:triage-annotates-does-not-change-exit-codes`), `lost` commands, and
    goal freshness. A good draft uses a clearly-labeled illustrative agent reply —
    "the tests failed, but those failures were already there" — then shows what
    independent evidence justifies the sentence. **Fallback:** second paragraph of
    `every_command_is_a_record`.

12. **My Agents Wrote the First Launch Post**
    (`agents_wrote_the_first_launch_post`) · `intro` or `close` · seed · [cld].

    *There's already a SASE launch post on sase.sh: my agents drafted, illustrated,
    and published it in one July day. It isn't mine. This one is.*

    Explains why this post exists and why "in my own voice" matters; the July post
    (`structured-agentic-software-engineering.md`, epic `sase-5k`, live and not
    marked draft) is the evidence. **Check ownership first:** if `^intro-v1` already
    owns this sentence, make it a note there — and either way, do the launch-post
    disposition [hygiene item below](#hygiene-to-fix-alongside-capture).

### Default to Later

13. **The Rust Core Boundary** (`the_rust_core_boundary`) · `what` · later ·
    [gem]. The lede promises "~4.2 million lines of Python and Rust," yet `rust` and
    `sase-core` have zero album hits — an unfired Chekhov's gun.
    `decisions:rust-core-required` gives the crisp, stealable litmus test. Park for
    the architecture post **only if** the lede or `why_a_tui` keeps a one-line
    parenthetical answering why Rust is there.
14. **Prompts Are Data Too** (`prompts_are_data`) · `macros` · later · [mus].
    Monthly prompt-history shards, Stash/Trash/archive, `g<` refill — unglamorous and
    genuinely differentiating, but the macros section is full at 6 and the stash
    screenshots can ride `layers_of_prompt_management` notes meanwhile.
15. **Provider Traffic-Shaping and Auto-Drain**
    (`provider_traffic_shaping_and_drain`) · `the_agent_cli` · later · [gem ranked it
    #2; no other report surfaced it]. The 2-AM story (soft-disable a low-quota
    provider, hard-disable an exhausted one, drain stranded agents onto survivors) is
    strong material for a later operations post; for the intro it duplicates the
    pool/fallback promise `model_alias_pools` already makes.
16. **Not Every Task Needs a Swarm** (`not_every_task_needs_a_swarm`) ·
    `how_i_use_sase` · later · [cdx]. The smallest-adequate-workflow principle; keep
    uncaptured until there's a personal example of choosing *fewer* agents.
17. **Naming Things** (`naming_things`) · `not_ready` or `what` · later · [grk;
    passed twice]. If it stays unminted, spine footnote `[1]` must own pronunciation
    ("sassy"), the Gartner SASE collision, and the Hassan attribution — something has
    to.

## Corrections where two records now claim less than what shipped

Fix these regardless of what gets captured (cld, spot-confirmed against decisions and
docs):

- **`agents_launch_agents`** says agents should "one day" launch agents. They already
  request launches through the Launch Approval gate (`sase launch request`, the
  `/sase_run` skill, shipped Jul–Oct). Rewrite the claim to cover only what is still
  future: unattended launches, or launches written as macros inside an agent's own
  prompt.
- **`files_not_tracked_by_a_vcs`** asks for snapshots of non-VCS files agents read.
  Prompt-referenced external files are already content-addressed into the public
  agents sidecar (`files/objects/sha256/…`). Narrow the claim to files an agent
  *reads without citing*.

## Notes instead of records

Consensus appends (3+ reports or lead-verified), to do in the same sitting as capture:

- **`commit_tags`:** paste the
  [verified provenance numbers](#lead-verification-of-the-numbers-the-reports-disagreed-on)
  — 669/672 commits since Nov 1 carry the agent tag (the 3 exceptions are release
  bookkeeping), ~630 distinct agents, model split Muse 375 · Codex 365 · Grok 280 ·
  Claude 94 · agy 1 since Oct 17 — plus the twelve-generation agent name
  `tailnet-1e.7.1.4.1.7.1.7.1.5.2.1` as a fun aside. Re-derive on publish day. If
  record 5 isn't minted, its public-prompt payoff lands here too.
- **`host_owned_completion`:** rewrite the claim ("started as a hack" is a vibe) to
  carry the payoff: the agent declares, the host stitches/patches/PRs — and the
  **prepared-completion** detail all five reports loved: a green verification monitor
  can let the host commit with **zero follow-up LLM turns**
  (`decisions:receipts-prove-before-they-skip`,
  `decisions:handoffs-end-through-host-completion`). This replaces any standalone
  monitors record (mus's `waiting_without_a_live_model` resolves here).
- **`one_workspace_per_agent`:** one sentence that isolation is a working-tree
  boundary, not a security domain (mandatory if record 8 is passed again).
- **`goals`:** update for shipped reality — the Rust goal ledger exists;
  binding/claims/legends stay future. Don't let the record claim less than shipped.
- **`the_prompt_composer`:** recover the still-lost Vim-mode joke (zero hits across
  all 65 records; the conversion task closed 2026-11-21) plus the `g<`
  placeholder-fill panel.
- **`layers_of_prompt_management`:** attach the three August stash screenshots
  (`img/20260802_1449*.png`).
- **`types_of_tokens`:** the claim is a stub; rewrite toward the spending practice —
  frontier tokens on plans, cheaper on code, cheapest on cleanup routines; the effort
  ladder (`decisions:size-alias-effort-ladder`) and usage windows; the Dec 1 "7m
  until Gemini window resets" anecdote.
- **`mentors`:** Bryan's own comment pair from *How the Claude Code team does code
  review* — "Noise costs more when the author is an agent" → "This feels like the
  problem I was having with mentors" — plus a one-sentence Patch/stitch gloss so
  readers know what mentors review (gem's `patches_and_proposal_stitches` stays a
  later post).
- **`multi_provider_swarms`:** replace "even labs don't have this" speculation with
  the observable workflow claim; the commit-tag model split is this record's
  evidence; provider diversity is a hypothesis about useful disagreement, not a
  guarantee (cdx).
- **`fighting_slop`:** cld's measured janitor stat — 143 of 673 November commits
  (21%) came from `toobig-*` split agents; almost a quarter of the month's commits
  were started by a schedule, not by Bryan. (Don't brag about `sase footprint` until
  `^verify-footprint` closes.)
- **`sase_is_a_meta_harness`:** the Muse invisible keep-alive note (if record 7 isn't
  minted); the provider count is **seven** (agy/claude/codex/grok/muse/opencode/qwen)
  vs the spine's "and three others"; read Hua's *Beyond the Agent Harness* before
  drafting.
- **`memory`:** the dated deletion ledger from `decisions:corpus-before-mechanism`
  (keyword memory built 04-12 → deleted 05-31; episode recall built 05-23 → deleted
  06-15; `keywords:` removed 07-13) — Bryan passed on a standalone record twice, so
  this is its home; plus the guarded-recipes 90% plateau if record 3 lands elsewhere.
- **`delete_stuff`:** its claim still names agent hijacking as the deletion example
  on the same day hijack became a proud `turn` record — pick a different example or
  the two records argue in public.
- **`bead_lifecycle`:** split the claim into what already works (`+1` corroboration
  bars per task type, dual-trigger snooze) vs what v2 still needs; the current
  "needs to be thoroughly designed in v2" undersells shipped triage (gem).
- **`ai_slop`:** keep "a failure I had" separate from "all agent code is slop"; the
  four slop categories are already noted.
- **`memory_and_docs_are_the_same`:** do not ship the docs-replace-instruction-files
  clause until Gao & Chen (arXiv:2608.20195, queued, zero highlights, scheduled
  2027-01-02) is actually read.
- **`microsoft_ceo_thinks_model_agnostic_architecture_is_good`:** still an
  instruction ("Quote… Link to podcast!"), not a claim — rewrite before it drafts.
- **`out_of_tokens`:** the legacy sign-off "No weasels; just work" and a Getting
  Started link (never an install walkthrough).
- **"AI broccoli"** (task note, 2026-09-10): no definition found anywhere — cdx is
  right that an agent must not invent the meaning. Keep it as a drafting question for
  Bryan alone.

## Hygiene to fix alongside capture

1. **Decide the fate of the live July launch post** (cld). `sase.sh/blog/` already
   serves an agent-written "launch post" with HTTP 200, and the index calls it that.
   Unpublish, retitle, or mark it superseded before this post lands, or readers find
   two introductions to SASE. (Pairs with record 12 whether or not it's captured.)
2. **Reconcile the spine.** `sase_blog_contents.md` links 61 of 65 records (missing:
   `agent_hijack`, `alternations`, `mentors`, `the_wait_directive`) and still has
   separate Services/Plugins headings. Owned by `^reconcile-sase-blog-contents`.
3. **Rewire `sase_blog_drafts.md`.** The 65 seeds still ride the original ~28-record
   wave plan; new captures need draft-or-cut tasks on later waves, not Wave 1 (which
   is blocked on four rotten tasks).
4. **Publish-day stats discipline.** Re-derive commit counts (sase + sase-core
   separately), line counts, tag splits, bead counts, and the provider list; the
   [lead-verified table](#lead-verification-of-the-numbers-the-reports-disagreed-on)
   is correct *as of Dec 4 only*. Confirm the Latent Space attribution before
   crediting; date any METR citations (the 2025 study measured a 19% *slowdown* on a
   different tool; its 2026 follow-up warns concurrent-agent timing is unreliable — a
   transparent case study beats a causal number).
5. **Demo staleness.** Tapes last generated 2026-09-15 with pre-rename names;
   regenerating is a ✅ Ready gate for any record that cites a GIF.
6. **Security-audit honesty.** If the pre-blog audit hasn't happened when records 6
   or 8 draft, the records must say so.
7. **Regenerate the annotation snapshot** after capturing, so the next pass sees the
   new records (and snapshot-timing confusion like this round's 13-vs-0 highlights
   doesn't recur).
8. **Status-values check.** `^add-inbox-status` completed Nov 29, but the live album
   schema has no `inbox` value — confirm before any workflow relies on it.

## Reading before drafting

Aggregated library check across the five reports (via `bob ref`):

| Reference | Status | Gates what |
| --- | --- | --- |
| Hua, *Beyond the Agent Harness* (arXiv:2611.06946) | in library, queued, 1 highlight | `sase_is_a_meta_harness` draft |
| Gao & Chen (arXiv:2608.20195) | in library, queued, 0 highlights, blocked to 2027-01-02 | `memory_and_docs_are_the_same` docs clause |
| Hassan et al., *Agentic Software Engineering* (arXiv:2509.06216) | in library, 2 annotations ("…a LOT like gates!") | record 6 color |
| *How the Claude Code team does code review* | **finished**, 6 highlights + 6 comments | record 1's closing line |
| Böckeler, *Harness engineering* · Anthropic *Building effective agents* / *multi-agent research* / *long-running agents* · METR updates · IBM PDL | mixed: queued-legacy or absent | optional drafting context only; don't `bob ref create` unless the mention survives drafting |

No new reading is a prerequisite for records 1–5: SASE's own git history, decisions,
and docs supply the evidence.

## Lead verification of the numbers the reports disagreed on

The five reports cited slightly different commit statistics. Re-measured by the lead at
sase HEAD `394ad95ba2` on 2026-12-04 (methodology: `git log --since`, tag counted when
the body contains `SASE_AGENT=`):

| Measurement | Lead-verified value |
| --- | --- |
| Commits since 2026-11-01 | **672** total, **669** with `SASE_AGENT=` (**99.6%**) |
| The 3 commits without a tag | All release bookkeeping (release 0.19.0 ×2, sync release metadata) |
| Distinct agent names since 2026-11-01 | **~630** |
| `SASE_MODEL=` split since 2026-10-17 | **Muse 375 · Codex 365 · Grok 280 · Claude 94 · agy 1** |
| Commits since 2026-08-10 | **5,219**, 97.2% agent-tagged, only **5** merge commits |
| Last merged non-release PR | **#290, 2026-08-09** ("fix(ci): repair published core compatibility checks"); every later merged PR is a release-please release, and all open PRs are CI-timing/release automation |
| Repo visibility | `sase-org/sase` **public**; `sase-org/sase--agents` **public** (created 2026-07-23) |
| Album keyword scan | 0 hits across 65 records for `rust`, `sase-core`, `bundle`, `sudo`, `trust`, `security`, `sandbox`, `stitch`, `snooze` |
| Cited vault tasks | `^merge-service-plugins` (PLAN), `^reconcile-sase-blog-contents` (in progress), `^plan-sase-blog-drafts` (PLAN), `^one-bob-e2e-feature` (high priority, scheduled 2026-12-10) — all confirmed live |

gem's counts were closest (669/672); cld, mus, and grk were each off by a few commits.
The split since Oct 17 defuses the "just a Claude Code wrapper" reading — Claude lands
the fewest commits. Two smaller conflicts, also resolved: the album has **15** sections
(one report said 16), and the round-2 annotation snapshot showed **13 highlights** to
the researchers who read it early and **0/0** to the one who read it after the capture
pass — the snapshot was evidently regenerated mid-day, so both observations are
honest. **Re-derive every number on publish day; say "landed," not "written."**

## About this report

**Lead synthesis** of five independent reports (`__cdx`, `__cld`, `__grk`, `__mus`,
`__gem`, in this directory) plus the lead's own verification · 2026-12-04 · album at
65 records (vault), sase HEAD `394ad95ba2`.

**Question, as the lead restated it:** Help find or think of records that should be
added to the `~/bob/sase_blog_zettel.md` Obsidian album note, in preparation for
writing the blog post that introduces SASE to the world. Prior related research:
`research:202612/sase_blog_zettel_album_round2/sase_blog_zettel_album_round2.md`. End
with a ranked list of recommended new records.

**Inputs:** the five registered round-3 reports (read via `sase artifact read`, moved
into this directory with their suffixes preserved; grk's figure assets moved
alongside), the round-2 consolidated report, the decisions roster (audited read), the
live album and vault tasks, and lead measurements at sase HEAD `394ad95ba2` (git tag
counts, `gh` PR/visibility metadata, album keyword scans). Peer-report provenance:
"No Pull Requests," "Open Source Down to the Prompts," and the launch-post finding are
cld's; the config gap is cld+gem; rules-become-code is cdx+gem; the blind-spot scan
and JIT-gates reframe are gem's; the capture rule and figure are grk's; the
prototype-gone-wild and monitors evidence is grk+mus's. The lead re-verified every
load-bearing number rather than trusting any single report; where reports conflicted,
the resolution and the losing numbers are stated in
[Lead verification](#lead-verification-of-the-numbers-the-reports-disagreed-on).
