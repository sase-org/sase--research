# Cached repo open: consolidated verdict on finishing `tailnet-3a.4.1`

- **Task:** `sase#^cached-repo-open` — *"Finish work started by the `tailnet-3a.4.1`
  epic bead! Think hard about whether this work is justified and/or can be improved."*
- **Date:** 2026-12-20 (lead consolidation ~21:10 UTC; researcher measurements
  19:45–20:05 UTC)
- **Inputs:** four independent reports, merged here — `cached_repo_open__cdx.md`
  (Apollo admission + snapshot pilot), `cached_repo_open__cld.md` (mirror + hardlinks),
  `cached_repo_open__grk.md` (keep protected stores), `cached_repo_open__gem.md`
  (supersede with a Python mirror cache) — plus the lead's own code, bead, and
  agent-state verification on SASE `76a9dce932` / sase-core `de84c0a6`.
- **Governing plans:** `plan:202612/sase_on_demand_git_sharing.md` (`tailnet-3a.4.1`),
  parent `plan:202612/apollo_clone_fanout_disk_fix.md`, recovery
  `plan:202612/apollo_clone_admission_recovery.md` (`tailnet-3a.5`).
- **Decisions consulted:** `decisions:rust-core-required`,
  `decisions:machine-link-writes-off-primary`, `decisions:corpus-before-mechanism`,
  `decisions:host-owned-completion`.

## Verdict

**Build — but not the plan as written.** The goal (stop fan-outs from filling Apollo's
disk; stop paying one full Git history per workspace) is justified and overdue
(`tailnet-2` has waited since October). The free-space floor should land now, through
the already-running recovery epic `tailnet-3a.5`. The sharing mechanism should change:
replace the approved alternates-into-protected-stores design (phases .4–.8 of
`tailnet-3a.4.1`) with a **disposable per-host bare mirror cache that workspace clones
hardlink from**. Three of four researchers (cdx, cld, gem) independently converged on
this after separate experiments; the dissenter's (grk) best arguments — floor value,
phase ordering, pressure-gated retention — are adopted where they survive the mechanism
change. Write a successor plan that supersedes `sase_on_demand_git_sharing.md`; do not
relaunch `tailnet-3a.4.1`, whose phase agents are already dead.

## 1. Why the work is justified

