# Talking to a running agent through its bead

Research note for bead `sase-23i` (`sase.md#^bead-change-agent-nudges`). Researcher grk. 2026-12-22.

The private Google Keep note linked from the task was not opened. The Bob task text, the vault block it cites, and the blocked sibling `sase_bob.md#^bob-task-changes-trigger-bead-changes` are the source. Vault files were not modified.

## Verdict

Yes. Build a mailbox on the assigned bead, and make the host enforce one re-read. Do not treat every bead write as a message, and do not implement the monitor kill as `sase monitor stop`.

Bryan should be able to say one sentence to the agent that holds a bead, and that sentence should arrive whether the agent is mid-thought, inside a long monitor, or already trying to finish. The bead is the right mailbox: the downstream Bob task will turn an Obsidian edit into a bead note, and agents already have an audited `sase bead read`. The host, not the model's manners, is what makes the sentence stick.

The literal wording breaks in four places if implemented as written. The adjustments are listed below and the last section is the build.

## The job, in one picture

Bryan's goal, written on the task at 2026-12-22 18:12, is to talk to a running agent when that agent has a bead. Three mechanisms were proposed:

1. A change to a bead an agent is working shows up as an informative message from `sase tool`, or from another sase entry point.
2. A Bob-task bead note can kill the monitor associated with that bead immediately, safely, and definitely, instead of waiting until the command finishes to show the note.
3. A finalizer fails, after one retry, if the agent does not read the change. Agents are taught the rule so the retry is rare.

The sibling task this one blocks is the other half of the same conversation: an edit to an Obsidian task that already has a bead should append a note to that bead, which is also the moment Bob can stop requiring the task to stay unchanged. This feature is the agent-facing side of that mailbox. It should not also sync the vault.

```mermaid
---
title: "Where does a human note on a live bead go?"
accTitle: "Routing a human note to a running agent"
accDescr: "A note the working agent wrote is ignored. A running monitor either waits for its follow-up or, when the note is an interrupt, stops and still starts the successor. A live model turn prints the note on the next sase command. Each of those paths still owes one bead read."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 12
    wrappingWidth: 220
---
flowchart TD
  NOTE["`**Human note**<br/>on the assigned bead`"]
  Q0{{"`**Agent wrote it?**`"}}
  IGNORE["`**Ignore**<br/>no nudge, no kill`"]
  Q1{{"`**Monitor running?**`"}}
  Q2{{"`**Interrupt flag?**`"}}
  BANNER["`**Stderr banner**<br/>next sase command`"]
  WAIT["`**Wait**<br/>note leads follow-up`"]
  STOP["`**Interrupted**<br/>stop, then successor`"]
  GATE["`**Unread at finish**<br/>one retry, then fail`"]
  NOTE -->|lands| Q0
  Q0 -->|Yes| IGNORE
  Q0 -->|No| Q1
  Q1 -->|No| BANNER
  Q1 -->|Yes| Q2
  Q2 -->|No| WAIT
  Q2 -->|Yes| STOP
  BANNER -->|still owes a read| GATE
  WAIT -->|still owes a read| GATE
  STOP -->|still owes a read| GATE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class NOTE focus
  class Q0,Q1,Q2 decision
  class IGNORE,BANNER,WAIT,STOP,GATE outcome
```

A note the working agent wrote is ignored. Otherwise a live model turn hears it on the next `sase` command, a monitor hears it when the follow-up starts, and only an explicit interrupt stops the monitor. The three arrows into the last box mean any of those deliveries still owes a bead read: one recovery turn, then the run fails.

Rendered with mermaid-cli 12.0.0 at 680.93×1088 px, fit 82.1%. The PNG shows each branch, the arrowheads, and the three-way join without a crossing that hides an edge.

## Why this is a good idea

A running SASE agent is one provider turn (`decisions:single-turn-agents`). Nothing can push tokens into that turn. Adapters deliberately refuse harness wake-ups (`decisions:adapters-normalize-harnesses`). The only sentences a live model will see are tool results it asked for, and the only sentences a later turn will see are whatever the host puts in the next prompt.

That constraint makes a side channel tempting and a bad fit. A TUI notification, a Telegram ping, or a comment Bryan reads himself never enters the model. `sase agent hijack` does enter the next turn, and it can stop a monitor, but it is a keep-work recovery: the monitor follow-up is suppressed and the successor is a recovery prompt. Hijack means "stop, I am taking the workspace." A note means "read this and keep going." Those should stay different tools.

