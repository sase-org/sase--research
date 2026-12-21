# Fix `toobig_split`: unstick the chain, then stop queueing the FYI band

**Question.** The Bob task `^fix-toobig-split` says the `toobig_split` routine is not working the way it used to, because too many files are too big. What should actually change?

**Answer.** The scanner and the split prompt still work. At 07:12 today the job found 61 files and launched clan `toobig-bh`. Five of those splits are already on `master` and under 700 lines. The chain then stopped. A launch-admission coordinator is still alive, mapped to a deleted `sase_core_rs` library, and has written no journal entry since unit 7 launched. Recovery refuses to replace it, and the `toobig-` clan guard refuses to scan again. That is the same shape as 15–20 December, when one clan inhibited the job for days while the tree went from zero files over 700 lines to dozens.

Splitting all 56 files that are over 700 lines is the wrong finish line. None of them fail the CI hard limit of 1,000. Seventeen are in the warning band (851–1,000). Thirty-nine are FYI (701–850), and 36 of the 56 are tests. A sequential agent chain cannot drain that set, and it should not try in one batch.

## What the task is

`~/bob/sase.md` task `^fix-toobig-split` (created 2026-12-21 10:45, status in progress) is one sentence plus a clip:

> It clearly doesn't seem to be working appropriately or at least not the way it used to, since we have so many files that are too big.

The closed chore `^toobig-routine-working` ("Make sure toobig routine is working!") was closed at 10:45 the same morning and extended by this fix. There is no design, no threshold, and no success check in the task. The implied plan is "make the routine split the big files again." That plan is half right. The routine is the right owner. "Split every file over 700 lines, the way the current job is written" is not.

## How the routine is built

On athena, `~/.config/sase/sase_athena.yml` (chezmoi `home/dot_config/sase/sase_athena.yml`) puts job `toobig_split` on routine `run_every`:

- The routine ticks every 60 seconds.
- The job runs every 60 minutes, for project `sase` only.
- It scans `src` and `tests` at limits `1000`, `850`, and `700`.
- `inhibit_if.agent_clan.name_prefix: toobig-` blocks a new scan while any `toobig-` clan exists.
- The script is `bugyi_chop_toobig_split` from `bbugyi200/bugyi-chops` (`src/bugyi_chops/toobig_split.py`, commit `5828753` on `master`).

`just _lint-toobig` uses the same three numbers. In `toobig` they are the hard limit, the warning limit, and the info limit. CI runs `just lint`, which includes this gate. `just check` and `just check-full` deliberately skip it: agents can rarely fix a line-count failure inside the turn that created it, so the routine owns the split (`decisions:check-full-is-explicit`, `docs/contribute/development.md`).

The script shells out to `toobig --files-only`, keeps every path the scanner prints, and proposes one agent per path. Each proposal is:

- a `%if` bash predicate that admits the agent only if the file still has at least `min(limits)` lines (700)
- `%auto #split_file:<path>`
- model `@medium`
- clan template `toobig-@`
- `wait_on` the previous proposal, so the clan is a single chain

Proposal order is scanner order, not size order. The clan summary sorts by size for display. The chain does not.

`#split_file` (`src/sase/macros/split_file.md`) tells the agent to split one file to 500 lines or fewer, preserve the public import path, avoid exporting `_private` names, then run `just _lint-symvision`, `just _lint-mypy`, `just _lint-toobig`, and `sase tool run check`.

The rendered prompt also carries `%queue(capacity=5)`. That is how many of these agents may sit in the runner queue. It does not run five splits at once. The `%wait` edges still serialize them.

The admission planner that advances that chain lives in `sase_core_rs` (`decisions:rust-core-required`). Each split is one provider turn (`decisions:single-turn-agents`). A 61-file queue is 61 turns, plus a check per turn, one after another.

## What the tree looks like now

