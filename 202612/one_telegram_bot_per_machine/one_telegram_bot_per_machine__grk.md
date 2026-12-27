# Telegram on every machine

**Question.** How should one Telegram chat approve plans, review agent output, and launch agents on athena, apollo, and the Mac, without a second bot poller?

**Recommendation.** Keep a single inbox on athena. Teach that inbox to launch and answer on other machines through the fleet that already exists. Let apollo and the Mac send only their own finished work, stamped with the machine that produced it. Do not run the Telegram receiver on more than one machine, and do not give each machine its own bot.

Each event takes one branch: unscoped chat stays on athena, a leading `@alias` launches through the fleet, a waiting decision is sent once by athena, and finished work is sent by the machine that produced it.

```mermaid
---
title: "Who speaks on the one bot?"
accTitle: "Telegram routing across Bryan's machines"
accDescr: "Each Telegram event takes one branch. Athena launches unscoped chat and sends each waiting decision once. A leading alias launches through the fleet. The machine that finished the work sends that result."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 10
    wrappingWidth: 180
---
flowchart TD
  Q1{{"`**What arrived?**`"}}
  Q2{{"`**Leading alias?**`"}}
  HOME["`**Athena launches**<br/>Unscoped chat stays home`"]
  FAR["`**Fleet launch**<br/>Run on that alias`"]
  ONCE["`**Athena sends once**<br/>One card per decision`"]
  OWN["`**Owner sends**<br/>Stamp that machine`"]
  Q1 -->|"Bryan's text"| Q2
  Q1 -->|"Waiting decision"| ONCE
  Q1 -->|"Finished work"| OWN
  Q2 -->|"No"| HOME
  Q2 -->|"Yes"| FAR
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class Q1,Q2 decision
  class HOME,FAR,ONCE,OWN outcome
```

**Who speaks on the one bot?** Athena keeps the poll and sends each waiting decision once. A leading alias launches on that machine. The producing machine sends finished work.

Rendered with mermaid-cli 12.0.0 at 826.8×562 px, fit 79.0%. One event takes exactly one branch. Arrows are mutually exclusive.

## What is true today

Telegram is already split into a service proc and a routine, and only athena runs either of them.

| Piece | What it is | Where it runs |
| --- | --- | --- |
| `telegram_receiver` | Service proc. Long-polls `getUpdates`. Ships `enabled: false` in the plugin. | Athena overlay sets `enabled: true`. Apollo and Mac comments forbid it. |
| `tg_outbound` | Routine job, five-second lane, file trigger on `notifications/notifications.jsonl` plus a 60-second backstop. | Athena overlay only. The shared `sase.yml` deliberately does not contain it. |
| `~/.sase/telegram_is_enabled` | Empty flag file. Absent means both jobs exit 0 before imports, network, or locks. | Not in chezmoi. Present on the machine that talks to the bot. |

The live bot username in the athena overlay is `sase_athena2_bot`. The chat id lives next to it and should stay there. This report does not repeat it.

The Bot API allows one `getUpdates` consumer per bot. The plugin already treats that as a hard invariant: the receiver re-execs in place so a package update does not start a second poller, and the apollo and Mac overlays say the receiver runs on athena only. A second poller does not share the inbox. It conflicts with the first.

Sending is not exclusive. `sendMessage` can come from several processes that hold the same token. What is exclusive is the reply path: every button callback, text message, and photo arrives at whichever process is polling.

State that a button has to touch is per machine.

- Gates live in that machine's `~/.sase/interaction_requests/`. Telegram, the TUI, and `sase gate` answer the same local bundle.
- Notifications live in that machine's `~/.sase/notifications/notifications.jsonl`. Outbound sends unread, non-silent, unmuted rows, then applies `ace.notification_rules`.
- Pending button state lives in that machine's `~/.sase/telegram/pending_actions.json`. Callback data is at most 64 bytes (`action:prefix:choice`). The prefix is only meaningful on the machine that stored the action.
- Agent launches from a Telegram text message call `launch_agents_from_cwd` on the machine running the receiver. There is no `@machine` parse and no `%dispatch` insertion.
- Kill is a callback. Fork and Wait are client-side copy buttons (`CopyTextButton`) and never hit the poller. A long Retry falls back to a callback.

Remote decisions already have a fleet path, and Telegram does not use it.

