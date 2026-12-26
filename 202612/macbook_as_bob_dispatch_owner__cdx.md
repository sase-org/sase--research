# Making the MacBook a Bob dispatch owner

Independent research for sase-254 · cdx · 26 December 2026

**Build this for Mac-specific work.** Give Bob a stable local name for the MacBook, let the existing Mac scheduler claim its tasks, and enable the existing gateway for desktop Obsidian answers. Keep general work on Athena. The benefit is access to the right machine and user session. For a server-side investigation that needs one remote fact, a bounded SSH check is still cheaper than preparing a project and agent on an 8 GiB laptop.

The syntax already works. This is the entire request for an ordinary task whose parent already routes to an eligible project.

~~~~markdown
- [ ] #task Check why the menu bar helper quit #agent ^mac-diagnostic
	```sase @mac
	```
~~~~

Use the machine on the opening fence. In a real note use Bob's normal child indentation. A recipe may follow on subsequent lines, including a leading `+project` override. An empty named fence selects the machine for ordinary work. The fence alone is a draft until `#agent` is present. Capture already spells the selector `%sase:mac`. A body containing only `@mac` has **no routing effect** and could send a task to the default owner.

## What I checked

I read the source at `sase` `fe7f2fae5e`, `bob-cli` `d345828de`, `sase-bob` `392f904`, `sase-core` `5e4d03fb`, `bob-plugins` `532a4b7f` and `chezmoi` `338581b9`. Paths below are relative to the named repository. I also used read-only Mac inventory, process, service, scheduler, configuration, endpoint and cron checks. No live task was armed, no vault files were changed, no gateway was paired and no update was applied. End-to-end launch performance remains unmeasured.

| Observed on the Mac during research | Consequence |
| --- | --- |
| Apple silicon, 8 GiB RAM, about 94 GiB free on the data volume. `hostname` returned `Kellys-MacBook-Pro.local`. LocalHostName was `Kellys-MacBook-Pro`. SASE reported `kellys_mbp`. | The SSH alias `mac` is a fourth spelling. Changing a fleet alias or SASE's identity would leave Bob's comparison unresolved. |
| `sh.sase.service` and the Bob vault-sync LaunchAgent were registered. SASE reported the scheduler running. Both Bob routines were resident with their **jobs disabled**. The 13 scheduler child processes summed to about 474 MiB RSS in one sample. | Reuse this service. Summed RSS includes shared pages and varies by tick. Measure the incremental cost of enabled jobs separately. |
| Gateway disabled. Loopback `/api/v1/health` on 7629 refused the connection. Tailscale Serve already showed a tailnet-only HTTPS proxy for the Mac to `127.0.0.1:7629`. | A configured proxy does not prove a healthy backend. Check its current URL again at rollout. |
| Editable uv tool environment with SASE `0.19.0+955.g35f95fcaf`, core `0.47.2+1.g5e4d03fbe`, `sase-bob`, both dispatch scripts and `sase_gateway` present. Bob `0.10.0+286.g86137c0`. | No second install or scheduler is indicated. The probe shell could not find the tick script on PATH. SASE also searches its interpreter's bin directory (`sase/src/sase/axe/chop_script_runner.py`). Verify Bob, Git and provider credentials under the actual service. |
| Enabled projects were `sase` and `bob-cli`. Configured runner budget 10, dispatch and live task updates off, public output off, enforcement and gate IDs on, plan and research modes on, default model `@xlarge`. | A machine selector grants no project, write privilege, provider login or data-sharing permission. Verify the visibility of a diagnostic destination independently of the project name. |
| `cronctl status mac` reported `pending` because the chezmoi source was behind. It reported a successful `bob-tick`. | Reconcile the source before relying on scheduled changes. Bob's maintenance tick is separate from SASE's dispatch tick. |

### A reproducible ownership failure

I supplied an isolated, disposable Markdown fixture and config to `bob agents requests -t work:fixture -f json` on the research host (Bob `0.10.0+284.g405e773`). I varied the fixture process's `HOSTNAME` and roster. No recipe was executed. Schema 3 returned a present, empty payload for `sase @mac`.

| Roster | Simulated host | Known | Owner | Owned here |
| --- | --- | --- | --- | --- |
| Athena, Apollo | athena | no | athena | yes, for refusal |
| Add mac | athena or apollo | yes | mac | no |
| Add mac | Kellys-MacBook-Pro.local | yes | mac | **no** |
| Add mac | mac | yes | mac | yes |

