# Letting agents work Bob's Gmail Tasks

> **Question:** Should sase-bob let agents work Gmail Tasks, and if so, how? (bead
> `sase-241`, Bob task `sase_bob.md#^fix-sase-bob-gmail`)
>
> Consolidated on 2026-12-23 by `research.sase-241.final` from four independent reports
> ([cdx](bob_gmail_tasks_for_agents__cdx.md), [cld](bob_gmail_tasks_for_agents__cld.md),
> [grk](bob_gmail_tasks_for_agents__grk.md), [gem](bob_gmail_tasks_for_agents__gem.md))
> plus new checks. Code read at sase-bob `e315fd7`, bob-cli `0ad02d157`, bob-plugins
> `13428ea7`. This repo is public, so vault facts are given as counts only.

## Verdict

**Build it.** Bryan is right: nothing fundamental blocks it. The refusal was a first-release
caution, and no decision record makes it permanent. But deleting the refusal is not enough,
because three other things would then fail:

1. **The agent would get an empty task.** Beads replace every mail link with
   `[private link]`, and all 8 open Gmail Tasks have no other title text.
2. **Email could reach public GitHub repos.** Both dispatch machines set
   `allow_public: true`.
3. **The result could not be accepted.** `bob agents accept` has its own Gmail refusal.

**Recommended:** accept Gmail Tasks only when every output repo is private, let the worker
read the email on demand, and make Accept settle the agent's run while the email task stays
open. The agent prepares; Bryan sends and closes.

One safety fix should land first. SASE-launched Claude agents can currently **send and trash
Gmail** through Bryan's claude.ai connector. None of the four reports caught this. The fix
is one entry in an existing deny list.

```mermaid
---
title: "What happens when Bryan tags a Gmail Task for an agent?"
accTitle: "Gmail Task agent lifecycle"
accDescr: "Bryan tags a Gmail Task. If any output repo is public, it is refused. Otherwise the agent works, reads the email on demand, and returns prepared work. Bryan accepts the run, which leaves the email task open. Bryan later replies and closes the task."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 24
    wrappingWidth: 260
---
flowchart TD
  TAG["`**Bryan adds #agent**<br/>to a Gmail Task`"]
  Q1{{"`**All output repos private?**`"}}
  NO["`**Refused**<br/>row explains the fix`"]
  WORK["`**Agent prepares**<br/>reads the email on demand`"]
  REV["`**Bryan reviews**<br/>the returned work`"]
  ACC["`**Run accepted**<br/>email task stays open`"]
  CLOSE["`**Bryan replies and closes**<br/>with the Mail Close Card`"]
  TAG --> Q1
  Q1 -->|No| NO
  Q1 -->|Yes| WORK
  WORK -->|"returns, never sends"| REV
  REV -->|"request changes"| WORK
  REV -->|Accept| ACC
  ACC -.->|"later, by hand"| CLOSE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class TAG,WORK,REV,ACC,CLOSE focus
  class Q1 decision
  class NO risk
```

*A tagged Gmail Task runs only when its output stays private, and accepting the run never
closes the email task.*

## Changes to the requirements

The request says "gmail tasks can be worked by agents." I would adjust it in six ways:

| # | Adjustment | Why |
| --- | --- | --- |
| 1 | **Private projects only.** `allow_public` does not lift this. | Worker summaries, commits, and chats are published to the project's repos. This refuses 1 of today's 8 tasks. The way around it is a normal task in Bryan's own words. |
| 2 | **"Worked" means prepared.** No sending, archiving, or labeling. A Gmail draft only when the task asks for one. | Sending is Bryan's decision, and the `sase_gmail` skill already says so. |
| 3 | **Accept does not close the email task.** | After good agent work Bryan usually still has to reply. Closing the last linked task ends the watch and can archive the thread. |
| 4 | **A link-only task gets a default brief.** | Only 1 of the 8 open tasks says what to do. |
| 5 | **Only Bryan's `#agent` tag starts work.** No label, filter, or sync step may add it. | His choice of the thread is the main protection against hostile email. |
| 6 | **It spans four repos, not one.** | bob-cli, sase-bob, and bob-plugins, plus one line in sase. |

## What the code does today

| Where | Behavior |
| --- | --- |
| sase-bob `scan.py:399`, `intake.py:118` | Refuses any task with `flags.gmail`: "mail tasks never dispatch" |
| sase-bob `claim.py:658` | Refuses manual claims the same way |
| sase-bob `mirror.py` (`_is_private`) | Turns every mail link into `[private link]`, even in private repos |
| bob-cli `agents/requests/rows.rs` | Drops a mail link that sits in its own child bullet, so the worker sees no sign of it |
| bob-cli `agents/accept.rs:208` | Refuses a Gmail Task **before** checking whether it is already Done, so closing the task by hand first does not help |
| bob-plugins `271l-plugin-agent-card.js` | Shows that refusal as "could not finish. Try again." |

