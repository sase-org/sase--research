# Research: `^cached-repo-open` — Critiquing `tailnet-3a.4.1` and Designing a Better Shared-History Cache for `sase repo open`

**Date:** 2026-12-20
**Task:** `^cached-repo-open` (`~/bob/sase.md`) — *"Finish work started by the `tailnet-3a.4.1` epic bead! Think hard about whether this work is justified and/or can be improved."*
**Related beads & plans:** `tailnet-2`, `tailnet-3a`, `tailnet-3a.4`, `tailnet-3a.4.1` (`plan:202612/sase_on_demand_git_sharing.md`), `tailnet-3a.5` (`plan:202612/apollo_clone_admission_recovery.md`), `tailnet-3c`, `tailnet-3e`, `^verify-tailnet-3a-4`
**Governing decisions consulted:** `decisions:rust-core-required`, `decisions:machine-link-writes-off-primary`, `decisions:corpus-before-mechanism`, `decisions:receipts-prove-before-they-skip`

---

## Executive Summary

1. **Is the goal behind `^cached-repo-open` justified?** **Yes — on both disk-burst safety and open latency/GitHub load.**
   - On 2026-12-20, a single 4-member research swarm wrote **~35 GB in 10 minutes** to Apollo's 206.9 GB root disk (`/dev/vda1`), dropping free space from 35.8 GB to **0.18 GB** while all four workspaces were actively claimed — a failure mode no idle-workspace sweeper can stop. Across Apollo, 76 `gh:` clones of 39 repos held 28.4 GB (**19.3 GB `.git`**; 15.4 GB pure duplication).
   - Separately, a fresh `sase repo open research` took **51 seconds** during this investigation because `sase/sdd/_store_clone_remote.py` runs `git clone --reference-if-able <primary> --dissociate`, copying and repacking **652 MiB** of `.git` objects on every open. Caching bare mirrors eliminates both the 4× network/disk burst and the 51-second repack stall.

2. **Is the `tailnet-3a.4.1` plan as written a good idea?** **No — stop and supersede it before phases 3–11 land in `sase`.**
   - The plan extends Git `objects/info/alternates` into ephemeral nested clones (`sase/repos/`). Because deleting an alternates lender corrupts every live borrower, that single primitive choice forces an **11-phase, 4-repository architecture** (plus a **5-phase recovery epic `tailnet-3a.5`** — **16 phases total**) of hardlink pin files, cross-device reservation manifests, nested-borrower `sase workspace repair` & dissociation, `RepoInventoryIssue` scans, a 4-level lock hierarchy with a **host-wide blocking admission lock held through 10-minute network clones**, ~2,200 LOC of local-I/O policy in `sase-core`, and **7-day un-evictable bare stores** that actually **worsen** Apollo's steady-state disk footprint after one-off research swarms.
   - Live filesystem inspection also uncovered two facts the plan missed: (a) `linked` and `external/projects` clones **already hardlink packfiles** via `git clone` (`--local`) on `ext4` — they only break sharing later because `gc.auto=0` is not set on them before `git fetch`; and (b) **56% of `sase--research` (~820 MiB)** is checked-out working-tree `.png` files (`697 MB` across 655 PNGs) that `.git` object sharing cannot deduplicate.

3. **Recommended solution:** Replace nested `alternates` with a **Hardlinked Bare Mirror Cache (`git clone --local` + `git repack --geometric=2` + size-capped LRU cache)** paired with a **lock-free free-space floor** (`workspace.repo_clone_min_free_bytes`) and a **2-line `gc.auto=0` fix** on local clones.
   - Because `git clone --local` from a bare mirror hardlinks immutable `.pack`/`.idx` files into standard standalone `.git/` directories, **POSIX inode reference counting replaces pin files, cross-device reservations, nested borrower repair, and 7-day inventory-gated retirement.** Evicting a cached mirror via `rm -rf` is safe at *any* time — even under emergency disk pressure while borrowers are live.
   - Keep `sase-github` `v0.2.26` (`006c810`, `ws_external_git_source`), revert the unpinned ~2,200 LOC policy commits (`8263c2a2` + `de84c0a6`) in `sase-core` (which also carry a dead-code bug in `lender.rs`), cancel the waiting `tailnet-3a.4.1` / `tailnet-3a.5` sharing chain, prioritize `tailnet-3e` (which immediately unlocks **16.2 GB** of Apollo sweeper reclamation), and land `^cached-repo-open` as a clean **3-phase SASE epic** (+ a tiny Apollo chezmoi config follow-up).

---

## 1. Current State & Audit of Work Already Landed

As of 2026-12-20, `tailnet-3a` ("Stop research fan-outs from filling Apollo's root disk") spawned an 11-phase child epic `tailnet-3a.4.1` (`plan:202612/sase_on_demand_git_sharing.md`), which stalled on phase 3 (`tailnet-3a.4.1.3`) when `just install-venv` timed out and exited with `NO COMMIT`, leaving phases `.4`–`.11` and `.land` waiting. `tailnet-3a.land` then spawned a 5-phase recovery epic `tailnet-3a.5` (`plan:202612/apollo_clone_admission_recovery.md`) to repair `sase-core` identity validation and re-execute phase 3.

### Repository-by-repository status (also answering `^verify-tailnet-3a-4`)

