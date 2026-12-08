# How I use SASE: best bob-cli epic for the new record

> **Research query:** Which bob-cli epic(s) should exemplify the new
> `how_i_use_sase` record in `~/bob/sase_blog_zettel.md`? The
> `sase_blog#^tracks-subtracks` task names tracks/subtracks, but confidence in
> that pick is very low. Find the best epic(s) instead.
> **Method (independent):** read vault state only — `sase_blog.md`,
> `sase_blog_zettel.md`, `sase_blog_contents.md`, `sase_blog_drafts.md`,
> `bob.md`, `done/bob_done.md`, three `sase_blog_zettel/*.md` how-i-use cards,
> `ref/chat/sase_blog_zettel_anchor_fold_triage.md` (triage note, not a peer
> report), `ref/chat/project_cancel_takes_its_work.md` stub, bob-cli glossary
> (`album-track`, `album-subtrack`, `album-note`, `record-note`), `docs/projects.md`,
> `CHANGELOG.md`, `git log`, and one prior round's canonical + mus reports
> (`202612/sase_blog_from_album_to_v1/` `.md` and `__mus.md` only). No
> current-swarm peer report (`__cdx/__cld/__grk/__gem`) was located, opened, or
> consulted.
> **Date:** 2026-12-08. All counts re-observed today.

## Bottom line

**Do not use tracks/subtracks as the anchor example. Use the project-cancel
chain instead.** It is the only candidate that is simultaneously a complete
SASE workflow story, a self-hosting verification, and a reader-relatable
feature — and the existing triage evidence already converges on it.

- **Primary recommendation:** `bob#^fix-project-cancel` (+ `^cancel-sase-blog`
  verification): research ref → cascade/restore planner → guarded
  `bob projects cancel/reopen` → cancel `sase_blog_drafts#^prj` itself,
  retiring **35 stale tasks** with `📁 project canceled` receipts.
- **Tracks/subtracks role:** demote to a one-sentence plain-text mention inside
  the new record (or inside `research_swarms`), exactly as the anchor/fold
  triage already suggests — not a record of its own.
