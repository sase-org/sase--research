# Why Does the TUI Still Say v0.19.0 After 0.20.0 Shipped?

**The release worked; the label is wrong, and it is worth a small fix.** sase 0.20.0 is on PyPI, and your TUI already runs newer code than that. The title takes its version from the newest release tag in `master`'s history. The new release train never puts its tag there, so the title will stay on v0.19.0 after every future release until this is fixed. The fix is filed as `sase-27g`.

| | Title for the commit in your screenshot |
| --- | --- |
| Now | `sase tui (v0.19.0+1061.g6806c5d59)` |
| After the fix | `sase tui (v0.20.0+70.g6806c5d59)` |

The number after `+` counts the commits you have that the named release does not.

## What went wrong

```mermaid
---
title: "Why does the title say v0.19.0 when 0.20.0 shipped?"
accTitle: "Release tag placement versus master"
accDescr: "The v0.20.0 tag sits on a release branch that is never merged, so git describe from master walks past it to v0.19.0."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 30
    wrappingWidth: 260
    subGraphTitleMargin:
      top: 6
      bottom: 18
---
flowchart TB
  subgraph M["master"]
    direction TB
    T19["`**v0.19.0 tag**<br/>Nov 11, never published`"]
    BASE["`**Frozen base**<br/>314a642d83`"]
    COPY["`**Copy-back commit**<br/>declares 0.20.0, has no tag`"]
    HEAD["`**Your TUI**<br/>6806c5d59`"]
    T19 -->|"991 commits"| BASE
    BASE -->|"55 commits"| COPY
    COPY -->|"15 commits"| HEAD
  end
  subgraph R["Release branch"]
    T20["`**v0.20.0 tag**<br/>on PyPI, never merged`"]
  end
  BASE -->|"4 commits"| T20
  T20 -.->|"version files copied,<br/>history not joined"| COPY
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class BASE,COPY,HEAD focus
  class T20 outcome
  class T19 risk
  style M fill:none,stroke:#3B78C2
  style R fill:none,stroke:#2E7D4F
```

*The v0.20.0 tag is on a side branch, so a search back through `master` misses it and stops at v0.19.0.*

- **The tag placement is deliberate.** The release train tests and tags one frozen commit on its own branch, then copies only the version number back to `master` (`decisions:frozen-commit-releases`).
- **The label was not updated to match.** It runs `git describe`, which sees only tags in the current commit's history. It finds v0.19.0 and ignores the 0.20.0 declared in `pyproject.toml`.
- **The title is briefly right.** It starts as `v0.20.0`, then a background check replaces it with the git version.
- **v0.19.0 never shipped.** PyPI has no 0.19.0, and its GitHub release is a draft marked `[ABANDONED]`. The last version on PyPI before 0.20.0 was 0.18.1.

## What it affects

| Area | Effect |
| --- | --- |
| Code you are running | None. `master` has everything in 0.20.0, plus newer commits |
| Installs from PyPI | None. They show the installed version |
| Finding updates for a dev install | None. It counts commits against the remote branch |
| TUI title, `sase version`, `sase doctor`, update screens | Wrong release name on dev installs |
| Switching from dev to the PyPI release | The preview does not mark 0.20.0 as "down", though you would lose newer commits |

## Recommended fix

```mermaid
---
title: "How should the label pick its release?"
accTitle: "Proposed label rule"
accDescr: "Read the version declared at the commit. If its tag exists and is newer than the nearest ancestor tag, use it. Otherwise keep the nearest ancestor tag."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 40
    wrappingWidth: 260
---
flowchart TD
  D["`**Declared version**<br/>pyproject.toml at that commit`"]
  Q{{"`**Is its tag newer than<br/>the nearest one behind?**`"}}
  NEW["`**Use the declared tag**<br/>v0.20.0+70.g6806c5d59`"]
  OLD["`**Use the nearest tag behind**<br/>same as today`"]
  D --> Q
  Q -->|"Yes: frozen release"| NEW
  Q -->|"No, or no such tag"| OLD
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class D focus
  class Q decision
  class NEW,OLD outcome
```

*Use the version the commit declares when its tag is newer; otherwise keep today's behavior.*

The change belongs in `probe_git_metadata_at_ref` in `src/sase/version/_git.py`. I have not made it. I ran the rule as git commands on nine points in the repo's history: it corrected the three from the copy-back onward and left the other six unchanged. The two extra git calls took about 4 ms together.

| Alternative | Why not |
| --- | --- |
| Merge the tag into `master` | The release runbook forbids it: commits would go missing from the next release notes |
| Use the highest tag in the repo | An old checkout would claim to be the newest release |
| Always show the plain declared version | You could no longer see how far past the release you are |

**Until then:** start the TUI with `SASE_ACE_RELEASE_VERSION_TITLE=1` to show plain `v0.20.0`. This changes only the title.

## How I checked

All checks ran on 2026-12-29 on athena.

| Claim | Evidence |
| --- | --- |
| 0.20.0 is published | PyPI lists it as the latest version, uploaded 2026-12-29 00:42 UTC |
| 0.19.0 is not | PyPI returns 404 for it |
| The tag is not in `master` | `git merge-base --is-ancestor v0.20.0 HEAD` fails |
| The label ignores the declared version | `sase version -j` shows `source_version` 0.20.0 and `display_version` 0.19.0+1061.g6806c5d59 |
| The switch preview is affected | Its comparison function ranks today's label below 0.20.0, and the corrected label above it. I did not run a switch |

Related: `bead:sase-264` (the release train), `bead:sase-274` (the next release), `bead:sase-27g` (the fix).