- Enrolled machines expose a loopback gateway through the tailnet. Athena, apollo, and the Mac all enable the `gateway` service proc. Athena's committed `dispatch.machines` overlay names apollo only. The Mac's gateway is on, and the Mac is not named in that overlay.
- `fetch_remote_attention_inventory` plus `reconcile_remote_attention_inbox` project each remote question or gate into one durable row, action `RemoteAttention`, sender `remote-attention`, dedup key `remote-attention:{installation_id}:{request_id}`. The alias is already on the row (`remote_attention_alias`, and the gate chip label).
- That reconcile runs from the TUI's refresh, not from a routine. The Mac is the machine that runs the TUI. Athena is the machine that sends Telegram. Remote plan approvals therefore show up in the Mac's inbox while the TUI is open, and they never become a Telegram card.
- `sase machine attention answer|approve ALIAS REQUEST` submits the decision. The owner revalidates the revision. Same-key recovery applies: an uncertain result must not be submitted again under a new key. The acceptance window is at least 30 seconds.
- `%dispatch:<alias>` launches an agent on an enrolled machine. It refuses local-only payloads, including a file that exists only on the controller. It does not combine with `%wait`, `%queue`, `%clan`, or `%hold`.
- `sase machine agent stop|retry|fork` is the remote form of the launch card's Kill and Retry actions.

`format_notification` has no `RemoteAttention` arm. Such a row would fall through to a generic message with no working Approve button. Athena also suppresses the Beads tab on Telegram (`quiet-task-beads-telegram`). Remote bead-panel rows would stay quiet even after a projection. Plan and question rows use the Attention panel, so that rule would not hide them.

The Mac sleeps unless the lid is open or a roost session is active. Apollo is the always-on rendezvous. Athena is the home server and the current inbox.

## Critique

The goal is the right product. One chat should be enough to approve a plan, read what an agent finished, and start the next agent on the machine that should run it. The habits underneath that goal already exist in the TUI. Telegram is the transport that has not caught up.

The brief's implementation hint is the part to change.

Running "the service" on every machine means a second and third `getUpdates` consumer. That fights the Bot API and the comments already written into the overlays. The receiver should stay a single service proc.

Running "the routine" on every machine is half right. Outbound is how finished work leaves the machine that holds the files. Inbound, as a poll, must not move with it. The legacy inbound tick is optional precisely because the service proc owns the poll.

`@<machine>` is a good address syntax if it is a leading token. Searching the whole prompt for `@apollo` would rewrite ordinary sentences and would collide with `/show @tribe`, which already uses `@` for a tribe.

Tagging every outbound message with its machine is right, including messages from athena. Once a second machine can speak, an unstamped card no longer means "home."

"De-dup when possible" should be a structural rule, not a fuzzy match. The same plan approval must have one sender. Two hosts must not both text it and hope a hash collapses them.

Bob is the right inspiration for ownership and the wrong inspiration for the loop. Bob can run the same tick on every machine because the vault is a shared log that every host may read, and each host ignores lines it does not own. Telegram's shared log is a single-consumer inbox. Copy Bob's "this host owns this work, and the overlay enables only its jobs." Do not copy "every host runs the consumer."

A second bot per machine would satisfy `getUpdates` and would make the chat worse. Three conversations is three places to miss an approval. The point of the task is one place.

A standby poller on apollo, elected when athena's lease expires, is a real reliability feature and a separate project. It is easy to get wrong, and the failure mode is exactly the dual consumer the overlays exist to prevent. While athena is down, Telegram goes quiet. Say so. Do not elect a second poller in this work.

## Design

### One inbox, named in config

Add `telegram.inbox_host: true` on athena only. The plugin default stays false, the same way `telegram_receiver` and Bob's dispatch tick ship disabled.

The receiver starts only when `inbox_host` is true and `telegram_is_enabled` exists. Other machines can enable the outbound routine without becoming a poller. Hardcoding the string `athena` in the plugin would make the next inbox move a code change. The overlay is the switch.

Addressable names are the fleet aliases Bryan already types: `athena`, `apollo`, `mac`. `id.machine_name` on the laptop is `kellys_mbp`, and the tailnet name is `kellys-macbook-pro`. Those are accepted spellings of `mac`, not a second chip. The chip and the `@` token say `mac`. An unknown leading `@foo` is a one-line refusal, not a local launch that happens to contain that word.

