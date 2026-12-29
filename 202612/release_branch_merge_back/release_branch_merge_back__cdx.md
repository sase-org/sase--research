# Should SASE merge the release branch back?

**No. Every change in v0.20.0 reached `master`.** Both fixes started on
`master`. The release copied them, and `master` later took the six version
files in one commit. Merging would add no missing fix and could hide unshipped
work from the next release notes.

**A future fix could slip through.** Land it on `master` first, then pick it
into the release. Before the next cut, fix `sase-27o` so `release_cut`
rejects code found only on the release branch.

```mermaid
---
title: "Where did the four v0.20.0 commits go?"
accTitle: "The two histories of SASE 0.20.0"
accDescr: "Master and the release share a base. Both fixes started on master. The release added two version commits and copies of both fixes. Master took the six version files in one commit."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 42
    wrappingWidth: 255
---
flowchart TD
  B["`**Shared base**<br/>314a642d83`"]
  W["`**New work**<br/>9 commits`"]
  V["`**Version and core pin**<br/>60789c4 + 11db3e2`"]
  M1["`**Install check**<br/>c3bc6d6`"]
  R1["`**Install check**<br/>62c0c24 · first freeze`"]
  M2["`**Coverage timeout**<br/>cb5a370`"]
  R2["`**Coverage timeout**<br/>777a483 · tag v0.20.0`"]
  C["`**Version copy-back**<br/>7c4c9e0 · six files`"]
  B -->|master| W
  B -->|release| V
  W --> M1
  V --> R1
  M1 -->|24 more commits| M2
  R1 -->|second freeze| R2
  M2 -->|19 more commits| C
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class B,W muted
  class V,C focus
  class M1,M2,R1,R2 outcome
```

*Read down for ancestry and across for matching fixes. The two blue boxes
contain identical version files despite the different commit IDs.*

## How I checked all ten changed files

The [tag](https://github.com/sase-org/sase/commit/777a4833fd7f67a2004a68154485ae00cbede799)
points to `release/v0.20.0-2`. The first freeze lacks the timeout fix.
Neither tip is an ancestor of `master`, which explains why `git describe --tags`
still found v0.19.0 on `master` at `095228b070`.

| `git cherry -v origin/master v0.20.0` | What the file comparison showed |
| --- | --- |
| Two `-` marks for matching fixes | Both workflows and both tests matched their originals byte for byte at the respective fixes. |
| Two `+` marks for the version commits | Git compared each separately. All [six files](https://github.com/sase-org/sase/blob/095228b070ab7bfa3f1057a3291ad09af555b7ab/tools/_release_cut_git.py#L32-L40) matched the [single copy-back commit](https://github.com/sase-org/sase/commit/7c4c9e074f2f9626437d5eea3596638d1da16f40), including the core dependency pin. |

From the shared base to the tag, the **only change under `src/`** was the
version string in `src/sase/__init__.py`.

## Why merging risks the next changelog

The [release policy](https://github.com/sase-org/sase/blob/095228b070ab7bfa3f1057a3291ad09af555b7ab/docs/contribute/release-train.md#cut-a-release)
(`decisions:frozen-commit-releases`) keeps `master` open during testing.
For SASE’s single package, [release-please stops](https://github.com/googleapis/release-please/blob/709df69c70609f7125b44a868e6a0298f512f054/src/manifest.ts#L661-L692)
when it sees **either** the released commit **or** the
[configured base](https://github.com/sase-org/sase/blob/095228b070ab7bfa3f1057a3291ad09af555b7ab/release-please-config.json#L4), whichever comes first.
Merging the tagged branch puts the released commit in that search.

```mermaid
---
title: "What would disappear from the 0.20.1 draft?"
accTitle: "Impact of merging v0.20.0 on the next changelog"
accDescr: "Of 35 skipped commits, seven have no draft entry. Of the 28 listed, two fixes already shipped and 26 changes have yet to ship."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 20
    wrappingWidth: 275
---
flowchart TD
  S["`**35 skipped commits**<br/>Older than the tagged commit`"]
  L["`**28 draft entries**<br/>Missing after a merge`"]
  O["`**7 internal changes**<br/>5 tests · 2 refactors`"]
  U["`**26 unshipped changes**<br/>20 features · 3 fixes · 3 docs`"]
  F["`**2 repeated fixes**<br/>Install check · timeout`"]
  S -->|Listed in the draft| L
  S -->|Already omitted| O
  L -->|New| U
  L -->|Shipped in 0.20.0| F
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class S,L focus
  class O,F muted
  class U risk
```

*Of the 25 features and fixes [Claude counted](release_branch_merge_back__cld.md),
23 had yet to ship. The other two were already in v0.20.0.*

I ran the [v5 action’s commit loop](https://github.com/googleapis/release-please-action/blob/27f1e904f8f8f51ba798e71484ab92895a74d0dc/dist/index.js#L35362-L35402)
on local Git history. It read **73** commits from `095228b070` back to the base,
and **38** with `git rev-list 095228b070 v0.20.0`. I matched the
35 skipped IDs to the [0.20.1 draft](https://github.com/sase-org/sase/blob/6605c67c5f40e73d64e27db7f7ba19ef20bb893a/CHANGELOG.md#L3-L78).
This models a merge using local Git ordering. I made no merge and ran no GitHub workflow.

## One more way to miss a fix

I agree with Claude’s recommendation. I also found that the **default release
PR head** has the same gap as `--commit`. I simulated `master` one commit behind
at `3c5182b094` while keeping draft `6605c67c5f` fixed. This left
18 source files changed only on the candidate side. With the lock version aligned
in memory and the external core check stubbed, [`build_candidate`](https://github.com/sase-org/sase/blob/095228b070ab7bfa3f1057a3291ad09af555b7ab/tools/_release_cut_facts.py#L141-L208)
raised no warning or blocker for either the default head or `--commit`.
`--pick` refused the same change. The real `master` contains it.

Until `sase-27o` lands, run `git cherry -v origin/master <candidate>` before
tagging. Inspect each `+` diff and review any merge commits separately.
Stop for any unexplained change, even inside a version file. Land repairs on
`master`, then freeze and rehearse again.
