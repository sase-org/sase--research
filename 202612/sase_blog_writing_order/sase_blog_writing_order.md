# What order to write the SASE blog post in

> **Research query:** What order should the sections of `~/bob/sase_blog_contents.md`
> (SASE's blog post) be written in? Use previous research reports for context, and keep
> the answer concise, easy to understand, and visual.

![Two lists joined by lines. Left, the order readers see: intro, sections 1 to 6. Right, the writing order: sections 5 and 6 are already drafted; then Why SASE falls short, How I use SASE, What is SASE; then Turns, Gates, Workbench; then Prompt language and Memory, Artifacts and Config, TUI and the Abstractions opener; and the Intro last. Bars show estimated words for each.](page_order_vs_writing_order.png)

## Bottom line

**Write §4, then §2, then §1, then the §3 tour, and finish with the intro.** Leave §5 and
§6 alone until then.

- **§4 → §2 → §1** finishes the part of the post that only you could write. Once those
  three exist, the post reads as a complete short essay, even with no tour.
- **§3 doesn't go in page order.** Start with Turns (3.3), because Gates and Workbench
  both build on it. Leave the sections that are easiest to shrink for the end.
- **The intro goes last**, because it promises what the rest delivers. One sentence of it
  can't wait: the "master factory" definition, which §4 needs today.

## The ten sessions

| # | Write | Why now | Have ready |
| --- | --- | --- | --- |
| **1** | **§4** Why SASE falls short | Already started, and its notes are the freshest | The [two borrowed sentences](#start-with-two-borrowed-sentences) |
| **2** | **§2** How I use SASE | It's a true story with a checked timeline, so it's the easiest big section | The `bob-cli-ux` timeline; [one missing swarm example](#two-things-to-fix-along-the-way) |
| **3** | **§1** What is SASE? | Easier to sum up SASE once you've shown it working | §4's wording on quality |
| | *Read the whole thing once (~30 min)* | *Cut now, before the tour adds ~3,200 words* | |
| **4** | **3.3** Turns | Gates and Workbench need "one run is one turn" | One diagram for turn, session, and clan |
| **5** | **3.4** Gates | The plan gate already appears in §2's story | The plan gate's five outcomes |
| **6** | **3.6** Workbench | Explains who commits after a turn ends | The reworded Host-owned Completion claim from Dec 8 |
| **7** | **3.1** Prompts + **3.2** Memory | Both stand alone, so swap them in on any slow day | The Dec 6 story of a decision record rejecting your idea |
| **8** | **3.5** Artifacts + **3.7** Config | Short, and can shrink | The `sase-github` install note |
| **9** | **3.8** TUI + the **§3 opener** | The opener lists the tour, so the tour has to exist first | Existing screenshots |
| **10** | **Intro** | You now know what it's introducing | The name-clash and Omnigent footnotes |

Inside §2, write the worked example first, then Research Swarms, then the closing beat.
The closing beat starts from how the example began, so it can't come first.

## Why this order

```mermaid
---
title: "What should exist before you write each section?"
accTitle: "Writing dependencies between the unwritten sections"
accDescr: "Not ready settles the quality wording used in What is SASE. How I use SASE supplies the example that What is SASE and Gates refer to. What is SASE gives the tour its theme. Turns come before Gates and Workbench. Every section comes before the intro."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 22
    wrappingWidth: 230
---
flowchart TD
  NR["`**1 · Why SASE falls short**<br/>The honest limits`"]
  HOW["`**2 · How I use SASE**<br/>One feature, end to end`"]
  WHAT["`**3 · What is SASE?**<br/>The two big bets`"]
  TURN["`**4 · Turns**<br/>One run is one turn`"]
  REST["`**7–9 · Loose tour**<br/>Prompts, memory, artifacts, plugins, TUI`"]
  GATE["`**5 · Gates**<br/>Where a human decides`"]
  WORK["`**6 · Workbench**<br/>How work gets finished`"]
  INTRO["`**10 · Intro**<br/>Promises what’s there`"]
  NR -->|"settles the<br/>quality wording"| WHAT
  HOW -->|"supplies the example"| WHAT
  WHAT -->|"sets the theme"| TURN
  WHAT -->|"sets the theme"| REST
  TURN -->|"a gate ends a turn"| GATE
  TURN -->|"SASE commits<br/>after the turn"| WORK
  GATE --> INTRO
  WORK --> INTRO
  REST --> INTRO
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class NR,HOW,WHAT focus
  class TURN,GATE,WORK decision
  class REST outcome
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class INTRO muted
```

_Follow the arrows: each section hands something to the next, and everything feeds the
intro. Numbers are writing sessions, not section numbers._

Three rules produced it:

1. **Concrete before abstract.** §1 makes two big bets: SASE wraps other labs' agent tools,
   and it keeps anything predictable in plain code. §2 shows both happening on one Sunday.
   Write the story and you can point to it instead of arguing.
2. **Foundations before what rests on them.** Three of your Workbench records link back to
   Agents Are Single-Turn. No other two unwritten sections are tied together that tightly.
3. **Shrinkable things last.** If time runs out, you want to be missing a paragraph about
   the TUI, not your example.

Guides for scientific papers give similar advice: draft the results before the introduction
([Elsevier](https://www.elsevier.com/connect/11-steps-to-structuring-a-science-paper-editors-will-take-seriously),
[Montana State](https://www.montana.edu/screel/grad-students/writing%20a%20paper.pdf)).
That's custom rather than proof, and a blog post isn't a paper, but the reason carries over.

## Start with two borrowed sentences

§4 refers back to two things that don't exist yet. Write one rough sentence for each
before you start session 1, and put each where it will finally live:

| Sentence | Goes in | Why §4 needs it |
| --- | --- | --- |
| A **master factory** is one software factory any company could plug into, and nobody has built one | Intro | It's in §4's heading |
| SASE trades speed for quality, and its own code still has slop | §1 | §4 says "earlier you said SASE picks quality over speed", then explains the slop |

While you're there, move the commit and line counts from the intro into §4, as your task
already says.

## Two things to fix along the way

- **The tour's opening line is filed in the wrong place.** "SASE is many abstractions" is
  meant to lead into §3, but it sits at the end of §1, and §2 now comes between them. Make
  it §3's opener instead. That's why it's in session 9.
- **§2 still needs a swarm example.** Your Dec 4 note wants one where Neon and Opus each
  changed a design. The worked example gives you half: four researchers agreed on
  `bob task reconcile`, the Claude one alone said `bob projects sync`, and it was right.
  You still need one for Neon.

## The real risk is polishing

- **Pace.** The Dec 9 plan had four sessions done by Dec 13. One is: the Conclusion, now
  split into §5 and §6. At one session every four days, ten sessions end around January 23,
  after the January 12 launch. At one a day, they end December 23.
- **Where the time went.** Seven research reports between Dec 9 and 13 were about §5 and
  §6. One of them already said to make five small edits, "then leave it alone until the
  rest of the post exists." I'd follow that for every section: rough draft, then move on.
- **Cut line.** If session 7 isn't finished by **Monday, January 4**, shrink sessions 8 and
  9 to a paragraph each and write the intro. Your notes already say where the pieces go:
  Artifact Links becomes a sentence in the worked example, and the Prompt Composer becomes
  one in Why a TUI. Keep the `sase-github` line, since readers need it to open PRs.
- **Length.** Everything together comes to about 6,150 words, just over the 4,500–6,000
  target. The read-through after session 3 is the time to trim.

## What changed from the Dec 9 plan

| Dec 9 plan | Now | Why |
| --- | --- | --- |
| §1, then §2 | §2, then §1 | The story makes §1 easier to write. This is the closest call here; if you feel like writing §1 first, do |
| Tour in page order | Turns first, shrinkable parts last | Order follows what depends on what |
| Turns and Gates in one session | Two sessions | Together they were the heaviest session, at ~920 words |
| Read-through after four sections, on Dec 14 | After session 3 | That's when the post first holds together |

**The catch with writing §2 before §1:** you'll use words §1 hasn't introduced yet. Explain
each in a few plain words as you go, then trim the repeats at the read-through.

## How I got here

- **Word estimates** use 200 words per anchor (a full beat) and 40 per fold (a sentence or
  three), from the Dec 9 plan's budget. For §5 and §6 that predicts 680 words, and you wrote
  647. Remaining: 17 anchors and 49 folds, or about 5,360 words.
- **Dependencies** come from the links and notes in the 75 album records, read on
  2026-12-14. The order itself is my judgment.
- **Vault:** `sase_blog_contents.md` (revision `83e291eb2`), `sase_blog_zettel.md` and its
  records, `sase_blog.md`, and `sase_blog_v1_draft.md`. I didn't change any of them.
- **No SASE decision record** covers this choice (roster checked).

Earlier reports used, all under `research:202612/`:

| Report | What it gave |
| --- | --- |
| `sase_blog_next_steps/sase_blog_next_steps.md` | The Dec 9 plan this updates |
| `sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md` | Personal sections first, intro last, and the fallback idea |
| `sase_blog_why_not_ready/sase_blog_why_not_ready.md` | §4's two beats |
| `sase_blog_page9_heading_and_contradiction/sase_blog_page9_heading_and_contradiction.md` | §4's dependence on the intro and §1 |
| `how_i_use_sase_epic_pick/how_i_use_sase_epic_pick.md` | §2's worked example and its timeline |
| `future_work_merge_into_how_i_use/future_work_merge_into_how_i_use.md` | §2's closing beat |
| `sase_blog_conclusion_critique/sase_blog_conclusion_critique.md` | "Leave it alone until the rest of the post exists" |
| `winter_launch_window/winter_launch_window.md` | The January 12 launch date |