The third row's `machines.current_host` was `kellys-macbook-pro-local`. I also checked that `@Mac` normalizes, a second selector makes the block invalid, and `@mac` inside a bare fence remains payload with owner `athena`. This distinguishes a missing entry, which can produce an actionable refusal, from an entry no machine recognizes as itself, which can wait silently forever.

## Ownership is the implementation work

Bob's `decisions:machine-owns-agent-request` gives one owner the whole request. Its `src/native/sase_opener.rs` and `note_tasks/sase_blocks.rs` already separate the opener from the recipe. `src/native/agents/ownership.rs` compares the configured name directly with `vault_sync::hostname_slug()` (`src/native/vault_sync.rs` near 3549). This reads `HOSTNAME` or `hostname`. It knows nothing of SSH or SASE names. The Mac's network-dependent hostname is the very problem documented in `src/native/note_queue/installation.rs`.

**Add one optional Bob setting, proposed here as `agents.local_machine`.** Have chezmoi render `mac` only on the intended Mac, using the same machine selection as `home/.chezmoiignore` uses for `sase_kellys_mbp.yml`. Leave the server path unchanged. Keep the three roster rows identical everywhere, `agents.writer: athena` and `notes.servers: [athena, apollo]`. For example, append this single row under `agents.machines` in `home/dot_config/bob/config.yml`, using the verified Serve origin.

~~~~yaml
- name: mac
  label: MacBook
  color: green
  key: m
  gateway_url: https://kellys-macbook-pro.tail297af1.ts.net
~~~~

If turning that file into a chezmoi template, escape the literal double braces in its comment near line 371. Compare rendered YAML for all three hosts. A separate machine-local selector file is reasonable if the config must stay byte-identical. Choose one source. Avoid a shared unconditional `local_machine: mac`, which would create competing owners.

1. In Bob's `src/native/config/agents.rs` and `agents/ownership.rs`, resolve one agent identity per operation. Omission preserves the current hostname and legacy writer rules. Require an explicit value to be a valid configured slug with a valid writer and roster. Malformed or unknown pins should refuse dispatch with a useful configuration error. Never take a pin from task text. Keep schema 3, with `machines.current_host` denoting this effective agent identity. Document the opt-in change to the hostname rule.
2. Reuse it across listing and targeted requests, anchor, refusal, guarded file export, claim and later update checks. **Pass the same identity into claim construction.** `agents/bind_cli.rs` currently plans before checking ownership and `agents/bind.rs` near 439 independently stamps the raw hostname as `dispatch_host`. Changing the comparison alone would create a note the Mac cannot update. `require_note_owner` currently falls back to the default for an unconfigured stamp, while Obsidian refuses a gateway for it. Keep the row through drain and test this split explicitly.
3. Update `vault_sync/marker.rs::is_listed` including its status path. Keep ordinary `host` as observation data. The bridge's `launch.py::host_slug` and `harvest.py` may correctly report where a run was seen. Audit manual refresh under host changes separately. Dispatch authority comes from Bob's `machine.owned` and the claim stamp.
4. Leave global hostname slugs, other writer pins, vault journals and queue installation IDs alone. Bob's `decisions:servers-queue-note-writes` and `decisions:queued-claims-land-on-edited-tasks` still apply. `note_queue/enqueue.rs::route` recognizes the enrolled applier by installation and can write locally. Server changes keep their queue and conflict rules. Recheck that the Mac remains enrolled and server claims still land, including when a task has since moved.

A narrower alternative is setting `HOSTNAME=mac` for a job. It reproduces the last fixture row but misses independent entry points such as vault-sync, desktop preview and gate commands. A global override leaks into unrelated writers. Mapping host suffixes or borrowing the current note-queue enrollment would tie dispatch to mutable network names or to who happens to apply note changes. The small explicit identity is worth the Bob change.

### Why the Mac should run the bridge

The normal path is Obsidian save → Bob requests → local `sase-bob` ledger → destination check and bead → guarded claim → launch decision → local agent → harvest → Bob Agent Card. `sase-bob/src/bob_sase/intake.py` filters foreign rows before baseline, `scan.py` refuses unknown names on the default, `launch_gate.py` rechecks ownership, and `harvest.py` reads local execution evidence. `docs/dispatch.md` covers movement before launch and the original owner's responsibility after launch.

