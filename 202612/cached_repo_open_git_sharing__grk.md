# Cached repo open: finish shared Git history, with three requirement changes

Bob task `sase#^cached-repo-open` asks to finish the work `tailnet-3a.4.1` started and to judge whether that work is justified. The epic plan is `plan:202612/sase_on_demand_git_sharing.md`. Its parent is `plan:202612/apollo_clone_fanout_disk_fix.md`. A recovery epic, `tailnet-3a.5` (`plan:202612/apollo_clone_admission_recovery.md`), already exists because the admission phase died without a commit.

**Recommendation.** Keep the protected-store design. It is the right fix, and a floor-only or "borrow whatever primary is handy" design is worse. Change three requirements before the waiting phases implement them: set Apollo's floor to the sweeper pressure line (20 GiB), let GitHub sharing land without waiting on research-sidecar borrowing, and retire a store only when the disk is under that floor. Recover admission through `tailnet-3a.5`. Do not relaunch `tailnet-3a.4.1`.

## The problem is real and already measured

Apollo's root disk has been in `DiskSpaceCritical` repeatedly since 2026-12-05 (35 alert emails, seven reopens). The 2026-12-20 audit in the parent plan is a one-hour cliff, not slow growth.

- Free space sat at 38.8–40.7 GB from 08:41 to 14:41 UTC, and 35.8 GB at 15:41. At 16:41 the sweeper started in pressure mode with **0.18 GB** free.
- Cause: a four-member sase research fan-out in workspaces #10–#13. Each member ran `sase repo open gh:<owner>/<repo>` for a pile of agent-orchestration repositories. Pack files are dated 16:22–16:31 UTC. External clone totals: #10 5.7 GB, #11 8.1 GB, #12 2.2 GB, #13 8.6 GB. Each workspace also held a 1.5 GB `research` sidecar (680 MB of that in `.git`).
- Across Apollo, 76 `gh/` clones of 39 repositories occupied 28.4 GB, of which 19.3 GB was `.git`. One copy of each repository would be 13.0 GB. `paperclipai/paperclip` alone had 8 copies totaling 7.95 GB.
- The sweeper freed 5.32 GB of build and temp debris and skipped every sidecar (`claimed`, `dirty`, `unpushed`, `ws_too_new`, `auto_clone_true`, `workspace_zero`). After that, free space swung between 5.3 and 10.7 GB as agent builds came and went.

The sweeper cannot prevent this. Under pressure it now waits 15 minutes after a workspace is released (`plan:202612/apollo_clone_fanout_disk_fix.md`, `fast_reap`). The bytes are written while the members are claimed. Mail and the host die before any idle timer starts.

The same waste is chronic, and research sidecars dominate the standing inventory. `tailnet-2` (ready since 2026-10-28, six corroborations) started from about 23 GB of full sidecar clones, about 1.1 GB per sase workspace. Round 12 measured research at 26.5 GB across 58 clones, external 11.0 GB, beads 5.5 GB, linked 4.9 GB, and plans 3.5 GB. Round 10 put a single research clone near 1.25 GB. Round 14 deleted three near-identical 1.47 GB research checkouts because sharing did not exist yet.

Sharing does not make a fan-out free. Each member still pays for its worktree, index, refs, and objects it alone created. The win is refusing to store a second history pack. That is exactly what today's open paths do.

## What the code does today

`workspace.share_git_objects` defaults to true and applies to numbered clones of a project's **primary** checkout. `ensure_git_clone_at` treats `workspace_num <= 1` as that primary (both 0 and 1 are the primary generation, not a bug). For a real numbered workspace it runs `git clone --shared` against the primary and records a SASE-managed alternate. `sase workspace repair` can dissociate. That machinery is the right idea and the wrong lender for on-demand opens.

On-demand opens do not use it:

