# Telegram on every machine: give each machine its own bot, in one group chat

Research date: 2026-12-27. Bead: sase-25a. Researcher: cld.

**Recommendation.** Yes, build this, but not with one shared bot. Give athena, apollo and mac a Telegram bot each, and put all three in one private group with you. Telegram then does the routing, the queueing and the "which machine said this" label. You type `@apollo …` to pick a machine, tap buttons as you do today, and messages with no tag still go to athena.

Two things make this the better bet:

- **You can have most of it with configuration alone.** A second bot running on apollo, in its own private chat, needs no new code. That already lets you approve plans, read output and launch agents there. The group chat and `@machine` are a second step inside `sase-telegram` only.
- **The other route leans on a link that is broken now.** Sending everything through athena means relying on SASE's machine-to-machine connection. Athena's only credential for it, for apollo, expired on Dec 8, and that link has been down since.

One Telegram behavior decides whether the group is safe, and I could not test it from here: whether athena's bot can tell that you are replying to apollo's bot. Test it first ([step 0](#rollout)). If it fails, stop at three private chats.

## What I checked

I read the code in `sase` (`6e73fa58e3`), `sase-telegram` (`8e6b3ae`), `sase-core`, `sase-bob` and the chezmoi config. I also read Telegram's docs and its open-source Bot API server (10.5). I looked at all three machines read-only. I sent no Telegram messages and changed no configuration.

**Why only athena works today**

- The plugin is installed on all three machines. Only athena has the receiver, the sending job and the `~/.sase/telegram_is_enabled` file.
- The apollo and mac overlays say not to enable it, because Telegram allows one reader per bot. That limit is real: a second reader gets `409 Conflict: terminated by other getUpdates request`. But it is a limit per *bot*, not per person or per chat.

**What the other machines would add, last 14 days**

| | athena | apollo | mac |
| --- | ---: | ---: | ---: |
| Task-bead triage notices | 286 | 287 | 300 |
| Everything else | 499 | 193 | 54 |
| …of which need an answer (plans, epics, questions, launches, sudo, custom) | 49 | 23 | 5 |

- **Bead notices are the duplicates.** They cover 297 beads, and 279 of those were announced on all three machines.
- **Nothing else repeats.** Comparing sender, action and text, I found no identical notice on two machines.
- **Apollo is where the value is.** It had 23 decisions and 140 agent completions that never reached Telegram.
- **The mac adds little.** 45 of its 54 other notices were error reports, and only one was an agent completion.

## The design

```text
 sase                                                    you + 3 bots
 ────────────────────────────────────────────────────────────────────
 apollo   📋 Plan Review · sase-2ab.plan
          Properties, plan body, PDF
          [ ✅ Tale · defaults ]  [ Reject ]  [ Feedback ]

                     You   @apollo +sase fix the flaky gate test   👀

 apollo   ↩ 🚀 claude/opus Launched · sase-2c1
          [ Fork ] [ Wait ] [ Kill ] [ Retry ]

 athena   ✅ research.sase-25a.final finished · 2 PDFs
```

The machine label is the bot's own name and picture. It also shows in the phone notification, so no message needs a text prefix.

### Which machine acts

Every bot sees every message you send, and each machine applies the same rules. Exactly one machine acts.

| You do this | Who acts |
| --- | --- |
| Tap a button | The bot that sent the message |
| Reply to a bot's message | That bot's machine, no tag needed |
| Start a message with `@apollo` (or pick `@sase_apollo_bot` from the menu) | apollo; the tag is removed before launch |
| Send `/list @apollo` or `/list@sase_apollo_bot` | apollo |
| Send `/list @all` or `/usage @all` | Each machine answers for itself |
| Send anything with no tag | athena, as today |
| Start with a near-miss such as `@apolo` | athena replies with the valid names and launches nothing |

- **The tag counts only at the start of a message**, or right after a slash command. SASE prompts already use `@` for files, artifacts and tribes (`/show @tribe`), so an `@` later in the text stays part of the prompt. In `/show @name`, a machine name wins over a tribe with the same name.
- **There is no "switch to apollo" mode.** A hidden current machine is how you launch on the wrong one.
- **Launches never go to `@all`.**

This is the rule sase-bob already uses. Every machine reads the same vault, handles only the tasks that name it, and one default machine takes the rest ([`docs/dispatch.md`](https://github.com/bobs-org/sase-bob/blob/main/docs/dispatch.md)). The group chat plays the part of the vault. That is the useful lesson from sase-bob; its ledger and claim system is not needed here.

### Why Telegram should do the routing

```mermaid
---
title: "What must be running for you to reach apollo?"
accTitle: "Shared bot versus one bot per machine"
accDescr: "With one shared bot, messages for apollo and mac pass through athena and a new relay. With one bot per machine, Telegram delivers to each machine directly."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TB
  subgraph SHARED["One shared bot: athena, a relay, and apollo"]
    direction TB
    Y1["`**You**<br/>private chat`"]
    H1["`**athena**<br/>only inbound reader`"]
    R1["`**New relay**<br/>queue and credentials`"]
    P1["`**apollo**`"]
    M1["`**mac**`"]
    Y1 -->|"every message"| H1
    H1 -->|"forwards"| R1
    R1 -.->|"if up"| P1
    R1 -.->|"if awake"| M1
  end
  subgraph OWN["One bot per machine: apollo alone"]
    direction TB
    Y2["`**You**<br/>one group chat`"]
    A2["`**athena**<br/>default machine`"]
    P2["`**apollo**`"]
    M2["`**mac**<br/>Telegram holds 24 h`"]
    Y2 -->|"no tag"| A2
    Y2 -->|"@apollo"| P2
    Y2 -->|"@mac"| M2
  end
  SHARED ~~~ OWN
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class Y1,Y2 focus
  class H1,R1 risk
  class P1,M1,A2,P2,M2 outcome
  style SHARED fill:none,stroke:#C0392B
  style OWN fill:none,stroke:#2E7D4F
```

*With a shared bot, athena and a new relay must both work before apollo hears you. With its own bot, apollo hears you whenever apollo is up. In the group every bot receives every message; the arrows show which machine acts.*

- **Failures stay separate.** Athena can be down or overloaded while apollo and mac keep working.
- **A sleeping mac needs no new queue.** Telegram keeps undelivered messages for 24 hours.
- **Output keeps its quality.** Each machine sends its own files. Plan cards, PDFs, decision buttons and follow-up questions use today's code, on the machine that holds the plan. All three have `pandoc` and `xelatex`.
- **Versions can differ.** No machine talks to another, so updates need no coordination.
- **A leaked token exposes one bot**, not all three.

## Changes to your requirements

1. **"Its service? its routine? both?"** Both, on every machine. The service reads messages and the routine sends them.
2. **One bot per machine instead of one shared bot.** This is my biggest change. It costs you two new bots and a group.
3. **A group instead of the private chat.** `@machine` cannot work in a private chat with one bot, because the other bots never see it. The old chat can stay as a fallback.
4. **The bot's name is the machine tag.** I would not also print the machine in every message.
5. **De-duplicate by ownership, not by comparing messages.** Each machine sends only its own notices. Athena already keeps bead notices out of Telegram, so apply that rule to all three. Also block athena's copies of remote gates (`sender: remote-attention`). Both are existing `notification_rules` settings.
6. **Added: old launches ask first.** If a machine receives a launch more than 15 minutes late, it shows `[Launch now] [Discard]`. Otherwise a mac that wakes tomorrow runs a prompt you have forgotten.
7. **Added: 👀 means received.** The machine that takes your message reacts to it. No 👀 means that machine has not seen it yet.
8. **Apollo first, mac last, with the mac's error reports muted.** The table above is the reason.

## Alternatives

| Option | What it takes | Verdict |
| --- | --- | --- |
| **A. Three bots, three private chats** | Configuration only | Do this first. Meets the goal, but splits your attention across three chats and has no `@machine` |
| **B. Three bots, one group** | Changes in `sase-telegram` only | **Recommended** |
| **C. One bot; every machine sends, athena forwards your replies** | New gateway route, durable queue, enrolling the mac, credential renewal | Best fallback if B fails its test and one chat matters most |
| **D. One bot; athena uses the existing fleet features** | Looks cheap, is not | Reject |
| **E. One bot with a topic per machine** | Same plumbing as C or D | Changes the look, not the routing. It also sorts your inbox by machine rather than by what needs you |

**What C does better.** You keep one bot and the current chat, avoid group limits, and athena could say "mac is asleep, queued". If those matter more to you than independence from athena, C is a reasonable choice.

**Why D fails**, although SASE already has remote gates and `%dispatch`:

- **You could not review a plan.** A remote gate carries a title, up to 2,048 bytes of summary and its buttons. The preview field is always empty, and plan decisions are not included.
- **Agent completions are not included at all**, so there is no output to review.
- **Only an open SASE TUI fetches remote gates.** Nothing does it in the background.
- **Telegram shows them with no buttons.** I ran the installed formatter on a sample remote gate and it returned plain text only.
- **Remote launches are stricter.** They need a clean, pushed checkout on athena and reject images.
- **Credentials expire after 90 days.** The mac was never enrolled, and apollo's credential is the one that lapsed.

## What the code change involves

All of it is in `sase-telegram`. The core is one small function that takes a message, this machine and the machine list, and answers "mine", "not mine" or "unknown name".

| Today | Needed for the group |
| --- | --- |
| Messages are accepted by chat ID alone; button taps require chat ID to equal your user ID (`dispatch.py:53,56`) | Check your user ID on both. Otherwise any group member could launch agents, and every button would be refused |
| `/list@any_bot` ignores the bot name (`commands.py:175`) | Honor it, or three machines answer |
| If one feedback prompt is open, any text completes it (`inbound.py:234`) | Require a reply. Otherwise apollo takes your text as feedback while athena launches it |
| Fork, Wait and Retry copy text such as `#fork:name` (`agent_launch.py:335`) | Start it with `@apollo`, or pasting it runs on athena |
| Albums carry their caption on one photo | Choose the machine after the whole album arrives |
| Sends up to 8 messages per 15 s | Use 5 per 15 s; Telegram limits a bot to 20 per minute in a group. Counting attachments, athena passed 20 in only one minute of the last 14 days |
| Bot name and chat ID are copied into two places per machine | One shared list, below |

```yaml
# ~/.config/sase/sase.yml, shared by all machines (proposed)
telegram:
  group:
    chat_id: "-100…"
    owner_id: "…"          # the only account whose messages count
    default: athena
    machines:              # name you type: SASE machine name and bot
      athena: { machine: athena, bot: sase_athena2_bot }
      apollo: { machine: apollo, bot: sase_apollo_bot }
      mac: { machine: kellys_mbp, bot: sase_mac_bot }
```

One shared `default` means two machines cannot both claim untagged messages once they have the same config. The list also settles a naming problem: the mac is `mac` over SSH and in Bob, but `kellys_mbp` in SASE.

**The test that matters most:** for every kind of message, run the rules as all three machines and check that exactly one acts (or all three, for `@all`).

## Rollout

**Step 0: test the group (you, with two throwaway bots).** In BotFather, turn privacy mode off and Bot-to-Bot Communication Mode on for both, then add them to a new *supergroup*.

- **Go or no-go:** reply to bot A's message and confirm that bot B's update includes `reply_to_message` from bot A. Telegram's server drops that field when a bot cannot see the original. Athena would then mistake feedback for apollo as a new prompt and launch it. The docs suggest Bot-to-Bot mode prevents this, but do not say so directly.
- Confirm that each button tap reaches only the bot that sent the button.
- See how the `/` menu looks with several bots. I would register commands on athena's bot only.

**Step 1: apollo in its own private chat (configuration only).** Do these in order:

1. Move the bead rule into the shared config and add the `remote-attention` rule.
2. Create the bot and press Start in its chat.
3. Replace `~/.sase/telegram_bot_token` on apollo. The file there dates from Sep 3 and may hold an older bot's token. If it is athena's, the two receivers will knock each other offline.
4. **Move apollo's `~/.sase/telegram/last_sent_ts` aside.** It is stuck at Sep 5, with 958 unread notices after it, 180 of them not about beads. Leave it and apollo floods your phone.
5. Copy athena's receiver and sending-job config to apollo with apollo's bot name. Fix the "do not enable" comments, create the enable file and restart the scheduler.

**Step 2: build group mode**, then move athena and apollo into the group. Private chats keep working, so going back is a config change.

**Step 3: add the mac**, once late launches ask first and its error reports are muted. Replace its Sep 3 token file too.

After you accept this, record "one bot per machine" as a decision. None of the 36 existing records covers it, and the current config comments argue the opposite.

## Two problems to fix regardless

- **Athena's link to apollo is down.** `sase machine status apollo` returns `credential_expired`. The credential ran out on 2026-12-08, the same day athena's last remote gate arrived. `sase machine repair apollo` with a fresh bootstrap fixes it. SASE should warn before the 90 days run out; a bead search for "fleet credential expired" found nothing filed.
- **Athena's bot token file is missing.** Its config says the token comes from `~/.sase/telegram_bot_token`, but that file is not there, so it appears to be falling back to `pass`. A Sep 3 commit (`e0637eb1`) moved away from `pass` because it hung on password prompts.

## What would change my mind

- The reply test fails: stop at three private chats, or build C.
- You strongly prefer one bot in one private chat: build C, starting with credential renewal.
- You expect many more machines: creating a bot for each gets tedious, though Telegram now lets one bot create and manage others.

## Sources

**Telegram**

- [Bot API](https://core.telegram.org/bots/api): 24-hour retention, reactions, reply fields
- [Bot FAQ](https://core.telegram.org/bots/faq): 20 messages per minute in groups; what bots see with privacy mode off
- [Bot features](https://core.telegram.org/bots/features) and [Bot-to-bot communication](https://core.telegram.org/api/bots/bot-to-bot): seeing other bots' messages in a group. The FAQ still says bots never can, so the pages disagree
- [Message ID sequences](https://core.telegram.org/api/updates): IDs match across accounts in supergroups, but not in basic groups
- [Bot API changelog](https://core.telegram.org/bots/api-changelog): topics in private chats (9.3, 9.4), managed bots (9.6)
- [Bot API server source](https://github.com/tdlib/telegram-bot-api) at `5df614c`, `Client.cpp`: the 409 error, the 24-hour cutoff, and the dropped reply field

**SASE**

- `sase-core`: `fleet_attention.rs:463` (empty preview), `fleet_auth.rs:37` (90-day expiry)
- `sase`: `dispatch/launch_preview.py` (launch limits), `ace/tui/actions/agents/_remote_attention_inventory.py` (TUI-only polling)
- chezmoi: `sase_athena.yml`, `sase_apollo.yml`, `sase_kellys_mbp.yml`; commit `3623450f` (sending limited to athena, Nov 20)
- Earlier research: `research:202609/tailnet_dispatch_mesh/tailnet_dispatch_mesh.md`. It planned six machine-to-machine links; only athena to apollo exists today

**Counts** come from each machine's `notifications.jsonl`, excluding silent and muted rows. Text was compared by hash.