Athena forwarding the prompt via `%dispatch` would need a second model for claims, evidence, stops, later edits and continuation. Bob explicitly refuses that directive (`sase_block.py::_dispatch_directive_refusal`). SASE's own remote launcher has separate enrollment, payload and directive limits (`sase/docs/reference/integrations/remote-dispatch.md`). No fleet launch enrollment is required to consume Bob tasks. Keep the existing live state on the owner, consistent with SASE `decisions:agents-sync-publish-only`. Bob routing belongs in Bob's Rust code. I see no shared SASE wire change. Any later shared admission rule belongs in `sase-core` with bindings and the host revision pin per `decisions:rust-core-required`.

## Gate answers and launch policy

**Yes for the desktop Obsidian Agent Card.** Local `sase gate` or the Mac's own SASE TUI can answer locally without HTTP. The desktop card needs the Mac gateway even when Obsidian is on that same laptop. `bob-plugins/plugins/bob-ledger-tools/src/142o-agent-gateway-model.js` selects the URL by `dispatch_host`, uses the default only for legacy/default cases, and never redirects a missing Mac URL to Athena. The Delegate preset writer preserves the opener (`bob-navigation-hotkeys/src/319a-task-card-delegate-recipes.js`). No Mac-specific UI branch is warranted.

- Use `service.procs.gateway.enabled: true` in the selected Mac overlay. Verify the service's effective state and any persistent overrides before starting it. Keep loopback binding, existing [tailnet-only Serve proxy and access rules](https://tailscale.com/docs/features/tailscale-serve), same user and SASE home. Check `/api/v1/health` both locally and through HTTPS. Avoid public exposure. Pair each intended desktop device with the Mac using `sase mobile gateway pair` and **Pair SASE gateway**. Keep codes and bearer tokens out of configs, notes and logs. Pairing gives access to a broader SASE API than gate answers alone. Review the devices authorized.
- Keep `agent_card.gateway_answers` on in Bob and `bob_sase.gateway.gate_id` on in SASE. The latter publishes one unambiguous pending notification ID on `needs_you` and clears stale values. It does not start a server. The card fetches the live decision, submits with expected ID, revision and idempotency key, then waits for harvest to update the note. The client action schema 6 matches `sase-core/crates/sase_core/src/notifications/mobile.rs`. See `crates/sase_gateway/src/routes/mobile_handlers.rs` near 994, `sase/docs/reference/integrations/mobile-gateway.md` and `sase-bob/docs/dispatch.md` near 1387.
- Desktop supports ordinary launch choices, supported approvals and simple questions. Test the actual desired gate types. Obsidian mobile deliberately takes a no-network fallback and terminal-dependent, structured or multi-question choices can require SASE. The current Telegram configuration targets Athena. Do not promise Mac Telegram delivery, duplicate its receiver, or queue an answer to an unavailable owner. See `bob-plugins/docs/agent-chips.md` lines 506–578 and `271m-plugin-agent-gateway.js`. A sleeping Mac must wake and revalidate the pending decision. A durable request can still expire.
- Separate **who may start work** from **who can answer a later gate**. A new local ledger starts in `gate` mode (`ledger/schema.py`). Use Launch/Drop for the pilot. A manual decision adds human latency. For automatic starts like the servers, deliberately switch after the pilot using `sase-bob/docs/dispatch.md` “Authority handoff”. Inspect `sase bob dispatch handoff --check`, drain pending gates and unsubmitted launches, enable `approved_launch`, check core is reachable and unpaused, apply the handoff and verify JSON `status` and `authority`, then admission dry-run/status. The flag alone cannot switch the ledger. Keep the fast `launch_admission` job for this mode. Automatic launch grants do not authorize later plan or question answers. Preserve `decisions:handoffs-end-through-host-completion`. Waiting on a normal processless gate leaves capacity available.

## Performance on this laptop

In chezmoi's `home/dot_config/sase/sase_kellys_mbp.yml`, reuse selected settings from `sase_apollo.yml`. For an initial private, direct-task pilot, the intended **merged** settings are below. Preserve the Mac's existing `id` and other overlay values. The identity option above is a proposed Bob addition. These SASE keys already exist.

~~~~yaml
max_running_agents: 1
service:
  procs:
    gateway:
      enabled: true
axe:
  routines:
    bob_dispatch:
      jobs:
        dispatch_tick:
          enabled: true
    bob_dispatch_lane:
      jobs:
        dispatch_lane:
          enabled: true
bob_sase:
  allow_public: false
  dispatch:
    enabled: true
    tick_launch_cap: 1
  live_updates:
    enabled: true
  modes:
    research: false
~~~~

