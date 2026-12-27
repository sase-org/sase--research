---
title: "Multi-Machine sase-telegram: Architecture, Critique, and Recommended Design"
bead: sase-25a
researcher: gem
date: 2026-12-27
status: draft
---

# Multi-Machine `sase-telegram`: Architecture, Critique, and Recommended Design

## Executive Summary

**Yes — bringing `sase-telegram` to `athena`, `apollo`, and `mac` is a great idea, and running `sase-telegram` independently on every machine is the right foundation.** However, the naive reading of the task brief — running `sase-telegram` across three hosts against the existing single bot (`@sase_athena2_bot`) — runs headlong into Telegram's single-`getUpdates`-consumer constraint (`409 Conflict`), while the tempting alternative of centralizing `sase-telegram` on `athena` and proxying `apollo`/`mac` over `sase_gateway` turns out to be a costly architectural trap that sacrifices feature parity, creates a home-server single point of failure, and requires thousands of lines of new remote-protocol plumbing across `sase-core`, `sase`, and `sase-telegram`.

The cleanest, most reliable, and most intuitive solution is directly inspired by **`sase-bob`'s multi-machine ownership model**:

1. **Run BOTH the `telegram_receiver` service and the `tg_outbound` routine on every machine** (`athena`, `apollo`, `mac`), each with **its own dedicated Telegram bot token** (`@sase_athena2_bot`, `@sase_apollo_bot`, `@sase_mac_bot`).
2. **Place all three bots in ONE private Telegram supergroup** with Bryan (Privacy Mode disabled on all three bots, fail-closed authorization checking both `chat_id` and `allowed_user_id`).
3. **Adopt `sase-bob`'s shared-stream + static-ownership pattern**: shared `sase.yml` declares `telegram.default_machine: athena` and the `telegram.machines` roster (`athena`, `apollo`, `mac` with aliases and bot usernames). Every host runs the same deterministic ownership rules:
   - **Outbound notifications** render locally on the producing machine with **100% native feature parity** (plan decision sheets, stale-refresh, receipt edits, multi-step gate inputs, multi-question forms, diff-embedded response PDFs, generated images, videos, and MP3s with ID3 metadata), tagged visually by colored bot avatar (`blue` / `orange` / `green`, matching `bob/config.yml`) plus a crisp inline machine chip (`· apollo`).
   - **Inline keyboard callbacks** (`Approve`, decision toggles, `Refresh review`, `Kill`, `Retry`, `/usage` refresh, `/show` drill-downs) are routed **natively by Telegram** exclusively to the bot that sent the message — zero cross-machine proxy, zero shared pending-action store, zero `sase_gateway` RPC surface.
   - **Inbound text, slash commands, and photos** support leading `@<machine>` (and `@all`), Telegram-native `@<bot_username>` autocomplete, `%sase:<machine>` (Bob parity), `%dispatch:<machine>` (SASE TUI/CLI parity), and implicit **swipe-reply routing** (`reply_to_message` to a bot's message). Unmarked messages belong to `default_machine` (`athena`); only `default_machine` replies to unknown-machine typos.
   - **Optional Telegram Forum Topics** (supported by the exact same codebase via an optional per-machine `thread_id`): gives Bryan **both** a unified chronological stream (Telegram's *View as Messages*) and per-machine threads where no `@<machine>` prefix is even needed (Telegram's *View as Topics*).
4. **Ship operational guardrails alongside the feature**: automatic deduplication of `RemoteAttention` echo rows on controller hosts, lifting `quiet-task-beads-telegram` into shared `sase.yml`, `ForceReply` for two-step feedback/custom-answer prompts in groups, machine-prefixed `CopyTextButton`s (`Fork`, `Wait`, `Retry`, `Redo`), a **stale-wake guard** for the intermittently sleeping MacBook, group-safe rate limiting (`18/60`), single-menu `/` command registration, and a read-only `sase telegram status|doctor` CLI (`decisions:plugin-commands`) modeled on `sase bob doctor`.

Almost the entire implementation lives cleanly inside **`sase-telegram`** plus thin machine overlays in **`chezmoi`**, with **zero changes required in `sase-core` or `sase`**.

---

## 1. Current State & Fleet Ground Truth

Before evaluating architectures, it helps to ground the design in how Bryan's three machines and the SASE/Telegram/Bob codebases actually work today.

### 1.1 Machine Profiles (`fleet/fleet.toml`, `chezmoi/home/dot_config/sase/*.yml`, `bob/config.yml`)

| Machine | Role & OS | Availability & Limits | `sase_gateway` | `bob_dispatch` | Current `sase-telegram` |
|---|---|---|---|---|---|
| **`athena`** | Home server (Debian, fleet hub, Bob `writer`) | Always-on, weekly reboot (`max_uptime = "7d"`), home ISP/UPS, `max_running_agents: 8` | Enabled (`service.procs.gateway`) | Enabled (default owner) | `telegram_receiver` + `tg_outbound` (`@sase_athena2_bot`, 1-on-1 DM) |
| **`apollo`** | Rendezvous server (Ubuntu cloud VPS, `watch_hub = true`) | Always-on cloud server, 193 GiB root disk | Enabled (`service.procs.gateway`) | Enabled (`%sase:apollo` / `sase @apollo`) | Disabled (`sase_apollo.yml` explicitly warns against 1-bot `getUpdates` conflict) |
| **`mac`** (`id.machine_name: kellys_mbp`) | MacBook Pro laptop (macOS, primary TUI + Obsidian host) | **Often asleep** (lid closed; `roost` for bounded awake sessions), dynamic hostnames (`kellys-macbook-pro-local`, `kellys-mbp`), 8 GB RAM, `max_running_agents: 1` | Enabled (`service.procs.gateway`) | Enabled (`%sase:mac` / `sase @mac`, asks via `LaunchApproval`) | Disabled (`sase_kellys_mbp.yml` explicitly warns against 1-bot `getUpdates` conflict) |

### 1.2 Why `sase-telegram` Currently Works Only on `athena`

1. **Per-host overlay gating:** Only `sase_athena.yml` defines `axe.routines.telegram` (`tg_outbound`, watching `notifications/notifications.jsonl` with a 60s `max_quiet` backstop) and enables `service.procs.telegram_receiver`. `sase_apollo.yml` and `sase_kellys_mbp.yml` leave `telegram_receiver` disabled and omit `axe.routines.telegram`.
2. **Imperative enable file:** Both CLI wrappers (`sase-telegram/src/sase_telegram/scripts/__init__.py`) exit `0` silently before importing anything unless `~/.sase/telegram_is_enabled` exists (`enabled.py`).
3. **1-on-1 DM assumption baked into auth:** `inbound_handlers/dispatch.py` (`_update_is_from_configured_chat`) enforces `chat_id == configured and sender_id == configured` on callbacks — a predicate that holds only in a 1-on-1 DM where the chat ID equals Bryan's user ID, and rejects every callback in any Telegram group (`chat_id < 0`).
4. **Silent leak on `RemoteAttention` today:** `sase_athena.yml` already enrolls `apollo` in `dispatch.machines`. When the TUI on `athena` runs `reconcile_remote_attention_inbox`, pending gates from `apollo` are projected into `athena`'s `notifications.jsonl` with `sender="remote-attention"`, `action="RemoteAttention"`, and `tags=["attention", "apollo", "gate"]`. Because `sase-telegram`'s `format_notification()` (`formatting.py`) does not handle `RemoteAttention` (and `athena`'s `quiet-task-beads-telegram` rule suppresses only `tab: beads`, not `tab: attention`), `athena` currently forwards `apollo`'s non-bead gates as **generic plain-text bubbles** (`🔔 remote-attention`) with no buttons, no plan preview, and no PDF.

### 1.3 Why Existing Fleet/Mobile Gateway APIs Don't Cover `sase-telegram` Out of the Box

A natural first instinct is: *"All three machines already run `sase_gateway` over Tailscale Serve — why not just let `athena`'s Telegram bot talk to `apollo` and `mac` through `sase_gateway`?"*

Inspecting `sase-core` and `sase` reveals **five concrete gaps** between `sase_gateway` and what `sase-telegram` delivers locally:

1. **`/api/fleet/v1/*` has no non-action notifications feed:** `fleet_attention_handlers.rs` (`fleet_attention_inventory`) explicitly drops `MobileActionKindWire::NonAction | Unsupported`. Workflow completions, response-only PDFs with embedded commit messages and diffs, research outputs, generated images, GIFs/videos, MP3/M4A audio (with `mutagen` ID3 tags), and error digests do not exist on `/api/fleet/v1/*`.
2. **Fleet attention strips rich interactive gate fidelity:** `fleet_attention_handlers.rs` (`execute_fleet_attention`) hardcodes `option_inputs: None`, and `FleetAttentionEntryWire` (`sase_core/src/fleet_attention.rs`) carries only flat `{id, label, requires_tty}` options — no Plan Decisions sheet (`decision_sheet.py`), no revision-bound decision toggles or stale-card refresh (`decision_callbacks.py`), no settled decision receipts (`decision_receipt.py`), no multi-step declared gate inputs (`gate_inputs.py`), no multi-question copy items (`question_copy_facade`), and no plan PDF attachments.
3. **`%dispatch` launch preflights break Telegram launches:** `sase/dispatch/launch_preview.py` rejects any `%dispatch` launch whose controller `cwd` is not a clean, pushed Git checkout (`_published_git_revision`) and explicitly rejects `image_path` / `files` (`_reject_local_only_payload`), `%wait`, `%queue`, `%clan`, and `%hold`. The Telegram receiver runs in `$HOME` (not a Git checkout), launches via `+project` tags or bare home prompts, and routinely launches from photos and albums.
4. **Even `/api/v1/*` (the mobile gateway API) is far behind local `sase-telegram`:** It lacks decision-sheet state/receipts, server-side chat-response + commit + diff PDF assembly, MP3 ID3 metadata, `/usage` windows, `/show` kinship views, custom slash commands (`/tasks`), and cross-surface receipt edits when a remote gate settles in TUI/Obsidian.
5. **Gateway boundary invariant:** `docs/reference/integrations/mobile-gateway.md` states explicitly: *"The gateway never exposes a generic file, shell, or RPC surface."* Pushing Telegram-specific update forwarding or raw bundle reads through `sase_gateway` violates that boundary and creates a permanent two-path maintenance tax across `sase-core`, `sase`, and `sase-telegram` (compounded by `decisions:rust-core-required` requiring Rust wire types + bindings + pin ratchets for every shared backend addition).

---

## 2. Critique of the Original Plan & Justified Requirement Adjustments

Bryan's brief gets the **goal** and **user mental model** completely right: approve plans, review agent output, and launch agents on `athena`, `apollo`, or `mac` from Telegram, with clear machine attribution, deduplication, and `sase-bob` as structural inspiration.

However, five parts of the initial notes need deliberate adjustment to make the system reliable and pleasant on a phone. Each adjustment is called out explicitly below:

| # | Original Note / Assumption | Critique | Justified Adjustment |
|---|---|---|---|
| **1** | *"running (its service? its routine? both?) from all of my machines"* | Running `telegram_receiver` on 3 machines with **one** bot token fails immediately (`409 Conflict`). Running only `tg_outbound` on `apollo`/`mac` while `athena` handles inbound breaks `reply_to_message` attribution and creates an inbound SPOF + custom RPC layer. | Run **both** `telegram_receiver` and `tg_outbound` on every machine, each with **its own bot token** (`@sase_athena2_bot`, `@sase_apollo_bot`, `@sase_mac_bot`) inside one shared private group. |
| **2** | *"support a syntax like `@<machine>` for Telegram messages that I send"* | Bare `@apollo`, `@mac`, `@athena` are parsed by Telegram as **global username mentions** (turning into clickable blue links to unrelated public Telegram users/channels), fight Telegram's group `@` autocomplete, and collide with `/show @<tribe>` and mid-prompt `@research` if parsed naively. | **Keep leading `@<machine>` (and `@all`)** for fast thumb-typing, **restricted to leading token** (or first arg of non-`/show` commands) so `/show @tribe` never collides. **Also accept** native `@<bot_username>` (group autocomplete, never links to strangers), `%sase:<machine>` (Bob parity), `%dispatch:<machine>` (SASE CLI/TUI parity), and **implicit swipe-reply routing** to any bot's message. |
| **3** | *"from all of my machines (mac, apollo, and athena)"* | `sase_kellys_mbp.yml` sets `id.machine_name: kellys_mbp`, not `mac`, and macOS hostnames drift across networks (`kellys-macbook-pro-local`, `kellys-mbp`). Nobody wants to type `@kellys_mbp` on mobile. | Define canonical short names + aliases in `telegram.machines` (mirroring `bob/config.yml`'s `name` + `hosts`), mapping `kellys_mbp` / `mbp` → canonical `mac`. |
| **4** | *(Implicit)* Uninterrupted online assumption for `mac` | Unlike `athena` and `apollo`, `mac` sleeps whenever the lid closes. Telegram buffers `getUpdates` for 24 hours; waking the MacBook 8 hours later and blindly executing stale `/list` commands or old agent launches would be jarring and unsafe. | Add a **stale-wake guard** using Telegram's server-assigned `message.date`: skip stale slash commands (>5m) with a one-line notice, and convert stale launch prompts (>15m) into a one-tap `🚀 Launch anyway` confirmation card instead of blind execution. |
| **5** | *"tag each one with what machine it originated from (de-dup notifications when possible)"* | Today `athena`'s `notifications.jsonl` receives `RemoteAttention` projections from `apollo` (causing duplicate alerts once `apollo` sends directly), and `quiet-task-beads-telegram` exists only in `sase_athena.yml` (causing triplicate bead-triage spam once `apollo` and `mac` enable outbound). | Suppress `RemoteAttention` outbound delivery whenever `remote_attention_alias` is in `telegram.machines`, and promote `quiet-task-beads-telegram` into shared `sase.yml`. |
| **6** | *(Implicit)* Existing DM auth, rate limit, two-step fallback, and copy buttons | In a multi-bot group: (a) current auth checks `chat_id == sender_id`, rejecting all group callbacks; (b) `8/15s` rate limit exceeds Telegram's 20 msg/min group limit; (c) unreplied single-waiter feedback fallback would race across bots; (d) `Fork`/`Wait`/`Retry`/`Redo` copy buttons lack machine prefixes so pasting them would hit `athena`; (e) 3 bots calling `setMyCommands` produces a cluttered 30-item `/` menu. | (a) Separate `allowed_user_id` from `chat_id` (fail-closed); (b) auto-default group rate limit to `18/60`; (c) use Telegram `ForceReply` for two-step prompts and disable unreplied fallback in groups; (d) prepend target machine on `CopyTextButton`s; (e) register group-scoped `/` commands from `default_machine` only. |

---

## 3. Architectural Alternatives Evaluated

Four serious architectures were evaluated against Bryan's requirements, fleet topology, and SASE invariants.

### Option 1: Pure Hub-and-Spoke over `sase_gateway` (1 Bot, 1 Host runs `sase-telegram`)
Only `athena` runs `tg_outbound` and `telegram_receiver`. `apollo` and `mac` run only `sase_gateway`; `athena` polls their gateways for notifications/attachments and proxies launches, kills, and gate answers over Tailscale.

- **Pros:** Keeps the exact existing 1-on-1 DM chat (`@sase_athena2_bot`), single `/` menu, zero new BotFather tokens, and immediate `"mac is unreachable"` errors when the laptop is asleep.
- **Cons:**
  - **Severe feature-parity loss or massive protocol bloat:** Neither `/api/fleet/v1/*` nor `/api/v1/*` supports Plan Decisions sheets/toggles/receipts, chat-response + commit + diff PDFs, MP3 ID3 tags, `/usage`, `/show`, custom commands, or photo launches through `%dispatch`. Bridging all of those across `sase-core` + `sase` + `sase-telegram` would require thousands of lines of Rust/Python code and impose a permanent dual-implementation tax on every future `sase-telegram` feature.
  - **Home-server SPOF:** `athena` reboots weekly (`max_uptime = "7d"`), runs heavy Rust builds, and sits behind home power/ISP. If `athena` is offline, Telegram loses visibility into `apollo` (the always-on cloud rendezvous server!) and `mac` too.
- **Verdict:** **Reject.** Highest complexity, lowest feature parity, worst availability.

### Option 2: Multi-Bot, Separate 1-on-1 DM Chats (3 Bots, 3 DM Chats)
Each machine runs both `telegram_receiver` and `tg_outbound` with its own bot token (`@sase_athena2_bot`, `@sase_apollo_bot`, `@sase_mac_bot`) in three separate 1-on-1 DM chats organized in a Telegram Chat Folder ("SASE").

- **Pros:** Zero `getUpdates` conflicts; 100% native feature parity on every machine; zero SPOF; no `@<machine>` syntax needed (the chat IS the machine); clean per-bot `/` menu; 1 msg/sec DM rate limit per bot; trivial code delta (~100 lines: config-driven credentials, `RemoteAttention` dedup, `sase telegram doctor`).
- **Cons:** Splits Bryan's inbox across three separate chats (requires switching chats to see everything happening across the fleet, no `@all /list` or `@all /update`, and does not directly deliver the unified chat + `@<machine>` workflow Bryan asked for).
- **Verdict:** **Strong fallback — and automatically supported as a zero-code configuration mode of Option 3.** Any user who prefers separate DMs simply sets `chat_id` to their user ID on each bot.

### Option 3: Multi-Bot in One Shared Private Group — the `sase-bob` Ownership Pattern (3 Bots, 1 Chat; Optional Forum Topics) ★ **RECOMMENDED**
Each machine runs both `telegram_receiver` and `tg_outbound` with its own dedicated bot token, all added to **one private Telegram group** with Bryan (4 members total; Group Privacy Mode disabled on all 3 bots). Every machine reads the same shared `telegram.machines` + `telegram.default_machine` config from `sase.yml` (just like `sase-bob` reads `agents.machines` + `agents.writer` from `bob/config.yml`).

- **Pros:**
  - **One unified inbox** with distinct visual machine identities (colored bot avatars matching Bob's `blue` / `orange` / `green` palette + crisp header chips).
  - **100% native feature parity on all three machines, day one:** Every single `sase-telegram` capability — Plan Decisions sheets, stale refresh, settled receipt edits, multi-step declared inputs, multi-question forms with copy buttons, chat+commit+diff PDFs, generated images, GIFs/videos, MP3s with ID3 tags, photo/album launches, `/list`, `/show`, `/kill`, `/fork`, `/bead`, `/changes`, `/macros`, `/usage`, `/update`, custom commands, and cross-surface external-settlement cleanup — runs locally on the owning machine with zero remote translation.
  - **Native Telegram callback routing:** Pressing any inline button on a message sent by `@sase_apollo_bot` delivers the `callback_query` exclusively to `apollo`'s receiver — zero proxying, zero 64-byte callback-data crunch.
  - **Zero SPOF & zero Tailscale dependency:** `athena`, `apollo`, and `mac` each talk directly to `api.telegram.org`. When `athena` reboots, `apollo` and `mac` never skip a beat.
  - **Least-privilege credentials:** Each machine holds only its own bot token (`~/.sase/telegram_bot_token`, mode `0600`); compromising the laptop exposes only `@sase_mac_bot`.
  - **Optional Forum Topics upgrade (Option 3b):** Adding ~40 lines of optional `message_thread_id` support lets Bryan turn Topics on in the same supergroup and switch freely between Telegram's *View as Messages* (one unified stream with topic pills) and *View as Topics* (dedicated `Athena`, `Apollo`, and `Mac` threads with zero `@<machine>` prefix needed inside each thread).
  - **Zero changes in `sase-core` or `sase`:** Lives entirely in `sase-telegram` + `chezmoi`!
- **Cons (all explicitly mitigated in Section 4):**
  - Requires creating 2 new bots in `@BotFather` (~2 minutes one-time) and disabling Group Privacy Mode before adding them to the group (verified programmatically by `sase telegram doctor` via `getMe().can_read_all_group_messages`).
  - Bare `@apollo` turns into a clickable Telegram mention link (mitigated by also accepting native `@sase_apollo_bot` autocomplete, `%sase:apollo`, swipe-replies, and optional Forum Topics).
  - Group rate limit is 20 msg/min per bot (mitigated by auto-defaulting group rate limit to `18/60`).
  - When `mac` is asleep, `@mac` messages queue silently until wake (mitigated by the stale-wake guard; optional Phase 2 health hint from `athena` if desired).

### Option 4: Hybrid Single-Bot (All 3 Hosts Run `tg_outbound` to 1 Bot; `athena` Runs `telegram_receiver` & Proxies Inbound)
All three machines share `@sase_athena2_bot`'s token for outbound sends to the existing DM; `athena` alone polls `getUpdates`, parses machine tags in callback data / messages, and forwards inbound updates over Tailscale to `apollo`/`mac`.

- **Pros:** Keeps existing 1-on-1 DM and single `/` menu; outbound retains local PDF/audio/decision rendering and survives `athena` downtime.
- **Cons:**
  - **`reply_to_message` attribution breaks:** When Bryan replies to a Feedback prompt sent by `apollo`, `athena` does not know which host sent `message_id=45678` unless every outbound send from `apollo`/`mac` synchronously registers message IDs with `athena` (which fails whenever `athena` is offline!).
  - **Violates `sase_gateway`'s boundary:** Requires building a new Telegram-update forwarding RPC endpoint on `sase_gateway` (or a new network listener on every host).
  - **Inbound remains a SPOF on `athena`:** Clicking Approve on an `apollo` plan while `athena` reboots hangs forever.
  - **Still requires per-host inbound housekeeping:** External keyboard cleanup, gate-completion delivery, and `/usage` refresh finishing still need a daemon/tick on `apollo` and `mac`.
  - **Shared secret + uncoordinated rate limit + 64-byte callback squeeze.**
- **Verdict:** **Reject.** Worst of both worlds: all the distributed-systems pain of a proxy without eliminating per-host processes or SPOFs.

### Comparison Matrix

| Criterion | Option 1: Hub + Gateway | Option 2: 3 Separate DMs | **Option 3: 3 Bots in 1 Group (+ Topics)** | Option 4: 1 Bot + Proxy |
|---|---|---|---|---|
| **Unified inbox** | Yes | No (3 chats) | **Yes** (*+ Topics toggle*) | Yes |
| **Feature parity on all 3 hosts** | Poor (or huge rewrite) | 100% native | **100% native** | High outbound, fragile inbound |
| **Survives `athena` reboot/outage** | No (total blackout) | Yes | **Yes** (`apollo`/`mac` unaffected) | Outbound only (buttons dead) |
| **Inline callbacks & Plan Decisions** | Broken / needs new wire | Native | **Native** (Telegram routes to owner) | Fragile (64B cap + RPC) |
| **Feedback replies & photos** | Complex upload proxy | Native | **Native** (`ForceReply` + local download) | Broken reply attribution |
| **`sase-core` / `sase` changes** | Large (Rust + Python) | None | **None** | Large (new gateway RPC) |
| **`sase-telegram` complexity** | Very high | Low | **Moderate (~600–900 LOC)** | High |
| **Token blast radius** | Single token on `athena` | Per-host token | **Per-host token** | Same token copied to 3 hosts |

---

## 4. Recommended Solution: Detailed Design Specification

### 4.1 Mirroring `sase-bob`'s Proven Multi-Machine Patterns

Bryan's hunch to check `sase-bob` was spot-on. Six structural patterns that make `sase-bob` clean across `athena`, `apollo`, and `mac` map directly onto `sase-telegram`:

| `sase-bob` Pattern | `sase-telegram` Equivalent |
|---|---|
| `default_config.yml` ships `bob_dispatch` **disabled** via `sase_config` entry point | `default_config.yml` ships **both** `service.procs.telegram_receiver` and `axe.routines.telegram` (`tg_outbound`) **disabled** via `sase_config` |
| Shared `agents.writer: athena` + `agents.machines` roster in `bob/config.yml` | Shared `telegram.default_machine: athena` + `telegram.machines` roster in `sase.yml` |
| Machine `hosts` list maps `kellys-mbp` → canonical `mac` | Machine `aliases` maps `kellys_mbp` / `mbp` → canonical `mac` |
| Every host runs its own worker; unowned tasks skip (`wrong_machine`), only default refuses typos | Every host runs its own receiver + outbound; unowned messages skip silently, only `default_machine` replies to typos |
| Colored per-machine identity (`blue` / `orange` / `green`) | Colored bot avatars + crisp inline machine pill matching the exact same palette |
| `sase bob status` / `sase bob doctor` (`sase_commands` entry point) | `sase telegram status` / `sase telegram doctor` (`sase_commands` entry point, per `decisions:plugin-commands`) |

### 4.2 Configuration Design (Zero Duplicated Env Vars)

Today `sase_athena.yml` has to duplicate `SASE_TELEGRAM_BOT_USERNAME` and `SASE_TELEGRAM_BOT_CHAT_ID` under both `axe.routines.telegram.env` and `service.procs.telegram_receiver.env`, plus repeat 28 lines of routine boilerplate. Moving defaults into `sase-telegram`'s `default_config.yml` and reading `telegram.*` from merged SASE config (with env vars retaining highest precedence for backwards compatibility and tests) eliminates all duplication.

#### A. Plugin defaults (`sase-telegram/src/sase_telegram/default_config.yml`)

```yaml
telegram:
  machine: "" # Optional explicit machine name override; defaults to id.machine_name / hostname
  default_machine: "" # Canonical owner for unmarked group messages and typo diagnostics
  chat_id: "" # Target DM or group chat ID (env SASE_TELEGRAM_BOT_CHAT_ID overrides)
  allowed_user_id: "" # Authorized human sender user ID (required when chat_id < 0; defaults to chat_id in DM)
  tag_machine: auto # auto (on when len(machines) > 1) | always | never
  stale_command_ttl_seconds: 300 # Skip queued slash commands older than 5 min on wake (0 = off)
  stale_launch_ttl_seconds: 900 # Confirm queued launch prompts older than 15 min on wake (0 = off)
  suppress_remote_attention_for_fleet: true # Dedup RemoteAttention rows whose owner is in telegram.machines
  machines: {}
  commands: {}

service:
  procs:
    telegram_receiver:
      command: ["sase_job_tg_inbound", "--receiver"]
      description: "Telegram inbound long-poll receiver."
      enabled: false
      mode: daemon
      restart: on-failure
      success_exit_codes: [0]

axe:
  routines:
    telegram:
      description: >-
        Fast lane that delivers unread SASE notifications to Telegram within
        seconds of a store change.
      interval: 5
      jobs:
        tg_outbound:
          script: sase_job_tg_outbound
          enabled: false
          trigger:
            provider: fs
            max_quiet: "60s"
            paths:
              - notifications/notifications.jsonl
          description: "Send unread local notifications to Telegram."
```

#### B. Shared fleet config (`chezmoi/home/dot_config/sase/sase.yml`)

```yaml
telegram:
  default_machine: athena
  chat_id: "-100XXXXXXXXXX" # Private "SASE" group (or supergroup with Topics)
  allowed_user_id: "<your-telegram-user-id>"
  machines:
    athena:
      bot_username: sase_athena2_bot
      color: blue
      # thread_id: 2 # Optional: uncomment if using Forum Topics
    apollo:
      bot_username: sase_apollo_bot
      color: orange
      # thread_id: 3
    mac:
      bot_username: sase_mac_bot
      aliases: [kellys_mbp, kellys-mbp, kellys-macbook-pro, kellys-macbook-pro-local]
      color: green
      # thread_id: 4

ace:
  notification_rules:
    # Moved up from sase_athena.yml so apollo and mac never spam duplicate Beads alerts.
    - name: quiet-task-beads-telegram
      description: Keep Beads notifications in SASE without sending them to Telegram.
      match:
        tab: beads
      telegram: false
```

#### C. Thin per-host overlays (`sase_athena.yml`, `sase_apollo.yml`, `sase_kellys_mbp.yml`)

Each machine enables its own receiver and outbound job in six lines (plus `telegram.commands` on `athena`, which stays local to `athena` where `tg_cmd_tasks` runs):

```yaml
# Example: sase_apollo.yml (and identically in sase_athena.yml and sase_kellys_mbp.yml)
service:
  procs:
    telegram_receiver:
      enabled: true

axe:
  routines:
    telegram:
      jobs:
        tg_outbound:
          enabled: true
```

On `mac`, `id.machine_name: kellys_mbp` automatically resolves to canonical machine `mac` via `telegram.machines.mac.aliases` (or explicit `telegram.machine: mac`).

#### D. Per-host bot credentials

Token lookup order in `credentials.py`:
1. `SASE_TELEGRAM_BOT_TOKEN` env var (unchanged)
2. `~/.sase/telegram_bot_token` (mode `0600`, host-local — recommended so the 5s outbound job never touches `gpg-agent`)
3. `pass show telegram_sase_bot_token_<machine>` (e.g., `telegram_sase_bot_token_apollo`), falling back to `pass show telegram_sase_bot_token` for backwards compatibility

Each machine holds **only its own bot's token**. At receiver startup (and in `sase telegram doctor`), `getMe` verifies `me.username.lower() == configured_bot_username.lower()`. On mismatch, the receiver refuses to poll with `EX_CONFIG` (78) and raises a deduped notification — making accidental token-copy `409 Conflict` loops impossible.

---

### 4.3 Inbound Ownership & Routing Rules

Every machine receives every message Bryan sends in the private group (Privacy Mode OFF) and runs the exact same deterministic pure-Python ownership classifier (`sase_telegram/routing.py`) before touching any handler or downloading any photo.

```mermaid
---
title: "Which machine claims an incoming group message?"
accTitle: "Inbound message ownership decision tree"
accDescr: "Every host evaluates the same deterministic ownership rules against telegram.machines: authorized sender, explicit machine target, bot reply, optional forum topic binding, and default-machine fallback."
config:
  layout: dagre
  flowchart:
    rankSpacing: 28
    nodeSpacing: 20
    wrappingWidth: 220
---
flowchart TD
  Q_AUTH{{"`**Authorized sender?**`"}}
  DROP["`**Drop silently**<br/>Fail closed`"]
  Q_EXPL{{"`**Explicit target?**`"}}
  OWN_EXPL["`**Target owns it**<br/>Known machine or @all;<br/>default refuses typos`"]
  Q_REPLY{{"`**Reply to a bot?**`"}}
  OWN_REPLY["`**Replied bot owns it**<br/>Feedback or follow-up;<br/>peers ignore`"]
  Q_TOPIC{{"`**In a machine topic?**`"}}
  OWN_TOPIC["`**Topic owner claims**<br/>Optional Forum Topics`"]
  OWN_DEF["`**Default host claims**<br/>Athena runs; peers skip`"]

  Q_AUTH -->|No| DROP
  Q_AUTH -->|Yes| Q_EXPL
  Q_EXPL -->|"Yes (@m, %sase:m,<br/>@bot, /cmd@bot)"| OWN_EXPL
  Q_EXPL -->|No| Q_REPLY
  Q_REPLY -->|Yes| OWN_REPLY
  Q_REPLY -->|No| Q_TOPIC
  Q_TOPIC -.->|Yes| OWN_TOPIC
  Q_TOPIC ==>|No| OWN_DEF

  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3

  class Q_AUTH,Q_EXPL,Q_REPLY,Q_TOPIC decision
  class OWN_EXPL,OWN_REPLY,OWN_TOPIC,OWN_DEF outcome
  class OWN_TOPIC proposed
  class DROP risk
```

*Caption: Every host evaluates the same deterministic ownership rules against `telegram.machines`: explicit targets and bot replies route directly to their owner, optional Forum Topic threads bind unmarked messages to their topic's machine, unmarked messages otherwise fall to `default_machine` (`athena`), and only `default_machine` answers unknown-machine typos.* *(Rendered with `@mermaid-js/mermaid-cli@12.0.0`, 778.7×750 px, fit 83.8%.)*

#### Exact Routing Precedence & Syntax Matrix

| User Input | Stripped Payload | Who Runs It | Notes |
|---|---|---|---|
| `+sase fix foo` | `+sase fix foo` | **`athena`** (`default_machine`) | `apollo` and `mac` skip silently |
| `@apollo +sase fix foo` | `+sase fix foo` | **`apollo`** | Leading `@<machine>` stripped (case-insensitive, aliases matched) |
| `@sase_apollo_bot +sase fix foo` | `+sase fix foo` | **`apollo`** | Native Telegram group autocomplete — zero stranger-link risk |
| `%sase:apollo +sase fix foo` or `%dispatch:apollo +sase fix foo` | `+sase fix foo` | **`apollo`** | Bob & SASE CLI/TUI parity; zero Telegram linkification |
| `@apollo /list` or `/list @apollo` or `/list@sase_apollo_bot` | `/list` | **`apollo`** | Both prefix and first-arg forms work (except `/show`, where `@<name>` means tribe; use `@apollo /show <ref>` or `/show@sase_apollo_bot <ref>`) |
| `@all /list`, `@all /usage`, `@all /update`, `/update @all` | `/list`, `/usage`, `/update` | **All online machines** | Allowed for read-only/admin commands (`list`, `show`, `usage`, `update`, `changes`); **refused for agent launches** by `default_machine` to prevent accidental 3× launches |
| `@apolo +sase fix foo` (typo!) | — | **`athena` replies with hint** | Fuzzy match against `telegram.machines` (edit distance ≤ 2) or any unknown `%sase:<x>` / `%dispatch:<x>` triggers one helpful reply from `default_machine`: `Unknown machine @apolo — did you mean @apollo? Configured: athena, apollo, mac.` Non-default hosts skip silently. |
| Swipe-reply to `@sase_apollo_bot`'s `ForceReply` or review card | Raw reply text | **`apollo`** | Completes `awaiting_feedback` / `question` / `gate_input`; peers ignore because `reply_to_message.from_user` is another bot |
| Swipe-reply to `@sase_apollo_bot`'s agent completion with `+sase try tests` | `+sase try tests` | **`apollo`** | Natural conversational follow-up on the machine that produced the output (explicit `@athena` prefix overrides if desired) |
| Photo or album with caption `@mac debug this UI` | Prompt + local image path(s) | **`mac`** | Album metadata stages cheaply without downloading; at flush time **only `mac` downloads from Telegram** and launches locally. Peers discard metadata with zero disk/network waste. |
| Inline keyboard button press on any card | Callback payload | **Originating bot** | Telegram delivers `callback_query` exclusively to the bot that created the message — zero routing code required! |
| Message in `🟠 Apollo` topic *(if Forum Topics enabled)* | Message unchanged | **`apollo`** | Topic `message_thread_id` sets the default owner for that thread; explicit `@athena` / `@mac` still overrides |

#### Safety Rules for Multi-Bot Groups

1. **Fail-closed authorization (`dispatch.py`):**
   - Require `chat_id == configured_chat_id` **and** `from_user.id == allowed_user_id` **and** `not from_user.is_bot` on **every** update (`message`, `photo`, `document`, `callback_query`).
   - When `chat_id` is negative (a group/supergroup) and `allowed_user_id` is unset, refuse startup with `EX_CONFIG` (78) and reject every update fail-closed.
   - When `chat_id` is positive (legacy 1-on-1 DM) and `allowed_user_id` is unset, default `allowed_user_id = chat_id` for 100% backwards compatibility.
2. **Two-step prompts with `ForceReply` (`gate_response.py`, `questions.py`):**
   - In group mode, tapping `💬 Feedback`, `💬 Custom`, or entering a text gate-input step sends a short prompt replying to the review card with `ForceReply(selective=False, input_field_placeholder=f"Reply for {machine}…")` (safe because Bryan is the only human in the private group, and avoids `selective=True`'s requirement of an `@mention` or user-authored message).
   - Register **both** the review card's `message_id` and the `ForceReply` prompt's `message_id` in `awaiting_feedback.json` pointing to the same `prefix`, so either reply completes the flow cleanly.
   - Disable the legacy unreplied single-waiter fallback in group mode so an accidental plain message can never race across bots.
3. **Stale-wake guard for intermittent hosts (`mac`):**
   - Compare `time.time() - message.date.timestamp()` on incoming text/photo messages:
     - **Slash commands older than `stale_command_ttl_seconds` (default 300s):** do not execute; send a compact notice (`⏱ Skipped stale /list from 6h ago while mac was offline.`).
     - **Launch prompts older than `stale_launch_ttl_seconds` (default 900s):** do not auto-launch; store the prompt in `pending_actions` and send a compact confirmation card (`💤 mac received a prompt from 6h ago — launch now?` with `🚀 Launch` / `✖️ Discard` buttons).
     - **Inline gate/question callbacks:** always validate against live local bundle state on wake (if still pending and current revision, execute; if stale revision, offer `↻ Refresh review`; if already answered in Obsidian/TUI while asleep, edit into its settled receipt).
4. **Clean `/` command menu (`commands.py`):**
   - In multi-bot group mode, **only `default_machine` (`athena`)** registers commands with `BotCommandScopeChat(chat_id=group_id)`.
   - Non-default bots (`apollo`, `mac`) call `delete_my_commands(scope=BotCommandScopeChat(chat_id=group_id))` so the group `/` menu stays 10 items instead of 30, while still registering `BotCommandScopeAllPrivateChats()` if Bryan ever DMs them directly.
   - Fix `_handle_command` so `/cmd@other_bot` is ignored by every bot except `other_bot`.
5. **Group-safe rate limiting (`rate_limit.py`):**
   - Telegram enforces **20 messages/minute per bot per group** (versus ~1 msg/sec in a 1-on-1 DM).
   - When `chat_id` is negative and `SASE_TELEGRAM_RATE_LIMIT` is unset, default to **`18/60`** instead of `8/15` (= 32/min), preventing `429 Too Many Requests` storms during multi-attachment bursts.

---

### 4.4 Visual & UX Polish (Making It Feel Effortless and Beautiful)

Great multi-machine tooling should be **glanceable in 200 ms on a phone screen**, without noisy boilerplate.

1. **Bot identities matching Bob's machine palette (`bob/config.yml`):**
   - 🔵 **Athena** (`@sase_athena2_bot`) — blue avatar (`home server`)
   - 🟠 **Apollo** (`@sase_apollo_bot`) — orange avatar (`rendezvous server`)
   - 🟢 **Mac** (`@sase_mac_bot`) — green avatar (`MacBook`)
   Matching the exact `blue` / `orange` / `green` colors already configured in Obsidian's `bob/config.yml` means Bryan builds one muscle memory across Obsidian, SASE TUI, and Telegram.
2. **Crisp, unobtrusive inline machine chip on headers:**
   When `tag_machine` resolves active (`len(telegram.machines) > 1` or `always`), append a subtle inline-code chip on the header line — visible in lock-screen push notifications, collapsed consecutive messages (where Telegram hides the sender avatar), and forwarded messages:
   - **Plan / Epic Review (MarkdownV2):** `📋 *opus Plan Review*  _@my\_agent_  · \`apollo\``
   - **Workflow Complete (MarkdownV2):** `✅✏️ *opus Complete*  _@my\_agent_  · \`apollo\``
   - **Agent Launched (MarkdownV2):** `🚀 *opus Launched*  _@my\_agent_  · \`mac\``
   - **User Question (MarkdownV2):** `❓ *Question 1 of 2*  · \`apollo\``
   - **Generic / Custom Gate / HITL (MarkdownV2):** `🛡️ *Launch Approval*  · \`mac\``
   - **Error Digest / Image Generated:** `⚠️ *Error Digest*  · \`athena\`` / `🖼️ *Image Generated* \[gemini\]  · \`apollo\``
   - **HTML command views (`/list`, `/show`, `/usage`, `/update`, `/bead`, `/changes`):**
     - `🤖 <b>Agents</b> · <code>apollo</code> · 2 active`
     - `📊 <b>Usage</b> · <code>mac</code>`
     - `✅ <code>apollo</code> · Update completed successfully; log: …`
   Single-machine setups (`len(machines) <= 1` and `tag_machine: auto`) omit the chip entirely — zero visual regression for existing users.
3. **Machine-aware `CopyTextButton`s (`agent_launch.py`, `agent_actions.py`, `formatting.py`):**
   When multi-machine mode is active, every generated `🍴 Fork`, `⏳ Wait`, `🔄 Retry`, and `🔄 Redo` copy button from a non-default machine (or any machine when explicit) prepends the target machine token — e.g.:
   - `@apollo +sase #fork:my_agent ` (or `%sase:apollo +sase #fork:my_agent ` — worth preferring `%sase:<machine>` in generated copy-text if Bryan wants zero blue stranger-links in sent messages, or `@<machine>` for maximum brevity; configurable via `telegram.copy_target_format: at | directive`, defaulting to `at` for consistency with his requested syntax).
   - **Crucial detail:** Verify the 256-character `CopyTextButton` limit *after* prepending the machine prefix so long retry prompts cleanly fall back to the existing `retry` callback button!
4. **Optional Forum Topics mode (Zero lock-in!):**
   With an optional `thread_id` per machine in `telegram.machines` and `message_thread_id` plumbed through `telegram_client.py`:
   - **Day 1 (Plain Private Group):** Leave `thread_id` unset. One clean single-stream group, zero extra setup.
   - **Day N (Forum Supergroup with Topics):** Toggle *Topics* on in the same group, create `🔵 Athena`, `🟠 Apollo`, and `🟢 Mac`, record their three integer `thread_id`s in `sase.yml`. Now Telegram's built-in **View as Messages** gives the exact unified feed with topic pills, while **View as Topics** gives zero-prefix per-machine rooms — and `@apollo` still works from *General* or any topic! (Note: Telegram expects `message_thread_id` omitted rather than `1` when posting to the General topic.)

---

### 4.5 Complete Deduplication Strategy

Every plausible source of duplicate Telegram notifications across `athena`, `apollo`, and `mac` is handled explicitly:

| Duplicate Source | Mechanism | Exact Dedup Rule |
|---|---|---|
| **1. `RemoteAttention` mirrors on controller hosts** | TUI on `athena` reconciles `apollo` (and later `mac`) gates into `athena`'s `notifications.jsonl` as `action="RemoteAttention"`, `action_data.remote_attention_alias="apollo"`. | In `sase_telegram/outbound.py`, when `suppress_remote_attention_for_fleet: true`, skip any `RemoteAttention` row whose `remote_attention_alias` matches a machine in `telegram.machines` (canonical name or alias). Advance the cursor cleanly past it (mirroring `degraded.skip_outbound_delivery`). Remote machines *not* in `telegram.machines` still deliver! |
| **2. Shared-project Beads triage gates (`tab: beads`)** | `TaskTriage`, `BeadSnooze`, `FlagTriage`, `BeadStaleCleanup` can fire on every machine tracking the same repo. Today `quiet-task-beads-telegram` exists only in `sase_athena.yml`. | Move `quiet-task-beads-telegram` into shared `sase.yml` before enabling `apollo`/`mac` outbound. |
| **3. Shared-repo scheduled routines (`ci_watch`, `refresh_docs`, `toobig_split`)** | Would duplicate if placed in shared `sase.yml`. | Keep exclusively in `sase_athena.yml` (already true today). |
| **4. Bob `#agent` task runs** | All three machines run `bob_dispatch`. | Already strictly single-owner in `sase-bob` (`machine.owned`), so only the owning host creates the bead, launches the agent, and raises notifications. |
| **5. Cross-surface resolution (TUI / Obsidian)** | Bryan approves an `apollo` plan in Obsidian or TUI before looking at Telegram. | `apollo`'s local `tg_outbound` skips already-read notifications (`n.read == True`), and `apollo`'s local `telegram_receiver` runs `_run_post_poll_cleanup()` to edit the Telegram card into its settled receipt and strip buttons. |

---

### 4.6 Diagnostics & Operability: `sase telegram status` & `sase telegram doctor`

Modeled directly on `sase bob status` / `sase bob doctor` (permitted under `decisions:plugin-commands`), register `[project.entry-points."sase_commands"]` with `telegram = "sase_telegram.cli"`:

- **`sase telegram status [-f json]`** (read-only, zero network calls): shows resolved machine identity, `default_machine`, configured fleet roster, chat mode (`dm` / `group` / `forum-topic`), enable flag (`~/.sase/telegram_is_enabled`), credential source, rate limit, `telegram_receiver` service status, `tg_outbound` routine status, degraded state, and pending action counts.
- **`sase telegram doctor [-f json]`** (read-only + bounded Telegram `getMe` / `getChatMember` check): verifies:
  1. This machine resolves cleanly to an entry in `telegram.machines`.
  2. `~/.sase/telegram_is_enabled` exists (actionable hint if absent).
  3. Bot token resolves with mode `0600` (if file) and `getMe().username` **matches** this host's configured `bot_username` (catches accidental token reuse before it causes `409 Conflict`!).
  4. In group mode (`chat_id < 0`): `allowed_user_id` is configured, `getMe().can_read_all_group_messages` is `True` (catches forgotten `@BotFather` `/setprivacy` → Disable or missing remove/re-add!), bot is an active member of `chat_id`, and `rate_limit` is ≤ 20/min.
  5. `quiet-task-beads-telegram` rule is effective so shared bead triage will not spam.
  6. `telegram_receiver` service proc and `axe.routines.telegram.jobs.tg_outbound` are enabled and running.

---

## 5. Concrete Implementation Map

**Repository impact:** Only `sase-telegram` and Bryan's `chezmoi` dotfiles need changes. Zero changes in `sase-core` or `sase`.

### 5.1 `sase-telegram` Changes

| File | Responsibility |
|---|---|
| `src/sase_telegram/config.py` *(new)* | Pure, cached loader for `telegram.*` from merged SASE config (project-local config disabled, matching `custom_commands.py`): resolves `TelegramConfig`, `MachineEntry`, local machine identity (`telegram.machine` → `id.machine_name` → hostname matched against `machines` + `aliases`), chat mode (`dm` / `group` / `forum`), `allowed_user_id`, `thread_id`, and display badge. |
| `src/sase_telegram/routing.py` *(new)* | Pure, API-free inbound ownership classifier: parses leading `@<machine>`, `@all`, `@<bot_username>`, `%sase:<machine>`, `%dispatch:<machine>`, `/cmd@bot`, `/cmd @<machine>`, reply-to-bot ownership, optional `message_thread_id` ownership, fuzzy typo matching (Levenshtein ≤ 2) for `default_machine` refusals, and stale-wake classification (`message.date`). |
| `src/sase_telegram/cli.py` *(new)* | Lightweight `sase telegram status|doctor` entry point (`[project.entry-points."sase_commands"]`), keeping top-level imports cheap (following `sase-bob`'s pattern). |
| `src/sase_telegram/default_config.yml` | Ship `telegram:` defaults plus disabled `axe.routines.telegram` alongside disabled `service.procs.telegram_receiver`. |
| `src/sase_telegram/credentials.py` | Fall back from env vars to `config.py` (`chat_id`, `bot_username`, `allowed_user_id`) and support `pass show telegram_sase_bot_token_<machine>` before legacy `telegram_sase_bot_token`. |
| `src/sase_telegram/outbound.py` & `scripts/sase_tg_outbound.py` | Skip `RemoteAttention` notifications whose `remote_attention_alias` is in `telegram.machines` (when `suppress_remote_attention_for_fleet` is on); advance cursor past skipped rows cleanly. |
| `src/sase_telegram/formatting.py` & `agent_format.py` & `show_format.py` & `usage_format.py` | Append crisp inline machine chip (`· \`apollo\`` / `· <code>apollo</code>`) to headers when multi-machine tagging is active; add machine prefix to `build_fork_copy_text` and agent action copy buttons. |
| `src/sase_telegram/telegram_client.py` | Add optional `message_thread_id`, `reply_markup` accepting `ForceReply`, `get_me()`, and `set_my_commands(..., scope=...)` / `delete_my_commands(scope=...)`. |
| `src/sase_telegram/rate_limit.py` | Default to `18/60` when `chat_id < 0` (group mode) unless `SASE_TELEGRAM_RATE_LIMIT` is explicitly set. |
| `src/sase_telegram/inbound_handlers/dispatch.py` | Fail-closed auth checking `chat_id`, `allowed_user_id`, and `not from_user.is_bot`; apply `routing.py` ownership filter before dispatching text/photos; honor stale-wake guard. |
| `src/sase_telegram/inbound_handlers/commands.py` | Ignore `/cmd@other_bot`; support `/cmd @<machine>` and `@all`; register group-scoped `/` menu only on `default_machine` (non-default bots clear group scope). |
| `src/sase_telegram/inbound_handlers/text_messages.py`, `gate_response.py`, `questions.py` | Send `ForceReply` prompt for two-step flows in group mode; register both review card and `ForceReply` message IDs in `awaiting_feedback.json`; disable unreplied single-waiter fallback in group mode; handle stale-launch confirmation callback. |
| `src/sase_telegram/inbound_handlers/images.py` | Check target machine ownership before downloading single photos/documents; for albums, check caption ownership at flush time before downloading any files. |
| `src/sase_telegram/inbound_handlers/agent_launch.py`, `agent_actions.py`, `update_command.py`, `beads.py`, `macro_commands.py` | Prefix generated Fork/Wait/Retry/Redo copy-text with target machine in multi-machine mode (checking 256-char cap post-prefix); tag command replies with machine chip. |
| `src/sase_telegram/scripts/sase_tg_inbound.py` | Verify `getMe().username` matches configured `bot_username` at receiver startup (exit `78` on mismatch) and warn if group mode has `can_read_all_group_messages == False`. |
| `pyproject.toml` | Add `[project.entry-points."sase_commands"] telegram = "sase_telegram.cli"`. |

### 5.2 Phased Rollout Plan (Safe, Reversible, One Machine at a Time)

1. **Phase 1 — Ship backwards-compatible `sase-telegram` release:**
   - Implement config, routing, group auth, machine tagging, `RemoteAttention` dedup, `ForceReply`, stale-wake guard, group rate-limiting, `CopyTextButton` prefixing, and `sase telegram doctor`.
   - Zero behavior change on `athena`'s existing 1-on-1 DM until config switches to the group!
2. **Phase 2 — One-time Telegram setup (~3 minutes):**
   - In `@BotFather`, create `@sase_apollo_bot` (orange avatar) and `@sase_mac_bot` (green avatar); give `@sase_athena2_bot` a blue avatar.
   - Run `/setprivacy` → **Disable** on all three bots.
   - Create private group **"SASE"** and add all three bots (optionally enable **Topics** and create `🔵 Athena`, `🟠 Apollo`, `🟢 Mac`).
   - Store each bot's token in `~/.sase/telegram_bot_token` (`chmod 600`) on its own host only.
3. **Phase 3 — Enable `apollo` first (canary):**
   - Update `chezmoi` (`sase.yml` shared roster + `quiet-task-beads-telegram`; `sase_apollo.yml` enables `telegram_receiver` + `tg_outbound`).
   - Run `touch ~/.sase/telegram_is_enabled`, `sase telegram doctor`, `sase scheduler restart`, and `sase service proc start telegram_receiver` on `apollo`.
   - Verify: `@apollo /list`, `@apollo +sase ...` launch, plan review approval + receipt edit, workflow completion PDF, and confirm zero `RemoteAttention` duplicates from `athena`.
4. **Phase 4 — Cut `athena` over from DM to the shared group:**
   - Update `sase_athena.yml` to drop legacy duplicated env vars and inherit group `chat_id` from `sase.yml`.
   - Restart `telegram_receiver` and scheduler on `athena`; run `sase telegram doctor`; verify unmarked messages route to `athena`, `@apolo` gives a single typo hint, and `/tasks` stays `athena`-only.
5. **Phase 5 — Enable `mac`:**
   - Update `sase_kellys_mbp.yml`, `touch ~/.sase/telegram_is_enabled`, run `sase telegram doctor`, start service + scheduler.
   - Verify `LaunchApproval` approval from Telegram, `@mac` photo launch, and stale-wake behavior after closing/opening the lid.
6. **Optional Phase 6 (Nice-to-Have Follow-Ups, Not Required for V1):**
   - **Asleep-host heads-up:** When Bryan sends `@mac ...` and `athena` has `mac` enrolled in `dispatch.machines`, `athena` could optionally check `mac`'s cached/quick gateway health and reply quietly (`💤 mac appears asleep — message is queued in Telegram`). Zero SPOF because `mac` still owns execution.
   - **Fleet summary footer on bare `/list`:** `athena`'s `/list` could append a one-line footer summarizing active remote counts from the existing federation cache (`Peers: apollo 2 active · mac asleep — use @all /list`).

---

## 6. Open Decisions for Bryan

Only two lightweight preference choices remain — and the design supports **both** options for each via config:

1. **Plain Private Group vs. Forum Supergroup with Topics:**
   - **Plain Private Group** is the simplest day-1 setup (zero topic IDs to configure, single continuous stream).
   - **Forum Supergroup with Topics** (`🔵 Athena`, `🟠 Apollo`, `🟢 Mac`) takes 60 seconds extra to set up and lets you toggle freely between Telegram's *View as Messages* (unified stream) and *View as Topics* (zero-prefix machine threads).
   - *Recommendation:* Plumb optional `thread_id` in Phase 1 (~40 lines) so you can start in a plain group and flip Topics on anytime with zero code changes — or start directly with Topics if you already like Telegram Topics.
2. **Copy-button target prefix (`@apollo` vs. `%sase:apollo`):**
   - `CopyTextButton`s (`Fork`, `Wait`, `Retry`, `Redo`) can prepend `@apollo ` (shortest, matches your requested syntax, though Telegram linkifies `@apollo` in the sent bubble) or `%sase:apollo ` (zero stranger-linkification, pasteable into Bob too).
   - *Recommendation:* Accept both on input; default generated copy-text to `@<machine> ` (with `telegram.copy_target_format: directive` available if blue `@apollo` links annoy you).
