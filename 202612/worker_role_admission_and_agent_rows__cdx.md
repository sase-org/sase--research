# Let a researcher borrow worker capacity

Independent design research for `sase-29t` · cdx · 30 December 2026

## Verdict

**Build it. Keep the assignment and change the capacity claim.** A researcher who needs to compile a large dependency still owes you research. On a quiet machine, that agent should receive worker capacity in one call and continue in the same turn. On a busy one, it should leave a checkpoint, finish normally, and let the same session resume automatically under the worker budget. The person watching should always be able to tell what is held, what is wanted, and why the agent has paused.

The hardest case is a four-person research swarm on a four-unit machine. Everyone starts at 1 and asks for 4. If each parks while holding 1, **nobody can ever start**. After four normal handoffs release those units, one successor can run at 4 while the others hold zero. That is the feature's most important acceptance test.

### Changes I would make to the brief

- **Use weight for 1 → 4.** Weight is the number of units charged. Capacity is a ceiling on *total machine load at this admission*. A `0.75x` worker budget leaves room for later light launches. It guarantees neither reserved headroom nor a dedicated worker pool.
- **Treat worker as a temporary scheduling role for a planner or researcher.** Keep the original task, session, model, approval rules, permissions, and delivery requirements. Ordinary coders, direct phases and landers start as workers and keep their existing continuity. A voluntary upgrade expires after its work turn and any directly attached work monitor. Revisit longer grants if repeated requests prove costly.
- **Make automatic grant mean the first eligible queue opportunity.** Respect holds, existing priority, FIFO among fits and deference. No human approval, agent polling, new queue or preemption. Sustained traffic can starve a large request. Measure that risk explicitly.
- **Keep the bundled defaults conservative.** The linked task mentions `0.8x` and `0.6x` without assigning them to roles in the active brief. Support both values. Leave unconfigured roles at weight 1 and the ordinary machine limit. Apply 4 in the three requested projects and `0.75x` in Bryan's user config. This intentionally changes the treatment of coders in his *other* projects.

## What Bryan would see

Keep one place in the Agents list. A compact phrase next to the current status tells the story. These examples use an illustrative session, with unrelated row content omitted.

```text
  atlas.plan  ▰1           (RUNNING)
  atlas.plan  ▰1 → worker  (FINALIZING)
  atlas.plan  → worker w4  (QUEUED #2/5)
  atlas.plan  worker ▰4    (RUNNING)
  atlas.plan  worker ▰4    (RUNNING) ⚒◷
```

A same-turn grant jumps from line one to line four. A staged request can show `▰1 → worker` while the turn is still running. Show `FINALIZING` only when the host reaches that state. The queued successor holds **zero**. Only a committed charge earns the filled mark. The last line means that worker capacity was granted and a separate named tool is waiting. Never ask the user to approve the transition.

**The selected session's existing Queue field should explain the change in words.** Examples for a 32-unit machine follow. The first and last lines of each example should still make sense when read aloud.

```text
Queue   Worker requested · planner still holds 1 unit
        Finishing this turn before joining the queue

Queue   Worker requested · #2 of 5 · 1m 12s in queue
        Needs 4 units · 21 in use · own limit 24 · 1 must free up
        Resumes automatically to reproduce the failing build

Queue   Worker granted · holds 4 of 32 units
        Planner 1 → worker 4 · resumed after 1m 12s
        Weight 4 from +sase · limit 24 from user setting 0.75x
```

For immediate grants use “Granted in this turn” with the transition time. Keep the outcome in the turn's detail after completion, even if a refresh missed the entire transition. When a hold, queue order, invalid policy or failed handoff is the blocker, show that actual reason in place of the arithmetic. Separate “handoff held” from “waiting for capacity”. Keep queue age distinct from time spent finishing. A grant records its admission-time limit. A later machine adjustment updates live facts without rewriting history.