- Research and linked sidecars go through `ensure_git_clone_at` without sharing (`src/sase/_linked_repo_workspaces.py`). A remote research clone in `src/sase/sdd/_store_clone_remote.py` passes `--reference-if-able` and then `--dissociate`. Dissociate hardlinks for speed and then repacks until the clone is a full independent copy. The reference buys time, not disk.
- Registered-project externals (`external/projects/<name>`) call `_clone_external_project`, which passes workspace number `2` into `ensure_git_clone_at` only as a "please clone here" sentinel. Sharing stays off.
- `gh:` opens call `ws_clone_external_repo` in sase-github and make a full GitHub clone per workspace.

So four members that open the same remote pay four histories. `tailnet-2` left this out of every cleanup round on purpose: changing it changes isolation and recovery, and a sweeper that deletes `sase/repos` must not delete the only copy of objects another checkout still reads.

## What the epic already decided

The child plan is the right shape. Rust decides policy (`decisions:rust-core-required`). Python observes the filesystem, runs Git, and renders errors. Machine artifact writes stay on the hidden clone (`decisions:machine-link-writes-off-primary`). No new CLI flag. No shallow or partial clone. No shared worktrees. No live conversion of existing checkouts. Beads, plans, hidden machine clones, and automatic primary prep stay out of the new sharing path.

The lender rules already on sase-core master match that boundary (`crates/sase_core/src/git_object_sharing/lender.rs`):

- Roles `github` and `research` always use a protected store.
- Roles `linked`, `external`, and `registered` may borrow a verified standalone primary only when that primary is a trusted top-level checkout outside every `sase/repos` tree, including through symlinks and a redirected object directory.
- Anything under `sase/repos`, anything that already has alternates, and any incomplete observation falls back to "do not borrow this."
- Workspace numbers at or below 1 never share. That matches the existing primary convention.

The store lives at `~/.sase/git-object-stores/v1`, which the Apollo sweeper already refuses to touch. A borrower is a normal clone (`git clone --reference` of the real origin, `--no-local` for filesystem remotes) with its own refs, index, and worktree. A hardlinked pin inside the borrower's Git directory, plus a store-side reservation when hardlinks cross devices, keeps the store alive while a borrower directory exists. Retirement requires a fresh inventory with no borrowers. Deleting a borrower does not delete shared objects.

That is the design to implement. The parent plan's sentence "borrow Git objects from their primary checkout" is the part the child plan correctly narrowed. A research checkout opened by `sase repo open research` lives under that workspace's `sase/repos/`. The sweeper is allowed to delete it once the workspace is idle. An alternate that points there breaks every other borrower when the sweeper runs. A primary checkout's own `sase/repos/research` is workspace #0, which the sweeper skips, and it is still a working tree agents and sync can repack. The protected store is append-only with respect to old objects (branch deletion, force-push, and tag replacement keep the old objects) and it is outside every workspace. Pay for one extra history copy next to the long-lived primary. Stop paying for one history per workspace.

`git clone --shared` against that store would be the wrong Git invocation. `--shared` is what primary workspace clones use because their origin *is* the lender. An on-demand checkout's origin must stay the real remote so authentication, upstream tracking, and the default branch keep working. `--reference` plus the existing borrower install in `git_objects.py` is the right call. The child plan already says this.

## Where the work actually stands

| Piece | State on 2026-12-20 |
| --- | --- |
| `tailnet-3a.4.1.1` policy | Closed. Commit `8263c2a2` added admission, lender choice, store keys, and retirement decisions. It preserved the existing `plan_git_object_sharing` wire. |
| Identity repair | On sase-core `origin/master` as `de84c0a6` (`fix(git-object-sharing): reject unsafe and conflicting store identities`), attributed to `tailnet-3a.5.1`. That phase is still in progress until its CI is recorded. |
| SASE pin | `sase-core-revision.txt` is `50ef7144`, an ancestor of both commits. No adapter, no `workspace.repo_clone_min_free_bytes`, no admission tests on SASE master `76a9dce932`. |
| `tailnet-3a.4.1.3` admission | In progress, no commit. The agent noted a local implementation, then the venv build timed out and the turn ended with `NO COMMIT (unexplained)`. |
| Phases `.4` through `.11` and land | In progress and waiting. A full `sase bead work` retry would kill those agents. |
| `tailnet-3a.5` | Recovery epic already approved. It validates identity, reimplements admission, then verifies the waiting chain. It also carries an unrelated sweeper timestamp fix. |