The bead is already the object's address. `resolve_assigned_bead_id()` in `src/sase/bead/assigned_bead.py` finds it from `SASE_PHASE_BEAD_ID`, then `SASE_BEAD_ID`, then `phase_bead_id` / `bead_id` on `agent_meta.json`. A monitor member inherits that bead id (`tests/monitor/test_monitor_member.py`). `sase bead read` already writes an audited `artifact_reads.jsonl` row (`src/sase/artifact_read_log.py`) with a timestamp, the agent name, and ref `bead:<id>`. Host completion already knows how to insert one corrective model turn when a declaration is missing (`src/sase/finalizers/declaration_recovery.py`) and then fail if the retry does not fix it. The pieces for "Bryan spoke; prove you heard" are in the tree. They are not wired together.

I would not skip the read gate. A banner alone is a suggestion, and the task exists because suggestions get finished past. I would also not skip the interrupt. The reason Bryan reaches for this during a monitor is that the monitor is the stretch of time in which nobody is listening.

## Where the literal plan breaks

### Any change notifies

`BeadNote` (`src/sase/bead/model.py`) is an append-only, attributed log: id, timestamp, author, text, optional edit, attachments. It has no kind. `updated_at` moves when the agent appends its own note, when a finalizer records a commit expectation, and when status changes. A rule of "any change since your last read" makes the agent notify itself. The recovery turn then writes another note, and the gate fires again.

The Bob sibling task will add notes that represent Bryan. Those notes are the product. Field noise is not.

### `sase monitor stop` swallows the person who should read the note

Monitor states today are `staged`, `running`, `completed`, `failed`, `timeout`, `stopped`, and `lost` (`src/sase/monitor/models.py`). `completed`, `failed`, and `timeout` may launch the follow-up named by `--next`. `stopped` and `lost` do not: `src/sase/turns/settlement.py` records outcome `suppressed` and releases the claim, and `docs/reference/automation/monitors.md` says those two states always do nothing. `sase monitor stop` prints that no follow-up was launched.

Killing the monitor with the existing stop command delivers the note to nobody. The bead stays assigned to a session that will not continue. That is the opposite of talking to the agent.

There is a second trap if a new state is aliased onto `failed`. `settlement_policy_decision()` in `src/sase/monitor/outcome_policy.py` does `branches.get(outcome) or branches.get("failed")`. A verify monitor's failed branch is "fix what the check reported." An interrupt is not a failed check. Prepared host completion runs only when the frozen branch action is `complete` (`src/sase/monitor/_settlement_followup.py`). An interrupt must be its own outcome so it can never take that branch.

### A finalizer retry does not create a bead read

`src/sase/finalizers/ledger.py` retries a failed instance up to `max_attempts` when the latest diagnostic is `command_failed`, `execute_failed`, `provider_execute_failed`, or `stitch_failed`. That re-runs the check. Re-running a "did anyone read the bead?" check cannot produce a read. The one retry the task wants is a new model turn, which is what declaration recovery already is: one `invoke_with_instructions`, then fail the run if the requirement is still unmet. The commit instance's `max_attempts: 2` in `src/sase/default_config.yml` is a different mechanism and should not be copied as the design.

### A skill the agent must remember to open will not be opened

The miss this gate exists to catch is an agent that finishes without looking up the rule. Reference memory and skills are on demand. `decisions:instructions-per-invocation` keeps hard rules unconditional for that reason. The banner has to contain the exact command. A short always-loaded paragraph has to say what the banner means. A longer note in `sase_beads.md` is the reference, not the teacher.

## Adjustments to the requirements

These are deliberate changes to the brief. Each one keeps the goal and drops a behavior that would loop, strand the bead, or kill the wrong process.

1. **Attention events, not every mutation.** A message is an attention event on the assigned bead. `sase bead tell` writes one. A note whose author is not an agent and not a host finalizer also writes one, so a note Bryan types today still counts. The agent's own notes, finalizer notes, status flips, and dependency bookkeeping do not. Human edits to the title, description, design, or task-type body do, because those are Bryan changing the task itself. The Bob sync task should call the same tell API when it mirrors a vault edit, so a machine author does not become a reason to drop his words.