| Repository | Current `HEAD` | Landed from `tailnet-3a.4.1` / `.5` | Did it break anything? | Recommended disposition |
| --- | --- | --- | --- | --- |
| `sase` | `76a9dce932` (`sase-core-revision.txt` = `50ef7144`) | **Nothing.** `.4.1.3` ended with `NO COMMIT`. | **No** — zero code or pin changes landed. | Start clean here with a 3-phase SASE epic. |
| `sase-github` | `412a3b8` (`v0.2.26`) | `006c810` (`.4.1.2`, `+81/-1` lines): optional Pluggy hook `ws_external_git_source(scheme, ref)` returning canonical name, host/owner/name, SSH-then-HTTPS `transport_urls`, and `timeout`. | **No** — `optionalhook=True`, `ws_clone_external_repo` unchanged, 5 tests passing. | **Keep as-is.** Directly reusable by the bare mirror cache. |
| `sase-core` | `de84c0a6` | `8263c2a2` (`.4.1.1`, `+2,103/-2` lines) + `de84c0a6` (`.5.1`, `+432/-329` lines): `admission.rs`, `identity.rs`, `lender.rs`, `retirement.rs`, `policy_wire.rs`, `paths.rs`, plus PyO3 bindings. | **No live breakage** — `plan.rs` (schema v3) is unchanged and `sase` has not ratcheted past `50ef7144`. **However, `lender.rs` has a latent dead-code bug** (details below). | **Revert `de84c0a6` and `8263c2a2`** before anything pins them; keep `plan.rs` schema v3 intact. |
| `tailnet` | — | Sweeper v1.3.0 fast pressure reaping (`.1`–`.3`) + invalid-timestamp fix (`.5.4`, `.5.5`). | Independent ops work (`tailnet-3e` pre-existing). | Keep `.5.4`/`.5.5`; **cancel `.4.1` and `.5.2`/`.5.3`**. |

### Concrete code defect found in landed `sase-core` (`lender.rs`)

Even if `tailnet-3a.4.1` were pursued as planned, `crates/sase_core/src/git_object_sharing/lender.rs` has a bug introduced in `8263c2a2`:

- `decide_git_object_lender()` calls `uses_protected_store(request, &role)` on line 80 **before** `verify_primary_lender(request)`.
- `uses_protected_store()` (lines 88–96) returns `true` whenever `lender_in_sase_repos(request, candidate)` is true.
- Consequently, line 125 inside `verify_primary_lender()` — `if lender_in_sase_repos(request, candidate) { return Ok(none(LENDER_REASON_SASE_REPOS, ...)); }` — is **unreachable dead code**. Even a symlinked candidate pointing into a workspace's `sase/repos/` is silently routed to `share: true, mode: protected_store` instead of rejected (and its own unit test `symlink_into_sase_repos_is_rejected_as_lender` asserts `assert!(decision.share); assert_eq!(decision.mode, LENDER_MODE_PROTECTED_STORE)`).
- Additionally, `identity.rs` embeds `effective_user` and `host` into the store key (`v1/{user}/{machine}/{provider}/{host}/{owner}/{repo}`) even though `~/.sase/git-object-stores/v1` is already per-user local state; a hostname change or container hostname silently orphans every cached store.

---

## 2. Empirical Evidence: What Actually Uses Disk and Why Clones Duplicate

Before choosing a caching design, we need real measurements from both Apollo's incident reports and Athena's live filesystem/audit logs.

### 2.1 How the four on-demand repo classes actually behave today

Live measurements on Athena (`ext4`, Git `2.47.3`, 2026-12-20) combined with `sase repo log --json` across `sase` (15,584 opens), `bob-cli` (12,012 opens), `dev` (906 opens), and `tailnet` (1,152 opens) plus Apollo Round 13 (`apollo/disk-cleanup-2026-12-15.md`) and Round 14 (`plan:202612/apollo_clone_fanout_disk_fix.md`):

| On-demand class | Open volume (`sase` / cross-proj) | Current clone mechanism | Live `st_nlink` on Athena packs | Measured size (`.git` vs worktree) | Why duplication happens today |
| --- | --- | --- | --- | --- | --- |
| **Linked repos** (`sase-core`, `sase-github`, `chezmoi`, …) | **8,741** in `sase` (56%); **9,307** in `bob-cli` | `ensure_git_clone_at` -> `git clone <primary> <dest>` (`--local` default) | **`27–29`** (`sase-core` packs match primary inodes) | `sase-core`: 97M (65M `.git`, 32M tree); Apollo Round 13: only 1.51 GB across 9 units | **Already hardlink-shared at clone time!** Degrades only if `git gc --auto` fires inside the clone or primary repacks its base pack. |
| **Registered project externals** (`external/projects/sase`, `tailnet`, `bob-cli`) | **506** in `sase`; `sase` opened **602×** from `bob-cli`/`dev`/`tailnet` | `_clone_external_project` -> `ensure_git_clone_at(primary, 2, temp)` | **`4–5`** (`tailnet`), **`8`** (`sase` 3.08 GB primary pack) | `projects/sase`: 3.85 GB (3.08 GB `.git` pack) | **Already hardlink-shared at clone time!** Inflated to 3.85 GB × 5 on Apollo because clones lack `gc.auto=0` before `git fetch`, and primary auto-GC rewrites the 3.08 GB pack to a new inode (`14:07` today on Athena!). |
| **`research` sidecars** (`sase--research`, `bob-cli--research`) | **1,653** in `sase`, **862** in `bob-cli` | `sdd/_store_clone_remote.py` -> `git clone --reference-if-able <primary> --dissociate <remote>` | **`1`** (0% shared; 5 clones + primary = **3.89 GB** unique packs) | `sase--research`: **1.47 GB** (**652 MiB `.git` [44%]** + **~820 MiB tree [56%]**) | **`--dissociate` forces a full copy+repack** (took **51 s** live on Athena!). Even after sharing `.git`, **697 MB of working tree is 655 `.png` files** (`202602`–`202611`). |
| **`gh:` externals** (`gh:owner/repo`) | **983** in `sase` (117 repos); **443** `bob-cli`; **369** `dev`; **201** `tailnet` | `sase-github` `clone_gh_repo` -> `git clone <github-url> <dest>` | **`1`** (0% shared) | Apollo Dec 20: 76 clones of 39 repos = **28.4 GB** (**19.3 GB `.git` [68%]**, 9.1 GB tree [32%]) | Every workspace hits GitHub independently over the network and writes a private `.git` pack (e.g., `paperclipai/paperclip` × 8 = 7.95 GB). |

