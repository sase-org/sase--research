# Freezing a full album: the best approach for finishing the SASE blog post

> **Research query:** Decide the best approach for finishing the SASE blog post now
> that the `~/bob/sase_blog_zettel/` album is close to full and there is little left
> worth adding to it.
> **Method:** independent read of the vault state (`sase_blog.md`, `sase_blog_contents.md`,
> `sase_blog_drafts.md`, `sase_pre_blog.md`, the album note plus its
> `tracks/status/` and `tracks/section/` pages, and four Dec-4 zettel), the prior
> round-2 consolidated report (`202612/sase_blog_zettel_album_round2/` canonical `.md`
> only — no peer-report contents consulted), and the `decisions` roster.
> **Date:** 2026-12-04. All counts re-observed today.

## Bottom line

**Stop adding. The album is done; the post is not.** The bottleneck has not been
"missing zettel" for a week — it is 65 seeds with zero drafts.

Concretely, on 2026-12-04 at observation time:

- `~/bob/sase_blog_zettel/*.md` = **65 records, all `status: seed`** (`tracks/status/seed.md`
  lists 65; `draft.md`, `ready.md`, `placed.md`, `later.md`, `cut.md` all read
  "No zettels yet").
- `~/bob/sase_blog_contents.md` links **61** of them — the 4 newest (all captured
  2026-12-04: `agent_hijack`, `alternations`, `mentors`, `the_wait_directive`) are not
  yet placed in the outline.
- `~/bob/sase_blog_drafts.md` holds **35 blocked tasks**: ~28 "Draft or cut …" cards
  plus 7 wave reviews (Wave 1 → Wave 7). Wave 1 is blocked on 4 cards
  (`recursive_sase_improvement`, `why_a_tui`, `sase_is_many_abstractions`,
  `what_came_before`). `sase_blog#^v1-draft` ("Finish full v1 draft") is blocked on
  that drafts project.
- `~/bob/sase_pre_blog.md` holds **20 blocked tasks**, most of which are *not*
  launch-blocking (pi/hermes providers, docs-like-zen, ETAs, ADR site read).

