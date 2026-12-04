# SASE Blog Zettel album, round 3: what two research rounds missed

> **Research query:** Help find or think of records that should be added to the
> `~/bob/sase_blog_zettel.md` Obsidian album note, in preparation for writing the blog
> post that introduces SASE to the world. Prior related research:
> `research:202612/sase_blog_zettel_album_round2/sase_blog_zettel_album_round2.md`. End
> with a ranked list of recommended new records.

**Researcher:** cld · **Date:** 2026-12-04 · **Album state read:** 65 records, all 🌱
Seed, 15 sections (vault HEAD `76e425ba1`, 13:05 EST) · **sase HEAD:** `394ad95ba2`

## Bottom line

Round 2 is done. You read it this morning, highlighted six record titles, and captured
five of them by 09:24. The sixth (*One Ordinary Change*) became the
`^one-bob-e2e-feature` task. You passed on the other nine candidates, and you added four
records of your own (mentors, wait, hijack, alternations). **Re-ranking round 2's
leftovers would mostly repeat ideas you have already turned down**, so this report hunts
for things neither round looked at. I ran a keyword audit of all 12 prior-round files to
confirm each candidate below is new, or new in its framing.

The main finding comes from git and GitHub, not the vault. **5,214 commits have gone
straight onto SASE's master branch since 2026-08-09, the last day a code-review pull
request merged. 5,075 of them (97%) carry a SASE agent trailer.** No record in the album says so, yet it is the first question any
engineer will ask: *does anyone review this code?* Three more fresh records come from
the same digging:

- **Config has no records.** Today you renamed the `automation` section to "⚙️ Config
  \+ Services + Plugins" and filed a PLAN task to merge Services and Plugins into
  "Configuration". None of its three records is about configuration. This is the same
  rename-then-empty pattern that produced two highlighted Tools records in round 2.
- **SASE's prompts are public.** Every agent commit links to a page in the public
  `sase-org/sase--agents` repo. That repo publishes the prompt (macros unexpanded) of the
  agent that wrote the commit. For an open-source launch, that is a one-click,
  verifiable differentiator.
- **This album was itself built by research swarms.** By my estimate (method in the
  swarm section), about half of the 65 records came out of swarm reports that you
  highlighted. Today's timestamps already make it a timed, end-to-end usage story.

