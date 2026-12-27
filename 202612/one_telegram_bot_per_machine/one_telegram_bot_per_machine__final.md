# Telegram on every machine: one bot each, one shared group

Bead sase-25a · 27 December 2026 · Lead report, merging [cdx](one_telegram_bot_per_machine__cdx.md), [cld](one_telegram_bot_per_machine__cld.md), [grk](one_telegram_bot_per_machine__grk.md) and [gem](one_telegram_bot_per_machine__gem.md) with my own checks.

## Verdict: build it

Give athena, apollo and mac a Telegram bot each, and put all three in one private group with you. Run both the receiver and the sending job on every machine. A message starting with `@apollo` runs on apollo, a button works on the machine that sent it, and a message with no tag still goes to athena.

- **The goal is worth it, mostly for apollo.** In the last 14 days apollo raised 23 requests that needed your answer and about 140 agent completions. None reached Telegram. The mac raised 5 and 2, so it goes last.
- **The work stays small.** It needs changes in `sase-telegram` and your chezmoi config, and none in `sase` or `sase-core`.
- **You can start before any code is written.** A bot for apollo in its own private chat needs only configuration. It already lets you approve plans, read output and launch agents there.

The researchers split two against two. cld and gem chose this design. cdx and grk preferred one bot on athena that reaches the other machines through SASE's machine-to-machine link. I chose separate bots because that link can't do the job today.

## Why not one bot on athena?

One bot would keep your current chat, and athena could tell you at once that the mac is asleep. But SASE's machine-to-machine link would have to carry everything, and it falls short in four ways:

- **It is down.** Athena's credential for apollo has expired. I confirmed `credential_expired` today; cld dates it to Dec 8. The mac was never enrolled.
- **It can't show you a plan.** The remote summary always leaves the preview empty (`fleet_attention.rs:463`) and drops option inputs when you answer (`fleet_attention_handlers.rs:774`).
- **It leaves out agent completions**, so there would be no output to review.
- **It limits launches.** `%dispatch` needs a clean, pushed checkout on athena and rejects images.

cdx shows what closing those gaps would take: new review and activity reads in the Rust core, approvals tied to an exact plan version, and a delivery database on athena. That is a large project, and athena would still be a single point of failure. With separate bots, each machine runs the full plugin on its own files, so plan cards, PDFs, decisions and photos work as they do now.

## What it looks like

```text
 SASE · you, Athena, Apollo, Mac
 ─────────────────────────────────────────────────────────
 Apollo   📋 Plan Review · sase-2ab.plan
          Cache the project index            📎 plan.pdf
          [ ✅ Approve ]  [ Reject ]  [ Feedback ]

                 You   @apollo +sase fix the flaky gate test  👀

 Apollo   🚀 Launched · sase-2c1
          [ Fork ]  [ Wait ]  [ Kill ]  [ Retry ]

 Athena   ✅ research.sase-25a.final finished
```

- **The bot's name and picture are the machine tag.** Give each bot the colour that machine already has in Bob: blue athena, orange apollo, green mac.
- **👀 means "this machine has your message."** If it doesn't appear, no machine has taken the message yet.

### Which machine acts

Every bot sees every message you send. Each applies the same rules, in this order, and exactly one acts.

| # | You do this | Who acts |
| --- | --- | --- |
| 1 | Tap a button | The machine whose bot sent it |
| 2 | Reply to a bot's message | That bot's machine, even if the reply starts with another tag |
| 3 | Start with `@apollo`, `@mac` or `@athena` | That machine; the tag is removed first |
| 4 | Send `@all /list` or `@all /usage` | Every machine answers for itself; never for launches |
| 5 | Start with an unknown bare name, such as `@apolo` | Athena lists the valid names and launches nothing |
| 6 | Anything else | Athena, as today |

- **Replies outrank tags, for safety.** "@athena should own this step" is reasonable feedback on an apollo plan. If the tag won, athena would launch an agent instead. (gem had the tag win.)
- **The tag goes first, including before commands:** `@apollo /list`. This avoids a clash with `/show @tribe`. The form Telegram inserts itself, `/list@sase_apollo_bot`, works too.
- **Only a bare first word counts as a tag.** `@plan:…`, file paths and any later `@` stay part of the prompt.
- **There is no "switch to apollo" mode.** A hidden current machine is how you launch on the wrong one.

## The one risk to test first