`8263c2a2` is the commit the land note told the next agent to review. Current `identity.rs` on master shows the review was done: components `.` and `..` are rejected, local and hosted facts fail in either order, and malformed URLs produce the fixed diagnostic `remote URL is not a usable hosted identity` with a regression test that the token never appears. Pin `de84c0a6` or a later descendant after exact-SHA CI. Pinning `8263c2a2` alone would ship the bugs the recovery epic was opened to close.

Admission itself, in `admission.rs`, is a pure decision: reuse always passes, a zero floor skips probes, a missing reading or probe error at a positive floor refuses, and `available < floor` refuses. Equal to the floor admits. The Rust function does not sample disk and does not take a lock. Those stay in Python, which is where phase `.3` died.

## Critique

The epic is justified. `tailnet-2` has been the same feature since October, with repeated measurements, and the 2026-12-20 fan-out showed the failure mode the sweeper cannot cover. Implementing it is a good idea. Shipping it as eleven serial phases with a 10 GiB floor and a seven-day unconditional reap is the part to change.

**The floor is the safety control. Sharing is what keeps the fan-out successful.** With only a floor, the fourth member's `sase repo open` fails once free space crosses the line, and the research is missing sources. With only sharing, one oversized clone or an unrelated cargo build can still cross from "enough" to "critical" because the floor check does not know the clone's size. The child plan already admits that limit. Both controls belong in the epic. The floor is smaller and is the piece that is actually missing on master. It should land even if store publication slips again.

**10 GiB is the wrong Apollo value.** The parent plan set the floor to `warn_free` (10 GiB), and the child plan and the recovery plan both repeat `10737418240`. The critical latch clears only above that same 10 GiB line. `crit_free` is 6 GiB. The audit's own aftermath was builds moving free space between 5.3 and 10.7 GB after the sweeper had already deleted what it could. A floor at 10 GiB stops clones as the host enters the warning band, and the next compile latches critical. The sweeper's own pressure line is 20 GiB and `clear_free` is 16 GiB. Morning free space on the incident day was about 39 GB, so a 20 GiB floor would not have refused ordinary work that morning. It would have stopped the fan-out once free space reached the line where the host is already considered under pressure, and it would have left about 14 GB of room above `crit_free` for the build swing the audit recorded.

One clone can still jump the gap. Serialized admission that re-samples after each publication bounds the overshoot to a single repository. Paperclip-sized repositories are about 1 GB a copy. A pathological monorepo can be larger. Estimating size from the GitHub API is a later refinement. It is not required to pick the floor.

**Phase order follows the original write-up, not the failure.** Phase 8 (GitHub) depends on phase 7 (research, linked, and registered-project primaries). Phase 7 is the fiddly one: it threads through SDD's dissociate path, cutover, and `repo path --ensure`, and it must leave beads and plans callers alone. Phase 8 is a new optional source hook plus the store helper. The acute cliff was `gh:` clones. The chronic 26.5 GB is research. Neither should block the other once the store, the pin, and the repair path exist (phases 4–6). A dependency that makes GitHub wait on SDD means a second timeout in research borrowing leaves the path that filled the disk unshipped.

**Seven idle days is the wrong retirement predicate.** The store is the cache. One copy per repository is the cheap state. Deleting it because a week passed forces the next swarm to re-fetch paperclip and every research history, which is the expensive part of the incident. Seven days also misses a weekly research cadence by a day and then thrashes. Idle age should remain a necessary condition, so a store that was used this morning is never reaped. It should not be sufficient. Reap a validated store when the destination filesystem is under the host floor, the inventory shows no borrowers, reservations are clear, and the idle bar has been met. On a healthy disk, keep the store. The child plan's fail-closed rules (partial scan, ambiguous pin, foreign reference, and changed facts all mean hold) stay as they are.