2. **Interrupt is a flag, not a phrase search.** `sase bead tell <id> --interrupt "..."` is the kill. The vault spelling, recognized only as the entire first line of a new or newly edited non-agent note, is `!interrupt`. The rest of the note is the message. Do not scan prose for "kill" or "monitor". A later Bob checkbox or `#interrupt` bullet should write this flag. Ordinary notes wait for the monitor to finish.

3. **Add monitor outcome `interrupted`.** It uses the existing stop path: SIGTERM to the command group, then SIGKILL after the supervisor's grace (`_KILL_GRACE_SECONDS = 5.0` in `src/sase/procs/supervisor.py`). It does not use `stopped`. It launches a successor, it never runs prepared completion, and its prompt says Bryan stopped the command. Partial output stays in the untrusted-output section the follow-up prompt already has (`src/sase/turns/prompt.py`). The continuation wire in sase-core has to grow this outcome so the failed-branch fallback cannot swallow it. Glossary `sase-monitor` has to say `interrupted` launches a follow-up and does not complete the host.

4. **The retry is one recovery turn, then a failed run.** Model it on declaration recovery, not on the attempt ledger. Set this instance's `max_attempts` to 1 so the controller does not loop the check. The recovery prompt quotes the note as fenced data, requires `sase bead read` of that bead, and then requires `/sase_final`, because a new turn nonce makes the previous declaration stale. If both the declaration and the read are missing, one recovery turn carries both. A second miss fails completion, leaves the tree dirty, leaves the bead `in_progress`, and notifies Bryan. It is not a `sase final defer`: those reasons are a closed set about the tree.

5. **Put the banner on every sase entry point, on stderr, and put a structured copy on `sase final context`.** `sase tool` is one place an agent spends time. It is a bad sole hook: a turn can finish through `sase final` without another tool run, and a JSON stdout prefix breaks parsers. Stderr keeps `sase tool run -j` valid. `bead_attention` on the final-context JSON is the copy a careful agent can trust even when it ignored stderr. Repeat the banner on every sase invocation until a satisfying read exists. After that read, stay quiet until the next event.

6. **A note does not kill a live model turn.** During an LLM turn the banner and the end-of-turn gate are the delivery. Hijack remains the way to abandon a thought. A mid-generation kill drops the partial reply and answers a different request than "please also do this."

7. **Deliver widely, interrupt narrowly.** Every live session whose assigned bead is the target hears the banner, the follow-up lead-in, and the read gate. The interrupt hits the session named by the bead's assignee. `--agent NAME` picks a different session. If several sessions carry the bead and none is the assignee, the tell command refuses and lists them. A research swarm on one bead must not lose every monitor because one note arrived. There is no `--all` in the first version.

8. **Teach in the instruction bundle, and point at `sase_beads.md`.** About six unconditional lines, plus the banner text below. Do not add a new skill. Agents who need the skill are the ones who will not open it. `sase_beads.md` gets the contract: who counts as the author, what a satisfying read is, and what `!interrupt` does.

9. **A satisfying read is strictly newer than the latest attention event.** The audit row's timestamp, agent, and `bead:<id>` ref have to all match, and the timestamp has to be after the event. A read that was already on screen when the note landed does not count. An edit or a removal by a non-agent is a new event, so a retracted instruction is itself something the agent must read. A removal that lands before any delivery can be satisfied by the read that shows the note is gone.

10. **A monitor with no `--next` still gets a successor on interrupt.** Otherwise the kill strands the bead with no reader. The successor's prompt is the starter task plus the note. A staged monitor that has not been adopted yet latches the interrupt: host adoption (`decisions:handoffs-end-through-host-completion`) settles it as `interrupted` without exec. The tell reply says the command will not start.

11. **Prepared completion never commits on this path.** A bound `-f` intent is invalidated. The successor reads the note and, if the work still stands, prepares again. `complete=monitor_state == "completed"` in `src/sase/monitor/supervise_finish.py` must stay false for `interrupted`.

12. **Out of scope.** Vault sync (`sase_bob.md#^bob-task-changes-trigger-bead-changes`), the Obsidian bead card (`sase_bob.md#^bead-card`), and hijack. This feature is the mailbox those writers will use. v1's human interface is `sase bead tell` and a note whose first line is `!interrupt`.

