# One Telegram bot for Athena, Apollo and Mac

Independent design review · sase-25a · cdx · 27 December 2026

**Build it in the existing conversation.** A message like `@mac +sase explain the slow startup` should run on Mac. A plan arriving from Apollo should be reviewable and answerable in place, even after a dozen messages about other machines. Bryan should never have to remember which machine the bot is currently controlling.

The most important change to the brief is to separate *where Telegram runs* from *where work runs*. Keep the bot token, long poll, message history mappings and sending budget on Athena. Let SASE on each machine own launches, reviewed bytes, output and decisions. Athena already has an authenticated way to talk to other SASE installations. Extend that path where it falls short.

| Machine | Telegram role | SASE role |
|---|---|---|
| Athena | One receiver service proc, the existing outbound job and a small scheduled fleet reader | Default for unaddressed work, controller for explicitly enabled peers, owner of its own work |
| Apollo | No bot polling, sending or Telegram secrets | Enrolled gateway and local execution |
| Mac | Same as Apollo | Enrolled gateway and local execution while awake |

The cost is a single point of failure on Athena and some shared backend work. Two adapter checks below reproduced a wrong-host read failure and a premature success message. Fix those before enabling actions. The largest missing capability is an owner-verified, full-plan review over the fleet connection.

## What the chat should feel like

A single calm header does three jobs. It shows the owner, tells Bryan what changed and identifies the work. Put the alias first, rendered as code so it doesn't look like a Telegram username. Put text before decoration. Use the same header for Athena as for the other two.

~~~text
You     @mac +sase explain the slow startup

mac · Starting · sase
Explain the slow startup
[ Check status ]

mac · Running · sase                         ← edit the receipt
startup · 8s
[ Show output ]  [ Refresh ]

apollo · Plan ready · sase
Cache the project index
Epic · 3 phases · 1 choice to review
[ Review plan ]  [ Send feedback ]

mac · Complete · sase
startup · 2m 14s
Most time went to scanning inactive projects.
[ Read answer ]  [ View diff ]

apollo · Approved · sase                     ← edit the review
Cache the project index · revision 3
Epic accepted on apollo
[ Show agent ]
~~~

These are examples, including agent names and elapsed times. Use real owner data. Omit unavailable fields and buttons. Keep a compact list of pending work reachable through **/machines** even when an earlier card has scrolled away.

~~~text
Machines                              Updated just now
athena    Default     2 running
apollo    1 review    3 running
mac       Last seen 18m ago

[ athena ]  [ apollo ]  [ mac ]
[ Pending reviews ]     [ Refresh ]
~~~

Tapping a machine opens its list with **New agent** and **Pending reviews**. New agent prompts for a single bound reply. A stale count is labeled “last seen” instead of falling to zero. A live status check concerns only the chosen host. Avoid sending a separate “Mac went offline” message every time the lid closes.

**Review in place.** Open the verified plan, including its existing Properties and Decisions presentation. For long plans, send the complete, revision-labeled document and keep a compact review message underneath it. Enable submission only after all required review material has been delivered. The last button names the actual effect, such as **Launch coder + commit plan** or **Approve epic on apollo**. Show the selected choices and owner together. Keep Reject away from the primary button. Use the existing decision controls for defaults and multi-option branches. A changed plan invalidates the old controls and drafts. Say “Plan changed on apollo. Review revision 4.” Offer **Review latest**. A completed review becomes a receipt with no live approval keyboard.