### 2.2 Three critical empirical findings that reshape the requirements

1. **Surprise #1 — Local primaries (`linked` and `external/projects`) already share packs via Git hardlinks.**
   - `ensure_git_clone_at(..., share_git_objects=False)` calls `git clone <primary_path> <dest>`, which defaults to `--local` (hardlinking `.git/objects/pack/*`). Live `stat` checks on Athena confirmed `sase_20/sase/repos/linked/sase-core` (`st_nlink = 27–29`) and `sase_20/sase/repos/external/projects/tailnet` (`st_nlink = 4–5`) share exact pack inodes with their primaries.
   - Why did Apollo still accumulate five 3.85 GB `external/projects/sase` clones in Round 13? Because: (a) `ensure_git_clone_at` runs `git fetch --quiet` and `refresh_clean_linked_checkout` runs another `git fetch` **without setting `gc.auto=0` / `maintenance.auto=false` first** — when `sase` primary sits near `gc.autoPackLimit=50` (currently 43 packs on Athena), the clone triggers `git gc --auto` and rewrites all 3.08 GB into a private `st_nlink=1` pack; and (b) `configure_primary_for_sharing` sets `gc.pruneExpire=never` on `sase` primary, **not** geometric repacking, so primary's periodic `git gc --auto` (which literally ran at `14:07` today) rewrites the 3.08 GB pack to a new inode, stranding older hardlinked clones on the old inode.
   - Fixing `gc.auto=0` / `maintenance.auto=false` before `git fetch` in `ensure_git_clone_at` is a **2-line fix** — no nested `alternates` required!

2. **Surprise #2 — `sase--research` hits a 44% savings ceiling under `.git`-only sharing.**
   - Measuring `sase_20/sase/repos/research` excluding `202612/`: **655 `.png` files account for 697.09 MB**, while **2,193 `.md` files are only 63.81 MB** (`json` 23.7 MB, `svg` 3.66 MB). Adding `202612/` (~120 MB), the working tree is **~820 MB (56%)** vs **652 MB `.git` (44%)**.
   - Any `.git`-object sharing design cuts a 4-member swarm's `research` footprint from `4 × 1.47 GB = 5.88 GB` to `0.65 GB + 4 × 0.82 GB = 3.93 GB` (saving 1.95 GB, ~33% of total, and cutting open latency from 51 s to ~2–4 s). It will **not** eliminate the 3.3 GB of duplicated working-tree PNGs. Setting honest expectations here prevents disappointment at measurement time.

3. **Surprise #3 — `gh:` open patterns are strongly bimodal (49% one-off research bursts + hot cross-project repos).**
   - In `sase`'s repo open log (117 distinct `gh:` repos, 983 opens):
     - **57 repos (49%)** were opened only **1×** (one-off research or single-agent lookups).
     - **21 repos (18%)** were opened **2–3×** and **31 repos (26%)** were opened **4–9×** (research swarms!).
     - **8 repos (7%)** were opened **10+×** — led by repos that *already exist as primaries on the host*: `gh:sase-org/sase-core` (**502 opens** across `sase` 271 + `dev` 98 + `tailnet` 133), `gh:bobs-org/bob-plugins` (169), `gh:bbugyi200/bugyi-chops` (163), `gh:bobs-org/bob-mac-capture` (107), `gh:bobs-org/bob-cli` (23).
   - **Implication:** Almost half of all `gh:` repos are cold immediately after their swarm finishes. Holding them in an un-evictable store for 7 days is actively harmful on a 200 GB VPS, whereas a bounded LRU cache keeps the hot cross-project repos warm and immediately sheds one-off research bursts under space pressure.

4. **Companion bottleneck (`tailnet-3e`):** During Apollo's v1.3.0 sweeper rollout (`apollo/disk-sweep-2026-12.md`), `apollo-disk-sweep` had to **restore 36 idle external clones totaling 16.20 GB** because `external_repo_records()` in `src/sase/_repo_inventory_workspaces.py` stops emitting an external repo row the moment its last clone directory is renamed to trash (`unknown_unit: clone missing from refreshed index`). Fixing `tailnet-3e` immediately unlocks 16.2 GB of steady-state Apollo headroom and is complementary to `^cached-repo-open`.

---

## 3. Critique of the `tailnet-3a.4.1` Plan

`tailnet-3a.4.1` was written with high engineering rigor — its safety invariants, crash-recovery discipline, and test coverage goals are admirable. **The flaw is upstream of the details:** once the plan committed to Git `objects/info/alternates` for ephemeral nested clones, every subsequent complexity was forced upon it.

### Seven concrete architectural defects

