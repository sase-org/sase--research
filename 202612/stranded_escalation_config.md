# Stranded escalations: misconfigured or broken?

> **Research query:** Is something just not configured correctly here, or is the
> implementation incorrect? Only `@xlarge` models should be able to leave beads stranded,
> but `sase-1yx.5` (`@medium`) and `bob-cli-104.5` (`@small`) both stranded their beads.

_Research report · 2026-12-16 · evidence: sase `ee07496874` and sase-core source; live athena
and apollo state (merged config, `escalation_chop` run results, escalation incident ledger,
stranded-work reducer) at about 13:30 EST. Context: `~/bob/sase.md#^fix-stranded-escalate`._

## Short answer

**It's configuration, not a bug.** Stranded-work escalation is fully implemented, but it
**ships switched off**: `escalation.strand_chop_enabled` defaults to `false`, and neither
athena nor apollo overrides it. Every `escalation_chop` pass therefore exits before it
looks at a single stranded bead. The floor itself is already right
(`escalation.floors.strand: "@xlarge"`). Turning it on takes one setting:

```yaml
# chezmoi source: home/dot_config/sase/sase.yml (shared by athena and apollo)
escalation:
  strand_chop_enabled: true
```

The switch is off on purpose. The approved `escalation_floors` plan says: _"No beta flag.
The strand chop ships config-disabled (`escalation.strand_chop_enabled: false`)."_ Questions
and plan proposals went live straight away; the strand trigger needed a person to enable
it, and that never happened.

One expectation to adjust: escalation happens **after** the agent ends, not by blocking
`sase final`. A below-floor agent can still end with `bead_action: keep`. Within about
3 minutes the chop hands that bead to an `@xlarge` successor. The bead stays STRANDED only
if that successor strands too, which gives you the "only `@xlarge` leaves beads stranded"
rule.

## How a kept bead is supposed to escalate

```mermaid
---
title: "Why did a @small agent's kept bead stay stranded?"
accTitle: "Stranded-bead escalation path"
accDescr: "A below-floor agent ends with bead_action keep; the escalation chop exits early because strand_chop_enabled is false. When enabled, eligible leaves get one @xlarge successor."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TD
  A["`**@small agent ends: bead_action keep**<br/>bead open, no owner → STRANDED`"]
  C["`**escalation_chop**<br/>scheduled every 60 s`"]
  Q1{{"`**strand_chop_enabled?**`"}}
  OFF["`**Exit: strand_recovery_disabled**<br/>examined=0, nothing resumes bead`"]
  Q2{{"`**Eligible leaf?**`"}}
  ESC["`**@xlarge successor launched**<br/>same workspace, takes over`"]
  Q3{{"`**Successor strands too?**`"}}
  DONE["`**Bead closed**`"]
  HUMAN["`**Left STRANDED for you**<br/>resolve modal`"]
  A --> C --> Q1
  Q1 ==>|"false: your config today"| OFF
  Q1 -.->|"true: after the fix"| Q2
  Q2 -->|"yes"| ESC
  Q2 -->|"no: at/above @xlarge,<br/>crash cause, pre-cutoff"| HUMAN
  ESC --> Q3
  Q3 -->|"no"| DONE
  Q3 -->|"yes: 'already escalated'"| HUMAN
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class Q1,Q2,Q3 decision
  class ESC,DONE outcome
  class OFF risk
```

_Figure 1. Today every pass takes the red exit. With the switch on, an eligible
below-`@xlarge` leaf gets one `@xlarge` successor. Only an `@xlarge` strand, a crash-type
strand, or one from before the switch was turned on still reaches you. "Eligible" means:
cause `kept` or `unclosed`, last turn below the floor, not a pinned model, no live
owner, monitor, or gate, and 120 s of settle time passed._

## Evidence