- **One visual vocabulary.** Use existing teal weight digits, muted capacity blue and amethyst for blocked queue entries. A small arrow always points to a request. Reserve `⇧` for model escalation and `⚒◷` for tool waits. Retain the words in details and an ASCII alternative. This follows the [W3C guidance on color-independent meaning](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html). No animation, global banner, modal or success toast for each swarm member.
- **Spend space on the exception.** Routine workers need only existing accounting. A borrowed role gets the label. Keep the reason, source, multiplier and request time out of the list. I measured these excerpts with Rich's `cell_len`. The queued line takes 40 cells and the finalizing line 39. With 32 available use `  atlas.plan  →w4  (QUEUED #2/5)` and `  atlas.plan  ▰1→w4 (FINALIZING)`. On grant, preserve `▰4` first. Budget by remaining cells after fixed chrome and status, allow long names to elide, and keep the existing priority indicator when present. I measured text only. The full UI still needs snapshot tests.
- **Preserve navigation.** Keep selection, fold, tab and session identity across adoption. Expanded history shows the origin and real successor. A collapsed clan shows the summed charge once and, if relevant, a quiet “2 waiting for worker” summary. Preserve failures and human-input signals. The existing ladder shows just the real waiter, its `w4`, place, priority and blocker. Keep the existing wait editor and stop controls. A role default should be distinguishable from a human-authored budget, including when clearing an override.
- **Make the UI a reader.** Feed an additive, versioned request/grant summary through the same live, compact, history and fleet projections as accounting. Show unknown or last-seen state for stale remote evidence. Bind `sase agent list -j`, `sase agent load -j` and the inspector to those facts. The current load view already uses “worker” as a generic kind. Never infer a grant from that string. Bob's machine counts continue to come from SASE's capacity publisher.
- **Keep rendering cheap.** Extend `_queue_weight_badge.py`, `_agent_list_render_agent_status.py` and `prompt_panel/_agent_queue_field.py` under `src/sase/ace/tui/widgets`. Reuse `_queue_reason.py`. Include the transition version and width variant in row and detail cache keys. Today `_effective_cause_chip_width` in `_agent_list_render_agent.py` discards width for most rows. Patch changed rows through the existing refresh pipeline. No filesystem calls or configuration resolution in a paint path.

## What the current engine actually does

The earlier `research:202612/generic_agent_roles.md` on `sase-28c` suggested waiting for role weights. That prerequisite has landed. `sase-286.1` closed on December 30 and its approved `plan:202612/role_queue_weights.md` established session claims, override precedence and small-budget behavior. SASE commits `ee7da25fdc`, `ad485476b9` and `76796ea71f` cover role weights, approval overrides and planner-first phases. `91bc5342ac` consolidated the Queue field.

I exercised the installed `sase-core-rs` 0.48.0 binding, policy schema 8, with synthetic in-memory records. **There is no live-upgrade API today.** These probes measure the behavior a new implementation might accidentally inherit.

| Probe using `runner_capacity_snapshot` | Observed result | Design consequence |
| --- | --- | --- |
| 20 other units, 1 held, request 4 under `0.75x` of 32 with the same artifact ID | Candidate sees 20 and fits exactly at 24 | Only 3 additional units are needed. |
| Same setup, new ID on the old live owner | `active-claim-weight-conflict` | A normal successor cannot simply ask for a different weight on that claim. |
| Same ID but another live serial member still carries 1 on that owner | Same conflict | Removing one record cannot model a shared claim. |
| Projecting the live member at 4 with its 1-unit sibling still present | 24 total, two charged claims including the other load, sibling charged zero | Use the owner's maximum once. |
| 21 other units, same-ID request | Blocked at 25 against 24 | After releasing the old 1, the queued successor still needs a full 4. |
| 21 other units, older worker waiting for 4 under 24, later ordinary 1 under 32 | The later 1 fits and is admitted | Automatic retry alone cannot guarantee eventual service under continuous load. |

**A subtle order bug in a tempting shortcut.** Start with 21 occupied including the planner. An older 12-unit request under 32 cannot fit. The planner can grow by 3 under 24. Passing the planner as an ordinary same-ID candidate removes its unit *for everyone*. The older 12 now appears to fit at 20 + 12, and the upgrade receives `queue-order`. I reproduced this. At 11 units the older request really does fit and should win. Test both values. Compare each contender with the live snapshot and apply replacement arithmetic only to the upgrader.

