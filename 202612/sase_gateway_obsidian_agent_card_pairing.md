# Pairing the SASE Gateway with Obsidian Agent Cards

_Prepared 2026-12-21 · Bead [`sase-223`](https://github.com/sase-org/sase--beads/blob/main/pages/sase-223/README.md) · Bob task `sase_bob.md#^how-to-sase-gateway`_

## TL;DR

**Nothing needs configuring. The only step left is a one-time pairing of the Mac's
Obsidian with athena's gateway.** The Epic 5 rollout (`sase-1yx.11`) turned every
switch on and then recorded _"pairing left to Bryan"_. As of today athena's gateway has
**zero paired devices**, so the card shows **Gateway not paired**.

The fix takes about 30 seconds. You have **5 minutes** between steps 1 and 3:

```bash
# 1 · On athena (SSH is fine), as bryan:
sase mobile gateway pair
#   Pairing code: 123456        ← example output
#   Pairing ID:   pair_abc123
#   Expires at:   2026-12-21T…Z
```

2. In Obsidian on the Mac, click **Pair SASE gateway** on the card. You can also run the
   command-palette entry _bob-ledger-tools: Pair SASE gateway_.
3. **Gateway URL** is already filled in from `agent_card.gateway_url`. Paste the
   **Pairing ID**, type the **Pairing code**, and click **Pair**. The notice _"SASE
   gateway paired on this device."_ confirms it worked.
4. Reopen the `sase-220` card. The Gate section now shows the plan's real option
   buttons in place of the purple button.

---

## 1. What is already in place (verified 2026-12-21)

Each layer was checked live on athena and over SSH on the Mac:

| Layer | Setting | Where | Status |
| --- | --- | --- | --- |
| Gateway process | `service.procs.gateway.enabled: true` | chezmoi `sase_athena.yml` | ✅ running, `127.0.0.1:7629`, v0.46.13 |
| Pairing protocol | `pairing.issuance = owner_local_v1` | `GET /api/v1/health` | ✅ advertised |
| Private HTTPS | Tailscale Serve `/ → http://127.0.0.1:7629` | `tailscale serve status` on athena | ✅ `https://athena.<tailnet>.ts.net` (tailnet only) |
| Mac → gateway | HTTPS health probe from the Mac | `ssh mac curl …/api/v1/health` | ✅ `status: ok` |
| Gate IDs on notes | `bob_sase.gateway.gate_id: true` | chezmoi `sase_athena.yml` | ✅ (this is why the card has a **Gate** section at all) |
| Card answering | `agent_card.gateway_answers: true` | `~/.config/bob/config.yml` (Mac, deployed) | ✅ |
| URL prefill | `agent_card.gateway_url: https://athena.<tailnet>.ts.net` | `~/.config/bob/config.yml` (Mac, deployed) | ✅ |
| **Device token** | bearer token in Obsidian device-local storage | Mac Obsidian (`bob-ledger-tools:sase-gateway-auth:v1`) | ❌ **missing** |

The athena state root confirms it: `~/.sase/mobile_gateway/` has no `devices.json`, and
the audit log has no `/api/v1/session/pair/finish` rows. No device has ever paired.

## 2. What pairing does

Three properties of pairing matter. The pairing code is minted **on the filesystem**,
not over HTTP, so only your athena account can create one. The Mac exchanges the code
for a bearer token **once**. That token lives **only on that one device**: never in
vault notes, `data.json`, `config.yml`, or anything that syncs.

```mermaid
---
title: "What happens when you pair Obsidian with the SASE gateway?"
accTitle: "SASE gateway pairing handshake for the Obsidian Agent Card"
accDescr: "The sase CLI on athena issues an owner-local pairing challenge. Obsidian on the Mac sends the pairing ID and code over Tailscale Serve to the gateway, receives a bearer token once, stores it device-locally, and then fetches live gate details with it."
config:
  sequence:
    useMaxWidth: false
    wrap: true
    width: 150
---
sequenceDiagram
  autonumber
  participant CLI as sase CLI (athena)
  participant OBS as Obsidian (Mac)
  participant TS as Tailscale Serve (athena)
  participant GW as sase_gateway :7629
  CLI->>GW: GET /api/v1/health (requires owner_local_v1)
  CLI->>CLI: write pairing challenge file (owner-local, no HTTP)
  Note over CLI: prints Pairing ID + 6-digit code (5-minute expiry)
  Note over OBS: You click Pair SASE gateway, URL is prefilled, type ID + code
  OBS->>TS: POST /api/v1/session/pair/finish (https)
  TS->>GW: proxy to 127.0.0.1:7629
  GW-->>OBS: device record + bearer token (returned once)
  Note over OBS: token saved in Obsidian device-local storage only
  OBS->>TS: GET notification for the card's gate_id (Bearer)
  TS->>GW: proxy
  GW-->>OBS: live gate with its original option buttons
```

_Pairing is a two-machine handshake. athena mints a short-lived code locally, and the
Mac trades it once over the private tailnet URL for a token that stays on the Mac._

The Mac registers as `display_name: "Obsidian (bob-ledger-tools)"`,
`platform: "desktop"`. The gateway accepts any platform string, so a desktop Obsidian is
a normal device, just like the Android app.

## 3. What the Gate panel will show

The Gate section appears only on desktop. It also needs `gateway_answers: true` and a
`needs_you` dispatch note that carries a safe `gate_id`, and all of that is already
true. From there, three checks decide what you see:

```mermaid
---
title: "Which Gate panel will the Mac's Agent Card show?"
accTitle: "Agent Card gate panel decision path on desktop"
accDescr: "On desktop with gateway answers enabled, three checks choose the panel: no stored device token shows Gateway not paired, an unreachable gateway shows Gateway disconnected, a rejected token shows Session expired, and otherwise live gate options appear. Pairing once moves the card past the first check."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 16
    wrappingWidth: 220
---
flowchart TD
  Q3{{"`**Device token stored?**`"}}
  Q4{{"`**Gateway reachable?**`"}}
  Q5{{"`**Token accepted?**`"}}
  UNP["`**Gateway not paired**<br/>the card today`"]
  DIS["`**Gateway disconnected**<br/>Retry button`"]
  EXP["`**Session expired**<br/>Pair again button`"]
  READY["`**Live gate options**<br/>answer from the card`"]
  Q3 -->|No| UNP
  Q3 -->|Yes| Q4
  Q4 -->|No| DIS
  Q4 -->|Yes| Q5
  Q5 -->|"No (401/403)"| EXP
  Q5 ==>|Yes| READY
  UNP -.->|"pair once"| Q3
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class Q3,Q4,Q5 decision
  class READY outcome
  class UNP,DIS,EXP risk
```

_With no stored token the card never makes a network request. It stops at "Gateway not
paired", and pairing once clears that check for good on this device._

Other panels you may see after pairing:

| Panel text | Cause | What to do |
| --- | --- | --- |
| Already answered · waiting for harvest | `409`: answered in TUI or Telegram first | Nothing; harvest updates the note |
| Gate changed or expired | `410`: gate was edited or replaced | **Refresh to check** |
| Answer in SASE or Telegram | gate needs a terminal, structured inputs, or a multi-question form | Answer it there; the card never shows a dead button |
| Answered · waiting for harvest | your answer was accepted | Nothing; the card stays locked until harvest runs |
| Answer in Telegram or SASE on desktop | Obsidian **mobile** (never makes network calls) | Expected by design |

## 4. Gotchas

- **Typos cost a code.** The gateway consumes a pairing ID on its **first** finish
  attempt, even when the code is wrong or expired. If pairing is refused, run
  `sase mobile gateway pair` again. Do not retype into the old ID.
- **Run `pair` on athena, as `bryan`.** The challenge is written to
  `~/.sase/mobile_gateway/pairing/`, the gateway's own state root. Running it on the Mac
  or apollo mints a code that athena's gateway has never seen.
- **Use the `https://` tailnet URL.** The plugin accepts only `https://…` or loopback
  `http://127.x / localhost`. The Mac's `127.0.0.1` is the Mac itself, and the gateway
  binds only athena's loopback. Something like `http://athena:7629` is rejected outright.
- **Each device pairs once.** The token lives in Obsidian device-local storage, so a
  second desktop Obsidian (for example on athena) needs its own pairing. Mobile Obsidian
  never pairs.
- **Unpairing.** The command-palette entry _Clear SASE gateway pairing_ deletes the
  token on that device. Server-side revocation exists in the Rust store, but there is
  **no CLI for it yet**, so a cleared token's hash stays valid on athena. That is
  acceptable on a tailnet-only gateway, but worth knowing.

## 5. From scratch: a new host or a reset machine

You only need this if the setup above is ever lost. These are the same settings, in
order:

```bash
# athena (gateway host)
sase service proc enable gateway          # or service.procs.gateway.enabled: true in chezmoi
sase mobile gateway start                 # delegates to the service host
tailscale serve --bg http://127.0.0.1:7629
tailscale serve status                    # note the https://<host>.<tailnet>.ts.net URL
```

```yaml
# athena sase config (chezmoi sase_athena.yml): publish gate IDs on needs_you notes
bob_sase:
  gateway:
    gate_id: true
```

```yaml
# ~/.config/bob/config.yml (chezmoi, shared): turn on card answers and prefill the URL
agent_card:
  gateway_answers: true
  gateway_url: https://<host>.<tailnet>.ts.net
```

Then pair as in the TL;DR. `sase bob doctor` reports the `gateway.gate_id` check: Bob
must ship `--gate-id`, and `HostCompletion.pending_notification_id` must exist.

## 6. How to confirm it worked

1. The `sase-220` card, or any Needs-you dispatch card, shows option buttons such as
   _Approve_ and _Reject_ in the Gate section.
2. On athena, `~/.sase/mobile_gateway/devices.json` exists and lists
   `Obsidian (bob-ledger-tools)` with platform `desktop`.
3. `~/.sase/mobile_gateway/audit.jsonl` gains a `/api/v1/session/pair/finish` row with
   outcome `success`.

## Sources

- Plugin: `bob-plugins` · `plugins/bob-ledger-tools/src/142o-agent-gateway-model.js`
  (config keys, URL rule, storage key) and `271m-plugin-agent-gateway.js` (Pair modal,
  `pair/finish`, panel states); `docs/agent-chips.md#agent-card-gateway`.
- Gateway: `sase-core` · `crates/sase_gateway/src/routes/mobile_handlers.rs`
  (`pair_finish`), `wire.rs` (`PairingDeviceMetadataWire`, platform is a free string),
  `routes/router.rs` (notification and action routes).
- CLI and operations: `sase` · `src/sase/integrations/mobile_gateway.py` (health check,
  then owner-local issue); `docs/reference/integrations/mobile-gateway.md`;
  `docs/contribute/mobile-mvp-runbook.md` (Tailscale Serve).
- Dispatch side: `sase-bob` · `src/bob_sase/gateway.py`; `docs/dispatch.md`
  (`gateway.gate_id`).
- Rollout record: bead `sase-1yx.11` notes (_"Pairing not run from this agent… pairing
  left to Bryan"_).
- Live checks on 2026-12-21: `sase service proc show gateway`, `tailscale serve status`,
  `/api/v1/health` from athena and the Mac, the Mac's deployed `~/.config/bob/config.yml`,
  athena's `~/.sase/mobile_gateway/`.
