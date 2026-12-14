# Merging "Future Work" into "How I Use SASE": Critique, Coordination with `bob-cli-xs`, and Implementation Plan

> **Task:** `~/bob/sase_blog_v1_draft.md#^merge-future-into-how-i-use` — *"Merge 'Future Work' section into 'How I Use SASE' section! / Use a callout/admonition or something like that for these when I eventually write that section? / This work should be performed in parallel (make sure we add notes to that bead if necessary) with the bob-cli-xs epic bead."*
> **Date:** 2026-12-13 · **Researcher:** `gem` (independent report)

## Bottom line

**Verdict: Build, with targeted requirement adjustments.** Dissolving standalone `## 5. Future work` and moving its cluster into the end of `## 2. How I use SASE` is a clear structural win for the essay, **provided** you make three adjustments up front:

1. **Reframe the merged material as a present-tense workflow seam, not a roadmap.** All four `future` records actually describe one concrete thing — *where I am still the manual glue between Obsidian/Bob and SASE*. Placed right after `Example: Bob Project Cancellation Fix`, framed in ~130–180 words with **zero §3 jargon**, it stops fighting `Conclusion`'s "out of time, money, and tokens" message and instead strengthens §2's honesty.
2. **Do not use a callout/admonition in `sase_blog_contents.md` until a live bug in `tools/blog_import` is fixed.** `tools/blog_import` supports Obsidian callouts (`> [!note]` → `!!! note`), **but its default Prettier pass (`proseWrap: always`) silently destroys every admonition**, collapsing the first body paragraph onto the `!!!`/`???` header line, turning subsequent paragraphs into `<pre><code>` blocks, and breaking `portable.md` — while `mkdocs build --strict`, `verify_built_post`, and the word-token invariant all exit `0`. Every unit test in `tests/test_blog_import*.py` passes `prettier=False`. Fixing this is a 2-line change plus regression tests and should be filed as a small `sase` bug bead before drafting §2.
3. **Treat `bob-cli-xs` parallelism as a strict pre-`bob-cli-xs.12` window, never concurrent execution.** `bob-cli-xs` (Prose Albums, 13 phases, 0 commits landed on `master`) does not touch `~/bob` until Phase 12 (`bob-cli-xs.12`, `migrate_pilot`), which is gated on multi-host deployment via the daily release train (`scripts/dev/bob-host-currency`). Doing this merge **now — strictly before `bob-cli-xs.12` starts**, keeping `bob_task_events` as `status: anchor` (so all three folds keep identical host evidence), and posting coordination notes to `bob-cli-xs`, `bob-cli-xs.12`, and `bob-cli-xs.13` is safe and saves `migrate_pilot` from migrating a section you are about to delete. If `bob-cli-xs.12` has already started when implementation launches, **stop and wait until `bob-cli-xs.13` closes**; touching `~/bob` during `.12`–`.13` will break fingerprint guards, byte-identity checks, or `retire_arrow_lines`.

---

## Verified ground state (2026-12-13)

### Essay & album state (`~/bob`)

Checked directly against `~/bob/sase_blog_contents.md`, `~/bob/sase_blog_zettel.md`, `bob prose outline`, `bob albums check`, and `bob albums sync -d`:

- **`sase_blog_contents.md`**: 1,440 words across 15 headings (`Preamble` 222w, `§1`–`§5` stubs with `TODO` + 71 `→ [[sase_blog_zettel/...]]` arrow lines, drafted `§6. What's left for Software Engineers?` 613w, drafted `§7. Conclusion` 236w). Zero prose lines reference section numbers (`§5`/`§6`/`§7`); only line 146 carries `## 5. Future work`.
- **`sase_blog_zettel.md`**: 75 records (`20 anchor`, `51 fold`, `3 cut`, `1 seed` [`teach_to_learn_quote` in `intro`]). `bob albums check -f json` reports **0 findings** for `sase_blog_zettel`, and `bob albums sync -d` reports **`✓ album indexes, catalogs, and tracks are current`**.
- **Zero authored inbound links** point to `sase_blog_zettel/tracks/section/future` (only bob-generated walk lines in `tracks/section/not_ready.md` and `tracks/section/close.md`, plus raw command text in an archived security email). Removing the `future` choice lets `bob albums sync` cleanly delete `tracks/section/future.md` and rewrite both neighbor walk lines.
- **Current `how_i_use_sase` section (6 records: 2 anchors, 3 folds, 1 cut):**
  - `research_swarms` (`anchor`) ← carries `areas_of_responsibility`, `multi_provider_swarms`, `what_came_before`
  - `example_bob_project_cancellation_fix` (`anchor`) ← carries **none**
  - `types_of_tokens` (`cut`)
  - **Stale schema description:** `sase_blog_zettel.md:52` still reads `"My own workflow, from research swarms to the kinds of tokens I spend."` — even though `types_of_tokens` was cut on 2026-12-08 and `example_bob_project_cancellation_fix` is not mentioned.