Keep the shared enforcement, gate ID and private-source protections. Confirm the enabled project, store visibility, access to its sidecars, provider authentication and service PATH before enabling intake. A `+project` changes the destination, never ownership. Verify a private route for machine diagnostics, including any published output. If only public routes are available, this pilot needs a private project or a separate informed opt-in for suitable public tasks. Copying Apollo's `allow_public: true` would authorize eligible task text, recipes and attachments **before** the launch decision (`sase-bob/docs/dispatch.md`, “Routing and exposure”). Test `sase bob preview` on the owner. A foreign host can refuse a preview and a machine with a different project catalog can give different results.

The one-unit budget applies to all local SASE work. Check temporary overrides. `tick_launch_cap` paces a burst, and `bead.approved_launch.tick_cap` separately paces grants. Neither enforces memory isolation. Weighted `%queue`, explicit capacity overrides, parallel workflows and child processes can exceed the intuitive “one process” limit (`sase/docs/reference/macros/directive-launch.md` lines 312–366). Keep research swarms off in the pilot, use ordinary single-worker recipes and avoid heavy builds. Pilot direct tasks before planning or epic execution. Retain model choice unless measured latency or provider availability warrants a change.

### Optimize the right delay

- The minute tick owns harvest, reactions, recovery and ordinary intake. The optional short lane watches a marker every two seconds, follows pending work for up to 45 seconds and never harvests. It shares the ledger lock. Keep the tick. Enabling the lane adds work on incoming changes, including potentially foreign tasks, and does not require a new daemon here.
- **A locally saved tag never wakes today's lane.** Bob snapshots the arrival comparison after committing local changes (`src/native/vault_sync.rs` near 925, `vault_sync/marker.rs`, `tests/cli/agent_task_marker.rs`). Even incoming tags require two matching observations, normally ≥10 seconds apart with a completed sync begun after the first observation. Unknown sync timing falls back to ≥60 seconds. A known stale sync can delay work longer (`sase-bob/src/bob_sase/ledger/rows.py::is_confirmed`). The existing Mac vault-sync LaunchAgent uses a 60-second interval. A 45-second follow window can miss the next sync.
- With two ideal 60-second ticks, one qualifying sync between them and uniform local save times, the wait to confirmation is roughly 60–120 seconds, median 90, **before** drafting and launch. Real sync timing can add another interval or more. Merely reducing `settle_seconds` cannot remove this bottleneck. Check start after sleep with a successful sync, including a tag removed elsewhere while asleep.
- Compare a baseline with gateway only, then full tick, then tick plus lane. Measure idle CPU, memory pressure, swap growth, job time, wakeups and responsiveness during one run. For at least ten local and ten incoming examples, record save → first seen → confirmed → gate visible → answer or grant → admitted → first useful response. Separate sleep and human delay. The existing seven-day `sase bob dispatch status` metric targets median 90 s and p90 120 s from estimated arrival to admission. It omits manual approvals, redos and provider startup, and can date local arrival at first observation (`start_times.py`, `intake.py`). Use that target provisionally for **save to launch decision** on an awake idle laptop and report the actual distribution separately.
- If local pickup dominates, have a saved, relevant local edit signal a coalesced hint to the existing lane. Start with Bob's own writers and Obsidian save events for manually typed tasks. Let Bob reread the task and confirm it across sync. Wake pending observations on successful sync if the 45-second window misses them. Keep the minute fallback and test duplicate/lost hints and edits mid-sync. Avoid waking a full scan on every keystroke or every unrelated file. If inbound acceleration is negligible, disable the lane job first.

## Maintenance is a separate rollout

Honor “when awake” with a Mac-only job at, for example, **03:17 local** (`17 3 * * *`) in chezmoi `home/.chezmoidata.yaml`. Use the existing `cronctl` and `cronrun` flow for validation, dry-run, deployment, overlap protection, dark-wake skips, logs and failure notifications. Do not wake the machine. Apple documents that [cron skips sleeping intervals while a calendar LaunchAgent can catch up at wake](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html). Track last verified update/check and surface prolonged staleness. If nightly misses are common, consider an explicitly agreed, AC-powered idle catch-up. Avoid surprise builds on opening the lid.

**Do not schedule a blind install.** The Mac uses editable components, including Rust. In `sase/src/sase/dev_update/_plan_reconcile.py` a Python change with editable core can also require Rust reinstallation. A local prebuild miss falls through to compilation (`reconcile.py`). `ace.updates.prebuild_rust` is enabled and can itself arrange background builds. Disabling it does not make updates binary-only. Bob's CI-built Mac distribution (`bob-cli` `decisions:mac-bob-comes-from-ci-builds`) does not upgrade SASE. `sase-bob/pyproject.toml` marks that plugin private. A wholesale switch to PyPI could lose required components or put core out of step.