1. **Wrong Git primitive (`objects/info/alternates` for ephemeral nested clones) creates a massive complexity pyramid.**
   - Git `alternates` works acceptably for top-level numbered workspaces (`sase_10`..`sase_41`) because every workspace already has one permanent, long-lived primary (`~/projects/github/sase-org/sase`) that is never deleted.
   - Extending `alternates` to ephemeral `gh:` externals and `research` sidecars inverts that assumption: now there are dozens of dynamic bare stores that *must* eventually be deleted, yet deleting a store while any borrower exists corrupts that borrower. To guard that pointer graph, `tailnet-3a.4.1` invents:
     - Hardlink pin files inside every borrower's `.git/` + manifest inode/device checks (Section 4.3);
     - A second, completely separate **cross-device durable reservation protocol** reconciled against host inventory and rescue/quarantine records (Sections 4.3 & 6);
     - Nested-borrower `sase workspace repair`, repointing, dissociation, and `RepoInventoryIssue` scans across every workspace's `sase/repos/` (Section 5);
     - A 13-condition whole-store retirement engine scanning every enabled, disabled, idle, rescued, and quarantined workspace on the host under careful anti-inversion locking (Section 6).
   - **None of that machinery exists if clones are standalone hardlinked repositories.**

2. **The 7-day un-evictable protected store *worsens* Apollo's steady-state disk usage after research swarms.**
   - Suppose a 4-member swarm researches 24 one-off GitHub repos totaling 10 GB of `.git` packs.
   - Today (with sweeper v1.3.0 + `tailnet-3e` fixed): peak is ~40 GB, and **15–25 minutes after the swarm ends**, the sweeper reaps all 4 workspaces back to **0 GB**.
   - Under `tailnet-3a.4.1`: peak drops to ~15 GB (great!), **but all 10 GB of bare stores stay locked in `~/.sase/git-object-stores/v1` for 7 full days** (`GIT_OBJECT_STORE_RETIREMENT_IDLE_DAYS = 7` in `policy_wire.rs`) — untouchable by `apollo-disk-sweep` (which denies `~/.sase/**`) and refused by `sase disk reap` (`idle_days < 7`). Worse, if *any* borrower survives in a disabled project, a stale workspace, or a rescue/quarantine directory, the store is held **indefinitely**. Two or three research swarms in one week accumulate 20–30 GB of dead stores on Apollo's 200 GB disk with no automatic pressure valve.

3. **Host-wide blocking admission lock held through network publication kills concurrency for negligible safety gain.**
   - Section 3 specifies: *"With a positive floor serialize new on-demand writes across processes on the host with a bounded admission lock outside workspaces ... Hold through publication ... Use a fixed order of admission, destination transaction, store key, then Git network permit."*
   - `sase-github` has a **600-second (10-minute)** clone timeout (`remotes.py:17`). On Apollo (where `repo_clone_min_free_bytes = 10 GiB` is always positive), one slow `gh:` clone blocks *every* unrelated `sase repo open` in *every* project on the host (`bob-cli`, `tailnet`, `dev`, `sase`) until that remote clone finishes! In a 4-member research swarm opening distinct repos, this serializes parallel network downloads into a 1× queue.
   - Meanwhile, the plan's own opening section concedes: *"The floor limits admission. A single clone of unknown size or an unrelated writer can still cross it."* Holding a host-wide lock across network I/O to tighten an inherently approximate 10 GiB circuit breaker (which Cargo builds and agent artifacts bypass anyway) by 1–2 GB is a poor trade-off.

4. **Two network round-trips per shared open.**
   - Section 4 step 1 refreshes the bare store from the remote (`git fetch`), and step 2 runs `git clone --reference <bare-store> <real-origin>` against the remote a *second* time — doubling SSH/HTTPS handshakes and GitHub API/rate-limit exposure on every open.

5. **Misapplied Rust core boundary (`~2,200 LOC` of boilerplate for local CLI I/O policy).**
   - `decisions:rust-core-required` (`rust_core_backend_boundary`) sets an explicit litmus test: *"if a web app, CLI, editor integration, or another frontend would need the behavior to match the TUI, treat it as core backend logic."*
   - Neither a web app nor an editor frontend runs `statvfs` before `git clone` (`admission.rs`, 227 LOC), checks `pin_link_count == 1` (`retirement.rs`, 213 LOC), or decides whether a local workspace clone is under `sase/repos/` (`lender.rs`, 529 LOC). Putting these thin local-OS boolean guards in `sase-core` already cost 2,200+ lines of Rust/PyO3 code, a `just install-venv` timeout that stranded 9 agents, a 3-bug security repair commit (`de84c0a6`), an unreachable branch bug in `lender.rs`, and a 5-phase recovery epic — textbook *"boundary friction becoming the dominant cost"* (`decisions:rust-core-required` reopening condition).

6. **Wrong project ownership and brittle 16-phase blast radius.**
   - An upstream SASE storage redesign was planned and executed as an 11-phase child epic inside `tailnet`'s bead store, tightly coupling Rust core, GitHub plugin, SASE internals, chezmoi host config, and live Apollo benchmarking into one 8-wave chain. One timeout on wave 0 stranded 9 downstream waiting agents and spawned a 5-phase recovery epic (`tailnet-3a.5`).

7. **Ignores cheaper, higher-leverage fixes.**
   - Does not address `tailnet-3e` (16.2 GB stuck on Apollo right now), does not note that `linked` / `external/projects` already hardlink when `gc.auto=0` is set, and does not call out `research`'s 56% `.png` working-tree floor.

---

## 4. Comparison of Candidate Architectures

### Architecture comparison: Planned alternates vs. Recommended hardlinked mirror cache