- **Current `future` section (4 records: 1 anchor, 3 folds):**
  - `bob_task_events` (`anchor`) ← carries `bead_lifecycle`, `files_not_tracked_by_a_vcs`, `goals`.

### Fresh fact-check on the four `future` records (2026-12-13)

| Record | Current `sase` ground truth | Drift since Dec 8 notes |
| --- | --- | --- |
| `bob_task_events` | `src/sase/external_mirror/` still mirrors GitHub issues into `open` `small` task beads; SASE still knows nothing about Bob/Obsidian; every bead still requires a human `TaskTriage` Launch click. | None — facts still hold. |
| `bead_lifecycle` | Task-bead triage lifecycle (`open → ready → in_progress → closed` + `snoozed` + `TaskTriage`) ships; auto-launch policy for mirrored/task beads still does not exist. | None — facts still hold. |
| `files_not_tracked_by_a_vcs` | **Privacy bug resolved 2026-12-12 (`sase-1xe.1`, closed).** `CaptureGate` (`src/sase/agents_sync/prompt_archive/capture_gate.py`) now gates pooled `@file:` captures on provenance and verified sidecar visibility, withholding private/untracked files from public sidecars (`sase-org/sase--agents`). Open follow-ups `sase-1xi` (plain-path launch notice) and `sase-1xj` (older local archive objects) remain minor. **Core gap unchanged:** automatic *read-time* snapshotting of out-of-repo files opened mid-run, with access control, still does not exist. | **Stale privacy hedge** on the Dec 8 note (`"do not present launch-time @file: capture as safe until this is resolved"`). |
| `goals` | `sase goal list -s all -a` still returns **0 goals across all 10 enabled projects** (`decisions:goal-ledger` shipped; `decisions:goals-host-binds` accepted but not built). | None — facts still hold. |

### Live state of `bob-cli-xs` (checked 2026-12-13 ~18:56 EST)

Read directly via `sase repo open bob-cli`, `sase bead read bob-cli-xs` (and `.1`–`.13`), and `sase artifact read plan:202612/prose_albums.md`:

- **Epic `bob-cli-xs`** (*Prose Albums: bind an album to the post it feeds, and work its beats in story order*) was created 2026-12-13 18:15 EST (~40 minutes before this task). All 13 phases (`bob-cli-xs.1`–`.13`) are preassigned `IN_PROGRESS`; **0 epic commits have merged to `bob-cli` `master` yet** (HEAD `831df086`).
- **Accepted plan decisions on `bob-cli-xs`:**
  - `capability_name = prose_album`
  - `sections_six_seven = split_and_place` (creates a new section choice `👷 What's left for Software Engineers?` before `close`, moves its 3 records there, and marks all 5 drafted records behind §6 and §7 as `status: placed`)
  - `retire_arrow_lines = yes` (deletes all `→ [[sase_blog_zettel/...]]` lines from `sase_blog_contents.md` in Phase 13 `finish`)
  - `card_glossary_fixes = yes`, `prose_album_memory = yes`
- **Phases 1–11** implement Rust CLI changes (`bob-cli`) and Obsidian plugin changes (`bob-plugins`). They do **not** mutate `sase_blog_zettel` or `sase_blog_contents.md` (Phase 1 runs a read-only check/sync dry run; Phase 5 runs `bob albums sync -d`; Phase 10 edits `obsidian_vimrc.md`).
- **Phase 12 (`bob-cli-xs.12`, `migrate_pilot`)** mutates the live vault (`sase_blog_zettel.md` + all 75 records), converting `status: anchor|fold` → `status: to_write|placed`, `role: anchor|fold`, `host`, `placement`, `order`. Crucially, it is **blocked on Phases 3–6 AND on `scripts/dev/bob-host-currency`**, which waits for `bob-cli`'s daily release train (`decisions:bob-cli-releases-ride-a-daily-train`) to deploy the new `bob` binary across `athena`, `apollo`, and `mac`.
- **Phase 13 (`bob-cli-xs.13`, `finish`)** validates the live Obsidian UI and executes `retire_arrow_lines = yes` on `sase_blog_contents.md`, halting if any arrow line names a beat that `bob prose cues` does not have in that same section.

### Governing decisions consulted

- **`sase` decisions roster:** `decisions:goal-ledger` (goals are their own Rust domain, currently unused), `decisions:goals-host-binds` (host binding accepted, unbuilt), `decisions:corpus-before-mechanism` (avoid building premature machinery).
- **`bob-cli` decisions roster:** `decisions:prose-notes-are-owned-prose` (`bob` never writes into `sase_blog_contents.md`; human/authorized agent edits own it), `decisions:album-tracks-are-stored-projections` (`bob albums sync` is the sole track writer), `decisions:album-subtracks-nest-by-choice-parent` (the `section` field choices are the single outline), `decisions:bob-cli-releases-ride-a-daily-train` (why `bob-cli-xs.12` waits on host currency), plus the two records `bob-cli-xs` will land (`decisions:prose-albums-bind-one-authored-note`, `decisions:placement-facts-live-on-the-record`).

---

## Critique of the plan

