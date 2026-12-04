# Claim and section for the Mentors zettel

**Date:** 2026-12-04
**Researcher:** grk
**Question:** What `claim` and `section` should the new `~/bob/sase_blog_zettel/` record for Mentors carry?
**Task:** `^record-mentors` in `~/bob/sase_blog.md` — *Add a record for "Mentors" to [[sase_blog_zettel]]!*

---

## Bottom line

The Mentors zettel is a product-mechanism record with a learned constraint, not a Patch-schema tour and not a confession that the feature failed.

Put it in **`automation`** (⚙️ Services), next to `jobs_are_deterministic`. The scheduler's `mentor_checks` job is the home: match profiles, wait for hooks, spawn focused review agents, kill them when a newer commit lands. The human loop is accept-or-reject in the TUI; applying comments launches a new agent. That is not a gate (`decisions:gates-never-block`).

The claim has to stand after the title *Mentors* in the album index. One sentence for the mechanism, one for the constraint Bryan already named in his own reading notes.

**Recommended `section`:** `automation`

**Recommended `claim`:**

```
After a Patch's hooks pass, matching profiles spawn focused review agents that write structured comments I accept or reject, then die when I commit again. A nit I'd wave off in seconds becomes another commit and another review when the author is an agent.
```

44 words, two sentences. Album median is 28; the working December claims sit in the 26–41 band, and the glossary zettel Bryan kept is 71. This is inside that range.

---

## What the `claim` and `section` fields are for

bob-cli's glossary strand `glossary:record-note` (read 2026-12-04 with `sase memory read -p bob-cli`) defines a record note as a durable item in an album folder: `type: "[[record]]"`, `parent` linking to the album, schema-defined fields holding facts, optional dated `## Notes` for observations. The album index catalogs those facts. Capture and `bob records new|update` write the same format.

The parent album `~/bob/sase_blog_zettel.md` states the contract in its summary: *Topic-sized pieces of my SASE posts, one claim per record, in my own voice.* `claim` is required free text and an index facet. `section` is required choices. `walk_by` and `index_group_by` are both `section`, so the key decides where the card walks and where it hangs in the generated `[!records]` callout. The index line is `Title — status · claim`. The sentence is the blurb, not a hidden YAML note.

The drafting research (`lib/chat/sase_blog_drafting_in_records.md`, captured 2026-11-12) is stricter still: *one record per topic/claim, never one per outline section. The outline is explicitly unstable; claims are not. A section can draw on several records, and a record can feed one paragraph or nothing.* `sase_blog_contents.md` stays the manuscript. The album is a workbench.

Implications:

- The claim has to survive a rename of the Services heading. `^merge-service-plugins` (same day as `^record-mentors`) plans to merge Services and Plugins into a Configuration section. Keep this record with `jobs_are_deterministic` through that merge; do not mint a new album key named `mentors`.
- The claim must not repeat the title *Mentors*.
- File paths, YAML keys, TUI chords, and runner-budget numbers belong in `## Notes` or in the later ChangeSpec post, not in the blurb.
- `sase_blog.md` already reserves a later post for ChangeSpec → Hooks / Mentors / Reviewer Comments. This zettel is one paragraph (or nothing) in the launch post. The later post still owns the Patch field tour.

---

## What mentors actually are

Mentors are automated review agents for Patches. A Patch is SASE's local unit of change (`glossary:patch`): every PR SASE manages has exactly one, and a Patch may exist with no PR. The `MENTORS` drawer sits on the Patch beside `STITCHES`, `HOOKS`, and `COMMENTS`. Docs still keep the filename `change_spec.md` so old links resolve — the later-post name is the old noun.

The live mechanism, from `docs/reference/automation/mentors.md`, `docs/guides/get-automated-code-review.md`, and the default `mentor_checks` routine in `src/sase/default_config.yml`:

1. Profiles in `mentor_profiles` match a Patch by `file_globs`, `diff_regexes`, `amend_note_regexes`, or `first_commit` (OR if several are set).
2. The Patch must be Ready or Mailed, with at least one regular stitch.
3. All non-skipped hooks on the latest regular stitch must be ready.
4. Matching profiles register on that stitch's `MENTORS` entry, then each mentor runs as a background agent under tribe `@review`.
5. Output is structured JSON (`error` / `warning` / `suggestion`) under `~/.sase/mentors/`.
6. The TUI modal (`,C`) lets Bryan accept or reject each comment; `a` proposes an amend, `A` commits. Either launch is a new agent (`make_mentor_changes`).
7. A newer commit kills mentors still running against the old one.