- On 2026-12-20 a four-member research fan-out (workspaces #10–#13) wrote ~35 GB in
  about ten minutes while all members were claimed, dropping Apollo's 207 GB root disk
  from 35.8 GB free to **0.18 GB**. No idle-workspace sweeper can stop bytes written by
  *claimed* workspaces; only admission before the write can.
- Across Apollo, 76 `gh:` clones of 39 repositories held 28.4 GB (19.3 GB `.git`);
  one copy of each would be 13.0 GB. `paperclipai/paperclip` alone: 8 copies, 7.95 GB.
- The chronic cost is research sidecars: every `sase repo open research` runs
  `git clone --reference-if-able <primary> --dissociate` (verified at
  `src/sase/sdd/_store_clone_remote.py:279`), paying a private ~652 MB `.git` copy and
  a measured **51-second** repack stall per open. Round 12 measured 26.5 GB of research
  clones across 58 checkouts.
- **Honest ceiling (disputed, resolved to caution):** cdx warns the realistic
  steady-state saving may be ~6.3 GB (≈22% of external bytes) rather than the implied
  35 GB, and gem measured that **56% of a research checkout is working tree** (655 PNGs
  ≈ 697 MB) that no `.git`-sharing design touches. Burst savings are larger (cld
  estimates ≈10.5 GB / 37% for the incident fan-out). Promise the floor as the safety
  fix and the cache as an optimization measured in inode-deduplicated bytes; promise no
  specific gigabyte figure until the matched Apollo comparison runs.

## 2. Current state (lead-verified 2026-12-20 ~21:00 UTC)

| Piece | State |
| --- | --- |
| sase-core | `8263c2a2` (+2,103 lines: `admission.rs`, `identity.rs`, `lender.rs`, `retirement.rs`, policy wire v1) and `de84c0a6` (identity hardening, `tailnet-3a.5.1`) on master. SASE's pin is still `50ef7144` — **neither commit is consumed anywhere**. |
| sase-github | `006c810` (v0.2.26): optional pure hook `ws_external_git_source` returning canonical name, host/owner/repo, SSH-then-HTTPS URLs, timeout. Backward compatible; exactly the interface a mirror cache needs. Keep. |
| sase | Nothing landed. No `workspace.repo_clone_min_free_bytes` (verified absent from `default_config.yml`), no admission adapter. Phase `.3` ended in a build timeout with `NO COMMIT`. |
| `tailnet-3a.4.1` phases .4–.11 | Beads IN_PROGRESS but **ownerless: no `tailnet-3a.4.1.*` agents exist in `sase agent list -a`** (cld's kill-marker finding confirmed; the 14:26 EST land note saying "preserve the nine waiting agents" is stale — they were killed from the ACE TUI at 14:44 EST). |
| `tailnet-3a.5` recovery | **Live.** `.5.1` identity fix landed, its monitor is WATCHING CI; `.5.2` (admission) and `.5.3` (release blocked workers) agents are WAITING; `.5.4`/`.5.5` (sweeper fixes) CLOSED. `.5.3`'s premise is stale — there are no blocked workers to release. |
| `tailnet-2`, `tailnet-3c`, `tailnet-3e` | READY. `tailnet-3e` (sweeper restores the last external copy — ~16.2 GB of Apollo reclamation blocked) is independent, high-leverage, and should be prioritized separately. |

**Resolved factual dispute — `lender.rs`.** gem reported a dead-code bug; grk described
the same code as correct. Lead verification: both are partly right. In
`decide_git_object_lender`, `uses_protected_store()` returns true whenever the
candidate is under `sase/repos`, so `verify_primary_lender`'s own sase/repos rejection
branch is genuinely unreachable (dead code, as gem says). But the behavior is safe: an
unsafe candidate is routed to the protected store, never borrowed from (as grk says,
and as the unit test intends). This is hygiene, not a safety bug — and it is moot under
the recommendation below, which deletes `lender.rs` for lack of a caller.

## 3. The central disagreement, resolved: alternates vs hardlinks

The approved plan shares history via `objects/info/alternates` into protected bare
stores. Every borrower then *depends* on its store staying intact, which is what forces
phases .4 (hardlink pins + cross-device reservations), .5 (nested borrower repair and
dissociation), .6 (inventory-gated, seven-day retirement), and the sweeper coordination
in `tailnet-3e` — roughly four of the eight remaining phases exist only to manage that
dependency.

A plain `git clone <local-mirror-path>` instead **hardlinks** the immutable pack files.
Each clone is a fully standalone repository; deleting the mirror can never break it.
Three researchers verified this independently:

- **cld** (synthetic repos, ext4): mirror + 3 hardlink clones = 14.8 MB vs ~31 MB
  standalone; after `rm -rf mirror`, all clones passed `git fsck`; an alternates
  borrower failed the moment its store was deleted.
- **cdx** (4 concurrent clones, small/large tips): hardlink arm saved 74.0% / 49.8% vs
  transport clones, one pack inode per run, **4/4 checkouts survived seed removal; the
  persistent-alternates arm survived 0/4**.
- **gem** (incremental lifecycle): `git fetch` + `git repack --geometric=2` kept the
  5.24 MB base pack on the same inode across remote force-pushes and tag deletions, so
  later clones still hardlink; default-branch switches propagate via
  `ls-remote --symref` HEAD sync; cache deletion while clones were live was safe.

grk's counterarguments, addressed:

- *"Alternates keep sharing after the store refetches; hardlinks drift."* True, but
  on-demand clones live minutes-to-days (15-minute idle reap under pressure, 6 hours
  normally), so drift is bounded by clone lifetime and geometric repack preserves the
  base pack inode. Drift costs bytes, never correctness.
- *"Pins are a kernel refcount that survives a missed inventory scan."* Hardlinked
  clones get the same kernel refcount with **zero** extra machinery: the pack inode
  itself is the pin.
- *"Hardlinks fail across filesystems."* All three hosts keep `$HOME` and workspaces on
  one filesystem today; on a split filesystem the design falls back (see adjustment A7)
  rather than building a reservation protocol for a case that does not occur.
- grk's genuinely good points — the 20 GiB floor, decoupling GitHub sharing from the
  SDD research path, and never deleting a warm cache on a healthy disk — are adopted
  below.

A bonus finding (gem, lead-verified in `_utils_checkout_clone.py`): linked and
registered-project clones are *already* local-path clones that hardlink (live
link counts 2–29), so most of phase .7 solves a solved problem. What breaks their
sharing today is `git gc --auto` firing in clones and primaries because nothing sets
`gc.auto=0` / `maintenance.auto=false` (verified: no such config in the clone path) —
a two-line fix, not a lender framework.

```mermaid
---
title: "What changes when alternates become a hardlinked mirror cache?"
accTitle: "Alternates store versus hardlinked bare mirror cache"
accDescr: "Left: planned tailnet-3a.4.1 alternates architecture with a host-wide admission lock, protected bare store, live alternates pointers with pins, and coupled repair plus seven-day retirement. Right: proposed hardlinked bare mirror cache with a space-floor preflight, one network fetch, standalone hardlinked clones, and safe LRU eviction."
config:
  layout: dagre
  flowchart:
    rankSpacing: 22
    nodeSpacing: 18
    wrappingWidth: 250
---
flowchart TB
  subgraph HLC["Proposed: hardlinked bare mirror cache"]
    direction TB
    H_FLOOR["`**Space-floor preflight**<br/>statvfs check + bounded fetch permit`"]
    H_CACHE["`**Bare mirror cache**<br/>~/.cache/sase/git-mirrors/v1`"]
    H_CLONE["`**Standalone clone**<br/>git clone --local hardlinks packs`"]
    H_OUT["`**Decoupled lifecycle**<br/>kernel refcount; evict any time`"]
    H_FLOOR -.->|"one network fetch<br/>(per-key exclusive lock)"| H_CACHE
    H_CACHE ==>|"hardlink clone<br/>(shared lock)"| H_CLONE
    H_CLONE -.->|"independent<br/>after clone"| H_OUT
  end
  subgraph ALT["Planned: tailnet-3a.4.1 alternates"]
    direction TB
    A_LOCK["`**Host admission lock**<br/>serializes opens through publication`"]
    A_STORE["`**Protected bare store**<br/>~/.sase/git-object-stores/v1`"]
    A_CLONE["`**Borrower clone**<br/>objects/info/alternates + pin file`"]
    A_RISK["`**Coupled lifecycle**<br/>repair, dissociation, 7-day scans`"]
    A_LOCK -->|"fetch, then<br/>reference clone"| A_STORE
    A_STORE -->|"live pointer"| A_CLONE
    A_CLONE -->|"blocks store<br/>deletion"| A_RISK
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class A_LOCK,A_STORE,H_FLOOR,H_CACHE focus
  class A_CLONE,A_RISK risk
  class H_CLONE,H_OUT outcome
  class H_FLOOR proposed
  class H_CACHE proposed
  class H_CLONE proposed
  class H_OUT proposed
  style ALT fill:none,stroke:#C0392B
  style HLC fill:none,stroke:#2E7D4F
```

*Alternates create a live cross-directory dependency that needs pins, borrower repair,
and inventory-gated retirement; a hardlinked bare mirror cache yields standalone clones,
so evicting the cache is safe at any time — even under emergency disk pressure.*

### Alternatives rejected (all four reports agree)

`git worktree` sharing (breaks `.git`-directory assumptions and ref isolation), shallow
or partial clones (`--filter=blob:none` violates the `/sase_repo` offline full-history
contract), reflinks (ext4 has none), bigger disk alone (one fan-out fills any disk;
still Bryan's prerogative as a *complement* at $0.10/GiB-month), sweeper-only (bytes
land while workspaces are claimed). A read-only shared-checkout mode (one worktree per
repo, the only option that also removes worktree duplication) is deferred as a
measurement-gated follow-up.

## 4. Requirement adjustments (explicit changes to the approved plans)

Each item changes approved plan text; the planning agent should treat these as the new
requirements and cite this report.

- **A1 — Mechanism.** Replace `git clone --reference <store>` + pins + reservations
  with: per-host bare mirror cache; materialize via `git clone <mirror-path>`
  (hardlinks), then `git remote set-url origin <real transport URL>` and origin/HEAD
  sync. Workspace clones are standalone. *(cdx, cld, gem vs grk — adopted.)*
- **A2 — Apollo floor value: 20 GiB (`21474836480`), not 10 GiB.** The sweeper's
  pressure line is 20 GiB, `clear_free` 16 GiB, critical 6 GiB; post-incident builds
  swung free space 5.3–10.7 GB, so a 10 GiB floor admits writes into the warning band
  and lets the next compile latch critical. Default stays 0 everywhere else; fall back
  to 16 GiB only if a week of `df` sampling shows Apollo routinely living between 16
  and 20 GiB free. *(grk — adopted over cdx/gem's 10 GiB.)*
- **A3 — Locking.** Drop the host-wide admission lock held through publication (it
  serializes every open on the host behind up-to-10-minute network clones). Keep: a
  lock-free `statvfs` floor preflight (`f_bavail × f_frsize` on the nearest existing
  ancestor of every actual write, fail closed on probe error) before each cold mirror
  fetch, each checkout write, and each retry; a per-key exclusive flock for mirror
  create/fetch/repack, downgraded to shared for hardlink clones so swarm members
  materialize in parallel; and a bounded host network permit for cold fetches (reuse
  the `sdd/_store_clone_admission.py` permit pattern). Overshoot is bounded by in-flight
  cold fetches. Refusal: nonzero exit, actionable stderr, empty stdout, no markers, no
  audit success, nothing half-published. *(gem/cld; cdx's refusal contract kept.)*
- **A4 — Eviction replaces retirement.** Delete the seven-day, inventory-gated,
  pin-verified store retirement. The mirror cache is evictable at any time: size-capped
  LRU (`workspace.git_mirror_cache_max_bytes`) + idle TTL + eviction under disk
  pressure, taking the per-key lock non-blockingly. Never evict merely because time
  passed on a healthy disk (grk's point, kept in spirit via the byte cap). Report
  **exclusive** bytes (`st_nlink == 1`) and total bytes separately in
  `sase disk list`/`reap`; count physical blocks once per device+inode everywhere.
  *(gem/cld/grk merged; cdx's 1-hour reuse window rejected as too aggressive given
  gem's open-frequency data — 8 repos were opened 10–502 times across projects.)*
- **A5 — Rust boundary: keep, don't revert; shrink later.** Reject gem's proposal to
  revert `8263c2a2`/`de84c0a6`. `decisions:rust-core-required` reopens on measured
  boundary friction, not preference, and the landed `admission.rs` (pure
  decision: reuse always admits; zero floor skips probes; missing reading refuses;
  `available < floor` refuses) and `identity.rs` (store/mirror keying) are exactly the
  deterministic policy the decision wants in Rust. Ratchet
  `sase-core-revision.txt` to `de84c0a6` or a descendant **after its exact-SHA CI is
  recorded — never to `8263c2a2`**, which carries the identity bugs `.5.1` fixed.
  Delete `lender.rs` and the pin/reservation parts of `retirement.rs` in the successor
  plan's first sase-core phase (they will have no caller; the dead code goes with
  them). Python keeps filesystem probing, locks, Git invocation, and rendering.
  *(cld/cdx vs gem — adopted cld.)*
- **A6 — Scope per clone path.** `gh:` externals and the research sidecar get the
  mirror cache (they are the real duplicators, both `st_nlink == 1` today). The
  research sidecar replaces `--reference-if-able <primary> --dissociate` with a mirror
  seeded cheaply from the origin-matched primary (`git clone --bare` local = hardlinks)
  then `git fetch --prune` from the real remote; expected to cut the 51 s open to
  seconds. Linked and registered-project clones keep their existing local-path
  hardlinking — plus the two-line `gc.auto=0` + `maintenance.auto=false` fix in
  `ensure_git_clone_at` before any `git fetch`, so auto-GC stops silently unsharing
  them. Beads, plans, hidden machine clones, primary lifecycle, and
  `workspace.share_git_objects` numbered-workspace sharing are untouched
  (`decisions:machine-link-writes-off-primary` intact). No bulk conversion of existing
  clones. *(gem/cld/cdx; narrows phases .7/.8.)*
- **A7 — Mirror hygiene.** Bare clone with explicit refspecs
  (`+refs/heads/*:refs/heads/*`, `+refs/tags/*:refs/tags/*`) plus `--prune`; **never
  `--mirror`** (drags in `refs/pull/*` on GitHub). On the mirror: `gc.auto=0`,
  `maintenance.auto=false`, `transfer.unpackLimit=1`, `core.hooksPath=/dev/null`;
  repack only with `git repack --geometric=2` past a pack-count threshold; refresh HEAD
  from `git ls-remote --symref`. Mirror root on the same filesystem as workspaces
  (`~/.cache/sase/git-mirrors/v1`, 0700; fall back to `<workspace_root>/.git-mirrors/v1`
  on `st_dev` mismatch; on filesystems without hardlinks Git copies cleanly — detect,
  warn once, or fall back to a plain admitted clone). A cache hit **never** bypasses
  remote authentication: every open fetches the real remote (ordered transports from
  `ws_external_git_source`) before a clone is served, and failures fall back to today's
  guarded standalone clone path behind the same floor. *(cld ADJ-6/7 + gem + cdx's
  never-serve-stale rule.)*
- **A8 — Cache key.** `v1/<provider>/<normalized_host>/<owner>/<repo>.git` (sanitized
  components, credentials stripped, SSH/HTTPS aliases converge; local seeds keyed by
  hash). Drop `{user}` (redundant under a 0700 per-user cache root) and `{machine}`
  (hostname changes would orphan mirrors; orphans are only wasted bytes that LRU
  reclaims, but there is no benefit to keying on it). cdx's access-context concern is
  met by A7's fetch-before-serve rule rather than by key scoping, which is acceptable
  on these single-user hosts. *(gem vs cdx — adopted gem, with cdx's mitigation.)*
- **A9 — Fix reuse classification while wiring the floor.** cdx proved
  `_is_valid_git_repo` (`main/repo_handler_common.py:617`,
  `main/repo_open_external.py:448`) returns true for an **empty directory inside a
  parent repo**, while bounded `is_worktree_root` correctly returns false. Use bounded
  root + containment + expected-identity checks at reuse, staging, and
  concurrent-winner boundaries so a broken occupant can neither count as a successful
  reopen nor bypass admission. Valid existing checkouts (including dirty ones) reopen
  below the floor with no network and no cache lookup. *(cdx — adopted.)*
- **A10 — Process.** Land through the live recovery epic and a successor plan, not a
  relaunch: let `.5.1` finish (CI watch in flight); re-scope `.5.2` to implement the
  floor with A2's value and A3's locking before its WAITING agent starts from the old
  spec; close or re-scope `.5.3` (its "release the blocked workers" premise is dead);
  close `tailnet-3a.4.1` phases `.4`–`.8` as superseded with pointer notes and carry
  `.9`–`.11` forward in slimmed form in the new plan. Do not run
  `sase bead work tailnet-3a.4.1` (orphaned-monitor failure, tracked by
  `^sase-bead-work-failure`). Prioritize `tailnet-3e` independently (~16.2 GB).
  Keep `tailnet-2` open until the matched measurement lands. *(cld/cdx/gem merged;
  lead-verified agent states.)*

## 5. Recommended solution

### Design (new on-demand materialization only)

```text
sase repo open gh:owner/repo   (research sidecar analogous, seeded from primary)
  1. resolve target (unchanged); valid existing checkout -> return it (no network, no floor)
  2. floor preflight (Rust decide_clone_admission over a Python statvfs observation)
  3. key = identity.rs mirror key -> ~/.cache/sase/git-mirrors/v1/<key>.git
  4. per-key flock EX (+ bounded host network permit when cold):
       absent  -> re-check floor; bare clone with explicit refspecs into staging sibling;
                  configure gc/maintenance/unpackLimit/hooksPath; atomic rename
       present -> fetch --prune real remote (ordered transports); sync HEAD symref;
                  geometric repack past pack threshold; touch last-used
  5. downgrade to flock SH: git clone <mirror> into the existing _atomic_external_clone
     staging dir (hardlinks); remote set-url origin <real URL>; set origin/HEAD;
     gc.auto=0 in the clone
  6. publish via _atomic_external_clone (stdout/marker/audit contract unchanged)
  any failure in 3-5 -> today's standalone clone path, behind the same floor
```

### Phasing (five small phases, mostly parallel-safe, vs eight remaining medium ones)

| # | Repo | Scope |
| --- | --- | --- |
| A (in flight) | sase-core | `.5.1`: confirm exact-SHA CI for `de84c0a6`; ratchet the sase pin to it or a descendant. |
| B (in flight, re-scoped) | sase | `.5.2`: `workspace.repo_clone_min_free_bytes` (default 0, machine/user layers only), statvfs preflight + refusal contract at every on-demand write path (`repo_handler_open`, `repo_open_external`, `_linked_repo_workspaces`, `repo_path --ensure`), the A9 reuse-classification fix, and the `gc.auto=0` clone fix. No store code. |
| C | sase (+ sase-core cleanup) | Mirror cache module + per-key locking + registration of the `ws_external_git_source` hookspec + `gh:` integration with fallback; delete `lender.rs` / pin-retirement code. Tests: concurrent same-key opens, mirror deletion while clones live (`git fsck --full`), force-push + tag deletion, default-branch switch, revoked credentials, old plugin fallback, cross-device fallback, floor refusal writes nothing. |
| D | sase | Research sidecar via mirror (replace `--dissociate`), `sase disk` mirror row (total + exclusive bytes) and eviction (LRU cap + TTL + pressure), docs. |
| E | chezmoi + tailnet | Apollo overlay: `repo_clone_min_free_bytes: 21474836480`, `git_mirror_cache_max_bytes: 10737418240`; verify with `sase config layers`; matched two-worker fan-out, sharing off vs on, bytes counted once per inode, repeated + one-off + research repos, ref-churn repeat. Then `tailnet-3c` measures residual duplication and decides whether a read-only snapshot mode is ever worth it. |

### Open questions with recommended defaults

| Question | Recommended default |
| --- | --- |
| Apollo floor value? | **20 GiB** (`21474836480`); revisit to 16 GiB only on a week of `df` evidence (A2). Other hosts stay 0. |
| Mirror cache cap / TTL? | **10 GiB cap on Apollo, 20 GiB default cap; 7-day idle TTL; pressure eviction always allowed.** All numbers low-stakes because eviction is always safe. |
| Cache root? | `~/.cache/sase/git-mirrors/v1` (0700), same-device fallback `<workspace_root>/.git-mirrors/v1`. |
| Off switch? | New `workspace.git_mirror_cache: true` key; `share_git_objects: false` also vetoes it. Existing clones never converted either way. |
| Revert the landed sase-core policy code? | **No.** Keep `admission.rs` + `identity.rs`; delete `lender.rs` + pin retirement in phase C (A5). |
| Relaunch `tailnet-3a.4.1` or its waiters? | **No.** Phases .4–.8 closed as superseded; successor plan carries .9–.11 slimmed (A10). |
| `.5.2` / `.5.3` disposition? | Re-scope `.5.2` (floor per A2/A3) before its WAITING agent runs; close or re-scope `.5.3` (stale premise). |
| `tailnet-3c`? | Keep open, re-pointed at post-pilot residual-duplication measurement (adopt cdx over gem's "close as superseded"). |
| Read-only shared snapshot mode (also dedups worktrees)? | Defer; only if phase E + `tailnet-3c` show worktree duplication dominates (research PNGs make this plausible — consider a separate sparse-checkout trial for research months instead). |
| `tailnet-3e`? | File/keep as independent priority; it unlocks ~16.2 GB on Apollo immediately and is simpler after this change (no borrowers to coordinate with). |
| Git version caveat? | Verify Apollo's git 2.43.x includes the CVE-2024-32020 backport (2.43.4) before rollout; same-user hardlinking is unaffected either way. |

### What a pass looks like (phase E)

Full offline independence after cache deletion (`git fsck`, historical blob reads), one
physical pack set per unchanged repo across members (verified by inode, not `du`),
unchanged CLI grammar/stdout/markers/audit events, no refusal below the floor that
leaves partial state, warm research opens measured in single-digit seconds, and lower
total peak bytes than the standalone arm **after charging the mirror to the cache's
side of the ledger**. A few fast cache hits do not justify higher steady-state disk
pressure; if the pilot fails, keep the floor and the sweeper and revisit with
`tailnet-3c` data (`decisions:corpus-before-mechanism`).

## Provenance

Lead-verified this turn: `--dissociate` at `sdd/_store_clone_remote.py:279`; plain
local-path clone + absent `gc.auto` config in
`workspace_provider/_utils_checkout_clone.py`; `repo_clone_min_free_bytes` absent and
`share_git_objects: true` present in `default_config.yml`; `lender.rs` dead-code
short-circuit in the linked sase-core checkout at `de84c0a6`; bead states via
`sase bead read tailnet-3a.4.1 tailnet-3a.5`; live agent states via
`sase agent list -a -j` (no `3a.4.1.*` agents; `.5.1` monitor watching CI, `.5.2`/
`.5.3`/`.5.land` WAITING). Experiment results (hardlink survival, alternates breakage,
repack inode stability, link counts, Apollo sizes, open-frequency stats, 51 s research
open) are reported by cdx/cld/gem/grk in the sibling reports and were consistent across
independent reproductions wherever two or more researchers measured the same thing.
