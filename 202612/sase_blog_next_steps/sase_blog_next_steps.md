# SASE essay next steps: from a triaged album to a January 12 launch

> **Research query:** Review all of the previous work done on the
> `~/bob/sase_blog_zettel.md` album to prepare for the upcoming blog post, and write a
> concise, step-by-step guide to the recommended next steps that push this blog post
> forward.

![Timeline from today (Dec 9) to launch: you dictate sittings 1–4 Dec 10–13, hold a whole-read checkpoint Dec 14, dictate sittings 5–9 plus the intro Dec 15–19, then rewrite Dec 20–22; agents rebuild the spine Dec 9–10, fact-check Dec 20–23, and rehearse Jan 4–8; the holiday trough Dec 24–Jan 3 is rest; launch on Hacker News Tue Jan 12 with repost slots Jan 17–18](timeline.png)

*The whole plan on one calendar. You write in two bursts around a checkpoint. Agents
work before and after you but never write prose. The holidays are for rest. Launch is
Tuesday, January 12.*

## Bottom line

- **Collecting and sorting are finished; writing hasn't started.** All 74 zettels are
  triaged: 20 anchors, 51 folds, 3 cuts, and 0 seeds. Each fold has a named host anchor.
  But the article itself, `sase_blog_contents.md`, still holds only ~620 words and 17
  `TODO`s. The bottleneck is now your voice, not research or tooling.
- **The publishing pipeline is ready.** `just blog-preview`, `blog-publish`, and
  `blog-verify-live` exist (from the `sase_sh_publish_runway` epic). A dry run on
  today's article reports **24 publish blockers**, which is the meter that has to reach 0.
- **Commit to January 12 today, and skip the December 15–16 early exit.** That exit
  needed a finished, read-through draft plus the intro by Sunday, Dec 13. With 0 of 20
  anchors written, it isn't realistic, and the launch-window research rates the date
  choice only about 2/10 in impact anyway.
- **The next 10 days are ten dictation sittings, one a day**, ordered by energy rather
  than outline order, with one checkpoint after the fourth. Agents do the
  bookkeeping on either side of them.

## Where you are

| Stage | Status | Evidence |
| --- | --- | --- |
| Capture claims (album) | ✅ Done; freeze it | 74 records, one claim each |
| Triage (anchor / fold / cut) | ✅ Done Dec 9 | 20 ⚓ · 51 📎 · 3 ✂️ · 0 🌱; carry lists linked today |
| Publish tooling on sase.sh | ✅ Done | July post retired; fail-closed converter + `just blog-*` recipes |
| Spine matches the album | ❌ Stale | 26 links under the wrong heading, 7 live records missing, no TUI heading |
| Prose dictated | ❌ 0 of 20 anchors | 0 records `placed` |
| Intro | ❌ Blocked on draft | `sase_blog#^intro-v1` |
| Launch gate and channel copy | ❌ Not started | `sase_pre_blog` has 20 blocked tasks; `sase_blog_launch` has 10 |
| Analytics | ⚠️ In progress | `mkdocs.yml` still has `token: ""` |

## The eight steps

### Step 1: Lock the date and clear the board (today, ~20 min)

- Put **Tue Jan 12, 2027, 9–11 am ET** on the calendar, with Jan 13–14 as fallbacks.
  That closes `^put-date-calendar`. Turn down the Dec 15–16 early exit now so it stops
  pulling at you.
- Close the tasks that triage already answered:
  - `^one-bob-e2e-feature` is done: the `example_bob_project_cancellation_fix` anchor
    is that feature.
  - `^managed-agent-record`: cancel it. The verdicts dropped the Managed-Agents aside
    because it fights the meta-harness thesis, and your own work log doubts it.
- Keep `^projects-in-memory-sect`, but move it into the essay plan: add a dated note on
  `glossary_and_decisions_memory_webs` so it shows up during sitting 5.
- Finish `^enable-cloudflare-analytics` (paste the token). Without it, there's no way
  to tell whether the launch worked.
- **Freeze the album.** New ideas go in as dated notes on existing cards, never as new
  records.

### Step 2: Have an agent rebuild the spine (today or tomorrow, you review for ~10 min)

The spine is the page you will dictate into, and right now it doesn't match the triage.
Nearly half of the live records (**33 of 71**) are either missing or filed under the
wrong heading. For example, `mentors` sits under Plugins while its host is AI Slop, and
the spine still has a "1.2 Agent CLIs" heading for a section the album removed. Give an
agent this bounded, prose-free job:

1. One heading per album section, with "How I use SASE" moved to right after "What is
   SASE?" (concrete before abstract, as `sase_blog_from_album_to_v1` recommended).
2. Under each heading, list each anchor's `→` link with its folds indented beneath it,
   in carry order. Remove the two cut links and add the seven missing records.
3. Add `title:` and `slug:` frontmatter, and convert the `[1]`/`[a]`/`[b]` markers to
   `[^1]` footnotes.