When you reply to apollo's bot, athena's bot must not mistake the reply for a new prompt. Bots normally can't see each other's messages, and Telegram leaves out `reply_to_message` when a bot can't fetch the original. cld made this the go/no-go test.

I found a second signal that makes it much safer. In a supergroup, your reply also carries `message_thread_id`. Telegram's published code fills it from your own message, whether or not the bot can see the original. So the rule is: **a thread ID with no visible original means the reply is for another bot, so do nothing.**

Telegram's servers are closed source, so still test it once:

1. Create a private **supergroup**. Basic groups carry no thread ID, and upgrading one later changes its chat ID.
2. Add two bots that no receiver is using, with privacy mode turned off before you add them.
3. Reply to bot A and read bot B's update.

- **Pass:** either field is present.
- **Fail:** both are missing. Turn on Telegram's Bot-to-Bot Communication Mode and retry. If it still fails, stay with three private chats.

Leave Telegram's Topics feature off. It gives messages inside a topic a thread ID too, which removes this safeguard.

## Changes to your requirements

1. **"Its service? its routine? both?"** Both, on every machine.
2. **Three bots instead of one.** Telegram allows one reader per bot, so one bot can't be read from three machines. This is my biggest change, and it costs you two new bots and a group.
3. **A group instead of your private chat.** In a private chat the other bots would never see `@apollo`.
4. **No machine name in the message text.** The bot's name already tags every message, photo and PDF. cdx, grk and gem wanted a text label as well; add one later if you miss it.
5. **De-duplicate by ownership, not by comparing messages.** Each machine sends only its own notices. The real duplicates are bead notices: cld found 279 of 297 beads announced on all three machines. Athena already keeps those out of Telegram, so apply that rule everywhere.
6. **Added: late launches ask first.** Telegram holds messages for up to 24 hours. If a machine picks up a launch or a change more than 15 minutes late, it shows `[Launch now] [Discard]`.
7. **Added: athena tells you when the mac is asleep.** It can read this from `tailscale status`, with no SASE credential. The note should say the message is lost if the mac stays asleep for 24 hours.
8. **Apollo first, mac last.** 45 of the mac's 55 notices that weren't about beads were error reports, so mute those in Telegram.

**What to take from sase-bob:** every machine reads the same stream, handles only what names it, and one default machine takes the rest. Its ledger and claim system isn't needed here.

## What to build

Everything here is in `sase-telegram`. The core is one small function that takes a message, this machine and the machine list, and answers "mine", "not mine" or "unknown name".

| Today | Change |
| --- | --- |
| Button taps need chat ID to equal your user ID; messages check only the chat (`dispatch.py:53,56`) | Check chat and sender separately on both. Otherwise every group button is refused, and any member could launch agents |
| `/list@any_bot` ignores the bot name (`commands.py:175`) | Honour it |
| With one feedback prompt open, any text completes it (`inbound.py:234`) | In a group, require a reply. Open the reply box automatically with Telegram's `ForceReply` |
| Fork, Wait and Retry copy text with no machine (`agent_launch.py:335`) | Start it with `@apollo `, then check the 256-character limit |
| An album's caption sits on one photo | Choose the machine once the whole album has arrived, then download |
| Up to 8 sends per 15 s | Telegram allows 20 a minute per bot in a group. Set the existing `SASE_TELEGRAM_RATE_LIMIT` to `18/60` |
| Every bot would register a `/` menu | Register it on athena's bot only |
| Nothing checks which bot a token belongs to | At startup, refuse to run if the token's bot isn't this machine's. This prevents two machines reading one bot |
| Bot name and chat ID are copied into two places | Read them from one shared list |

```yaml
# sase.yml, shared by all three machines (proposed)
telegram:
  group:
    chat_id: "-100…"
    owner_id: "…"        # the only account whose messages count
    default: athena
    machines:
      athena: { bot: sase_athena2_bot }
      apollo: { bot: sase_apollo_bot }
      mac: { bot: sase_mac_bot, machine_name: kellys_mbp }
```

With no `group` section, today's private-chat behaviour stays the same. That is also the way back.

**Tests that matter most**

- For every kind of message, run the rules as all three machines and check that exactly one acts, or all three for `@all`.
- A reply whose original is hidden never launches anything.
- Feedback that starts with another machine's tag stays feedback.
- A stranger's message or tap is ignored.
- A launch that is a day late asks first.

## Rollout

