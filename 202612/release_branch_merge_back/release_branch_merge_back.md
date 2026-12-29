# Should We Merge the Release Branch Back Into `master`?

**No — keep copying the version bump back, and do not merge the release branch, tag, or release PR.** Nothing in `v0.20.0` is missing from `master`: both release fixes landed on `master` first, and the six version/metadata files were copied back to `master` byte for byte. Merging would add zero code, conflict on a test file, and hide **26 unshipped changes** (20 features, 3 bug fixes, 3 docs) from the `0.20.1` release notes.

**One real safety gap matches your worry for future releases.** `tools/release_cut` enforces "land repairs on `master` first" only on `--pick <sha>`, not on `--commit <sha>` or the default release PR head. That has **not** caused any loss in `v0.20.0`, and `sase-27o` already tracks fixing it before the next release (`sase-274`).

## 1. Is any `v0.20.0` code missing from `master`?

**No.** Every one of the four commits on `v0.20.0` since its freeze base (`314a642d83`) is already represented on `master` — either as the exact same patch or as identical file contents:

```mermaid
---
title: "Is any v0.20.0 code missing from master?"
accTitle: "How every v0.20.0 release commit maps to master"
accDescr: "Both release fixes landed on master first and were cherry-picked onto the release branch. The version bump was made on the release branch and copied back to master in one commit. Nothing remains only on the release branch."
config:
  layout: dagre
  flowchart:
    rankSpacing: 30
    nodeSpacing: 52
    wrappingWidth: 240
    subGraphTitleMargin:
      top: 6
      bottom: 14
---
flowchart TB
  subgraph M["master (stays open)"]
    direction TB
    BASE["`**Frozen base**<br/>314a642`"]
    FIX1["`**Fix 1: PyPI install check**<br/>c3bc6d6`"]
    FIX2["`**Fix 2: Py3.12 timeout**<br/>cb5a370`"]
    COPY["`**Copy-back commit**<br/>7c4c9e0 · 6 version files`"]
    BASE -->|"+9 commits"| FIX1
    FIX1 -->|"+24 commits"| FIX2
    FIX2 -->|"+19 commits"| COPY
  end
  subgraph R["Release branch (never merged)"]
    direction TB
    BUMP["`**Version bump & metadata**<br/>60789c4 + 11db3e2 · 6 files`"]
    PICK1["`**Cherry-pick Fix 1**<br/>62c0c24 · release/v0.20.0`"]
    PICK2["`**Cherry-pick Fix 2**<br/>777a483 · tag v0.20.0`"]
    BUMP -->|"1st freeze"| PICK1
    PICK1 -->|"2nd freeze"| PICK2
  end
  BASE -->|"branch"| BUMP
  FIX1 -.->|"same patch"| PICK1
  FIX2 -.->|"same patch"| PICK2
  PICK2 -.->|"copy 6 files"| COPY
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class BASE muted
  class FIX1,FIX2,COPY focus
  class BUMP,PICK1,PICK2 outcome
  style M fill:none,stroke:#3B78C2
  style R fill:none,stroke:#2E7D4F
```

*Solid arrows show Git ancestry; dashed arrows show copied content. Repairs land on `master` first and copy to the release branch; the six version files go the other way.*

