# Targeting the MacBook from an Obsidian sase block

_Research for bead sase-254. Probed 2026-12-26 on athena and, over SSH, on the awake MacBook. This report recommends building a small identity fix plus the same dispatch setup apollo already has. It does not recommend a new launch transport._

## Short answer

Yes. Do this. The feature the note asks for is already the Bob dispatch design, and the MacBook is already most of the way there.

Bryan should target the laptop by writing a task fence `sase @mac` (capture spells the same choice `%sase:mac`). That fence is parsed today. What does not work today is the name `mac`: Bob decides which computer owns a task by comparing that name with the computer's hostname slug, and the MacBook's slug is `kellys-macbook-pro-local`. Add one optional `host:` field so the address token can be `mac` while the hostname stays what mail already depends on. Then turn on the dispatch switches apollo already uses, enable the gateway that Tailscale Serve is already pointed at, enroll the laptop in the fleet as `mac`, and pair Obsidian to that gateway.

The gateway is the right process for answering gates. It is not the process that launches the Bob task. The laptop's own dispatch tick launches the agent, the same way athena and apollo do. A gate does not keep the model process alive while Bryan decides (`decisions:gates-never-block`).

A cron job at 3am will not update the laptop. The Mac sleeps through that hour, and cronrun skips a job that starts in a dark wake. Schedule the update for hours the lid is likely open, and skip it when an agent is running.

Computer use is a later project. This work only keeps the agent inside the login session the Mac already uses.

## What is already true

Bob, not SASE's `%dispatch`, chooses where an Obsidian task runs.

- The address is the fence info string. `sase` or `sase @mac` are the only valid openers (`bob-cli` `src/native/sase_opener.rs`). Capture writes that same fence: the MACHINE menu glues the chosen name to `%sase:`, and the stored block is `sase @name`.
- The named machine claims and runs the task. A machine that is down does not hand the task to anyone else. An unknown name is owned by `agents.writer` only long enough for that writer to record a refusal (`unknown_sase_machine`).
- `%dispatch` inside a block is refused. sase-bob tells the author to write `%sase:<machine>`. That string is the capture spelling, which creates the fence. It is not a directive you put in the fence body. The body stays a normal SASE recipe (`%m:`, `#plan`, and the rest).
- Each configured machine runs its own tick for the tasks it owns. athena's and apollo's overlays enable `bob_dispatch`, `bob_dispatch_lane`, `bob_sase.dispatch.enabled`, and `feature_flags.approved_launch`. The shared `sase.yml` already sets plan mode, research mode, enforcement, and the high approved-launch caps.

The laptop, probed while the lid was open, on AC, roost inactive:

| Fact | Value |
| --- | --- |
| `hostname` / `scutil --get HostName` | `Kellys-MacBook-Pro.local` |
| Bob hostname slug | `kellys-macbook-pro-local` |
| SASE `id.machine_name` | `kellys_mbp` (`sase_kellys_mbp.yml`) |
| SSH alias and the name Bryan asked for | `mac` |
| `sase`, `sase-core-rs`, `sase-bob` | Same git describe as athena that hour: `0.19.0+955.g35f95fcaf`, `0.47.2+1.g5e4d03fbe`, `0.1.0+untagged.g392f904d1`. Separate editable checkouts, so they will drift. |
| Service host | LaunchAgent `sh.sase.service`, loaded in the GUI session |
| Scheduler | Running |
| Gateway | Disabled. Nothing listens on `127.0.0.1:7629` |
| Tailscale Serve | Already proxies `https://kellys-macbook-pro.tail297af1.ts.net` to port 7629 |
| Fleet enrollment from athena | apollo only. The Mac is not enrolled |
| Bob `agents.machines` | athena and apollo only. `writer: athena` |
| Vault sync | LaunchAgent every 60 seconds |
| Crontab | `bob tick` every 5 minutes. That is Bob's own ref/calendar pass, not SASE dispatch. No sase-update job |

Idle cost on the Mac is already about 570 MB RSS for the service host, the scheduler, and fifteen axe routine processes, including `bob_dispatch` and `bob_dispatch_lane`. Those two routine processes are resident even though their jobs are still disabled. Athena's gateway process is about 21 MB RSS. Enabling the gateway is a small add on top of a scheduler the laptop already pays for.

Default `max_running_agents` is 10. The Mac overlay does not lower it. Athena's overlay sets 8. A laptop should not inherit 10.

## How a task would run

