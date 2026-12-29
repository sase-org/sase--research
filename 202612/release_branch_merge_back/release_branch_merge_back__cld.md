# Should We Merge the Release Branch Into master?

**No. Nothing in 0.20.0 is missing from `master`.** The worry is reasonable, because the branch is never merged. But everything on it was copied, in one direction or the other. Merging would add no code, and it would drop 25 features and fixes from the 0.20.1 release notes.

There is one real gap for future releases. The release tool can still accept a fix that exists only on the release branch. I filed that as `sase-27o`, a small fix worth landing before the next release.

## Is any release code missing from master?

```mermaid
---
title: "Is any v0.20.0 code missing from master?"
accTitle: "How each v0.20.0 release commit relates to master"
accDescr: "Both repairs landed on master first and were then copied to the release branch. The version bump was made on the release branch and then copied to master. Nothing is left only on the release branch."
config:
  layout: dagre
  flowchart:
    rankSpacing: 26
    nodeSpacing: 60
    wrappingWidth: 260
    subGraphTitleMargin:
      top: 6
      bottom: 14
---
flowchart TB
  subgraph M["master"]
    direction TB
    BASE["`**Frozen base**<br/>314a642d83`"]
    FIX["`**Two repairs**<br/>c3bc6d61d4, cb5a3708e2`"]
    COPY["`**Version bump, copied**<br/>7c4c9e074f`"]
    BASE --> FIX --> COPY
  end
  subgraph R["Release branch, never merged"]
    direction TB
    BUMP["`**Version bump**<br/>60789c40e2, 11db3e2829`"]
    PICK["`**Same two repairs**<br/>62c0c245fc, 777a4833fd`"]
    TAG["`**v0.20.0 on PyPI**`"]
    BUMP --> PICK --> TAG
  end
  BASE -->|"branch"| BUMP
  FIX -.->|"copied: same patch"| PICK
  TAG -.->|"copied: same six files"| COPY
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class BASE,FIX,COPY focus
  class BUMP,PICK,TAG outcome
  style M fill:none,stroke:#3B78C2
  style R fill:none,stroke:#2E7D4F
```

*Repairs go to `master` first and are copied to the release. The version bump goes the other way.*

The release branch has four commits that are not in `master`'s history. All four are there as copies:

| On the release branch | What it is | On `master` |
| --- | --- | --- |
| `60789c40e2`, `11db3e2829` | Version bump and changelog, six files | Copied in `7c4c9e074f`; all six files are identical |
| `62c0c245fc` | Fix for the PyPI install check | `c3bc6d61d4`, the same patch |
| `777a4833fd` | Longer time limit for the Python 3.12 tests | `cb5a3708e2`, the same patch |

**Under `src/`, 0.20.0 differs from its `master` starting point by one line: the version number.** Two other files the branch touched now differ, but only because `master` changed them again later: `release.yml` and its test file.

## What would merging change?

```mermaid
---
title: "What would merging do to the 0.20.1 notes?"
accTitle: "Release notes after a merge versus after a copy"
accDescr: "release-please reads master from the newest commit backwards. If v0.20.0 were merged, it would stop at the tag and miss 35 older commits. With the copy it reads all 73 commits back to the frozen base."
config:
  layout: dagre
  flowchart:
    rankSpacing: 24
    nodeSpacing: 40
    wrappingWidth: 260
    subGraphTitleMargin:
      top: 6
      bottom: 14
---
flowchart TB
  subgraph C["Copied, as today"]
    direction TB
    C1["`**All 73 new commits**<br/>read for the notes`"]
    C2["`**Frozen base**<br/>release-please stops here`"]
    C1 -->|"then older"| C2
  end
  subgraph G["If merged"]
    direction TB
    G1["`**38 newest commits**<br/>read for the notes`"]
    G2["`**v0.20.0 tag**<br/>release-please stops here`"]
    G3["`**35 older commits lost**<br/>25 are features or fixes`"]
    G1 -->|"then older"| G2
    G2 -.->|"never read"| G3
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class G1,G2,C2 focus
  class C1 outcome
  class G3 risk
  style G fill:none,stroke:#3B78C2
  style C fill:none,stroke:#3B78C2
```

*After a merge, release-please would stop at the v0.20.0 tag and never read the 35 commits that landed between the freeze and the tagged commit.*

| | Copy (today) | Merge |
| --- | --- | --- |
| Code added to `master` | None missing | None |
| 0.20.1 release notes | All 25 features and fixes are listed | Those 25 disappear |
| Next version number | Based on every change | Could be too low if a breaking change is missed |
| `git describe`, used for the TUI version label | Misses the tag, so the label is stale | Finds the tag |

The label is the only thing a merge would help. `sase-27h` is already fixing it without a merge.

## The gap to close

The rule that keeps this safe is **"land the repair on `master` first."** `tools/release_cut` enforces it on only one of its two paths:

| How a repair gets into a release | If it is not on `master` |
| --- | --- |
| `--pick <sha>` | Refused: "land the repair there first" |
| `--commit <sha>`, a hand-made candidate | **Accepted, with no warning** |

A fix that got in through `--commit` would ship to PyPI and be missing from `master` and from the next release. That is exactly what you are worried about. It has not happened.

The fix is to refuse any candidate commit that is not on `master`, unless it touches only the six version files. I tried that rule without changing the tool. It passed v0.20.0 and the open 0.20.1 release PR, and it refused a made-up branch-only fix.

## Recommendation

1. **Keep copying. Don't merge the release branch, the tag or the release PR.** This is what `decisions:frozen-commit-releases` says.
2. **Land `sase-27o` before the next release** (`sase-274`).
3. **Reconsider only if we replace release-please.** The loss comes from how it reads history, not from merging as such.

The two `release/v0.20.0*` branches can stay or go. The v0.20.0 tag keeps all of their commits.

## How I checked

Checked on 2026-12-29 against `master` at `095228b070`.

| Claim | Evidence |
| --- | --- |
| Repairs are the same patch | `git cherry origin/master v0.20.0` marks both as already applied |
| Version files match | `git diff` of the six files, v0.20.0 against `master`, is empty |
| 35 commits would be lost, 25 of them features or fixes | I built the merge as a loose commit on no branch, then listed history newest first down to the tag. One test file conflicts |
| Copying keeps them | All 25 are in the changelog on the open 0.20.1 release PR |
| `--commit` skips the check | Ran `build_candidate` on a made-up commit. It reported nothing about the extra commit |

- **Not run by me:** release-please on a real merge. An [earlier report](../sase_release_train_frozen_commit/sase_release_train_frozen_commit.md#why-copy-the-version-bump) ran it on scratch repos and saw the same loss, even with `last-release-sha` set.
- **Known cost of copying:** the two repairs are listed again in the 0.20.1 notes.
- **Scope:** `sase` only. v0.20.0 is the first release tag that is not in `master`'s history; the 36 before it are.

Related: `bead:sase-27n` (this question), `bead:sase-264` (the release train), `bead:sase-27g` (the stale label), `docs/contribute/release-train.md`.
