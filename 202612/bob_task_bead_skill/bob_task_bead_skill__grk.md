# Claiming a Bob task from a running agent

**Short answer:** Add a small sase-bob skill, `/bob_claim`, that binds the running agent to one Bob task the user already named. Do not add a skill that creates a `bob` task bead, and do not teach agents to imitate `#agent_plan`. The page, the task-line link, and the later evidence already have writers (`bob agents bind`, then harvest / `sase bob refresh`). The missing piece is a strict instruction for when a running agent may call `sase bob bind`, plus one host-side guard so that call cannot replace an existing agent link.

This is a good idea at that size. It is a bad idea if "the same features as `#agent_plan`" is read as "draft a bead and run the dispatch loop backwards."

## What the task asks

`~/bob/sase.md` task `^bob-task-bead-skill` (in progress, created 2026-12-18):

- Add a `/bob_task_bead` skill.
- Agents use it to claim an Obsidian task when one is explicitly related to the problem they are solving.
- A claimed task gets the same features as a task tagged `#agent_plan`. The example given is an agent page in the vault, with evidence on that page.
- Context is epic `sase-1yx` (Bob → SASE agent loop, epics 2–5), plan `plan:202612/bob_loop_umbrella.md`.

The example is the right scope. The sentence "all of the same features" is wider than the example, and wider than what a skill can honestly deliver.

## Three paths already exist

sase-bob, bob-cli, and bob-plugins split the loop: bob-cli writes every vault byte, sase-bob orchestrates and never opens a vault file, bob-plugins only draws the chip. The agent is not a fourth writer. That split is already implemented, and the skill should call it.

| Path | Who starts it | What gets written | Evidence |
| --- | --- | --- | --- |
| `#agent`, `#agent_plan`, `#agent_research` | Bryan tags the task. The athena `bob_dispatch` tick drafts one `open` `bob` bead, then claim-binds. | `agents/<YYYY>/<bead>.md` with `origin: dispatch`, `state: claimed`, plus the task-line link and one Work Log pickup. The bead stays `open` so drafting it does not launch. | Harvest on the writer host. With enforcement, Review waits for host completion plus `sase bead return`. Plan mode, behind `bob_sase.modes.plan`, also shows `Epic · k/n` and closes the sponsoring bead when the child epic lands. |
| `#bob(<locator>)` | Bryan names the task in the prompt before launch. | Same visible page and link, but `origin: bind`, `state: running`, mode from the tag or else `manual`. A research swarm binds only `.final`. | The macro's own post-step reads the `bob-return` block. No `bob` bead, no launch. |
| `sase bob bind <locator> <agent>` | A person, after a launch that had no `#bob`. | Same page, link, lane raise, and Work Log line as `#bob`. Rebinding the same agent and run is a no-op. | If the agent has already finished, bind records the end immediately. Otherwise the note stays `running` until `sase bob refresh` or harvest's bind refresh sees `done.json`. |

`bob` beads are `agent_creatable: false`. The type's own refusal text tells agents to tag the Bob task and not to call `sase bead create`. Grants and launches are host-owned; a running agent cannot mint one by editing a bead (`decisions:rust-core-required`, `decisions:host-owned-completion`). `decisions:plugin-commands` keeps `sase bob` as the plugin command in front of those verbs.

So "claim" in the dispatch code and "claim" in the task are different acts:

- Dispatch claim (`bob agents bind -s claimed -o dispatch`) is writer-pinned, names a bead that was just drafted, and is the start of a launch.
- The task means: this agent is already the worker; attach it to a vault task that Bryan pointed at.

`sase bob bind` is the second act. It reads the agent from `sase agent list` on this host, calls `bob agents bind` (not claim mode), and refuses an agent this host cannot see.

## Critique

The wish is real. A prompt can name `^bob-task-bead-skill` and still leave the vault task with no agent link, because nothing in the standing instructions tells the agent to bind. `#bob` only helps when Bryan remembers the locator at launch. `sase bob bind` only helps when he remembers after. A skill closes that gap for the case he already cares about: he named the task, the agent is the one doing the work, and the task line should show that.

I would not implement the wish by making the tagged-task machine run in reverse.

**A skill that creates a `bob` bead fights the type.** The bead exists so dispatch can dedupe on `bob:req:<digest12>`, store a sanitized snapshot, and hand launch to exactly one authority. Creating one from the model skips the exposure checks (`dispatch_ok`, `public_ok`, `private_sources`) that run before the first durable copy. Those checks are the privacy boundary. An agent-created bead also has nowhere safe to sit: `ready` raises TaskTriage and can start a second worker; `open` is the bridge's private convention, not something a skill should forge. `decisions:corpus-before-mechanism` applies here too. There is no corpus of "agents searched the vault and picked the right task." There is a corpus of locators Bryan already wrote into prompts.