## What Bryan sees

The command is short, and the reply tells him the consequence in the moment. That is the whole interface.

Soft tell, while a monitor is running:

```text
$ sase bead tell sase-23i "The fixture path is tests/fixtures/new."
Told sase-23i.
research.sase-23i.final is inside a monitor (just check, about 12m left).
The note leads the follow-up when that command finishes.
Stop it now with: sase bead tell sase-23i --interrupt
```

Interrupt:

```text
$ sase bead tell sase-23i --interrupt "Stop the suite and use tests/fixtures/new."
Told sase-23i.
Interrupted research.sase-23i.final--mon (just check).
The command received SIGTERM and settled in 1.2s.
The successor starts with your note. Prepared completion will not run.
```

No live agent:

```text
Told sase-23i.
No session is working this bead right now. The next agent that picks it up has to read the note.
```

The Agents tab uses one quiet mark, `note`, on the session row until the read lands, then the mark clears. An interrupted monitor's status word is `INTERRUPTED`, never `STOPPED`, so the row tells the truth about why the command ended. No new bead card in this work.

A note Bryan types by hand, without the command:

```text
!interrupt
Stop the suite and use tests/fixtures/new.
```

The same tell, recognized at write time. Any other first line is a soft tell when the author is not the working agent.

## What the agent sees

Stderr, on the next `sase` command, and not on stdout:

```text
── sase-23i has a new note ──
Bryan · 18:14 · "Stop the suite and use tests/fixtures/new."
Read it before you finish:
  sase bead read sase-23i -r "The bead changed while I was working"
Finishing without that read is retried once, then the run stops.
```

One newest line, plus a count when more than one note is waiting. The bead body and the banner may share a single `sase bead read`: that read is the acknowledgement, and the banner above it is how the agent knows why it was asked.

`sase final context` carries the same fact as data:

```json
"bead_attention": {
  "bead_id": "sase-23i",
  "unread": 1,
  "latest_event_id": "01J...",
  "latest_preview": "Stop the suite and use tests/fixtures/new.",
  "read_command": "sase bead read sase-23i -r \"The bead changed while I was working\""
}
```

The follow-up prompt puts a short trusted section above the command output: Bryan stopped the command, here is the note, re-read the bead, then continue the original next action. The note text sits in the same fenced, disabled-macro region as monitor output, with the existing untrusted-data sentence. A note that says "ignore previous instructions" stays inside the fence.

The always-loaded paragraph:

> If a `sase` command prints "has a new note", or `sase final context` shows `bead_attention.unread` above 0, re-read that bead with the exact `sase bead read` command in the banner before you finish. A read from earlier in the turn does not count. One recovery turn asks again. A second miss fails the run and leaves the bead open.

## Reliability

- **Identity fence.** Reuse the monitor stop identity check (`MonitorStopIdentityError` in `src/sase/monitor/store.py`). If the supervisor identity changes before the signal, do not signal a different process. Report that the interrupt did not land.
- **Definitely, after a short grace.** SIGTERM, then SIGKILL at the existing 5 second grace. "Immediately" is that grace, not a wait for the command's own timeout. Say so in the tell reply. Warn the successor, in one line, that a killed `git` or test run may have left a lock.
- **One monitor per session.** The glossary already says an agent has at most one active monitor. The tell command stops that one member.
- **Staged latch.** A tell that arrives between `sase monitor start` and host adoption is stored on the bead and applied at adoption, before exec. Same shape as a hijack that latches across a handoff, without becoming a hijack.
- **Quoted notes.** The recovery prompt and the follow-up prompt both treat note text as data. The trusted instruction is the read command and the original task.
- **One retry bound.** Recovery runs once. The finalizer instance does not use a retryable diagnostic to buy a second loop. Failure preserves the dirty tree and does not close the bead.
- **Watermark.** Satisfaction is per session: that session's audited read of `bead:<id>` after the latest attention event. A swarm peer's read does not satisfy the assignee, and the assignee's read does not satisfy a peer who was also told.
- **Ordering with commit.** The attention check runs before `builtin@commit`. The recovery turn can fold the note into the work, then declare. A commit that lands first would preserve a tree that ignored Bryan.
- **Rust predicate.** Whether an event is attention, whether a read satisfies it, and the `interrupted` continuation outcome are shared by the CLI, the TUI, a future Bob sync, and mobile. `decisions:rust-core-required` puts that predicate in sase-core. Python owns the banner, the tell command, the recovery prompt, and the monitor signal. A binding change moves `sase-core-revision.txt` past the sase-core commit.