- This closes `sase_blog#^one-bob-e2e-feature` ("Select one bob-cli feature to
  showcase in How I Use SASE?", `priority: high`, `scheduled: 2026-12-10`)
  with the same epic the triage pass named.

## Verified state

### 1. What the section needs

`~/bob/sase_blog_zettel.md` defines `how_i_use_sase` as "My own workflow, from
research swarms to the kinds of tokens I spend." It currently holds **3 seed
cards, the thinnest "how it feels" part of the post**:

- `research_swarms.md` — claim is the 0–4 agent ladder
  (manual → `--dangerously-skip-permissions` → single-agent plans →
  multi-agent epics → multi-provider research swarms with critiques).
  Triage rec (2026-12-07): **⚓ Anchor**, "strongest workflow evidence",
  "How I use lead beat".
- `areas_of_responsibility.md` — `+body/+dev/+tailnet/+job/+love` projects.
  Triage rec: **📎 Fold → research_swarms**, "2–3 sentence workflow example".
- `types_of_tokens.md` — research/build/fix/refactor token types.
  Triage rec: **📎 Fold (one clause) or ✂️ Cut** if no per-type cost difference.

`~/bob/sase_blog_contents.md` `## 2. How I use SASE` links only
`research_swarms` + `types_of_tokens` and is otherwise `TODO`. The prior
`from_album_to_v1` mus report (2026-12-04) already called this "the one content
hole that drafting may expose — and the fix is a showcased example inside an
existing record, not a new record" (there: 2 zettels; today: 3 with `areas`).
The consolidated `from_album_to_v1` report adds the mechanism: freeze the
album, retire the 35-task wave chain, draft sections by dictation.

Two open tasks compete for that hole:

- `sase_blog#^tracks-subtracks` (`[/]`, created 2026-12-06): "Use tracks and
  subtracks epics to create new how_i_use_sase record in the album."
- `sase_blog#^one-bob-e2e-feature` (`[?]`, `type: PLAN`, `priority: high`):
  "Select one bob-cli feature to showcase in How I Use SASE?"

The user is very unconfident in the first. The evidence below says that
instinct is correct.

### 2. Glossary context (why tracks explain the album, not the workflow)

Per the bob-cli glossary web (read from the `bob-cli` checkout):

- `album-note`: root note with `type: "[[album]]"` owning one record schema.
- `record-note`: durable item in the album folder, `type: "[[record]]"`,
  `parent` → album; schema fields + optional dated `## Notes`.
- `album-track`: stored, Bob-owned, read-only page at
  `<album>/tracks/<field>/<ancestors…>/<key>.md`; `bob albums sync` is its only
  writer; every record heading nests under its section; `type: "[[track]]"`.
- `album-subtrack`: a single-value Choices choice naming another choice of the
  same field as `parent`; same stored species as a track, nested path, records
  keep flat values (`section: macros`, never a path) so reparenting edits no
  records; parent page reads as a chapter (own records, then each subtrack
  under `↓ <Field>`, recursively).

That machinery is exactly what `sase_blog_zettel` uses: `walk_by: section`,
`index_group_by: section`, `tracks/status/*.md` and `tracks/section/*.md`
pages. It is the post's *publishing apparatus* — worth one clause, not one
anchor. An anchor about tracks forces the reader to learn album internals
before learning how Bryan works.

### 3. Why tracks/subtracks is the wrong anchor

- **Two epics, not one.** `done/bob_done#^album-tracks` (2026-12-03→04) and
  `bob#^album-subtracks` (2026-12-05→06) are separate builds; `git log
  --grep="track|subtrack"` counts **96 commits** (`2448cc67` write each
  track's album as parent, `475d3ca2` choice-outline hierarchy, `00cf41b1`
  subtracks at nested paths with sibling rings, `25180b1d` parent tracks as
  nested chapters, `0343abcc` subtrack glossary/decision, `034c348c`
  truthful consequence pages + pre-order replans, `230c837f`/`a5d41b83`
  numbered sections). A "tracks/subtracks epic" record must narrate two
  landings plus numbering/description follow-ups — too much apparatus for a
  100–300-word anchor beat.
- **Self-referential in the wrong way.** The payoff is "the blog's own
  `section` field now renders as chapters." That delights vault nerds but
  lands after the reader already accepts albums/tracks/subtracks — i.e. after
  the `memory`/`plan` sections. A `how_i_use_sase` anchor must work for a
  reader who skips those.
- **Fresh and still moving.** Landed Dec 3–6; numbered-section (`230c837f`,
  `9645fe88`), description-projection (`57511400`), and edition (`3d3a4183`)
  follow-ups were still landing Dec 6–7. Anchoring the post's workflow claim
  on the newest, still-settling machinery maximizes future-edit risk.
- **The triage already demoted it.** `areas_of_responsibility` note (triage
  p.12): "Alt: plain-text tracks/subtracks example until record exists."
  Tracks is the *placeholder illustration*, not the record.

### 4. The project-cancel chain (recommended anchor)

The `sase_blog_zettel_anchor_fold_triage.md` p.9 note states the intended
worked example verbatim: "the project-cancel chain (stalled sase_blog_drafts
→ swarm → plan + decision record → two-provider epic → tagged commits → bob
projects cancel retiring 35 stale tasks). Create it at status: anchor; it
closes `^one-bob-e2e-feature`." Every link in that chain verifies:

- **Stalled input:** `sase_blog_drafts.md` (`status: canceled`) held the
  35-task, 7-wave draft-or-cut queue the consolidated `from_album_to_v1`
  report recommended deleting (28 draft-or-cut + 7 reviews, covering 28 of 65
  cards; Wave 1 rotted in Next/Ready). Today: `0 open / 0 next/wip /
  0 blocked / 35 done/canceled`, each with `❌ CANCEL LOG — 2026-12-06 21:16
  — 📁 project canceled · sase_blog_drafts`.