**`#agent_plan` features do not transfer onto an in-flight agent.** Plan mode binds a planner, shows the plan gate as Needs you, reports `Epic · k/n`, and closes the sponsoring bead only when that child epic lands. Those facts are about a worker the tag started. An agent that is already a phase worker, a research member, or a manual launch is not that planner. Marking its note `mode: plan` would make the chip lie. Delegated parent close has no parent bead to close.

**Evidence is a host post-step, not a skill step.** The `#bob` macro can record a return because its post-step runs after the model answers, on the same host, and reads the response. `done.json` does not exist yet at that moment. A skill that tells the agent to call `bob agents update` makes the model the writer of summary, verify, and evidence. That is the trust boundary the Agent Card is built to show: host-attested facts on one side, "Agent says" on the other. Accept, drop, and redo already refuse agent callers. Update should stay in that family for this flow.

Harvest does refresh non-dispatch notes, but the tick that does it is the athena dispatch routine, and refresh skips a note bound on another host. An apollo or Mac agent that binds itself gets a page immediately (`bob agents bind` is allowed on every host) and then sits at `running` until someone on that same host runs `sase bob refresh`. The skill cannot close that gap from inside the turn.

**"Explicitly related" will be read as "sounds related" unless the skill forbids that.** This vault page contains dozens of tasks. A retrieval pass, or a model judgment over `bob query`, will bind the wrong line. Bind replaces a link to a different agent note in the same write that raises the lane to `[/]`. That is a user-visible mutation, and it is the wrong one to leave to a fuzzy match. A research swarm makes it worse: every member sees the same prompt. The `#bob` macro already binds only `.final`. A skill that forgets that rule lets the members replace one another's links. `agent_run_bound` stops one run from taking a second task; it does not stop three runs from taking the first task.

**The name `/bob_task_bead` points at the forbidden command.** An implementer who follows the name will reach for `sase bead create -T "task(bob)"`. The type text exists specifically to stop that.

I would still build the skill. The alternative of auto-scanning every prompt for `^block-id` is worse: pasting `sase.md` into a prompt would claim a pile of tasks. The model should decide, and the decision rule should be mechanical.

## Requirement adjustments

These are changes to the task as written. They are the recommendation, not an optional reading.

1. **Rename the skill to `/bob_claim`.** Keep `^bob-task-bead-skill` as the tracking task. The skill binds an agent run to a vault task. It does not create, adopt, or close a bead. If the old name is kept for continuity, the first line of the skill has to say that `sase bead create -T "task(bob)"` is a refusal.

2. **Shrink "the same features as `#agent_plan`" to the example.** Deliver the agent note (`agents/<YYYY>/<stem>.md`), the task-line wikilink, the lane raise from `[ ]` or `[*]` to `[/]`, one Work Log pickup, and a later evidence update on that note. Do not deliver a `bob` bead, a launch, Needs you, `Epic · k/n`, delegated parent close, or `mode: plan`. Those stay on real `#agent_plan` tags. `#agent_plan` itself still depends on `bob_sase.modes.plan`, enforcement, and delegated-close support; epic `sase-1yx.8` was in progress on 2026-12-18, and the flag ships off.

3. **Define "explicitly related" as a locator Bryan put in the instruction for this run.** Accept `^block-id`, `[[note#^block-id]]`, `note:block-id`, and `path#^id`. One task only. Finding a task by searching or querying the vault does not qualify, even when the text matches the work. `decisions:corpus-before-mechanism` is the reason: do not build a related-task finder.

4. **One binder per run, and never replace a link.** A research swarm member other than `.final` does not claim. A phase worker claims only when its own prompt names the task. Before binding, read `bob agents requests --task <locator> -f json` and stop if the task is closed or already has an agent link. Add a bob-cli refuse, used by `sase bob bind --no-replace`, so a race still cannot swap the link. Replacement remains available for an explicit human rebind.

5. **The agent writes a `bob-return` block and does not call `bob agents update`.** Same shape as the `#bob` macro: `outcome` `done|partial|declined`, `summary` ≤ 160, `verify` ≤ 240, `evidence` or `no_evidence`. Recording stays with the existing refresh path. Do not copy vault task bodies into bead descriptions, commit messages, or public artifacts. Bind itself does not copy the body; the skill should not start.

6. **State the host gap instead of promising instant evidence.** On the host that ran the agent, the next `sase bob refresh` (or an athena tick that can see that agent) moves the note off `running`. A follow-up, not part of the skill text, should run that refresh on each host that launches agents, not only inside the athena dispatch tick. Until that follow-up, the skill's success condition is the page and the link; evidence is best-effort and host-local.

Goal binding is out of scope. `decisions:goals-host-binds` lets an agent claim or keep a goal open, and only a human settles one. A Bob task is not a goal, and this skill should not call the goal ledger.

## Recommended solution

Ship one plugin skill from sase-bob and one small refuse flag from bob-cli. No sase-core change. No new bead type. No new vault writer.

### Skill

Add `src/bob_sase/skills/bob_claim.md` with `skill: true`. Plugin `skills/` directories already load at `RANK_PLUGIN_SKILLS`, and `sase skill init` deploys any loaded macro that has a skill name (`select_skill_macros` over `get_all_macros`). The source of the behavior stays in sase-bob, which is the plugin that owns `sase bob`. Do not put the file in `src/sase/macros/skills/`. That tree is every user's packaged skills, and this workflow is Bryan's vault.