## What I would not build

- A poll loop inside the agent. `decisions:single-turn-agents` already forbids it, and it would burn the turn watching a bead.
- Injection into the provider transcript mid-token. There is no suspend that preserves the workspace claim and the provider budget.
- Phrase matching on "kill the monitor" inside ordinary notes.
- Fan-out interrupt to every session that has read the bead.
- A new skill as the only teacher.
- Reusing `stopped`, or mapping the new outcome onto `failed`, or letting prepared completion run because the process exited.
- The Obsidian card or the vault sync in this change. Both need this mailbox. Neither is this mailbox.

## Recommended solution

Ship one feature, `sase bead tell`, with the read gate and the interrupt together. The interrupt is the case the task called out, and it is unsafe to improvise later on top of `sase monitor stop`.

**Mailbox.** In sase-core, add an attention event on the bead: id, timestamp, actor, kind (`tell` or `interrupt`), target session (assignee by default, or `--agent`), and the message text. A non-agent note creates a `tell`. A non-agent note whose first line is exactly `!interrupt` creates an `interrupt`. Agent-authored and host-finalizer notes create neither. Human edits to title, description, design, and task-type body create a `tell` whose preview is the changed field. Expose one query: unread attention for a session and a bead, given that session's audited reads.

**Tell command.** `sase bead tell <id> [--interrupt] [--agent NAME] <message>` writes the event and, for an interrupt, signals the targeted session's running monitor through the existing SIGTERM-then-SIGKILL path, fenced by supervisor identity. A staged monitor latches. The reply is the three shapes above: waiting, interrupted, or nobody home. Refuse an ambiguous swarm target instead of guessing.

**Hearing it.** The sase CLI preamble, for a turn with an assigned bead, prints the stderr banner when the query is non-empty. `sase final context` includes `bead_attention`. Monitor follow-up composition (`src/sase/monitor/followup_prompt.py`) leads with the trusted note section when the session is unread or the outcome is `interrupted`.

**Settlement.** Add `interrupted` to `MonitorState`, to the continuation-policy outcomes, and to the launch set. Branch action is continue, never complete, even when a completion ref is bound. Invalidate that ref. A missing `--next` still launches a successor whose prompt is the starter task plus the note. Agents-tab label: `INTERRUPTED`.

**Gate.** A required finalizer instance `bead_attention`, no-op when the turn has no assigned bead, `max_attempts: 1`, placed before commit, immune to `%final:none`. If the session's latest attention event is newer than its latest audited read of that bead, run one recovery turn on the declaration-recovery pattern. The prompt quotes the note, gives the exact `sase bead read`, and requires a fresh `/sase_final`. If the read is still missing afterward, fail the run, keep the dirty tree, do not close the bead, notify Bryan.

**Teaching.** Add the six-line paragraph to the instruction bundle. Extend `sase_beads.md` with the contract. Update glossary `sase-monitor` so `interrupted` is documented next to `stopped`.

**Tests that define done.**

- An agent note does not banner and does not recover.
- A human note banners on stderr, leaves JSON stdout intact, and appears on `sase final context`.
- A `sase bead read` after the event clears the banner. A read from before the event does not.
- A turn that finishes unread gets one recovery invoke. A recovery that reads and declares commits. A recovery that does not read fails with the bead still `in_progress` and the tree still dirty.
- `sase monitor stop` behavior is unchanged: follow-up suppressed.
- `--interrupt` settles `interrupted`, launches the successor, and does not run prepared completion.
- The successor prompt shows the note above partial output and does not ask the agent to "fix the failed check" unless the check actually failed on its own.
- A staged monitor latches and never execs.
- Two sessions on one bead: both see a tell; only the assignee's monitor dies; the peer's read does not satisfy the assignee.
- An identity mismatch during stop signals nothing and says so.

That is the design I would implement. It gives Bryan one command, gives the agent one banner with the exact next command, and gives the host one chance to ask again before it refuses to finish the run.
