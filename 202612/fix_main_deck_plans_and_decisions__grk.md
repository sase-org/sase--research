# Show the plan and its decisions in the main deck while the planner is still writing

**Question.** `^fix-main-deck` asks to fix the Agents-tab main deck so plans and decisions are shown as quickly as possible. The only evidence on the bead is a screenshot of session `sase-20s` (`~/bob/img/20261219_100242.png`, 2026-12-19 10:02). Is that the right fix, and what should actually be built?

**Answer.** Yes, with a narrower contract than the bead text. The photographed deck is doing what it was built to do: it streams the prompt and the reply. The plan file and its Decision Sheet are invisible there until `sase plan propose` stamps a path onto the agent, and even then they wait on the detail-header worker. `sase plan validate` already computes the sheet the reviewer will see and prints it into the agent's own output. Persist that result next to `live_reply.md`, and paint it at the top of the Main deck's Context card with the same off-thread follow the reply already uses.

## What the screenshot is

The Agents tab is on session `sase-20s` (two turns, one of them `AGENT (plan)`). The identity header is collapsed, so it shows the chip rows and a three-line `RAW PROMPT` preview. The Main deck is in `SPREAD` with `Context` and `Reply`. The viewport under the deck title is `AGENT PROMPT`, then the planner's narrative. That narrative says the plan already passed revalidation and that the agent is about to submit it. There is no `PLAN` lane and no Decision Sheet in the viewport.

That is the bug. The work product exists on disk. The surface the user is looking at is still the diary.

## Why the deck cannot show it yet

A planner writes `sase_plan_<name>.md` in the workspace, validates it in a loop, and only then runs `sase plan propose` (`src/sase/macros/skills/sase_plan.md`). Propose is what archives the draft and records `plan_path` (`src/sase/main/plan_propose_handler.py`). The Main deck's `PLAN` lane resolves only from that association (`resolve_agent_plan_enrichment` in `src/sase/ace/tui/models/agent_associated_plan.py`). Until the stamp lands, the lane has nothing to render, so Context starts at `AGENT PROMPT`. That matches the screenshot exactly: validation has succeeded, propose has not happened, the deck is the prompt plus the reply.

The lane that would eventually appear is also late, and it is the wrong place to wait:

- First paint uses `immediate_detail_header_summary`, which forces only the `artifacts` lane ready. `plan-bead` stays unresolved, so the section holds a dim `resolving…` row until the debounced worker finishes (`_agent_display_header_summary_cache.py`, bead sase-l6.5).
- Detail panels debounce 150 ms (`DEFAULT_DEBOUNCE_S` in `src/sase/ace/tui/util/debounce.py`). The Agents tab in the screenshot refreshes on a 2 s tick, which is when a newly stamped `plan_path` can change `associated_plan_cache_key` and drop the cached summary.
- After a hit, `plan-bead` is fresh for 30 s (`_LANE_REFRESH_INTERVAL_SECONDS`). The key does not include the file's mtime. In-place edits to a plan the agent is still rewriting do not republish the lane. The 30 s cadence is deliberate: the perf note records header-summary work at about 570 ms mean when it revalidated every few seconds (`tui_perf.md` rule 10; comment in the cache module).
- Decisions are a second cache, filled only inside `build_associated_plan_summary`, off the render path. The render path calls `associated_plan_sheet_for`, which returns a miss and never stats or loads (`_agent_associated_plan_summary.py`). A miss draws the title, goal, and path and silently omits the sheet (`ResponsivePlanSection` in `_agent_plan_section.py`).
- `load_stamped_decisions` runs `validate_plan_file(..., mode="launch")` and returns `None` when that fails or when `plan` is missing (`plan_decision_handoff.py`). Launch validation is the wrong gate for a file the agent is still editing. `plan_file_metadata_from_content` uses the same launch mode, so a draft that is good enough to iterate on can produce neither phases nor decisions.
- Session roots that are native plan-chain roots do not pull a member's plan metadata onto themselves (`pull_plan_metadata_from_agent_session_members`). The photographed row is the session. The reply is already aggregated from the plan turn; the plan file is not.