4. Leave your existing intro prose exactly as it is.

**Done when:** every live record appears exactly once, under its host's heading, and
`just blog-preview` reports only `TODO` blockers.

### Step 3: Dictate sittings 1–4, the personal sections first (Dec 10–13)

Use one sitting per day, capped at 1–2 🍅. Open the spine at the section with its track
page (`sase_blog_zettel/tracks/section/<sec>.md`) beside it as a teleprompter.

- **Each anchor gets four parts:** the lived pain, the SASE answer, one concrete
  episode or screenshot, and one honest trade-off.
- **Each fold gets 1–3 sentences** woven into its host anchor.
- Don't stop to look anything up. Drop a `[VERIFY: …]` tag and keep going.
- Close the sitting by marking the covered cards `placed`.

![Stacked bar chart of the ten sittings showing anchors and folds per sitting with word estimates; sitting 6 (Turns + Gates) is heaviest with 2 anchors and 13 folds, about 920 words](sitting_load.png)

*If every beat comes in at midpoint length, the draft lands near 6,000 words, the top of
the 4,500–6,000 target. So aim nearer 150 words per anchor. Sitting 6 is the one most
likely to need splitting.*

| # | Date | Section | Anchors | Prep (≤5 min) |
| --- | --- | --- | --- | --- |
| 1 | Thu Dec 10 | 🏁 Conclusion | `tree_shaker_not_a_jelly_maker`, `swes_only_build_factories_now`, `out_of_tokens` | List the `type:poll` questions you'll ask |
| 2 | Fri Dec 11 | 🛑 Not ready | `sase_is_too_complex`, `ai_slop` | Your four slop categories (`sase_blog.md` notes); add the "unaudited prototype" sentence |
| 3 | Sat Dec 12 | 🧱 What is SASE? | `sase_is_a_meta_harness`, `mayor_vs_cockpit` | Skim *Beyond the Agent Harness*; the Nadella quote pack is already on the zettel |
| 4 | Sun Dec 13 | 🔍 How I use SASE | `example_bob_project_cancellation_fix`, `research_swarms` | Real timings and warts; **no speedup claims** (METR) |

### Step 4: Run the whole-read checkpoint (Mon Dec 14, ~30 min)

Read everything you've written plus `tracks/status/anchor.md` from top to bottom, and
get word counts from `bob prose outline`. This is the **one planned moment** to change
verdicts:

- If you're over budget, demote an anchor to a fold. The candidates are already on
  record: `why_a_tui`, `the_prompt_composer`, and `artifact_links`.
- Settle the final number of headings. Expect 8–10.

### Step 5: Dictate sittings 5–9, the abstractions tour and Future Work (Dec 15–19)

| # | Date | Section | Anchors | Watch for |
| --- | --- | --- | --- | --- |
| 5 | Tue Dec 15 | 📜 Prompts + 🧠 Memory | `agent_control_flow`, `glossary_and_decisions_memory_webs` | The `%wait` and alternation screenshots; the `+foo` projects note and the Interoperable Context link |
| 6 | Wed Dec 16 | 🔁 Turns + 🚦 Gates | `agents_are_single_turn`, `plan_mode_is_a_gate` | 13 folds; split into two sittings if it runs past 2 🍅 |
| 7 | Thu Dec 17 | 🧰 Workbench + 🎨 Artifacts | `host_owned_completion`, `the_machine_is_the_bottleneck`, `artifact_links` | Remote-machines wording depends on `^replace-remote-machines`, so tag it `[VERIFY]` |
| 8 | Fri Dec 18 | ⚙️ Plugins + 🎮 TUI | `everything_is_a_plugin`, `why_a_tui`, `the_prompt_composer` | Reuse existing TUI screenshots; say "a private Android MVP exists" |
| 9 | Sat Dec 19 | 🔮 Future Work | `bob_task_events` | Frame goals as shipped but unwired, and hedge the `@file` privacy question |

### Step 6: Write the intro last, then read the whole draft aloud (Dec 19–22)

- **Intro (sitting 10):** follow `^intro-v1`: the pride paragraph (already drafted), a
  stats caveat, a promise sentence, and a Getting Started link. Also decide between
  "why" and "that" for leaving Google, and give the full provider list.
  - Fill footnotes 1 and 2: the name clash and pronunciation, and the Omnigent link.
  - Fold in `inspired_by_the_sase_paper` and `swes_build_the_software_factory`.
  - Skim the SASE paper's appendix first.
- **Rewrite pass:** read the whole draft aloud, then write a reverse outline (one
  sentence per paragraph) and cut repetition. Cut tour material before personal
  material.
- **v1 is done when** no card is still `anchor` or `fold`, and your read-aloud pass is
  finished.

### Step 7: Agents fact-check and clear the launch gate (Dec 20–23, then Jan 4–8)

Agents check facts and mechanics. They never write sentences.