The description is the standing instruction, because that is what the provider sees after deploy. Write it as a trigger, not a summary:

> When the user names exactly one Bob task as this run's work, by `^block-id`, `[[note#^id]]`, or `note:id`, bind this agent to that task with `sase bob bind`. Do not search the vault for a related task. Do not create a bead.

The body:

1. If `$SASE_AGENT_NAME` is a research-swarm member and the name does not end in `.final`, stop. Do not bind.
2. Resolve the one locator from the user instruction. If there are zero or more than one, stop.
3. `bob agents requests --task <locator> -f json`. Stop on a closed task, a missing task, or any existing agent link.
4. `sase bob bind --no-replace <locator> "$SASE_AGENT_NAME"`. Do not pass `--mode`. Do not call `bob agents bind` directly; the sase-bob command is what attaches model, project, and run key from `sase agent list`.
5. If bind reports `replaced`, treat that as a bug in the precheck and say so. With `--no-replace` it should have exited 2 instead.
6. Do not edit vault files. `bob query` stays allowed. Do not run `bob agents update`, `accept`, `drop`, or `redo`.
7. End the final response with one `bob-return` block, the same contract as `#bob`. Evidence items are commits, artifact refs, or paths the run actually produced.

Deploy only after sase-bob is landed and installed, then `sase skill init --dry-run` to see `/bob_claim` in the plan. Follow the existing commit-first rule for skill deploy; do not pass `--allow-dirty` or `--force` to publish a dirty tree.

### `--no-replace`

`bob agents bind` today replaces a different agent link in the same transaction as the lane raise. Add a flag that exits 2 with a stable error code when the task line already links some other note, and writes nothing. Exact retry of the same agent and run stays a no-op. `sase bob bind --no-replace` passes the flag through. Human rebind keeps the current replace behavior by omitting the flag.

This is the only bob-cli change. Claim mode, the writer pin, and dispatch are untouched.

### What the agent sees afterward

The task line matches the loop's normal shape: lane `[/]`, one `[[agents/<YYYY>/<stem>|🤖 <name>]]` link, one Work Log pickup, `origin: bind`, `mode: manual`. The chip can show Running, then Review or Review · thin once refresh parses the return block. A missing return block becomes `review_thin` with event `no return block`, which is the honest outcome and matches `#bob`.

### Tests

- Skill precheck: closed task, existing link, two locators, and a non-`.final` swarm member each bind zero times.
- `sase bob bind --no-replace` on a linked task exits 2 and leaves both files byte-identical. The same agent and run still no-ops.
- A finished run with a `bob-return` of `done` plus evidence refreshes to `review`. The same run with no block refreshes to `review_thin`.
- A bind on a host that cannot see the agent still exits 2, as `sase bob bind` does today.
- No test should create a `bob` bead or call `sase bead work`.

### Deferred, on purpose

A later `sase bob adopt` could draft an `open` `bob` bead for an agent that is already running, reuse the bridge's exposure checks and `external_ref`, and never submit a launch. That is how bead-list parity would actually work. It is a bridge feature, it is not this task, and it should wait until a real adopt is needed. Per-host refresh for `origin: bind` notes is the smaller follow-up that makes evidence reliable off athena; file it beside the skill, do not fold it into the skill text.

## Sources

- Task `^bob-task-bead-skill` in `~/bob/sase.md`, and epic bead `sase-1yx` with phase `sase-1yx.8` (epic 4, plan and research delegation). Read 2026-12-18.
- `plan:202612/bob_loop_umbrella.md`, especially the frozen calls (tags, bind raises the lane, bob-cli writes the vault, agents do not, `bob` is not agent-creatable) and epic 4's `#agent_plan` exit.
- sase-bob: `README.md`, `docs/macro.md`, `docs/commands.md`, `docs/dispatch.md` (draft, claim, harvest, plan requests, `_refresh_binds`), `src/bob_sase/task_types.py`, `src/bob_sase/commands.py`, `src/bob_sase/run_end.py`, `src/bob_sase/harvest.py`.
- bob-cli: `docs/agents.md` (bind vs claim), `docs/reference/cli/agents.md`, `src/native/agents/bind.rs` (link replacement and `agent_run_bound`).
- sase skill loading: `src/sase/macro/loader_skills.py` (`load_skills_from_plugins`), `src/sase/main/_init_skills_sources.py` (`select_skill_macros`), `src/sase/main/init_skills_handler.py`.
- Decisions: `decisions:rust-core-required`, `decisions:plugin-commands`, `decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion`, `decisions:corpus-before-mechanism`, `decisions:goals-host-binds`.
- Prior report `research:202612/bob_agent_tag_gate_vs_bead_launch.md`, for the live split between drafting an inert `open` `bob` bead and launching a worker. This report does not reopen that split.
