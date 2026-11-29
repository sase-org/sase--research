# Diagram proposals: Athena's overnight notifications: a half-onboarded `roost` project paging hourly, one amplifier bug, and the real issues hiding behind the noise

Proposals for the swarm linker, not a report. Each diagram restates only what the source
report says.

```yaml
source: research:202611/athena_roost_sidecar_notification_storm/athena_roost_sidecar_notification_storm__final.md
producer: research.6s.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams; Puppeteer --no-sandbox"
```

## standing-cause-memory

```yaml
anchor: |-
  digest dedup is `axe-error-digest:<interval_id>`, unique per hour, so an unchanged
question: |-
  How would standing-cause memory change repeated paging?
illustrates: |-
  Standing-cause memory would keep unchanged causes in one `(job, signature)` row, honor the preview's dismissal, and clear on recovery instead of creating hourly priority rows.
caption: "Today both channels announce unavailable sources; proposed standing-cause memory updates one row, honors dismissal, and clears it on recovery."
review: "844.502×661 px, fit 77.3%; reader question, labels, arrowheads, routing, source trace, and visual checks passed; 1 revision"
```

```mermaid
---
title: "How would standing-cause memory change paging?"
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 12
    wrappingWidth: 150
---
flowchart LR
  subgraph TODAY["Today: two channels"]
    direction TB
    TCAUSE["`**Unavailable sources**<br/>Retention pauses`"]
    TPREVIEW["`**Preview row**<br/>Quiet +1; dismissal respected`"]
    TDIGEST["`**Hourly digest**<br/>Fresh interval key`"]
    TPAGE["`**New priority row**<br/>Toast, bell, Telegram`"]
    TCAUSE -->|publishes| TPREVIEW
    TCAUSE -->|sets check_error| TDIGEST
    TDIGEST -->|every hour| TPAGE
  end
  subgraph PROPOSAL["Proposed: one standing row"]
    direction TB
    PCAUSE["`**Same cause**<br/>Key: job + signature`"]
    PALERT["`**Standing row**<br/>Honors episode dismissal`"]
    PCLEAR["`**Standing row**<br/>Cleared`"]
    PCAUSE -.->|opens once| PALERT
    PALERT -.->|"repeat: +1"| PALERT
    PALERT -.->|recovery| PCLEAR
  end
  TODAY ~~~ PROPOSAL
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class TCAUSE,TPREVIEW focus
  class TDIGEST,TPAGE risk
  class PCAUSE,PALERT,PCLEAR outcome
  class PCAUSE,PALERT,PCLEAR proposed
  style TODAY fill:none,stroke:#3B78C2
  style PROPOSAL fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

## remote-attention-echo

```yaml
anchor: |-
  the revision hashes the summary text, which each `[+N]` corroboration changes.
question: |-
  Why can one locally available bead keep generating remote Telegram pushes?
illustrates: |-
  Remote-attention exports git-synced bead gates with attention metadata that bypasses the beads-tab quiet rule, while corroboration changes the summary revision and resurfaces the same row.
caption: "Either export or corroboration can trigger a remote push; attention metadata bypasses the beads-tab quiet rule."
review: "511.055×942 px, fit 94.8%; reader question, labels, arrowheads, routing, source trace, and visual checks passed; 0 revisions"
```

```mermaid
---
title: "Why does one bead keep triggering remote pushes?"
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 24
    wrappingWidth: 200
---
flowchart TD
  BEAD["`**Bead gate**<br/>Already available locally`"]
  EXPORT["`**Fleet Gate**<br/>Exports the bead gate`"]
  CORROBORATE["`**Later corroboration**<br/>Summary gains [+N]`"]
  REVISION["`**Changed revision**<br/>Summary hash changes`"]
  RESET["`**Refresh remote row**<br/>Reset read and dismissed`"]
  ROW["`**Remote attention row**<br/>Forced attention panel and tags`"]
  PUSH["`**Telegram push**<br/>Repeated for the same bead`"]
  BEAD -->|exported as| EXPORT
  EXPORT -->|initial arrival| ROW
  CORROBORATE -->|changes| REVISION
  REVISION -->|triggers| RESET
  RESET -->|resurfaces same row| ROW
  ROW -->|bypasses beads-tab quiet rule| PUSH
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class BEAD,EXPORT,CORROBORATE,REVISION focus
  class RESET,ROW,PUSH risk
```

## publication-alert-clearing

```yaml
anchor: |-
  appends "cleared at …" but never calls `mark_dismissed()` (unlike the Telegram
question: |-
  Why can a recovered publication problem leave both a standing alert and a digest notification?
illustrates: |-
  Publication standing alerts append cleared text without dismissal, while both opening and clearing also increment summary.errors and announce through the axe digest.
caption: "Either opening or clearing feeds the digest; the recovered publication alert remains undismissed because clearing only appends text."
review: "592.323×718 px, fit 100.0%; reader question, labels, arrowheads, routing, source trace, and visual checks passed; 0 revisions"
```

```mermaid
---
title: "Why can a recovered publication fault leave alerts?"
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 22
    wrappingWidth: 200
---
flowchart TD
  FAILURE["`**Publication failure**<br/>First attempt`"]
  OPEN["`**Standing alert**<br/>Opens immediately`"]
  CLEARED["`**Standing alert**<br/>Appends cleared-at text`"]
  VISIBLE["`**Standing alert**<br/>Remains undismissed`"]
  DIGEST["`**Axe error digest**<br/>Also announces transitions`"]
  FAILURE -->|opens| OPEN
  OPEN -->|problem recovers| CLEARED
  CLEARED -->|no dismissal call| VISIBLE
  OPEN -->|opening adds an error count| DIGEST
  CLEARED -->|clearing adds an error count| DIGEST
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class FAILURE,OPEN focus
  class CLEARED outcome
  class VISIBLE,DIGEST risk
```
