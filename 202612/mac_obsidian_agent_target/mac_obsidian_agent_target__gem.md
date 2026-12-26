# Targeting the MacBook (`@mac`) for SASE Agents from Obsidian Tasks

**Bead:** `sase-254` (`sase_bob.md#^mac`)  
**Scope:** Cross-repo architectural research across `sase`, `sase-core`, `bob-cli`, `sase-bob`, `bob-plugins`, `chezmoi`, and `fleet`, plus live read-only inspection of `athena`, `apollo`, and `mac` (`Kellys-MacBook-Pro`).

---

## 1. Executive Summary & Verdict

### Is this a good idea?

**Yes — with a narrowed purpose and several meaningful adjustments to the original notes.**

Adding `@mac` as a third target alongside `@athena` and `@apollo` makes genuine sense for **tasks that require Bryan's logged-in macOS Aqua desktop session, local Mac apps/Keychain/browser context, or Mac-only workflows** (and as an incremental foundation toward bounded computer use). However, **it is the wrong default for ordinary MacBook CLI/system troubleshooting**: an agent running on `athena` over passwordless tailnet SSH (`ssh mac`) is safer, faster, avoids competing for the MacBook's 8 GiB RAM and 94 GiB free SSD, and still works when SASE on `mac` itself is wedged or broken.

### Five Surprising Empirical Findings (Live Audit)

Before choosing an architecture, inspecting `mac`, `athena`, `apollo`, and the codebases turned up five facts that invert several initial assumptions:

1. **`sase_gateway` is NOT the resource problem — the 13 `sase axe` Python routines already running on `mac` are.**
   - `sase_gateway` (Rust) uses **~21 MiB RSS and 0.0% CPU** on `athena` (29.5 MiB on `apollo`).
   - Meanwhile, `sh.sase.service` and `sase scheduler` are **already running** on `mac` with **13 separate Python `axe routine run` processes**, silently consuming **~507 MiB RSS idle** (6.3% of total 8 GiB RAM) and spiking to **~580 MiB RSS / 70.5% CPU** during `sase_job_sidecar_auto_sync` — including **~65 MiB** wasted on `bob_dispatch` and `bob_dispatch_lane` even though both jobs are disabled!
   - Cutting unneeded routines while enabling `sase_gateway` will leave `mac` using **~230 MiB less RAM than it uses right now while doing nothing**.
2. **Tailscale Serve and `sase-bob` are already half-configured on `mac`.**
   - `tailscale serve status` on `mac` **already** proxies `https://kellys-macbook-pro.tail297af1.ts.net` to `http://127.0.0.1:7629`.
   - `sase`, `sase-core-rs`, `sase-bob`, `claude`, `codex`, `agy`, `grok`, and `bob 0.10.0+286.g86137c0` are already installed on `mac`, and `sase bob doctor` passes with **0 errors, 0 warnings**.
3. **There is a hard hostname-vs-alias blocker in `bob-cli` for `@mac`.**
   - `mac`'s pinned hostname is `Kellys-MacBook-Pro.local`, so `bob-cli`'s `vault_sync::hostname_slug()` returns **`kellys-macbook-pro-local`** (and historically drifted to `kellys-mbp`, tracked in `bob-cli-ew`).
   - `bob-cli` currently compares `agents.machines[].name == hostname_slug()` in `ownership.rs`, `vault_sync/marker.rs`, and stamps `dispatch_host = hostname_slug()` in `bind.rs`. Adding `name: mac` without adding host-alias matching in `bob-cli` will cause `not_writer`, break `bob-plugins` pill/gateway lookups, and disable `agent-tasks-changed`.
4. **Locally authored `@mac` tags will actually start *slower* than `@athena`/`@apollo` without a small `bob-cli` fix.**
   - `bob vault-sync` (`src/native/vault_sync/marker.rs`) commits local edits *before* taking its diff snapshot, so it never touches `agent-tasks-changed` for tags typed locally in Obsidian on `mac`. That prevents the 2-second `bob_dispatch_lane` short lane from waking, forcing local `@mac` tags onto the 60-second tick + vault-sync settle path (~70–130s).
5. **A "nightly 3 AM cronjob running `sase update`" on `mac` has four serious flaws.**
   - `cronrun` skips macOS dark wakes, and `cron` never catches up runs missed while the lid is closed — so a 3 AM job will almost never execute.
   - `mac` runs editable dev installs (`sase` is 955 commits ahead of PyPI `v0.19.0`), so `sase update` triggers a **local Cargo build of `sase-core`** (already occupying **9.2 GiB** in `sase-core/target`), thrashing an 8 GiB M1 laptop and draining battery if run unguarded.
   - `sase update` (`src/sase/main/update_restart.py`) restarts `scheduler` **but never restarts `gateway`**, silently leaving `sase_gateway` on the stale pre-upgrade binary and causing fleet version skew.
   - `sase-core` already publishes `universal2-apple-darwin` wheels to PyPI every few commits (`v0.47.2` is 1 commit behind `master`), offering a clean path to stop compiling Rust on `mac` altogether.