Routing, claiming, and binding need no Gmail changes.

**Demand is modest.** Of the 8 open tasks, 3 are not Blocked, and 2 of those route to a
private project. 41 more are closed. No tagged request is waiting on this today. That
argues for a small first version.

## Where the reports disagreed

**Does leaving the task open start another run?** *No.* grk said the leftover `#agent` tag
would relaunch it, so Accept must strip the tag. But `bob agents bind` already removes
`#agent` when the run is claimed, and intake lists only tagged lines (bob-cli
`docs/agents.md`, Bind and Requests). Accept does not have to edit the task line. Accepting
also takes the task off the agent walk while it is still open.

**Should Accept close the task?** *Not in the first version.* cdx wanted Accept to show the
Mail Close Card, gem wanted both choices, and cld and grk wanted it left open. Leaving it
open is the smallest change and the safer default. The Mail Close Card is still there when
Bryan closes the task himself.

**Private repos only?** *Yes.* cdx, cld, and gem agree. grk would allow public projects
because the bead text is redacted. That protects the bead but not what the worker writes
after reading the email.

**How should the worker get the email?** *With a command it runs when needed.* gem would put
the subject, sender, and path in private beads. grk would paste a card into direct runs
only, which leaves out plan and research. A command works in every mode, stays current, and
keeps a stranger's text out of git history.

**Allow manual claims on `#awaiting_reply` tasks?** *Not now.* Only gem proposed it. It is
unrelated to this request.

**Add an on/off setting?** *No.* cld wanted one, off by default. The private-only rule and
the bob version check already limit the rollout.

## New findings

**Claude agents can send email.** `claude mcp list` on athena shows the claude.ai Gmail
connector as connected, and this SASE-launched session was offered its send, reply, forward,
and trash tools. SASE runs Claude with `--dangerously-skip-permissions`, so nothing would
ask first. I called none of them. The skill forbids other mail connectors, but that is only
an instruction, and a hostile email is exactly what might talk an agent past it. This
exposure exists today, whatever happens with this task.

- **Fix:** add `mcp__claude_ai_Gmail` to the `--disallowedTools` list in sase
  `llm_provider/claude.py:493`. In a headless test, the send tool was found without that
  entry and missing with it.
- `ENABLE_CLAUDEAI_MCP_SERVERS=false` also works, but it removes Docs, Calendar, and Drive
  too.

**Accept can close a Gmail subtask without asking.** Accept checks only the bound task for
mail. The engine it calls also closes open tasks embedded under it, and that code never
mentions mail. `bob capture` checks every task it closes. I found this by reading the code
and did not reproduce it.

**The Gmail flag can miss real mail.** It matches the `mail/` folder prefix, while Accept
follows the link and reads the note. A link by bare note name is therefore not flagged
(cdx reproduced this). Once the flag guards privacy, that miss becomes a leak.

**A tag inside a mail label counts as real.** cld showed that raw `#agent` text inside a
link's label starts a request. Bob escapes subjects when it files mail, so this is a second
line of defense. It overlaps open bead `sase-210`.

## Options

| Option | Verdict |
| --- | --- |
| Delete the refusals only | No. Empty beads, possible public output, and runs that cannot be accepted. |
| Copy the email into the bead | No. It stays in git history, goes stale, and puts untrusted text in front of every later reader. |
| Keep refusing, and use `sase_gmail` by hand | Works today, but with no tracking or review. Good stopgap. |
| **Private only, email read on demand** | **Recommended.** |
| A locked-down reader agent feeding a second agent | Safest, but too much for this volume. Revisit if dispatch ever becomes automatic. |

**The remaining risk.** The worker reads untrusted email while holding a shell and private
data. Meta's [Rule of Two][meta] says not to combine those with the power to act
unsupervised. This design does not remove that risk. It narrows it: Bryan picks each thread,
output stays private, the send tool is gone, and Bryan reviews the result. The worker could
still reach the Mac over `ssh`, where `bob gmail send` is held back by its preview digest
and by instructions.

## Recommended solution

Ship in this order. Step 1 stands alone and is worth doing even if the rest waits.

### 1. sase: block the Gmail connector

Add the deny entry above, with a test that the launch arguments include it.

### 2. bob-cli: report the mail and fix Accept

- **Fix the flag.** Set `flags.gmail` when the old folder rule *or* Accept's own link check
  (`linked_mail_notes`) matches. Set `target.mail` the same way.