**The global admission lock is the right v1, and it has a cost worth stating.** Holding one host lock from the free-space sample through publication serializes every new on-demand clone on the machine. A four-member fan-out that opens twenty repositories becomes one clone at a time. After the store is warm, the second open of a repository is a local `--reference` clone and is cheap. The first open of each repository still does the network fetch, and it blocks unrelated projects' opens. That latency is the price of the cliff not happening again. A byte-reservation scheme that releases the lock during the network fetch needs a size estimate and a way to roll the reservation back on failure. Leave that out of this epic.

**Do not bulk-convert the existing 76 clones.** The child plan already refuses. Those trees include claimed, dirty, and unpushed checkouts. The sweeper deletes the clean idle ones. New opens borrow. Old opens die by the idle rule. A repair command that rewrites a live alternate under an agent is a second incident.

**Partial clone stays out.** The parent plan allowed `--filter=blob:none` as a complement. The child plan removed it. Agree with the child. `/sase_repo` promises the full tree and history, including offline `git log` after the open returns. A promisor remote fails that the moment GitHub is unreachable. Alternates to a local store keep the promise as long as the store is pinned.

**Hardlink pins stay.** Link count is a kernel refcount that still works when an inventory scan misses a borrower. Inventory remains the authority for "nobody references this" before deletion. Cross-device reservations cover the case hardlinks cannot. Replacing the pin with a registry file would make one missed scan delete objects a live agent is reading.

**Process: the recovery epic is the implementation vehicle.** `tailnet-3a.4.1.3` notes 1–3 and the land audit are enough. The described workspace diff pinned `8263c2a2` and never reached master. Salvage that diff only to reuse tests and call-site tracing, and retarget the pin at the identity repair. Reimplementing admission from the plan text is safer than resurrecting a tree that timed out mid-venv. Closing or relaunching the downstream phase beads to "start clean" throws away the agents that are already waiting on this commit.

## Requirement adjustments

These are changes to the approved plans, called out so a later agent does not treat them as already decided.

1. **Apollo floor becomes 20 GiB (`21474836480`), the sweeper pressure line.** Upstream default stays 0, so every other host is unchanged. The chezmoi key remains `workspace.repo_clone_min_free_bytes` in the Apollo machine overlay only. Phase 10 of the sharing plan, and the recovery plan's verification sentence that says "the Apollo-only 10 GiB floor," both change. 16 GiB (`clear_free`) is the fallback if a week of `df` shows Apollo often living between 16 and 20 GiB free in normal work. The incident morning at ~39 GB does not show that. Do not keep 10 GiB.
2. **Phase 8 depends on phases 4–6, not on phase 7.** Research, linked, and registered-project borrowing stays in the epic and uses the same store helper. It may land in parallel with GitHub sharing or after it. A slip in SDD dissociate must not block `gh:` opens.
3. **Store retirement requires disk pressure.** Keep the seven-day idle bar, the whole-store rule, the pin and inventory checks, and the "uncertain means hold" rule. Add one condition: the destination filesystem is under that host's `repo_clone_min_free_bytes` (when the floor is 0, do not reap on a timer at all). Do not delete a warm store on a healthy disk.

Everything else in the child plan stands: Rust policy, protected store path, role split, no lenders under `sase/repos`, no shallow clones, no worktrees, no bulk conversion, beads and plans left alone, sharing off as the kill switch while the floor stays on, and measurement in isolated homes rather than a replay of the 35 GB burst.

## Approaches that lose

Borrowing from the first workspace's `gh/` or `research` clone uses the existing alternate code and skips the store. The lender then sits under `sase/repos`, which is the directory the sweeper deletes. The next pressure run corrupts every remaining borrower.