---

## 2. Ground-Truth Audit: `mac` vs. `athena` and `apollo`

Empirical measurements collected on 2026-12-26 from `chezmoi`, `fleet`, and read-only host probes:

| Dimension | `athena` (home server) | `apollo` (DO server) | `mac` (`Kellys-MacBook-Pro`) |
| --- | --- | --- | --- |
| **Hardware** | Always-on Linux server | 16 vCPU, 31 GiB RAM, 193 GiB disk (24 GiB free) | Apple M1, 8 cores, **8 GiB RAM** (46% free), 460 GiB SSD (**94 GiB free**, warns at 10% / ~46 GiB) |
| **Availability** | 24/7 | 24/7 | Sleeps when lid closed unless `roost` session active |
| **OS Hostname / `bob` slug** | `athena` / `athena` | `apollo` / `apollo` | `Kellys-MacBook-Pro.local` / **`kellys-macbook-pro-local`** |
| **SASE overlay & `machine_name`** | `sase_athena.yml` (`athena`) | `sase_apollo.yml` (`apollo`) | `sase_kellys_mbp.yml` (`kellys_mbp`) |
| **SASE install mode** | Editable dev installs | Editable dev installs (`0.19.0+955`) | Editable dev installs (`0.19.0+955`); `sase-core/target` = **9.2 GiB** |
| **Service host** | `sase.service` (systemd) | `sase.service` (systemd) | `sh.sase.service` (LaunchAgent, **running in Aqua GUI session**) |
| **`sase_gateway` proc** | Running (**21.1 MiB RSS**, 0.0% CPU) | Running (**29.5 MiB RSS**, 0.0% CPU) | **Disabled** (stopped), **Tailscale Serve already proxies `https://kellys-macbook-pro.tail297af1.ts.net -> 127.0.0.1:7629`** |
| **`sase scheduler` + routines** | Running (18 routines) | Running (13 routines, ~1.5 GiB total) | Running (**13 routines, ~507 MiB RSS idle**, spikes to **~580 MiB / 70.5% CPU** on `sidecar_auto_sync`) |
| **Enabled SASE projects** | 13 (`actstat`, `body`, `cash`, `dev`, `fleet`, `job`, `love`, `roost`, `snipstop`, `bob-cli`, `sase-bob`, `sase`, `sase-spotify`) | 10 (`body`, `cash`, `dev`, `fleet`, `job`, `love`, `nut`, `yogi-interview`, `bob-cli`, `sase`) | **Only 2 (`bob-cli`, `sase`)** |
| **Bob vault-sync & note queue** | `bob-vault-sync.service` (`inotifywait`), in `notes.servers` (queues writes) | `bob-vault-sync.service` (`inotifywait`), in `notes.servers` (queues writes) | `com.bbugyi.bob-vault-sync` (`StartInterval: 60`), **enrolled writer** (`enrollment: active`, writes directly) |
| **Agent CLIs installed** | All configured | Subset | `claude`, `codex`, `agy`, `grok` (no `qwen`, `opencode`, `gemini`) |
| **Telegram** | Active (`tg_outbound` + `telegram_receiver`) | Disabled (single-consumer rule) | Disabled |

### Governing Decisions Reviewed

- **`bob-cli` `decisions:machine-owns-agent-request`**: Each machine listed in `agents.machines` owns its own request reporting, intake, claim, launch, and harvest; unknown names fall back to `agents.writer` (`athena`); no other machine takes over when a machine is down.
- **`bob-cli` `decisions:task-owned-sase-blocks`**: Direct `sase @<machine>` fence sits in Zone 3; `bob-cli` keeps payload opaque UTF-8 and reports `machine` separately at `requests` schema v3.
- **`bob-cli` `decisions:servers-queue-note-writes`**: Hosts in `notes.servers` (`athena`, `apollo`) append dispatch note edits to `.bob/note-queue/<host>.jsonl`; the enrolled Mac applies them directly under its vault lock.
- **`bob-cli` `decisions:mac-bob-comes-from-ci-builds`**: The 8 GiB MacBook downloads prebuilt macOS CI binaries instead of compiling Rust locally.
- **`sase` `decisions:host-owned-completion`, `decisions:gates-never-block`, `decisions:single-turn-agents`, `decisions:handoffs-end-through-host-completion`, `decisions:live-bead-not-snapshot`**: Agents are single-turn; gates end a turn and continue mechanically via host completion; running agents follow live bead notes.
- **`sase` `decisions:global-install-is-human-only`**: Agents never run `just install-dev` unattended; `sase update` is the supported host update flow.
- **`sase` `decisions:rust-core-required`**: Shared backend behavior (including `axe_chop` config validation) belongs in `sase-core` with no Python fallback.

---

## 3. Architecture Comparison: Three Options

There are three realistic ways to support MacBook work from Obsidian tasks. Comparing them directly against `sase`, `bob-cli`, and `sase-bob` source code makes the winner unambiguous.

