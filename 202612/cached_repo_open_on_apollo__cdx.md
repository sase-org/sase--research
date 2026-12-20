# Keeping Apollo usable during concurrent `sase repo open` calls

Independent design review for `sase.md#^cached-repo-open` · 2026-12-20 · cdx

**Finish clone admission now. Change the proposed cache before making workspaces depend on it.**
In a four-clone test on ext4, ordinary local Git clones from a private bare repository consumed
practically the same space as clones using persistent alternates. Removing the cache left every
hardlinked clone usable offline. Every alternate-based clone lost required objects. That
difference eliminates most of the proposed recovery and retention machinery on filesystems where
hardlinks work.

The task points to `tailnet-3a.4.1` and explicitly invites reconsideration. I reviewed the
[approved sharing plan](https://github.com/bbugyi200/tailnet--plans/blob/main/202612/sase_on_demand_git_sharing.md),
its
[incident analysis](https://github.com/bbugyi200/tailnet--plans/blob/main/202612/apollo_clone_fanout_disk_fix.md),
the
[recovery plan](https://github.com/bbugyi200/tailnet--plans/blob/main/202612/apollo_clone_admission_recovery.md),
and the implementation. This is a recommendation to revise the remaining scope. The existing
workflow still has owners.

## What is worth fixing

The parent audit reports a fall from 35.8 GB free to 0.18 GB in one hour. Four members each
opened 8–24 external repositories over approximately ten minutes. The four external trees
totaled 24.6 GB, plus about 6 GB of research checkouts. Concurrent builds and other writers also
moved the disk reading. The
[round 14 cleanup record](https://github.com/bbugyi200/tailnet/blob/ec4a5d9/apollo/disk-cleanup-2026-12-20.md)
puts the volume at 206.9 GB and shows three almost identical 1.47 GB research clones. Its 23
removals estimated 10.83 GB reclaimed while available space rose only 8.32 GB between the
initial and final readings. These numbers use decimal GB.

Three interventions act at different times.

| Intervention | What it buys | What escapes it |
| --- | --- | --- |
| The deployed [pressure sweep](https://github.com/bbugyi200/tailnet/blob/ec4a5d9/hosts/apollo/disk-sweep/README.md) | Below 20 GiB free, a released, eligible clone can go after both 15-minute idle checks and the next 10-minute tick. | Active, dirty, unpushed and ambiguous copies stay. The last-external-copy restore issue is tracked in `tailnet-3e`. |
| Admission before writing | Can stop the next expensive operation even when all workspaces are busy. | One newly admitted large clone, lazy downloads, builds and unrelated writers can cross the threshold. |
| Object reuse | Saves the duplicate part of history during the burst. | Each worktree, index, new local object, unique repository and any retained cache still costs space. |

**Do not promise 35 GB of savings.** The parent counted 76 GitHub clones of 39 repositories
across the host, 28.4 GB total and 19.3 GB in `.git`. If its 13.0 GB one-copy figure is Git data
on the same basis, that implies about 6.3 GB of potential savings, around 22% of total external
bytes. Treat that as a scenario until a per-repository, inode-deduplicated breakdown confirms
the denominator. The population differs from the four-member burst. A seven-day cache could keep
many gigabytes of one-off repositories alive after the sweeper removes their checkouts.

I measured the checkout created for this report on Athena at `fadcee78`, before writing. One
allocated-block traversal counted 681,349,120 bytes in `.git/objects`, 1,486,848 in other Git
storage and 793,190,400 in working files and directories. No regular object file had multiple
links. Four identical copies would take 5.904 GB. Counting the objects once gives about 3.860
GB, a **2.044 GB saving (34.6%)** before seed overhead and excluding the existing primary in
both arms. Each additional member still costs about 795 MB. These are projections from one
checkout, not an Apollo benchmark.

## What has actually landed

I checked these revisions and the recovery beads on December 20 around 20:02 UTC.

- **Rust and plugin work are reusable.**
  [sase-core `8263c2a2`](https://github.com/sase-org/sase-core/tree/8263c2a2/crates/sase_core/src/git_object_sharing)
  adds policy wire v1 for admission, lenders, identity and retirement alongside the existing
  sharing planner.
  [sase-github `006c810`](https://github.com/sase-org/sase-github/blob/006c810/src/sase_github/workspace_plugin.py#L67-L88)
  adds an optional pure source hook, present at `412a3b8` (0.2.26). It supplies the effective
  host, name, owner, canonical name, SSH then HTTPS URLs and timeout. The old clone hook still
  works.
- **Host integration is missing at SASE `76a9dce932`.** Its CI pin is `50ef7144`, there is no
  clone floor or host consumer of the new hook, and `workspace.share_git_objects` currently
  describes numbered primary workspaces. The installed Athena CLI loaded core `8263c2a2`, while
  the workspace virtual environment lacked `decide_clone_admission`. I called the installed
  binding directly with synthetic observations. It admitted reuse at zero available and a new
  write at exactly 10 GiB, refused one byte below, and refused a missing reading. That proves
  the decision function only. Verify pin ancestry, the rebuilt wheel and actual CLI behavior
  separately.
- **Recovery is already assigned.** `tailnet-3a.4.1.1` and `.2` closed. The original `.3`
  recorded a build timeout and no commit. `tailnet-3a.5.1` reported local identity fixes and
  tests while publication verification was pending. `.5.2` owns admission recovery and `.5.3`
  owns verification and release of the waiting chain. The recovery plan reports nine waiting
  agents including the land agent. Recheck those beads and published revisions before
  implementation. Do not relaunch the whole epic or start a competing admission implementation.
  Agree on any revised scope with the existing owners before releasing store work. Keep
  `tailnet-3c` as the later measurement of old clones.

## Where to intervene in SASE

All host paths below are relative to
[SASE `76a9dce932`](https://github.com/sase-org/sase/tree/76a9dce932/src/sase). The distinction
between a local path clone and a remote clone changes the expected return on this work.

| Path | Current behavior and implementation consequence |
| --- | --- |
| `main/repo_handler_open.py:58–190`, `main/workspace_handler_list.py:339–378` | Inventory, alias and registered-project resolution can redirect an apparent GitHub request to a linked checkout. A remote-backed sidecar can bootstrap its primary before resolving the numbered destination. Plan writes after resolution and before this bootstrap. Pass the real host workspace, role and auto-clone status through the entire operation. |
| `_linked_repo_workspaces.py:254–286,349–515`, `sdd/_store_clone_remote.py:274–281` | Remote-identified research goes through the SDD transaction. A matching primary supplies `--reference-if-able` followed by `--dissociate`, so the checkout ends up paying for history. Keep that behavior for other SDD callers. The separate local-primary helper already runs a path clone. Cover `main/repo_handler_path.py:80–100,156–157` for eligible `repo path --ensure` calls too. |
| `workspace_provider/_utils_checkout_clone.py:219–314`, `main/repo_open_external.py:352–366` | Linked and registered sources use ordinary local Git clones, rewrite origin and fetch. The literal `2` requests cloning from a helper. It carries no evidence of host eligibility. Locally I found 6,946,816 of 6,950,912 regular object-file bytes in linked sase-github and 4,800,512 of 5,320,704 in registered tailnet already multiply linked. Link counts prove shared inodes, not who owns the other names. Measure exclusive bytes on Apollo before changing either path. |
| `main/repo_open_external.py:75–130,318–463` | Host preparation precedes materialization. Retain `_atomic_external_clone`, validate the winner, and add a destination lock for same-target races. Hook up the optional source through `workspace_provider/_hookspec.py`, `_plugin_manager.py`, `_registry.py` and exports. Older plugins and other schemes keep their guarded clone path. |

**Fix reuse classification first.** In a temporary parent Git repository I passed an empty child
directory to both `main/repo_handler_common.py:617` and `main/repo_open_external.py:448`. Both
`_is_valid_git_repo` predicates returned true. The existing bounded
`_git_worktree.is_worktree_root` returned false. Use bounded root, containment, expected
identity and local object checks at reuse, staging and concurrent-winner boundaries. Preserve
mismatched or broken occupants. An empty child inside the host cannot count as a successful
reopen or bypass admission.

Two other exceptions matter. The CLI help promises no synchronization on reopen, but
`refresh_clean_linked_checkout` can fetch and fast-forward a clean configured checkout. Also,
`main/_repo_open_external_sdd.py` can provision missing plans even on an existing registered
checkout. Separate cheap reuse from optional writes. Preserve the clean refresh policy where
applicable and skip optional growth below the floor with a warning. If missing plans cannot be
admitted, use the existing best-effort plans warning. Do not change how stand-alone plans opens
work. Keep valid dirty contents, the path-only stdout contract, markers and one audit event per
successful open.

## Experiment with four simultaneous checkouts

I used disposable fixtures on Athena, Linux ext4, Git 2.47.3, no system or user Git config. Each
synthetic bare source had 17 commits replacing one binary file, the first 16 with distinct
deterministic 1 MiB payloads (Python `Random(123).randbytes`), plus a second branch and a tag.
The final file was either 4 KiB or 16 MiB. I used a `file://` remote for transport, built one
cold `--bare --no-local` seed for each seeded arm, then ran four concurrent Git clones. The
reference arms added `--no-local --reference <seed>` to the real-origin clone, plus
`--dissociate` in one arm. The hardlink arm checked the remote advertisement per clone, ran
`git clone --local --no-checkout` from the seed path, restored the real origin and checked out
the default branch. Totals include seed, private metadata, directories and worktrees, exclude
the independent source and count `st_blocks × 512` once per device/inode. The dissociation arm
includes its seed to make storage visible.

| Mode | Small tip, bytes | Large tip, bytes | Distinct pack inodes per run | Checkouts passing connectivity after seed removal |
| --- | ---: | ---: | ---: | ---: |
| Ordinary transport clone | 67,981,312 | 202,182,656 | 4 | 4/4, no seed |
| Real origin with reference and dissociation | 84,946,944 | 235,925,504 | 5 | 4/4 |
| Real origin with persistent reference | 17,707,008 | 101,576,704 | 1 | 0/4 |
| Local hardlink clone with restored origin | 17,690,624 | 101,560,320 | 1 | 4/4 |

The hardlink arm saved 74.0% and 49.8% against the plain transport arm. Adding the fourth
checkout cost 188,416 and 16,961,536 bytes respectively. I compared refs and origins, verified
distinct index and worktree inodes, staged an edit in one clone, checked another stayed clean
and ran `git fsck --connectivity-only` before and after cache deletion. All hardlinked survivors
still passed after removing one checkout. Deleting an actively used alternate is a deliberate
failure injection. Correctly implemented pins would prevent planned eviction in that case. The
test quantifies the consequence if those protections ever fail. These are Git experiments, with
no SASE locks, GitHub latency or production load.

A second test changed the remote default, deleted the old branch and tag, force-moved a second
branch and added a new tag. An [atomic fetch](https://git-scm.com/docs/git-fetch) with explicit
forced heads and tags plus pruning left the bare symbolic HEAD stale until I updated it
separately. Even after refs matched a fresh clone, the new local clone could read the dropped
commit by object ID. The fresh remote control could not. Rebuilding a bare generation with the
old one as a temporary reference and `--dissociate` matched the control, omitted that commit in
this test and preserved the old checkout offline. Both generations then occupied distinct packs.
This is why a matching ref list alone cannot sanitize a store that accumulates history
indefinitely.

[Git's clone documentation](https://git-scm.com/docs/git-clone) explains the trade. Local
cloning can hardlink object files. `--shared` and `--reference` use an alternate object
directory whose contents must stay available. Dissociation copies borrowed objects. Local
cloning also races concurrent source modification, so lock the seed during cloning. Hardlinks
survive [unlinking another name](https://man7.org/linux/man-pages/man2/unlink.2.html), but share
the same inode. In-place corruption can still affect every copy. Require one trusted user and
access scope, treat object files as immutable and never give the cache path to a tool as a
writable checkout.

## Changes I would make to the approved requirements

### 1. Deliver the free-space check independently

Keep the approved `workspace.repo_clone_min_free_bytes` default of zero, nonnegative integer
validation, machine/user configuration independent of project overrides, and Apollo-only value
10,737,418,240. Move its verified deployment ahead of the cache rollout. Use
`decisions:rust-core-required` for admission, identity, cache eligibility and retirement
decisions. Python observes filesystems, takes locks, calls Git and plugins and renders errors.
Preserve schema 3 for existing managed alternates, and add a distinct versioned decision for
independent local clones. No Python fallback or reinterpretation of a borrower decision.

For a positive floor take a bounded host admission lock outside workspaces. Resolve destinations
without materializing them. Recheck existing occupants under lock, then probe the nearest
existing ancestors of **all** actual writes, including host bootstrap, research primary, cache,
staging and replacement. Use `f_bavail × f_frsize` and fail closed on unknown. Maintain
admission → destination → cache identity → network permit order through publication. Pass one
context down, recheck after waits, before each retry, before a preservation move and before
checkout expansion. The existing `sdd/_store_clone_admission.py` limits network concurrency and
can proceed without its permit directory. It cannot enforce the disk rule. At zero skip the disk
probes and global serialization, retain destination and cache locks.

Separate the success paths for an already valid checkout and a new write. On refusal return
nonzero with an actionable stderr message, empty stdout, no success markers, no success audit
entry and no half-published destination. Keep prior data intact. An old provider can hide two
transport attempts behind one call. Enforce the gate around the entire opaque operation and
state that per-attempt inspection requires provider cooperation.

**Strengthen the space requirement where the cost is known.** At 10.1 GiB free a new 795 MB
worktree can leave Apollo below 10 GiB. Keep the existing threshold for unknown cold transfers
and label it a start check. For cache hits and replacement, separately budget expected
incremental checkout, private metadata, temporary pack and other known growth per device above
the floor. Use prior allocated measurements or tree sizes with a measured margin. Do not
subtract shared packs twice. Unknown transfers and content filters remain risks. A guaranteed
reserve would require storage isolation or quotas. Start with serialization and record queue
time before considering concurrent reservations.

### 2. Cache a verified snapshot for remote opens

Change the target from one permanent history per repository to **one physical history pack set
per unchanged, authorized snapshot on a compatible filesystem**. Limit the first pilot to new
GitHub and remote-backed research opens in real host workspaces above 1, with sharing enabled.
Keep ordinary local linked and registered clones. Reject inherited alternates from an unsafe
local source or use a separately admitted standalone transport. Preserve automatic clones,
primary lifecycle, hidden machine stores, beads, plans, full history and existing checkout
paths. Keep `decisions:machine-link-writes-off-primary` and `decisions:host-owned-completion`
intact.

1. **Resolve and authorize.** Use the validated provider mapping and SDD transport rules. Keep
   SSH then HTTPS for GitHub, SSH/local only for SDD. Scope the private cache by effective user,
   machine, provider, host and port, owner, repo and verified access context. The current source
   hook has no account field. Share across projects only when that context is proven equivalent.
   Otherwise isolate by trusted profile or bypass caching. Check effective
   [Git URL rewrites](https://git-scm.com/docs/git-config), reject unsafe components and
   ambiguous URLs, and never store credentials. The identity recovery in `.5.1` is a
   prerequisite. The key must include a stable, nonsecret scope identifier or use physically
   separate roots. A change of enterprise host can collide at the current `gh/owner/repo`
   destination even if cache keys differ. Preserve and report that occupant.
2. **Verify every new open against the real remote.** Under the per-identity lock compare the
   canonical [`git ls-remote --symref`](https://git-scm.com/docs/git-ls-remote) advertisement
   for HEAD, all heads and all tags, including peeled tags, to a validated seed. HEAD alone
   misses branch and tag changes. Preserve bounded authentication, deadlines and retry
   telemetry. Never serve stale data on denied access, timeout or ambiguous transport. A valid
   existing checkout needs no cache lookup.
3. **Build on miss or drift.** Create an owned private sibling with
   `git clone --bare --no-local` from the real source, optionally using an origin-matched
   trusted reference with dissociation once per seed. Compare the resulting advertisement and
   default branch, verify full connectivity, reject shallow, promisor, alternate, redirected or
   foreign stores. Retry a moving remote only within budget. Handle unusual detached or unborn
   defaults through the existing guarded direct path. Publish a validated generation atomically
   under a versioned root separate from any stores used by persistent borrowers. Keep one
   current generation per identity, invalidate or replace on drift and never edit the published
   seed in place. Frequent ref changes can erase the benefit. Measure them.
4. **Create a private checkout.** Confirm same filesystem and a working link operation. Run
   explicit `git clone --local --no-checkout <seed-path> <owned-stage>`, set the successful real
   origin before any worktree filters run, then populate the default branch only in that fresh
   stage. Verify the tracking branch, all expected refs, root, origin, no alternates, shared
   pack inodes and connectivity before rename. Keep `sdd/_store_clone_transaction.py` and the
   external publication boundary, existing excludes, cutover protections and finalizer evidence.
   A failed link or unsupported filesystem gets a fresh admission check for an ordinary
   standalone clone. Never silently copy a full pack on a presumed cheap hit. Refusal, failed
   authorization, malformed identity or a broken occupant cannot take that fallback.

### 3. Bound idle storage and remove new lifetime dependencies

Replace the proposed seven-day minimum with a byte budget and short reuse window. For the pilot,
try one hour after use with earlier eviction under pressure. Size the cap from actual
repeated-repo bytes and safe headroom. Count retained bytes after all workspaces are swept. A
cold one-off open should revert to an ordinary clone if the cache cannot fit. Use a private,
owned, non-symlink root such as `sase_home()/git-clone-seeds/v1`, with locks outside evictable
directories and a validated identity manifest. Keep a separate format and path from
`git-object-stores/v1`. Under the key lock revalidate identity, generation, last use,
containment and owner before retiring by rename. Remove only verified owned data. Give
`sase disk list` and `disk reap` read-only preview, skip reasons and a host-wide owner. Preserve
project filters and leave the Apollo sweeper's safety checks alone.

A persistent alternate can reuse old objects across frequent tip changes and filesystems where
local hardlinks fail. That advantage comes with a dependency on every lender remaining intact.
[Git garbage collection](https://git-scm.com/docs/git-gc) can remove unreachable objects, and a
link to a store pin file does not retain individual objects after a force push. The proposed pin
links, cross-device reservations, host-wide borrower census, nested dissociation and seven-day
holds protect long-lived alternates. **Defer them only for the independent-cache design.** All
published clones must pass with the cache absent. If persistent borrowers have already shipped,
retain their protections, separate namespaces, repair and rollback until the last is verified
independent. Never apply cache eviction to a lender. Keep existing primary sharing unchanged.
Give the pilot a separate machine opt-in, default off, with `share_git_objects: false` always
vetoing it. Using the current default-true setting alone would silently expand scope on every
host. Roll back by disabling only the pilot and retaining the floor.

Measure three different things. `core/disk_footprint_utils.py` runs `du` per root, so summing
roots can double-count shared files. `workspace_provider/_git_objects_git.py:140–175` excludes
multiply linked files for compact estimates, which would miss shared bytes in a global total.
Apollo's `_execute_sidecar` reports the unit size before removal. Report total physical
allocation once per device/inode, exclusive reclaimable blocks only when all names are in the
deletion set, and observed filesystem availability separately. Removing the seed can free almost
nothing while four clones hold its packs.

## Rollout and evidence required

1. **Verify recovered admission first.** Test zero, equal, one byte below, malformed settings,
   failed probes, split filesystems, redirects, new or missing primary, dirty reuse, nested
   plans, cutover and two processes competing for the final slot. Assert no writes or success
   records on refusal. Exercise a high artificial floor in isolated configuration. Verify the
   exact published core pin, loaded binding, host gate and Apollo overlay before relying on the
   check.
2. **Test the cache against a plain clone.** Run concurrent CLI opens with one and many
   destinations across projects. Include cold, warm new checkout, unchanged reopen, rapid
   changes, tag deletion, forced updates, switched default, revoked credentials, old plugin,
   cross-device link failure, interruption around each publication, concurrent eviction and
   changed occupants. Confirm separate refs, indexes, writes and markers. Remove the disposable
   seed, then verify offline reads of historical blobs and full `git fsck` in fixtures.
   [Connectivity-only checks skip blob contents](https://git-scm.com/docs/git-fsck). Check that
   cache failure never changes an existing checkout or forces a cleanup of user work.
3. **Run the approved bounded Apollo comparison.** Match revisions, real installed versions,
   input set, two concurrent workers and floor across sharing off/on in isolated homes. Include
   a repeated history-heavy external, a one-off external and research. Verify filesystem support
   first. Record minimum free bytes, incremental physical bytes per member, peak staging, idle
   retained bytes, transferred bytes, lock wait and elapsed time. Repeat with ref churn. Use
   normal teardown. Avoid replaying the incident. A pass needs full offline independence, one
   pack set at unchanged refs, no new inventory issues and lower total peak after charging the
   seed. A few fast cache hits cannot justify higher steady disk pressure.

If the worktree dominates, an explicit writer-only
[sparse checkout](https://git-scm.com/docs/git-sparse-checkout) of the requested research month
deserves a separate trial. The month directory here occupied 125 MB against 793 MB of working
files, before root files. First verify artifact resolution, staging, hooks and finalization with
omitted directories. Keep ordinary repo opens complete. Shallow or partial clones weaken offline
guarantees. Git worktrees share repository state and Apollo's current sidecar guard skips them.

## Recommended solution

**Ship the Apollo admission guard through the existing recovery chain. Pilot disposable bare
snapshots with same-filesystem Git hardlinks for GitHub and research.** Keep independent full
checkouts, verify the real remote on every new materialization and fall back to an admitted
standalone clone on unsupported storage. Leave already-efficient local clones alone. Approve a
broader persistent-alternate service only if Apollo measurements show substantial duplicate
bytes that this approach cannot remove and the gain warrants the ongoing recovery obligations.
If the pilot fails, retain admission and the pressure sweep while addressing the measured source
of growth.
