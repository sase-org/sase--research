# Talking to a running agent through its bead

Research report · researcher cld · 2026-12-22 · bead `sase-23i`

## Short answer

**Yes, build it, but not quite as written.** The bead is the right place to talk to a running agent: it already holds the scope, has history, and has audited reads. Five things in the plan need to change:

1. **Bob edits don't reach the bead today.** sase-bob copies the task into the bead once, before launch. Nothing copies later edits. Until that is fixed, the rest of this feature does nothing for Bob tasks.
2. **`sase tool` is the wrong main channel.** In the last week, 72% of agent turns never ran it. Only 5% never ran any `sase` command. Put the message on every `sase` command.
3. **"Any change" is too noisy.** 82% of in-progress beads got an event from someone other than their agent, mostly automatic link records. About 9% got a change that matters.
4. **Stopping a monitor today also cancels its follow-up.** The agent would go silent instead of hearing you. You need a new "interrupted" outcome that stops the command and starts the follow-up at once.
5. **Failing the run must not lose work.** If an agent never reads your change, commit its work, keep the bead open, and mark the run failed.

## What I found

### The missing link: Bob to bead

`sase-bob` renders the task into the bead's `bob_task` field when it drafts the bead. After launch, intake ignores edits to the task (it can only hold a request that hasn't launched), and harvest only looks for the result. The dispatch docs also say a dropped task's live worker "runs to completion and is never killed."

This was deliberate. The earlier delegation design says a task edited mid-run is "judged against its snapshot," with drift shown on the chip ([delegation design](bob_sase_delegation_design/bob_sase_delegation_design.md)). Your new goal reverses that, so it deserves its own decision record.

Most of the parts exist: `bob agents requests -t <locator>` reads one task whether or not it is tagged, sase-bob has a content digest of the rendered task, and the Rust `issue_updated` event can already carry new field values. What's missing is a tick stage that uses them for launched tasks.

### Which commands agents actually run

I measured 1,141 agent turns from December 16–22, across all projects on athena. "Wait" is how long a change would sit unseen if it landed at a random moment in the turn.

| Channel | Turns that never use it | Typical wait (median) | Slow case (90th percentile) |
| --- | --- | --- | --- |
| `sase tool` only | 72% | 5.2 min | 18.8 min |
| Any `sase` command | 5% | 2.1 min | 11.4 min |
| Any tool call at all | – | 0.4 min | 3.6 min |