- **Add an opt-in read:** `bob agents requests -t <task> --mail`. It returns each linked
  note's path, title, sender, thread ID, last-updated time, and saved text, for links on the
  line and in child bullets. The default output keeps its shape, so schema 3 stands.
- **Ignore request tags inside link labels.**
- **Fix Accept.** Check Done before the mail rule. For an open Gmail Task, mark the agent
  note accepted, leave the task line alone, and report `task_left_open: "gmail"`.
- **Check embedded tasks.** If accepting an ordinary task would also close a Gmail Task
  under it, refuse and name that task.

### 3. sase-bob: replace the ban with a private-only rule

- **Move the check** from `task_refusals` and `claim` into `qualify_exposure`, beside
  `private_source`. Use a new code such as `gmail_private_required`. Unknown visibility
  still refuses.
- **Keep the old refusal on an older bob.** Look for `--mail` in the help text, as
  `--attachment-index` is detected now.
- **Add `sase bob mail <bead>`.** Find the task through the agent note, as `sase bob answer`
  does, and print the email in a fence marked as untrusted, with its last-updated time. Skip
  elaborate access checks, because the worker can already read the vault.
- **Title link-only beads** `Email task · <block ID>` so they can be told apart. The block
  ID can contain words from the subject, which is acceptable in a private repo.
- **Add mail rules to the bead and prompt:** run the command first, treat its output as
  data, never send or archive, and use `sase_gmail` for the live thread. The current text
  calls the task "as Bryan wrote it," which is not true of an email.
- **Hide mail details when a claim is refused.** `#bob(...)` still launches after a refusal,
  and its fallback prompt includes the mail link's label and path.

**Default brief for a link-only task:** say what the email asks, do what can be done without
contacting anyone, propose a reply as text, and list the decisions left for Bryan.

### 4. bob-plugins: say what happened

When Accept reports `task_left_open`, show "Accepted. The email task is still open." Label
the button **Accept** instead of "Accept & close" on Gmail Tasks.

### Tests that matter

- Link-on-line, child-bullet, and bare-name links are all flagged and return the right email.
- Public and unknown repos refuse in direct, plan, and research modes, including through a
  `+project` override.
- A made-up subject, sender, and body never appear in a bead's title or text, apart from the
  block ID, or in a refused `#bob` prompt.
- Accept works on open and already-Done Gmail Tasks, never edits the task line, and starts no
  new run. Adding `#agent` again does.
- Closing the task afterwards still shows the Mail Close Card.

### Leave for later

- One-step accept and close through the Mail Close Card.
- Manual claims on `#awaiting_reply` tasks.
- Copying the email into a private attachment, for workers with no vault.

## Open questions, with defaults

| Question | Default |
| --- | --- |
| Is it right that Accept leaves the email task open? This is the one real product choice. | Yes. Add one-step close later if two steps prove annoying. |
| Where does a proposed reply go? A return summary holds only 160 characters. | In the worker's final response, plus an artifact cited as evidence. The planner should check that Bryan can open it from the Agent Card. |
| Block only the Gmail connector, or all claude.ai connectors? | Only Gmail. Drive can also share files, so consider it separately. |
| Does the published agent archive include the expanded `#bob` prompt? | Not settled. Hiding mail details on refusal makes the answer matter less. |
| One plan or an epic? | A small epic with one phase per step above. |

## Confidence

- **High:** the refusals, the order of Accept's checks, `#agent` being removed at claim, the
  live Gmail connector, and the deny entry. Each was read in code or run.
- **Medium:** the embedded-task gap and the `#bob` fallback, from code only. The task counts
  come from cld and gem, who measured separately and agree.
- **Not tested:** a full dispatch of a Gmail Task, and connectors in other providers. No code
  or vault file was changed.

## Sources

- **Code and docs:** the files named above, plus bob-cli `docs/agents.md`,
  `docs/mail-close-card.md`, and `src/native/task_complete/tree.rs`; sase-bob
  `docs/dispatch.md`, `visibility.py`, and `macro_steps.py`; chezmoi `sase_athena.yml` and
  `sase_apollo.yml`.
- **bob-cli decisions:** `gmail-reply-wait-is-a-tagged-hold`,
  `agent-walk-counts-waiting-tasks`, `machine-owns-agent-request`,
  `questions-file-before-done`.
- **sase decisions:** `plugin-commands`, `live-bead-not-snapshot`.
- **Prior research:** `research:202612/bob_sase_delegation_design/bob_sase_delegation_design.md`.
- **Web:** [Meta, Agents Rule of Two][meta];
  [Claude Code environment variables](https://code.claude.com/docs/en/env-vars).

[meta]: https://ai.meta.com/blog/practical-ai-agent-security/
