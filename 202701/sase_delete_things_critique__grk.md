# Critique of the sase_delete_things project

Researcher: grk. Date: 2027-01-01. Source note: `sase_delete_things.md` (parent `sase`, type CLEAN, status wip, created 2026-12-23). Completion criterion on `^prj`: "Delete all of the unused SASE things!"

This critique covers the seven open tasks on that note, checked against the current product, the accepted goal decisions, and apollo's local Footprint ledger. Google Keep notes linked from two tasks were not opened.

## Verdict

The project is the right kind of project, and it is not yet a project. "Delete unused things" is a real need: a previous cleanup project (`sase_cleanup`) is already closed, `sase_back_policy` (an automatic deprecation policy) was canceled, and Footprint has been recording since 2026-08-30 with a met review gate and nobody has reviewed it. What is on the note is seven chores that do not share a definition of "unused," a unit of deletion, or a sunset path. Three of them are aimed at the wrong object. Two contradict either an accepted decision or recorded use. The one that should organize the rest — the first Footprint review — is pointed at 1,422 rows, most of them CLI options.

I would keep the project and rewrite its list around user-facing surfaces Footprint can actually sentence, after the other machines' packs are imported.

## The seven tasks

| Task | What it asks | Stance |
| --- | --- | --- |
| `^artifacts-sub-tabs` | Artifacts sub-tabs should be only Commits, Patches, Beads | Partly already done. The "only" is the part I would drop. |
| `^remove-unused-macros` | Remove all unused macros | Agree for a named list of workflow macros. The word "all" is too big. |
| `^do-first-footprint-review` | Do the first Footprint review | Agree this is the method. Disagree that today's candidate list is a review a person can do. |
| `^obsolete-goals` | Obsolete the goals ledger in favor of Bob task beads | The ledger is unused. Replacing it with Bob tasks reopens two accepted decisions. |
| `^delete-remote-machine` | Delete remote machine integration | The operate-from-here surface looks unused. Enrollment is not, and a sibling task still wants a replacement. |
| `^repeat` | Remove `%repeat` | Unmeasured. A swarm-block footnote is not a usage study. |
| `^delete-agent-hijack` | Delete hijack; bead interrupts solve it | I would keep hijack. The two features do different jobs, and hijack is in use. |

## What I agree with

**Unused should be a measured claim, and Footprint is already that instrument.** On apollo, for the 60 days ending 2027-01-01, the gate is met (recording since 2026-08-30, 30 required active days, 60 observed on cli, tui, macro, skill, and config). The cold lens — zero use by anyone, gate met, unprotected, undecided — has 1,422 candidates out of a 3,932-feature catalog. The Dec 26 inbox shots on the project note are the same review becoming available: athena reported 1,308 candidates, apollo 1,485. Six days later the task is still "do the review," with a rotten log and no decisions recorded. That matches the shape of the list: it cannot be done as dumped.

**Most catalogued workflow macros are unused, by anyone, for 60 days.** The macro census is 22 files under `src/sase/macros/` (YAML workflows and a few Markdown macros). It is not the skill set under `src/sase/macros/skills/`, and it is not the `%` directive table. Three have recorded use: `#coder`, `#fork`, `#propose`. These nineteen have none:

`#commit`, `#eval_ifs_loops`, `#eval_parallel`, `#file`, `#fix_hook`, `#footprint_review`, `#fork_by_chat`, `#git`, `#json`, `#make_mentor_changes`, `#mentor`, `#pr`, `#split_file`, `#summarize`, `#sync`, `#t`, `#tribe`, `#with_feedback`, `#with_q_and_a`.

`#commit` is "Create a normal commit from completed agent changes." Host finalizers and the `/sase_git_commit` skill now own that job, which explains a silent workflow macro. Cutting this list, one sunset at a time, is the task I would actually schedule. Hold `#footprint_review` until a review exists: it is the agent that turns keep/later/cut decisions into beads, so deleting it first removes the exit ramp. Its cold row means the review has not happened.