`docs/concepts/automation.md` places mentors on the same page as the scheduler and gates: recurring work in the background, a person in the loop when a finding needs a decision. That grouping is why earlier album research once said "mentors are gates on review." They are not. `decisions:gates-never-block` says creating a gate ends the agent's turn and the host owns the wait. Mentor comments sit on the Patch. The coding agent is already gone. Accepting a comment starts a different agent. Putting Mentors in `gate` would blur the primitive two existing zettels already nail (`a_gate_never_blocks_an_agent`, `plan_mode_is_a_gate`).

`docs/concepts/index.md` lists Patch as noun five of seven. The album currently has no Patch zettel. Mentors are the first launch-post card that names the review record without touring its schema.

Home config (`~/.config/sase/sase.yml` and `sase_athena.yml`, read 2026-12-04) has no `mentor_profiles` key. This is not a "how I use SASE" daily-driver showcase. It is a designed mechanism whose constraint Bryan already wrote down.

---

## The voice already in the vault

On 2026-10-23 Bryan finished *How the Claude Code team does code review* (`ref/blogs/solving_code_review_at_anthropic`). He highlighted:

> Noise costs more when the author is an agent. A person can wave off a nit in seconds. An agent fixes it, which means another commit and another round of review.

His comment: *This feels like the problem I was having with mentors.*

That sentence is the so-what. The product already encodes it: accept-or-reject so nits do not auto-apply; kill-on-new-commit so a stale pass cannot pile up; wait-for-hooks so review is not fighting tests; focus areas so it is not a generic "review this PR." The claim should say the mechanism and the constraint together. A claim that only restates the docs (*Mentors are automated AI code review agents for Patches*) is a reference card, and the album is not a second manual.

November's album-additions swarm recommended a different record, `mentors_too_noisy`, in `project`, with the claim *Automated reviewers (mentors) hurt more than they helped…*. That is a limitation card. `^record-mentors` asks for a record named Mentors, in the launch album, now. A pure autopsy would steal the later ChangeSpec post's honesty and leave Services with only `jobs_are_deterministic`. The noise lesson is the second sentence, not the title.

---

## Section routing

**Reader question:** Which album section should the Mentors zettel live in?

**Caption:** Mentors belong in Services with the scheduler jobs that launch them after hooks pass. They are not a gate, not a VCS schema tour, and not the later ChangeSpec post.

Rendered size: 784.1 × 736 px; fit scale 83.3%. Mermaid CLI 12.0.0, PDF-mirroring config.

![Which album section should Mentors live in?](mentors_zettel_claim_section__grk.png)

```mermaid
---
title: "Which album section should Mentors live in?"
accTitle: "Mentors zettel section routing"
accDescr: "Mentors belong in Services with the scheduler jobs that launch them after hooks pass. They are not gates, not a VCS schema tour, and not the later ChangeSpec post."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Patch schema tour?**`"}}
  Q2{{"`**Ends the agent turn?**`"}}
  Q3{{"`**Scheduler after hooks?**`"}}
  FUT["`**future**<br/>ChangeSpec later post`"]
  GATE["`**gate**<br/>Blocking checkpoint`"]
  AUTO["`**automation**<br/>Services, next to jobs`"]
  PROJ["`**project**<br/>Commit-loop runner-up`"]
  Q1 -->|Yes| FUT
  Q1 -->|No| Q2
  Q2 -->|Yes| GATE
  Q2 -->|No| Q3
  Q3 ==>|Yes| AUTO
  Q3 -->|"only the nit lesson"| PROJ
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class Q1,Q2,Q3 decision
  class AUTO outcome
  class FUT,GATE,PROJ muted