- **Fact-check lane:**
  - Resolve every `[VERIFY]` tag in the article.
  - Check terminology against HEAD: Macros (not xprompts), Patches (not ChangeSpec),
    and staged handoffs.
  - Check the Nadella quotes against the audio.
  - Confirm or hedge the `@file` privacy question, and file a bug bead if it's real.
  - Run one reader-panel critique that only flags problems and rewrites nothing.
- **Slim the launch gate:** split `sase_pre_blog`'s 20 tasks into riders and post-launch
  work. A task blocks launch only if it changes a sentence a reader will rely on.
  - Riders: the security sanity check, a working install path, the `type:poll` issues,
    analytics, and a strict build.
  - Everything else (pi/hermes providers, the docs redesign, evals, ETAs) moves after
    launch.
- **Meter:** keep running `just blog-preview ~/bob/sase_blog_contents.md` until it
  reports **0 blockers** (24 today). Re-derive the stats in footnote `[b]` on publish
  day.

### Step 8: Rehearse, then launch (Jan 4–18)

- **Week of Jan 4, dress rehearsal:**
  - Run `just blog-publish` and diff the result against the vault, then read the
    preview on your phone.
  - Draft 3–5 plain titles (≤80 characters), the first HN comment, and the
    LinkedIn/X/Reddit/email copy.
  - Add a GitHub social preview and topics, and put an email address in your HN
    profile.
- **Tue Jan 12:**
  - At 8 am ET, scan the HN front page. If a major model launch dominates it, slip
    24 hours.
  - At 9–11 am ET, submit a regular link (not Show HN), post your first comment, and
    stay in the thread for 3–4 hours.
  - Post LinkedIn and X/Bluesky the same day, then run `just blog-verify-live`.
- **Days 1–3:**
  - Fix anything HN found confusing.
  - Post to Reddit, avoiding r/programming and r/opensource.
  - Email the paper authors (not before Jan 12).
- **If it stalls,** repost on Sun Jan 17 or Mon Jan 18. Never delete and repost.

## Guardrails

- **No new zettels or capture swarms.** The album is frozen
  (`decisions:corpus-before-mechanism` in spirit).
- **Agents never draft prose.** The July ghost-draft is the cautionary tale.
- **After a sitting, edit the spine, never the zettel.** `placed` means the article
  owns the wording.
- **Don't gate on product work.** That includes `sase_pre_blog` extras and
  `^replace-remote-machines`. The essay's thesis is "not ready; steal the ideas".
- **Don't revisit verdicts mid-sitting.** Step 4 is the only planned place to change
  them.
- **Never launch Dec 24–Jan 3.**

## Decisions still open

These are listed with recommended defaults, and none of them blocks sitting 1.

| Decision | Default | Where it lands |
| --- | --- | --- |
| Take the Dec 15–16 early exit? | No; commit to Jan 12 | Step 1 |
| Put "How I use SASE" right after "What is SASE?" | Yes | Step 2 |
| Mobile wording | "A private Android MVP exists" | Sitting 8 |
| Mentors framing | Exhibit in AI Slop, not a usable feature | Sitting 2 |
| Agent-archive disclaimer | Name only documented failure modes | Sitting 6 |

## Sources

Research reports (all `research:` refs in this repo):

- `202612/sase_blog_anchor_fold_cut_verdicts/sase_blog_anchor_fold_cut_verdicts.md`:
  triage verdicts, the fact pack, demotion options, and open questions.
- `202612/winter_launch_window/winter_launch_window.md`: the Jan 12 date, the Dec 13
  go/no-go, the ~2/10 timing impact, and launch-morning rules.
- `202612/sase_sh_publish_runway/sase_sh_publish_runway.md`: the converter, publish
  recipes, channel tiers, and the slim launch gate.
- `202612/sase_blog_anchor_fold_playbook/sase_blog_anchor_fold_playbook.md`: what
  anchors and folds require, and the checkpoint and its pitfalls.
- `202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`: dictation by
  section, energy order, the rewrite pass, the agent lane, and essay structure.
- `202612/how_i_use_sase_epic_pick/how_i_use_sase_epic_pick.md`: the bob-cli
  worked-example pick.
- `202612/sase_speedup_claims_and_metr/sase_speedup_claims_and_metr.md`: the
  no-speedup-claims rule.

Vault and repo state, checked 2026-12-09:

- `~/bob/sase_blog_zettel.md` and its 74 record files: status, section, and carry
  counts.
- The spine: `sase_blog_contents.md`, plus the links-vs-album comparison.
- Task notes: `sase_blog.md`, `sase_blog_v1_draft.md`, `sase_blog_launch.md`, and
  `sase_pre_blog.md`.
- The dry run `tools/blog_import convert … --mode publish` (24 blockers, nothing
  written), and `mkdocs.yml:470` (empty analytics token).

The charts were rendered with matplotlib 3.11.2 using a validated categorical palette.
A Mermaid roadmap figure was also tried and then dropped: after two revisions it still
fit below the PDF floor, and the timeline already carries its content.