```mermaid
---
title: "How do alternates compare to a hardlinked bare mirror cache?"
accTitle: "Alternates store versus hardlinked bare mirror cache"
accDescr: "Left: planned tailnet-3a.4.1 alternates architecture with host-wide admission lock, protected bare store, live alternates pointers and pins, and coupled repair plus 7-day retirement. Right: proposed hardlinked bare mirror cache with lock-free space floor, single fetch, standalone hardlinked clones, and safe LRU eviction."
config:
  layout: dagre
  flowchart:
    rankSpacing: 22
    nodeSpacing: 18
    wrappingWidth: 250
---
flowchart TB
  subgraph HLC["Proposed: Hardlinked Bare Mirror Cache"]
    direction TB
    H_FLOOR["`**Lock-Free Space Floor**<br/>statvfs preflight + per-repo flock`"]
    H_CACHE["`**Bare Mirror Cache**<br/>~/.cache/sase/git-mirrors/v1`"]
    H_CLONE["`**Standalone Clone**<br/>git clone --local (hardlinked packs)`"]
    H_OUT["`**Decoupled Lifecycle**<br/>POSIX refcount; LRU evict anytime`"]
    H_FLOOR -.->|"1 network fetch<br/>(LOCK_EX)"| H_CACHE
    H_CACHE ==>|"hardlinks<br/>(LOCK_SH)"| H_CLONE
    H_CLONE -.->|"independent<br/>after clone"| H_OUT
  end
  subgraph ALT["Planned: tailnet-3a.4.1 (Alternates)"]
    direction TB
    A_LOCK["`**Host Admission Lock**<br/>Serializes opens through publish`"]
    A_STORE["`**Protected Bare Store**<br/>~/.sase/git-object-stores/v1`"]
    A_CLONE["`**Borrower Clone**<br/>objects/info/alternates + pin file`"]
    A_RISK["`**Coupled Lifecycle**<br/>Needs repair, dissociation, 7d scan`"]
    A_LOCK -->|"2 network ops:<br/>fetch + reference clone"| A_STORE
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
  class H_FLOOR,H_CACHE,H_CLONE,H_OUT proposed
  style ALT fill:none,stroke:#C0392B
  style HLC fill:none,stroke:#2E7D4F
```

*Alternates create live cross-directory dependencies that require pins, nested borrower repair, and 7-day inventory-gated retirement, whereas a hardlinked bare mirror cache yields standalone clones so LRU eviction is always safe.*

### Evaluation matrix across all six options

| Option | Burst `.git` dedup (4× swarm) | Steady-state Apollo disk | Open latency (warm) | Offline full history (`/sase_repo`) | `apollo-disk-sweep` & SASE compatibility | Implementation complexity | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **A. `tailnet-3a.4.1` (Alternates + Pins)** | 1× `.git` | **Worse:** 7-day un-evictable bare stores | 2 network round-trips | Yes | High coupling (nested repair + inventory issues) | **Very high** (11+5 phases, 4 repos, ~4,000+ LOC) | **Reject / Supersede** |
| **B. Hardlinked Bare Mirror Cache (`--local` + `repack --geometric=2` + LRU)** | **1× `.git`** (exact same `df` savings on single FS) | **Best:** size-capped LRU + pressure eviction anytime | **1 fast fetch + ms hardlink** (`research`: 51 s -> ~3 s) | **Yes** (`git fsck --full` passes even if cache is deleted) | **100% transparent** (standard `.git/` dir, zero alternates) | **Low** (3 phases in `sase`, ~600 LOC) | **Recommended** |
| **C. `git worktree` from bare mirror** | 1× `.git` | Good, but deleting mirror breaks worktrees | Fast | Yes | **Broken:** `.git` is a gitfile, rejected by `apollo-disk-sweep` Guard #10 and 6+ SASE `.git` `is_dir()` checks; branch checkout collisions | Medium-high (rewrite `.git` checks + detached HEAD handling) | **Reject** |
| **D. Partial (`--filter=blob:none`) / Shallow (`--depth=1`)** | **None** (4× downloads of HEAD blobs + trees/commits) | Moderate | Slow on `git log -p` / `blame` (lazy fetches) | **Violates `/sase_repo` contract**; fails offline | Compatible | Low | **Reject as primary** |
| **E. Shared Read-Only Checkout (`--read-only`)** | 1× `.git` **and** 1× worktree | Best | Instant | Yes | **Breaks write isolation**, `/sase_final` dirty attribution, builds/indexes if used as default | Medium (only viable as explicit opt-in flag later) | **Defer** (optional future follow-up if worktrees dominate) |
| **F. Sweeper + `tailnet-3e` + bigger disk only** | **None** (35 GB burst still happens in 10 min) | Good (once `tailnet-3e` fixed) | Still 51 s for `research`, 4× GitHub clones | Yes | Existing | Minimal | **Insufficient alone** (still need `tailnet-3e`!) |

### Experimental verification of Option B (Hardlinked Bare Mirror Cache)

Tested directly on this host (`ext4`, Git `2.47.3`) using a 5 MiB binary pack fixture:

1. **Cold bare mirror + hardlink clone:** `git clone --bare <remote> <cache>` followed by `git clone --local <cache> <clone1>` and `git remote set-url origin <remote>` hardlinked the 5.24 MB packfile (`ino=1705711`, `st_nlink` incremented `2 -> 3`), preserved `origin/main` upstream tracking, and set `origin` to the real remote.
2. **Incremental fetch + geometric repack preserves the shared base inode:** After pushing a new commit and deleting tag `v1` on the remote, refreshing `<cache>` via `git fetch --prune <remote> +refs/heads/*:refs/heads/* +refs/tags/*:refs/tags/*` and running `git repack --geometric=2 -d -q` created a tiny 256-byte incremental pack while keeping the 5.24 MB base pack on the **exact same inode (`ino=1705711`)**. Cloning `<clone2>` via `git clone --local <cache> <clone2>` hardlinked **both** packs (`st_nlink=4` on `ino=1705711`), so `cache`, `clone1`, and `clone2` all shared one physical base pack on disk.
3. **Cache deletion while clones are live is 100% safe:** Running `rm -rf <cache>` immediately left both `<clone1>` and `<clone2>` passing `git fsck --full`, with `clone1` still holding its old `v1` tag / initial commit offline, `clone2` at `v2`, and **no `objects/info/alternates` file in either clone**.
4. **Default-branch switches and empty repos:** Syncing `<cache>/HEAD` via `git ls-remote --symref <remote> HEAD` + `git symbolic-ref HEAD <ref>` checked out the newly switched `develop` branch on subsequent clones; empty (unborn-HEAD) repositories cloned and passed `git rev-parse --is-inside-work-tree` cleanly.