- **Research → design:** `done/bob_done#^ref-project-cancel-takes-its-work`
  (completed 2026-12-06, `ref/chat/project_cancel_takes_its_work.md`:
  "consolidated design for `bob#^fix-project-cancel`") implemented by
  `done/bob_done#^fix-project-cancel` ("Fix project cancellations so all
  child tasks are marked as canceled at the same time!", completed 2026-12-06,
  athena agent work log 08:15).
- **Epic (two-provider, tagged):** `git log --grep="cancel" -i` counts
  **62 commits**; the core arc is `cbd68179` cascade + restore planner →
  `73676be1` hold reconcile/archive/gmail/move while cascade pending →
  `e2e9705a` cancel a project's open work with it (`feat(projects)!`) →
  `55c2f49f` cancellation takes its work (`feat!`) → `b0cf3efb` cancel +
  reopen commands with guarded sync transaction → `01e231ad` restore
  re-derives blocking, shared cancel copy. `CHANGELOG.md 0.7.0/0.8.0`
  confirms the user-visible contract: `bob projects cancel PROJECT`
  (`--reason`, `--dry-run`), refusal with `project_cancel_refused` warning,
  `cascade_canceled` events, reopen that strips `[cancelled::]/[completion::]`.
- **Self-hosting proof:** `done/bob_done#^cancel-sase-blog` ("Cancel
  `sase_blog_drafts#^prj` to verify this change!", completed 2026-12-06)
  is `💬 mentioned` by `^fix-project-cancel` — the feature was proven by
  pointing it at the blog's own stalled project. `docs/projects.md`
  ("Cancelling a project") now documents the cascade contract the epic built.
- **Narrative fit:** stall → swarm/research → plan → epic → tagged commits →
  `bob projects cancel` → 35 receipts is the *entire* SASE loop
  (research_swarms ladder stages 3–4 plus beads/plans/tags) in one paragraph,
  using a universal situation (a dead project with stale tasks). No album
  internals required.

### 5. Runners-up (fold material, not the anchor)

- **Gap Notes** (`ca29d5f0` empty-bullet planner + `bob gaps sync`,
  `93fc009e` hook into capture/reconcile/gcal): strong GTD story, but
  niche — it showcases one capture affordance, not the research→epic→verify
  loop.
- **Capture line-owned clips** (grammar-40 adapter, `one clip placement
  resolver behind every surface`): impressive plumbing, but
  implementation-detail heavy for a general "how I work" beat.
- **Ref reparent** (`54e5f56f` safe reparent, `f159d8e1` scoped scan
  contexts, `01e231ad`-era residence rule): good "research changed the design"
  anecdote, but reference-machinery specific; better as evidence inside the
  anchor that swarms precede epics.
- **Album editions/highlights** (`911d146b`, `79ab7539`, `3d3a4183`):
  publishing-pipeline story; overlaps tracks' apparatus problem.

### 6. Risks and open questions

- The "swarm → plan + decision record → two-provider epic" middle is attested
  by the triage note and the ref→implement links, but I did not recover the
  swarm transcript IDs or the decision-record key in this pass — name them in
  the record's dated note or drop that clause to "research-backed epic".
- Commit counts (96 track/subtrack, 62 cancel) are `git log --grep`
  approximations over overlapping ranges, not bead-scoped epic sizes; use the
  35-task retirement count (vault-verified) as the quantitative anchor, not
  commit counts.
- `^fix-project-cancel` lists two residual follow-ups (auto-reverse on
  reopen; per-child "why canceled" copy) — frame the record as "cascade
  landed and dogfooded", not "project lifecycle finished".

## Recommendation

Create one **⚓ Anchor** record in `section: how_i_use_sase` from the
project-cancel chain; fold `areas_of_responsibility` and the token-types
clause into `research_swarms` or the new anchor; keep tracks/subtracks to a
single plain-text clause ("my 73 zettels render as section chapters via
tracks/subtracks") until a record exists. Close `^one-bob-e2e-feature` with
it; leave `^tracks-subtracks` to be canceled or reworded as that clause.

Recommended claim for the new record:

```
I dogfood SASE by shipping bob-cli features as research-backed epics and proving them against my own vault, so canceling the stalled 35-task sase_blog_drafts project with the new bob projects cancel cascade is the worked example of how I use SASE.
```