**The Artifacts Agent sub-tab is already gone for normal use.** `artifacts_agent_pane_retired` is a sunset flag, default on. Agent history lives on the Agents tab Archive. The task's "Commits, Patches, Beads" reading matches the built-in strip order (digits 1, 2, 3). Finishing that sunset — delete the off branch, drop the flag — belongs on this project.

**The goal ledger is not where outcomes live today.** On the sase project, `sase goal list` returns no active goals and says `local only`. Across 60 days the verbs that write a goal are cold: `new`, `edit`, `show`, `drop`, `merge`, `reopen`. What was used is `sase goal` / `sase goal list` and `sase goal doctor` — listing and checking an empty book. The product docs still say citation does not bind a turn, and that binding, claims, drafts, the Goals tab, and the attention cutover are later epics. Bryan's outcomes already have a home: Bob project criteria and tasks. The instinct on `^obsolete-goals` matches the evidence.

**Remote control from this machine is mostly idle.** Cold, as commands rather than flags: `machine add`, `discover`, `init`, `remove`, `rename`, `repair`, `show`, `agent stop`, `agent retry`, `agent fork`, and the attention answer/approve commands. Also cold: the dispatch target-picker modal and the "check dispatch launch outcome" action. Machine-tab actions in the cold lens include connect, check status, remove, rename, repair, and show agents. The area card for `tui.machines` is 0 used of 13. Swarm blocks already refuse `%dispatch` on purpose (`sase_bob#^swarm-blocks`). There is a real "stop carrying a second control plane" argument here.

## What I disagree with

**Do not obsolete the goals ledger by silently pointing it at Bob task beads.** `decisions:goal-ledger` says a goal is its own Rust-owned domain and not a bead type, because beads and goals change for different reasons. `decisions:goals-host-binds` says the host binds every LLM turn to exactly one goal before spawn, agents only claim or keep one open, and only a person settles a goal. Bob tasks fail that substitute on the facts of the two systems:

- A Bob task is an Obsidian line with Ready / Next / WIP / Blocked / done. A goal is an event-sourced outcome with active, review, done, and dropped, and a public-or-local visibility switch.
- Agents already settle some Bob questions through `sase bob answer`. Goal settlement is reserved for a person.
- Many launches have no Bob task. The binding decision says those turns still carry one goal. A Bob task cannot be that carrier unless every ad-hoc prompt grows a vault task.
- The docs and the decision disagree with each other. The decision says binding happens before spawn. `docs/reference/work-units/goals.md` says a citation never binds, and binding is a later epic. Deleting the ledger papers over that split.

The evidence says the ledger is unused. The decision says it is load-bearing once binding exists. Those can both be true. The move is a new decision that supersedes `goal-ledger` and `goals-host-binds`, with Bob named as the outcome record, or a decision to build the missing Goals tab and actually bind turns. A task line that deletes the store "in favor of bob task beads" does neither.

**Do not delete agent hijack because bead interrupts exist.** They are different user actions.

- Hijack (`,k`, or `sase agent hijack`) stops the occupying turn, keeps the numbered workspace, and asks once: continue, escalate, instruct, restart, or dismiss after a snapshot. Finalizing turns latch until a safe boundary. Remote rows copy a command for the owning host. Kill (`x`) is the thing that throws the workspace away.
- A bead-note interrupt (`sase bead note -i`, or the same choice in Add note) saves a note, stops the assigned agent's monitor, and starts one follow-up in the same workspace with that note. It does nothing to a turn that is inside an LLM call and not waiting on a monitor. Ordinary notes do not stop anything; the agent is told on its next `sase` command and must re-read before it can finish.

Hijack is in use on apollo. `cli:agent.hijack`, `--cancel`, `--explain`, `--now`, `cli:agent.persist-hijack`, and `tui:leader.hijack_agent` are absent from the cold lens. Cold are `--json`, `--reason`, and two persist-hijack path options. The task's own note already asks whether hijacks are still useful, and it is blocked until 2027-01-02 for that decision. I would answer the note: keep hijack. Bead interrupts are how you redirect an agent that is waiting. Hijack is how you take a live or latched turn without losing the workspace.