### 1. Why dissolving `## 5. Future work` and moving it to `## 2. How I use SASE` is a genuinely good idea

1. **Fixes the tonal whiplash in the closing act.** The Dec 6 triage swarm unanimously noted that a standalone "Future Work" section right before "Conclusion" (*"I'm running too low on time, money, and tokens... most of my time will shift towards my job search"*) reads like a contradiction — pitching a v2 roadmap three paragraphs before stepping back. Removing `## 5. Future work` connects the drafted closing sections directly to `§4`:
   - `§4. Why SASE is still NOT ready?` (honest limits: complexity, AI slop, unaudited prototype)
   - `§5. What's left for Software Engineers?` (already drafted: *"After about a year of building SASE, I've come to a somewhat depressing conclusion..."*)
   - `§6. Conclusion` (already drafted: tree shaker, out of tokens, job search ask)
   The emotional arc escalates cleanly without a detour into Obsidian task triggers.
2. **Eliminates the thinnest standalone H2.** `## 5. Future work` had only 1 anchor and 3 folds (~150–250 words), standing awkwardly beside §1 (10 beats), §3 (39 beats), §4 (6 beats), and §6 (613 drafted words).
3. **Reveals a unifying thesis inside §2.** Look at all four `future` records through the lens of `## 2. How I use SASE`:
   - §2 already introduces your Bob/Obsidian GTD setup (`areas_of_responsibility`: `+body`, `+dev`, `+job`) and climaxes with a Bob worked example (`example_bob_project_cancellation_fix`: retiring 35 stalled Obsidian tasks via `bob-cli-ux`).
   - All four `future` records are actually the four halves of **one seam in that exact workflow**:
     1. `bob_task_events`: today I manually prompt "go work this Obsidian task" instead of tagging `#sase` in Obsidian to trigger a work item and return evidence as a sub-bullet;
     2. `bead_lifecycle`: SASE still waits on my manual Launch click because there is no auto-launch policy;
     3. `files_not_tracked_by_a_vcs`: when an agent works my Obsidian notes, those private files live outside git and get no automatic read-time snapshot with access control;
     4. `goals`: I built a goal ledger inside SASE and never used it (0 goals) because my real goals already live in Obsidian.
   - Placing that right after the `bob-cli-ux` example turns a disconnected wishlist into a sharp, grounded *"where I'm still the manual glue"* observation.

### 2. Five real flaws/risks in the task as written

#### Risk A — Forward-reference jargon before §3 ("SASE's Abstractions")
§2 sits **before** §3.4 (Gates, where beads are introduced via `beads_and_birds` and `plans_that_scale`), §3.5 (Artifacts, where `sase artifact create` and sidecars live), and §3.2 (`audited_artifact_reads`). If the merged §2 passage uses the Dec 8 `PROPOSED CLAIM` wording verbatim — referencing `TaskTriage`, `open → ready → snoozed`, `sase artifact create`, `@file:`, or a manifesto about "one-line questions to multi-month goals" — readers hit unexplained SASE terminology three sections too early and then hear it again in §3.

**Fix:** Keep §2 completely jargon-free: say *"work items (beads, covered below)"*, *"without waiting on me to click Launch"*, *"automatically snapshotting private notes it reads outside the git repo"*, and *"binding agents to the goals I already keep in Obsidian instead of the unused goal ledger I built inside SASE."* Leave bead-triage mechanics to §3.4 and explicit artifact capture to §3.5.

#### Risk B — Credibility dilution and beat weight in §2
§2 is the essay's **"concrete before abstract" credibility anchor**. Beat 1 (`research_swarms`) and Beat 2 (`example_bob_project_cancellation_fix`) prove SASE does real work today, with receipts. Appending a full 250–300 word speculative third anchor immediately before the 8-part abstractions tour softens that momentum and pushes §2 over-weight.

**Fix:** Treat `bob_task_events` + its 3 folds as a **capped closing aside (~130–180 words total)** — one tight paragraph or one short lead-in plus 3 crisp bullets — framed in the present tense (*"Where I'm still the glue"* / *"The gap in this loop"*), never as *"Future Work"*.

#### Risk C — The callout/admonition question has a **critical technical bug** in `tools/blog_import` plus an editorial trade-off

**Technical finding (verified directly against `tools/blog_import`, `package.json`, and `markdown`):**

`tools/blog_import` already intends to convert Obsidian callouts (`> [!note]`, `> [!info]`, `> [!tip]`, etc., plus `-`/`+` collapsible variants) into MkDocs Material admonitions (`!!!` / `???` / `???+`) and portable Markdown (`> **Title**` / `<details>`). Bob's PDF renderer (`bob ref create`) also renders Obsidian callouts cleanly (`bob-cli/docs/highlights-create.md:773-840`).

**However, `tools/blog_import` currently corrupts EVERY callout whenever Prettier runs** — and Prettier runs by default in both `just blog-preview` and `just blog-publish`!

Trace verified on this checkout:
1. `_convert_callout` (`tools/blog_import:513-518`) strips any leading blank line and emits the indented body **immediately** after the header:
   ```markdown
   !!! info "Where this workflow is headed"
       Many of my launches lately are just "go work this Obsidian task."[^1]
       
       A second paragraph...
   ```
