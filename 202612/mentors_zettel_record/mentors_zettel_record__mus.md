# Mentors record for `sase_blog_zettel` — research (`__mus`)

**Question:** What claim (1–4 sentences) and `section:` should the new
`~/bob/sase_blog_zettel/` record for **Mentors** carry, to satisfy
`~/bob/sase_blog.md#^record-mentors` ("Add a record for Mentors to
`[[sase_blog_zettel]]`")?

**Inputs used:** `~/bob/sase_blog.md` (tasks, Later Posts, notes);
`~/bob/sase_blog_zettel.md` (album schema: 16 `section:` values, one-claim-per-record
rule); `~/bob/sase_blog_contents.md` (§1.7 VCS spine);
`ls ~/bob/sase_blog_zettel/` + all `section:`/`claim:` frontmatter;
bob-cli `glossary:record-note` (via `sase memory read` from the bob-cli checkout);
SASE `docs/reference/automation/mentors.md`,
`docs/blog/posts/changespecs-in-practice.md`,
`docs/reference/work-units/patches.md`,
`src/sase/workflows/mentor.py`, `src/sase/macros/mentor.yml`,
`src/sase/ace/scheduler/mentor_checks.py`;
`~/bob/ref/blogs/solving_code_review_at_anthropic.md` (Bryan's 2026-10-23 annotation);
prior unrelated album research (`202611/sase_blog_zettel_album_additions`,
`202612/sase_blog_zettel_album_round2` finals — not the current swarm).

## 1. What a record note is

bob-cli `glossary:record-note`: a durable item in an album folder with frontmatter
`type: "[[record]]"` and `parent` linking to its album. Schema-defined fields hold facts
about the item (`title`, `status`, `claim`, `section`, `created`); optional `## Notes`
hold dated observations when the album enables dated notes. The existing Mentors-less
album confirms the shape — e.g. `bead_lifecycle.md`:

```yaml
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "Bead Lifecycle"
status: seed
claim: "Bead triage/lifecycle needs to be thoroughly designed in v2."
section: plan
```

And `sase_blog_zettel.md` fixes the vocabulary: `claim` is required, `section` is
required with 16 closed values (`intro`, `what`, `macros`, `the_agent_cli`, `memory`,
`turn`, `gate`, `plan`, `project`, `tools`, `automation`, `plugins`, `how_i_use_sase`,
`not_ready`, `future`, `close`), `status` is `seed`/`draft`/`ready`/`placed`/`later`/`cut`.
`project` renders as "💾 VCS". `walk_by: section` means the record's section decides
where it is read.

So the deliverable is small: one `claim`, one `section` (plus the implied
`status: seed` for a new capture, and stem/title `mentors` / "Mentors").

## 2. What Mentors are in SASE (the facts the claim must not contradict)

- **Definition.** `docs/reference/automation/mentors.md`: "Mentors are automated AI
  code review agents for Patches." A Patch is SASE's local record for one proposed code
  change; mentors watch its commits, decide whether configured review profiles match,
  then run focused review agents in the background.
- **Configuration.** `mentor_profiles` in `sase.yml` (user + project-local merged).
  Each profile has ≥1 matching criterion (`file_globs`, `diff_regexes`,
  `amend_note_regexes`, `first_commit`, OR-combined) plus ≥1 mentor
  (`mentor_name`, `role` e.g. "Python expert", `focus_areas` with `focus_name` +
  `description`). `sase config mentor-match <patch>` traces matching.
  Project-local profiles are auto-scoped to their project.
- **Execution.** Scheduler drives `mentor_checks`: register matches in the latest
  regular stitch's `MENTORS` entry (`[0/N]`), wait for all non-skipped hooks on that
  commit to become ready, then spawn one background mentor agent per mentor
  (`STARTING → RUNNING → PASSED | COMMENTED | FAILED | KILLED | DEAD`). Newer commit
  auto-kills mentors on older commits. Proposals (`(2a)`) are ignored for matching.
- **Prompt.** `src/sase/workflows/mentor.py` + `src/sase/macros/mentor.yml` (tag
  `mentor`): renders `#mentor` with `role` + rendered focus areas + `#diff` workspace
  context + `#json` schema. The LLM must output structured JSON only (no file changes),
  validated with `sase comments <file>`; saved under `~/.sase/mentors/`. Each comment:
  `focus_name`, `file_path`, `line_number`, `description`, severity
  `error | warning | suggestion`.
- **Review UX.** TUI `,C` on the Patches sub-tab: navigate mentors/comments,
  `Space` accept/reject, `a` apply-accepted-and-propose (amend), `A`
  apply-accepted-and-commit (via `make_mentor_changes`), `r` re-run profile,
  `K` kill. Agents visible under tribe `@review`.
- **Where it lives in the docs.** Patch reference (`docs/reference/work-units/patches.md`,
  `MENTORS:` section), mentors reference, and the `[06] Patches in Practice`
  (`changespecs-in-practice.md`) post: "A **mentor** is a background AI code-review
  agent." `fix_hook` and `crs` live next to mentors under the same `@review` umbrella.

In short: mentors = **role + focus-areas + profile-matching + background JSON review
agents attached to Patch stitches, accepted/rejected in the TUI**.

## 3. Bryan's personal angle (the voice the claim should carry)

The strongest in-vault evidence is Bryan's own finished annotation on
`ref/blogs/solving_code_review_at_anthropic` (Addy Osmani, "How the Claude Code team
does code review"), pages 10–11:

> "Noise costs more when the author is an agent. A person can wave off a nit in
> seconds. An agent fixes it, which means another commit and another round of review."
>
> Comment (Bryan, 2026-10-23): **"This feels like the problem I was having with
> mentors."**

Anthropic's mitigations, from the same highlights, are the natural companion:
verifiers vote before a finding posts; style/diagnostics/cleanup findings are dropped
(A/B-tested); findings tagged Important/Nit/Pre-existing; round cap (after three
rounds, step back and reconsider the approach); diff-only re-review; flag the bug
class so the author fixes every instance. Plus `REVIEW.md` ("cap the nits, list paths
to skip, file+line as evidence"), match effort to risk (Quick/Standard/Deep), and
"an agent's approval never counts as a person's."

Prior unrelated album research independently converged on this lesson as the Mentors
record (not a schema dump):

- `202611 ...__cld.md` Tier 2: **"My Reviewers Were Too Noisy"** (`mentors_too_noisy`,
  💾 VCS) — "Automated reviewers (mentors) hurt more than they helped, because an
  agent fixes every nit, and each fix means another commit and another review."
  Evidence cited: exactly the annotation above. Fit: "an honest lesson that fits the
  💾 VCS section."
- `202612 ...__gem.md` #14: **"Noise Costs More When the Author Is an Agent"**
  (`noise_costs_more_for_agent_authors`, `project`, `seed` or `later`) — "Automated
  code-review mentors failed me for a reason Anthropic later named: a human waves off
  a nit in seconds, whereas an agent dutifully fixes it and triggers another commit
  and another review cycle." Explicitly sharper than "a dry schema explainer" for the
  Patch/Stitch/Mentor layer (Patch is noun #5 of `docs/concepts/index.md`;
  `redesigning_source_control` annotation: "Changesets are what 'patches' should be!").
  Parks to `later` only if Patches/Mentors stay wholly in the follow-up ChangeSpec
  post (`sase_blog.md` line 172: Later Posts → ChangeSpec → Hooks, Mentors, Reviewer
  Comments).

I independently agree with that convergence, for a reason specific to this task:
`^record-mentors` sits alongside three sibling capture tasks (`^wait-record`,
`^record-alternations`, `^agent-hijack-record`) that are all feeding the **intro**
post, while the full ChangeSpec schema already has a reserved Later Post. The intro
record should therefore carry the **practitioner lesson**, not the `MENTORS:` field
grammar — the grammar belongs to the later post. A two-sentence claim can do both
(definition + lesson) without becoming reference bloat.

## 4. Section analysis

Album `section:` is closed; only one fits without stretching:

- **`project` (💾 VCS) — recommended.** All four current VCS records
  (`commit_tags`, `host_owned_completion`, `monorepo_tools_are_trending`,
  `one_workspace_per_agent`) are Patch/commit/workspace records under contents §1.7
  VCS. Mentors attach to Patch stitches, review diffs, and land via amend/commit —
  they are review state for a VCS work-unit, exactly what `changespecs-in-practice.md`
  describes. Both prior proposals put the mentors lesson here. It also gives VCS its
  first review-layer record (Patch is currently unmentioned in all 61 zettels).
- `automation` (⚙️ Services) — rejected. True that the scheduler/`hooks` routine
  drives `mentor_checks`, but the record would then compete with
  `jobs_are_deterministic` and read as "background plumbing," losing the code-review
  meaning. The TUI review modal and Patch `MENTORS:` field are Patch-centric, not
  scheduler-centric.
- `plan` (🎨 Artifacts) — rejected. Patches are work-units with artifact-like
  durability, but the album already uses `plan` for beads/plans/repos-links (6
  records); adding review-lesson there scatters the VCS story.
- `not_ready` — rejected as primary. The "too noisy" lesson is honest about failure,
  and `sase_is_too_complex`/`fighting_slop` show confessional records work there —
  but Bryan's annotation is a *design lesson with an external corroboration and known
  mitigations* (round caps, verifiers, severity tags), not a pure limitation. VCS
  keeps it next to the mechanism it critiques.
- `future` / `later` — fallback only. Justified if Bryan decides the whole
  Patch/Stitch/Mentor layer stays in the ChangeSpec follow-up (the gem report's park
  condition). But `^record-mentors` explicitly orders a zettel now, the default new
  status is `seed`, and the lesson strengthens the intro post's credibility (one
  honest, modest, externally-corroborated failure). Prefer `seed` in `project`;
  use `later` only as a deliberate bloat-control decision, not by default.

## 5. Claim options considered

1. **Definition only** — "Mentors are background AI code-review agents that attach
   structured error/warning/suggestion comments to a Patch's regular stitches for
   accept/reject in the TUI." Accurate, but dry; wastes the Anthropic corroboration
   and Bryan's own annotation. This is the reference-manual trap both prior reports
   warn against.
2. **Lesson only** — "Noise costs more when the author is an agent: a human waves off
   a nit in seconds, but an agent fixes it, which means another commit and another
   round of review." Strong voice, directly quote-verified — but a reader meeting
   Mentors for the first time gets no definition of what a mentor *is*.
3. **Definition + lesson (recommended)** — one sentence to place the mechanism, one
   to state the lesson. Keeps the one-claim rule, serves both first-time readers and
   the intro post's honesty, and leaves the full schema (`MENTORS:` grammar, profile
   YAML, modal keys) to the ChangeSpec later post.

## Recommended claim and section

- **Section:** `project` (💾 VCS)
- **Status:** `seed` (fall back to `later` only if the ChangeSpec follow-up reserves
  the whole Patch/Mentor layer)
- **Suggested title/stem:** "Mentors" / `mentors.md`
- **Recommended claim (2 sentences):**

> Mentors are background AI reviewers that attach structured error, warning, and suggestion comments to a Patch's regular stitches for accept-or-reject in the TUI. I learned the hard way what Anthropic later named: noise costs more when the author is an agent, because every nit becomes another commit and another round of review.

**Why this claim:** sentence 1 is the minimal true mechanism (background agents,
structured severities, Patch stitches, TUI accept/reject — all per
`docs/reference/automation/mentors.md` and `mentor.py`); sentence 2 is Bryan's own
annotated lesson in his voice, quote-verified against
`ref/blogs/solving_code_review_at_anthropic` ("This feels like the problem I was
having with mentors"). It fits VCS alongside `commit_tags`/`host_owned_completion`,
avoids duplicating the ChangeSpec later post, and gives the intro post its honest
review-layer record.