1. Prove a supervised update on the actual installation before unattended use. Keep the existing channel. Use `sase update -n -j` to inspect the plan, then the supported `sase update -j` path for a reviewed, eligible run. Skip for battery, active work, pending decisions, unhealthy network or low disk. Preserve the code-swap lock. A launch or upstream change can race the preflight. A single [Cargo build job](https://doc.rust-lang.org/cargo/reference/config.html#buildjobs) can limit parallel compilers but cannot bound peak memory. If even one rebuild strains the Mac, defer build-requiring updates until a tested compatible binary path exists. No install bypass or source-reset script (`decisions:global-install-is-human-only`).
2. Parse exit status and JSON for deferred, skipped, failed and changed components. Check the scheduler restart result. CLI restart code targets the scheduler (`src/sase/main/update_restart.py`), so refresh a running gateway after relevant code changes with `sase service proc restart gateway` and verify health, version, pairing and a subsequent dispatch tick. Do nothing on a healthy no-op. On partial failure, keep intake paused, retain prior revisions and logs, and surface a repair instead of assuming editable changes rolled back. See `docs/reference/integrations/plugins-update.md` and `remote-dispatch.md` near 331.
3. Track Bob and the Obsidian plugins separately. Avoid silently upgrading providers, the vault or all dotfiles as part of the nightly task. Validate with `cronctl check`, `diff`, a Mac-side wrapper dry-run and post-deploy `status`. A pending Mac still needs convergence.

## Requirement changes and acceptance

I would narrow the first release to awake, logged-in, user-scoped diagnostics and ordinary project tasks, with desktop Agent Card answers and local SASE recovery. No automatic fallback to another host, forced wake, background GUI operation, offline approvals or implicit public publishing. Apple's [per-user agent lifecycle](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/CreatingLaunchdJobs.html) gives a user context. [Accessibility](https://support.apple.com/en-ie/guide/mac-help/mh43185/27/mac/27) and [screen recording](https://support.apple.com/en-euro/guide/mac-help/mchld6aa7d23/27/mac/27) are separate grants. Treat computer use as a future supervised capability with explicit consent and locked-session checks. For resource control, the proposed one-unit host budget and temporarily disabling research are policy choices. For maintenance, prefer a skipped night over a forced or disruptive rebuild.

| Rollout check | Evidence to require |
| --- | --- |
| Deploy Bob support, then the roster to Athena first, Apollo and Mac. Keep intake off until preflight. | Three-host fixtures cover implicit default, Apollo, Mac, unknown and invalid names, bad pins, changing hostname, guarded exports, claim stamp, later update, queue replay and marker status. Server behavior stays unchanged. |
| Validate the selected overlay, service environment, enrollment and routes. Restart scheduler after config changes. | `sase service init --check`, `sase service proc list`, `bob vault-sync status --json`, `sase bob doctor`, `sase bob scan --dry-run` and a private preview agree. The effective agent identity is `mac`. Verify an authenticated gateway separately. |
| Enable dispatch before advertising it. | First intake baselines existing owned tags and launches none. Use a fresh authorized test task after baseline. A baselined one needs to disappear for a tick and be rearmed. Test one local and one synced tag. Only the Mac creates a bead and claim, and the note shows `dispatch_host: mac`. |
| Test failures and continuation. | Launch/Drop, a subsequent question, stale and double answers, sleep/wake, restart, moved target before and after launch, cancellation and a terminal return all preserve one owner and at most one launch per generation. Confirm no Athena fallback and no credential in a note. Keep cancellation consistent with `decisions:canceled-bead-stops-agents`. |
| Back out in order. | Pause Mac intake first. Pause leaves gates, existing grants and harvest to reconcile. Drain or explicitly resolve them, retain identity, gateway and tick until settled, then disable jobs and gateway as appropriate. Removing `mac` first risks misrouting updates and new refusals. Roll back the independent cron job separately. |

## Recommended solution

Ship the Bob identity fix and shared `mac` row first, then activate the Mac's existing scheduler and paired gateway for a private, single-worker pilot. Verify the first claim through a real gate and terminal return before switching to automatic launch authority. Measure local saves separately, invest in a local wake-up hint only where the measurements justify it, and roll out awake-only maintenance after proving the editable build fits. This gets Bryan a useful troubleshooting target without creating another dispatch system or granting control of the desktop.