Use short native inline buttons, a single optional primary style, and explicit verbs that still work in monochrome. Reserve space for the header **before** splitting or escaping Markdown. Repeat the alias on each chunk, caption, document, edit, error, command response, feedback request and quiet receipt. For mixed lists, label every row. An attachment that cannot carry a caption needs a tagged filename or an unambiguous tagged parent. Escape untrusted fields, including alias punctuation. Telegram supports [inline button styles and callbacks](https://core.telegram.org/bots/api#inlinekeyboardbutton), [editing messages](https://core.telegram.org/bots/api#editmessagetext) and [messages up to 4,096 characters after parsing](https://core.telegram.org/bots/api#sendmessage). Use plain buttons on older library versions.

### A small routing grammar

| Input | Result |
|---|---|
| `+sase check CI` | Current Athena behavior. No sticky destination. |
| `@athena …`, `@apollo …`, `@mac …` | One new launch on that machine. Strip only the initial selector and separator. |
| `@mac` | Show Mac and offer a one-reply composer. Never launch an empty prompt. |
| `@apollo /list`, `@mac /show startup` | Scope that read to one owner. Keep unqualified commands working as today. |
| `/show @ops`, `/show@BotName …` | Preserve the tribe and bot-address syntaxes. Keep the machine selector **before** a slash command. |
| `@plan:…`, `#gh@project`, `%m:@large`, email, inline code, fenced sample | Ordinary SASE input. No machine inference from the body. |
| `@apolo …`, duplicate selectors, conflicting active dispatch | Show “Nothing launched” and the available machines. Allow an explicit choice for this draft. No autocorrection or fallback. |
| Reply to a feedback prompt or tap a review button | Use the saved owner and revision. A selector inside the reply is literal text. |

Parse after authorization and reconstruction of Telegram code entities. Recognize an exact, standalone, unquoted leading alias using the dispatch alias grammar. Reserve unknown bare alias-shaped first tokens in fleet mode to catch typos. Provide `@@word` to pass a literal leading `@word`. Preserve typed references containing a colon and file references recognized by the SASE parser. Recognize an existing active `%dispatch` with SASE's scanner. Normalize a lone directive to the same route with the same allowlist. Refuse a directive plus a selector, even when they agree. Recheck the final launch units so macros cannot introduce a second destination. Unsupported targeted commands such as `@mac /update` fail explicitly before any local command handler. A forwarded, edited or unsupported update never becomes an implicit launch.

A reply to an active input prompt is data, including text that looks like a command. Offer Cancel as a separate control on the parent card. Use [ForceReply](https://core.telegram.org/bots/api#forcereply) and bind the new prompt's message ID. For an expired or unrecognized bot reply, show a recovery hint and take no action. For ordinary replies to a completion card, offer **New agent on mac** with the proposed text, never silently run on Athena. Unthreaded text with pending inputs needs disambiguation. A separately addressed, fresh launch is still available. Scope remembered projects and generated copy-text prompts to the owner. Preserve legacy single-machine behavior outside fleet mode.

## What the current code and configuration establish

I inspected source and checked-in configuration, without probing live machines, reading vault files, sending Telegram traffic or changing deployments. Paths below are relative to the named checkouts. The SASE revision is `6e73fa58e3f7`, sase-telegram `8e6b3ae92a76`, sase-bob `5a97f654915d`, sase-core `4f919d855647` and chezmoi `021a9b086659`. SASE's CI pin is `5e4d03fbe0e1`. The examined fleet attention, gateway routes, worker, fleet reads and launch store showed no changes in a scoped diff from that pin to the opened core checkout.

| Evidence | Design consequence |
|---|---|
| chezmoi `home/dot_config/sase/sase_athena.yml` around lines 198–268 enables `telegram_receiver`, a 5 s Telegram routine with a `tg_outbound` job watching the local notification file with a 60 s backstop, and a Beads suppression rule. Its dispatch machines section lists Apollo. `sase_apollo.yml` and `sase_kellys_mbp.yml` explicitly leave Telegram to Athena. All three enable `gateway`. | Athena-only delivery is deliberate. Verify Athena → Apollo enrollment and enroll Mac as `mac` if missing. A gateway setting alone proves neither live reachability nor trust. The laptop can sleep. |
| sase-telegram `src/sase_telegram/scripts/__init__.py`, `enabled.py`, `default_config.yml`, `scripts/sase_tg_inbound.py` and `receiver.py` | The local `~/.sase/telegram_is_enabled` flag gates both entry points. The service proc long-polls and performs housekeeping. The legacy inbound job can re-arm a receiver. The service proc needs its own environment separate from the scheduler. |
| `outbound.py`, `scripts/sase_tg_outbound.py` around lines 502–641, `pending_actions.py`, `gate_flow.py` | Local lock, activity cursor, partial chunks, shared host pending-action store and bundle-local drafts. A send can be marked delivered before its pending action is written. Existing gate callbacks use eight-character prefixes. Enabling more machines cannot join these stores. |
| `inbound_handlers/dispatch.py`, `text_messages.py`, `agent_launch.py`, `project_context.py`, `agent_show.py` | Updates are handled synchronously and the offset advances even after a caught handler failure. Launch calls `launch_agents_from_cwd(origin="typed")` and sends its own receipts. Project context is chat-scoped. `/show` already uses opaque lookup keys and `@tribe`. |
| SASE `src/sase/dispatch/attention_inbox.py`, `_attention_inbox_reconcile.py`, `ace/tui/actions/agents/_remote_attention_inventory.py` | The TUI drives global pending request discovery independent of followed agents. It maintains a stable row per installation and request, with local browsing state and freshness checks. A bot cannot depend on an open TUI. |
| sase-bob `docs/dispatch.md` around lines 284–305 and 695–795, `src/bob_sase/gateway.py`, `lane.py` | Bob names a default writer, checks ownership before effects, journals work and withholds an ambiguous gate ID. Its independent ticks see replicated requests. Telegram gives the bot a shared consumption cursor. Borrow Bob's explicit ownership and replay checks, leave vault replication out. |

Telegram confirms an update when the bot requests a higher offset. Webhooks and polling are mutually exclusive, and undelivered updates expire within 24 hours. Independent pollers can conflict or acknowledge each other's work. A local file lock cannot coordinate them. See [Telegram update delivery](https://core.telegram.org/bots/api#getting-updates), [getUpdates](https://core.telegram.org/bots/api#getupdates) and [python-telegram-bot Conflict](https://docs.python-telegram-bot.org/en/stable/telegram.error.html#telegram.error.Conflict). Giving every host the token would also give every host [control of the bot](https://core.telegram.org/bots/features#botfather).

## Four findings that change the implementation

I ran small in-memory checks with the current SASE Python adapters, replacing network and identity lookups with fixtures. These exercise concrete failure paths. They do not establish which versions are live on the three machines.

| Probe | Observed result | Required change |
|---|---|---|
| Ask the registry for the inbox action `RemoteAttention` | No gate adapter and absent from `PRIVILEGED_GATE_ACTIONS` | A mirrored notification can become a generic message via `formatting.py:format_notification`. Give remote reviews their own typed path. |
| Call `RemoteContentClient.open_handle(origin_alias="mac")` with an Apollo error first and a valid Mac payload second. Reverse the array and repeat with a fresh client. | First order raised `RemoteContentError('unknown handle')`. Second returned the expected bytes. | Target one pinned installation in the worker and verify the returned identity, handle, revision, range and digest. |
| Pass `state=accepted, outcome=None` to `attention._result_from_receipt` | It returned `applied`. | Render success only for a matching, settled receipt with an explicit outcome. An accepted cache entry needs a way to refresh. |
| Compute `launch_preview._operation_key` for two identical intents, then with request IDs `tg-123`, `tg-124`, `tg-123` | The first pair collided by design. The latter keys followed the supplied IDs exactly. | Give each deliberate launch its own stable request ID. Redelivery reuses it. Two independently typed identical prompts stay distinct. |

The first-host problem is architectural. In sase-core, `crates/sase_gateway/src/federation_worker/imp/framing.rs` routes content through `read_all`. Its sibling `state.rs` sorts results by installation ID. SASE's `src/sase/dispatch/content.py` then takes `hosts[0]`. Passing a display alias only annotates the result. Model a targeted read on the existing per-installation `catalog_hosts` path. Include the owner in range cache keys and require the returned range checksum. Sending a handle to every host and filtering afterward still spreads metadata unnecessarily.

The approval issue can survive retries. `src/sase/dispatch/attention.py:submit_remote_attention_answer` reuses both accepted and settled records. The gateway can reserve a receipt before execution, and a replay can return that record. Check the scoped key, owner, request, observed revision, payload fingerprint, decision and receipt state before reuse. Treat unknown or absent outcome as pending or uncertain. Supply a read-only outcome check or reconcile against durable owner evidence. A vanished inbox row alone cannot establish approval.

## Recommended architecture

~~~text
                     One private Telegram chat
                         ↕ Bot API
Athena       telegram_receiver       tg_outbound
             poll · bind · ack       format · send · edit
                     ↘              ↙
              durable Telegram delivery state
                       ↑          ↕
             periodic fleet read  action workers
                       ↕          ↕
             SASE dispatch and federation client
               │               │             │
             local          enrolled       enrolled
             athena         apollo         mac
          Each owner runs its own gates and agents
~~~

**No new public endpoint, machine-to-machine shell, shared directory or bot token on the targets.** Use existing gateway supervision, private HTTPS and explicit SASE enrollment as described in SASE `docs/reference/integrations/remote-dispatch.md`. On Athena, opt in a small subset of enrolled installations for this chat. Pin the local installation too. Resolve friendly aliases through SASE. Refuse duplicate or ambiguous aliases, quarantined targets and replaced installations until explicitly re-authorized. A rename can relabel a saved card for the same pin. Reusing its name for a different pin must never redirect that card.

Keep shared contracts, capability checks, replay decisions and projections in `sase_core`. Wire the gateway, federation worker, versioned contracts and `sase_core_rs` tests before moving `sase-core-revision.txt`. Expose thin SASE adapters to the plugin. Keep chat parsing, card state, formatting and delivery retries in sase-telegram. This follows `decisions:rust-core-required`, `decisions:agents-sync-publish-only`, `decisions:project-labels-never-keys`, `decisions:gates-never-block` and `decisions:handoffs-end-through-host-completion`. The controller never imports remote agent directories or runs another machine's gate commands.

### 1. Read and notify without an open TUI

Run **one additional periodic read job on Athena**, with no Telegram token required. Start with a 10 s cadence, one in-flight read per owner, bounded parallelism, jittered backoff for sleeping hosts and a manual refresh. A slow Mac must not block Athena sends or Apollo actions. Feed a local durable queue and touch a wake file *after* committing new work. Add that file to Athena's existing outbound trigger and keep the backstop. The current local notification watch cannot see a remote-only change. Keep gateway discovery and long remote calls out of both the poll loop and the outbound lock. Let a bounded worker in the receiver handle queued chat actions, serializing updates for the same card. Use a separate routine for the scheduled read job so it does not inherit bot credentials.

- **Pending work.** Reuse `fetch_remote_attention_inventory`, the existing inbox policy and `reconcile_remote_attention_inbox` through a shared headless adapter. Preserve raw request keys, revisions, local read/dismiss state, semantic-digest quiet updates and covered-bead suppression. Use the same durable row whether the TUI or job observes it first. Collect pages per installation before inferring absence. Never reconcile a last page alone as a complete inventory. The owner uses offset cursors and caps pages at 100. Add targeted continuation reads so each owner's cursor stays with that owner. Revalidate apparent removals on shifting pages. Cached, partial or failed reads cannot retire controls. Read the owner for a definitive outcome.
- **No duplicate path.** In fleet mode claim the configured owners' `RemoteAttention` rows before generic Telegram formatting. Reconcile by full owner/request identity independently of the local outbound high-water mark. Block generic forwarding of unapproved owners' mirrored rows too. Offer pending items on first enable, including via the picker for previously read work. Announce only eligible unread items. Edits to a plan can be invisible to the lightweight summary, so refresh the owner version of outstanding reviews on reconciliation and on tap. Changed reviewed bytes require a new review. Label a superseded card and replace its keyboard.
- **Completion notices.** The fleet attention inventory excludes ordinary completions. An agent catalog is a bounded view that can miss an entire run and does not encode notification policy. Add a narrow, authenticated, per-owner **notification activity read** for eligible agent and workflow results, with stable owner notification ID, activity cursor, machine-independent display fields, status, and exact agent/turn locator when known. Reuse the existing notification snapshot and delivery rules. Return only locally produced rows. Exclude projected attention, controller diagnostics and already relayed copies. Never infer identity from prose. Grant this new read explicitly to Athena. Keep the existing fleet attention, content and launch scope checks on their own operations. Keep the catalog for exploration. For owner rows without an exact correlation, show a plain notice without misdirected controls.
- **Delivery policy.** Apply owner-side read, mute, silent, snooze and Telegram suppression rules before automatic export, including an eligibility check for remote review announcements. Then apply controller policy such as Athena's quiet Beads rule. Preserve existing silent decision receipts. Policy errors defer delivery. An explicit read can still show permitted work. Use an independent ascending activity cursor for each owner's completions, advanced atomically with durable enqueue. Keep an overlap window and report gaps on compaction. Pending requests always come from a current inventory. Seed completions at current owner high water on first activation. Deduplicate overlapping reads by origin, full notification ID and activity version. If a cursor ages out, report the gap once, resync pending work and offer recent results. Do not claim lossless history beyond the source's retention.
- **Read output.** Use targeted catalog, detail and content reads with the exact locator, then the owner-issued handle and row revision. The gateway's `fleet_reads/content.rs` maps a finished response to `Transcript`, output to `Output` and the diff to `Diff` when available and confined to the artifact root. Prefer the final response, then offer output and diff separately. Fetch bounded UTF-8-safe pages on demand. Keep new text separate from live tail data and label truncation, unavailable handles and stale snapshots. Do not auto-upload entire transcripts, hidden files or raw tool logs. When a normal final answer lies outside the served root, add a safe owner-side response projection with a dedicated handle. Never relax the path check.

For evidence, see SASE `src/sase/notifications/{senders,delivery}.py`, `src/sase/dispatch/_attention_inbox_{inventory,project,reconcile}.py`, and sase-core `crates/sase_core/src/{fleet_attention,remote_attention_activity}.rs` plus `crates/sase_gateway/src/routes/{router,fleet_attention_handlers}.rs`. Existing attention is a good discovery mechanism. A durable transport record is still needed to know what Telegram actually received.

### 2. Bind each plan decision to the bytes shown

The existing fleet summary is insufficient for approval. In `crates/sase_core/src/fleet_attention.rs` the entry builder sets `preview: None`, limits the summary to 2,048 bytes and flattens branch options. The revision fingerprints the displayed summary, options and form fields. A body-only change need not alter that fingerprint. The gateway passes `None` for expected gate ID, version and option inputs in `routes/fleet_attention_handlers.rs:execute_fleet_attention`. It does check pending state, revision, capability and terminal-only options. Keep those checks.

Add a capability-negotiated **review detail** read and **version-bound resolve** on the same fleet connection. Follow the separately fetched attention-context precedent for strict old readers. The following are proposed contracts.

1. Look up the exact owner notification using the full fleet request key. The inventory's `request_id` is the notification ID. The verified gate envelope has its **own** request ID. Preserve both. Return the verified gate ID, version derived from the request hash, review revision, kind, allowed branch structure, defaults, per-option feedback and inputs, frozen decisions, and a bounded handle to the reviewed `plan.md` plus its digest. Return only safe presentation fields. Strip commands, host paths and undeclared resources. Verify the resource again when serving bytes.
2. Reuse `notification_gates/summary.py`, `hashing.py`, `plan_gate.py`, and mobile bridge version/option-input handling on the owner. Reuse the plugin's decision sheet and keyboard through a view independent of local bundle paths. Keep Telegram drafts on Athena under the full review identity. Tale gates allow a subset of the launch-coder and commit-plan group. Epic and legend gates use different choices and can take capacity, launch mode and wait inputs. Preserve declared semantics and show the actual defaults. Unsupported forms and TTY-only actions remain read-only with a clear owner-side route.
3. Submit the exact reviewed identity, raw fleet revision, selected IDs, typed inputs and feedback through the journaled attention operation. Include all preconditions in the fingerprint. Recheck the expected version at durable acceptance and under execution synchronization before a side effect. A preflight comparison alone leaves an edit race. Coordinate with `notification_gates/{decision,executor,edits}.py` and retain the short acceptance lock. Distinguish **Sending**, **Decision received**, **Approved**, **Already handled**, **Changed**, **Expired** and **Outcome unknown**. Never say a coder started until there is launch evidence.
4. Use the existing verified executor, transport restrictions and gate-turn settlement on the owner. Leave sudo and terminal requirements intact. If another surface wins, render its actual outcome when available, otherwise “Handled on apollo.” No fallback to a local pending-action prefix, remote pathname or raw response file. Older gateways can expose a labeled summary only. Hide controls whose preconditions cannot be enforced.

### 3. Launch through dispatch with a real source

Resolve the explicit project tag on Athena and check the named owner's project eligibility. Use the configured project display name on cards. With no project, use an explicitly configured default for that owner or offer a one-tap project picker. Keep the pending draft tied to the selected machine and sender. Recheck eligibility on submission. A missing project must never silently become home.

Use the shared `scan_dispatch_directive` and `set_dispatch_directive` helpers and `dispatch/launch.py` preview/submission API. Supply a consistent project and trusted, published revision or Patch evidence from the **resolved project**, never an unrelated service working directory. Expose the normal clean/upstream/published check with an explicit checkout argument. Do not globally change cwd in a threaded receiver. A textual project tag does not supply source proof. The current gateway forwards project and prompt into the mobile launch bridge, so evidence admission alone is no promise of an exact checkout. Show the project and avoid claiming a particular revision ran without owner confirmation.

Keep plain Athena input on the current typed launch path. For remote text launches, enforce dispatch restrictions on wait, queue, clan, hold and local payloads. Reject remote photos, documents and albums as a whole **before** the local image handler stages a launch. Refuse mixed targets. Maintain local media behavior. If owner-only projects or home launches are needed without publishable evidence, design a separate explicit owner-local capability after this release. Do not fabricate evidence. See `src/sase/dispatch/{launch_preview,launch_submit}.py`, `src/sase/integrations/_mobile_agent_context.py` and `crates/sase_gateway/src/routes/fleet_handlers.rs`.

### 4. Make interruptions survivable

- **Receive.** Check the configured private chat and sender on all supported update types. Honor the launch-disable switch everywhere. Authorize before parsing, downloading or writing content. Record the update and its route or refusal durably before advancing the poll offset. Key by bot identity and update ID. Retain the replay record beyond Telegram's 24-hour delivery window. After a week of inactivity, [update IDs can restart at a random value](https://core.telegram.org/bots/api#update). Reset a long-idle polling cursor to earliest unconfirmed while retaining replay protection. Retain the minimum draft needed to recover operations, in private local storage, and redact logs. Telegram [cloud chats](https://telegram.org/faq#q-how-secure-is-telegram) are a disclosure boundary. A trusted fleet connection does not imply consent to export every project to chat.
- **Act.** Store a unique opaque operation ID for each launch or deliberate submission before network I/O. Coalesce rapid duplicate taps using a single in-flight action per card generation. Journal the frozen request and fingerprint. Distinguish proven unsent from possibly accepted. Recover with the identical key and payload inside the acceptance window. Prefer read-only lookup after crashes. The launch store can re-enter pending recovery after a restart, so test the gap between spawn and receipt persistence. For an ambiguous local spawn, reconcile by durable launch evidence or ask for inspection. Never silently issue another launch or approval. Old inbound mutations arriving after extended downtime need fresh confirmation.
- **Interact.** Use a compact token such as `v2:<random-key>:<verb>` in the existing callback codec. Map it server-side to the bot, chat, sender, message ID, installation, full object key, revision, allowed actions and expiry. Reserve the binding, send a card without mutating buttons, persist the returned message ID, then attach its keyboard by edit. Repair interrupted edits. Check the binding on every callback. Acknowledge promptly with “Checking mac…” and do remote work off the poll thread. [Callback data is limited to 64 bytes](https://core.telegram.org/bots/api#inlinekeyboardbutton) and [clients wait for an answer](https://core.telegram.org/bots/api#callbackquery). Expired keys can reopen a fresh review through the picker.
- **Deliver.** Use a small, private SQLite database on Athena for inbound updates, operations, outbound parts and message bindings. Keep the shared SASE pending-action store authoritative for local gates. Keep a unique delivery key per destination, owner, source event, revision and part. Reuse one message for launch progress and reconcile its exact locator with later notices. Alert once on completion or a genuinely new decision. Never merge identical names, text or short IDs across machines. Rate-limit actual sends, including chunks and attachments, across receiver and outbound processes. Respect [per-chat pacing](https://core.telegram.org/bots/faq#my-bot-is-hitting-limits-how-do-i-avoid-this) and [retry_after](https://core.telegram.org/bots/api#responseparameters). Prioritize interaction over bulk output. A send accepted by Telegram just before a crash can duplicate a message. Do not promise exactly-once delivery. Make duplicated controls harmless by checking the binding and owner receipt.
- **Offline.** “mac unreachable · nothing sent” offers **Check again** and retains the draft briefly. A fresh tap explicitly resubmits only after proven non-delivery. “mac · outcome unknown” offers **Check status** only. Show last-known reads with age. Never queue an approval for unattended execution when a laptop wakes.

## Trade-offs and changes to the brief

| Approach | What it buys | Decision |
|---|---|---|
| Turn on the same bot everywhere | Few configuration changes | Reject. Pollers compete, local action stores diverge and the machines share no send budget. Outbound-only fan-out still leaves callback ownership and duplicate relays unresolved. |
| Three independent bots | Fastest route to complete local functionality, including photos, with independent outages | Credible fallback if local parity and uptime outweigh one inbox. Requires three tokens, chats and command menus. No natural cross-machine review list. |
| Athena as a paired mobile client on each gateway | Existing notification detail, attachments, expected gate version and typed inputs under `/api/v1` | Useful reference implementation. Adds paired-device credentials beside dispatch enrollment, and mobile launch lacks the fleet launch journal. Borrow the bridge contracts without mixing authentication domains. |
| One bot using enrolled fleet gateways | Familiar chat, correct owner, consistent authorization and presentation | Recommended. Requires real work on targeted reads, notifications and review binding. Athena is a single availability dependency. |
| Move the bot to Apollo or use one Telegram topic per host | Potentially better uptime or less interleaving | Revisit after measuring outages and chat volume. Moving the bot requires migrating saved cards and credentials and revisiting default routing and local-only commands. [Private bot topics](https://core.telegram.org/bots/api#sendmessage) can organize messages later. They do not establish ownership. |

**Scope changes I recommend**

1. Support **work on every machine** with one Telegram installation in active use. Keep the bot's current identity and Athena default. Defer automatic takeover. If independent operation during an Athena outage is mandatory, choose separate bots or deliberately migrate a single controller.
2. Use one-shot addressing for new work. Buttons and replies inherit a verified owner. No persistent “current machine”, free-form remote shell, broadcast launches or automatic wake queue.
3. Include proactive remote plan and completion notices for eligible work started outside Telegram, plus on-demand answer and diff reading. Keep automatic attachment export conservative. Defer remote uploads, arbitrary commands, full local kinship parity and remote destructive agent controls. Preserve existing local behavior. A later stop, retry or fork should use exact-instance fleet mutations.
4. Require full reviewed content and version-bound decisions for remote approval. Ship basic and decision-bearing plans and epics as part of the goal. An older host stays visibly read-only until upgraded. A summary-only approval would be a poor trade for a shorter implementation.

## Rollout and evidence of success

1. **Foundation.** Put the feature behind explicit chat and owner configuration. Verify the gateway is supervised in the correct SASE home on Apollo and Mac. Confirm enrollment, pinned identities, reachability, version and capabilities from Athena. Keep the local enable file, token and receiver on Athena alone. Check the installed gateway after restart, the federation worker, the per-owner permissions and the receiver's distinct environment. A polling conflict should stop the competing receiver and surface a local diagnostic. Test a real supervised bridge separately from hello. Fix the two-owner content and unsettled-receipt cases first.
2. **Read-only pilot.** Enable Apollo, then Mac. Compare candidate notices with known fixtures while the TUI is closed. Keep the pilot's delivery state isolated. The present `sase_tg_outbound.py` dry run calls `mark_sent`, so running it against the real cursor would consume events. Verify suppression, status age and transcript paging. Start with one owner enabled but run the acceptance tests with both enrolled.
3. **Actions.** Enable dispatch-backed text launches, then version-bound plan review after owner support is advertised. Deliver a verified plan from an agent launched outside Telegram. Confirm on the owner that the chosen effect ran once. Check visible state in the bot and TUI. Add a diagnostic view with per-owner last successful scan, version, queue age, oldest unresolved operation and last error. Keep tokens, prompts and review text out of it.
4. **Rollback.** Stop new remote mutations, retain unresolved operation keys and receipts, expire remote keyboards, stop the periodic job and restore the original local-only outbound trigger. Old remote callbacks must resolve to an explicit expired message, never to the local prefix handler. No machine data migration or vault edit is required.

### Release checks

| Exercise | Pass condition |
|---|---|
| Run the same named agent on all three hosts, with colliding notification prefixes and two identical typed prompts | Owner and project labels stay correct. Both deliberate launches run. Replayed updates launch once. Requested content is independent of host order. |
| Keep the TUI closed, then open two TUIs during a scan with more than 100 pending items | One eligible card per owner/request revision. No duplicates on repeated scans. No early-page disappearance. Covered bead echoes and muted items remain quiet. |
| Change only the tail of a plan, race a TUI approval and double-tap a stale keyboard | No outdated approval. At most one accepted decision for that version. The other surface reports the actual result or uncertainty. Test both a tale choice group and an epic with decisions. |
| Interleave two feedback threads, a tribe, literal code, a misspelling, a remote album, disabled launches and an unauthorized sender | Inputs remain isolated. No unintended launch, local download, or cross-host fallback. |
| Sleep Mac during status, delivery and submission. Restart Athena after enqueue, after send and after owner acceptance. Simulate throttling. | Apollo and Athena remain usable. No accidental replay. Unknown outcomes remain visible. Actionable controls recover or explicitly expire. |
| Rename an alias, replace an installation, remove trust or downgrade a gateway | The same installation may be relabeled. Old cards never control a different installation or silently lose review checks. |

For healthy hosts, use **one second for callback acknowledgement** and **twenty seconds from an eligible owner event to the first card** as initial p95 targets under light load. Measure before tuning. Track duplicate cards separately from duplicate effects. The latter must be zero in the failure tests.

## Recommended solution

Keep **one Athena bot, with Athena as the default and explicit one-message targets for Apollo and Mac**. Give it a headless reader for enrolled machines, one delivery ledger and native Telegram cards that retain their owner. Start with the two-host output fix and read-only views. Use existing dispatch for source-backed launches. Extend fleet attention so a button can approve exactly the reviewed plan, with the same choices and owner-side checks as a local review. The release test is simple to describe. With the TUI closed, Bryan can start work on Mac, approve an independently created Apollo plan and read the right answer from each machine in the same chat.