### Option A (Recommended): Native `agents.machines` Peer on `mac` + Resource Diet

`mac` joins `agents.machines` in `bob/config.yml` as a peer alongside `athena` and `apollo` (preserving `decisions:machine-owns-agent-request`), with four targeted improvements:
1. **`bob-cli` `hosts:` alias support** on `agents.machines[]` so `kellys-macbook-pro-local` (and `kellys-mbp`) resolves to logical machine `mac`, stamps `dispatch_host: mac`, and enables `agent-tasks-changed` for local Mac edits.
2. **`sase` scheduler diet** (skip routines with zero enabled jobs + routine-level `enabled: false`) so `mac` runs only the minimal routines needed for local `@mac` execution (~220–260 MiB instead of ~507 MiB), plus `max_running_agents: 1` and tight disk/scratch caps.
3. **`sase_gateway` enabled on `mac`** (~21 MiB RSS) behind the already-configured Tailscale Serve proxy, paired once in Obsidian so Agent Card inline gate answers work directly (`bob-plugins` requires zero code changes).
4. **Wake-safe, AC-gated, idle-aware `launchd` update job** that also restarts `gateway`, followed by prebuilt `sase-core-rs` macOS wheel consumption.

### Option B (Rejected): Controller-Proxied `%dispatch:mac` from `athena`

At first glance, having `athena` own `sase-bob` intake/beads/harvest for `@mac` tasks and forward execution via `%dispatch:mac` sounds lighter because `mac` wouldn't run `bob_dispatch`. **Source-code inspection shows this is a false economy that breaks most of `sase-bob`:**

- **Retired & incompatible with `sase-bob`**: `sase-bob/src/bob_sase/sase_block.py` explicitly refuses `%dispatch` (`dispatch_directive`) under `decisions:machine-owns-agent-request`.
- **`%dispatch` V1 hard-forbids core Obsidian recipe features**: `docs/reference/integrations/remote-dispatch.md` and `src/sase/dispatch/launch_preview.py` reject `%wait`, `%queue`, `%clan`, `%hold`, and local-only payloads (`launch_units`, `inputs`, `attachments`, `files`, `image_path`), and require a clean, upstream-pushed Git checkout. That disqualifies `#research_swarm`, `#plan` child epics, and bead-bound `sase bead work` launches (there is no `sase bead work --dispatch`).
- **Harvest, `gate_id`, `approved_launch`, and `live_updates` are host-local**: `sase-bob`'s harvest reads local `HostCompletion`, local `launch_proc_status`, local `approved_launch` reservations, and local agent note-read status. Proxying execution to `mac` would force building a parallel federated harvest, federated `gate_id`, and federated cancellation protocol across `sase-bob` and `sase`.
- **Terrible sleep/wake semantics**: If `mac` is asleep when Bryan tags `@mac` from his phone or Keep, `athena` submitting `%dispatch:mac` hits network failure / `acceptance_uncertain` / `launch unproven` holds. Under Option A, the task simply waits peacefully in Git until `mac` wakes and syncs.
- **Minimal actual resource savings**: Even as a `%dispatch` target, `mac` still needs `sase`, `sh.sase.service`, `sase_gateway`, enabled projects (`_mobile_agent_context.py`), and core `scheduler` routines (`waits`, `agent_waits`, `publication`, `housekeeping`) for any multi-turn or gated agent. The only saved process is `bob_dispatch` (~31.5 MiB).

### Option C (Complementary, Not a Replacement): `athena` + `ssh mac` (No `@mac` Target)

Bryan can already solve many MacBook tasks today by running an `@athena` agent that SSHes to `mac` (`tailnet.md`, `cronctl`, `roost status`, `macscrot`, `macrec`).
- **Where Option C beats Option A**: Diagnosing a broken SASE/Bob install on `mac`, heavy builds (`bob-cli`, `sase-core`) that would swap-thrash 8 GiB RAM, and maintenance when `mac` is on tight battery/disk.
- **Where Option C fails**: Anything requiring Bryan's logged-in macOS Aqua GUI session, interactive apps, Keychain items locked to the GUI session, local browser state, or future computer-use tooling.
- **Takeaway**: Build Option A for Aqua-session / Mac-local workflows, and keep recommending `@athena` + `ssh mac` for heavy or recovery troubleshooting!

### Decision Matrix

| Criterion | Option A: Native `@mac` Peer + Diet | Option B: `athena` `%dispatch:mac` Proxy | Option C: `@athena` + `ssh mac` only |
| --- | --- | --- | --- |
| **Mac idle RAM** | **~240–285 MiB** (down from ~507 MiB today!) | ~200–240 MiB (still needs service + gateway + core routines) | 0 MiB new |
| **Obsidian inline gate answers** | **Works out of the box** (`gateway_url` + `gate_id`) | Broken without federated `gate_id` & harvest rewrite | Works (runs on `athena`) |
| **Offline / sleeping Mac handling** | **Native** (waits until wake & sync) | Brittle (`acceptance_uncertain` / `launch unproven`) | Fails if Mac asleep (unless `roost` on) |
| **`#plan`, live updates, cancels, redos** | **Full parity** with `athena`/`apollo` | Broken / requires major cross-repo rewrite | Full parity (on `athena`) |
| **Logged-in Aqua GUI session** | **Yes** (`sh.sase.service` LaunchAgent) | Yes | **No** (SSH session only) |
| **Respects `decisions:machine-owns-agent-request`** | **Yes** (small `hosts:` refinement) | No (contradicts and supersedes it) | Yes |
| **Code changes required** | Small, surgical (`bob-cli`, `sase`/`sase-core`, `chezmoi`) | Large, invasive (`sase`, `sase-bob`, `bob-cli`) | None |