| Check | Finding |
| --- | --- |
| Merged config on **athena** (`sase config show`) | `strand_chop_enabled: false`, `floors.strand: "@xlarge"` (all defaults) |
| Merged config on **apollo** | Same. No layer (user `sase.yml`, machine overlay, project `sase.yml`) has an `escalation:` key |
| `escalation_chop` runs on athena (all 10 retained, 13:23 → 13:33) | Every one: `reason: strand_recovery_disabled`, `examined: 0`, `projects: 0` |
| Escalation incident ledger on athena | **1** incident ever (a failed _question_ escalation); **0** strand incidents |
| Code path | `src/sase/scripts/sase_chop_escalation_chop.py:69`: `if not config.strand_chop_enabled: return …"strand_recovery_disabled"`, before projects are listed |

```mermaid
---
title: "What happened to bob-cli-104.5 on athena"
accTitle: "bob-cli-104.5 timeline"
accDescr: "The @small agent kept its bead at 13:16; every escalation_chop pass exited as disabled; Bryan resolved it manually at 13:28."
---
sequenceDiagram
  autonumber
  participant A as bob-cli-104.5<br/>(@small)
  participant H as Host/TUI
  participant C as escalation_chop
  participant B as Bryan
  A->>H: 13:16 keep
  H->>B: STRANDED
  loop every 60 s
    C->>C: disabled → exit
  end
  B->>A: 13:28 manual resolve
```

_Figure 2. `bob-cli-104.5` kept its bead at 13:16. Every chop pass logged from 13:23 to
13:28 exited as disabled, so the bead waited for your manual resolve at 13:28._

## Would these two have escalated with the switch on?

**Yes, by the policy's own rules.** Both beads were already resolved or closed by the time
I checked, so I couldn't evaluate them directly. Instead I ran the real eligibility check
(sase-core `strand_escalation_eligible`, read-only) against athena's live stranded set,
with the rollout cutoff ignored:

- **`bob-cli-104.5`** stranded with cause `kept` after a last turn at `@small` (codex
  `gpt-6-luna`). `%model:@small` does not count as a pin, because pinning needs a
  _typed_ prompt with a _concrete_ model. Live strands that look the same evaluate as
  eligible, for example `sase-1ra.9` (`@medium`, `gpt-6-luna`) and `sase-1qh.7`
  (`@small`).
- **`sase-1yx.5`** (`@medium`) qualifies the same way if its cause was `kept` or
  `unclosed`. It is closed now, so I couldn't recheck that.

Here is what the chop would decide for athena's 158 live stranded leaves:

| Outcome if enabled | Leaves | Why |
| --- | ---: | --- |
| **Escalate to `@xlarge`** (if the rollout cutoff didn't exclude them) | **88** | below floor, `kept`/`unclosed` |
| Left for you: already at or above `@xlarge` | 40 | `at_or_above_floor`, working as intended |
| Left for you: crash-type cause (`lost`, `failed`, `followup_failed`) | 20 | auto-restart owns these, by design |
| Skipped: last-turn artifacts missing | 10 | not enough facts to decide |

In other words, 88 of today's strands are below-floor strands that this switch exists to
prevent.

## What to expect after enabling

1. **The backlog is not swept.** The first pass arms a per-project rollout cutoff and
   launches nothing. Its result shows `reason: rollout_cutoff_armed`, which is a good
   way to confirm the switch took effect. The 88 older strands, mostly weeks-old `sase`
   beads, stay put. Use **Escalate** in the resolve modal for any you still care about.
2. **New strands recover in about 2–3 minutes.** That is 120 s of settle time plus up to
   60 s until the next pass. The chop submits at most one recovery per pass. The
   successor runs in the same workspace at the `@xlarge` floor, using the same provider
   first.
3. **Some strands still reach you, correctly.** These are `@xlarge` strands, an
   escalated successor that strands again (labelled "already escalated to `@xlarge`"),
   crash causes such as today's `bob-cli-107` (`lost`), and stopped, killed, or hijacked
   runs.
4. **One edit covers both machines.** Both read the chezmoi `sase.yml`, so edit it and
   run `chezmoi apply` on each.

## Small follow-up worth considering

The TUI banner says _"ended with bead_action keep; nothing resumes it"_ but not **why**. A
hint such as "strand escalation is off (`escalation.strand_chop_enabled`)" would have
answered this question from the screen. I have not filed it.