**Do not remove `%repeat` on the swarm-block rationale.** `%repeat:<k>` (alias `%r`) is the serial loop: N agents spawn up front, each wait-chained on the previous, with `{{ n }}` / `{{ N }}` and a `STOP` output variable that skips the rest. `%{a | b}` is parallel. A hand-built `%wait` chain is the same idea with more typing. Swarm blocks refuse `%repeat` because a swarm's consolidator does not want an internal serial fan-out. That refusal is already shipped. It is not evidence the directive is unused in ordinary prompts.

`%repeat` is also unmeasured. The Footprint macro area has 22 entries and no directive ids. There is no cold row for `%repeat` or `%dispatch` because they are not in that catalog. Deleting an uncatalogued user-facing primitive because a neighboring feature opted out is how a loop disappears and comes back as three slightly different macros.

**Do not reduce the Artifacts tab to three sub-tabs.** Today's strip is Commits, Patches, Beads, then configured document providers (Plans, Research, and any sidecar provider), then Files only when the beta flag `artifacts_files_pane` is on. "Just" those three deletes the panes this research workflow is written to. Plans and Research are how a person reads the artifacts agents register. I would finish the Agent-pane sunset and leave providers on the strip. Files can stay a beta until someone enables it or explicitly abandons it. Abandoning a beta is not the flag-removal rule: removing a flag deletes the off branch and makes the on branch unconditional. To drop Files, delete the on branch and close the flag. To drop the Agent pane, delete the off branch.

**Do not treat "delete remote machine integration" as one switch.** Apollo still uses the inspection and enrollment side: `sase machine`, `machine list`, `machine status`, and `machine bootstrap` are not cold. Bootstrap means a one-time enrollment bundle was issued in this window. Status means an authenticated hello ran. Deleting the integration throws away an enrollment that was checked, in order to delete operations that were not used. The sibling task `sase#^replace-remote-machines` (high priority, scheduled 2027-01-02) wants something else: hide remote agents behind a flag, let one machine own notifications, and jump to the right tmux tab. Its note asks whether `^delete-remote-machine` obsoletes it. The delete task has no body beyond a Keep link. Those are two products. Shipping neither, while marking one "obsoleted?", is how both rot.

Also, this ledger is apollo only (`imported_pack_count` is 0). Athena's first-review count was already different. A feature used from athena or the MacBook (hypnos) can look cold here. Remote dispatch is exactly the feature most likely to be used from one machine and not another.

## The review list is the wrong unit

Cold rows on apollo, 60-day window, everyone:

| Kind | Rows |
| --- | ---: |
| CLI options (`id` contains `#`) | 839 |
| CLI commands | 206 |
| TUI actions | 199 |
| Modals | 102 |
| Leader / mode keys | 43 |
| Workflow macros | 19 |
| Views | 14 |
| Total cold | 1,422 |

`cli.agent` alone contributes 152 cold rows, `cli.bead` 104, modals 102. A first session that sentences `--json` separately from its command will never finish, which is what the rotten log shows. The hourly fold also carries a large unknown-id count (17,185 on this status). Unknown ids are use Footprint could not name. Cold is a lower bound on use of catalogued ids, and it says nothing about surfaces that were never catalogued.

I would change the review before asking Bryan to do it:

- One decision per command, macro, modal, or TUI mode. Options inherit the parent's cut. Offer option rows only after the parent is cut, or when the parent is used and the option is a distinct behavior (`--repair` on `goal doctor` is that kind of option; `--json` is not).
- One area per sitting. Nineteen macros is a sitting. Fifty-eight `cli.machine` rows is not, until they collapse to about fifteen commands.
- Import athena and hypnos packs before any cut. Export is identity-free and weekly; import replaces the previous import rather than double-counting.
- Record `keep` with a reason (`rare_by_design`, `safety`, `agent_facing`, `api_contract`, `other`) so the next cold list shrinks. `later` snoozes 30 days. That is the whole point of `sase footprint decide` and `#footprint_review`.