---

## 4. Critique of the Plan & Justified Requirement Adjustments

Below are **seven specific adjustments** to Bryan's original task notes, each backed by code or live host evidence:

| # | Original Note / Assumption | Critique & Evidence | Justified Adjustment |
| --- | --- | --- | --- |
| **1** | *"Needs to be as fast as possible since my MacBook has low resources... need the gateway running on my MacBook, right?"* | **Yes**, `sase_gateway` is required for Obsidian Agent Card gate answers (`bob-plugins` strictly routes to `machine.gateway_url`), **but `sase_gateway` is NOT the bottleneck** (~21 MiB RSS, 0% CPU). The real culprit is `sase scheduler` running **13 Python routine processes (~507 MiB RSS idle, 70% CPU `sidecar_auto_sync` spikes)** even when jobs are disabled. | **Enable `sase_gateway` AND add a `sase` scheduler diet**: skip spawning routines with zero enabled jobs, add routine-level `enabled: false`, disable `hooks`, `comments`, `external_mirror`, `usage`, and redundant `checks` jobs on `mac`, slow `sidecar_sync` to `300s`, and set `max_running_agents: 1` + `tick_launch_cap: 1`. |
| **2** | *"Set up a daily cronjob that runs in the middle of the night to update sase on my MacBook when it is awake and alive."* | Four defects: (a) `cron` skips missed runs during sleep and `cronrun` skips macOS dark wakes, so 3 AM cron almost never runs; (b) editable `sase update` triggers a **local Rust compile** (`sase-core/target` is already 9.2 GiB) that thrashes 8 GiB RAM and drains battery; (c) `sase update` **never restarts `gateway`** (`update_restart.py`), causing version skew; (d) dirty checkouts trigger failure emails. | **Replace raw 3 AM `cron` with a guarded `launchd` `StartCalendarInterval` job** (wake-catching, dark-wake skip, AC-power check, idle check for Rust builds) + **fix `sase update` to restart `gateway`**. As a Phase 4 follow-up, consume PyPI/CI `universal2` `sase-core-rs` wheels on `mac` (mirroring `decisions:mac-bob-comes-from-ci-builds`) so updates take ~2s with zero Rust compiles. |
| **3** | *"Target my MacBook using `@mac` in sase blocks."* | `bob-cli` currently equates `agents.machines[].name` with `hostname_slug()` (`kellys-macbook-pro-local` on `mac`). Renaming macOS `HostName` to `mac` would disrupt `cronctl`, `fleet`, and Bob's per-host journals (`.bob/themes`, `.bob/relations`, `.bob/gmail`, `.bob/conflicts`). | **Add optional `hosts:` list to `agents.machines[]` in `bob-cli`** (defaulting to `[name]`, mirroring `cron.machines`), resolve `current_host` and `dispatch_host` to the canonical machine name (`mac`), and keep `sase-bob` and `bob-plugins` compatible with zero schema bump. |
| **4** | *(Implicit)* Fast launch latency when tagging `@mac` on the MacBook itself. | `bob-cli` (`vault_sync/marker.rs`) only touches `agent-tasks-changed` for *remote-pulled* changes. Local edits typed in Obsidian on `mac` never wake `bob_dispatch_lane`, adding up to ~60–120s of avoidable delay. | **Update `bob-cli` `vault_sync/marker.rs`** so an enrolled local machine that is also in `agents.machines` touches `agent-tasks-changed` when local commits modify an agent-tagged task (ideally one owned by this machine). |
| **5** | *(Implicit)* Any Obsidian task can target `@mac`. | `mac` currently only has **2 enabled SASE projects** (`bob-cli`, `sase`). Tasks in `dev.md`, `fleet.md`, `sase_bob.md`, `roost.md`, `body.md`, `cash.md`, `job.md`, or `love.md` will **refuse** on `mac` (`no_project_route` / `sase_project_unknown`). Conversely, running `#research_swarm` on an 8 GiB laptop with `max_running_agents: 1` serializes 6–8 agents badly. | **Register a curated lightweight project set on `mac`** (`dev`, `fleet`, `roost`, `body`, `cash`, `job`, `love`, `sase-bob` alongside `bob-cli` and `sase`), set tight disk/mirror caps (`git_mirror_cache_max_bytes: 5 GiB`, `managed_tmp` max 4 GiB), and **consider `bob_sase.modes.research: false`** in `sase_kellys_mbp.yml` so heavy swarms stay on `athena`/`apollo`. |
| **6** | *(Implicit)* Mirror `apollo`'s config (`approved_launch` + enrolled in `athena`'s `dispatch.machines`). | Two laptop-specific traps: (a) `approved_launch` runs unattended inside Bryan's logged-in desktop session; (b) enrolling a sleeping laptop in `athena`'s `dispatch.machines` causes persistent `feed invalid` / stale-host banners in `athena`'s TUI whenever the lid is closed (`remote-dispatch.md`). Obsidian Agent Card talks directly to `mac`'s `gateway_url` and does **not** require `athena` federation enrollment. | **Start `mac` in `gate` authority** (`Launch <bead>?` confirmation, promoting to `approved` only after validation) and **keep `mac` out of `athena`'s `dispatch.machines` initially** (until SASE adds a sleep-tolerant / laptop-aware federation host mode). Note also that Telegram carries only `athena`'s gates, so `@mac` gates are answered via Obsidian Agent Card or local SASE TUI. |
| **7** | *"Useful for troubleshooting my MacBook or when agents need a computer with a logged-in human session (a step towards computer use?)."* | `sh.sase.service` runs as a `LaunchAgent` inside Bryan's Aqua GUI session (real win over SSH). **However**, macOS 26.5 TCC (Accessibility, Screen Recording, Full Disk Access, Automation) binds grants to the responsible executable (the `uv`-managed Python binary, which breaks across Python upgrades), screen-lock/lid-close halts GUI automation, and background cursor/focus stealing is hazardous while Bryan is typing. | **Treat `@mac` as Phase 0 of Mac-local agents, not instant computer use.** Keep heavy/broken-Mac troubleshooting on `@athena` + `ssh mac`; treat TCC-granted GUI automation and `roost`/`caffeinate` awake-guards as a dedicated follow-up design once `@mac` is stable. |