2. `format_with_prettier` (`tools/blog_import:741-759`, using `package.json`'s `"proseWrap": "always", "printWidth": 88`) treats the 4-space indented line with no preceding blank line as a lazy paragraph continuation and **collapses the first paragraph onto the `!!!`/`???` line**:
   ```markdown
   !!! info "Where this workflow is headed" Many of my launches lately are just "go work
   this Obsidian task."[^1]

       A second paragraph...
   ```
3. Python-Markdown (MkDocs Material's renderer with `admonition` + `pymdownx.details`) then renders **broken HTML** with exit code `0`:
   ```html
   <p>!!! info "Where this workflow is headed" Many of my launches lately are just "go work
   this Obsidian task."</p>
   <pre><code>A second paragraph...</code></pre>
   ```
4. `_portable_admonitions` (`tools/blog_import:992-1039`) also fails to match `PORTABLE_ADMONITION_RE`, so `dist/blog/why-i-built-sase.portable.md` ships the raw mangled `!!!` line too.
5. **All checks pass silently:** `result.structural == []`, `result.content == []`, `result.invariant_diff is None`, `mkdocs build --strict` exits `0`, and `verify_built_post` passes. Every existing test in `tests/test_blog_import*.py` passes `prettier=False` / `--no-prettier` (`tests/_blog_import_helpers.py:52`), hiding the bug.
6. **Verified fix:** Emitting one blank line after the admonition header (`converted = [header, ""]` when `body` is non-empty, matching `docs/images/sase_tui_tabs_infographic.prompt.md:7-9`) causes Prettier to preserve the 4-space indentation verbatim, Python-Markdown to render valid `<div class="admonition ...">` / `<details ...>`, and `_portable_admonitions` (which already skips leading blank lines at lines 1016–1024) to convert cleanly to `> **Title**` or `<details>`.

**Editorial critique of using a callout:**
- **For an open callout (`> [!note]` or `> [!info]`):** Clearly separates "how I actually use SASE today" from "the manual seam I haven't automated yet", preventing readers from confusing wishes with shipped features. Degrades cleanly to a titled blockquote (`> **Title**`) in `portable.md`.
- **Against / caveats:**
  - Never use `> [!summary]` (structurally rejected by `tools/blog_import:483`) or a custom name like `> [!future]` (rejected at line 494).
  - Never collapse it (`> [!note]-`): Bryan explicitly marked `bob_task_events` as *"a very important future direction that I think we should discuss"* — hiding it behind a disclosure widget invites readers to skip it and breaks cleanly across fewer syndication/RSS clients.
  - Watch visual isolation: none of the drafted prose (§0, §6, §7) uses callouts yet. A compact ≤150-word `> [!note]` aside works well visually; a 250+ word multi-paragraph box will look like documentation chrome dropped into a personal essay. Treat the callout as the **default writing cue**, with a plain closing paragraph as an easy fallback during the `just blog-preview` visual read-through.

#### Risk D — Parallel execution with `bob-cli-xs` has four concrete race/conflict traps

| Interaction point | What breaks if uncoordinated | How to prevent it |
| --- | --- | --- |
| **1. Concurrent vault writes during `bob-cli-xs.12` (`migrate_pilot`) or `.13` (`finish`)** | `migrate_pilot` snapshots record fingerprints, runs `bob albums sync -d`, and asserts `sase_blog_contents.md` stays **byte-identical** from step 2 to step 8. `finish` (`retire_arrow_lines = yes`) halts if an arrow line in `sase_blog_contents.md` names a beat in a section that disagrees with `bob prose cues`. | **Strict mutual exclusion:** Run ONLY strictly *before* `bob-cli-xs.12` begins (safe now while Phases 1–11 build & wait for the daily release train) OR strictly *after* `bob-cli-xs.13` closes. Never touch `~/bob` while `.12` or `.13` is active. |
| **2. Host-evidence conflict rule in `bob-cli-xs.12` Step 3** | `prose_albums.md:652-656`: *"Recount statuses, arrow lines and `📎 Fold →` verdicts... Never guess about a conflict: in step 5 that record becomes a `seed` with its `role` kept and no `host`, and goes on a review list for Bryan."* Re-hosting `bead_lifecycle`/`files_not_tracked_by_a_vcs`/`goals` or demoting `bob_task_events` creates conflicting `📎 Fold →` notes in history (and demoting `bob_task_events` without re-hosting creates a forbidden fold-to-fold chain, `prose_host_invalid`). | **Keep `bob_task_events` as `status: anchor` carrying the same 3 folds.** All 49 existing `📎 Fold →` verdicts continue to match the indented arrow lines in `sase_blog_contents.md` with **0 conflicts**. |
| **3. Hardcoded counts and `§6`/`§7` labels in `prose_albums.md`** | `migrate_pilot` cites 2026-12-13 counts (`15` sections, `20 anchor, 51 fold, 3 cut, 1 seed`, `71` arrow lines) and calls the drafted sections "§6" and "§7" (`sections_six_seven = split_and_place`). Removing `## 5. Future work` reduces sections 15 → 14 and renumbers `## 6.` → `## 5.` and `## 7.` → `## 6.`. (`prose_binding` matches headings by words only, so code won't break, but the Phase 12/13 agent could second-guess the mismatch!) | **Append explicit `sase bead note` entries** to `bob-cli-xs`, `bob-cli-xs.12`, and `bob-cli-xs.13` immediately after completing the vault change, stating the exact new baseline (14 choices, `future` removed, `## 5.`/`## 6.` renumbered, same 71 active arrow lines / 49 verdicts / 0 conflicts). |
| **4. `bob albums sync` cleanliness during Phase 1 / Phase 5 proofs** | `prose_binding` (Phase 1) and `narrative_order` (Phase 5) run read-only `bob albums sync -d` on the live vault expecting zero diff. | Run `bob albums sync` at the end of this merge so the live vault stays sync-clean. |

#### Risk E — Small collateral drifts across `~/bob` that are easy to miss
1. **`how_i_use_sase` section description** (`sase_blog_zettel.md:52`) still mentions *"the kinds of tokens I spend"* (`types_of_tokens` was cut Dec 8). Update it in the same `bob albums update` envelope.
2. **`files_not_tracked_by_a_vcs.md`** Dec 8 privacy hedge is now outdated (`sase-1xe.1` closed Dec 12). Add a brief dated fact update when moving it so §2 doesn't repeat a fixed bug.
3. **Cross-section cue notes in `not_ready` (being drafted next under `^v1-why-sase-not-ready`):**
   - `fighting_slop.md:28` says *"how beads work (§3 and §5 own that)"* → should point to §3 (and §2's aside), not §5.
   - `sase_is_too_complex.md:27` says *"monorepos (§6 owns them)"* → §6 becomes §5 after `## 5. Future work` is removed.
4. **`~/bob/sase_pre_blog.md:34`** still holds a blocked task: *"Review all post-blog tasks for the Future Work section of the blog."* Once standalone Future Work is dissolved, that task is obsolete and should be canceled (flag for Bryan rather than silently canceling).

---

## Alternatives evaluated

### Editorial structure options

| Option | Shape | Pros | Cons | Verdict |
| --- | --- | --- | --- | --- |
| **A. Compact Obsidian-bridge anchor in §2 (all 4 records stay together)** | `bob_task_events` stays `anchor` in `how_i_use_sase` (last, after worked example), carrying its 3 folds; framed as a capped ≤150–180 word closing aside/callout; `future` removed. | Preserves the 4-part unified "Obsidian ↔ SASE glue" story; maps 1-to-1 to one Beats-sheet group / one callout box; **zero host changes → zero `bob-cli-xs.12` conflict risk**; doesn't bloat §3.4. | Requires discipline during dictation to keep all 4 ideas ≤180 words and jargon-free before §3. | **Recommended** |
| **B. Split by conceptual home** | `bob_task_events` + `files_not_tracked_by_a_vcs` → `how_i_use_sase`; `bead_lifecycle` → `gate` (`plan_mode_is_a_gate`); `goals` → `not_ready` (`ai_slop`) or `later`/`cut`. | Strictly eliminates every §3/§4 forward touch in §2; matches Bryan's literal Dec 8 first thought on `bead_lifecycle`. | Overloads `plan_mode_is_a_gate` (already the heaviest anchor in the post with **7 folds**; sitting 6 already has 13 folds); shatters the 4-part Obsidian bridge; creates dual `📎 Fold →` history notes that risk tripping `bob-cli-xs.12`'s conflict detector. | Viable alternative if Bryan dislikes mentioning goals/launch-policy in §2, **best done after `bob-cli-xs`** |
| **C. Demote `bob_task_events` to Fold under `example_bob_project_cancellation_fix`** | `example_bob_project_cancellation_fix` hosts `bob_task_events` + the 3 folds directly (since Prose Albums forbids fold-to-fold chains). | Drops anchor count 20 → 19; uses `example_bob_project_cancellation_fix`'s currently empty carry list. | Conflates a completed, verifiable past epic (`bob-cli-ux`) with unbuilt wishes under one beat; flattens the hierarchy of `bob_task_events` and its 3 sub-clauses; creates 4 host-verdict changes right before `bob-cli-xs.12`. | **Rejected** |
| **D. Keep standalone `## 5. Future work`** | Status quo. | Zero migration work. | Preserves tonal clash before `Conclusion` and the awkward 1-anchor section between `§4` and `§6`. | **Rejected** |

### Timing / `bob-cli-xs` coordination options

| Timing option | Mechanics | Pros | Cons | Verdict |
| --- | --- | --- | --- | --- |
| **T1. Run NOW (strictly before `bob-cli-xs.12` starts) + bead notes** | Execute via existing `bob` CLI + manual `sase_blog_contents.md` arrow move while Phases 1–11 are still building and waiting on the daily release train; post notes on `bob-cli-xs`, `.12`, `.13`. | Unblocks §2 writing immediately; avoids `bob-cli-xs.12` migrating a dead `future` section; zero host-conflict risk under Option A. | Requires moving 4 arrow lines by hand and verifying `.12` has not started before touching `~/bob`. | **Recommended** (with pre-flight gate) |
| **T2. Wait until `bob-cli-xs.13` finishes, then execute via Prose Albums** | Let `bob-cli-xs` migrate the 15-section album and retire arrow lines; then move `bob_task_events` (+ its 3 folds) in one `m` keystroke / batch envelope, remove `future`, delete `## 5. Future work`. | Zero coordination risk; no arrow lines to touch; serves as first real dogfood test of Prose Albums' `m` move gesture. | Delays this task behind 13 epic phases + multi-host release-train rollout; does throwaway migration of `future`. | **Mandatory fallback** if `bob-cli-xs.12` has already started |
| **T3. Fold this merge into `bob-cli-xs.12` via bead notes** | Ask `migrate_pilot` to also merge `future` into `how_i_use_sase` and edit `sase_blog_contents.md`. | Only one live-vault pass. | Violates `prose_albums.md`'s strict non-editorial contract (`migrate_pilot` proves `sase_blog_contents.md` byte-identity and saves pure schema inverses); mixes editorial scope into an infra epic. | **Rejected** |

---

## Justified adjustments to the requirements

Explicitly calling out every adjustment to `^merge-future-into-how-i-use`:

1. **Reframe the merged beat's angle and budget (new requirement).** Frame the merged cluster as *"Where I'm still the glue"* (a present-tense observation of the Obsidian ↔ SASE seam), capped at **~130–180 words** with **zero §3 jargon** — not a "Future Work" roadmap and not a 300-word full anchor.
2. **Gate the callout/admonition on fixing `tools/blog_import` first, and constrain its syntax (adjusted requirement).** Keep the callout as a writing cue on `bob_task_events` (do not write prose or callout markup into `sase_blog_contents.md` yet — §2 stays `TODO` for Bryan's own voice), **require** fixing `tools/blog_import`'s Prettier/admonition corruption bug before drafting §2, use an **open standard type** (`> [!note]` or `> [!info]`, never `summary`, never custom, never collapsed `-`), and leave plain closing prose as a visual-preview fallback.
3. **Keep `bob_task_events` as `status: anchor` with its existing 3 folds (preserved invariant).** Do not demote it to a fold or change fold hosts during the pre-`bob-cli-xs.12` pass, guaranteeing zero conflicts in `migrate_pilot` Step 3 and a clean single-beat group in the future Beats sheet.
4. **Replace "in parallel with `bob-cli-xs`" with "strictly pre-`bob-cli-xs.12`, else post-`bob-cli-xs.13`" (adjusted requirement).** Parallel execution with Phases 1–11 (code work) is safe; parallel execution with Phases 12–13 (live-vault migration & arrow retirement) is forbidden.
5. **Require bead coordination notes on `bob-cli-xs`, `bob-cli-xs.12`, and `bob-cli-xs.13` (made concrete).** Name the exact section count (14), removed `future` choice, heading renumbering (`## 5.`/`## 6.`), and unchanged 71/49 arrow-verdict baseline.
6. **Bundle five hygiene cleanups (added scope):**
   - Update `how_i_use_sase`'s stale section description in `sase_blog_zettel.md`.
   - Update `files_not_tracked_by_a_vcs` with the 2026-12-12 `sase-1xe.1` (`CaptureGate`) fact correction.
   - Update section-number references in `fighting_slop.md` (`§5` → `§2`) and `sase_is_too_complex.md` (`§6` → `§5`).
   - Flag `~/bob/sase_pre_blog.md:34` ("Review all post-blog tasks for the Future Work section") for cancellation.
   - File a `small` `bug` task bead in `sase` for the `tools/blog_import` Prettier + admonition defect.

---

## Recommended solution

### Step 0 — Pre-flight gate (decide T1 vs T2)

Before touching `~/bob`, check `bob-cli-xs.12` in `bob-cli` and live vault sync cleanliness:

```bash
# In bob-cli checkout:
sase bead read bob-cli-xs.12 -r "Confirm migrate_pilot has not started before editing sase_blog_zettel"
# Check if phases 3-6 have landed and whether migrate_pilot has any notes/commits:
bob albums sync -d
```

- **If `bob-cli-xs.12` has NOT started writing to `~/bob`** (expected right now — Phases 1–11 are still in code and `migrate_pilot` waits on `bob-host-currency`): execute **Steps 1–5 (Path T1)** immediately.
- **If `bob-cli-xs.12` HAS already started (or `sase_blog_zettel.md` already has a `prose:` block):** **abort Path T1**, wait for `bob-cli-xs.13` to close, and run **Path T2 (Fallback)** below.

### Step 1 — Move the four records into `how_i_use_sase` via `bob records update`

Use `bob records update` (never hand-edit record YAML; dry-run `-d` first). Keep `bob_task_events` as `status: anchor` and keep all three folds' host as `bob_task_events` so `bob-cli-xs.12`'s host-evidence check sees zero conflicts:

1. **`bob_task_events`** (`-s section=how_i_use_sase`):
   - Note: *Moved `future` → `how_i_use_sase` (last beat, after `example_bob_project_cancellation_fix`). **Job:** compact closing aside/callout (~130–180 words total with folds) on where I'm still the manual glue between Obsidian/Bob and SASE — NOT a roadmap. Use an open `> [!note]` / `> [!info]` callout (once `tools/blog_import`'s Prettier admonition bug is fixed) or a plain closing paragraph; keep §3 jargon out.*
2. **`bead_lifecycle`** (`-s section=how_i_use_sase`):
   - Note: *Moved `future` → `how_i_use_sase` with host `[[sase_blog_zettel/bob_task_events|Bob Task Events]]` unchanged. **Job in §2:** one jargon-free clause on the missing auto-launch policy ("SASE still waits on me to click Launch"); leave bead-triage mechanics (`TaskTriage`, statuses) to §3.4.*
3. **`files_not_tracked_by_a_vcs`** (`-s section=how_i_use_sase`):
   - Note: *Moved `future` → `how_i_use_sase` with host `[[sase_blog_zettel/bob_task_events|Bob Task Events]]` unchanged. **Job in §2:** one jargon-free clause on private Obsidian notes read outside git lacking automatic read-time snapshots with access control. **Fact update (2026-12-13):** the Dec 8 `@file:` public-sidecar privacy bug was fixed on 2026-12-12 by `sase-1xe.1` (`CaptureGate` in `src/sase/agents_sync/prompt_archive/capture_gate.py`); automatic read-time capture with access control remains the real gap.*
4. **`goals`** (`-s section=how_i_use_sase`):
   - Note: *Moved `future` → `how_i_use_sase` with host `[[sase_blog_zettel/bob_task_events|Bob Task Events]]` unchanged. **Job in §2:** one self-aware clause — I built a goal ledger in SASE and have 0 goals in it (`sase goal list -s all -a`), because I actually want agents bound to the goals I already keep in Obsidian. Drop the abstract one-line-to-multi-month goal spec from §2.*

Also update the two stale section-number cue notes in `not_ready` (`fighting_slop` and `sase_is_too_complex`) with a one-line note pointing `§5` → `§2` aside and `§6` → `§5`.

### Step 2 — Update `sase_blog_zettel` schema via `bob albums update` and sync

Read the current schema fingerprint from `bob albums list -f json`, preview with `-d`, then apply one guarded JSON envelope:

```json
{
  "schema_version": 1,
  "expect": "<sha256 from bob albums list -f json>",
  "ops": [
    {
      "op": "choice.remove",
      "field": "section",
      "value": "future"
    },
    {
      "op": "choice.set",
      "field": "section",
      "value": "how_i_use_sase",
      "set": {
        "description": "My daily workflow: research swarms, one end-to-end Bob epic, and where I'm still the manual glue between Obsidian and SASE."
      }
    }
  ]
}
```

Then run `bob albums sync -d`, verify it deletes `sase_blog_zettel/tracks/section/future.md` and updates the walk lines on `not_ready.md` and `close.md`, and apply `bob albums sync`.

### Step 3 — Update `~/bob/sase_blog_contents.md` (structure only, zero prose)

1. Under `## 2. How I use SASE`, immediately after `→ [[sase_blog_zettel/example_bob_project_cancellation_fix|Example: Bob Project Cancellation Fix]]`, append a blank line and the four moved arrow lines verbatim:
   ```markdown
   → [[sase_blog_zettel/bob_task_events|Bob Task Events]]
     → [[sase_blog_zettel/bead_lifecycle|Bead Lifecycle]]
     → [[sase_blog_zettel/files_not_tracked_by_a_vcs|Files Not Tracked by a VCS]]
     → [[sase_blog_zettel/goals|Goals]]
   ```
2. Delete `## 5. Future work`, its `TODO`, and the four moved lines from lines 146–154.
3. Renumber `## 6. What's left for Software Engineers?` → `## 5. What's left for Software Engineers?` and `## 7. Conclusion` → `## 6. Conclusion`.
4. Leave `## 2. How I use SASE`'s `TODO` untouched (no agent-written prose).

### Step 4 — Verify vault invariants and post coordination notes on `bob-cli-xs`

Run read-only checks:
```bash
bob albums check -f json   # 0 findings for sase_blog_zettel
bob records check -f json  # 0 findings for sase_blog_zettel
bob albums sync -d         # "✓ album indexes, catalogs, and tracks are current"
bob prose outline sase_blog_contents  # 14 sections; §5 SWEs (613w), §6 Conclusion (236w)
```

Then append coordination notes to `bob-cli-xs`, `bob-cli-xs.12`, and `bob-cli-xs.13` in `bob-cli`:

```bash
sase bead note bob-cli-xs "COORDINATION (^merge-future-into-how-i-use, 2026-12-13): Merged sase_blog_zettel section 'future' into 'how_i_use_sase' before bob-cli-xs.12 started. New live baseline: 14 section choices ('future' removed; 15 after migrate_pilot adds the SWEs section), 75 records (20 anchor, 51 fold, 3 cut, 1 seed), 71 arrow lines, 49 fold verdicts, 0 host conflicts. bob_task_events (anchor) and its 3 folds (bead_lifecycle, files_not_tracked_by_a_vcs, goals) now sit at the end of 'how_i_use_sase' with unchanged hosts. In sase_blog_contents.md, '## 5. Future work' was deleted and '## 6. What's left for Software Engineers?' / '## 7. Conclusion' are now numbered '## 5.' and '## 6.' — sections_six_seven = split_and_place still applies to those two drafted sections by heading title."
```

Post a short pointer to that note on both `bob-cli-xs.12` (so Step 3/4/5 expects 14 initial choices and `## 5.`/`## 6.`) and `bob-cli-xs.13` (so `retire_arrow_lines` expects the 4 lines under `## 2. How I use SASE` and none under a removed `## 5.`).

### Step 5 — File the `tools/blog_import` Prettier/admonition bug bead in `sase` (before drafting §2)

Using `/sase_new_task`, file a `small` `bug` bead in `sase`:
- **Title:** `tools/blog_import Prettier pass corrupts converted Material admonitions`
- **Root cause:** `_convert_callout` (`tools/blog_import:513-518`) strips leading blank lines and emits `!!! type "Title"\n    body` with no separating blank line; `format_with_prettier` (`proseWrap: always`) then merges the first body line onto the `!!!`/`???` header, breaking both MkDocs Material HTML (`<p>!!! ...</p>` + `<pre><code>`) and `_portable_admonitions` while every check exits `0`.
- **Fix:** Emit `[header, ""]` before indented body lines when `body` is non-empty; add a `prettier=True` test in `tests/test_blog_import_content.py` asserting intact `!!!`/`???` syntax, valid `<div class="admonition">` / `<details>` HTML rendering, and clean `portable_markdown` conversion.

### Fallback Path (T2 — only if `bob-cli-xs.12` has already started)

1. Do **not** touch `~/bob` while `bob-cli-xs.12` or `bob-cli-xs.13` is active.
2. Once `bob-cli-xs.13` closes (and `sase_blog_contents.md` arrow lines are already retired):
   - Move `bob_task_events` + its 3 folds from `future` → `how_i_use_sase` in one atomic `bob records update` multi-record batch envelope (or press `m` on `Bob Task Events` in the new Beats sheet — it moves the anchor and its 3 folds together!), adding the same cues/fact updates to `placement` and `## Notes`.
   - Remove the empty `future` choice and update `how_i_use_sase`'s description via `bob albums update`, then run `bob albums sync`.
   - Delete `## 5. Future work` + `TODO` from `~/bob/sase_blog_contents.md` and renumber `## 6.` → `## 5.` and `## 7.` → `## 6.` (no arrow lines remain to move).
   - File the `tools/blog_import` bug bead (Step 5 above).

### Writing-time callout cue (for Bryan when dictating §2 — structural shape only)

Once `tools/blog_import` is fixed, the closing aside of `## 2. How I use SASE` can use an open standard callout right after the `bob-cli-ux` worked example (keep to ≤150–180 words, zero §3 jargon):

```markdown
> [!note] Where I'm still the glue
>
> [1–2 sentences: today I still bridge Obsidian and SASE by hand ("go work this Bob task");
> tagging a task `#sase` should turn it into a work item and return results as a sub-bullet.]
> [1 clause: SASE still needs an auto-launch policy so I don't have to click Launch on each one.]
> [1 clause: private Obsidian notes read outside git need automatic read-time snapshots with access control.]
> [1 clause: and I'd rather bind agents to my Obsidian goals than the unused goal ledger inside SASE.]
```

If that lone callout box feels visually out of place during `just blog-preview` alongside the rest of the narrative prose, drop the `> [!note]` wrapper and keep the exact same 130–180 words as §2's closing paragraph.

---

## Open decisions for planning

| Decision | Recommended default | Alternative | Impact |
| --- | --- | --- | --- |
| Callout style when drafting §2 | `open_note_callout` (`> [!note]`, gated on `tools/blog_import` fix) | `plain_closing_prose` | Recorded as cue on `bob_task_events`; zero change to album migration. |
| `goals` placement | `stay_in_how_i_use` (one clause in the Obsidian-glue aside) | `move_to_ai_slop` or `cut` | Moving/cutting changes host notes; if desired, prefer after `bob-cli-xs` or note explicitly for `.12`. |
| `bead_lifecycle` placement | `stay_in_how_i_use` (one jargon-free clause on auto-launch) | `move_to_gate` (`plan_mode_is_a_gate`) | Moving adds an 8th fold to the post's heaviest anchor and alters host history pre-`.12`. |
| Obsolete `sase_pre_blog.md:34` task | Flag for Bryan to cancel | Leave untouched | Pure backlog hygiene; not a blocker. |