```mermaid
---
title: "Who launches a Bob task addressed to the Mac, and who answers its gate?"
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 32
    wrappingWidth: 280
---
flowchart TD
  EDIT["`**Task fence sase @mac**<br/>written in the vault`"]
  SYNC["`**Vault sync**<br/>Mac LaunchAgent, every 60 s`"]
  LANE["`**Mac dispatch lane**<br/>claims the task and launches`"]
  AGENT["`**Agent turn**<br/>child of the login-session service host`"]
  GATE["`**Gate shell**<br/>agent turn has already finished`"]
  CARD["`**Obsidian Agent Card**<br/>Mac gateway_url only`"]
  EDIT --> SYNC --> LANE --> AGENT --> GATE --> CARD
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef go fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef wait fill:#FDF6E4,stroke:#A16207,stroke-width:1.5px,color:#5C3B00
  class EDIT,AGENT muted
  class SYNC,LANE go
  class GATE,CARD wait
```

_The card posts to the owning machine's gateway. It does not fall back to athena. The model process is gone before the card is answered._

Latency floor while the Mac is awake: one or two vault-sync intervals, then the lane. Sync is every 60 seconds, and a tag settles only after two sightings with a sync between them (`dispatch.settle_seconds` defaults to 10, and the sync gap dominates). Expect on the order of a minute or two, then a normal local launch. A December 22 measurement on athena saw about 10 minutes, mostly a separate 5-minute admission poll. The short lane and `launch_admission` have since replaced that shape; do not budget the old 10 minutes, and do not promise seconds either.

While the Mac sleeps, the task waits. That is the rule already written for every named machine. Do not add failover onto athena. A Mac task is often a task that must see the laptop.

## Critique of the note

The goal is sound. The four notes mix one real gap with three mechanisms that are the wrong lever.

**`@mac` in a sase block.** The spelling exists. Obsidian already draws `@apollo` from the fence and warns on an unknown name. The gap is that `mac` is not a configured machine, and it cannot become one by config alone. Ownership is `owner == hostname_slug()` (`bob-cli` `src/native/agents/ownership.rs`). The claim stamps `dispatch_host` with that same slug (`bind.rs`). On this Mac those are `kellys-macbook-pro-local`, not `mac`. A row named `mac` with today's code makes the task belong to `mac`, and the laptop then refuses it as `not_writer` because its slug is not in the list. The task would wait forever.

**"I need the gateway running to answer gates."** Half of that is right. A gate lives on the machine that launched the run. With `agent_card.gateway_answers: true`, the Agent Card talks only to that machine's `gateway_url`. A non-default machine with no URL gets a message and zero network calls. Athena's `agent_card.gateway_url` is not a fallback (`bob-plugins` `docs/agent-chips.md`). So the Mac gateway has to be up, the row needs `gateway_url: https://kellys-macbook-pro.tail297af1.ts.net`, and each Obsidian device that should answer has to pair with that gateway. Pairing is per device and per gateway. Athena's existing pair does not carry over.

The gateway still does not launch the Bob task. The tick does, locally, under `sh.sase.service`. That LaunchAgent is already in the GUI login session, which is also the session a later computer-use agent would need. `%dispatch:mac` from athena is a second door for a one-off prompt after enrollment. It goes through the same gateway's agent bridge, so those processes land in the same session. Bob blocks must keep refusing `%dispatch`. Two doors, one session.

**A 3am cron to update sase.** The laptop is asleep then. cronctl's own rules: Mac jobs do not run while it sleeps, and a job that starts during a dark wake is logged as skipped. Roost can hold the lid shut and awake, and the last roost session on this probe had already ended in a confirmed sleep. An update that must happen needs a schedule inside waking hours, and it must no-op when the checkouts are already current.

The install itself has to be `just install-dev` from the editable checkouts, the same path both machines use now. `uv tool install` from PyPI would replace that layout. `decisions:global-install-is-human-only` forbids agents and monitors from running that installer. A chezmoi cron job is the human-owned place for it. The job skips when any agent is running, then restarts the scheduler and the gateway so they are not left on the old binary. Remote-dispatch docs already warn that a supervised gateway keeps the pre-upgrade binary until it is restarted.

**Computer use.** Useful direction, wrong scope for this bead. Troubleshooting the Mac, and having a logged-in session, fall out of the dispatch host above. Driving the GUI needs TCC grants, an accessibility story, and a product decision this bead does not contain.

## Requirement adjustments

These replace lines in the bead note. The planner should treat them as the requirements.

