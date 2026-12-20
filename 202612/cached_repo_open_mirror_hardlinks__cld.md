# Cached repo opens: finishing `tailnet-3a.4.1` with a disposable mirror and hardlinked clones

- **Bob task:** `sase#^cached-repo-open`. "Finish work started by the tailnet-3a.4.1 epic
  bead! Think hard about whether this work is justified and/or can be improved."
- **Researcher:** cld (one of four independent swarm members)
- **Date:** 2026-12-20. Measurements were taken around 19:45–20:05 UTC.
- **Governing plans:** `plan:202612/sase_on_demand_git_sharing.md` (the 11-phase epic
  `tailnet-3a.4.1`), its parent `plan:202612/apollo_clone_fanout_disk_fix.md`, and the
  recovery epic `plan:202612/apollo_clone_admission_recovery.md` (`tailnet-3a.5`).
- **Decisions consulted:** `decisions:rust-core-required`,
  `decisions:machine-link-writes-off-primary`, `decisions:corpus-before-mechanism` (in
  spirit). No accepted decision governs Git object sharing for on-demand clones.

## TL;DR

1. **The goal is justified. Most of the remaining design is not.** A free-space floor
   for new on-demand clones is cheap and stops the failure that actually hurt: a full
   root disk on Apollo. Sharing history across workspaces is also worth doing, but only
   for two clone paths. The plan's mechanism for it (Git *alternates* into protected
   bare stores) creates a live dependency between every borrower and its store. Phases
   .4 (pins and reservations), .5 (borrower repair and dissociation) and .6 (retention
   gated on a host-wide borrower inventory) exist only to manage that dependency.
2. **Hardlinks deliver the same savings with no dependency.** A plain
   `git clone <local path>` hardlinks immutable pack files by default. Each workspace
   clone stays a fully standalone repository. Deleting the shared copy never breaks a
   clone. In an offline experiment, three clones plus a bare mirror used 14.8 MB on
   disk, against about 31 MB for three standalone clones. After the mirror was deleted
   every clone still passed `git fsck`. An alternates borrower broke the moment its
   store was deleted.
3. **Two of the four clone paths the plan targets already share bytes.** Linked-repo
   and registered-project clones are local-path clones, so Git already hardlinks them.
   On Athena the linked `sase-core` pack files have link counts of 27–29. On Apollo the
   3.26 GB pack of `external/projects/sase` has link count 2. The real full-copy
   duplication comes from **`gh:` external clones** (network clones) and the **research
   sidecar** (`--reference-if-able … --dissociate`, link count 1, about 680 MB per sase
   workspace). Most of phase .7 is redundant.
4. **The epic's runners are gone, so this is the cheapest moment to re-plan.** The eight
   WAITING phase agents and the land agent of `tailnet-3a.4.1` were killed from the ACE
   TUI at 14:44 EST. Their `.sase_user_kill_pending` markers say `already_stopped`.
   Phases .3–.11 are still IN_PROGRESS with no owner. The recovery epic `tailnet-3a.5`
   (phase .3 in particular) still assumes those waiters exist.
5. **Recommendation.** Keep the landed Rust admission and identity code and the
   sase-github source hook. Let `tailnet-3a.5.1` (identity) and `tailnet-3a.5.2` (floor)
   finish, preferably with a simpler lock. Then replace phases .4–.8 with a smaller plan:
   a **disposable per-host bare mirror cache** that `gh:` opens and research-sidecar
   materialization **hardlink-clone** from, plus trivial cache eviction. Keep a slimmed
   Apollo rollout and matched measurement (.10/.11). Treat a read-only shared snapshot
   mode as a later, measurement-gated option.

## 1. What "finish tailnet-3a.4.1" means right now