**Reproduction recipe.** Use distinct synthetic `artifact_dir`, `timestamp` and `runner_claim_owner_key` per standalone record, the same project, explicit positive `queue_weight` and `run_started_at` for holders. Share the owner key for the sibling. For candidates omit the start, set `slot_requested_at`, `queue_capacity_explicit=true` and `queue_capacity_multiplier=0.75`. Order the older waiter earlier at the same priority. I also enumerated integer limits `M = 4…32` and other load `O = 0…M−1`. In all 522 isolated cases same-ID eligibility matched `O + 4 ≤ max(4, 0.75 × M)`. Adding a separate 4-unit owner while still charging 1 wrongly deferred 29 of those cases. The sample covers boundaries. Real-world frequency remains unknown.

The source explains the result. In `sase-core/crates/sase_core/src/runner_capacity/`, `snapshot.rs` excludes the candidate by artifact directory. `claims.rs` groups by owner and takes the maximum. `accounting.rs` charges one representative. `candidate.rs` rejects a conflicting serial weight. `waiters.rs` ranks the first eligible by priority and request time, skipping non-fits. `role_weight.rs` starts a role only when the previous role is absent and the predecessor is not already a coder. In a second probe a 1-unit predecessor stamped `epic_phase` kept 1 when offered `coder: 4`, while an unstamped predecessor took 4. **Putting planner into the existing sticky field would break ordinary planner-to-coder promotion.**

## Configuration that matches the request

Both fields must be overridable separately. My proposed syntax keeps the current layer order for ordinary settings. Allow project defaults and user preferences to coexist in different maps. Accept `queue.roles` from bundled, plugin and project layers and `queue.role_overrides` from user layers only. Report misplacement with the correct key and source. A single map would also work with a custom merge order, but every configuration inspector would need to explain that exception.

```yaml
# In each project's sase/sase.yml for sase, bob-cli and dev
queue:
  roles:
    worker: { weight: 4 }
```

```yaml
# In chezmoi's home/dot_config/sase/sase.yml
queue:
  role_overrides:
    worker: { capacity: "0.75x" }
```

A project can just as easily set `planner: { weight: 1, capacity: "0.8x" }` or `worker: { weight: 4, capacity: "0.6x" }` under `queue.roles`. The user override changes only worker capacity. Clear the old `queue.role_weights` user entry after migration. I fed the existing `merge_config_sources` a hypothetical single map with built-in weight 1, user capacity `0.75x`, and project weight 4 plus capacity `0.6x`. With local config it yielded **4 / 0.6x**, without local config **1 / 0.75x**. Neither is the required **4 / 0.75x**. The TUI deliberately disables implicit local config. See `src/sase/config/{loading,_sources,layers}.py` and `docs/reference/config/files-and-merging.md`.

Use one Rust resolver receiving the actual launch project's evaluated layers, including user overlays in their existing order. Bind it before workspace preparation. Pass explicit project identity in the approval preview, epic preflight, job launcher, CLI and runner. Do not enable project config globally in the TUI. Resolve defaults in this order from weakest to strongest, field by field.

1. Built-in and plugin defaults, then project `roles`, then user and overlay `role_overrides`.
2. For a new launch, explicit queue fields beat defaults. Preserve the existing precedence of approval/CLI overrides over prompt fields where supported, and existing conflict diagnostics. Blank inherits, numeric zero remains valid only for explicitly authored weight. Distinguish absence from an explicit reset to the bundled default, for example `null` in the new maps. Legacy null keeps its old meaning.
3. Store weight, capacity expression, priority and per-field source separately from internal “explicit” bits. Require finite positive role weights. Reuse `queue_directive` for positive integer or multiplier budgets. I checked that `0.75x` parses, whereas bare `0.75` and `0x` fail. Diagnose invalid fields and unknown declared roles at source. Never silently turn a malformed upgrade into a cheap grant.
4. At first admission re-resolve a new assignment after dependency waits, then freeze its resolved inputs. Freeze a voluntary worker request when made. Re-evaluate the multiplier against the effective machine limit on every attempt. Live wait edits supersede the stored values with visible provenance. Keep that request's priority and any genuine authored capacity across the handoff. This narrowly addresses the inheritance gap documented by `sase-11g`. No global rewrite of every pipe or gate is necessary.