| Release commit (`git cherry -v origin/master v0.20.0`) | What changed | Where it lives on `master` |
| --- | --- | --- |
| `+ 60789c40e2`, `+ 11db3e2829` | Version bump, changelog, lockfile, release metadata (6 files) | Combined into [`7c4c9e074f`](https://github.com/sase-org/sase/commit/7c4c9e074f2f9626437d5eea3596638d1da16f40); all 6 files are byte-for-byte identical (`git cherry` marks `+` only because `7c4c9e074f` combines both commits plus `release-please-config.json`) |
| `- 62c0c245fc` (`release/v0.20.0`) | PyPI isolated-install verification (`release.yml` + test) | [`c3bc6d61d4`](https://github.com/sase-org/sase/commit/c3bc6d61d412d185af52f2585c02620c602fadb3), identical `git patch-id` |
| `- 777a4833fd` (`release/v0.20.0-2`, tag `v0.20.0`) | 150-minute Python 3.12 coverage timeout (`ci.yml` + test) | [`cb5a3708e2`](https://github.com/sase-org/sase/commit/cb5a3708e2961216fbb80388ee4f5a6c1039412e), identical `git patch-id` |

Across all 10 files touched between `314a642d83` and `v0.20.0`:

- **Under `src/`, only one line changed:** `__version__ = "0.19.0"` to `"0.20.0"` in `src/sase/__init__.py` (already identical on `master`).
- **Two workflow/test files differ from `v0.20.0` on `master` today** (`.github/workflows/release.yml` and `tests/test_github_actions_release.py`), solely because newer commits (`3a56633733`, `c07ab403f0`) updated them on `master` afterward.

## 2. Why we don't merge the release branch

SASE's release workflow (`.github/workflows/publish.yml`) runs `googleapis/release-please-action@v5` with `last-release-sha` pinned to the frozen base (`314a642d83`). When building the next changelog, `release-please` walks commits on `master` newest-first and stops at **whichever comes first**: the released commit (`v0.20.0`) or `last-release-sha`.

Because `v0.20.0` (`777a4833fd`) is **not** in `master`'s history today, `release-please` walks all **73 commits** back to `314a642d83`. Merging `v0.20.0` puts `777a4833fd` (committed a day after the freeze) into `master`'s history, making `release-please` stop after **38 commits** and silently skip the **35 older commits** that landed on `master` between the freeze and the second freeze's cherry-pick:

```mermaid
---
title: "What would merging v0.20.0 do to the 0.20.1 notes?"
accTitle: "release-please history walk after copy-back versus after merging v0.20.0"
accDescr: "With copy-back, release-please walks all 73 commits back to the frozen base and keeps all 26 unshipped changelog entries. If v0.20.0 is merged, release-please stops early at the tag after 38 commits and skips 35 older commits, dropping 26 unshipped entries."
config:
  layout: dagre
  flowchart:
    rankSpacing: 24
    nodeSpacing: 36
    wrappingWidth: 245
    subGraphTitleMargin:
      top: 6
      bottom: 14
---
flowchart TB
  subgraph C["Today: copy-back"]
    direction TB
    C_HEAD["`**Walk all 73 commits**<br/>Newest commit to base`"]
    C_STOP["`**Stop at frozen base**<br/>314a642 · last-release-sha`"]
    C_OUT["`**All 26 unshipped kept**<br/>2 shipped fixes repeat`"]
    C_HEAD -->|"walks back"| C_STOP
    C_STOP -->|"draft 0.20.1"| C_OUT
  end
  subgraph G["If v0.20.0 is merged"]
    direction TB
    G_HEAD["`**Walk 38 newer commits**<br/>Newest commit to tag`"]
    G_STOP["`**Stop early at v0.20.0**<br/>777a483 · tag in history`"]
    G_SKIP["`**35 older commits skipped**<br/>26 new · 2 shipped · 7 internal`"]
    G_LOST["`**26 unshipped entries lost**<br/>20 feat · 3 fix · 3 docs`"]
    G_HEAD -->|"walks back"| G_STOP
    G_STOP -.->|"never read"| G_SKIP
    G_SKIP -->|"dropped from notes"| G_LOST
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class C_HEAD,C_STOP,G_HEAD,G_STOP,G_SKIP focus
  class C_OUT outcome
  class G_LOST risk
  style C fill:none,stroke:#2E7D4F
  style G fill:none,stroke:#C0392B
```

*Merging `v0.20.0` causes `release-please` to stop early at the tag, dropping 26 unshipped changelog entries (20 features, 3 bug fixes, 3 docs) out of 35 skipped commits.*

| Trade-off | Copy-back (today) | Merging `v0.20.0` |
| --- | --- | --- |
| Missing code rescued into `master` | None (all already on `master`) | None — plus a merge conflict in `tests/test_github_actions_release.py` |
| `0.20.1` changelog & version bump | All **26 unshipped entries** included (the 2 already-shipped fixes repeat once — minor known cost) | **26 unshipped entries vanish** (20 features, 3 fixes, 3 docs); a skipped breaking change could also under-bump the next version |
| Dev version label (`git describe --tags`) | Misses `v0.20.0` and falls back to `v0.19.0` (the first unmerged tag of 37 `v*` tags) | Finds `v0.20.0`, **but `sase-27g` / `sase-27h` is already fixing the label cleanly without merging** |

## 3. The real guard gap to close (`sase-27o`)

The frozen-commit model stays safe only as long as every code change lands on `master` before entering a release. In [`tools/_release_cut_facts.py:build_candidate`](https://github.com/sase-org/sase/blob/095228b070ab7bfa3f1057a3291ad09af555b7ab/tools/_release_cut_facts.py#L141-L208), `release_cut` currently checks ancestry in only one direction (`left_out = missing_commits(sha, master)`):

| Candidate path in `tools/release_cut` | If candidate holds code not on `master` |
| --- | --- |
| `--pick <sha>` | **Refused** (`is_ancestor(original, master)` fails: *"land the repair there first"*) |
| `--commit <sha>` | **Accepted with no warning** — a release-only fix would ship to PyPI and vanish from `master` |
| Default release PR head (no `--commit`) | **Accepted with no warning** — shares the same unchecked `start` path |

**Fix tracked in `bead:sase-27o` (run `bead:sase-27p`):** in `build_candidate`, inspect `repo.missing_commits(master, sha)` (`git cherry origin/master <candidate>`) and refuse if any non-`master` commit touches files outside `VERSION_FILES`. Until `sase-27o` lands, run `git cherry -v origin/master <candidate>` before tagging and verify every `+` commit touches only version files.

## 4. Recommendation & open choices

1. **Keep copy-back (`decisions:frozen-commit-releases`); never merge the release branch, tag, or release PR.** Only revisit if SASE replaces `release-please` or tests `master` directly without freezing.
2. **Land `sase-27o` before the next cut (`sase-274`)** so `release_cut` enforces the `master`-first rule on both `--commit` and the default release PR head. Let `sase-27h` finish fixing the stale `v0.19.0` dev label (`sase-27g`).
3. **Optional cleanup (your choice):** remote branches `release/v0.20.0` and `release/v0.20.0-2` can be kept for audit or deleted — the `v0.20.0` tag already preserves every commit on them.

## Verification & sources

Verified on **2026-12-29** against `origin/master` (`095228b070`), tag `v0.20.0` (`777a4833fd`), copy-back (`7c4c9e074f`), and the open `0.20.1` release PR (`6605c67c5f`):

- `git cherry -v origin/master v0.20.0` + `git patch-id --stable` confirmed both fixes (`62c0c245fc` ↔ `c3bc6d61d4`, `777a4833fd` ↔ `cb5a3708e2`) have identical patches.
- `git diff v0.20.0 7c4c9e074f` and `git diff v0.20.0 origin/master` across all six `VERSION_FILES` returned empty; `git diff 314a642d83..v0.20.0 -- src/` changed only `__version__`.
- `git merge-tree --write-tree origin/master v0.20.0` conflicted in `tests/test_github_actions_release.py` (exit 1).
- Replaying the newest-first history walk from `095228b070` matched against `6605c67c5f:CHANGELOG.md` confirmed **73** commits total, **38** newer than `777a4833fd`, and **35** skipped (**28** in the `0.20.1` draft = **20** features + **3** unshipped fixes + **3** docs + **2** already-shipped fixes; plus **7** unlisted internal test/refactor commits). This is a local Git replay (no live merge or GitHub workflow was run); the [earlier frozen-commit report](../sase_release_train_frozen_commit/sase_release_train_frozen_commit.md#why-copy-the-version-bump) already confirmed the same loss with live `release-please` runs on scratch repos.
- Both Mermaid figures were rendered with `@mermaid-js/mermaid-cli@12.0.0` under the Highlights PDF config and visually inspected (`fig1`: 788 × 712 px, 82.8% fit; `fig2`: 685 × 652 px, 95.2% fit).

**Prior reports synthesized:** [Claude's report](release_branch_merge_back__cld.md) · [Codex's report](release_branch_merge_back__cdx.md) (Codex refined the 35-commit breakdown from 25 features/fixes to 26 unshipped draft entries + 2 already-shipped fixes and extended the `sase-27o` check gap to the default release PR head).

**Related:** `bead:sase-27n`, `bead:sase-27g`, `bead:sase-27h`, `bead:sase-27o`, `bead:sase-27p`, `bead:sase-274`, `bead:sase-264`, `decisions:frozen-commit-releases`, `docs/contribute/release-train.md`.