1. **Authoring stays `sase @mac`.** Capture's `%sase:mac` is how that fence gets written. No new in-body directive. No `%dispatch` in the block. Ad-hoc `%dispatch:mac` is allowed from a SASE prompt after fleet enrollment, and it is not the Obsidian path.
2. **`mac` is an address token, not the hostname.** Add optional `agents.machines[].host`. `name` is what `@mac`, the pill, and `dispatch_host` use. `host` is the slug `hostname_slug()` must equal. Omitted `host` means `name` is the slug, so athena and apollo rows stay valid. Stamp `dispatch_host` with the row's `name`. Report `current_host` as that name. Do not change `scutil HostName`. The mail runbook sets it back to `Kellys-MacBook-Pro.local` on purpose.
3. **Ship the bob-cli change before the config row.** Today's parser ignores unknown keys, so a `host:` field does not break an old binary. A `name: mac` row does: the old Mac binary will not recognize itself. Install the new bob on athena, apollo, and the Mac, then add the row.
4. **Leave `id.machine_name: kellys_mbp`.** Enroll the fleet alias as `mac`. The three names are the SSH/Bob token (`mac`), the SASE id (`kellys_mbp`), and the hostname slug (`kellys-macbook-pro-local`). Enrollment keys off the installation pin and the chosen alias.
5. **Copy apollo's dispatch switches onto `sase_kellys_mbp.yml`, and cap agents.** Enable the gateway proc, both dispatch jobs, `bob_sase.dispatch.enabled`, `live_updates`, and `approved_launch`. Set `max_running_agents: 2`. Keep the shared private-source list. The lane process is already resident, and the user asked for speed, so leave the lane on.
6. **Update job: `20 9,15,21 * * *` on `mac` only, New York time.** Idempotent fast-forward of the sase, sase-core, and sase-bob checkouts when they are clean. `just install-dev -y` only when one of those HEADs moved. Skip when an agent is running. Restart scheduler and gateway after an install. No secrets in the crontab. Bob-cli's own upgrade stays out of this job. It follows bob-cli's release train and has to be on the Mac before the config row.
7. **Computer use is out of scope.** Do not add screen recording, Accessibility grants, or a computer-use tool. Do record, in the runbook, that the service host is a GUI-session LaunchAgent and that a sleep or a logout stops both launch and gate answers.
8. **No failover.** A down Mac waits. The writer records a refusal only for an unknown name, not for a known machine that is asleep.

## Recommended solution

One bob-cli change, then config and enrollment that mirror apollo.

**bob-cli.** On `AgentMachine`, add `host: Option<String>`, parsed like `gateway_url`: optional, slug-checked, unique. Resolve the running computer to the row whose `host` (else `name`) equals `hostname_slug()`. Ownership, `not_writer`, and `wrong_machine` compare against the row's `name`. `bind` writes that `name` into `dispatch_host`. The Obsidian plugin already looks up `dispatch_host` against `machines[].name` and uses that row's `gateway_url`, so it needs no change once the stamp is `mac`.

**Bob config**, after that binary is installed on all three machines:

```yaml
- name: mac
  host: kellys-macbook-pro-local
  label: MacBook
  color: green
  gateway_url: https://kellys-macbook-pro.tail297af1.ts.net
```

**`sase_kellys_mbp.yml`.** Gateway enabled. Dispatch tick and lane jobs enabled. `bob_sase.dispatch.enabled`, `live_updates.enabled`, `allow_public` matching apollo, `feature_flags.approved_launch: true`, `max_running_agents: 2`. Restart the scheduler after the overlay is applied.

**Enrollment, by a person.** Enable the gateway, confirm `curl` to the MagicDNS health URL, issue a bootstrap on the Mac, `sase machine init` from athena with alias `mac`. The bootstrap is a single-use secret: it stays out of beads, plans, and this report. In Obsidian on each device that should press gate buttons, run **Pair SASE gateway** against the Mac URL. `sase mobile gateway pair` on the Mac if the phone should answer too.

**Cron.** The schedule in adjustment 6, in `cron:` data, machine `mac` only.

**Proof Bryan can see.** On an awake Mac, a task whose fence is `sase @mac` shows "Will run on mac", the Mac's tick claims it, and the agent row is on the laptop. A gate on that run gets option buttons on the Agent Card, and the card's request goes to `kellys-macbook-pro.tail297af1.ts.net`, not athena. A 3am slot is absent from `cronctl list`. `sase machine list` on athena includes `mac`.

## What the workers have to respect

- Vault files stay read-only. Bob config changes go through chezmoi, and vault bytes change only through `bob` verbs.
- `decisions:global-install-is-human-only`: no agent runs `just install-dev` on the Mac. The cron is the installer. A human passes `-y` because cron has no TTY.
- `decisions:gates-never-block`: do not keep a model process parked on the gate. The gateway plus the gate shell is the answer path.
- Bootstrap secrets never go in a bead, a plan, or a commit.
- Old bob must be upgraded before the `name: mac` row is deployed.
- Plugin `main.js` is generated. This plan should not need a plugin edit. If a worker finds the card still keys off the raw hostname, stop and fix the stamp rather than teaching the plugin both names.