| Item | State (2026-12-20 ~20:00 UTC) |
| --- | --- |
| `.1` policy (sase-core `8263c2a2`) | CLOSED. About 2,100 added lines: `admission.rs` (227), `identity.rs`, `lender.rs` (529), `retirement.rs` (213), `policy_wire.rs`, PyO3 bindings. No SASE caller yet. |
| `.2` transport (sase-github `006c810`) | CLOSED. Optional pure `ws_external_git_source(scheme, ref)` returns the canonical name, host/owner/name, SSH-then-HTTPS URLs and the timeout. SASE does not register the hookspec yet. |
| `.3` admission | IN_PROGRESS, never committed. The `install-venv` build timed out and the agent failed (note #3, "NO COMMIT"). SASE master `76a9dce932` has no `clone_admission.py` and no `workspace.repo_clone_min_free_bytes`. |
| `.4`–`.11` | IN_PROGRESS beads with **no live agents**. All were killed at 14:44 EST (ACE TUI kill markers). `sase bead work tailnet-3a.4.1 -Y` then failed because monitor `3t3gwb6mswfq` has no confirmed proc owner. That failure is tracked separately by Bob task `^sase-bead-work-failure`. |
| `tailnet-3a.5.1` identity repair | Landed as sase-core `de84c0a6`. Its monitor is watching exact-SHA CI. |
| `tailnet-3a.5.2` admission recovery | WAITING on `.5.1`. Plans to implement section 3 of the sharing plan in full, including the host-wide admission lock. |
| `tailnet-3a.5.3` "release blocked sharing workers" | WAITING. **Its premise is stale**: there are no blocked workers to release. As written it will wait on `tailnet-3a.4.1` until its bead-wait timeout. |
| `tailnet-2`, `tailnet-3c`, `tailnet-3e` | `tailnet-2` (the original feature, +6) and `tailnet-3c` (measure surviving standalone history) are READY and wait on this work. `tailnet-3e` (the sweeper restores the last external copy) is a related READY bug. |

"Finishing" the epic as written means landing seven more medium phases: stores, repair,
retention, primaries, github, proof and Apollo work. All of that is safety-critical code
around a new alternates dependency. One phase of this epic already stalled on a build
timeout, and the whole chain has been killed once.

## 2. Measured evidence

### 2.1 Apollo now (read-only; ext4 `/dev/vda1`, 207 GB, 25.5 GB available)

| On-demand clone kind | Count | Size | Sharing today |
| --- | --- | --- | --- |
| `external/gh/*/*` | 37 (about 35 distinct repos) | 11.98 GB total, 7.96 GB `.git` | **None** (network clone) |
| `external/projects/*` | 3 | `sase` 3.91 GB per `du`; its 3.26 GB pack has **nlink=2** | **Hardlinked** to the primary by Git's local clone |
| `linked/*` | 14 | about 35 MB each for `sase-core` | Hardlinked or small |
| `research` | 1 (job #10) | 87 MB | Full copy (`--dissociate`) |

Sample duplicate: `paperclipai/paperclip`, two copies, each about 1.0 GB, of which
657–674 MB is `.git` (67%) and about 330 MB is the worktree.

The sweeper has already reaped most duplicates, so steady-state duplication on Apollo
is low right now. The pain is **burst** duplication during fan-outs. The plan's incident
audit recorded 76 `gh:` clones of 39 repos totaling 28.4 GB, of which 19.3 GB was
`.git`; one copy of each repo would be 13.0 GB.

### 2.2 Athena (this host; ext4, 328 GB free)

- The linked `sase-core` pack files in `sase_17` have **nlink 27–29**, so they are
  shared across about 28 workspaces already.
- `sase_17/sase/repos/research/.git` is 652 MB. Its single 680 MB pack has **nlink 1**,
  a private copy produced by `--dissociate`. Eight research clones on Athena hold
  3.87 GB of `.git`.
- 21 `gh:` externals hold 3.19 GB of `.git`.

### 2.3 What the incident would have cost under each design (estimate)

This estimate uses the plan's incident numbers and the observed ratio of 68% `.git` to
32% worktree.

| Design | Approx. bytes for the 76-clone fan-out | Saving |
| --- | --- | --- |
| Today (standalone network clones) | 28.4 GB | — |
| Plan: alternates into protected stores | ≈ 8.8 GB shared `.git` + 9.1 GB worktrees ≈ **17.9 GB** | ≈ 10.5 GB (37%) |
| **Recommended: hardlink clones from a mirror** | ≈ **17.9 GB**, the same at creation time | ≈ 10.5 GB (37%) |
| Read-only shared snapshot (one worktree per repo) | ≈ 13.0 GB | ≈ 15.4 GB (54%) |
| Admission floor alone | Stops writes at 10 GiB free; disk never fills | Not a saving, a guard |

**Alternates and hardlinks save the same bytes when a clone is created.** They differ in
what happens afterward. An alternates borrower keeps sharing when the store refetches,
but it breaks if the store loses objects. A hardlink clone can never break, but sharing
can drift when the mirror repacks. On-demand clones live for minutes to days (15 minutes
idle under pressure, 6 hours normally), so drift is bounded by clone lifetime.

### 2.4 Offline experiment (Athena, `/tmp`, local `file://` remote)

The script lives at `/tmp/cld-cro-scripts/exp.sh`. It creates a 40-commit repo with
random blobs, a bare mirror with explicit `heads`/`tags` refspecs and `gc.auto=0`, and
three workspace clones made with `git clone <mirror path>`, `remote set-url` to the real
remote, `fetch --prune` and `remote set-head --auto`.

| Check | Result |
| --- | --- |
| Mirror pack size | 8.24 MB |
| Pack link count in a clone | **4** (mirror + 3 clones); no `objects/info/alternates` |
| Per-directory `du` of one clone | 10.4 MB (overcounts shared inodes) |
| Inode-aware `du` of mirror + 3 clones | **14.8 MB** (≈ 31 MB if standalone) |
| Clone origin and remote-tracking refs | Real remote URL; `origin/HEAD -> origin/main`, `origin/main` |
| Remote advances, clone fetches | New commit visible; only a small new pack is added |
| **`rm -rf` mirror** | All 3 clones pass `git fsck --connectivity-only`; full 40-commit history offline |
| Contrast: `git clone --reference store` then `rm -rf store` | **Borrower fails fsck** (expected) |

## 3. Critique of the plan

### 3.1 What is right and should be kept

- **The free-space floor (section 3).** This is the only change that prevents the
  original failure mode: one fan-out wrote about 35 GB in ten minutes while its
  workspaces were claimed. No sharing design and no sweeper speed-up can guarantee that.
  The floor defaults to 0, is set only in Apollo's machine overlay, and the Rust
  decision has already landed. Keep it.
- **The identity and keying rules (section 1, plus the `tailnet-3a.5.1` repair).**
  Scoping a shared copy by user, host, provider, normalized remote host, owner and repo,
  never by basename, credential-bearing URL or workspace number, is the right rule for
  any shared cache.
- **The source hook in sase-github (section 2).** A mirror cache needs the provider's
  ordered transports and timeout without performing a clone.
- **Preserving `sase repo open` semantics.** The plan keeps full offline history, no
  partial or shallow clones, independent refs and index, the same CLI grammar and the
  same stdout contract. Those are the right constraints. Research agents rely on
  `git log -S`, blame and old revisions offline.
- **No live bulk conversion; measure first (`tailnet-3c`).**

### 3.2 What I would change

1. **The sharing mechanism makes the design about four times larger than it needs to
   be.** With `--reference` or alternates, every borrower depends on its store's
   objects, so the plan must:
   - protect the store before publishing a borrower, with hardlinked pin files or
     store-side reservations, crash recovery and handling for simultaneous winners
     (phase .4);
   - detect, repair and dissociate broken borrowers across every nested repo of every
     registered host checkout (phase .5);
   - forbid retiring a store until a fresh host-wide borrower inventory, pin link
     counts, reservations and seven idle days all agree (phase .6);
   - coordinate the external tailnet sweeper's inventory contract with nested borrowers
     (`tailnet-3e`'s "coordinate with … nested borrower recovery and retention").

   With hardlinked clones none of that state exists. A clone is an ordinary standalone
   repository, so the shared copy is a **cache**: you can delete it at any time, under
   pressure, by any reaper, with no inventory. This is a well-trodden pattern. Cargo
   keeps bare repositories in `~/.cargo/git/db` and hard-linked checkouts beside them.
   Chromium's depot_tools `git cache`, which uses `--shared`/alternates, is a cautionary
   example: its checkouts point into the cache's object directory, and corrupt or
   misplaced caches are a recurring recovery topic.
2. **Phase .7 mostly solves a problem that does not exist.** Linked-repo and
   registered-project clones come from `ensure_git_clone_at(primary, …)`, which runs
   `git clone <local path>` and therefore hardlinks (measured nlink 2 and 27–29). The
   "3.85 GB per copy" figure for `external/projects/sase` in earlier rounds was almost
   certainly a per-directory `du` that counted the shared inode again. Only the research
   sidecar, which uses `--dissociate`, pays a real full copy. Fix that one call path and
   drop the rest of .7, including the lender-eligibility machinery in `lender.rs`.
3. **The admission lock is heavier than its benefit.** Section 3 serializes *every* new
   on-demand write on the host while a positive floor is set. It holds a lock through
   publication, re-samples under the lock and imposes a four-level lock order
   (admission → destination → store key → network permit). The plan itself concedes
   that "a single clone of unknown size or an unrelated writer can still cross it." With
   a mirror cache, the only large write is a cold mirror fetch. It is already serialized
   per key, and it can share the existing bounded hosted-remote permit pattern
   (`sdd/_store_clone_admission.py`, default concurrency 1). A per-clone checkout only
   writes a worktree. An unlocked floor check before each cold fetch and each checkout
   bounds the overshoot to the in-flight cold fetches. That is good enough on a host
   with a 6 GiB critical line under a 10 GiB floor.
4. **The epic is too long for its failure rate.** Eleven phases, each `medium`, mostly
   serial (eight waves), and each touching safety-critical clone code. The chain has
   already lost a phase to a build timeout and been killed once. A three-phase SASE
   change plus rollout is easier to land and to review.
5. **The cost and benefit case deserves one honest line.** Apollo is a 207 GB ext4
   droplet disk. A DigitalOcean volume costs $0.10/GiB-month ($10/month per 100 GiB).
   Extra disk does not replace the floor, because a big enough fan-out fills any disk,
   but it makes the remaining sharing work an optimization rather than an emergency. The
   parent plan put resizing out of scope, and Bryan can still choose it separately. One
   caveat: if workspaces moved to a separate volume, the mirror cache must live on that
   same volume or hardlinks fall back to copies.

### 3.3 Is it a good idea overall?

Yes, in reduced form. Sharing `gh:` history across workspaces pays off in three ways:

- **Bursts:** fan-out members open the same repos at once.
- **Speed:** a warm open becomes an incremental fetch into the mirror plus a local
  hardlink clone, instead of a full GitHub download per workspace.
- **Repeats across days:** daily research runs reopen the same repos.

The alternates-based protected-store design does not pay off. For clones that live
hours, it buys essentially nothing over hardlinks and costs four phases of lifecycle
machinery.

## 4. Alternatives considered

| Option | Saves `.git` dup | Saves worktree dup | Lifecycle coupling | Complexity | Verdict |
| --- | --- | --- | --- | --- | --- |
| Sweeper only (1.3.0 fast reap) | No | No | None | Done | Necessary, not sufficient |
| Bigger disk / DO volume | No | No | None | Ops only | Complementary; Bryan's call |
| Floor only | No | No | None | Small | **Do it** (in flight) |
| Alternates + protected stores (current plan) | Yes | No | **Borrower → store** | Very high (pins, reservations, repair, inventory-gated retirement) | Replace |
| **Hardlink clones from a host bare mirror** | Yes (at creation; bounded drift) | No | **None** | Low–medium | **Recommend** |
| Read-only shared snapshot (`open --read-only`) | Yes | **Yes** | Readers → snapshot | Medium (new mode, staleness, obligations) | Later, if `tailnet-3c` justifies it |
| `git worktree` from a host repo | Yes | No | Shared refs and worktree admin | Medium; breaks ref isolation | Reject (plan agrees) |
| Partial or shallow clones (`--filter=blob:none`) | Yes | No | Network on `log -p`, blame | Low | Reject: breaks the offline full-history promise (plan agrees) |
| Reflink copies | Yes | Yes | None | Low | Not available on ext4 (both hosts) |

## 5. Requirement adjustments (explicitly proposed changes to the approved plan)

> Each adjustment below changes the approved plan text. They are proposals for Bryan to
> accept or reject.

- **ADJ-1, the sharing mechanism.** Replace "`git clone --reference <bare-store>` plus
  pins and reservations" with "`git clone <local mirror path>` (hardlinks), then
  `remote set-url origin <transport URL>`". Workspace clones are standalone
  repositories. The guarantee "adding a member adds no second history pack" holds at
  creation time. It may weaken after a mirror repack until older clones are reaped.
- **ADJ-2, drop phase .5** (nested borrower repair and dissociation for new shared
  clones). No borrowers exist. The existing `workspace repair` for numbered primary
  borrowers (`workspace.share_git_objects`) is unchanged.
- **ADJ-3, replace phase .6.** Swap the inventory-gated, seven-day, pin-verified store
  retirement for cache eviction. Evict an idle mirror (default 7 days, LRU) or evict
  under disk pressure. Hold the per-key lock while deleting. Report *exclusive* bytes
  (files with `st_nlink == 1`). No borrower inventory is needed.
- **ADJ-4, shrink phase .7 to the research sidecar only.** Linked and registered-project
  clones already hardlink. Drop lender eligibility and `sase/repos` lender rules.
- **ADJ-5, simplify admission.** Check the floor with the landed
  `decide_clone_admission` before each cold mirror fetch and before each checkout.
  Bound concurrent cold fetches with a host permit, reusing the SDD permit pattern.
  Drop the host-wide lock held through publication and the four-level lock order. If
  `tailnet-3a.5.2` is already mid-implementation, accepting the heavier lock is
  tolerable; it is slower, not unsafe.
- **ADJ-6, mirror refspecs.** Use a bare clone with explicit
  `+refs/heads/*:refs/heads/*` and `+refs/tags/*:refs/tags/*` plus `--prune`. Never use
  `--mirror`, which on GitHub also fetches `refs/pull/*`. Set `gc.auto=0` and
  `maintenance.auto=false` on the mirror. Repack it only with `git repack --geometric=2`,
  which leaves the large packs untouched, so existing clones stay hardlinked. Refresh
  the mirror's HEAD from `ls-remote --symref` so default-branch changes propagate.
- **ADJ-7, same-device rule.** The mirror root must sit on the same filesystem as the
  workspaces (true on Athena and Apollo today). On another device Git silently copies.
  Detect that and report it once rather than failing.
- **ADJ-8, inode-aware accounting everywhere.** Re-read the `tailnet-2` evidence with
  this in mind. The plan's section 11 already requires counting once per device and
  inode; apply the same rule to SASE `disk` rows. The tailnet sweeper's `Measurer`
  already deduplicates hardlinks.
- **ADJ-9, Rust surface.** Keep `admission.rs` and `identity.rs` (mirror keys). Delete
  or shrink `lender.rs` and the pin/reservation parts of `retirement.rs` in the first
  new phase, because they will have no caller.

## 6. Recommended solution

### 6.1 Design: "cached repo open"

```text
sase repo open gh:owner/repo   (new on-demand materialization only)
  1. resolve target (unchanged); valid existing checkout -> return it (no network, no floor)
  2. floor check (Rust decide_clone_admission) on the workspace filesystem
  3. key = git_object_store_key(user, host, provider, gh host, owner, repo)   [Rust]
     mirror = <sase cache>/git-mirrors/v1/<key>   (same device as workspaces)
  4. with per-key flock (+ bounded host network permit for cold fetches):
       absent  -> floor check, `git clone --bare` into a staging sibling with explicit
                  refspecs, then rename into place
       present -> `git fetch --prune` with the ordered transports from ws_external_git_source
       touch last-used
  5. `git clone <mirror>` into the existing _atomic_external_clone staging dir  (hardlinks)
     `git remote set-url origin <transport URL used>`; set origin/HEAD
  6. publish via _atomic_external_clone (unchanged marker/stdout/audit semantics)
  Any failure in 3–5 -> fall back to today's ws_clone_external_repo behind the same floor
```

- **Research sidecar.** In `sdd/_store_clone_remote.py::_remote_clone_args`, replace
  `--reference-if-able <primary research> --dissociate` with the same mirror path, only
  for the eligible research operation. Seed a cold mirror from the primary research
  checkout with a local bare clone, which hardlinks, then fetch the real remote with
  `--prune` so primary-only refs never surface. The clone transaction, cutover, retry
  telemetry and clean-only refresh stay as they are.
- **Eviction.** A `sase disk` owner row reports mirror count and exclusive bytes. The
  reap step evicts idle or LRU mirrors under the per-key lock. It is always safe,
  because no clone depends on a mirror.
- **Off switch.** Use `workspace.share_git_objects: false`, or a dedicated
  `workspace.git_mirror_cache: false` key, to skip steps 3–5. Existing clones are never
  converted either way.

### 6.2 Phasing

| # | Repo | Size | Scope |
| --- | --- | --- | --- |
| A | sase-core | in flight | `tailnet-3a.5.1` identity fix; confirm exact-SHA CI. |
| B | sase | in flight | `tailnet-3a.5.2` floor setting and adapter (ideally with ADJ-5). It closes `tailnet-3a.4.1.3`. |
| C | sase (+ sase-core cleanup) | medium | Mirror cache helper; register the optional `ws_external_git_source` hookspec; `gh:` open integration with fallback; remove unused lender and pin policy. Tests: local remotes, delete mirror then reopen, two-process same-key race, force-push and tag deletion, default-branch change, cross-device fallback, sharing off. |
| D | sase | small–medium | Research sidecar uses the mirror (ADJ-4), plus `sase disk` owner row and eviction (ADJ-3), plus docs for workspaces, repositories and disk. |
| E | chezmoi + tailnet | medium | Apollo update; `workspace.repo_clone_min_free_bytes: 10737418240` in `sase_apollo.yml`; matched two-member fan-out with sharing off and on, counting bytes per inode (the simplified .10/.11); then `tailnet-3c`. |

### 6.3 Bead and agent hygiene for the transition

1. Let `tailnet-3a.5.1` finish. If `tailnet-3a.5.2` has not started editing, note ADJ-5
   on it.
2. Re-scope or close `tailnet-3a.5.3`. "Release the blocked sharing workers" has no
   workers to release, and it should not bead-wait on an epic that has no runners.
3. Write the revised plan with `/sase_plan` as a successor to
   `plan:202612/sase_on_demand_git_sharing.md`, citing this report and the decisions
   above. Close `tailnet-3a.4.1.4`–`.8` as superseded with a pointer note. Keep or
   re-create `.9`–`.11` in their slimmed form. Do not run `sase bead work tailnet-3a.4.1`
   until the orphan monitor (`^sase-bead-work-failure`) is fixed.
4. Leave `tailnet-2` open until phase E's measurement lands. Then `tailnet-3c` decides
   whether a read-only snapshot mode (§4) or an opt-in conversion is worth building.

## 7. Risks and open questions

- **Drift after a mirror repack.** Geometric repacking keeps the base pack, and clones
  are short-lived. Worst case, a clone keeps old packs alive until it is reaped. That
  costs bytes, never correctness.
- **A clone's own `git gc --auto`** can consolidate packs and stop sharing for that one
  clone. This is rare in short-lived clones (more than 50 packs or about 6,700 loose
  objects), and harmless. I would not set `gc.auto=0` in workspace clones, so they
  behave like ordinary clones.
- **Hardlink safety.** Git never rewrites pack or index files in place. CVE-2024-32020
  hardened local clones against hardlinking files owned by *another* user. The mirror
  and clones are owned by the same user, so the fix does not interfere. Apollo runs git
  2.43.0; confirm the distro build includes the 2.43.4 backport.
- **Reaped bytes are overstated.** Deleting a hardlinked clone frees only its exclusive
  bytes. The sweeper's deduplicating `Measurer` attributes a shared inode to the first
  unit it visits, so its per-unit "reclaimed" numbers will overstate actual frees.
- **Open question for Bryan.** Is a fan-out-only optimization worth this much? If
  `tailnet-3c` later shows little residual duplication, phases C and D could stop after
  `gh:` opens (C), and the research fix could be a one-line change from `--dissociate`
  to a local hardlink seed.

## Sources

- Git documentation, `git clone`: local clones hardlink `.git/objects` by default;
  `--shared`/`--reference` set up alternates, and borrowers become corrupt if the
  source removes objects they need. <https://git-scm.com/docs/git-clone>
- Git documentation, `git repack --geometric`: large packs are left intact and only
  smaller packs are rolled up. <https://git-scm.com/docs/git-repack/2.43.0>
- CVE-2024-32020, local clone hardlink ownership hardening (fixed in 2.39.4 / 2.43.4 /
  2.45.1). <https://nvd.nist.gov/vuln/detail/CVE-2024-32020>,
  <https://www.kernel.org/pub/software/scm/git/docs/RelNotes/2.39.4.adoc>
- Cargo's git cache (`GitDatabase` bare repositories plus hard-linked checkouts).
  <https://doc.rust-lang.org/nightly/nightly-rustc/cargo/sources/git/struct.GitDatabase.html>,
  <https://rust.googlesource.com/cargo/+/refs/heads/master/src/sources/git/utils.rs>
- depot_tools `git cache` / gclient (alternates into a shared cache; recovery threads).
  <https://chromium.googlesource.com/chromium/tools/depot_tools.git/+/fadcbfdb279278e98a598f5384d2d29ac01fb8d1/git_cache.py>,
  <https://codereview.chromium.org/1303293002>
- DigitalOcean Volumes pricing ($0.10/GiB-month).
  <https://docs.digitalocean.com/products/volumes/details/pricing/>
- Local evidence:
  - beads `tailnet-3a`, `tailnet-3a.4`, `tailnet-3a.4.1` and phases `.1`–`.3`,
    `tailnet-3a.5` and phases `.1`–`.3`, `tailnet-2`, `tailnet-3c`, `tailnet-3e` (audited
    reads);
  - the three plans named above (`sase artifact read`);
  - SASE `76a9dce932` sources: `main/repo_open_external.py`,
    `workspace_provider/_utils_checkout_clone.py`, `sdd/_store_clone_remote.py`,
    `sdd/_store_clone_admission.py`;
  - sase-core `8263c2a2` and `de84c0a6`; sase-github `006c810`;
  - the tailnet sweeper `Measurer`;
  - read-only `df`/`du`/`stat` on Apollo and Athena;
  - the offline experiment `/tmp/cld-cro-scripts/exp.sh`.