`sase plan validate` is ahead of the deck. In an agent it already knows `artifacts_dir_from_env()`, runs decision host checks, builds the Decision Sheet, and prints `pending_decisions_text` to the agent's stdout (`plan_validate_handler.py`, `_print_decision_sheet` and `_apply_decision_host_checks`). That stdout becomes more reply text. The TUI has a follower for `live_reply.md` and no follower for this sheet.

## Critique of the bead as a plan

The instinct is right. During a planning turn the main deck's first viewport should be the plan and the choices the reviewer will have to make. The reply is evidence of work; it is not the work.

The bead text is not implementable as written.

- "Plans" and "decisions" are overloaded. In this screenshot they mean the authored plan file and its `decisions:` frontmatter (the Decision Sheet). They do not mean memory-web decision strands, spread-mode layout decisions (`_panel_spread_decisions.py`), or gate-option cards.
- "As quickly as possible" has no budget. Taken literally it fights `tui_perf.md`: no stat or glob on a render or key path (rules 8 and 11), no slow work on the Textual pump (rules 1 and 2), no new refresh path (rule 5), and no tighter global poll (rule 10). The 30 s lane TTL exists because the previous blanket cadence was too expensive. A fix that lowers it for every agent will bring that cost back.
- The screenshot does not show a slow `PLAN` lane. It shows a lane that has not started, because the file is not associated yet. Speeding up enrichment, lowering the debounce, or defaulting the fold will not change this frame.
- Adding a Plan card and making it the preferred card would hide the reply the user is also reading. Spread mode already top-aligns Context. The prompt is what occupies that top, and the header already previews it.

## Requirements to change

These replace the bead sentence. Each one is a change from the literal reading.

1. **Trigger on validate, not on propose and not on a workspace scan.** A successful `sase plan validate` inside an agent publishes the draft. Do not glob the workspace for `sase_plan_*.md`. Stale drafts and a directory walk are how a render-path glob previously froze the TUI. The file name is agent-chosen; validate is the command that already has the path and the artifact directory.
2. **"As quickly as possible" means the live-reply budget, selection-scoped.** On the artifact-change notification, paint on the next pump turn. Otherwise a stat probe about once a second, with updates at least 0.3 s apart, off-thread, paused while navigating or while the composer is open. Same shape as `LiveReplyFollowMixin` (`_LIVE_REPLY_THROTTLE_SECONDS = 0.3`, probe ~1 s, `on_live_reply_artifact_change`). No UI-thread I/O. No change to the 30 s `plan-bead` TTL for settled rows.
3. **Decisions mean the Decision Sheet only.** Render with the existing `pending_decisions_text` / `accepted_decisions_text`. Do not build a second card renderer and do not call `build_definitions` again from the TUI on every save. Validate already did that work.
4. **A failing or partial validate still publishes a draft marker.** Path, tier if parsed, title and goal if parsed, and the diagnostic summary. Launch-mode failure must not blank the lane. Today both the sheet loader and the metadata loader treat launch failure as "show nothing useful."
5. **Do not steal scroll or the preferred card.** Background reply updates already preserve the reader's position. The plan block does the same. First appearance inserts a region at the top of Context; it does not call `G`, does not switch the preferred card to a new Plan card, and does not rebuild the rest of the document.
6. **One plan, not two.** After propose, the archived path wins. The live block and the existing `PLAN` lane must name the same file. Drop the draft pointer once the association cache key carries that path, so a settled session does not keep a second copy above the prompt.
7. **Phases stay out of the first viewport.** The header row (tier, title, goal, path, draft vs ready) plus the Decision Sheet is the fast view. The phase roadmap stays in the existing lane body. An epic's phases are what make a plan taller than the viewport; they are not what the screenshot is missing.
8. **Header chip is extra, not the fix.** A dim `plan · N decisions` chip on the always-visible identity header helps when the user is tailed on the reply. The bead says main deck. The deck block is the requirement. The chip is optional and should use facts already in memory after the follow, never its own stat.

Out of scope: streaming every file the agent writes, changing spread-vs-paged thresholds (`spread_max_screens` is 1.5), moving plan parsing into `sase-core`, and lowering enrichment TTLs globally.

## Rejected approaches