Until that grouping exists, `^do-first-footprint-review` is a 1,400-row inbox item wearing a task checkbox.

## Other user-facing functionality that should join the list

These are additional cuts I would put on the project, limited to surfaces a person sees, with a cold command or modal on apollo. They are candidates for the rewritten review, not a license to delete them in the same change as the wording.

**Workflow macros named above, except `#footprint_review`.** This is the concrete form of `^remove-unused-macros`. Skills stay. `%` directives stay until they are in the catalog. `#tribe` being cold does not mean tribes are unused: tribes are also assigned with `%id(tribe=...)` and `#tribe:` as a directive spelling, and those spellings are outside this census.

**`sase tmux-agent`.** The whole command is cold: "Launch an interactive agent CLI in a new tmux window." If the remote-machine replacement still wants a tmux jump, that is a new small feature, and this unused launcher should not be confused with it.

**`sase repro`.** Capture and replay of reproduction bundles, including the Agents-tab capture, are cold. This is closer to a developer harness than a daily surface. It belongs on the list at a lower priority than macros and remote control, and it should be an explicit keep if the harness is how TUI bugs get filed.

**Mobile agent-bridge, not the mobile gateway.** `sase mobile gateway`, `gateway start`, and `gateway pair` are used. The agent-bridge commands (list, launch text, launch image, fork, retry, kill, resume options) and the helper-bridge are cold. The phone path that drives agents is a second remote-control plane sitting next to `%dispatch`. If remote operation is cut, agent-bridge goes with it. Pairing and the gateway stay.

**Stash archive commands, not the stash.** `sase prompt stash-archive` (list, show, restore) is cold, and so is the leader key that opens the prompt stash. The completed `sase_prompt_stash` project polished stashes, so the composer path may still be the one in use. I would review the archive CLI and the unused leader entry. I would not delete stashes from this evidence.

**Dispatch target picker, remote attention, and remote stop/retry/fork.** These are the user-facing face of "delete remote machine integration," and they are the part the census supports. Leave `list`, `status`, and `bootstrap` until the replace-versus-delete question is answered, because those were used.

**Finish two flag cleanups that are already user-visible policy.** Remove `artifacts_agent_pane_retired` by making "no Agent sub-tab" unconditional. Decide `artifacts_files_pane` on purpose: ship it, or delete the on branch and close the flag. A beta left at default-off is an unfinished sub-tab, which is the same class of clutter this project is about.

**Compatibility names a person still sees in help and errors.** `%t` as a tribe alias is already documented as retired (the live `#t` / `%t` macro is the time-defer, which is itself in the cold macro list). Lumberjack and chop remain accepted aliases for routines and jobs. AXE remains an accepted alias for the scheduler. I would put those aliases on a sunset list only after a pass confirms help text, completion, and error strings have a single current name. They are user-facing residue, and they are smaller than the seven tasks already on the note.

## What I would leave alone

- Hijack, kill, and bead-note interrupt. Three verbs, three outcomes.
- Plans, Research, and other document-provider panes.
- `%repeat`, `%wait`, `%alt`, `%clan`, `%hold`, `%proc`, until directives are in the Footprint catalog. `%proc` is still marked beta in the directive table; that is a ship-or-drop decision of its own, and this census cannot make it.
- `sase reboot`. The area card shows no use, and the commands are not cold candidates, which fits a protected recovery surface. `sase#^reboots` is an in-progress task to make restarts a real user flow. Deleting the unused command under it would fight that work.
- Saved-query keys and the command-line block keys. Their area cards show no recorded use, and they are absent from the cold lens, so Footprint is refusing to call them candidates. I would not override that.
- The Tools pane. Some of its keys are cold (copy run id, filter, jump to agent, open log). Open, run, show, and stop are not candidates. A few cold keys are a keymap review, not a pane deletion.
- Skills under `src/sase/macros/skills/`. The skill surface has a thousand-plus derived records in the recent daily rollups. "Unused macros" must not be read as "unused skills."

## Deletion mechanics the project never names