### Stress-testing Option B's edge cases

- **Cross-filesystem layouts:** Apollo (`/dev/vda1`), Athena (`/dev/nvme0n1p2`), and macOS (APFS Data volume) all place `$HOME`, `~/.cache/sase`, and `~/.local/state/sase/workspaces` on one filesystem, so hardlinks always succeed. If a user sets `workspace.root` to an absolute path on a different mount (`st_dev` mismatch), resolve the mirror root to `<workspace_root>/.git-mirrors/v1` so mirrors remain on the same device as workspace clones. On filesystems without hardlink support (e.g., FAT/FUSE), `git clone --local` falls back cleanly to copying packs — zero corruption, zero cross-device reservation state.
- **Preventing `git gc` from un-sharing hardlinks:** Set `gc.auto=0` and `maintenance.auto=false` on both the bare mirror and every materialized clone (before any `git fetch`), plus `transfer.unpackLimit=1` and `core.hooksPath=/dev/null` on the bare mirror so fetches land as compact packfiles rather than thousands of loose-object inodes. Trigger `git repack --geometric=2 -d -q` inside the bare mirror only when pack count exceeds a threshold (e.g., `> 12`), keeping the giant base pack's inode stable across weeks of fetches.
- **Concurrent opens & eviction locking:** Use one flat lockfile per cache key outside the mirror directory (`~/.cache/sase/git-mirrors/v1/.locks/<sha256>.lock`):
  - Cold clone / `git fetch` / geometric repack acquires `flock(LOCK_EX)`.
  - `git clone --local` downgrades to `flock(LOCK_SH)` so multiple swarm workers hardlink & check out their working trees in parallel!
  - LRU / pressure eviction tries `flock(LOCK_EX | LOCK_NB)`: if busy, skip; otherwise `os.rename(<mirror>, <evict-tmp>)` and `shutil.rmtree`. Because already-finished clones hold POSIX hardlinks, evicting 1 ms after `LOCK_SH` releases is completely safe.
