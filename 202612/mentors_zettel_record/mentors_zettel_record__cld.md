# A `claim` and `section` for a new "Mentors" record in the SASE Blog Zettel album

> **Research query:** What `claim` (one to four sentences) and `section` should the new
> `~/bob/sase_blog_zettel/` record for **Mentors** carry? See the `^record-mentors` task
> in `~/bob/sase_blog.md` and bob-cli's `glossary:record-note` strand for context.
>
> **Researcher:** cld (one of five independent researchers) · 2026-12-04

## Bottom line

```text
My mentors are named after the SASE paper's mentorship-as-code, but I built them backwards: the paper's rules shape agents before they work, while my mentors are reviewer agents that critique each commit after the fact. When the author is an agent, every nit becomes another commit and another review round, so the rules worth keeping now live in memory and my mentors sit idle.
```

**Section:** `memory` (🧠 Memory). **Title:** `Mentors`. **Stem:** `mentors`.

Two sentences, 378 characters, 64 words. The first sentence says what mentors are and
how they differ from what the paper meant. The second says why that difference matters
when agents write the code, and what happened to the feature. Every part of it rests on
evidence from the repo, the vault, or SASE's own usage data (see
[the evidence](#what-the-evidence-says)).

## What the field must be

From the album note (`~/bob/sase_blog_zettel.md`) and bob-cli's `glossary:record-note`
strand:

- A record note is a durable item in the album's folder: `type: "[[record]]"`,
  `parent: "[[sase_blog_zettel]]"`, schema fields in frontmatter, and optional dated
  `## Notes` bullets (the album sets `dated_notes: true`).
- `claim` is required, and the album's `index_facets: [status, claim]` makes it the
  record's blurb in the generated index, Record Cards, and the `.base` tables. It has
  to work as a standalone dek in Bryan's voice ("one claim per record, in my own
  voice"), not as a topic label.
- `section` is required and must be one of the 16 declared keys. With
  `walk_by: section`, the record's walk position comes from its section and then its
  title.
- Hygiene carried over from the earlier glossary-webs claim research: keep it on one
  line, with no backticks, asterisks, or embedded double quotes, and no file paths or
  YAML keys. Evidence goes in `## Notes`.
- Length calibration, measured today across all 61 records: median 181 characters, p90
  302, max 620. A one-idea claim usually fits in one sentence. A claim that carries a
  short story (here: origin, inversion, and outcome) can justify two sentences, the same
  way the 414-character glossary-webs claim did.

## What mentors are (verified)

From `docs/reference/automation/mentors.md` and the scheduler code
(`src/sase/ace/scheduler/mentor_checks.py`):

- Mentors are **automated AI code-review agents for Patches**. A `mentor_profiles`
  entry matches a Patch's regular commits by `file_globs`, `diff_regexes`,
  `amend_note_regexes`, or `first_commit`. Each mentor in a profile has a `role` and a
  set of `focus_areas`.
- The scheduler's `mentor_checks` job, in the fast lane, starts them on **Ready/Mailed**
  Patches once every non-`!` hook on the latest regular commit is ready. Each mentor runs
  the `#mentor` macro and writes structured JSON comments (`error` / `warning` /
  `suggestion`) to `~/.sase/mentors/`.
- In the TUI, `,C` opens the Mentor Review modal. `Space` accepts individual comments,
  then `a` or `A` launches one `make_mentor_changes` agent that proposes or commits the
  accepted changes. Mentors on older commits are killed when a newer commit lands.
- Matching runs against "ALL commits since the last MENTORS entry" for the latest
  regular stitch. A commit produced by applying mentor feedback is therefore a new
  regular stitch, and matching profiles run on it again. That re-review loop is built
  into the design.

## What the evidence says

### 1. The idea came from the SASE paper's "MentorScript"

- `~/bob/sase_ideas.md`, captured **2025-12-19** and marked `@ACCEPTED`: *"Replace QA
  agents with parallel **MentorScript** agents that run after ANY change based on
  triggers (ex: if a test file was modified)?!"* (`ID::sase_qa_mentor_idea`). Two days
  later, `ID::sase_mentors` (2025-12-21) and `prompts/sase_mentors.md` specified
  `sase run mentor` and `mentor_profiles` with `file_globs` and `diff_regexes`. Those
  are the triggers.
- The paper (Hassan et al., *Agentic Software Engineering*, arXiv 2509.06216, in
  Bryan's library) defines its ATME pillar as **"mentorship-as-code"**. Its purpose is
  *"to transform mentorship from an implicit, ephemeral activity (e.g., comments in a
  code review) into an explicit, evolving, and codified discipline"*. The guidance is
  *"provided by the human coach and durably consumed by agents"*. The paper also names
  the grassroots version: meta-prompt files (CLAUDE.md, AGENT.md) that *"load
  'institutional knowledge' before every agent task."*
- The inversion: in the paper, the **mentor is the human**, and mentorship becomes rules
  that agents consume **before and during** their work. SASE's mentors are AI
  reviewers that consume the rules **after** a commit, and they produce exactly what
  the paper wanted to eliminate: ephemeral code-review comments. The name comes from
  the paper, but the information flows the other way. This is the record's most
  original insight, and it pays off the Intro record *Inspired by the SASE Paper*.

### 2. The feature boomed and then went quiet

| When | What | Source |
| --- | --- | --- |
| 2025-12 → 2026-01 | Built in the gai era for Google CLs, with domain mentors (AIP, SQL, "duckie", dead-code, package-structure, out-of-scope) | `now_sase.md`, `sase_ideas.md` |
| 2026-02 | Migrated from gai to sase (14 mentor commits) | `git log --grep=mentor` |
| 2026-03 | Peak: **139 mentor commits**. The `better_mentors` redesign added JSON comments, the review modal, and role plus focus areas. Bryan added the `gotchas` and `complete` profiles | `prompts/better_mentors.md`, `fce2cd30d9`, `abab05658d` |
| 2026-04 → 2026-07 | Tapering: 55, 16, 2, 1 commits | `git log` |
| **2026-08-09** | Bryan deletes his own `mentor_profiles` as *"obsolete / old"* | `21da671e2b` |
| 2026-10-23 | Bryan annotates Anthropic's code-review post (below) | `lib/blogs/solving_code_review_at_anthropic.md` |
| Today | ~6.6K lines across 43 tracked non-test files plus 18 test files. The `mentor_checks` job still polls Patch files every few seconds | `git ls-files`, `default_config.yml` |

### 3. Nobody uses mentors, including Bryan

- **`sase footprint`** (SASE's usage census, recording since 2026-07-06) shows
  `tui:leader.review_mentors`, `view:modal.mentor_review`, `macro:mentor`,
  `macro:make_mentor_changes`, `auto:axe.hooks.mentor_checks`, and
  `cli:config.mentor-match` all at **0 human · 0 agent · 0 automation uses** since
  they entered the catalog on 2026-10-28.
- **Patch files on athena:** sase's archive holds about 306 Patches (July to August
  2026). **68** have a `HOOKS:` field, but **0** have a `MENTORS:` field, even though
  profiles were still configured until August 9. No Patch file in any project on athena
  has a `MENTORS:` entry, and `~/.sase/mentors/` does not exist. (I did not check apollo
  or the Mac.)
- Most of Bryan's ~17K sase commits never touch a Patch at all. Host-owned completion
  commits straight to `master`, so the Ready/Mailed gate that mentors depend on rarely
  comes up.

### 4. Bryan already named the failure mode himself

On 2026-10-23, in Addy Osmani's *How the Claude Code team does code review*, Bryan
highlighted *"Noise costs more when the author is an agent. A person can wave off a nit
in seconds. An agent fixes it, which means another commit and another round of
review"* and added: **"This feels like the problem I was having with mentors."** The
same post's fixes (round caps, diff-only re-review, *"flag the class of bug"*, *"no
repeats of findings already posted"*) all try to make review feedback stick. The
claim's second sentence paraphrases this in Bryan's own framing. The round-1 album
research already floated *My Reviewers Were Too Noisy* (`mentors_too_noisy`) from the
same highlight. This claim goes further by explaining why the noise happened.

### 5. The rules worth keeping now live in memory

The deleted `gotchas` mentor had five focus areas. At least two of them survive as
memory that agents read before writing code:

- `keymap_config_sync` → the core memory *Code Conventions and Gotchas* ("update the
  keymap configuration in `src/sase/default_config.yml`"). It is inlined into every
  agent's instructions. The matching AGENTS.md line was fixed on **2026-03-21**, the
  same day the gotchas mentor was added. Bryan encoded the same rule both ways, and
  only the memory version survived.
- `nvim_syntax_sync` → the `ace.md` reference memory, *Patch Suffix Syntax
  Highlighting* ("the `sase-nvim` linked repo's `syntax/…`").

This matches the paper's own diagnosis. It also fits Bryan's Memory-section confession
on *AGENTS.md Files are Not Enough*: *"I've implemented memory every wrong way
possible…"* Mentors were one of those wrong ways: mentorship implemented as review.

## Candidate claims

| # | Claim | Chars | Best section | Verdict |
| --- | --- | --- | --- | --- |
| **A** | *My mentors are named after the SASE paper's mentorship-as-code, but I built them backwards: …sit idle.* (the bottom line) | 378 | `memory` | **Recommended.** Original (the paper inversion), arguable, honest, grounded in usage data and in Bryan's own annotation |
| B | *Mentorship belongs before the turn, not after the commit: a rule an agent reads up front costs nothing, but a nit it receives afterward becomes another commit and another review round.* | 184 | `memory` | Best short form, at exactly median length. It drops the paper tie and never says what a mentor is, so it reads as a principle rather than a "Mentors" record |
| C | *Mentors are SASE's trigger-matched reviewer agents: a profile matches a Patch's diff by file glob, regex, or first commit, waits for hooks to pass, then leaves structured comments that I accept one by one before a single agent applies them.* | 240 | `project` | Accurate feature description, but it isn't arguable. It would also present an unused, unconfigured feature as a working capability, and it requires a Patch concept that no record in the album introduces |
| D | *Mentors are my most polished unused feature: thousands of lines of reviewer agents, a review modal, and a scheduler job that, by SASE's own usage census, nobody (including me) has touched since I started measuring.* | 214 | `not_ready` | A strong confession, and good evidence for *AI Slop*'s "unused features" category. It overlaps *SASE is Too Complex*, *Delete Stuff*, and *Fighting Slop*, and says nothing about why mentors failed. Better as a Note on those records |

Wording choices in A, and how to soften them:

- **"named after"** is inferred from the 2025-12-19 "MentorScript agents" idea note
  that immediately preceded `sase_mentors`. If Bryan remembers it differently, use
  *"echo"* or *"were my take on"*.
- **"built them backwards"** is the arguable hinge. *"built them inside out"* or
  *"got the direction wrong"* are gentler options.
- **"each commit"** is blog-level precision. In practice it means each new regular
  commit on a Ready or Mailed Patch whose diff matches a profile. With `**/*.py` globs,
  that was nearly every commit.
- **"sit idle"** is literal: no configured profiles and zero recorded uses. If Bryan
  deletes the feature before the post ships (his *Delete Stuff* record), change it to
  *"and I deleted my mentors"*. That makes the record stronger, not weaker.

## Why `memory` is the right section

- **The idea belongs to memory.** The paper treats mentorship-as-code as a memory
  problem (MentorScript ≈ CLAUDE.md/AGENTS.md). The record's conclusion is "the rules
  worth keeping now live in memory". In 🧠 Memory, the record says why SASE memory
  exists. In any other section it would only be describing a feature.
- **It completes the section's arc.** *AGENTS.md Files are Not Enough* (Bryan: "every
  wrong way possible"), then **Mentors** (a wrong way: rules applied as review), then
  *Glossary and Decisions Memory Webs* and *Skills should be Procedural Memories* (the
  current right-ish ways). With the album's title ordering, the walk puts *Mentors*
  between *Glossary and Decisions Memory Webs* and *Skills should be Procedural
  Memories*. Its neighbor *Skills…* is also a confessional "decision (mistake?)"
  record, so the tone matches.
- **It ties the post back to the paper.** The Intro's *Inspired by the SASE Paper*
  promises that SASE pursues the paper's vision. This record is where Bryan shows what
  happened when he took one pillar (ATME) literally. That makes the inspiration claim
  credible rather than decorative.
- **Other sections are weaker fits:**
  - `project` (💾 VCS): mentors are Patch-bound, and Bryan's legacy outlines filed them
    under ChangeSpecs. But no record introduces Patches, the VCS section is about
    commits and workspaces, and readers would get a feature with no use behind it.
  - `not_ready` and `future`: candidate D belongs there, not A.
  - `automation` (⚙️ Services) is about to merge with Plugins into a new
    "Configuration" section (`^merge-service-plugins`), and `mentor_checks` is the least
    interesting thing about mentors.
  - `gate`: the review modal is a human checkpoint, but it doesn't change agent control
    flow, which is what that section covers.

## Suggested `## Notes` seeds (dated, Bryan to rewrite)

- Origin: 2025-12-19 *"parallel MentorScript agents that run after ANY change based on
  triggers"*, then `sase_mentors` (2025-12-21). Cite paper §5.3 (ATME,
  "mentorship-as-code") and §8.1 (meta-prompt files load knowledge *before every agent
  task*).
- Quote my 2026-10-23 annotation on the Anthropic code-review post: "This feels like the
  problem I was having with mentors." Link the post.
- Evidence: 139 mentor commits in March 2026. `mentor_profiles` deleted 2026-08-09.
  Footprint shows 0 uses for every mentor surface. Check footprint again on publish
  day.
- Show-don't-tell: the deleted `gotchas` profile next to the *Code Conventions and
  Gotchas* core memory that still holds its keymap rule.
- Bridge: link to *AGENTS.md Files are Not Enough*, *Inspired by the SASE Paper*, *AI
  Slop* (unused features), and *Delete Stuff*.

## Caveats

- Usage evidence comes from athena only. Mentors may have run on Google-era machines
  (via the `sase-google` plugin) or on apollo, which I didn't inspect. The claim's "sit
  idle" describes today, not the feature's whole history.
- Footprint only began cataloging mentor surfaces on 2026-10-28. Earlier non-use is
  inferred from the Patch-file and config evidence.
- "Every nit becomes another commit and another review round" is the Anthropic post's
  observation, which Bryan endorsed for mentors. SASE's accept-comments modal was a
  partial mitigation, since nothing applied without his `Space`.

## Recommendation

- **Title:** `Mentors` (stem `mentors`)
- **Section:** `memory` (🧠 Memory)
- **Claim:**

```text
My mentors are named after the SASE paper's mentorship-as-code, but I built them backwards: the paper's rules shape agents before they work, while my mentors are reviewer agents that critique each commit after the fact. When the author is an agent, every nit becomes another commit and another review round, so the rules worth keeping now live in memory and my mentors sit idle.
```

If Bryan wants a one-liner instead, use **B** in the same section: *"Mentorship belongs
before the turn, not after the commit: a rule an agent reads up front costs nothing, but
a nit it receives afterward becomes another commit and another review round."*