`sase_flags.md` already has the rule for user-reaching behavior: a sunset flag stays default-on so the old branch remains reachable, both states stay tested, and removal deletes the off branch. `sase_back_policy` was canceled, so nothing expires a surface on its own. A cold row is a reason to open a sunset, not a reason to delete the command in the same week. Explicit snapshots and anything with a live reference are protected from artifact prune; agents are not supposed to purge trash without an explicit yes. Remote enrollment state includes credentials. An empty local goal ledger is the rare delete with almost no data to lose, and it is still the one that needs a decision edit first.

Each cut I would schedule has the same shape: name the user-facing surface, confirm it is cold on every machine that runs sase, add or reuse a sunset flag, keep the old path for the flag's window, then delete the off branch and the docs together.

## Open questions

1. **Replace remote machines, or delete them?** `^replace-remote-machines` wants one machine to own notifications and a tmux jump. `^delete-remote-machine` wants the integration gone. Swarm blocks already assume deletion. Apollo still runs list, status, and bootstrap. Which product is the 2027-01-02 decision?
2. **Do goals stay a domain?** If yes, the missing user-facing work is binding plus a Goals tab, and `^obsolete-goals` should be canceled. If no, write a decision that supersedes `decisions:goal-ledger` and `decisions:goals-host-binds`, and say what an ad-hoc prompt is bound to once Bob tasks are the only outcome record. The docs and the decision currently describe different products.
3. **Are hijacks still useful?** The blocked task asks this. Apollo's ledger says the command and the leader key were used inside 60 days. I would close the task as "keep" unless a second machine shows the key is accidental.
4. **Does "just Commits, Patches, and Beads" include dropping Plans and Research?** The vault line does not say. I am treating "just" as literal. If the Keep note only meant "drop the Agent sub-tab," the task is nearly done.
5. **What is a macro?** Workflow files, skills, and `%` directives are three catalogs. Only the first has a cold list. `^remove-unused-macros` needs that scope written down before anyone deletes `#git` or `%repeat`.
6. **Which machines count?** This report is apollo's ledger. Athena's candidate count on day one was 1,308 against apollo's 1,485. Hypnos is not in either number. Import packs before the first real cut.
7. **Who is "unused" for?** The cold lens already requires zero use by humans, agents, and automation. That is the right bar. The agent-only lens is a separate question (features Bryan never touches and agents always do) and should not be mixed into this project. An agent-only surface is used.
8. **What happens to `#mentor` and mentor review?** The mentor macro, `make_mentor_changes`, and the mentor-review modal are cold. Patch commands as an area are not all cold (71 cold rows inside a larger area). I do not know whether mentor comments still arrive through a path Footprint counts under `cli.patch`. That should be one review sitting, not an implied delete under "unused macros."
9. **Is the 17,185 unknown-id count a broken recorder or renamed commands?** A census with that many unnamed hits will call a renamed command unused. Worth a look before the first wave of cuts, especially for directives and TUI actions that moved ids when the Agent pane retired.

## The project I would write down

Keep the criterion, and make it finite: "Every user-facing surface that is cold on all machines is either kept with a reason, snoozed, or on a sunset flag."

Order:

1. Group Footprint candidates so a sitting sentences commands, macros, and panes. Import the other machines. Do the macro sitting first, holding `#footprint_review`.
2. Finish the Agent-pane sunset. Leave document providers. Decide the Files beta on purpose.
3. Split remote integration into operate (cut candidate), inspect/enroll (used here), and the notification-owner design (still an open task). Cancel one of the two tasks in writing.
4. Settle goals with a decision, either supersede or build. Do not delete the ledger in the meantime. It is empty on sase, and it is also the store the binding decision names.
5. Leave `%repeat` in place and add it to the Footprint catalog with the other directives. Revisit when a 60-day window exists.
6. Close `^delete-agent-hijack` as keep.
7. Add the extra cuts above as review sittings: tmux-agent, repro, mobile agent-bridge, stash-archive, mentor, retired aliases.

That is a cleanup project with an end. The current note is a pile of deletions whose only shared property is that each one sounded unused on the day it was written.