- **Authentication & freshness:** Always run `git fetch` against the real remote (SSH then HTTPS, using `sase-github`'s `ws_external_git_source`) before serving a clone from the mirror. An up-to-date incremental fetch takes ~0.3–0.5 s, guarantees zero staleness, and ensures a cache hit **never** bypasses remote authentication! (And if a cache mirror is corrupt, delete & re-clone the mirror under `LOCK_EX` — safe because live clones are independent — or fall back to direct standalone `git clone`.)
- **`apollo-disk-sweep` compatibility:** Confirmed in `hosts/apollo/disk-sweep/bin/apollo-disk-sweep`: (a) `~/.cache/sase/**` is already in the sweeper's denylist, so the sweeper never touches the mirror cache; (b) `sidecars` requires a real top-level `.git` directory (which `git clone --local` produces) and does **not** skip hardlinked packs (`st_nlink != 1` skipping applies only to `plan_tmp` and `cargo-deps`).
- **`sase disk list` accounting:** `sase disk list` runs per-row `du -skx`, so a naive mirror row + workspace rows will count shared hardlinked packs in each separate row (just as `linked/sase-core` already does today). Label the `cache/git-mirrors` row clearly as shared cache bytes (and optionally report exclusive `st_nlink == 1` bytes alongside total bytes in `sase disk list` / `sase disk reap`, matching `_git_objects_git.py:159`).

---

## 5. Explicit Requirement Adjustments

Every change from `tailnet-3a.4` / `tailnet-3a.4.1` is called out explicitly below:

| Requirement | `tailnet-3a.4.1` original | Adjusted requirement | Justification |
| --- | --- | --- | --- |
| **Shared-object mechanism** | Git `objects/info/alternates` + hardlink pin files + cross-device reservations | **Hardlinked bare mirror cache (`git clone --local` + `repack --geometric=2`)** | Same 1× pack bytes on `df`; eliminates broken borrowers, pin files, cross-device reservations, nested repair, and inventory-gated retirement. |
| **Primary-backed `linked` & `external/projects`** | Extend `alternates` + `lender.rs` validation into `sase/repos/` | **Keep Git's existing `--local` hardlinking; set `gc.auto=0` & `maintenance.auto=false` before `git fetch`** | Live Athena `stat` proved these already hardlink (`st_nlink=4..29`); setting `gc.auto=0` prevents auto-GC from breaking links without adding nested alternates. |
| **Top-level workspace sharing** | Unchanged (`workspace.share_git_objects: true` alternates to primary) | **Keep unchanged** | Already works, tested, and bounded to 1 permanent primary per project. |
| **Cache location & eviction** | `~/.sase/git-object-stores/v1`; 7-day idle + host-wide zero-borrower scan | **`~/.cache/sase/git-mirrors/v1`** (or `<workspace_root>/.git-mirrors/v1` on split FS); **size-capped LRU (`workspace.git_mirror_cache_max_bytes`, e.g. 10 GiB on Apollo / 20 GiB default) + 7d TTL + pressure eviction** | Prevents 20–30 GB of dead one-off research bare stores from piling up for 7 days on Apollo; safe to evict anytime via POSIX refcounting. |
| **Free-space floor admission** | Host-wide blocking lock held through network clone + publication; 4-level lock hierarchy | **Lock-free `statvfs` (`f_bavail * f_frsize < floor`) preflight before new writes & retries** (+ per-repo `flock` on mirror key) | Preserves the 10 GiB circuit breaker (machine/user layers only, reuse allowed below floor) without serializing unrelated opens behind 10-minute network clones. |
| **Rust core boundary** | Add ~2,200 LOC (`admission.rs`, `lender.rs`, `retirement.rs`, `identity.rs`) to `sase-core` | **Keep mirror cache & `statvfs` floor in Python (`src/sase/workspace_provider/`); revert the unpinned `sase-core` policy commits** | Matches `decisions:rust-core-required` litmus test; eliminates PyO3 churn, `install-venv` build timeouts, and the `lender.rs` dead-code bug. |
| **Cache key scoping** | `v1/{user}/{machine}/{provider}/{host}/{owner}/{repo}` | **`v1/{provider}/{host}/{owner}/{repo}.git`** (and `v1/local/{hash}.git`) | Cache lives under user-private `0700` `~/.cache/sase/`; omitting `{user}/{machine}` prevents hostname changes/containers from orphaning mirrors. |
| **Cold seeding for `research` (and local primaries)** | Local bare copy for `research` only | **Cold-seed bare mirror via `git clone --bare --local <primary>` when a verified origin-matched primary exists on same `st_dev`, then `git fetch`** | Eliminates the initial 652 MB network download and cuts `sase repo open research` from 51 s to ~2–4 s with 0 extra pack bytes above primary. |
| **Nested borrower repair & `tailnet-3c` conversion** | Phase 5 (`workspace repair` for `sase/repos/`), `RepoInventoryIssue`, follow-up `tailnet-3c` | **Drop** | No nested alternates exist to break, repair, dissociate, or convert. |
| **Project ownership** | 11-phase epic inside `tailnet` | **3-phase epic in `sase`** + tiny ops follow-up in `tailnet`/`chezmoi` | Core storage logic belongs in `sase`; host config (`sase_apollo.yml`) and Apollo measurement stay decoupled in `tailnet`. |
| **Companion fix (ADDED)** | Not linked as prerequisite | **Prioritize `tailnet-3e`** (external clone last-copy inventory proof) | Unlocks 16.2 GB of Apollo sweeper reclamation immediately and completes the steady-state disk story alongside burst deduplication. |
| **Honest expectation (ADDED)** | Implies full fan-out compression for `research` | **Document `research`'s 56% `.png` worktree ceiling** (~820 MB/workspace); track optional sparse-checkout / media-offload separately if needed | Avoids conflating `.git` deduplication (44% of `research`) with working-tree image duplication. |

---

## 6. Recommended Solution & Execution Roadmap

### Step 0: Immediate cleanup & triage (before writing new code)

1. **Close `^verify-tailnet-3a-4`:** Confirmed no live breakage — `sase` (`76a9dce932`) never ratcheted past `50ef7144`, `sase-core`'s existing `plan.rs` (schema v3) is untouched, and `sase-github` `v0.2.26` (`006c810`) is backward-compatible and safe.
2. **Cancel `tailnet-3a.4.1` and the sharing recovery phases of `tailnet-3a.5` (`.5.2`, `.5.3`):** Release the 9+ waiting agents so they do not land an alternates-based design into `sase`. Let `tailnet-3a.5.5` (Apollo sweeper v1.3.0 timestamp-fix rollout) complete independently. Close `tailnet-3c` as superseded/unnecessary.
3. **Revert `de84c0a6` and `8263c2a2` in `sase-core`:** Cleanly remove the ~2,200 LOC of unpinned, unused policy code (and the `lender.rs` dead-code bug) before any release includes it.
4. **Keep `sase-github` `v0.2.26` (`006c810`):** Its `ws_external_git_source` optional hook is the exact provider interface needed below.
5. **Fix `tailnet-3e` in parallel:** Restore Apollo sweeper's ability to delete the sole remaining external clone (immediately freeing ~16.2 GB of idle externals).

### Step 1: Implement `^cached-repo-open` as a focused 3-phase epic in `sase`

Total estimated production footprint: **~500–700 LOC in Python** (all inside `sase`, zero `sase-core` or `sase-github` releases needed).

#### Phase 1 — Lock-free free-space floor & hardlink preservation for local clones
- Add `workspace.repo_clone_min_free_bytes` (nonnegative int, default `0`) to `src/sase/default_config.yml`, `config/sase.schema.json`, and `WorkspaceStore`. Load machine/user layers via `load_merged_config_for_local_path(None)` so project YAML cannot lower the host floor.
- Add a small helper (`src/sase/workspace_provider/clone_admission.py`, ~70 LOC): when `floor > 0`, probe `os.statvfs` (`f_bavail * f_frsize`) on the nearest existing ancestor of each destination (and mirror root when used). Refuse below floor or on probe error with actionable stderr, nonzero exit, empty stdout, and zero writes. Skip probes when `floor == 0` or on valid/dirty reuse of an existing checkout.
- Wire preflight into `repo_handler_open.py`, `repo_open_external.py`, `_linked_repo_workspaces.py` (including missing research primary bootstrap and replacement clones), and `repo_handler_path.py` (`--ensure`).
- In `src/sase/workspace_provider/_utils_checkout_clone.py` (`ensure_git_clone_at`), set `gc.auto=0` and `maintenance.auto=false` on newly created local clones **before** `git fetch --quiet` so existing `--local` hardlinks for `linked` and `external/projects` repos stay intact.

#### Phase 2 — Bare Mirror Cache (`src/sase/workspace_provider/git_mirror_cache.py`) & `sase disk` integration
- Add config keys:
  - `workspace.git_mirror_cache_enabled: true` (off switch)
  - `workspace.git_mirror_cache_max_bytes: 21474836480` (20 GiB default; `0` = unbounded)
  - `workspace.git_mirror_cache_ttl_days: 7`
- Cache root: `Path(xdg_cache_home) / "sase" / "git-mirrors" / "v1"` (`0700`); if a target destination has a different `st_dev`, fall back to `<workspace_root>/.git-mirrors/v1` so hardlinks stay same-device.
- Cache key: `v1/<provider>/<normalized_host>/<owner>/<repo>.git` (sanitized single components, credentials stripped, SSH/HTTPS aliases converge; local paths keyed by `v1/local/<sha256>.git`). Per-key lock at `.locks/<sha256>.lock`.
- Core flow (`clone_from_mirror(source, dest_staging, *, seed_primary=None)`):
  1. Acquire `LOCK_EX` on `.locks/<key_hash>.lock`.
  2. If mirror missing: initialize in `.tmp-<pid>-<uuid>`. If `seed_primary` is a verified origin-matched local checkout on the same `st_dev`, run `git clone --bare --local <seed_primary> <tmp>` then `git fetch --prune --prune-tags --atomic <url> +refs/heads/*:refs/heads/* +refs/tags/*:refs/tags/*`; otherwise `git clone --bare <url> <tmp>` (trying ordered SSH then HTTPS URLs with provider timeout). Configure `gc.auto=0`, `maintenance.auto=false`, `transfer.unpackLimit=1`, `core.hooksPath=/dev/null`, write `.sase-mirror.json` (`canonical_name`, `last_used_at`, `created_at`), and atomically `os.replace` to `<mirror>.git`.
  3. If mirror exists: run `git fetch --prune --prune-tags --atomic <url> +refs/heads/*:refs/heads/* +refs/tags/*:refs/tags/*`, update `HEAD` symref from `git ls-remote --symref <url> HEAD`, update `last_used_at`, and run `git repack --geometric=2 -d -q` if pack count `> 12`. If mirror is corrupt, rename aside & re-clone cleanly under `LOCK_EX`.
  4. Downgrade lock to `LOCK_SH`; run `git clone --local <mirror>.git <dest_staging>`; set `remote.origin.url` to `<selected_url>`, `gc.auto=0`, `maintenance.auto=false`; release `LOCK_SH`.
  5. Best-effort bounded LRU trim (only taking `LOCK_EX | LOCK_NB` on oldest idle mirrors exceeding `max_bytes`; never blocking the open).
- Add `cache/git-mirrors` row to `src/sase/core/disk_footprint_inventory_rows.py` and an owner reap step to `src/sase/core/disk_footprint_reap.py` (evict mirrors past `ttl_days` or over `max_bytes`, plus stale `.tmp-*` / `.evict-*` dirs; under disk pressure, allow aggressive LRU trim down to 0 because all clones are standalone!).

#### Phase 3 — Wire `gh:` externals & `research` sidecars + end-to-end verification & docs
- Register optional `ws_external_git_source` hookspec in `src/sase/workspace_provider/_hookspec.py`, manager, and registry.
- In `src/sase/main/repo_open_external.py`: when `git_mirror_cache_enabled` is true and `ws_external_git_source` returns a valid source mapping for the scheme, materialize via `clone_from_mirror` inside `_atomic_external_clone`. Fall back to `ws_clone_external_repo` when the hook is absent (older plugins / other schemes) or when caching is disabled.
- In `src/sase/_linked_repo_workspaces.py` (`_materialize_remote_identified_sidecar`) and `sdd/_store_link.py`: for eligible on-demand sidecars (`research`), use `clone_from_mirror(..., seed_primary=primary_dir)` inside the existing clone publication transaction — replacing `--reference-if-able ... --dissociate` and keeping `beads`/`plans` untouched.
- End-to-end multi-process tests with local bare fixture remotes: 4 concurrent workers opening the same `gh:` repo and `research` sidecar, verifying shared pack inodes (`st_nlink >= 5`, 1× allocated pack bytes), independent branches/commits/tags, default-branch switch, force-push + tag deletion, deleting the mirror cache while clones are live (`git fsck --full`), low-space refusal, dirty reopen below floor, and `sase disk reap --apply`.
- Refresh generated config schema and update `docs/reference/config/workspace-behavior.md`, `docs/reference/agents/workspaces.md`, and `docs/reference/disk-cleanup.md`.

### Step 2: Lightweight Apollo ops rollout (separate `tailnet` + `chezmoi` task)

- Run normal `sase update` on Apollo once the 3-phase `sase` epic lands.
- In `chezmoi` `home/dot_config/sase/sase_apollo.yml`, set:
  ```yaml
  workspace:
    repo_clone_min_free_bytes: 10737418240  # 10 GiB (Apollo warn_free)
    git_mirror_cache_max_bytes: 10737418240 # 10 GiB bounded LRU cap
  ```
- Verify on Apollo with a controlled 2-worker research open comparing `git_mirror_cache_enabled: false` vs `true` (measuring both allocated `st_blocks` deduplicated by inode and wall-clock time), then close `tailnet-2` and `^cached-repo-open`.