### Decisions: athena sends each one once

Add an athena-only routine job, sibling to `tg_outbound`, that calls `fetch_remote_attention_inventory` and `reconcile_remote_attention_inbox`. Follow the inventory cursor until the host payload is fresh and complete. A partial page must not settle missing requests; the reconciler already encodes that as `can_settle_absences`. Do not fold the fleet poll into the outbound job. A slow or failed apollo call must not delay athena's own notifications. The job writes the notification store. The existing file trigger wakes outbound.

This is a transport adapter over the fleet, not a second attention implementation. `decisions:rust-core-required` still holds: the plugin calls the existing inventory, reconcile, and `sase machine attention` commands. It does not re-decide revisions, dedup keys, or owner validation.

Telegram learns one card type for `RemoteAttention`.

- The header is the existing plan, question, or gate title, with the alias as a leading bold token: `*apollo* · 📋 Plan Review`. One line, same buttons as a local card (Approve, Reject, Feedback, the question's options). No machine picker on the card.
- The button's pending action, stored on athena, holds the alias, request id, and revision. The 64-byte callback stays a short key. Do not stuff the machine name into callback data.
- The tap answers the callback query immediately and runs `sase machine attention` in a helper, the way `/update` already detaches a worker. The poll loop must not sit inside the 30-second acceptance window. `decisions:gates-never-block` is about agents, and the receiver is a daemon, but the same pressure applies: one slow apollo round-trip must not freeze every other button.
- On `applied` or `already_settled`, edit the card to the same settled state a local gate uses. On `stale_revision` or `uncertain`, say so on that card and do not mint a new operation key.
- Local athena gates keep today's path. They are not wrapped in `RemoteAttention`.

Owners do not send decision rows. On any host with `inbox_host: false`, outbound drops `PlanApproval`, `EpicApproval`, `LaunchApproval`, `HITL`, `UserQuestion`, `RemoteAttention`, and any other gate-backed action. That is the dedup. The controller's key `remote-attention:{installation_id}:{request_id}` already collapses re-polls. A second sender would undo it.

The Beads suppression rule stays. Remote bead-panel rows, including task triage, do not start paging the phone. Plan and question cards use Attention, so they still send.

Sudo options that `requires_tty` stay hidden, local and remote.

### Finished work: the owner sends it, without callback buttons

Diffs, PDFs, images, and error digests live on the machine that ran the agent. The fleet's bounded content view is not a substitute for those bytes. Enable `tg_outbound` on apollo and the Mac, same bot token and same chat, and stamp every message with that machine's alias, including athena's own messages.

Owner sends may keep `CopyTextButton` rows (Fork, Wait, a short Retry). Those taps never reach the poller. Owner sends must strip callback buttons (Kill, Refresh, Approve, a long Retry that fell back to `callback_data`). A callback from an apollo message would arrive at athena, which does not have apollo's `pending_actions.json`. The button would look alive and do nothing, or would kill a same-named local agent. Stripping is the reliable v1. The message can still show the fork line as copy text.

Rate limit is per process today (`8/15`, file `rate_limit.json`). Three hosts at that budget can outrun a single private chat. Keep 8/15 on the inbox. Give each non-inbox host 2/15. All of them already retry on flood limits; a 429 must back off rather than burn the tick. A shared cross-host budget can wait until the sum is actually a problem.

First enable of outbound on a new machine keeps today's "cursor starts at now" behavior, so turning the Mac on does not dump a week of old completions. After that, a sleeping Mac simply does not run the job. The cursor stays put, and the completions that arrived while it slept send when it wakes. No extra queue.

### Launches and commands: a leading `@alias`

On the inbox host, parse a Telegram text message as follows.

| Message | What happens |
| --- | --- |
| `fix the disk` | Launch on athena, as today. |
| `@apollo fix the disk` | Launch through the fleet on apollo. The `@apollo` token is stripped. The rest of the prompt is unchanged. |
| `@kellys_mbp fix the disk` | Same as `@mac`. |
| `look at @apollo` | Launch on athena. The alias is not a leading token, so it is prose. |
| Reply to an `*apollo*` card, with no new alias | Launch or continue on apollo. |
| Reply to an apollo card that starts with `@athena` | Refuse in one line: `this card is apollo; start a new message to use @athena`. |
| `@mac` while the Mac is asleep, unenrolled, or quarantined | One line and stop. `mac is offline`, `mac is not enrolled on athena`, or the quarantine reason. No silent queue. |
| A photo, album, or image document with `@apollo` | Refuse in one line: `photos stay on athena; @apollo cannot take this file`. `%dispatch` rejects local-only files. Do not build a file forwarder in this work. |
| `@apollo /list`, `@apollo /show …`, `@apollo /kill …` | Fleet list, content, or `sase machine agent stop`. |
| `@apollo /bead`, `@apollo /tasks`, `@apollo /update`, other slash commands | Refuse: `that command runs on athena`. |
| `/show @tribe` with no leading machine | Unchanged tribe lookup on athena. |

The launch acknowledgement is sent by the inbox, because that is the process that owns the buttons. Its chip is the target machine, not athena, when the launch was dispatched. Kill on that card calls `sase machine agent stop` for a remote target and the local kill path for an athena target. The pending action stores the alias. Do not key a remote kill callback on the bare agent name: the same name can exist on two machines, and today's `encode("kill", agent_name, "go")` would be ambiguous.

A launch started from the TUI on apollo does not get that rocket card. Its completion still arrives once apollo's outbound is on. A second "agent launched" notifier is out of scope.

`/machines` goes in the bot command menu: each alias, whether it is enrolled, whether the last fleet hello says it is reachable, and which alias unscoped text uses. The syntax should be discoverable from the menu.

### What "both" means

| Job | Athena | Apollo | Mac |
| --- | --- | --- | --- |
| `telegram_receiver` | On. The only poller. | Off. | Off. |
| Attention reconcile | On. Writes `RemoteAttention` rows. | Off. | Off. |
| `tg_outbound` | On. Decisions and local finished work. | On. Finished work only. Callbacks stripped. | On, after apollo is boring. Same rule. |
| `telegram_is_enabled` | Already required. | Create the empty file when outbound is turned on. Absent means the job stays a silent no-op. | Same. |

## Adjustments to the requirements

These are deliberate changes to the brief. The goal (approve, review, launch on any machine from one chat) stays.

1. **Do not run the receiver on apollo or the Mac.** The service proc stays athena-only. "Support running from all of my machines" means those machines can be targeted and can send their own finished work, not that each one polls.
2. **Unscoped text still launches on athena.** The brief does not say what a message without `@machine` does. Changing the default would break the chat Bryan already has.
3. **`@alias` is a leading token only.** A mention in the middle of a prompt is prose. `/show @tribe` stays a tribe lookup.
4. **The laptop's address is `mac`.** Also accept `kellys_mbp` and `kellys-macbook-pro` as spellings. The chip never says `kellys_mbp`.
5. **Decision cards have one sender.** Owners suppress gate-shaped rows. Dedup is that rule, plus the existing `remote-attention:{installation}:{request}` key. There is no cross-host content hash.
6. **Athena's cards are stamped too.** "Tag each one" includes the home machine, or the stamp only appears when something is wrong.
7. **Photos and other local files cannot target a remote machine in this work.** `%dispatch` already refuses them. Say so in the chat instead of half-launching.
8. **Remote slash commands in this work are `/list`, `/show`, and `/kill`.** `/bead`, custom commands, `/tasks`, and `/update` stay on athena.
9. **The Mac fails fast when it is offline.** No hold queue. Roost and the lid already define what "offline" means; the fleet hello is the check.
10. **No second bot, no renamed bot, no standby poller.** `sase_athena2_bot` stays the only bot.
11. **Bead-tab Telegram suppression stays.** This work does not start forwarding task-triage pages.
12. **The Mac must be enrolled from athena before `@mac` works.** Apollo is already named in athena's `dispatch.machines` overlay. The Mac is not.

## What to take from Bob

Take these.

- Plugin defaults leave the jobs disabled. Each machine's overlay enables only its own.
- A named owner. Bob uses `%sase:<machine>` inside a task, with `agents.writer` (athena) for unnamed work. Telegram uses a leading `@alias`, with athena for unnamed chat. Same default, different syntax. Do not make Bryan type `%sase:` or `%dispatch` in Telegram.
- Foreign work is refused, not silently handled. Bob returns `wrong_machine`. Telegram should refuse a remote button it cannot route, and a non-inbox host should not send a decision it does not own.
- Roll out one machine at a time, and check before the next. Bob's dispatch doc already says that. Apollo before the Mac.

Leave these.

- A tick on every machine that reads the shared inbox. The inbox is not a vault.
- Per-machine ledgers of Telegram updates. There is one offset file, on the poller. Owners do not keep a second `update_offset.txt`.
- Bob's settle delay and vault-sync confirmation. A Telegram tap is already an explicit human act. Answer it. Do not wait for a second sighting.

## Rollout order

1. **Stamp and address, still athena-only.** Leading `@alias` parses, unknown aliases refuse, unscoped text is unchanged, and every card gains the alias prefix. `@apollo` can refuse with `not enrolled` or can dispatch, but photos already refuse. This is safe to ship before any other host sends.
2. **Attention job and `RemoteAttention` cards on athena.** Prove a plan approval from an agent that is actually running on apollo arrives once, and that Approve runs `sase machine attention` and edits the card.
3. **Remote Kill on inbox-sent launch cards.** A dispatched agent's Kill must not be a local kill.
4. **Apollo outbound, decisions suppressed, callbacks stripped, budget 2/15.** Create `telegram_is_enabled` there. Watch one real completion and confirm a plan approval from apollo does not also arrive as a second card.
5. **Enroll the Mac if it is not already enrolled, then the same outbound rule.** Expect silence while the lid is closed, and a catch-up when it wakes, without a historical dump on the first enable.

## How Bryan checks

- Send `say hostname` with no alias. The agent runs on athena. The rocket card starts with `*athena*`.
- Send `@apollo say hostname`. The agent runs on apollo. The card starts with `*apollo*`. Kill on that card stops the apollo agent and does not stop a same-named athena agent.
- Send `@mac say hostname` with the lid closed and no roost session. The chat answers that mac is offline, and no agent is sitting in a queue.
- Send a photo with `@apollo`. The chat refuses, and no agent starts on either machine.
- Start a plan approval on apollo. One card arrives, starting with `*apollo*`. Approve it. The owner applies it. No second card arrives from apollo's own outbound.
- Let an apollo agent finish with a diff or PDF. That message comes from apollo, starts with `*apollo*`, and has no Kill or Approve button.
- Confirm `sase service proc` on apollo and the Mac does not show `telegram_receiver` running.

## Sources

- `sase-telegram` README, `docs/architecture.md`, `docs/outbound.md`: enable flag, single poller, outbound cursor, callback limit, service proc versus routine.
- `sase-telegram` `default_config.yml`, `enabled.py`, `callback_data.py`, `formatting.py`, `inbound_handlers/agent_launch.py`: receiver default off, local launch, copy buttons versus Kill callbacks.
- Chezmoi overlays `sase_athena.yml`, `sase_apollo.yml`, `sase_kellys_mbp.yml`: athena is the only sender and poller; apollo is the enrolled dispatch target; the Mac runs a gateway and Bob, and does not run Telegram.
- `docs/reference/automation/notifications.md` (Remote attention) and `src/sase/dispatch/attention_inbox.py`, `_attention_inbox_project.py`, `_attention_inbox_reconcile.py`: one row per origin installation and request id, TUI-driven reconcile, alias already on the row.
- `docs/reference/integrations/remote-dispatch.md` and `src/sase/ops/commands/machine_attention.py`: `%dispatch`, `sase machine attention`, `sase machine agent`, same-key recovery, local-only payload refusal.
- `sase-bob` `docs/dispatch.md`: per-machine tick, `%sase:<machine>`, `agents.writer`, `wrong_machine`, overlay enablement.
- `decisions:rust-core-required`. Shared attention and dispatch behavior stays in the existing fleet API.
- `decisions:gates-never-block`. An answer must not pin the receiver's poll loop for the fleet acceptance window.
- Glossary: service proc, routine, gate, machine tab. The chip uses the same alias the machine tab already shows (`⌨ <alias>` in the TUI). Telegram uses the alias word in bold because the TUI's chip color does not survive MarkdownV2.
- Tailnet memory: aliases `athena`, `apollo`, `mac`; the Mac is offline unless the lid is open or roost is active.