Borrowing the hidden `~/.sase/projects/<key>/repos/research` clone avoids the sweeper and avoids a new directory. It also ties object lifetime to a working tree that machine jobs commit in and that maintenance is allowed to `git gc`. It is per project, so the same GitHub repository opened as `gh:` from another project is a second history. The store key (user, machine, provider, normalized host, owner, repo) unifies those opens. The hidden clone stays the machine write lane and stays an ineligible lender, which the Rust role list already says.

Filesystem reflinks or block dedup would collapse identical packs only until the next repack, and only on filesystems that support them. Apollo's disk-full failure is not a reason to depend on that.

Raising the sweeper cadence further, or only installing sweeper 1.3.0, shortens recovery after agents exit. `tailnet-3a.5` should still ship that timestamp fix. It does not stop four claimed members from writing 35 GB in ten minutes.

Resizing the DigitalOcean volume buys hours. The parent plan already set that aside. One fan-out of this shape fills the extra space on the next busy afternoon.

## Recommended solution

Implement `plan:202612/sase_on_demand_git_sharing.md` through the recovery epic `tailnet-3a.5`, with the three adjustments above. Do not relaunch `tailnet-3a.4.1`.

1. **Finish identity consumption.** Treat `de84c0a6` as the policy revision. Confirm that commit's exact-SHA CI, then ratchet `sase-core-revision.txt` to it or a descendant. Do not ratchet to `8263c2a2`.
2. **Land admission before any store code.** Add the thin adapter next to `src/sase/core/git_object_sharing.py` and `workspace.repo_clone_min_free_bytes` (nonnegative integer, default 0) in the default config, schema, and typed settings. Load it from machine and user layers so a project YAML file cannot lower the host floor. In `repo_handler_open.py`, `repo_open_external.py`, and `_linked_repo_workspaces.py`, sample `f_bavail * f_frsize` on the nearest existing ancestor and take the host admission lock before bootstrap, rename, provider I/O, or a replacement clone. Hold the lock through publication. Re-sample after waits and before each retry. A valid existing checkout, including a dirty one, reopens below the floor. Primary opens and automatic prep stay out of the lock. Refusal prints destination, available bytes, required bytes, and a remedy on stderr, exits non-zero, and writes nothing. Let the venv build finish under a monitor. This phase does not enable borrowing.
3. **Publish protected stores and wire GitHub first among the open paths.** Build `~/.sase/git-object-stores/v1` as the child plan's phase 4 describes: per-key lock, versioned manifest, bare repo seeded by fetch or by a local copy that does not inherit alternates, `git clone --reference` with `--no-local` for filesystem remotes, pin before the checkout is visible, fallback to a fresh standalone clone only after a new admission check. Then connect the sase-github source hook (phase 2's pure URL mapping, phase 8's registration). Research and linked borrowing follow on the same helper and do not gate the GitHub path.
4. **Repair and retention as specified, plus pressure.** Extend inventory and `sase workspace repair` so a missing store is visible and a borrower can dissociate when sharing is turned off. Reap a store only when it is idle at least seven days, unreferenced, and the filesystem is under the host floor.
5. **Apollo overlay after the pin is in the installed CLI.** Set only `workspace.repo_clone_min_free_bytes: 21474836480` in the Apollo chezmoi SASE config. Leave `share_git_objects` at its default true. Verify with `sase config layers` on Apollo and an unchanged default on other hosts. Prove refusal with an isolated high floor in a test home. Do not fill the real filesystem.
6. **Measure in isolated homes.** One cold open and one warm reopen, sharing off and sharing on, same commits, two concurrent workers, the 20 GiB floor present in both arms. Record worktree bytes, borrower Git bytes, and store bytes separately. Stop the standalone arm if its estimate would breach the floor. The December fan-out is context, not a replay.

When that measurement shows one protected history per GitHub identity and research checkouts that no longer each carry a full pack, `tailnet-2` can close. Until the measurement exists, leave `tailnet-2` ready.
