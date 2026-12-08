# Finish `^anchor-fold-cut`: consolidated verdicts, epic shape, and decisions

> **Research query:** Help complete the work associated with the `^anchor-fold-cut`
> task in `~/bob/sase_blog_v1_draft.md`.

![Infographic summarizing the verdict to build the anchor-fold-cut marking epic now: the 74 existing records land as 20 anchors, 51 folds, and 3 cuts across ten serial phases, with five plan decisions up for review](sase_blog_anchor_fold_cut_verdicts_infographic.png)

## Bottom line

**Verdict: build, now. Create and run the marking epic immediately.** All five
researchers and the lead's own checks agree the inputs are complete and nothing blocks
the work: the annotated snapshot is final (73 highlights, 18 comments —
[lead re-verified](#verified-ground-state)), the live album has 74 records all still
`status: seed` (lead re-verified), and the one in-flight product task that touches a
record (`sase.md#^replace-remote-machines`) gates *publication wording*, not the
*status writes* this epic performs. Marking must not wait on it.

Under the [consolidated defaults](#consolidated-verdicts-on-the-18-commented-records)
the album lands at **20 anchors, 51 folds, 3 cuts, 0 later, 0 seed, across the existing
74 records — no new records minted**. The three cuts are
`implemented_before_the_codex_app` (accepted), `types_of_tokens`, and `interfaces`
(with a mandatory salvage). Every "Later" verdict dies: Bryan's own comments establish
the one-post premise ("There is not going to be another blog post!"), and all five
researchers independently concluded no record may end this pass parked.

## Verified ground state

_Lead re-checked 2026-12-08._

| Fact | Value | Checked by |
| --- | --- | --- |
| Snapshot highlights / comments | **73 / 18** (55 uncommented = full agreement with the Dec 7 🤖 Rec) | all five; lead re-counted (`^h-` anchors, `[!note]` blocks) |
| Live album | **74 records, all `seed`**; 74th (`example_bob_project_cancellation_fix`, created 12:37 Dec 8) postdates the snapshot and has no Rec | all five; lead re-counted |
| Dec 7 Rec mix over the 73 | 15 anchor · 47 fold · 7 later · 4 cut; Bryan commented on **all 7 Laters**, 0 of 15 anchors | grk, gem |
| Task spec | Epic with **one xlarge phase for easy notes + one xlarge per commented note** unless notes clearly relate; disagreements must become plan `decisions:` | lead read `sase_blog_v1_draft.md:19-27` |
| Plan format | **At most five `decisions:`** per plan; `> [!decision]` callouts mark branches | lead verified `docs/reference/work-units/plan-format.md` |
| Size semantics | `large`/`xlarge` phases **plan before implementing** (nested `#plan` → approval gate each); explicit `model:` overrides size routing (`@xlarge` alias exists) | lead verified `sase/memory/sase_sizes.md` |
| Bob write safety | Every `bob` write takes the **shared vault lock**; record writes stage an **album-index edit with its own preimage guard**; album schema updates guard by fingerprint and replan; lock failures exit 1 | lead verified `bob-cli/docs/records.md` |
| `^replace-remote-machines` | In progress (`[*]`), three subtasks (feature-flag remote agents, notification takeover, tmux jump); **no remote feature flag exists yet** | gem quoted `sase.md:124-127`; cld checked `sase flag list` |
| `^tracks-subtracks` | Cancelled 2026-12-08; the 74th record is its replacement | grk, mus |

Don't trust two misleading counters: the task's work log says "26 of 73 highlighted"
(stale) and `bob ref show` summarizes "18 highlights · 18 comments" (wrong); the
Highlights block itself is authoritative (cdx caught both).

## Consolidated verdicts on the 18 commented records

Agreement across the five reports was high; the table marks where researchers split
and what this consolidation recommends. "Decision" means the fork must be reviewable
at approval time ([top-5 plan decisions](#the-five-plan-decisions), or an explicit
default in the phase body).

| # | Record | Bryan's comment (gist) | Consolidated verdict | Split? |
| --- | --- | --- | --- | --- |
| 1 | `sase_is_many_abstractions` | New parentless `abstractions` section after `what`; reparent `what`'s 9 children; claim becomes a transition record in `what` | **Add the section (schema envelope); reuse this record as the transition fold in `what`** (no new record; rewrite via PROPOSED CLAIM). Default host: `mayor_vs_cockpit` (the anchor that closes `what` in the spine); alt `sase_is_a_meta_harness` | **Decision** — 3/5 for the section (cdx, cld, gem; gem verified bob renders an empty parent natively as "all in subtracks"); grk/mus wanted no schema change, but no actual decision record forbids it and Bryan asked for it explicitly. Reuse-vs-mint-vs-cut is the real fork |
| 2 | `the_prompt_composer` | Keep, expand features, move to TUI, mention macro LSP | **Anchor in `tui`**; feature inventory + `sase lsp`/`sase-nvim` fold in here (not the plugin beat); PROPOSED CLAIM replaces the "maybe too much time?" shrug (keep that line as the beat's self-critique) | 4/5 anchor (grk alone said fold). Demotion option recorded: shrink into `why_a_tui` at dictation |
| 3 | `microsoft_ceo_…` | Take the Alt; find quotes | **Fold → `sase_is_a_meta_harness`** (`what`). Quotes found and consistent across all five — see [quote pack below](#facts-that-constrain-the-marking-notes) | Unanimous |
| 4 | `usage_limits_and_api_costs` | Fold into meta-harness, right? | **Fold → `sase_is_a_meta_harness`** (`what`), beside alias pools / auto-retry / installs. Drop or qualify "API costs": only token counts are stored; **no dollar costs render in the TUI** (cld verified `docs/reference/providers/usage.md`) | 4/5 with Bryan (grk alone kept the machine-bottleneck host). Agreement with Bryan ⇒ no plan decision; note grk's dissent in the phase body |
| 5 | `artifact_links` | Rewrite around what works; disclaim what's unused/broken/partial | **Anchor in `plan` (🎨 Artifacts), carrying `repos_vs_directories`**; claim from live evidence (52,334-row index; see [facts below](#facts-that-constrain-the-marking-notes)); recorded demotion option = fold into the worked example | **Decision** — 2 anchor (cdx, cld — the two deepest evidence audits) vs 3 fold with three different hosts. Anchor keeps the `plan` section alive and relieves the overloaded gate beat; cascades to #7 and section pruning |
| 6 | `bead_lifecycle` | No second post; fold wherever beads are discussed as disclaimer/future-work note | **Fold → `bob_task_events`** (`future`): Bryan's own Bob-Task-Events note names the missing lifecycle policy ("when/how beads result in agents being auto-launched"), and `plan_mode_is_a_gate` already carries 7 folds | Split 3 ways (gate: cdx, gem; bob_task_events: cld; future beat: grk). Phase-body default with gate as the stated alternative |
| 7 | `repos_vs_directories` | Important design decision; fold somewhere | **Fold → `artifact_links`** (`plan`) under the anchor default; falls back to `the_machine_is_the_bottleneck` beside `one_workspace_per_agent` if #5 is demoted. Claim must be rewritten **present-tense**: sidecar repos shipped; the old per-project storage toggle was *removed*; layout is chosen by the workspace provider, not per artifact type (gem verified) | Tied to the #5 decision |
| 8 | `monorepo_tools_are_trending` | Future Work or Conclusion; stress VCS-agnostic + early scaling | **Fold → `swes_only_build_factories_now`** (`close`), rewritten from market forecast to first-person lesson: agent-written code makes a solo project monorepo-scale fast (SASE's own receipts: ~17–19K commits, millions of LOC in under a year — re-measure before publishing), so build VCS-agnostic from day one | Split 4 ways; close-as-lesson (cld) matches Bryan's "conclusion" suggestion most directly. Alternatives (plugin anchor per gem; future-work fold per cdx) recorded in phase body |
| 9 | `everything_is_a_plugin` | Must cover plugin architecture + `sase-github` practically | **Anchor in `automation`** (~120–150 words). Must fix taxonomy: 13 pluggy entry-point groups; `sase-telegram` (CLI job scripts) and `sase-nvim` (editor files) are companion packages, **not** pluggy plugins; `sase-github` is the practical required install for PRs (`--with` replaces the plugin set — caveat); `decisions:plugin-commands` is the one-sentence mechanism. [Cascade](#cascades-into-uncommented-records): `five_layers_of_yaml` re-homes here (overrides its accepted Rec → must be reviewable) | Unanimous anchor |
| 10 | `mentors` | Mention somewhere with a major warning | **Fold → `ai_slop`** (`not_ready`): the warning *is* the content — fully built (~10K LOC), zero configured profiles, zero recorded runs, profiles deleted 2026-08-09; gem found Bryan's own vault note tying mentor noise to the Anthropic review-noise lesson | 3/5 ai_slop (cdx, cld, gem) vs plugin-beat (grk) / jobs (mus). Phase-body default; plugin-beat clause is the alternative if Bryan wants them presented as usable |
| 11 | `decks_cards_and_blocks` | Zoom through coolest Agents-tab features; Telegram not ideal; mobile app planned | **Fold → `why_a_tui`** (`tui`) as the Agents-tab tour (decks → cards → blocks drilldown, `z` folding, splits, hijack/fork); decks are presentation, not storage — rewrite away the wire-format framing. **Factual correction:** a dedicated mobile app is not merely planned — a Rust gateway (`sase_gateway`) + private Android MVP already exist (gem, cld verified) | 4/5 fold (mus allowed a third anchor). [Wording question for Bryan below](#open-questions-for-bryan) |
| 12 | `types_of_tokens` | Just cut, right? | **Cut.** Rides in the easy-notes phase (a dedicated xlarge phase would be waste) — a recorded deviation from "one phase per commented note" | Unanimous |
| 13 | `agent_archive` | Fold as recommended + restore disclaimer | **Fold → `agents_are_single_turn`** (`turn`). Sharpen, don't vaguen: cross-user import was **deliberately deleted** (`decisions:agents-sync-publish-only`) — remove "(including agents run by different users)"; Restore only un-dismisses, **Fork (`F`) continues**; local restore has documented failure modes (unreadable bundles, gc re-hiding, missing chat.md); apollo's revive-log shows 0 events, so attribute "many cases" to Bryan's experience unless reproduced | Unanimous; [disclaimer wording question for Bryan below](#open-questions-for-bryan) |
| 14 | `bob_task_events` | Very important future direction; swarms is the wrong host; maybe a Future Work anchor in the Conclusion? | **Promote `bob_task_events` itself to the anchor** (the "Future Work" beat), hosting `goals`, `files_not_tracked_by_a_vcs`, `bead_lifecycle`; default placement: stay in a now-lean `future` section (1 anchor + 3 folds) right before the close | **Decision** — all five rejected the swarms host; the fork is (a) mint a generic `future_work`/`whats_next` record (cdx, gem, mus) vs promote `bob_task_events` (cld), and (b) `future` vs `close` placement. Defaults: promote (a container record has no disputable claim — the exact "TOC glue" reason the abstractions record was faulted, and Bryan already rejected a roadmap beat on Dec 6) and `future` (keeps the Conclusion's 3-beat arc intact and sets up Out of Tokens) |
| 15 | `files_not_tracked_by_a_vcs` | Mention next to Bob Task Events | **Fold → `bob_task_events`** (`future`). Precision: explicit output snapshots (`sase artifact create`, launch-time `@file:` capture) already ship; the genuine gap is automatic **read-time** snapshotting of non-VCS inputs with access control | Unanimous co-location |
| 16 | `goals` | Maybe the same Future Work anchor? | **Fold → `bob_task_events`** (`future`). Frame honestly: the Rust goal ledger **shipped** 2026-09-28 (`decisions:goal-ledger`) and has **0 goals created**; host binding (`decisions:goals-host-binds`) is accepted but not wired end-to-end — the wish is binding agents to real (Obsidian) goals, not a second goal store | Unanimous host; shipped-vs-wish framing from cld/gem |
| 17 | `interfaces` | Thinking of dropping it — think hard first | **Cut, with mandatory salvage**: copy the one irreplaceable confession — the agent-CLI adapter layer was "built in haste... crucial and poorly thought out" — onto `sase_is_a_meta_harness` as its adapter-tax sentence (`decisions:adapters-normalize-harnesses` is that tax). The UX and plugin thirds are now covered by the TUI and plugin beats; the Managed-Agents aside fights the meta-harness thesis and Bryan already soured on it. Set section to `what` for bookkeeping | **Decision** — 3/5 cut-with-salvage (cld, gem, mus) vs keep-as-narrow-fold (cdx, grk). Both branches preserve the confession; the decision is only whether the record survives as a fold |
| 18 | `remote_machines` | Agree, but I'll finish `^replace-remote-machines` before the post | **Fold → `the_machine_is_the_bottleneck`** (`project`) **now**, with a `PROPOSED CLAIM (pending ^replace-remote-machines)` note describing the flagged-off reality (built `%dispatch` across apollo/athena/Mac; cross-machine fork/transcript/hijack/notification bugs are why it's being pulled; machines-as-a-pool stays the right model). Marking is a status write; only dictation wording waits on the task | Unanimous host; 3/5 mark-now (grk, gem, mus) vs gate the phase (cld). Mark-now wins: blocking the epic on product work recreates the pre-blog trap |

### Cascades into uncommented records

_Must stay reviewable._

Overriding an *accepted* (uncommented) Rec is also a disagreement under the task's
rules. Only two overrides survive consolidation, both argued by 2+ researchers:

- **`five_layers_of_yaml` → fold into `everything_is_a_plugin`** instead of
  `mayor_vs_cockpit` (cld, gem): its claim literally defines plugins-as-config, the
  plugin anchor didn't exist as an option on Dec 7, and the move unloads Mayor.
- **Carry lists come from fold notes, never from an anchor's stale 🤖 Rec "Carries"
  text** (cld; gem found the `out_of_tokens` / `memory_and_docs_are_the_same` host
  contradiction). Resolution: each record's own Rec (as amended) decides its host;
  the easy-notes phase cleans `out_of_tokens`'s host note.

Everything else in the 55 applies as written — including the ~20 accepted `Fix:`
notes (present-tense `agents_launch_agents` via LaunchApproval, `host_owned_completion`
hack→asset rewrite condition, "every command" → commands routed through the tool
runner, staged-handoff wording, SASE-paper disambiguation, etc.; gem's §"Audit of the
55" has the complete checklist the easy-notes phase should embed).

## Facts that constrain the marking notes

_Verified, with re-check tags._

These are the evidence nuggets the phases copy into record notes. Counts are
apollo-only, 2026-12-08, and **must be re-measured on publish day** — the epic records
them as dated notes, never as publishable prose.

- **Nadella quote pack (consensus across all five).** Source: *The Pragmatic
  Engineer*, "Software engineering after code becomes cheap with Satya Nadella,"
  2026-11-16 — already captured and finished in the vault
  (`ref/blogs/software_engineering_after_code_becomes_cheap_with_satya_nadella`).
  Best line (the "acid test," ~49:42–50:15): *"…you should be able to replace any
  model and still hill climb on an eval that's your private eval. If you can't do
  that… how are you a sovereign firm?"* Lock-in line (~43:23–43:54): *"if you really
  got your harness, your model, your memory and all coupled, how would you ever get
  out?"* Context-layer line (~46:18): *"Your memory and context is yours then."*
  Subtlety (cld): SASE does **not** own the harnesses — it wraps CLIs; what it keeps
  separate is context/memory/action space, which is exactly Nadella's list — quote
  that, and optionally admit SASE passes the swap half of the acid test and, without
  evals, fails the other (ties into the `evals` fold). Timestamps differ by a few
  seconds across reports because vault transcripts are ASR: **verify audio before
  publishing verbatim quotes**. Bonus (optional): critique-across-model-families
  (~16:43) for Research Swarms. The CNN/Fareed Zakaria quote (grk) may be used only
  after Bryan captures that source. Secondary: Dwarkesh 2025-11-12 "cable TV of
  agents" (cld).
- **Artifact links (for the anchor claim + disclaimer).** Works and is used: commit
  trailers → `implements`/`produced-by` projections (~13.6K), audited reads (~13.4K,
  `sase artifact read` is the most-used artifact command), plan→bead `implements`
  with complete recent coverage, manual `related` links. Unused/broken/partial:
  `launched` relation 0 rows; `prompt_prose` 0 rows and citation edges collapsing by
  month; research-lineage derivation still matches only `__a`/`__b` (bead `sase-15r`;
  cdx confirmed `_SWARM_SUFFIXES` in source); plan "Referenced By" tables stopped
  2026-09-10; ~2K queued outbox events; `sase artifact doctor` didn't finish; TUI
  link-follow actions essentially unused; epics `sase-yy`/`sase-w3` open. cld and gem
  differ slightly on row subcounts (e.g. 1,251 vs 1,236 plan→bead) — same-day drift;
  another reason numbers stay dated notes.
- **Mentors.** Built, documented, dormant: 0 profiles, 0 `MENTORS:` sections, 0
  recorded runs; Bryan deleted his profiles 2026-08-09; his own highlight on the
  Anthropic review-noise post says "This feels like the problem I was having with
  mentors."
- **Archive.** Publish-only by decision; restore = un-dismiss; fork = continue;
  documented local failure modes; docs contradict on revive purging
  (`agents-tab.md` vs `agent-statuses.md`) — flag, don't resolve, in this epic.
- **Goals.** Ledger shipped; 0 goals; binding un-wired.
- **Mobile.** `sase_gateway` (Rust, in sase-core) + private `sase-android` MVP exist;
  no store release, no iOS.
- **Usage.** Five providers' usage windows render in the TUI header/`sase usage`;
  no dollar costs anywhere.
- **Open privacy question (do NOT publish until resolved):** cld's delegated check
  suggests `@file` captures may land in the public `--agents` sidecar with no
  sensitive-path guard in `artifact_capture_policy.py`; publication of captured bytes
  was **not confirmed**. The [future-work phase](#phases) must verify or hedge; if
  confirmed, file a `bug` task bead via `/sase_new_task`.

## Epic shape

### Sizing

_Top decision._

The task says xlarge phases, but `sase_sizes.md` (lead-verified) makes literal
`xlarge` phases each author a nested plan behind an approval gate — ~10 sequential
human gates to run `bob records update`. Since an explicit `model:` beats
size-derived routing, the recommended default is **`size: medium` + `model: @xlarge`**
on every phase: identical frontier-model effort, direct execution, zero nested gates.
Because this deviates from Bryan's written instruction, it is
[plan decision #1](#the-five-plan-decisions), not a silent substitution. Consequence of
the default: phase workers implement directly, so every lower-tier fork below must
carry its default *in the epic body* (no nested plans will surface them).

### Serialization

_Settled by evidence._

Run the phases as a **strict serial `depends_on:` chain**. Lead-verified bob-cli
mechanics: every write takes the shared vault lock, record writes stage a shared
album-index edit with a preimage guard, schema updates guard by fingerprint, and lock
contention is an exit-1 failure, not a retry. All phases mutate the same `~/bob`
(vault git sync carries the result), so parallel phases buy minutes and risk
`stale_record`/lock failures and interleaved vault commits. grk's parallel wave is
the recorded alternative if wall-clock ever matters. Corollaries: phases mutate the
vault **only through `bob` CLI** (never raw edits), dry-run first, and only the final
phase runs `bob albums sync`.

### Conventions every phase follows

- **PROPOSED CLAIM, don't overwrite:** claim rewrites are dated
  `PROPOSED CLAIM: …` notes (the worked-example record set the precedent); only typo
  fixes edit `claim:` directly. The album promises "one claim per record, in my own
  voice" — gem's instruction to promote claims into `claim:` loses on this rule.
- **Fold note formula:** `📎 Fold → [[sase_blog_zettel/<host>|<Host>]] — to do <job>`;
  a fold's `section` moves to its host's section; the two intro folds
  (`inspired_by_the_sase_paper`, `swes_build_the_software_factory`) keep the existing
  intro-frame exception (no synthetic intro anchor).
- **No prose dictation:** nothing edits `sase_blog_contents.md` except the final
  phase's reconciliation notes. Counts go in as dated notes with
  `[VERIFY on publish]` tags.
- **No new album machinery** beyond the one `abstractions` choice Bryan requested
  (`decisions:corpus-before-mechanism` by analogy).

### Phases

_Serial; one per commented note unless host-related._

| # | Slug | Covers | Scope |
| --- | --- | --- | --- |
| 1 | `section-structure` | #1 | One `bob albums update` envelope: add `abstractions` root choice after `what` (description = the tour sentence), reparent the 9 children (`macros`, `the_agent_cli`, `memory`, `turn`, `gate`, `plan`, `project`, `automation`, `tui`), update `what`'s description; apply the transition-record decision to `sase_is_many_abstractions`. Preview with `-d`, review, apply |
| 2 | `easy-notes` | #12 + 55 agreed + 74th record | Apply every uncommented Rec (status, host note, section move) per the appendix tables in `__grk`/`__cdx`; record the accepted Fix notes as PROPOSED CLAIMs; mark `example_bob_project_cancellation_fix` **anchor** (`how_i_use_sase`; keep its numbers — 35 stalled tasks, 7 hours, 5 defects — only after reading its cited evidence); cut `types_of_tokens`; clean `out_of_tokens`'s stale carry note; **hold `five_layers_of_yaml` for phase 6** |
| 3 | `meta-harness` | #3, #4, #17 | Nadella fold with quotes/timestamps/URLs on the record; `usage_limits` fold (drop dollar-cost claim); apply the `interfaces` decision and write the adapter-tax salvage note onto `sase_is_a_meta_harness` |
| 4 | `tui` | #2, #11 | Composer anchor (feature inventory + LSP + demotion option); Agents-tab tour fold with decks-are-presentation reframe; Telegram/mobile wording per Bryan's answer (default: private Android MVP exists) |
| 5 | `artifacts` | #5, #7 | Apply the artifact-links decision; record the works/broken inventory as dated notes; rewrite `repos_vs_directories` present-tense |
| 6 | `plugins` | #9, #10 + cascade | Plugin anchor with corrected taxonomy + `sase-github` install callout; mentors fold → `ai_slop` with zero-use receipts (alternative in body); `five_layers_of_yaml` re-home (override note) |
| 7 | `future-work` | #14, #15, #16, #6, #8 | Promote `bob_task_events` to anchor per decision; fold `goals`, `files_not_tracked_by_a_vcs`, `bead_lifecycle` into it with shipped-vs-missing framing; monorepo fold → `swes_only_build_factories_now` with the rewritten lesson claim; resolve or hedge the `@file` privacy question (bug bead if confirmed) |
| 8 | `agent-archive` | #13 | Fold with the sharpened publish-only/restore disclaimer; name only failure modes Bryan confirms or docs document |
| 9 | `remote-machines` | #18 | Fold now; `PROPOSED CLAIM (pending ^replace-remote-machines)` + `[VERIFY on publish]` note |
| 10 | `integration` | album-wide | `choice.remove` emptied choices (`the_agent_cli`; `plan` too only if #5 demoted); reconcile carries from fold notes; one `bob albums sync`; `bob records check` / `bob albums check` clean; verify 0 `seed`, 0 `later`, every fold names an anchor-status host or the intro exception, fold/host sections agree, no fold chains; read `tracks/status/anchor.md` top-to-bottom as the whole-essay test; report anchor/word counts against the ~4,500–6,000-word budget with the recorded demotion options (`why_a_tui`, composer, `artifact_links`) |

### The five plan decisions

_The five plan `decisions:` (cap verified)._

1. **`phase-sizing`** — default `medium_with_xlarge_model`; alternative
   `literal_xlarge` (each phase plans behind its own gate, honoring the task's letter).
2. **`abstractions-transition`** — default `reuse_record_as_fold` (keep
   `sase_is_many_abstractions` as the bridge fold in `what`, host
   `mayor_vs_cockpit`); alternatives `mint_new_record` (Bryan's literal note; cut the
   old one and repair inbound refs) and `cut_with_spine_bridge` (gem's default; the
   bridge lives only in the section description + spine).
3. **`artifact-links-weight`** — default `anchor_in_plan` (carries
   `repos_vs_directories`; demotion option recorded); alternative `fold`
   (host `host_owned_completion` or `the_machine_is_the_bottleneck`; `plan` section
   is then pruned and repos_vs_directories re-homes to the machine beat).
4. **`future-work-shape`** — default `promote_bob_task_events` in a lean `future`
   section; alternatives `mint_whats_next_record` and/or `place_in_close`.
5. **`interfaces-disposition`** — default `cut_with_adapter_salvage`; alternative
   `fold_narrowed` (keep the record as a one-sentence adapter-tax fold). Either
   branch must land the confession on the meta-harness record.

Lower-tier forks (five-layers re-home, bead-lifecycle host, monorepo host, mentors
host, decks weight, types-of-tokens riding in easy-notes, mark-remote-now) are stated
as defaults with alternatives in the relevant phase descriptions, since the
[sizing default](#sizing) removes nested plans. All of them are flagged
`(overrides accepted Rec)` or `(departs from Bryan's phrasing)` where true, so the
EpicApproval review sees them.

## What this epic must not do

- Draft or dictate article prose, or edit `## Draft` sections.
- Overwrite `claim:` fields except for typo fixes (PROPOSED CLAIM notes instead).
- Wait on `^replace-remote-machines`, `^put-date-calendar`, or any pre-blog rider.
- Reopen `^tracks-subtracks` or resurrect the old worked example.
- Mint new album fields or sections beyond the requested `abstractions` choice.
- Publish any dated count (bead backlogs, link rows, LOC, commit totals) — those are
  notes with `[VERIFY on publish]` tags; publish-day rechecks also cover remote
  replacement status, goal-binding rollout, mentor usage, and the quote audio.

## Open questions for Bryan

_Each with a recommended default._

1. **Archive disclaimer scope:** which restore failures have you actually hit?
   *Default:* name only the documented failure modes and attribute frequency to your
   experience ("restore still breaks on me"), no measured claim.
2. **Mobile wording:** say "private Android MVP exists" or just "planned"?
   *Default:* MVP exists (it's true and more interesting); one clause, no promises.
3. **Mentors placement:** AI-Slop exhibit (warning *is* the content) or plugin-beat
   clause (presented as usable)? *Default:* AI Slop.
4. **Remote timing:** mark the fold now with a pending claim, or block phase 9 on
   `^replace-remote-machines`? *Default:* mark now; dictation re-checks the task.
5. **Phase sizing:** accept `medium` + `@xlarge` in place of literal xlarge?
   *Default:* yes ([decision #1](#the-five-plan-decisions)).
6. **Launching project:** the epic runs from the `sase` project (where all blog
   coordination lives) even though its writes land in `~/bob` via bob CLI commits.
   *Default:* yes; phases state explicitly that committed vault updates are the
   deliverable.

None of these block proposing the epic; all have safe defaults the plan can carry.

## Scope and provenance

> **Research request:** Help complete the `^anchor-fold-cut` task in
> `~/bob/sase_blog_v1_draft.md` — "Finish marking records as anchor, fold, or cut!" —
> by critiquing Bryan's 18 commented annotations on
> `ref/notes/sase_blog_zettel_261208`, applying the 55 uncommented (agreed)
> recommendations, and shaping the epic that performs the marking.
>
> **Lead researcher consolidation** of five independent reports (`__cdx`, `__cld`,
> `__grk`, `__mus`, `__gem`, in this directory) plus the lead's own verification pass
> on apollo, 2026-12-08. Where this report is silent on a detail, the per-suffix
> reports carry the full evidence; this file is the single source of truth where they
> disagree.

Consolidated from `sase_blog_anchor_fold_cut_verdicts__{cdx,cld,grk,mus,gem}.md`
(this directory; each read via its registered artifact reference). Lead verification
on apollo 2026-12-08: `~/bob/sase_blog_v1_draft.md` (task text), highlight/comment/
record/seed counts in the vault, `sase/memory/sase_sizes.md` and `roster:decisions`
(audited reads), `docs/reference/work-units/plan-format.md` (five-decision cap,
callout syntax), and `bob-cli/docs/records.md` (vault lock, preimage/fingerprint
guards, records/albums update contracts) in the opened external `bob-cli` checkout.
Governing decisions cited by the swarm and relied on here:
`decisions:agents-sync-publish-only`, `decisions:adapters-normalize-harnesses`,
`decisions:goal-ledger`, `decisions:goals-host-binds`, `decisions:plugin-commands`,
`decisions:host-owned-completion`, `decisions:machine-link-writes-off-primary`,
`decisions:corpus-before-mechanism`, `decisions:size-alias-effort-ladder`.
No vault, album, or memory mutations were performed by this research turn.