### Consequences for the three machines

The committed chezmoi overlays set 32, 20 and 4 units. Temporary runtime overrides may differ. The columns assume workers of weight 4, no explicit budget overrides and no other blockers.

| Machine | Worker budget | Largest other load allowing 4 | Workers fitting from idle | Today at full machine limit |
| --- | ---: | ---: | ---: | ---: |
| athena | 24 | 20 | 6 | 8 |
| apollo | 15 | 11 | 3 | 5 |
| hypnos | 3 raised to 4 | 0 | 1 | 1 |

On apollo the fourth worker needs 16. A budget of `0.8x` admits that fourth worker. On hypnos a worker must start alone. A probe with a temporary limit of 2 also admitted 4 on an idle machine under an authored `0.75x`, while an implicit budget produced `weight-exceeds-limit`. This follows the existing lift to weight. **I would restrict automatically applied role defaults to the machine ceiling** if the machine itself is smaller than the weight or a role multiplier exceeds 1. Show “Worker needs 4 · machine limit 2” and let an existing waiter recover on a limit change. Preserve deliberate per-launch exceptions. This is a new safety choice and needs a distinct budget source in core, since treating every role budget as authored loses that distinction.

## How I would implement it

### 1. Declare a task's role at launch

Store a validated `base_role` and an optional worker grant. Project a small transition record with request ID, origin and successor IDs, requested and granted times, before and target weights, policy sources, reason and outcome. Derive queued rank, blocker and actual held units from the capacity snapshot. A staged record alone supplies no rank. Derive the effective scheduling role from those facts. Keep `agent_session_role`, commit expectations, `autonomy.roles` and model escalation independent. A request cannot become a coder, approve a plan, acquire a new tool permission, or satisfy a required project check.

| Launch source | Default role | How to tell |
| --- | --- | --- |
| Planner, including a phase that plans first | `planner` | Launch metadata from the plan macro or the host's phase decision |
| Researcher and synthesis lead | `researcher` | Research plugin segment declaration, including standalone research |
| Research swarm's planning member | `planner` | Separate segment declaration |
| Approved coder, direct implementation phase, lander, job using coder weight | `worker` | Host knows the execution kind |
| Other launches | Existing default until declared | Preserve current behavior. Let custom macros declare a configured key. |

Use a string key on a concrete launch segment. A declarative macro property can supply it for a single launch. For a templated multi-agent macro, carry it per expanded segment, for example via a typed `%role:researcher` declaration if a segment cannot carry metadata directly. Resolve once after protected regions and conditional segments have been handled. Host-mandated execution kinds win, reject conflicting declarations and ignore quoted examples. Never infer the role from the suffix, text of a task, or a plan-like session label. The plugin's `xprompts/research_swarm.md` emits different segments for researchers, lead, visual work, linker and planner. Tagging the whole macro would misclassify some of them. Keep its existing `runners` and `priority` inputs.

A policy table keyed by role name and a typed operation to ask for `worker` are enough abstraction now. Defer arbitrary transitions, separate queues per role and roles that bundle tools, prompts or models. The earlier `sase-28c` report describes the maintenance cost of a prior, broader role system. A second policy consumer can later read the same base-role key without granting scheduling changes any authority over approvals.

### 2. Give the agent one safe action

Proposed command, for the current root only, with no target agent argument or caller-supplied numbers.

```text
sase agent request-role worker -r "Reproduce a cold build" --resume "Run the build in the linked checkout and record timings. No build has started."
```

Keep the reason short and safe to show. Carry the required resume note as bounded, inert text alongside the original assignment and normal continuation context. No raw command execution, untrusted directive expansion or replay of the original launch. Use structured output for integrations. The first line in plain output should be decisive.

| Result | Agent instruction |
| --- | --- |
| `GRANTED`, including a duplicate | “Worker granted. You hold 4 units. Continue in this turn.” |
| `STAGED`, including a duplicate | “Worker continuation staged. Do not run the build. Finish with /sase_final. SASE will resume automatically.” |
| `REFUSED` or unresolved write | “No confirmed grant. Do not start heavy work.” Give a precise reason and a way to re-read the same operation. |