### Wake-Safe Update Decision Flow

**Reader question:** When should the MacBook run an unattended SASE update without thrashing an 8 GiB laptop or missing runs during sleep?

```mermaid
---
title: "When should the MacBook run an unattended SASE update?"
accTitle: "Wake-safe MacBook SASE update decision flow"
accDescr: "A launchd calendar job checks dark wake, AC power, user idle time, and changed code before running sase update and restarting scheduler and gateway."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 24
    wrappingWidth: 260
---
flowchart TD
  TRIG["`**launchd trigger (proposed)**<br/>03:30 daily; catches up on wake`"]
  Q1{{"`**Full wake?**`"}}
  Q2{{"`**AC power?**`"}}
  Q3{{"`**Idle or Python?**`"}}
  Q4{{"`**Code changed?**`"}}
  SKIP["`**Skip cleanly**<br/>Exit 0; no alert`"]
  UPD["`**Run sase update**<br/>Defers on active lock`"]
  DONE["`**Already current**<br/>No restart`"]
  RESTART["`**Restart procs (proposed)**<br/>Scheduler + gateway`"]
  TRIG ==> Q1
  Q1 -->|Dark wake| SKIP
  Q1 -->|Yes| Q2
  Q2 -->|Battery| SKIP
  Q2 -->|Yes| Q3
  Q3 -->|Busy| SKIP
  Q3 -->|Yes| UPD
  UPD --> Q4
  Q4 -->|No| DONE
  Q4 -->|Yes| RESTART
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class TRIG,UPD,RESTART outcome
  class TRIG proposed
  class RESTART proposed
  class Q1,Q2,Q3,Q4 decision
  class SKIP,DONE muted
```

*Caption: A wake-catching `launchd` calendar trigger guarded by full-wake, AC-power, and idle/pure-Python checks avoids both missed overnight `cron` windows and daytime Rust build thrashing, while restarting both `scheduler` and `gateway` whenever code changes. (Rendered and verified with `@mermaid-js/mermaid-cli@12.0.0`: 608×1178 px, 75.8% PDF fit.)*

---

## 5. Cross-Repo Technical Design

### 5.1 `bob-cli`

1. **Optional `hosts:` field on `agents.machines[]`** (`src/native/config/agents.rs`):
   - Add `pub(crate) hosts: Vec<String>` to `AgentMachine`.
   - Parse optional `hosts:` (sequence of non-empty host slugs, normalized via `writer_pin::host_slug`, or omitted -> defaults to `[name]`).
   - Validate uniqueness across *all* configured machines: no host slug may match two machines (`MachinesPin::Invalid`).
   - Add `MachinesPin::resolve_host(&self, raw_slug: &str) -> Option<&AgentMachine>`.