Scanned on the primary checkout the job uses, `/home/bryan/projects/github/sase-org/sase`, at `master` tracking `origin/master`, with that checkout's `.venv/bin/toobig` and the same arguments as the job (`--files-only src|tests 1000 850 700`):

| Band | Meaning | src | tests | Total |
| --- | --- | ---: | ---: | ---: |
| over 1,000 | CI hard failure | 0 | 0 | 0 |
| 851–1,000 | warning | 4 | 13 | 17 |
| 701–850 | FYI | 16 | 23 | 39 |
| Total at or over 700 | what the job queues | 20 | 36 | 56 |

The four src files in the warning band are:

- `src/sase/ace/tui/modals/statistics_pane_rendering.py` — 965
- `src/sase/core/snipstop_facade.py` — 918
- `src/sase/bead/work_sase_block.py` — 871
- `src/sase/agents_sync/publication_planning.py` — 865

CI is green for this gate. "Too big" here means "over the info floor the job treats as a split," not "the lint job is red."

## What the job did today

Run `20261221T071255_464399` (`run_every` / `toobig_split[sase]`), started 2026-12-21 07:12:55 -05:00, status `launched`:

- summary `toobig_split: trees=2 files=61 proposals=61`
- typed bundle `axe-chop-20261221T071255_464399`
- clan `toobig-bh`
- pending batch still `open`: 7 members `launched`, 54 `pending`

The seven launched members, and the line count of each file on primary `master` now:

| # | Agent | Lines now |
| ---: | --- | ---: |
| 0 | `toobig-bh.prompt_bar_save_macro_snippets.0` | 38 |
| 1 | `toobig-bh.display_detail_render.0` | 20 |
| 2 | `toobig-bh.plan_approval_modal_view.0` | 21 |
| 3 | `toobig-bh.plugins_browser_rendering.0` | 25 |
| 4 | `toobig-bh.statistics_help_modal.0` | 177 |
| 5 | `toobig-bh.statistics_pane_rendering.0` | 965 |
| 6 | `toobig-bh.publication_replay_recovery_apply.0` | 733 |

All seven are `DONE (dismissed)`. The first five shrank under 700. The 07:30 commit `5a6cebd0d1` (`refactor(ace): split snippet save helpers into io, confirm, and save modules`) is one of those landings. The last two did not shrink the file. The admission journal agrees: units 2–6 record their predecessor as `completed`; unit 7 records unit 6 as `launch_error` / `failed`. Unit 6 is the 965-line statistics pane, which is also the largest file in the repo. It was sixth in scanner order, behind five smaller files that did get split.

Every one of the 54 still-pending files is still at or over 700 lines. The largest of them (964, 939, 933, 928, …) sit at source indexes 30–56. The chain will not reach them until the earlier files finish, and it will not rescan if any of those earlier files fail and stay big.

`sase agent list` at about 11:00 showed 40 running agents and no `toobig-` agent. Nothing in the clan is working.

## Why the chain stopped

The coordinator pid `3451766` has been up since 07:13:

```text
python -m sase.agent.launch_admission_coordinator
  /home/bryan/.sase/typed_launches/axe-chop-20261221T071255_464399
```

Its admission journal has 150 entries and stops at seq 150, unit 7 `launched`, mtime matching that launch (about 10:13). Fifty minutes later the line count was still 150. `py-spy` shows the main thread idle in `AdmissionEngine.run` at the `if not actions: self.sleep(...)` branch (`launch_admission_engine.py` line 147). Poll backoff caps at 1 second, so this is not a long sleep. Every second the process decides there is nothing to do.

A fresh replay against the same journal, with the `sase_core_rs` that is on disk now, disagrees. Unit 7 settles as `failed` (`find_named_agent` reports the agent done, outcome `dismissed`; there is no `done.json`). `next_admission_actions` returns one action: `check` unit 8. The live process does not take that action.

The process is not running the library that is on disk. Its maps show:

```text
.../sase_core_rs/sase_core_rs.abi3.so (deleted)
```

The file now at that path is 71 MB, written 2026-12-21 10:39. The routine log shows a code swap holding job starts at 10:36, a shutdown at 10:42, and `run_every` starting again at 10:43 (pid 2903868). The coordinator is a detached grandchild. The routine restart did not replace it. Recovery will not either. From 10:28 onward, and every minute after the restart, the log says:

> Chop batch recovery held for toobig_split[sase] run 20261221T071255_464399: batch already has a live owner or typed coordinator; recovery is waiting

`live_coordinator_pid` treats the pid as live: the process exists, and `started.json` still matches its identity. The routine then skips the job because recovery is holding it, and the clan guard would skip a new scan anyway. `run_every` status at 10:56: `last_tick_skipped: 1`, `last_tick_spawns: 0`.

The coordinator is also the parent of six zombie children, including unit 7's pid `2506461`. It never reaped them. A zombie is not why the journal froze — current `is_process_running` treats state `Z` as dead, and a name lookup already settles unit 7 — but it is the same coordinator failing to move on after the child exited.

So the 10:39 core swap and the stall interact:

1. The chain stopped advancing once unit 7 settled, while this process was still on the pre-swap core.
2. The swap replaced `sase_core_rs.abi3.so`. A new process plans the next unit. This process cannot see that plan.
3. Recovery's definition of "live" is "pid still running," so the stale planner keeps the batch forever.

That is a sase bug, in launch-admission recovery. It is not a bug in `bugyi_chop_toobig_split`'s scanner.

## This has happened before

Recent `toobig_split[sase]` runs:

| Run | When | Result |
| --- | --- | --- |
| `20261215T155924_900858` | Dec 15 15:59 | `no_op`, 0 files over the limits |
| `20261215T170648_203398` | Dec 15 17:06 | `failure`, stale running job process |
| `20261215T170748_682797` | Dec 15 17:07 | `action_failed`, 1 file, 1 launch |
| `20261215T180822_318599` | Dec 15 18:08 | skipped, inhibited by `toobig-bf.test_plan_validate.0` |
| `20261216T011704_168413` | Dec 16 01:17 | `action_failed`, 5 files, 4 launches. Dismissed bundles: one `FAILED`, then `WAITING` |
| `20261220T070119_505175` | Dec 20 07:01 | skipped, inhibited by `toobig-bg.test_plan_validate.0` |
| `20261221T071255_464399` | Dec 21 07:12 | the 61-file batch above |

On the afternoon of 15 December the primary tree had nothing over 700 lines. By the morning of 21 December the same scan found 61. For most of the days in between the job was inhibited by a `toobig-b*` clan whose visible member was `test_plan_validate.0`, an agent that is now also `DONE (dismissed)`. The guard does not mean "a split is running." It means "a clan name with this prefix still exists, or a batch for it is still open." A dismissed tail is enough to block the next hour, the next day, and the day after that.

The 16 December run is the other failure mode. The script succeeded (`files=5 proposals=5`) and typed admission launched one member, then the job was marked `action_failed` because later members were dismissed `FAILED` or `WAITING`. A failed split does not remove the file from the next scan. It only removes the file from this chain, and only if the chain is allowed to end.

## Critique of the implied plan

**Keeping a routine that launches `#split_file` agents is the right shape.** Line-count splits do not fit inside the agent that grew the file. `just check` skipping `toobig` is a deliberate split of duty. The 07:12 run shows the happy path is real: five modules were decomposed, landed on `master`, and dropped far under 700 lines, with the public module left as a facade.

**"Make it work like it used to" should mean "a stuck clan cannot freeze the lane," not "drive the tree back to zero files over 700 this week."** The tree was at zero on 15 December 15:59. It did not get to 56 files because the scanner broke. It got there because one clan held the inhibit guard while normal work crossed the info floor, and because the job turns every info-floor crossing into an agent.