So "running out of things to add" is the **finish signal**, not a problem to solve.
Recommendation: **(1)** declare a capture freeze, **(2)** reconcile the outline in one
sitting, **(3)** run the existing Wave 1–7 draft-or-cut pipeline without redesigning
it, **(4)** triage `sase_pre_blog` down to true launch blockers, **(5)** write the
intro last. Details and cut rules are in [Recommended finish plan](#recommended-finish-plan).
Nothing below requires adding a 66th zettel first.

## What "close to full" actually means (evidence)

### 1. Every section is populated, including the former gap

Per `tracks/section/*.md` (observed counts, all seed):

| Section | Count |
|---|---|
| 🪝 Intro | 3 |
| 🧱 What is SASE? | 6 |
| 📜 Prompt language (macros) | 6 |
| 🤖 Agent CLIs | 4 |
| 🧠 Memory | 3 |
| 🔁 Turn < Session < Clan < Tribe | 8 |
| 🚦 Gates | 2 |
| 🎨 Artifacts | 6 |
| 💾 VCS | 4 |
| 🛠️ Tools + Compute | 2 |
| ⚙️ Config + Services + Plugins | 3 |
| 🔍 How I use SASE | 2 |
| 🛑 Why SASE is still NOT ready? | 3 |
| 🔮 Future Work | 9 |
| 🏁 Conclusion | 4 |

Total: 65. The round-2 report's headline gap — "`tools` is the only empty section" —
is closed: `the_machine_is_the_bottleneck` and `every_command_is_a_record` (its ranked
records #1–#2) are now captured. The two "recovered approved captures" it named
(`turn_session_clan_tribe`, plus the prototype-gone-wild sentence now living in the
`[sase_blog_contents.md](~/bob/sase_blog_contents.md)` lede footnote `[b]`) also
landed. There is no empty shelf left to justify another capture swarm.

### 2. The 4 unplaced records are bookkeeping, not a gap

Diffing the album against the outline (`ls ~/bob/sase_blog_zettel/*.md` vs
`grep -o "sase_blog_zettel/[a-z_]*" ~/bob/sase_blog_contents.md`):

- `agent_hijack` (turn, seed, 2026-12-04)
- `alternations` (macros, seed, 2026-12-04)
- `mentors` (automation, seed, 2026-12-04)
- `the_wait_directive` (macros, seed, 2026-12-04)

These are the four `sase_blog.md` completions logged 2026-12-04
(`^record-alternations`, `^agent-hijack-record`, `^wait-record`, `^record-mentors`).
The open task `sase_blog#^reconcile-sase-blog-contents` ("Reconcile
`sase_blog_contents`!") owns exactly this drift. It is a 15-minute append job
(macros gains two, turn gains one, automation gains one), not evidence of an
incomplete album.

### 3. The drafting pipeline exists and is fully blocked behind Wave 1

`sase_blog_drafts#^prj` ("Cut or draft all records in the album") is a wave-gated
queue: Wave 1 (4 cards) → Wave 2 review → Wave 2 (4 cards) → … → Wave 7 review
("confirm no record is still a seed"). Every card is `status: blocked`; the chain head
is four Wave-1 cards with `^wave-1` depending on all four. Zero cards have moved to
`draft`/`ready`/`cut` — consistent with the tracks pages reading empty.

This is the correct shape (small batches, reread-together reviews, explicit permission
to add records to the *next* wave at each review). It does not need redesign; it needs
starting. The open task `sase_blog#^plan-sase-blog-drafts` ("Delete or re-wire
`sase_blog_drafts`!") should therefore be read skeptically: re-wiring an unstarted
queue before Wave 1 is motion. The only re-wire worth considering is *deletion of
stale wave membership* if the reconcile + section-merge below moves cards between
sections — and that is a 10-minute edit, not a plan.

### 4. The structural edits are already filed as tasks

Three open `sase_blog` tasks name the remaining outline work:

- `^merge-service-plugins` — merge "Service" and "Plugins" into "Configuration".
  (Today the album has `automation` = "⚙️ Config + Services + Plugins" with 3 zettel
  and `tools` = "🛠️ Tools + Compute" with 2; `sase_blog_contents.md` still shows
  separate `## 1.9 Services` and `## 1.10 Plugins` headings. Somebody must pick one
  taxonomy and apply it to both files.)
- `^reconcile-sase-blog-contents` — the 61→65 append plus the section-merge above.
- `^one-bob-e2e-feature` — "Select one bob-cli feature to showcase in 'How I Use
  SASE?'". That section has only 2 zettel (`research_swarms`, `types_of_tokens`) and
  is the thinnest "how it feels" part of the post. This is the *one* content hole
  that drafting may expose — and the fix is a showcased *example inside an existing
  record*, not a new record.

A fourth, `^ref-beyond-the-agent-harness` (the "Beyond the Agent Harness" paper, filed
2026-12-03), is the only open reading task that could still change framing. It belongs
in the intro/`what` wave as a citation check, not as a new section.

### 5. `sase_pre_blog` is a launch-blocker triage problem, not a todo list

The 20 blocked `sase_pre_blog` tasks fall into three buckets:

- **True launch blockers (keep):** security audit ("Do thorough security audit before
  releasing the blog post") — at minimum the honesty caveat the round-2 report
  already drafted for the prototype record (workspace-per-agent isolates trees, not
  security domains; no audit yet; Agents tab buggiest; POSIX only); `^verify-footprint`
  before the fighting-slop record brags; stats re-derivation on publish day (the
  contents footnote `[b]` is dated 2026-12-04: "17345 sase + 1798 sase-core commits;
  3438821 Python + 716778 Rust lines" — re-run, don't hand-edit).
- **Explicitly non-blocking (move to Later Posts / Future Work):** pi + hermes
  provider support and their design refs, `docs-like-zen`, agent ETAs, ADR-site read,
  eval-framework creation, `branch_or_workspace_name` removal, feature-flag
  hardening. Each is fine work; none is owed to a reader of post #1.
- **Needs a decision, not effort:** `^jobs-create-beads` (routines never launch
  agents?), `^q-research-guides` (questions must include research guides?). Park both
  as poll questions for the conclusion's `type:poll` issues (already planned in the
  `sase_blog.md` notes: "Create a set of GitHub issues with `type:poll`") rather than
  resolving them pre-publish.

### 6. Governing constraints already agree with "stop capturing"

- `decisions:corpus-before-mechanism` ("no retrieval machinery before a corpus that
  needs it") is the standing license to *not* chase completeness: the album is the
  corpus, and it is sufficient.
- `sase_blog#^intro-v1` is explicit: "Intro v1 (**write last**)". The pride paragraph,
  stats caveat, promise sentence, and Getting Started link already have an owned home —
  round 2 correctly rejected standalone zettel for them. Any new "framing" idea
  belongs as a bullet under `^intro-v1`, not as a seed.
- `decisions:triage-annotates-does-not-change-exit-codes` and
  `decisions:receipts-prove-before-they-skip` bound what the Tools records may claim
  (triage never changes exit codes; KNOWN needs an independent witness). Drafters
  should quote those constraints rather than re-arguing them.

## Options considered (and why only one fits)

| Option | Verdict | Why |
|---|---|---|
| **A. Keep capturing until inspiration stops** | Reject | Converts a drafting bottleneck into bloat. Every new seed adds a draft-or-cut card behind an already-blocked Wave 1; round 2 already called this flip. |
| **B. Big-bang draft: write all 65 at once** | Reject | No batching, no reread reviews, no cut pressure. The wave structure exists precisely because this fails. |
| **C. Freeze capture; run Waves 1–7 draft-or-cut** | **Recommend** | Uses the filed pipeline; each wave ends with an explicit "add any new records to next wave" gate, so genuine gaps found *while drafting* still have a door. |
| **D. Split into a series before drafting** | Defer | Series-mapping is a Wave-review decision (the cancelled `^w1-review` task already framed it: "full section / series-map paragraph / cut"). Deciding it now, seed-blind, repeats the S0-spike mistake (cancelled 2026-11-20 as "made obsolete by the album"). |
| **E. Clear `sase_pre_blog` first, then draft** | Reject | Inverts the dependency: `sase_pre_blog#^prj` *depends on* `^v1-draft`, not the reverse. Only the audit-caveat + stats + links ride along; the rest is post-launch work wearing a pre-launch label. |
| **F. One more capture swarm for the "last gaps"** | Reject | The last swarm's ranked 1–8 already landed; 9–12 were "decide at capture" and 13–15 "default to later" by design. Re-running it now would re-litigate parked items (`naming_things`, `big_phases_lie`, `fighting_slop_mechanically`) that the album deliberately parked. |

## Recommended finish plan

Ordered, smallest-first. Each step names its owner task where one exists.

1. **Declare the freeze (today, 5 minutes).** Add a note to `sase_blog#^prj`: no new
   `sase_blog_zettel` seeds until Wave 7 clears, except recoveries of already-approved
   captures. Route every new idea to either a dated `## Notes` bullet on the nearest
   existing zettel or the `sase_blog.md` "Later Posts" list (Beads/SDD, Memory,
   Mobile, Evals, ChangeSpec, Architecture already live there). This makes "running
   out of things" a policy instead of a worry.
2. **Reconcile the outline in one sitting (`^reconcile-sase-blog-contents`).**
   Append the 4 missing links to `sase_blog_contents.md`, apply the
   `^merge-service-plugins` taxonomy to *both* the contents headings and the album's
   `section:` values (pick "Configuration" or keep "Config + Services + Plugins" —
   either is fine, but one), and confirm the section list matches the album's 15–16
   `track/section` pages. Exit: `contents links == album records`, zero drift.
3. **Do the 10-minute drafts-project triage (`^plan-sase-blog-drafts`), then stop
   planning.** Keep the 7-wave chain as-is unless step 2 moved cards across sections;
   if it did, just re-point those cards' wave membership. Do not redesign the queue.
4. **Run the waves as draft-or-cut, seed → draft → ready/placed or cut/later.**
   Rules per card: one claim sentence expanded to 150–300 words of Bryan-voice prose
   plus one proof (screenshot, stat, or file link already named in the zettel or the
   `sase_blog.md` notes); if the proof does not exist in 15 minutes, mark `later`
   instead of staging one (this is the round-2 `one_ordinary_task` rule). Cut
   aggressively: `cut` and `later` are first-class exits — the tracks exist and are
   empty, so use them. Each wave review re-reads its batch together and may promote
   at most one genuine gap to the next wave (that is the *only* sanctioned capture
   door during the freeze).
5. **Fix "How I Use SASE" with one timed example (`^one-bob-e2e-feature`).** Pick a
   single real bob-cli task, time it end-to-end (human minutes + elapsed, warts
   included — never a staged demo), and hang it on `research_swarms` or
   `types_of_tokens` as the section's proof. This answers the "does it actually help"
   reader question without a new record, and it sidesteps speedup claims the METR
   studies (19% slowdown 2025; concurrent-timing unreliable 2026) make unwinnable.
6. **Triage `sase_pre_blog` to three launch riders.** Ship-blockers: the security
   caveat paragraph, the footprint verification behind `fighting_slop`, and link/stat
   freshness (re-derive footnote `[b]`, confirm the 99%-agent-landed figure and the
   provider list). Everything else moves to Future Work / Later Posts / `type:poll`
   issues. Unblock rule: no `sase_pre_blog` task blocks `^v1-draft` unless it changes
   a sentence a reader will rely on.
7. **Write the intro last (`^intro-v1`), then assemble v1.** Pride paragraph + stats
   caveat + promise sentence + Getting Started link, per the task. The conclusion's
   four records (`optimal_experience_not_optimal_performance`, `out_of_tokens`,
   `swes_only_build_factories_now`, `tree_shaker_not_a_jelly_maker`) already own the
   closing beats — including the "only job left is building the software factory"
   completion (`^swes-build-factories-now`, done 2026-12-03).
8. **Done condition (no judgment calls):** Wave 7 review confirms zero `status: seed`
   remain; every record is `ready`/`placed`/`cut`/`later`; contents links == placed
   records; `^v1-draft` unblocks. Publish-day checklist: re-run commit/line counts,
   re-run the every-commit-names-its-agent figure, regenerate any TUI screenshots.

## What to do with the ideas that will keep arriving

Because they will. The freeze needs a pressure valve or it breaks:

- **Small proofs and anecdotes** → dated bullets under the relevant zettel's
  `## Notes` (the record-note contract already provides for this).
- **Genuinely new claims found while drafting** → the next wave's review task, one
  per wave max, default `later`.
- **Big deferred themes** (Rust core, away-from-keyboard loops, hoods-not-chats,
  prompt history/stash, ChangeSpec/hooks/mentors depth, SASE-isn't-just-for-code) →
  the existing Later Posts list, which is already the backlog for posts 2–N.
- **Open design arguments** (jobs-create-beads, q-research-guides, big-phases-lie
  honesty lesson) → `type:poll` GitHub issues teased in the conclusion, exactly as
  the notes already plan. Reader votes become post-2 material.

## Risks and honest flags

- **65 seeds → 65 drafts is still a lot.** Expect 20–30% to land in `cut`/`later`
  (that is success, not failure — the album was built to be cut from). If Wave 1–2
  cut rates run under 10%, the cut bar is too high; if over 50%, the capture bar was
  too low and the freeze should extend to post-launch.
- **Four zettel were captured but never outlined**, and the outline still shows stale
  Services/Plugins headings — steps 2–3 are load-bearing. Do not start Wave 1 until
  contents == album, or drafters will work from a stale map.
- **The intro cannot save a missing middle.** If any wave review finds a section with
  two `later` cuts and no `ready`, the fix is a narrower claim for that section, not
  a new seed and not intro polish.
- **Single-source counts.** All numbers above are one observation pass over the vault
  plus the round-2 canonical report (its `__final.md` was not consulted as a
  peer report; only the unsuffixed canonical `.md` and `.diagrams.md` were read).
  Re-run `ls ~/bob/sase_blog_zettel/*.md | wc -l` and the `tracks/status/*` pages on
  drafting day — captures landed 4-in-a-day on Dec 4, so drift is measured in hours.

## Sources consulted

- `~/bob/sase_blog.md` (project, open/next/blocked/done tasks, Later Posts, notes)
- `~/bob/sase_blog_contents.md` (158 lines; 61 `sase_blog_zettel/` links; lede + TODOs)
- `~/bob/sase_blog_drafts.md` (35 blocked: ~28 draft-or-cut + 7 wave reviews)
- `~/bob/sase_pre_blog.md` (20 blocked pre-launch tasks)
- `~/bob/sase_blog_zettel.md` (album descriptor: 65 zettel, all seed; 16 sections)
- `~/bob/sase_blog_zettel/tracks/status/{seed,draft,ready,placed,later,cut}.md`
- `~/bob/sase_blog_zettel/tracks/section/*.md` (15 files read for per-section counts)
- `~/bob/sase_blog_zettel/{agent_hijack,alternations,mentors,the_wait_directive}.md`
- Research checkout `202612/sase_blog_zettel_album_round2/sase_blog_zettel_album_round2.md`
  (canonical only) and `.diagrams.md`
- `sase memory read roster:decisions` (32 records; governing: `corpus-before-mechanism`,
  `triage-annotates-does-not-change-exit-codes`, `receipts-prove-before-they-skip`);
  `sase memory read obsidian.md docs_writing.md`