```

### Why `automation` (⚙️ Services)

The neighbor claim is already the right setup:

> Background automation shouldn’t be an always-on LLM burning tokens in a loop; cheap deterministic job scripts watch files, commits, and trackers and emit launch proposals that the scheduler guards, dedupes, and dispatches.

That is `jobs_are_deterministic`. Mentors are the LLM that job is allowed to launch: focused, hook-gated, killable, human-accepted. `mayor_vs_cockpit` said SASE *reserves models for judgment and creation*; a mentor pass is that reserved judgment for a Patch. Services currently has one record. Contents §1.9 has one arrow. A second Services card is a fill, not a bloat.

Default scheduler copy is the source sentence: *Start mentor workflows once all hook prerequisites are met. Reconciles running mentors, stops mentors left behind by older commits, adds matching mentor profiles, and launches ready profiles after their hooks finish.*

### Why not the other keys

| Key | Why it loses |
| --- | --- |
| `project` (💾 VCS) | Strong runner-up. The nit-becomes-another-commit loop is a VCS story, and November's swarm put `mentors_too_noisy` here. Current VCS cards are isolation, commit tags, host-owned completion, monorepos. A Mentors card there without a Patches card reads as a schema dump. Keep the commit loop as sentence two, not as the home. |
| `gate` (🚦 Gates) | Mentor review is a human checkpoint that does **not** end a turn. `decisions:gates-never-block` already has two zettels. A third "this is also a gate" card would be the mistake November's grk report named and then mislabeled. |
| `future` (🔮 Future Work) | Later Posts already owns ChangeSpec / Hooks / Mentors / Reviewer Comments. `^record-mentors` is Next & In Progress, same cluster as Wait, Alternations, and Agent Hijack — records for this post, now. Status should be `seed`, like the other 61. |
| `how_i_use_sase` | That section is workflow (research swarms, types of tokens). Live home config has no `mentor_profiles`. This is not a day-in-the-life beat. |
| `not_ready` | Fighting slop already holds the mechanical quality tools. Mentors still ship, with a documented accept-or-reject loop designed around the noise problem. A "mentors failed" card would be the wrong title. |
| `tools` | Mentors share `max_agent_runners` with other agent workflows. `the_machine_is_the_bottleneck` already owns scheduling. A note can mention runner budget. |
| `plugins` | Mentors are `mentor_profiles` in merged config, not a pluggy package. `everything_is_a_plugin` is the GitHub / Telegram / research-swarm story. |
| `plan` (🎨 Artifacts) | Beads, plans, repos. Patches are review records, not artifact-sidecar types. |
| `turn` | Mentor agents appear under `@review`. The distinctive fact is the Patch/job loop, not the tribe label. Agent Hijack is the turns-section sibling in this wave. |
| `macros` | Mentors render through the `#mentor` macro. Wait and Alternations already own Prompt language in this wave. |

If `^merge-service-plugins` lands a Configuration section, ride there with `jobs_are_deterministic` and `everything_is_a_plugin`. Do not wait for that merge to mint the seed.

---

## Claim craft

Live album, 2026-12-04: 61 records, all `seed`. Claim length: median 28 words, mean 30, min 8 (`recursive_sase_improvement`), max 109 (`bob_task_events`). The December claims that already work as index blurbs are present-tense product sentences with a semicolon or em-dash, a mechanism, and a consequence:

- Gate (26): *Creating a gate ends the agent’s turn; the host owns the wait, so a human checkpoint never holds a live model or a runner slot hostage.*
- Jobs (32): *Background automation shouldn’t be an always-on LLM…*
- Mayor (34): *Gas Town puts an LLM Mayor in charge of dispatch; SASE pushes everything that can be deterministic… into boring code and reserves models for judgment and creation.*
- Glossary (71): three sentences Bryan kept. First person appears when the point is a mistake or a possession (*my project's words*). Skills is memoir on purpose.

Mentors need both registers: a working mechanism (jobs/gate voice) and a constraint Bryan already claimed in a highlight comment (skills/glossary voice). Two sentences, 44 words, does that. One stuffed 47-word sentence does not.

The claim must not steal:

- `jobs_are_deterministic` — jobs stay cheap and deterministic; mentors are the model a job may start.
- `a_gate_never_blocks_an_agent` — the host still owns waits; mentor apply is a new agent.
- `fighting_slop` — flags, linters, routines, footprint. Mentors are review, not slop-fighting.
- `evals` / future ChangeSpec — no Patch-field table, no `,C` keymap, no JSON schema.

### Alternatives considered

**A. Mechanism only (26 words), noise in `## Notes`.**

```
Matching profiles spawn focused review agents after a Patch's hooks pass; they write structured comments I accept or reject, and they die when I commit again.
```

Clean jobs-length blurb. Drops the only sentence that is already in Bryan's voice in the vault. Worse as an index card.

**B. November's autopsy, retitled Mentors, section `project`.**

```
Automated reviewers hurt more than they helped, because an agent fixes every nit, and each fix means another commit and another review.
```

Honest, and it matches the highlight comment. It makes the launch-post card a limitation, leaves Services thin, and duplicates the later ChangeSpec post's likely opening. Rejected for a record whose title is the feature name.

**C. "Mentors are gates on review," section `automation` or `later`.**

November grk suggested this and then warned *easy to over-tour*. The premise is false under `decisions:gates-never-block`. Rejected.

**D. Quote Anthropic in the claim, with attribution.**

Dates the post to a 2026-10 blog and spends blurb words on a citation. Put the URL and the highlight comment in `## Notes`. Paraphrase in sentence two.

---

## Paste-ready seed

Title *Mentors*, status `seed`, section `automation`. After capture, add `→ [[sase_blog_zettel/mentors|Mentors]]` under contents §1.9 Services, after `jobs_are_deterministic`.

```yaml
title: "Mentors"
status: seed
section: automation
claim: "After a Patch's hooks pass, matching profiles spawn focused review agents that write structured comments I accept or reject, then die when I commit again. A nit I'd wave off in seconds becomes another commit and another review when the author is an agent."
```

Suggested first `## Notes` bullets (not the claim):

- 2026-10-23 highlight on `ref/blogs/solving_code_review_at_anthropic`: "This feels like the problem I was having with mentors."
- Accept/reject is the point; auto-applying nits is how the loop explodes.
- `,C` review modal; `@review` tribe; kill on newer stitch.
- Home `sase.yml` had no `mentor_profiles` on 2026-12-04 — do not write this as a daily-driver story.
- Depth of Patch drawers, hooks, and GitHub review comments stays in the ChangeSpec later post.

---

## Governing decisions and sources

**Decisions.** `decisions:gates-never-block` — a gate ends the turn; mentors do not, so they do not live in `gate`. `decisions:memory-webs` / `decisions:memory-links-are-authored` / `decisions:rosters-load-on-demand` — bob-cli `glossary:record-note` is the lens for what a claim *is*. `decisions:corpus-before-mechanism` — do not turn this zettel into a retrieval-or-schema explainer.

**Vault.** `sase_blog.md` (`^record-mentors`, Later Posts / ChangeSpec, `^merge-service-plugins`) · `sase_blog_zettel.md` (album schema, 61 seeds) · `sase_blog_contents.md` §1.9 · `sase_blog_zettel/jobs_are_deterministic.md` · `sase_blog_zettel/a_gate_never_blocks_an_agent.md` · `sase_blog_zettel/plan_mode_is_a_gate.md` · `sase_blog_zettel/mayor_vs_cockpit.md` · `sase_blog_zettel/glossary_and_decisions_memory_webs.md` · `ref/blogs/solving_code_review_at_anthropic` (finished 2026-10-23, six highlights) · `lib/chat/sase_blog_drafting_in_records.md`.

**bob-cli memory.** `glossary:record-note` · `glossary:album-note` · `glossary:album-card` · `glossary:album-track` · `docs/records.md`.

**Product.** `docs/reference/automation/mentors.md` · `docs/guides/get-automated-code-review.md` · `docs/concepts/automation.md` · `docs/concepts/index.md` · `docs/reference/work-units/patches.md` · `docs/reference/config/prompts-and-tools.md` · `src/sase/default_config.yml` (`mentor_checks`) · `glossary:patch`.

**Prior research (independent of this swarm).** `research:202611/sase_blog_zettel_album_additions/sase_blog_zettel_album_additions.md` (`mentors_too_noisy` in `project`) · `research:202611/sase_blog_zettel_album_additions/sase_blog_zettel_album_additions__grk.md` (over-tour warning; "mentors are gates" — corrected here) · `research:202612/sase_blog_zettel_album_round2/sase_blog_zettel_album_round2.md` (ChangeSpec rename ledger; did not rank a Mentors seed in the top 14).

This report did not read the other `research.67.*` swarm members' Mentors writeups.

---

## Recommendation

| Field | Value |
| --- | --- |
| **title** | Mentors |
| **status** | seed |
| **section** | `automation` (⚙️ Services) |
| **claim** | After a Patch's hooks pass, matching profiles spawn focused review agents that write structured comments I accept or reject, then die when I commit again. A nit I'd wave off in seconds becomes another commit and another review when the author is an agent. |

Runner-up section: `project`, only if the card is rewritten as the November autopsy and retitled. Do not do that for a record named Mentors in this post.