Inject the following rule into eligible root invocations, with a fallback for native instruction delivery. Put the compact instruction in the shared source, then update the generated skill templates and the helper guard where supported.

> If you are a planner or researcher, before a full build, repository-wide test or check, large render, or other sustained CPU, memory or disk work, request worker capacity once. Reads, searches and small probes can proceed. A long network wait alone does not need worker capacity. Only GRANTED lets you start heavy work. If STAGED, finalize now and leave the task open for your successor. If refused, continue light work or report the blocker. Helpers tell the root what they need.

Keep existing monitor rules for long jobs and existing `sase tool run` routing. A worker grant never authorizes an otherwise forbidden command. A known heavy catalog entry could later return an actionable preflight warning when the grant is missing. Start with instructions and observation, since arbitrary shell commands cannot be classified reliably from their names. Grant before starting a tool or reserving its own execution slot. Athena already sets `tool_runs.admission.max_concurrent.check: 2`. That cap applies independently, including when six workers fit. The monitor keeps the claim while its tool queues, per `docs/reference/automation/tools.md`.

**Explicit choices.** Use the target role's defaults in place of the base role's defaults. Preserve a deliberate capacity or priority for this work. Never shrink a larger live weight on request. If a genuinely authored weight, including zero, pins the work below worker cost, report the conflicting pin and its source instead of silently overriding it or claiming a false grant. Provide a correction through relaunch or an appropriate human override. A role-derived 1 is never such a pin. If weight is already sufficient, check the new worker budget before first granting that role, even with zero delta. A true repeat of an active grant only reads the result. A tighter worker ceiling can therefore defer a same-weight change, including in other projects with worker weight 1.

### 3. Make one transaction decide whether the turn continues

Add a dedicated `try_resize_claim` operation in `sase_core::runner_capacity` and bind it through `sase_core_rs`. Reuse existing weight math, blocker ordering and liveness rules. Pass the live turn identity, expected owner and generation, request time, policy, active holds and full capacity records. Never pass a caller's guess at “free units”.

```text
current = live claim's occupied units
target  = max(current, resolved worker weight)
after   = sum(other owner claims) + target
grant   = valid owner and accounting
          and after fits target admission limit
          and this request wins among eligible candidates
```

Use the core's accurate summation and tolerance. A non-exclusive serial rider may be the active turn. Validate that it belongs to the claim and is the sole live provider for this work. Update that member's weight under the existing owner key, so its older serial records still count once. Separate parallel members retain distinct keys. Ambiguous ownership or corrupt accounting must never produce a grant. Evaluate holds on the new allocation attempt without revoking existing work. For order, compare existing waiters against the unchanged snapshot and test just this request against `after`.

1. Reserve the turn's one handoff slot using the existing staging reservation and root checks. Verify live identity, cancellation, hijack and final submission state. Serialize concurrent requests by origin turn and target, returning any committed result first. Keep the resume note out of display fields. No prompt, spawn or repository preparation under the runner lock.
2. Under `runner_slots.lock`, revalidate the owner and read fresh capacity. **On grant**, strictly commit the role, source values, request ID, before/after weights, time, and owner in the same atomic metadata replacement. Keep the original start time. Re-read or confirm the committed generation, invalidate the capacity scan and wake waiters before reporting success. Release the staging reservation. No successor, synthetic wait row or change to turn count.
3. **On deferral**, do not touch the old weight. Release the runner lock and use the reserved handoff slot to commit a host-validated worker continuation. Only then return `STAGED`. Capacity freed during staging is picked up by normal admission. Never race a second immediate grant against a staged continuation. A failed write leaves no permission to start work.
4. Keep handoff/declaration locks out of nested slot-lock calls. Use the reservation to bridge the two critical sections, require final submission to respect that reservation, and test the race with stop and submit. A reservation alone is never evidence of a grant. Use the existing order in `core/runner_slots/_admission_lock.py` and `agent/_staged_handoff_store.py`. A crash after commit but before acknowledgement must be recoverable by the same request ID. Use the origin and target as the retry key even when the caller lost the ID. A duplicate stage returns the original result, and a different intent cannot replace it.