**Recommendation:** capture records **1–4** from the ranked list at the end. Decide
**5–7** at capture time. Park **8** as `⏭️ Later`. Also apply the
[notes and corrections](#notes-instead-of-records). Two of them fix records that now
claim *less* than what has shipped (`agents_launch_agents`,
`files_not_tracked_by_a_vcs`).

## What round 2 settled (so this round doesn't relitigate it)

Your 13 highlights on the round-2 report
(`ref/chat/sase_blog_zettel_album_round2.md`, synced 14:36 UTC) give a clean verdict
on every candidate:

| Round-2 candidate                                                                                                                  | Highlighted? | Outcome                                                  |
| ---------------------------------------------------------------------------------------------------------------------------------- | ------------ | -------------------------------------------------------- |
| The Machine Is the Bottleneck · Every Command Is a Record · Turn, Session, Clan, Tribe · Every Commit Names Its Agent · Types of Tokens | ✅           | Captured 09:04–09:24 (`commit_tags`, `types_of_tokens`)  |
| One Ordinary Change, End to End                                                                                                    | ✅           | Became `sase_blog#^one-bob-e2e-feature` (sched. Dec 10)  |
| Prototype Gone Wild (approved in Nov)                                                                                              | ❌           | Intro already uses the phrase; treat as declined         |
| Plans Outlive the Chat · Supervise Goals · Guardrails · Mechanism Follows Corpus · Waiting Without a Live Model · Naming · Big Phases Lie | ❌           | Declined; not re-proposed here                           |
| Notes: plugin entry points, *Beyond the Agent Harness*, drafts wiring, spine reconcile                                             | ✅           | Done or in progress (`^reconcile-sase-blog-contents`)     |

Since round 2, the album grew from 51 to 65 records. The `plugins` section key was
removed, and `automation` became **⚙️ Config + Services + Plugins** (vault commits
`70b89d5e8`, `60b27eb65`, `c94a8a045`, 11:51–11:53 today). Current section sizes:
`turn` 8 · `future` 9 · `what`, `macros`, `plan` 6 · `the_agent_cli`, `project`,
`close` 4 · `intro`, `memory`, `not_ready`, `automation` 3 · **`gate`, `tools`,
`how_i_use_sase` 2**.

## Fresh evidence

### 1. Agents land on master, and pull requests stopped in August

From `gh pr list -R sase-org/sase` (all 166 merged PRs) and `git log` at `394ad95ba2`:

| Month (2026)  | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec 1–4 |
| ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- |
| Merged PRs    | 34  | 15  | 22  | 47  | 34  | 11  | 0   | 2   | 1   | 0       |
| Commits (no merges, from Aug 10) | | | | | | 1,467 | 1,890 | 1,181 | 642 | 34 |

- The last merged PR that wasn't a `chore(` release or CI-timing PR is **#290 on
  2026-08-09** ("fix(ci): repair published core compatibility checks"). The Oct and Nov
  merges are release-please releases.
- **Since 2026-08-10, 5,214 commits went straight to master**, and 5,075 of them (97%)
  carry `SASE_AGENT=`. Since Nov 1 there have
  been 673 commits and one merge commit (release 0.19.0, #322). 670 of the 673 carry a
  `SASE_AGENT=` trailer; the other three are release-bookkeeping commits. Only 4 PRs
  were opened since Nov 1, all automation (three CI shard-timing refreshes and release
  0.19.1), and all are still open.
- **What stands in for diff review** is upstream of the code, at the plan, and
  downstream of it, in tests:
  - **Upstream:** 444 of the 673 commits (66%) carry `SASE_BEAD=`, meaning they
    implement a bead from an approved epic or a triaged task. 37 carry `SASE_PLAN=`.
  - **Downstream:** each agent runs `just check`; every master SHA runs the fast CI
    gate; the exhaustive matrix runs on a schedule (`decisions:ci-two-speed-split`,
    `decisions:check-full-is-explicit`).
- **In your own words:**
  - You highlighted this on page 14 of *How the Claude Code team does code review*
    (finished 2026-10-23): **"If machines do most of the reading, how does anyone learn
    the code?"**
  - On page 10 of the same article, at "Noise costs more when the author is an agent",
    you commented: *"This feels like the problem I was having with mentors."*
- **640 distinct agent names landed the 670 agent commits since Nov 1**, roughly one
  agent per commit.

No existing record states any of this:

- `host_owned_completion` covers *who* commits.
- `commit_tags` covers *what the commit says*.
- `monorepo_tools_are_trending` predicts that review tooling will change.
- `mentors` describes automated review comments.

**Honest gap:** I can show that there are no PRs. I can't show whether you skim diffs in
the TUI's Files deck. Only you can write the sentence about what you actually review.

### 2. Config + Services + Plugins has no record about config

The section now holds `jobs_are_deterministic`, `everything_is_a_plugin`, and `mentors`.
None of them describes configuration, which is now the section's first word. Your open
`sase_blog#^merge-service-plugins` task ("Merge 'Service' and 'Plugins' sections into
new 'Configuration' section!", `type:: PLAN`) implies you see services and plugins as
kinds of config. The docs back that up:

- **Five deep-merged layers** (`docs/reference/config/files-and-merging.md`):
  1. Package `default_config.yml`.
  2. Plugin defaults via `sase_config` entry points; lists concatenate.
  3. User `~/.config/sase/sase.yml`; lists *replace*.
  4. `sase_*.yml` overlays, where only the overlay whose `id.machine_name` matches this
     machine is applied.
  5. The project's own `sase/sase.yml`, which has the highest priority.
- **Services and plugins really are config.** Service procs are declared under
  `service.procs`. The defaults are `scheduler` (on) and `gateway` (`enabled: false`). A
  machine overlay can switch a proc off on one machine, and plugins contribute config
  layers.
- **Your three machines share one config.** It lives in the chezmoi repo, which is
  listed as the "global SASE configuration source".
- **A cloned repo's config can't run commands until you review it.**
  - `sase config trust allow` records a digest of the command-bearing parts: commit
    hooks, file hooks, and executable macros.
  - Until then, those parts are dropped before merging.
  - Agents and monitors are refused the trust commands.
  - The TUI ignores project-local config for its own process.
- **The size, which cuts both ways:** 11 key families and **1,769 schema paths**. The
  biggest families are Scheduler 631, TUI 360, and Repositories/VCS 242. This number
  helps the "everything is configurable" story and also the `sase_is_too_complex`
  confession.

### 3. Every commit links to a public prompt

- `sase-org/sase--agents` is **public** (created 2026-07-23, per `gh repo view`).
- Every agent commit's trailer links to
  `…/sase--agents/blob/main/agents/<global-name>/README.md`.
- Per `docs/reference/agents/hood-sync.md`, after the primary commit succeeds,
  `sase stitch create` publishes the committing run's prompt to
  `prompts/<YYYYMM>/<name>.md`.
  - The prompt body is `raw_macros.md`, so reusable `#macro` references stay visible.
  - Referenced files outside the repo are copied in, content-addressed under
    `files/objects/sha256/…`.
  - Approved tale and epic plans get their own entries.
- **Opt-outs:** `visibility: private` or `disabled: true`, and publication only starts
  after explicit consent at `sase repo init`.
- **An honest, funny caveat:** publication fails closed on anything that looks like a
  secret. On Nov 1–2, the scanner's unanchored `sk-` rule matched the `task-` in agent
  filenames. That withheld four runs and filled 1,515 error-digest entries across 18
  digests (`research:202611/agent_publication_openai_key_false_positives/…`). Nothing
  leaked; the scanner was just jumpy.

Prior rounds treated the archive as plumbing, as evidence for `agent_archive` and
`decisions:agents-sync-publish-only`. None framed it as a claim a reader can check in one
click: *the code is open source, and so are the prompts that wrote it.*

### 4. This album was built by the swarms it describes

All timestamps are EST on 2026-12-04, from your daily note, `sase_blog.md` work logs,
and the research repo's git log.

**Reading round 2:**
- 06:45–09:30, about 70 focused minutes across four READ pomodoros.
- Result: 13 highlights → 5 records captured 09:04–09:24, plus 1 task.

**Four single-record claim swarms (mentors, wait, hijack, alternations):**
- 09:45–10:00 (15 min): you launched all four ("apollo research").
- Each swarm ran five researchers (cdx/cld/gem/grk/mus) plus a synthesis.
- Syntheses landed 10:25–10:40.
- Records captured 12:10–12:28, after about 35 minutes of reading and capture
  pomodoros.

**Album-wide:**
- About **22 records** trace to your 27 highlights on the Nov 25 report (round 2's lead
  verification).
- **5** trace to today's round-2 highlights.
- **5** more had their claim and section argued out by a dedicated swarm
  (`glossary_and_decisions_memory_webs` on Dec 3, plus today's four).
- That's **about 32 of 65**. The 22 is round 2's "almost one-to-one" mapping, so treat
  "about half" as the safe phrasing.

This is the timed, real "one ordinary task" that round 2's #11 asked for, and it already
happened. It doesn't replace your bob-cli showcase task, which demos SASE on another
codebase. It is the honest disclosure an "in my own voice" post owes readers: *the
swarms found, argued, and cited; I chose and wrote.*

### 5. SASE already has a launch post, written by agents

- `docs/blog/posts/structured-agentic-software-engineering.md` ("SASE: Structured
  Agentic Software Engineering", 2026-07-08) is **not** marked `draft:`.
- On 2026-12-04, `https://sase.sh/blog/` and the post's URL both return HTTP 200.
- An epic wrote it in one day: `sase-5k.1` drafted it, `.2` added demo media, and `.3`
  published it. The commits carry `SASE_AGENT=sase-5k.1` trailers.
- 47 commits have touched the file since then.
- Nine May "series" posts, `[00]`–`[09]`, sit beside it as `draft: true`.
- The blog index still introduces it as "the launch post".

Your `sase_blog` project goal is *"My SASE post, **in my own voice**, is live on
https://sase.sh!"* Its cancelled siblings ("Re-frame blog post as a 'goodbye' to
SASE?!", "Read `blog00_launch_post_review_consolidated`") suggest you've already reacted
to agent-written drafts. No record says why this post exists when one is already live.

### 6. Smaller measured facts

- **Routine-launched agents landed 23% of commits since Nov 1.**
  - 143 of 673 commits came from `toobig-*` agents (92 `refactor`, 51 `test` splits),
    which is 21%.
  - 13 came from `chop.refresh_docs`.
  - So almost a quarter of SASE's November commits were started by a schedule rather
    than by you. Most of them clean up files that agents let grow too large.
- **One real agent name is twelve generations deep:**
  `tailnet-1e.7.1.4.1.7.1.7.1.5.2.1`.
- **Two "future" records describe work that has partly shipped:**
  - **Agent-initiated launches:** `sase launch request` plus the Launch Approval gate
    (`feat: add launch approval pending-action infrastructure`, 2026-07-06;
    `feat(gate): stage launch requests and agent-origin run`, 2026-10-29; the
    `/sase_run` skill). Agents already *request* launches.
  - **Snapshots of non-VCS files:** prompt-referenced external files are copied,
    content-addressed, into the agents sidecar.
- **The 2026-05-08 `[00]` draft has a section titled "Scarcity Is Coming For Our Robot
  Budgets"** that cites *The AI Daily Brief*'s "token scarcity" framing. Your
  `sase_blog` note "REFERENCE: AI daily brief" (2026-08-11) still has no home in the
  album.

## Notes instead of records

Append these to existing records in the same sitting as capture:

- **`agents_launch_agents` (correction):**
  - The claim says agents should "one day" launch agents. They already can: they
    request it through the launch gate (`sase launch request` + Launch Approval,
    shipped Jul–Oct).
  - Rewrite the claim to cover only what is still future, e.g. launches without a
    per-launch approval, or launches written as macros inside the agent's own prompt.
- **`files_not_tracked_by_a_vcs` (correction):** Files referenced in prompts are already
  snapshotted, content-addressed, into the agents sidecar (`files/objects/sha256/…`).
  The gap is files an agent *reads* without citing them. Narrow the claim to that.
- **`commit_tags`:**
  - 670 of 673 commits since Nov 1 carry the agent trailer; the other three are release
    bookkeeping.
  - 640 distinct agents landed them.
  - Add the twelve-generation agent name as a fun aside.
  - If record #4 below isn't captured, its public-prompt payoff goes here.
- **`mentors`:** Your own comment on the Anthropic code review article: *"Noise costs
  more when the author is an agent"* → *"This feels like the problem I was having with
  mentors."* It's the most honest sentence available for this record.
- **`sase_is_too_complex`:** 1,769 config schema paths, with Scheduler alone at 631.
  (Use it here or in record #2, not both.)
- **`fighting_slop`:** 143 of 673 November commits were `toobig_split` agents. Use this
  unless record #7 is captured.
- **`types_of_tokens`** (or `usage_limits_and_api_costs`): Home for "REFERENCE: AI daily
  brief" and the `[00]` draft's "token scarcity" framing.
- **`layers_of_prompt_management`:** The `[02]` draft's "Don't Reach for Workflows
  First" ladder: plain `.md` → `input:` + Jinja → `---` segments with `%wait` → YAML
  workflow only when the graph must branch.
- **`monorepo_tools_are_trending`:** Cross-link to record #1. A trunk receiving about
  650 agent commits a month with no PRs is the concrete reason review tooling has to
  change.

## Considered and not recommended

- **"The TUI Is Just a Client"** (the service host keeps running when the TUI closes).
  The docs confirm a systemd/launchd service host, but I couldn't confirm that agents
  survive a TUI exit. Don't capture it until that's verified.
- **"SASE doesn't generalize hooks"** (your 2026-08-07 "NOT hooks" note). The evidence is
  mixed: Claude runs get a `PreToolUse` guard via inline settings. That's not a clean
  claim yet.
- **"Convergent evolution"** (the industry keeps shipping SASE's primitives). I found no
  receipts beyond `implemented_before_the_codex_app`.
- **Round 2's declined candidates**, the AI broccoli note (still no claim), and the
  standalone SWE timeline (cut earlier). Not revived.

## Hygiene

1. **Decide what happens to the live July launch post before publishing.** The blog
   index calls it "the launch post". Unpublish it, retitle it, or mark it superseded, so
   readers don't land on two "introductions to SASE". This is true whether or not you
   capture record #5.
2. **Wire every new seed into `sase_blog_drafts`.** That's your open
   `^plan-sase-blog-drafts` task: 14 seeds were added today, and the drafts plan
   predates most of them.
3. **Re-derive the PR and commit numbers on publish day.** Say "landed", not "written",
   and say "no pull requests", not "no review", unless you mean it.

## Method and sources

- **Vault:** `sase_blog_zettel.md` and all 65 record files (frontmatter and bodies);
  `sase_blog.md`, `sase_blog_contents.md`, `sase_blog_0_legacy_notes.md`,
  `sase_pre_blog.md`, `sase_post_blog.md`, `done/sase_blog_done.md`, today's daily
  note, and the vault git log since Dec 2.
- **Annotations** via `bob ref show`:
  - The round-2 report: 13 highlights.
  - *How the Claude Code team does code review*: 6 highlights, 6 comments.
  - Several other agent-engineering refs, which had no annotations.
- **Prior research:** the round-1 and round-2 syntheses and sub-reports, used only for a
  keyword audit to avoid repeats.
- **sase repo:**
  - `git log` trailer and type tallies since Nov 1 and since Aug 10.
  - `docs/reference/config/*`, `docs/reference/agents/{hood-sync,service-host,agent-launches}.md`.
  - `docs/blog/posts/*` frontmatter and sections.
  - `src/sase/default_config.yml`.
  - The decisions roster and glossary (audited reads).
- **GitHub metadata:** PR list and repo visibility for `sase-org/sase` and
  `sase-org/sase--agents`. I didn't read any file contents from GitHub.
- **Not consulted:** this swarm's peer reports. I also didn't open today's separate
  "finishing the blog" reports, so this report stays independent.

Library check: 1 of 1 cited references already in your library (1 finished: *How the
Claude Code team does code review*).

## Ranked recommended new records

Format: **Title** (`stem`) · section · status. Each *claim* is a drafting prompt for you
to rewrite in your own voice.

### Capture now

1. **No Pull Requests** (`no_pull_requests`) · `project` (💾 VCS) · seed.
   - **Claim:** *Since August 9, more than 5,000 commits have landed on SASE's master
     branch without a single code-review pull request. My review moved upstream to the
     plan gate and downstream to the tests, and I don't yet know what that costs.*
   - **Why first:** It answers the reader's first question, it's measured, and no
     record states it.
   - **Evidence:** [§1](#1-agents-land-on-master-and-pull-requests-stopped-in-august).
   - **Close it with** the line you highlighted yourself: "If machines do most of the
     reading, how does anyone learn the code?"
   - **Risk:** You must write the sentence about what you *do* review.
2. **Five Layers of YAML** (`five_layers_of_yaml`; alternative title "Everything Is
   Config") · `automation` (⚙️ Config + Services + Plugins) · seed.
   - **Claim:** *A plugin is mostly a config layer and a service is a config entry. One
     deep-merged YAML stack (package, plugins, me, this machine, this project) declares
     SASE's models, routines, services, tools, and macros. A cloned repo's commands stay
     inert until I review their digest.*
   - **Why:** It fills the half of today's renamed section that has no records, and it
     gives `^merge-service-plugins` its thesis.
   - **Evidence:** [§2](#2-config--services--plugins-has-no-record-about-config).
   - **Use** the 1,769-key figure here or in `sase_is_too_complex`, not both.
3. **Swarms Research, I Write** (`swarms_research_i_write`) · `how_i_use_sase` · seed.
   - **Claim:** *About half the records behind this post were first proposed by
     five-model research swarms. I read each report as a PDF, highlighted what rang
     true, and only highlights became records: the swarm finds, argues, and cites; I
     choose and write.*
   - **Why:** It's a timed, real end-to-end usage story that already happened today,
     it's honest disclosure for an "own voice" post, and the section has only two
     records.
   - **Evidence:** [§4](#4-this-album-was-built-by-the-swarms-it-describes).
   - **Fallback:** A dated note on `research_swarms`.
4. **Open Source Down to the Prompts** (`open_source_down_to_the_prompts`) · `project`
   (or `what`) · seed.
   - **Claim:** *SASE's code is open source, and so are the prompts that wrote it:
     every agent commit links to a public page holding that agent's prompt, macros and
     all.*
   - **Why:** It's a launch-day differentiator any reader can verify in one click.
   - **Evidence:** [§3](#3-every-commit-links-to-a-public-prompt), including the
     `task-`/`sk-` secret-scanner story as the honest caveat.
   - **Fallback:** If it feels too close to `commit_tags`, make it that record's
     payoff note instead.

### Decide at capture time

5. **My Agents Wrote the First Launch Post** (`agents_wrote_the_first_launch_post`) ·
   `intro` (or `close`) · seed.
   - **Claim:** *There's already a SASE launch post on sase.sh: my agents drafted,
     illustrated, and published it in one July day. It isn't mine. This one is.*
   - **Why:** It explains why this post exists and why "in my own voice" matters.
   - **Evidence:** [§5](#5-sase-already-has-a-launch-post-written-by-agents).
   - **Check ownership:** Make sure `^intro-v1` doesn't already own this sentence. If
     it does, add it to that task's notes instead.
6. **Who Learns the Code?** (`who_learns_the_code`) · `not_ready` · seed.
   - **Claim:** *Around 650 agent commits a month, from about as many distinct agents,
     land on a codebase I can no longer hold in my head, and I have no answer yet to
     the question of who learns it.*
   - **Default:** Make it #1's closing sentence. Capture it separately only if you want
     a comprehension-debt record alongside `sase_is_too_complex`.
7. **Janitors Land a Quarter of My Commits** (`janitors_land_a_quarter`) ·
   `how_i_use_sase` (or `not_ready`) · seed or note.
   - **Claim:** *Almost a quarter of SASE's November commits were launched by a
     schedule, not by me, and most of them split files that other agents let grow too
     big.*
   - **Evidence:** [§6](#6-smaller-measured-facts).
   - **Default:** A note on `fighting_slop`.

### Default to Later

8. **Known Limitations** (`known_limitations`) · `not_ready` · ⏭️ later.
   - **Claim:** *Here is exactly what's broken today.* It's a plain list with no slogan:
     the Agents tab is the buggiest surface, the security audit hasn't happened, it's
     POSIX only, and it has about one user.
   - **Why:** Your own notes "Create list of limitations!" (2026-06-07) and "Mention
     that the agents tab is the buggiest part of the TUI!" (2026-06-18) still have no
     record.
   - **Confidence:** Low. You passed on round 2's similar *Prototype Gone Wild*, so
     capture this only if the `not_ready` wave feels thin.
