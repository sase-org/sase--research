# Diagram proposals: Usage "Trend" charts: show what is left, and whether it lasts

These proposals are for the swarm linker. Each diagram restates the lead report.

```yaml
source: research:202612/usage_trend_forecast_lanes/usage_trend_forecast_lanes__final.md
producer: research.sase-23k.image
check: "mmdc 12.0.0 with the PDF-mirroring config rendered 3 of 3 Mermaid diagrams"
```

## forecast-horizon

```yaml
anchor: |-
  only as far as the last reset or run-out that falls within one range length of now
question: |-
  When would the shared time axis extend past now, and which allowances would get a forecast?
illustrates: |-
  The proposed chart uses the last reset or run-out within one range length to set the shared horizon, then checks each allowance for a core projection.
caption: An upcoming reset or run-out can extend the shared axis even when an idle or unknown allowance has no forecast.
review: "651.818×872 px, fit 100.0%, question and visual checks passed, 1 revision"
```

```mermaid
---
title: "When would Trend show a forecast?"
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 14
    wrappingWidth: 240
---
flowchart TD
  PAST{{"`**Range already over?**`"}}
  HISTORY["`**History only**<br/>No “now” line`"]
  EVENT{{"`**Reset or run-out ahead?**`"}}
  STOP["`**Stop at now**<br/>No future columns`"]
  AXIS["`**Shared time axis**<br/>Ends at last such event`"]
  OUTLOOK{{"`**Allowance outlook?**`"}}
  BLANK["`**Blank future**<br/>Up to reset`"]
  DRAW["`**Forecast**<br/>Percent left`"]
  PAST -.->|Yes| HISTORY
  PAST -.->|No| EVENT
  EVENT -.->|"None within one<br/>range length"| STOP
  EVENT -.->|"Within one<br/>range length"| AXIS
  AXIS -.-> OUTLOOK
  OUTLOOK -.->|"Idle or unknown"| BLANK
  OUTLOOK -.->|"Core projection"| DRAW
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class PAST,EVENT,OUTLOOK decision
  class HISTORY,STOP,BLANK muted
  class AXIS,DRAW outcome
  class PAST,EVENT,OUTLOOK,HISTORY,STOP,BLANK,AXIS,DRAW proposed
```

## clipping-test

```yaml
anchor: |-
  It checks the chart before the table squeezes it
question: |-
  Why can the Trend test pass when the Admin Center hides the newest readings?
illustrates: |-
  The existing test checks the chart before the table squeezes it, while the proposal measures the available width first and tests the final printed page.
caption: Testing the printed page would catch clipping that the current test misses before table layout.
review: "647.734×505 px, fit 100.0%, question and visual checks passed, 1 revision"
```

```mermaid
---
title: "Why does the Trend test miss clipping?"
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 22
    wrappingWidth: 245
---
flowchart TB
  subgraph NEXT["Proposed layout"]
    direction TB
    TABLE2["`**Table**<br/>Sets column widths`"]
    CHART2["`**Chart**<br/>Fits the space available`"]
    PAGE2["`**Printed page**<br/>Check full chart and “now”`"]
    TABLE2 -.->|"Measured width"| CHART2
    CHART2 -.->|"Test widths 56 to 262"| PAGE2
  end
  subgraph TODAY["Today · 120-column terminal"]
    direction TB
    CHART["`**Chart**<br/>Tested before layout`"]
    TABLE["`**Table**<br/>Squeezes the chart`"]
    PAGE["`**Printed page**<br/>Newest 25 columns hidden`"]
    CHART -->|"Guessed width"| TABLE
    TABLE -->|"7 days in Admin Center"| PAGE
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class CHART,TABLE focus
  class PAGE risk
  class TABLE2,CHART2,PAGE2 outcome
  class TABLE2,CHART2,PAGE2 proposed
  style TODAY fill:none,stroke:#3B78C2
  style NEXT fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

## gaps-and-lockouts

```yaml
anchor: |-
  so a short lockout never disappears
question: |-
  How would a historical column distinguish a gap in readings from a brief lockout?
illustrates: |-
  The proposed chart leaves time before the first sample blank, marks gaps with dots and uses the lowest reading to preserve short lockouts.
caption: Each past column retains even a brief recorded lockout as red hatching, while the “now” column uses the live reading.
review: "668.614×736 px, fit 97.6%, question and visual checks passed, 1 revision"
```

```mermaid
---
title: "How would Trend mark gaps and past lockouts?"
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 14
    wrappingWidth: 235
---
flowchart TD
  START{{"`**Before first sample?**`"}}
  SPACE["`**Blank**<br/>No history yet`"]
  DATA{{"`**Samples in column?**`"}}
  GAP["`**Dots**<br/>Missing readings`"]
  LOW{{"`**Any reading at 0%?**`"}}
  EMPTY["`**Red hatching**<br/>Lockout recorded`"]
  VALUE["`**Solid fill**<br/>Lowest percent left`"]
  START -.->|Yes| SPACE
  START -.->|No| DATA
  DATA -.->|No| GAP
  DATA -.->|Yes| LOW
  LOW -.->|Yes| EMPTY
  LOW -.->|No| VALUE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class START,DATA,LOW decision
  class SPACE,GAP,VALUE muted
  class EMPTY risk
  class START,DATA,LOW,SPACE,GAP,VALUE,EMPTY proposed
```