**A write hazard worth fixing first.** `axe/run_agent_wait_slot_candidate.py:publish_claim_ownership` calls `axe/run_agent_helpers_artifacts.py:update_meta_fields`, which catches file, decode and OS failures. `axe/agent_meta.py:write_agent_meta_atomic` replaces a complete file, so an unrelated stale writer could also erase a grant. Supply a strict, serialized update shared by all writers of this turn, preserving the latest scheduling generation on ordinary rewrites. Keep the grant and charge co-located. Make scan-cache invalidation a checked part of publication, including crash recovery between replacement and notification. The existing `_signal.py` wakeup is best effort. Test a stale scan and a dropped response before enabling immediate grants.

### 4. Reuse the ordinary successor when capacity is tight

The closest analogue is `src/sase/agent/escalation_voluntary.py`, which carries host metadata in a staged pipe. Use a typed `worker_request` payload on that path, validated in core and mutually exclusive with escalation. Preserve the current provider choice, project, workspace, session, original role, assignment, generation, bead ownership, cancellation identity and dependencies. Bind authorization to the host-issued request ID and validated origin. A public pipe name like `--worker` must have no scheduling effect by itself.

- The root completes normally. Host finalizers settle first. Held finalization means no launch. Once adopted, persist exactly one successor identity against the staged ID as in `axe/run_agent_exec_pipe_staged.py`. A dependent lead waiting on the session must stay parked through this interval. An explicitly turn-pinned wait keeps its existing semantics.
- Carry the target weight, original capacity expression, priority and provenance as structured data through `SuccessorRequest` and recovery. Today `run_agent_successor_admission.py` parses the successor prompt for capacity and priority. Do not depend on reconstructing directives in prose. Force a fresh claim and defer `run_started_at` **even when only the budget changed**. The current same-weight reuse shortcut would bypass the wait.
- Release the prior same-process charge before entering the normal queue, reusing `admit_inprocess_successor` and the existing temporary-zero mechanism. Preserve history and monitor overrides. Serialize that release with publication and invalidate cached scans. A queued successor owns no units. Use its first real queue-entry time for FIFO and keep the original request time separately. Recheck cancellation before admission and after the wait, before provider execution.
- Transfer a granted weight to an attached work monitor exactly once. Leave pure-wait monitors at zero. After the work turn or work monitor ends, restore the base role for an ordinary follow-up through a fresh admission if needed. Avoid leaving an older 4-unit member as the owner's maximum when dropping to 1. A new approved coder starts worker independently. Reboots and retries recover the pending intent or re-admit the interrupted work, never reuse a stale grant as proof of live capacity. Explicit stops and canceled work follow the existing no-resurrection rules.

## Alternatives and evidence from other schedulers

| Approach | Attraction | Why I would choose differently |
| --- | --- | --- |
| Give every researcher 4 up front | Almost no new lifecycle code | Four readers cost 16 throughout. On hypnos, research becomes serial even if nobody builds anything. |
| Always hand off | Simpler consistency and recovery | Every uncontested build pays for another provider turn and context transfer. Useful as the first internal test path. |
| Rely on named tool limits alone | Already deployed and closer to actual cost | The check cap cannot account for ad hoc compilation or rendering. It also cannot express a worker's share of runner load. |
| Let the running provider wait for 3 extra units | Keeps its context | Fails the four-researcher example and ties up a provider. |
| Add strict FIFO or reservations for workers | Stronger fairness | Changes everyone else's latency and utilization. Warranted only after observing starvation. |