| Step | What happens | Who |
| --- | --- | --- |
| **1. Set up** | Create the apollo bot and the group, then run the reply test | You; only your account can do this |
| **2. Apollo pilot** | Apollo runs in its own private chat, by configuration alone | Agent, after you place the token |
| **3. Build** | Add group mode to `sase-telegram` | Agent |
| **4. Switch** | Move apollo into the group, then athena | Agent; you confirm on your phone |
| **5. Mac** | Create its bot, mute its error reports, turn it on | Both |

**For step 2, do these in order:**

1. Move the bead rule from `sase_athena.yml` to the shared `sase.yml`. Add a rule there that keeps `sender: remote-attention` out of Telegram, or athena could repeat apollo's requests.
2. Replace `~/.sase/telegram_bot_token` on apollo. The file there dates from Sep 3 and may belong to an older bot.
3. **Move `~/.sase/telegram/last_sent_ts` aside on apollo.** It is stuck at Sep 5 with 963 unread notices behind it, 184 of them not about beads. With no file, the plugin starts from now.
4. Copy athena's receiver and sending-job config with apollo's bot name. Correct the "do not enable" comments.
5. Create `~/.sase/telegram_is_enabled` and restart the scheduler and receiver.

The mac has a Sep 3 token file to replace too, but no old cursor.

**You'll know it works when**, with athena's receiver stopped, you can approve an apollo plan, read its result and launch `@apollo +sase …` from your phone.

## Open questions, with defaults

| Question | Default |
| --- | --- |
| Three bots in a group, or keep one bot? | Three bots |
| Print the machine name in the text too? | No |
| Include the mac now? | Yes, but last, after apollo and athena have settled in the group |
| Add a `sase telegram doctor` command, as gem suggests? | Later; the startup check covers the dangerous case |

**If you want to keep one bot:** don't build on the current machine-to-machine link. Let athena be the only reader and pass each raw update to the machine it belongs to, while every machine sends for itself. A text label on each message would tell athena who owns a reply. This keeps the full plugin on each machine. It adds a new network service, shares one token across three machines, and stops taking your input when athena is down.

After you approve this, record "one Telegram bot per machine" as a decision. No current record covers it, and the config comments say the opposite.

## Fix these regardless

- **Athena's link to apollo has expired.** `sase machine repair apollo` with a fresh one-time bundle restores it. SASE gave no warning before the 90 days ran out.
- **Remote answers can claim success too early.** When a machine has only accepted an answer, SASE reports it as `applied` (`dispatch/attention.py:302`). cdx found this and I reproduced it.
- **Remote output can come from the wrong machine.** SASE reads whichever host is listed first (`dispatch/content.py:123`). Bead `sase-1j3` already mentions it.
- **Athena's bot token file is missing.** Its config says the token comes from `~/.sase/telegram_bot_token`, so it is probably falling back to `pass`, which has hung on password prompts before.

## How sure I am

- **Checked directly:** the code lines above, all three machines' Telegram files, the expired credential, the 14-day counts, and that the plugin is installed on apollo and the mac.
- **Read in Telegram's published code, not tested live:** the thread ID on replies, the single reader per bot and the 24-hour limit.
- **Not confirmed in the docs:** that a button tap reaches only the bot that sent the button. That is how Telegram bots are generally understood to work, so check it in step 1.
- **Not done:** I sent no Telegram messages and changed no configuration.

## Sources

**Telegram**

- [Bot API](https://core.telegram.org/bots/api) and [changelog](https://core.telegram.org/bots/api-changelog), version 10.5 (22 Nov 2026)
- [Bot FAQ](https://core.telegram.org/bots/faq): 20 messages a minute in groups, and what bots see with privacy mode off
- [Bot-to-bot communication](https://core.telegram.org/api/bots/bot-to-bot): when bots see each other's messages. The FAQ still says they never do
- [Threads](https://core.telegram.org/api/threads): replies in a group belong to a thread
- [Bot API server](https://github.com/tdlib/telegram-bot-api) at `5df614c`, `Client.cpp:5078` and `5127`: thread ID and reply are written separately
- [TDLib](https://github.com/tdlib/td) at `61f2c63`, `MessageReplyHeader.cpp` and `MessageTopic.cpp`: the thread ID comes from the reply's own header

**SASE**

- `sase` at `ca55737`, `sase-telegram` at `8e6b3ae`, `sase-core` at `127297f`, chezmoi at `021a9b0`, and `sase-bob` `docs/dispatch.md`
- Each machine's `~/.sase/notifications/notifications.jsonl`, excluding silent and muted rows