2. **Canonical machine resolution at all three host-matching sites**:
   - `src/native/agents/ownership.rs`: In `MachineRouting::from_config`, resolve `raw_host = hostname_slug()` through `config.machines.resolve_host(&raw_host)`. When matched, `MachinesRecord.current_host` becomes the logical machine `name` (e.g., `"mac"`); otherwise it keeps `raw_host`. Every ownership check (`owned`, `require_current_machine`, `require_owner`, `require_note_owner`) automatically uses `"mac"`.
   - `src/native/agents/bind.rs:439`: Replace `Some(crate::native::vault_sync::hostname_slug())` with the resolved canonical machine name (`Some(routing.current_machine_name())`, i.e., `"mac"`). This ensures Agent Note `dispatch_host: mac` matches `agents.machines[].name` everywhere.
   - `src/native/vault_sync/marker.rs:151`: Replace `machines.iter().any(|m| m.name == host)` with `machines.resolve_host(&host).is_some()`.
3. **Wake the short lane for locally authored agent tasks on the enrolled machine** (`src/native/vault_sync.rs` & `src/native/vault_sync/marker.rs`):
   - Capture an additional pre-local-commit `HEAD` (or inspect `commit_local_changes` diff) when `is_listed(&agents.machines)` is true and this machine is the enrolled non-server host, touching `agent-tasks-changed` if a locally committed note changed an agent-tagged task (ideally filtered to tasks whose `MachineOwnership.owned` is true so tagging `@athena` on the Mac doesn't unnecessarily wake `mac`'s short lane!).
4. **Update `decisions:machine-owns-agent-request`** (supersede-in-part / amend via a follow-up decision record per `bob-cli`'s immutability rule): record that machines may declare `hosts:` hostname aliases while `dispatch_host` and `current_host` report the canonical logical `name`.
5. **Compatibility check**: Zero `schema_version` bump needed (`requests` remains v3). `sase-bob`'s `health.py:301` (`machines.current_host not in machines.configured`) passes unchanged, and `bob-plugins`'s `taskSaseMachinesNormalize` already ignores unknown keys on machine entries and looks up `dispatch_host` by `machine.name`!

### 5.2 `sase` and `sase-core`

1. **Routine-level `enabled: false` + skip all-disabled routines in `Orchestrator`**:
   - Per `decisions:rust-core-required`, add optional `enabled: bool` (default `true`) to routine schema validation in `sase-core/crates/sase_core/src/axe_chop/` (wire + validation + `sase_core_py` bindings; ratchet `sase-core-revision.txt` in `sase`).
   - In `sase/src/sase/axe/_config_types.py` and `_config_targets.py`, parse `LumberjackConfig.enabled` (default `True`).
   - In `sase/src/sase/axe/orchestrator.py`, skip spawning any routine where `not cfg.enabled` **or** `not cfg.chop_names` (zero enabled jobs). Also ensure `sase scheduler status` / TUI Services tab clearly shows disabled routines as `disabled` instead of crash-looping or missing.
   - Immediate benefit across the entire fleet: stops wasting ~65 MiB on disabled `bob_dispatch`/`bob_dispatch_lane` processes everywhere, and lets `sase_kellys_mbp.yml` turn off `hooks`, `comments`, `external_mirror`, and `usage` cleanly.
2. **Restart `gateway` in `sase update`** (`src/sase/main/update_restart.py`, `src/sase/main/update_handler_live.py`, `src/sase/main/update_handler_mode_switch.py`):
   - When `changed` is true and core bindings verify, inspect `current_service_status()` and restart **every running SASE-code-dependent service proc** (`scheduler`, `gateway`, and `telegram_receiver` when running), reporting each proc's outcome cleanly in `RestartInfo` / JSON output.
   - Eliminates the documented manual trap (`remote-dispatch.md`) where supervised `sase_gateway` stays stuck on the pre-upgrade binary after `sase update` — benefiting `athena`, `apollo`, and `mac` alike.
3. **(Phase 4 Optimization) Prebuilt macOS `sase-core-rs` wheels for `sase update`**:
   - Extend `sase/dev_update` (or add a `prebuild` consumer / wheel fallback mode) so that on macOS, when `sase-core` `HEAD` matches a published PyPI `sase-core-rs` `universal2` wheel (or a CI-built `mac-builds` artifact, mirroring `decisions:mac-bob-comes-from-ci-builds`), `sase update` installs the wheel in seconds instead of running `just rust-dev-install-uv-tool` locally. That reclaims the **9.2 GiB** `sase-core/target` directory and makes Mac updates virtually instant.

### 5.3 `sase-bob`

- **No breaking changes required** if `bob-cli` emits canonical `current_host: "mac"` and `dispatch_host: "mac"`!
- **Optional small polish**:
  - Verify `sase-bob`'s `bob_dispatch_lane` (`lane.py`) and `intake.py` `settle_seconds` behavior on the enrolled local Mac: when a tag is authored locally on `mac` and `bob vault-sync` runs on `StartInterval: 60` (plus Obsidian's early sync), `obs.is_confirmed(settle=10, sync.began_at)` will wait for one vault sync cycle after `first_seen`. Keep that safety invariant intact — touching `agent-tasks-changed` on local commit already eliminates the up-to-60s tick wait, bringing typical local `@mac` start times down to ~15–25s (well inside the 90s median target).
  - Double-check `sase bob doctor` on `mac` once `bob_sase.dispatch.enabled: true` is turned on (verifying `dispatch.host`, `dispatch.writer`, `gateway.gate_id`, and `dispatch.routine`).