Any `sase` command is the best first step because it works for every provider. The last row shows what provider hooks could add later. (Muse is left out because its logs don't record command text.)

### How noisy "any change" is

I replayed 449 in-progress periods from this project's bead store since November 22.

| What happened while the bead was in progress | Periods | Share |
| --- | --- | --- |
| Any event at all | 443 | 99% |
| An event from someone other than the assigned agent | 370 | 82% |
| A note, field, or dependency change from someone else | 39 | 9% |

Even the 9% includes false alarms. SASE's own "NO COMMIT (unexplained)" notes are recorded **under your email address**, so an event's author can't tell you apart from the host. Events need an explicit origin: human, agent, bridge, or host.

### Monitors are worth interrupting

Of 445 finished monitors with a recorded duration, 41% ran over 10 minutes and 20% over 30 minutes. The longest 10% ran 48 minutes or more. Waiting for those to finish defeats the purpose of telling an agent to change course.

Two details matter:

- `sase monitor stop` never launches the recorded follow-up. The code treats `stopped` as cancelled.
- A monitor with a **prepared completion** can commit and close the bead with no agent turn at all. A change that lands during that monitor would be skipped silently. Neither requirement covers this.

### Other gaps

- **Some agents aren't linked to their bead.** About 195 of 1,359 runs (14%, by name matching) are named after a bead but carry no bead ID. This run is one: `research.sase-23i.cld` has none. Most are later turns in a session, or swarm members.
- **Bead stores are separate clones.** Each workspace has its own, refreshed in the background with a 120-second limit. An agent checking its own clone can miss an edit that has already landed.
- **Plugin finalizers can't do the retry.** The executors for `builtin@command` and plugin finalizers don't get the model provider, so they can't give the agent another turn. The built-in declaration recovery can, and already allows exactly one.
- **Reads are tracked, but not what was read.** The audit row stores who, when, and why. It doesn't store which version of the bead was shown.

### How other tools do it

GitHub's Copilot SDK injects a steering message "before the next LLM request within the current turn." If the turn ends first, the message moves to the next turn, and a successful send "confirms acceptance, not that the recipient has consumed the message" ([Copilot SDK](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/steering-and-queueing)). OpenClaw keeps steering and interrupting separate: a steer lets a running tool finish, and only `interrupt` aborts the run ([OpenClaw](https://docs.openclaw.ai/concepts/queue-steering)).

I'm borrowing three ideas: deliver at the next safe point, keep "tell" and "interrupt" separate, and never show "sent" as "read." Kubernetes supplies a fourth: compare the version that exists with the version last observed ([API conventions](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-architecture/api-conventions.md)).

## The design

```mermaid
---
title: "How does an edit reach a running agent?"
accTitle: "Path of a bead change to a running agent"
accDescr: "A material change raises a signal. The agent sees it at its next sase command. An interrupt also ends a running monitor. Completion checks for unread changes and gives one recovery turn."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TD
  EDIT["`**Bryan edits the bead**<br/>from Bob, CLI, or TUI`"]
  Q1{{"`**Marked INTERRUPT?**`"}}
  MON["`**Monitor interrupted**<br/>follow-up starts now`"]
  NUDGE["`**Nudge**<br/>next sase command`"]
  READ["`**Agent reads changes**<br/>sase bead read --new`"]
  Q2{{"`**Unread at the end?**`"}}
  REC["`**One recovery turn**<br/>read, then act`"]
  DONE["`**Normal completion**<br/>commit, close if done`"]
  FAIL["`**Commit, keep bead open**<br/>run marked failed`"]
  EDIT --> Q1
  Q1 -->|"Yes, and a<br/>monitor is running"| MON
  Q1 -->|Otherwise| NUDGE
  MON --> READ
  NUDGE --> READ
  NUDGE -.->|"agent ignores it"| Q2
  READ --> Q2
  Q2 -->|No| DONE
  Q2 -->|Yes| REC
  REC -->|"read"| DONE
  REC -->|"still unread"| FAIL
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class EDIT,MON,NUDGE,READ,REC focus
  class Q1,Q2 decision
  class DONE,FAIL outcome
```

*A normal edit waits for the agent's next `sase` command, an interrupt also ends a running monitor, and completion catches anything still unread.*

### 1. What you do

| You want to | In Bob | Anywhere else |
| --- | --- | --- |
| Tell the agent something | Edit the task, or add a note or requirement | `sase bead note <id> "…"` |
| Interrupt its monitor | Start the note with `INTERRUPT:` | `sase bead note <id> --interrupt "…"` |
| Stop the agent | Not this feature | Hijack or kill, as today |

`INTERRUPT:` follows the shape of Bob's `TODO:` marker, is easy to type or dictate on a phone, and needs no new symbol. I avoided `NOW:` because `#now` already means something in Bob, and `!` and `%` because capture uses them.

**Bob won't be instant.** Vault sync (about 15 seconds), the 60-second tick, and the 60-second settle check add up to roughly 2.5 minutes at worst. The settle check stops an agent from acting on a half-typed sentence, so keep it. For a true "right now," use the CLI, or a TUI or Telegram action built on it.

### 2. What the agent sees

The first `sase` command after a change ends with this on stderr:

```text
✎ BEAD CHANGED · sase-23i · 2 unread updates from Bryan
    + Requirement 3 added     18:12
    ~ Requirement 1 edited    18:14
  Read them before you continue:
    sase bead read sase-23i --new -r "<why>"
```

Later commands print one line until the agent reads the changes:

```text
✎ sase-23i · 2 unread updates → sase bead read sase-23i --new -r "<why>"
```

Rules that keep this dependable:

- **Print last, on stderr, and never change the exit code.** JSON on stdout stays valid.
- **Name the change; don't quote it.** The text arrives only through the audited read. That keeps the read record honest and keeps task text out of a host message.
- **Fail quietly.** If the check breaks, the command still works. Completion is the safety net.
- **Print only for the agent.** Skip people, monitored commands, and automation.

### 3. Reading

`sase bead read <id> --new` shows only what changed since this agent last looked, with old and new text for edits. A normal full read also counts and puts the changes first. A read clears only what it displayed, so a `compact` status check doesn't clear an unread note.

"Seen" is stored per agent session as a set of content digests: one per field and one per note. **Don't use timestamps.** Bead events can merge in late with earlier times, and a "newer than" check would skip them. [Earlier channel research](../202609/family_channel_delivery/family_channel_delivery.md) reached the same conclusion.

### 4. What counts as a change

| Must be read | Never nudges |
| --- | --- |
| Title, description, design, Bob task text, feedback | Links and references |
| Notes added, edited, or removed by someone else | Assignee and bookkeeping status changes |
| Attachments and new blockers | `+1`s, snoozes, returns |
| Bead closed, cancelled, or reopened by someone else | Notes written by SASE itself |
| | The agent's own changes |

### 5. Interrupting a monitor

1. Save the interrupt request first, so a crash can't lose it.
2. Check that this is still the same monitor process, using the identity checks and lock that Hijack uses.
3. Stop the command with the existing sequence: ask it to exit, wait 5 seconds, then force-kill its process group.
4. Record the monitor as `interrupted`. Don't use `stopped` (no follow-up) or `failed` (misleading triage).
5. Start the recorded follow-up once, with the bead change at the top and a warning that the command's partial output proves nothing.

Edge cases:

- If the monitor finishes first, its normal follow-up starts and carries the nudge.
- If the monitor is staged but not started, skip the command and go straight to the follow-up.
- If no follow-up was recorded, use a default: read the changes, then continue the bead.
- **One exception to "definitely":** SASE's own epic-launch monitors. Killing one could leave an epic half launched, so the interrupt waits and says so.
- Only people can interrupt. Agents can't use `--interrupt` in the first version.

### 6. The completion check

Build this into the completion controller, next to declaration recovery. A separate finalizer couldn't give the agent its retry, and an optional one could be switched off with `%final:none`.

1. **Free fix, same turn.** `sase final context` lists unread changes, and `sase final submit` and `sase final prepare` refuse until they're read. Most misses should end here with no extra turn.
2. **One retry.** If the turn ended with changes unread, the host opens one recovery turn. Unlike today's declaration recovery, this turn may edit files, because reading a change can mean more work.
3. **Then fail safely.** Commit the work, force the bead to stay open, mark the run failed, and notify you.

Prepared completions run the same check before committing. If something is unread, they start the recovery follow-up they already have for other failures.

**There has to be a cutoff.** Refresh the store once when finalizing starts and check against that version. A later edit is marked "too late" and offers **Redo**. It doesn't fail a run that never had a chance to see it.

This proves the agent was *shown* the change, not that it obeyed. No finalizer can prove obedience, and the UI shouldn't suggest otherwise.

### 7. What you see

Put a small receipt on the Bob agent card and the TUI bead view:

| State | Meaning |
| --- | --- |
| `✎ Sent 18:12` | The bead has your change |
| `✎ Shown 18:13` | A nudge was printed |
| `✓ Read 18:14` | The agent opened it |
| `⚠ Too late` | It arrived after finalizing began · **Redo** |

This is what makes it feel like a conversation. Without it, you'd be typing into a void.

### 8. Teaching agents

Don't add a new skill, because an agent has to open a skill before it helps. In order of value:

1. **The nudge itself**, which contains the exact command.
2. **The worker prompt and sase-bob's bead description**: "Bryan may change this bead while you work. If a command says BEAD CHANGED, read it before continuing."
3. **One or two lines** in `/sase_final` and `/sase_monitor`, where agents are about to commit to something.
4. **A short core memory note**, only if the first three aren't enough.

## Changes to your requirements

| You asked for | I recommend | Why |
| --- | --- | --- |
| Any change triggers a message | Only changes that matter, from someone else | 82% of beads would nudge; about 9% should |
| Message from `sase tool` | Message from every `sase` command | 72% of turns never run `sase tool` |
| Kill the monitor immediately | Interrupt it and start the follow-up | A plain stop leaves the agent silent |
| "Definitely" kill | Yes, except SASE's own epic-launch monitors | Avoids half-launched epics |
| Add or modify a finalizer | Build it into the completion controller | Plugin finalizers can't open a retry turn |
| Fail after one retry | Same, but commit first and keep the bead open | Uncommitted work is lost work |
| *(not mentioned)* | **Added:** copy Bob edits into the bead after launch | Nothing works for Bob tasks without it |
| *(not mentioned)* | **Added:** check prepared completions | They can close a bead with no agent looking |
| *(not mentioned)* | **Added:** link every session and swarm turn to its bead | About 14% of runs have no link |
| *(not mentioned)* | **Added:** receipts and a "too late" state | Otherwise you can't tell whether it landed |

## Risks

- **Privacy.** This project's bead store is public. Today a Bob task is published once, at launch. With live updates, anything you type under a running task could be public within minutes. Every update must pass the same privacy and attachment checks as the first copy, and the card should show 🌐.
- **Helper agents.** A native helper shares its parent's identity, so it could read a change and clear it without telling the parent. `sase final context` should list every change read this turn, so the parent sees it anyway.
- **Recipe edits.** Changing the task's `sase` block mid-run can't affect an agent that has already launched. Say so on the card.
- **Scope churn.** Easy steering invites constant steering. Changes that arrive close together should become one nudge.

## Alternatives I considered

- **Provider hooks, which inject text after any tool call.** This would be the fastest channel, and both [Claude Code](https://code.claude.com/docs/en/hooks) and [Codex](https://developers.openai.com/codex/hooks) document it. I didn't confirm it works in their headless modes, and I didn't check the other providers. Good later add-on; wrong foundation.
- **Codex's `turn/steer`.** This is true mid-turn input, but it needs the [Codex app server](https://developers.openai.com/codex/app-server) and helps only one provider.
- **Hijack, then Continue.** This works today and is the right tool for stopping an agent. It's too heavy for "also handle empty input."
- **A separate message channel.** More general, and [studied before](../202609/family_channel_delivery/family_channel_delivery.md). It splits the scope across two places. Revisit it if you want to message agents that have no bead.
- **Restart the agent on every edit.** Simple, but it throws away good work.

## Recommended solution

**Make the bead the way to talk to a running agent.** Shared logic (what changed, what counts, what has been seen) goes in `sase-core`, as `decisions:rust-core-required` calls for. sase-bob only copies Bob edits in and receipts out.

When a bead changes, the host writes a small local signal file. Each `sase` command compares that file with the session's "seen" record, so the check never needs a git fetch. The signal is only a hint; completion refreshes and checks the real store.

Build it as one epic, in this order:

| Phase | Delivers | Size |
| --- | --- | --- |
| 1. Core | Change rules, event origin, "seen" record, `bead read --new`, bead links for every turn | large |
| 2. Nudge | Signal file, message on every `sase` command, worker-prompt text | medium |
| 3. Bob sync | Copy edits to launched tasks into the bead, with privacy checks | medium |
| 4. Completion | Submit refusal, one recovery turn, safe failure, prepared-completion check | large |
| 5. Interrupt | `interrupted` outcome, `--interrupt`, `INTERRUPT:` in Bob | large |
| 6. Receipts | Agent card and TUI states, "too late" with Redo, skill text | medium |

**Phases 1–3 already deliver your goal:** you edit a task, and the running agent finds out. If you want to stop and evaluate, stop there. Ship phase 4 before phase 5, so an interrupted agent can't finish without reading why.

Test these before trusting it:

- An edit during a turn, a monitor, a staged monitor, and a prepared completion each reaches the agent exactly once.
- An interrupt that races a finishing monitor starts one follow-up, never two or zero.
- A late-merged event with an old timestamp still shows as unread.
- An agent that ignores everything gets one retry, and its work is still committed.
- A private link added mid-run never reaches a public bead.

### Decisions for you

1. **Should notes from other agents require a read?** I recommend yes. They're rare, and they often report breakage in the same work.
2. **Should cancelling a bead also interrupt its monitor?** I recommend not at first. Nudge only, and keep Hijack for stopping.
3. **Is `INTERRUPT:` the word you want?** It matches the flag and the monitor state, but it's your syntax to live with.

## Evidence and limits

**Code read:** sase `160f0aa4b7`, sase-core `c93dba56`, sase-bob `e164684`, bob-cli `d28bf06f`.

- Launch-time copy only: sase-bob `docs/dispatch.md`, `src/bob_sase/draft.py`, `src/bob_sase/harvest.py`, `src/bob_sase/intake.py`
- `stopped` cancels the follow-up: `src/sase/monitor/outcome_policy.py`, `src/sase/main/monitor/stop.py`
- Stop sequence and 5-second grace: `src/sase/procs/supervisor.py`
- Finalizer executors and the single recovery turn: `src/sase/finalizers/executor.py`, `controller_cycle.py`, `declaration_recovery.py`
- Read audit fields: `src/sase/artifact_read_log.py`
- One shared exit point for every command: `main()` in `src/sase/main/entry.py`
- Bead ID lookup: `src/sase/bead/assigned_bead.py`

**Decisions consulted:** `single-turn-agents`, `handoffs-end-through-host-completion`, `host-owned-completion`, `rust-core-required`, `helpers-return-roots-declare`, `adapters-normalize-harnesses`, `corpus-before-mechanism`, `hold-pull-fail-open`. This design fits all of them. It needs one new record, because it reverses "a task edited mid-run is judged against its snapshot."

**Limits of the measurements:**

- Turn data covers one week on one machine. I found commands by pattern matching, and I timed waits to when a command *starts*. The nudge prints when it *ends*, so real waits are somewhat longer.
- Only 445 of the 1,500 most recent monitors had a recorded duration.
- "From someone else" compares event authors with the assigned agent's name. The 9% is therefore approximate, and some of it is SASE's own notes.
- The 2.5-minute Bob delay is added up from documented intervals, not timed.
- The hook and steering facts come from vendor docs. I ran no live tests of them.
- My timing checks added three extra read records to `sase-23i`.
