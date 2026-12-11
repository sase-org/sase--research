# What the `[VERIFY]` tags in the zettel records are for

> **Research query:** What is the point of the `[VERIFY]` tags scattered through the
> `sase_blog_zettel` record notes? (Context: the conclusion cue-cards report's line
> "Leave `[VERIFY]` tags in the manuscript for the fact-check lane.")

## Bottom line

**Two different tags share one word.** That shared word is the source of the confusion.

1. **`[VERIFY on publish]` / `[VERIFY audio before quoting verbatim]` (in the records)
   are best-before stamps written by agents.** Each one says: *"An agent checked this
   number or fact on Dec 8. It will drift before launch, so recheck it before anyone
   prints it."* Records are never published, so these tags just sit there. You can
   read past them during a sitting.
2. **`[VERIFY: …]` (in the manuscript) is your placeholder.** You type it when you
   aren't sure of something and keep dictating. Agents clear these tags in the
   fact-check lane (Dec 20–23), and `just blog-publish` **refuses to ship** while any
   remain. The line you highlighted refers to this tag.

**The only link between them is you.** If you say a fact that carries a record tag,
type `[VERIFY: <what>]` right after it. Nothing else moves a record tag into the
fact-check lane.

<div id="figure-verify-lifecycle">

```mermaid
---
title: "Which [VERIFY] tag is which, and what catches it?"
accTitle: "Lifecycle of the two VERIFY tags"
accDescr: "Agent-written record tags only get checked if the author carries the fact into the manuscript as a colon-form VERIFY tag, which the fact-check lane resolves and the publish gate enforces."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 28
    wrappingWidth: 240
---
flowchart TB
  R1["`**[VERIFY on publish]**<br/>agent note in a record<br/>dated count or fact · 21 tags`"]
  R2["`**[VERIFY audio …]**<br/>agent note in a record<br/>speech-to-text quote · 5 tags`"]
  M1["`**[VERIFY: …]** in the manuscript<br/>you type it, keep talking`"]
  F["`**Fact-check lane**<br/>agents recheck, Dec 20–23`"]
  G{{"`**just blog-publish**<br/>hard-fails on [VERIFY:`"}}
  PUB["`**Published post**`"]
  MISS["`**Ships unchecked**<br/>stale number or misquote`"]
  R1 ==>|"you use the fact"| M1
  R2 -->|"you quote it"| M1
  M1 -->|"tag left in place"| F
  F -->|"tag resolved"| G
  G -->|"zero left"| PUB
  R1 -.->|"failure: no tag carried"| MISS
  M1 -.->|"failure: bare [VERIFY]"| MISS
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class R1,R2,M1,F focus
  class G decision
  class MISS risk
```

_A record tag is checked only if you carry the fact into the manuscript with the
colon form `[VERIFY: …]`, the one spelling the publish gate blocks. The dotted paths
are the two ways a stale fact can still ship._

</div>

## The two tags side by side

|                    | Record tag                                                     | Manuscript tag                                                |
| ------------------ | -------------------------------------------------------------- | ------------------------------------------------------------- |
| **Spelling**       | `[VERIFY on publish]`, `[VERIFY audio before quoting verbatim]` | `[VERIFY: …]` (colon required)                                |
| **Written by**     | Agents (24 of the 26 came from the Dec 8 anchor/fold-cut epic)  | You, during a sitting                                         |
| **Lives in**       | `~/bob/sase_blog_zettel/<record>.md` (tracks copy them)         | `sase_blog_contents.md`                                       |
| **Means**          | "True as of the checked date; recheck before printing"         | "Not sure; look it up later"                                  |
| **Cleared by**     | Nobody, unless you carry the fact into the manuscript          | Fact-check lane agents, Dec 20–23                             |
| **Enforced by**    | Nothing                                                        | `just blog-publish` hard-fails (`tools/blog_import:106`)      |
| **Count today**    | **26** in 17 records (22 visible, 4 hidden)                    | **0** (nothing dictated yet)                                  |

## Where the record tags came from

They came from the **Dec 8 anchor/fold-cut epic** (`plan:202612/sase_blog_anchor_fold_cut.md`),
which gave agents two rules:

> Every count (link rows, bead backlogs, LOC, commits, goals, mentor runs) goes in as a
> dated note tagged `[VERIFY on publish]`, never as publishable prose.

> Tag the quotes `[VERIFY audio before quoting verbatim]` because the transcripts are ASR.

The reasoning: agents never write your prose, and the numbers in a fast-moving repo
go stale within weeks. So agents filed each number as **dated evidence for you to
draw on** rather than as wording. Later passes kept the same convention and turned
one tag into a short checklist. The `out_of_tokens` cue card now reads
`[VERIFY on publish: repo public, issues on, chooser verified at /issues/new/choose
from a non-collaborator account, contact route live.]`

```text
Dec 8   ████████████████████████  24 tags   anchor/fold-cut epic: receipts, doc checks, quote pack
Dec 9   █                          1 tag    conclusion cue card (out_of_tokens)
Dec 11  █                          1 tag    out_of_tokens claim rewrite (issue chooser)
```

## What the 26 tags guard

| What could be wrong                           | Tags |              | Why it goes stale                         | Examples                                                                                                                                                                    |
| --------------------------------------------- | ---: | ------------ | ----------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Counts and measurements**                   |   10 | `██████████` | The repo grows every day                  | `commit_tags` (300 of 300 recent commits carry trailers), `artifact_links` (52,364 link rows), `mentors` and `goals` receipts, `monorepo_tools_are_trending` (`wc -l` totals) |
| **Live status or GitHub settings**            |    6 | `██████`     | Depends on work in flight or repo config  | `remote_machines` (`^replace-remote-machines` at 0 of 3), `files_not_tracked_by_a_vcs` (`@file:` privacy hedge), `repos_vs_directories` (sidecar visibility), `out_of_tokens` ×3 |
| **Speech-to-text quotes**                     |    5 | `█████`      | The transcript may have misheard          | `microsoft_ceo_thinks_model_agnostic_architecture_is_good` (the Satya Nadella quote pack)                                                                                  |
| **Code and doc facts checked against HEAD**   |    5 | `█████`      | The code may change before launch         | `everything_is_a_plugin` (13 entry-point groups), `five_layers_of_yaml` (7 loaded layers), `bead_lifecycle`, `bob_task_events`, monorepo "VCS-agnostic"                     |

The 4 hidden tags are hidden on purpose. The close-track cleanups (Dec 9, then Dec 11)
put `#hide` on the monorepo receipts and on the superseded `out_of_tokens` bullets. The cue-card report says to
keep such receipts on disk but out of view, because they are material for the
fact-check pass rather than for the sitting.

## Two gaps worth fixing

**1. The publish gate only knows one spelling.** It uses
`VERIFY_RE = re.compile(r"\[VERIFY:")`. Tested against that regex:

| Spelling                                   | Blocked by `just blog-publish`? |
| ------------------------------------------ | :-----------------------------: |
| `[VERIFY: count]`                          |               ✅                |
| `[VERIFY]`                                 |         ❌ ships silently        |
| `[VERIFY on publish]`, `[VERIFY audio …]`  |         ❌ ships silently        |
| `[verify: x]`                              |         ❌ ships silently        |

Your own guides tell you to use the bare form in several places: the playbook ("drop
`[VERIFY]` tags"), the next-steps plan for sitting 7 ("tag it `[VERIFY]`"), and the
cue-card line you highlighted. **Fix:** change the pattern to
`(?i)\[VERIFY\b` and add one test case. It's a one-line change.

**2. Nothing sweeps the records.** The fact-check lane's job is to "resolve every
`[VERIFY]` tag *in the article*." The Dec 8 plan said publish-day rechecks would also
cover remote-machine status, goal binding, mentor usage, and the quote audio. However,
the Publish task in `sase_blog_launch.md` says only "re-derive the footnote stats." So
a fact you speak without a tag is never rechecked, and the Nadella quotes carry the
biggest risk. **Fix:** use the carry-over habit below. As a backstop, add one Publish
subtask: "For each record tag whose fact appears in the post, confirm it."

The convention is also **not written down anywhere in the vault**. It exists only in
research reports and the Dec 8 plan, which is why it looked mysterious.

## The rule, in one line

> **Record tag = best-before stamp; read past it. If you *say* the fact, type
> `[VERIFY: what]` after it. Agents clear those, and the publish gate blocks any that
> remain.**

This answers the open task at `sase_blog_v1_draft.md:17` ("Figure out what these
`[VERIFY]` tags are for!").

## Sources

- Vault scan, 2026-12-11: 26 tags in 17 source records under `~/bob/sase_blog_zettel/`
  (the 54 further matches are copies in the generated `tracks/` pages); 0 tags in
  `sase_blog_contents.md`.
- `plan:202612/sase_blog_anchor_fold_cut.md`: the "Dated counts only" rule and the
  quote-audio tag instruction.
- `research:202612/sase_blog_anchor_fold_cut_verdicts/sase_blog_anchor_fold_cut_verdicts.md`:
  "Counts go in as dated notes with `[VERIFY on publish]` tags."
- `research:202612/sase_blog_anchor_fold_playbook/sase_blog_anchor_fold_playbook.md`,
  `research:202612/why_agents_say_dictate/why_agents_say_dictate.md`: never stop
  mid-sitting to look something up; drop a `[VERIFY: …]` tag instead.
- `research:202612/sase_blog_next_steps/sase_blog_next_steps.md`: fact-check lane
  Dec 20–23, "Resolve every `[VERIFY]` tag in the article."
- `research:202612/sase_sh_publish_runway/sase_sh_publish_runway.md` and
  `tools/blog_import:106,352–359` in the sase repo: the publish gate and its regex.
- `research:202612/sase_blog_conclusion_cue_cards/sase_blog_conclusion_cue_cards.md`:
  the highlighted line and the hide-receipts rationale.