[Kubernetes in-place resizing](https://kubernetes.io/docs/tasks/configure-pod-container/resize-container-resources/) separates what was requested from what is actually allocated and distinguishes a retryable shortage from an infeasible request. Borrow the state distinction. SASE's one-turn contract requires the host to do the waiting. [Tokio's fair semaphore](https://docs.rs/tokio/latest/tokio/sync/struct.Semaphore.html) documents how a large request at the front can block smaller work. [Slurm's scheduling guide](https://slurm.schedmd.com/sched_config.html) explains how safe backfill depends on reasonable runtime estimates. SASE's first-fit policy has no such guarantee. Record the number of bypasses, time to grant and oldest pending worker before changing it.

## Migration and proof

1. **Readers and policy first.** Add the Rust wire, resolver, binding round trips and CI pin in order. Update `src/sase/default_config.yml`, schema, config diagnostics, job and epic previews and approval UI. Show effective source per field. Keep reading old `queue.role_weights.{coder,epic_phase,epic_land}` as separate legacy weight fallbacks by original launch kind. Preserve different old values when no new weight applies. An explicit new weight wins over legacy, a capacity-only override leaves weight alone. Warn on overlap. Preserve already-queued weights and old records. Replace `chops/sdk.py:with_coder_weight` at its callers with a target-project role so a generated number cannot masquerade as human intent.
2. **Prove the staged path first, then add live resizing.** Exercise the existing successor and stop/reboot paths before enabling the prompt. Change the research plugin after compatible launch support ships. Only enable new requests on compatible hosts. An older pipe adopter must fail closed on a worker continuation it cannot enforce. If it could ignore the extra payload, version the contract or use a distinct staged kind with the shared successor engine.
3. **Ship the display with the action.** Compare the inspector, CLI and Agents tab for direct grant, staging, held finalizer, resumed grant, tool wait, cancellation, stale data and failure. Cover collapsed and expanded sessions and clans, long labels, monochrome, width changes, and cached incremental updates. Verify that one fast grant survives reload in details and produces neither an extra row nor a duplicate charge.
4. **Move Bryan's defaults last.** Verify project resolution in all three projects and a fourth control before removing the global legacy map. Keep the 32/20/4 machine limits and tool caps. Update stale comments about concurrency in the machine overlays. Drain incompatible runners. If rollback is needed, disable new requests, honor existing grants and queued successors to settlement, then restore prior defaults. Do not roll back a reader underneath a pending request.

**Tests that should block rollout** include two simultaneous 1 → 4 requests at occupied 21 of 32 with a worker limit of 24 (only one immediate grant), the 11-versus-12 ordering example, four requesters on hypnos, equal-weight tighter ceilings, fractional weights, explicit zero and overrides, direct phases versus phases that plan first, typed resume across a monitor, and project/user config changes during a wait. Inject failure before and after each durable write, finalizer rejection, a concurrent metadata edit, duplicate CLI calls, restart during adoption, cancellation while queued and stop immediately before spawn. Assert no charge above the applicable limit from the transition, no false grant, at most one successor, no premature release of session dependencies and no replayed heavy command.

Measure grant rate in the original turn, added provider turns, delay by blocker, queued worker age, worker time spent waiting for a tool, repeat upgrades after a monitor and heavy named runs started by light roles. Separate request delay from actual execution. Compare with the current workload before tuning weights. This study measured policy behavior and text widths. It did not estimate host utilization from live jobs, launch workers, or change any user's settings.

### Source and decision record

I checked SASE `fe07150ea6`, sase-core `75afad7c` (the inspected runner-capacity and staged-handoff trees matched the SASE pin `9c5844c2`), research plugin `9891ee5`, sase-bob `2f6b54f`, chezmoi `cb3218af`, bob-cli `094292b5e` and dev `a5a0349`. None of the three project `sase/sase.yml` files had a top-level queue policy. The global 4/4/4 map is in chezmoi `home/dot_config/sase/sase.yml`. The launch and display contracts are documented in `docs/reference/runner-slots.md` and `docs/reference/macros/directive-launch.md`.

The governing decisions are `decisions:rust-core-required`, `decisions:instructions-per-invocation`, `decisions:helpers-return-roots-declare`, `decisions:single-turn-agents`, `decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion`, `decisions:hold-pull-fail-open`, `decisions:stop-needs-a-request` and `decisions:canceled-bead-stops-agents`. Named command rules remain governed by `decisions:record-before-admit`, `decisions:guarded-recipes` and `decisions:explicit-handoff-fails-closed`.

## Recommended solution

**Ship one worker request, two successful outcomes and one visible session.** Let the active turn grow its real claim atomically when it wins admission. Otherwise stage a checkpoint, finish, release the old units and let a single successor queue at full worker weight. Make “requested” and “granted” readable on the same Agents row and explain the arithmetic in Queue. Give projects a small role table, Bryan one worker-capacity override, and keep planning and research responsibilities intact throughout.