### 5.4 `bob-plugins`

- **Zero code changes required!** Verified in `plugins/bob-sase/src/069p-task-sase-machine-pill.js` and `plugins/bob-ledger-tools/src/142o-agent-gateway-model.js`:
  - `taskSaseMachinesNormalize` reads `name`, `label`, `color`, `key`, `gateway_url` and ignores extra keys like `hosts`.
  - Agent Card gate resolution looks up `dispatch_host` (`mac`) in `agents.machines`, resolves `gateway_url`, and lists `mac` in **Pair SASE gateway**.
  - Task Card, Capture `%sase:mac`, and Google Keep `#@mac` all automatically pick up `mac` from `bob/config.yml`.
- **Minor ergonomic check**: `athena` and `apollo` currently omit `key:`; adding `mac` with `color: green` (or `violet`) and optional `key: m` gives a clean, unambiguous visual pill and shortcut without colliding with `a`.

### 5.5 `chezmoi` Configuration Changes

1. **`home/dot_config/bob/config.yml`** (roll out to `athena` first, then `apollo` and `mac`, after the updated `bob` binary with `hosts:` support is deployed on all three hosts!):
   ```yaml
   agents:
     writer: athena
     machines:
       - name: athena
         label: home server
         color: blue
         gateway_url: https://athena.tail297af1.ts.net
       - name: apollo
         label: rendezvous server
         color: orange
         gateway_url: https://apollo.tail297af1.ts.net
       - name: mac
         hosts: [kellys-macbook-pro-local, kellys-mbp]
         label: MacBook Pro
         color: green
         key: m
         gateway_url: https://kellys-macbook-pro.tail297af1.ts.net
   ```
   *(Note: keep `notes.servers: [athena, apollo]` unchanged — `mac` must NOT be in `notes.servers` because it is the enrolled direct vault writer.)*

2. **`home/dot_config/sase/sase_kellys_mbp.yml`** (slimmed, laptop-safe overlay):
   ```yaml
   id:
     username: bbugyi200
     machine_name: kellys_mbp

   # Strict concurrency and disk guards for 8 GiB RAM / 94 GiB free SSD.
   max_running_agents: 1
   tool_runs:
     admission:
       max_concurrent: { check: 1 }
     max_test_workers: 4
   workspace:
     repo_clone_min_free_bytes: 21474836480      # 20 GiB floor
     git_mirror_cache_max_bytes: 5368709120      # 5 GiB cap
   managed_tmp:
     pressure:
       max_bytes: 4294967296                     # 4 GiB cap
       target_bytes: 2147483648                  # 2 GiB target
   commit:
     publication:
       mode: inline                              # saves the 39 MiB publication routine

   service:
     procs:
       gateway:
         enabled: true                           # ~21 MiB RSS; behind existing Tailscale Serve

   axe:
     routines:
       # Disable routines redundant with athena or Patch-only on a laptop.
       hooks: { enabled: false }
       comments: { enabled: false }
       external_mirror: { enabled: false }
       publication: { enabled: false }
       usage: { enabled: false }
       sidecar_sync:
         interval: 300                           # 5m instead of 30s (eliminates 70% CPU spikes)
       checks:
         jobs:
           agent_state_refresh: { enabled: false }
           bead_task_triage: { enabled: false }  # avoid duplicate triage gates with athena
           plugins_required: { enabled: false }
           pr_submitted_checks: { enabled: false }
           # Keep stale_running_cleanup enabled as the dead-claim backstop.
       bob_dispatch:
         jobs:
           dispatch_tick:
             enabled: true
       bob_dispatch_lane:
         jobs:
           dispatch_lane:
             enabled: true

   bob_sase:
     allow_public: true                          # or false initially during rollout
     dispatch:
       enabled: true
       tick_launch_cap: 1                        # never burst-launch on 8 GiB RAM
     live_updates:
       enabled: true
     modes:
       research: false                           # keep multi-agent research swarms on athena/apollo

   # Start in `gate` authority (Launch <bead>? confirmation) rather than
   # approved_launch, because @mac runs in Bryan's logged-in desktop session.
   feature_flags:
     approved_launch: false

   ace:
     notification_rules:
       - name: mbp-chime
         description:
           "kellys_mbp is the only machine running the TUI locally, so it is the only one
           where a sound file beats the terminal bell."
         sound: /System/Library/Sounds/Glass.aiff

   memory:
     h1_title: "kellys_mbp - Kelly's MacBook Pro"
   ```