| Approach | Why it loses |
| --- | --- |
| Refresh `plan-bead` faster, or put it on the immediate paint | The photographed agent has no `plan_path` yet. A faster worker resolves nothing. Putting launch-mode `validate_plan_file` on the first paint also violates the zero-I/O immediate path. |
| Glob `sase_plan_*.md` in the workspace and follow the newest | Ambiguous, stale, and the kind of unbounded scan rule 8 forbids even off the render path if it runs per selection with no pointer. |
| New preferred Plan card | Hides Reply, changes spread/paged for every planner, and still needs a path. The existing Context card already top-aligns. |
| Unfold or reorder only | Session scale already clamps the default fold up to `EXPANDED` (`AGENT_SESSION_FOLD_SCALE`). Order is already `PLAN` then the prompt (`CONTEXT_LANE_ORDER`, prompt appended after the header in `_update_agent_session_display`). The lane is absent, not collapsed. |
| Re-parse with `load_stamped_decisions` on each reply tick | Second full launch validation, and `build_definitions` walks host memory facts. Validate just did both. Persist the sheet; do not recompute it in the TUI. |
| Jump the viewport to the plan when it appears | Breaks the rule that background updates keep the reader's place. A user tailed on the reply gets a header chip, not a scroll steal. |

## Recommended design

**Publish from validate.** When `sase plan validate` runs in agent context, write one small JSON file in the artifact directory it already resolves (`artifacts_dir_from_env()`, the same directory `live_reply.md` uses). Suggested name: `live_plan.json`. Contents: draft path, mtime and size, tier, `ok`, a short diagnostic list, and the Decision Sheet envelope `_decision_json_envelope` already builds (`sheet`, not a second schema). On host-check failure, still write the file with `ok: false` and whatever title, goal, and decision ids parsed before `plan` was cleared. On success, `ok: true` and the sheet that `_print_decision_sheet` just rendered. This is one extra write on a command the planner already runs in a loop. It does not change the skill's steps.

**Follow it like the reply.** On the selected session, resolve the current in-flight turn the way `_selected_live_reply_agent` does, and watch that turn's `live_plan.json` plus the draft path it names. Stat both off-thread. When the signature changes, read the JSON (do not revalidate the plan in the TUI) and replace a single marked region at the top of the Context card. Coalesce with the reply follower's pending/running flags. Cancel on selection change, tab leave, hint mode, and attempt pin, same as the reply follow. A quiet selected row that is not a planner does not stat a plan file.

**Paint a draft block, then hand off.** The region is a compact `PLAN` block ahead of `AGENT PROMPT`: tier chip, `draft` until propose, title, goal, path, then the sheet through `pending_decisions_text`. Diagnostics are one dim line, not a second document. When the agent's `plan_path` / archive association appears, the existing enrichment lane renders that canonical file and this region is removed so the sheet is not duplicated. Settled agents keep today's worker, caches, and 30 s TTL.

**Keep the parse where it is.** Title, goal, tier, and the sheet are already produced by `sase plan validate` and by `sase.sdd` display helpers. The TUI change is a follower and a region, which is presentation. The publish step belongs next to the validate handler that already has the artifact directory. No new Rust domain: a CLI and the TUI sharing this file is the same split plan display already uses (`plan_show_render.py` shares the lane with the TUI). `decisions:goal-ledger` does not apply; a plan's `goal:` line is not a goal record.

## What to measure

Before and after, on a planner session, with `SASE_TUI_TRACE=1`:

- Time from a successful `sase plan validate` (artifact mtime of `live_plan.json`) to the Context region containing the decision ids. Target: the next live-reply-style update, inside about one second, with no `widget.prompt_panel.build_detail_header_summary` required.
- Confirm the UI thread does not stat or read the plan. The follow span should sit off-thread the way `live_reply` does. A stall in `~/.sase/logs/tui_stalls.jsonl` during the follow fails the change.
- A second validate that only edits a decision label updates the region and does not move the reply's scroll offset.
- After propose, one `PLAN` lane, one path, no leftover draft block.
- An idle Agents tick still reports no plan-file opens (`tui_perf.md` rule 14). The follow runs only while that planner row is selected.

## Verdict

Build the live draft block. The bead is a good idea aimed at the right surface and the wrong mechanism. The main deck is slow to show plans because it does not know the file exists, not because the `PLAN` lane's cache is a few hundred milliseconds late. Validate already has the path, the artifact directory, and the Decision Sheet. Write them down, and let the deck follow that one file the way it already follows the reply.