**Queueing every file over 700 is the policy that makes a stall expensive.** The info floor is a hint. The warning floor is a nudge. Only 1,000 fails CI. The job uses `min(limits)` as the admission floor, so a 701-line test and a 965-line production module are the same kind of proposal. Today that is 39 FYI files and 13 warning-band tests in front of, or instead of, the four src files that are actually close to the gate. The split macro then asks for 500 lines and a full `sase tool run check`. At the pace of this morning (five landed splits in roughly two and a half hours), the remaining 54 files are more than a day of serial agent time, before failures and before new files arrive. A serial chain that long will always be inhibited by its own clan, so the hourly rescan never sees files that grew after 07:12.

**Scanner order makes that worse.** The report table is sorted by size. The `wait_on` chain is not. This morning the largest file in the repo waited behind five smaller ones, then failed, and the chain stopped on the next failure. A cap of "the five largest" would have put `statistics_pane_rendering.py` first.

**Parallelizing the backlog is the wrong repair.** These agents edit one repo, often nearby modules (several of today's targets are under `src/sase/ace/tui/`). The chain exists so they do not conflict. `%queue(capacity=5)` is already as much concurrency as the queue should contribute. Raising it, or dropping `wait_on`, would trade a stuck chain for merge conflicts and duplicate splits.

**Tightening the split prompt, or re-running the 61 agents by hand, does not fix the freeze.** Unit 8 is already the correct next step under the current core. The process that is allowed to take that step is running a deleted library, and the process that should replace it will not, because the old pid is still alive.

## Requirement changes

These are changes to the task as written. They are not in `^fix-toobig-split`.

1. **Success is "the lane cannot stick, and nothing is over 1,000."** Emptying the 701–850 band is not part of this fix. Those 39 files can wait for a later capped pass. CI does not fail them.
2. **The warning band is in scope only behind a cap.** Prefer the 4 src files over 850, then src over 700, and only then tests. Do not put 36 test files in one chain.
3. **One batch proposes a handful of files, largest first, then the clan must be able to disappear.** The next hourly scan picks up whatever is still over the floor. A 61-member batch that inhibits its own successor is a standing outage.
4. **The stall fix belongs in sase, not only in `bugyi-chops`.** A coordinator whose mapped `sase_core_rs` is deleted, or that has not journaled progress while its newest launched producer is already terminal, is not live. Recovery has to take the batch. Reaping the zombie children belongs with that.
5. **Do not add parallelism, and do not lower the 500-line split target.** The macro's facade and private-import rules are doing useful work on the splits that landed. The full `sase tool run check` at the end of every split is what makes each link 20–40 minutes. Leave it for this fix. The cap is what makes that cost tolerable. Revisiting the check is a follow-up if a five-file batch still cannot finish inside the hour.

## Recommended solution

Do these in order. The first one is the outage. The second is the policy that made the outage last for days.

### 1. Treat a stale admission coordinator as dead

In sase, `recover_typed_batch` / `live_coordinator_pid` should stop equating "process exists" with "this batch is being planned."

A coordinator is stale when either:

- it still has a deleted `sase_core_rs*.so` mapped (the code-swap case on this machine at 10:39), or
- its newest `launched` producer already settles (`launched_agent_settlement` returns a result) and the journal has not recorded a later action for a bounded interval (a few poll cycles is enough; this one has been idle for about 50 minutes).

On that condition, stop the coordinator, reap its children, and let the existing typed resume path continue the open batch. Resume already knows how to plan from the journal. A current process, given this journal, would `check` unit 8.

Add a regression that builds a batch, marks the producer dismissed, swaps or unlinks the core library the coordinator mapped, and asserts the next tick resumes instead of logging `recovery is waiting` forever.

This is the fix that matches `decisions:rust-core-required`: the planner is the native library, so a process holding a deleted library is not running the planner the rest of the system just installed.

After that lands, the open `toobig-bh` batch can drain on its own. Do not hand-launch the other 54 files first. Unit 8's `%if` will skip any file that has already fallen under 700, and a resumed coordinator is the thing under test.

### 2. Change what `bugyi_chop_toobig_split` proposes

In `bugyi-chops`, keep one chain and the `%if` floor check. Change the set and the order:

- Propose only files at or over the warning limit (850) for this fix. Leave 701–849 for a later job, or for a second, explicitly lower-priority pass that does not run while a warning file remains.
- Sort that set by line count, descending, before assigning `wait_on`.
- Cap the batch at 5 files. Five is the queue capacity already rendered into the prompt, and it matches what actually landed this morning before the chain hit a failure and stuck.
- Within a batch, put `src/` ahead of `tests/` at the same size. A 918-line production facade matters more than a 964-line test module, and test splits are most of the current list.

The clan summary can keep showing the overflow ("…and N more") so the next scan is obvious. The inhibit guard can stay, because a five-file clan should clear. The guard is only safe once recommendation 1 stops a dead coordinator from holding the prefix.

No change to `split_file.md` in this pass. The agents that finished did the split the macro describes. The agents that failed did not shrink the file; the next capped batch will see those paths again because they are still over 850 (`statistics_pane_rendering.py` at 965, and `publication_replay` only if its floor is still the warning line — 733 is FYI, so the new floor would leave it alone until the warning band is empty).

### 3. Do not do these

- Do not raise the CI hard limit to hide the backlog. Nothing is over 1,000.
- Do not put `toobig` back into `just check`. That was removed because the agent that grew the file cannot usefully split it in the same turn.
- Do not drop `%wait` to run the backlog in parallel.
- Do not delete the clan guard without the coordinator fix. Two overlapping chains on one repo are how the guard earned its place.
- Do not treat today's 54 pending members as a queue to finish. After the coordinator can resume, let unit 8 onward run only until the policy change is ready to cut the batch short. Otherwise the lane spends another day on FYI test files and inhibits itself again.

## Verification when someone implements this

- A coordinator holding a deleted `sase_core_rs` mapping does not survive the next `run_every` tick as the batch owner.
- With unit 7 dismissed, a resumed batch journals unit 8 without a human killing pid `3451766`.
- A dry run of `bugyi_chop_toobig_split` against today's tree proposes at most five paths, all at or over 850 lines, largest src files first, each waiting on the previous.
- `statistics_pane_rendering.py` is in that set. A 701-line test is not.
- After one such clan reaches a terminal batch state, the next forced run is not `skipped` / `inhibited by active agent clan`.

## Sources

- Bob task and clip: `~/bob/sase.md` `^fix-toobig-split`, `~/bob/file/clip-20261221-104527-fix-toobig-split-routine-sase-fix-toobig.md`, closed `^toobig-routine-working`.
- Job config: `~/.config/sase/sase_athena.yml` routine `run_every`, job `toobig_split`. `sase axe job doctor` resolved the script to the `bugyi_chop_toobig_split` entrypoint, package `bugyi_chops.toobig_split`.
- Implementation: `bbugyi200/bugyi-chops` `src/bugyi_chops/toobig_split.py` at `5828753`. Macro `src/sase/macros/split_file.md`. Gate recipe `Justfile` `_lint-toobig`.
- Live state: `~/.sase/axe/lumberjacks/run_every/chops/toobig_split[sase]/` run `20261221T071255_464399` and its pending batch; `~/.sase/typed_launches/axe-chop-20261221T071255_464399/`; routine log `~/.sase/axe/lumberjacks/run_every/logs/output.log`.
- Line counts: `toobig --files-only` on `/home/bryan/projects/github/sase-org/sase` plus `wc` of the batch paths on that `master`.
- Decisions: `decisions:rust-core-required`, `decisions:single-turn-agents`, `decisions:check-full-is-explicit`.