3. **Wake-safe Mac update LaunchAgent** (`chezmoi` + `fleet/hosts/mac/`):
   - Add a `com.bbugyi.sase-update.plist` LaunchAgent modeled on `com.bbugyi.mac-disk-sweep.plist` (`StartCalendarInterval` at `03:30`, `ProcessType: Background`, `LowPriorityIO: true`, `Nice: 10`, `RunAtLoad: false`).
   - Back it with a small bash wrapper (`~/.local/libexec/mac-sase-update/mac-sase-update`) that:
     1. Checks full wake via `pmset -g systemstate` (`Graphics` present) — skips cleanly (exit 0) on dark wake.
     2. Checks AC power via `pmset -g batt` (`AC Power`) — skips cleanly on battery.
     3. Runs `sase update --dry-run --json` first: if nothing is actionable, exits 0 without touching locks.
     4. If a Rust rebuild is planned and user idle time (`ioreg -c IOHIDSystem HIDIdleTime`) is `< 300s`, defers cleanly so it never stalls active daytime work.
     5. Runs `sase update --quiet`; treats `code_swap_lock` deferral as exit 0 (not a cron alert), and logs/alerts only on genuine failures.
     6. Relies on the updated `sase update` (or runs `sase service proc restart gateway` as a fallback) to restart `gateway` on change.

---

## 6. Recommended Phased Solution

Implement in four crisp, independently verifiable phases:

### Phase 1: `bob-cli` Host-Alias & Local-Wake Support (Prerequisite)
- Implement optional `hosts:` on `agents.machines[]`, canonical machine resolution in `ownership.rs`, canonical `dispatch_host` stamping in `bind.rs`, and `marker.rs` host matching + local-commit marker signal for owned tasks.
- Add unit + CLI tests covering alias resolution, duplicate-host validation refusal, `dispatch_host` canonicalization, and local-edit marker signaling.
- Record the decision amendment referencing `decisions:machine-owns-agent-request`.
- Deploy the new `bob` build to `athena`, `apollo`, and `mac` **before** editing `bob/config.yml` (remember older `bob` ignores `hosts:` and will fail to match `mac`!).

### Phase 2: `sase` + `sase-core` Low-Resource Scheduler & Gateway Restart
- In `sase-core` (`axe_chop`) and `sase` (`axe` config + `orchestrator.py`), add routine-level `enabled: false` and skip spawning routines with zero enabled jobs; ratchet `sase-core-revision.txt`.
- In `sase` (`update_restart.py`), extend post-update restart to restart running `gateway` (and `telegram_receiver` when running) alongside `scheduler`.
- Update `sase` on `mac` (and `athena`/`apollo`).

### Phase 3: Activate `@mac` in `chezmoi` + Curate `mac` Projects + Pair Obsidian
1. Register the desired lightweight projects on `mac` (`dev`, `fleet`, `roost`, `body`, `cash`, `job`, `love`, `sase-bob`) via `sase project add`/`enable`.
2. Update `chezmoi` (`bob/config.yml` and `sase_kellys_mbp.yml`), commit/push, and run `chezmoi update -a --force` on `athena` first, then `apollo`, then `mac`.
3. Restart `sase service` on `mac` (`sase service restart` or enable `gateway` + restart `scheduler`) and verify:
   - `sase service status` shows `gateway` and `scheduler` running.
   - `ps` RSS of `sase` processes on `mac` drops from ~507 MiB to **~240–285 MiB**.
   - `curl -fsS https://kellys-macbook-pro.tail297af1.ts.net/api/v1/health` succeeds.
   - `sase bob doctor` on `mac` reports **0 errors, 0 warnings** (`dispatch.host` ok, `gateway.gate_id` ok).
   - `bob vault-sync status --json` on `mac` shows `agent_task_marker.enabled: true`.
4. Run `sase mobile gateway pair` on `mac` and complete **Pair SASE gateway** in Obsidian.
5. End-to-end smoke test: tag a test task in `dev.md` with `sase @mac`, confirm `Launch <bead>?` appears on its Agent Card (`Needs you`), click **Launch** inline in Obsidian, confirm the agent runs in `mac`'s Aqua session, and verify harvest updates the card to `Review`.
6. Once comfortable after a few days of real use, optionally promote `mac` from `gate` to `approved` authority (`sase flag enable approved_launch && sase bob dispatch handoff --apply`) if unattended `@mac` execution is desired.

### Phase 4: Wake-Safe Mac Update Job & Eliminate Local Rust Builds
1. Install `com.bbugyi.sase-update.plist` + `mac-sase-update` wrapper via `chezmoi` / `fleet` (following the `mac-disk-sweep` pattern), and add a read-only job-freshness check in `fleet/fleet.toml` if desired (with a generous `max_age`, e.g., `7d`, matching laptop sleep patterns).
2. Follow-up `sase` improvement: teach `sase update` on macOS to consume prebuilt `sase-core-rs` `universal2` wheels (PyPI when `sase-core` matches a released tag, or rolling CI `mac-builds` wheels) so `mac` stops compiling Rust locally and reclaims its **9.2 GiB** `sase-core/target` directory.
3. Follow-up computer-use design (separate bead, only when needed): evaluate TCC-stable signed helper binaries, screen-lock detection, and `caffeinate`/`roost` integration for GUI agents on `mac`.
