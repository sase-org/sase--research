# One guidance bullet per Conclusion record: critique, adjustments, and what the Conclusion should do

> **Research query (paraphrased):** Bryan reviewed the generated
> `~/bob/sase_blog_zettel/tracks/section/close.md` track and found it cluttered with
> agent notes that don't help him write. He wants this swarm to launch an epic with all
> `xlarge` phases. The epic would add `#hide` to every old agent note on the five
> 🏁 Conclusion records except the anchor/fold line, move carry links onto the anchor
> line, and reduce that line to its verdict, its links, and real guidance on how the
> record fits the Conclusion. This report critiques that plan, proposes justified
> adjustments, gives in-depth guidance for writing the section, and ends with a
> recommended solution.
>
> Researcher: `cld`. Written 2026-12-09.

## Bottom line

- **The idea is right, and you should do it.** The track is meant to be your
  teleprompter for the Conclusion sitting, which the next-steps plan schedules for
  **Thu Dec 10**. Today it reads like an audit log written for other agents: "Per the
  accepted 2026-12-07 Rec (no comment from Bryan)", "stale carry", "whole-read runs
  thin", "survives dictation". One live bullet per record, with the history hidden, is
  the correct fix.
- **Don't run literal `xlarge` phases.** In SASE, `xlarge` does more than pick a
  stronger model. Every `large` and `xlarge` phase gets `#plan`, so each one plans
  before it implements and may author its own epic (`sase_sizes.md`). This job is
  about 14 `#hide` tokens and 5 new bullets across 5 files. Use **two `medium` phases
  pinned to the `@xlarge` model**. That keeps the top model without nested plan gates,
  and it is the same call the anchor-fold-cut epic's planner made for you on Dec 8.
- **Seven requirement adjustments, called out below (A1–A7).** The important ones:
  keep your own notes visible (A1). Fold each hidden PROPOSED CLAIM's gist into the
  guidance (A2). Append a new bullet and hide the old one instead of rewriting in place
  (A3); this is also the only way the bob CLI can write the bullet.
- **What makes the Conclusion good is mostly section-level, not per-record.** It needs
  three things. Its thesis must answer the intro's pride paragraph. It must not repeat
  what §4 and §5 already own. And you need to settle one real conflict before you
  write: the **polls**. The `out_of_tokens` note says "no polls", but your launch plan
  and the Dec 10 sitting prep both still say to create `type:poll` issues.
- **I recommend this order: Tree Shaker → SWEs Only Build Factories (+ Monorepo,
  + Recursive) → Out of Tokens**, in about 400–550 words. Drafts of all five guidance
  bullets are below, ready for the epic to adopt.

## What I checked

| Fact | Evidence (checked 2026-12-09) |
| --- | --- |
| The section has 5 records: 3 anchors (`swes_only_build_factories_now`, `tree_shaker_not_a_jelly_maker`, `out_of_tokens`) and 2 folds into the factory anchor (`monorepo_tools_are_trending`, `recursive_sase_improvement`) | `tracks/section/close.md`; `sase_blog_contents.md` §6 |
| Each record already has exactly one hidden note, the 🤖 Rec, and 13 other notes are visible | Track header: "5 hidden notes" |
| Two of the visible notes are **yours**, not an agent's: "Link to references mentioned in …#^monorepo-tools-zettel!" (2026-11-21) and "With a different name than SASE?" (2026-11-22) | Record files |
| `#hide` hides the tagged bullet **and its whole indented subtree**, counts once per hidden root, and is exact-lowercase | Bob's `hide_tag_reading_surfaces` report, "The consolidated rule" |
| `bob records update` can only **append** notes (`-n`) and set fields. It cannot edit or hide an existing bullet, and `bob capture` refuses `#hide` on record notes. Adding `#hide` to old bullets therefore means a raw edit. | `bob records update --help`; same report, item 4 |
| `xlarge` (and `large`) phases receive `#plan`, so they plan before implementing. `xlarge` is for work "too large to plan effectively alone". An explicit per-bead model overrides routing "without changing the size-based planning policy". | `sase_sizes.md`; `docs/reference/providers/models.md` (Role Aliases) |
| `@xlarge` = `claude/opus@xhigh \|\| codex/gpt-6.1-sol@xhigh \|\| grok/grok-4.7@xhigh` | `docs/reference/providers/models.md` |
| Precedent: the Dec 8 anchor-fold-cut epic ran every phase on `@xlarge` at `medium`/`small` size, because literal `xlarge` meant "about ten serial nested planning gates for `bob records update` work" | `plan:202612/sase_blog_anchor_fold_cut.md`, "Where this plan departs" #1 |
| The intro already says "~19K commits, ~4.2 million lines of Python and Rust code, and ~1 user" and opens with the pride/identity paragraph | `sase_blog_contents.md` |
| Polls conflict: `sase_blog_launch` has "Create the conclusion's polls as type:poll GitHub issues"; the next-steps sitting 1 prep is "List the `type:poll` questions you'll ask"; your 2026-08-07 note is "Create a set of GitHub issues with `type:poll`…"; the `out_of_tokens` anchor note says "with no polls" | Those notes; `research:202612/sase_blog_next_steps/sase_blog_next_steps.md` |
| `sase-org/sase` is public with issues on, **Discussions off**, 6 stars. GitHub has no poll issue type; polls are a Discussions feature. | `gh repo view`; [GitHub Docs: participating in a discussion](https://docs.github.com/en/discussions/collaborating-with-your-community-using-discussions/participating-in-a-discussion) |
| 32 decision records are public in the repo under `sase/memory/decisions/` | `git ls-files` |
| Sitting plan: Conclusion is sitting 1 (Dec 10), with about 150 words per anchor in a 4,500–6,000-word post | `sase_blog_next_steps.md` |

## Critique of the plan

### What's right

1. **It fixes the actual reading surface.** You write with the track open beside you.
   Every visible line there should help you write the next sentence, and today most
   lines explain how an agent reached a verdict.
2. **It keeps the verdict and the links.** The fold → host and anchor → carries edges
   are the one structural fact you need on the page, so keeping them is right.
3. **Moving carries onto the anchor line** makes each anchor a self-contained card.
4. **Asking for guidance and not prose fits the album's rule** ("in my own voice") and
   the previous epic's "No prose dictation" convention.

### What's wrong or risky

1. **Literal `xlarge` phases are the wrong tool.** Each one plans first and may write
   its own epic, which turns a 15-edit job into a chain of plan gates you must answer.
   Your attention is the bottleneck this week. The next-steps report says so ("The
   bottleneck is now your voice"), and the Conclusion sitting is tomorrow. A literal
   all-`xlarge` epic will very likely not finish before you sit down. What you actually
   want from "xlarge" is the strongest model thinking hard, and `model: @xlarge` on a
   `medium` phase gives you exactly that.
2. **Per-record phases would break the arc.** The best guidance for any one of these
   records depends on the other four: what comes first, what hands off to what, and
   what echoes the intro. If five phases each guide one record, they will each say
   "this is the emotional climax." One author should write all five bullets together.
3. **"Hide all old note bullets" would hide your own notes.** Your two notes are open
   questions or TODOs in your voice. An agent should not hide what it didn't write. The
   new guidance should answer them, and then you can hide them yourself.
4. **Hiding the PROPOSED CLAIM bullets hides decisions you still need to make.** The
   tree-shaker rewrite (drop "(or even individual use)") and the `out_of_tokens`
   rewrite (drop the polls) are choices, not history. Hiding them is fine for
   tidiness, but the guidance line has to carry their gist.
5. **Rewriting the old verdict line in place has two costs.** It keeps a Dec 8
   timestamp on Dec 10 text, and the bob CLI can't do it, so it becomes a raw edit of
   live text. Appending a fresh dated bullet with `bob records update -n` and adding
   `#hide` to the old one is honest about dates. It also keeps the rationale (such as
   "alternatives not taken") in the vault, and it limits raw edits to appending one
   token.
6. **It treats the symptom, not the cause.** The clutter comes from an append-only
   habit: every pass (Rec → verdict → stale carry → carries reconciled) adds a bullet,
   and nothing retires the old ones. Without a rule like "one live agent bullet per
   record; hide what you supersede," the fact-check pass (Dec 20–23) will clutter the
   tracks again. That rule belongs in the album note, but only after this pilot proves
   the format (see A7).
7. **The track lists records alphabetically, not in reading order.** Monorepo (a fold)
   comes first, and the thesis is fourth. So each guidance bullet should say where it
   sits ("beat 2 of 3").

## Adjusted requirements

| # | Your requirement | Adjusted to | Why |
| --- | --- | --- | --- |
| A1 | Add `#hide` to all old note bullets except the anchor/fold line | …all old **agent-written** bullets. Your own notes stay visible, and the guidance answers them. | Agents shouldn't hide what you wrote. Your 11-21 and 11-22 notes are live TODOs and questions. |
| A2 | Reduce the line to verdict, links, and guidance | Same, **plus one clause carrying any hidden PROPOSED CLAIM's decision** ("take the proposed edit that drops X") | Otherwise the rewrite choices disappear from the page you write from |
| A3 | Keep the fold/anchor line but reduce it | **Append a new dated `⚓`/`📎` bullet with `bob records update -n`, then add `#hide` to the old verdict bullet** | Honest timestamps, rationale kept in the vault, guarded CLI write, raw edits limited to adding a token |
| A4 | An epic with all `xlarge` phases | **Two phases, size `medium`, model `@xlarge`.** Phase 2 runs on a different provider from phase 1. | Same model strength with no nested plan gates; finishes before the Dec 10 sitting; precedent from Dec 8 |
| A5 | Guidance on how each record fits the Conclusion | Each bullet also names its **position in the arc**, **what to skip** because another section owns it, and **the one decision you must make first**, all in ≤ 120 words with no agent-provenance jargon | Fit is relational. Overlap with the intro, §4, and §5 is the main risk. A long bullet is clutter again. |
| A6 | Carry links move to the anchor line | Same. Anchors with no folds say "no folds" explicitly. | Otherwise a future reconcile pass will re-add "Carries: none" notes |
| A7 | (none) | **Pilot first:** after your Dec 10 sitting, decide whether to roll the format out to the other six tracks and add the "one live agent bullet" rule to the album note | Prove the format on the section you write first (`decisions:corpus-before-mechanism` thinking: don't build the mechanism before the need is shown) |

## The format of the one visible bullet

```text
<⚓ Anchor | 📎 Fold → [[host]]> · <position in the Conclusion> · <carries [[a]], [[b]] | no folds>
— **Job:** what this beat does for the reader, in one sentence.
  **Say:** the 2–3 moves it must make (including any proposed-claim decision).
  **Skip:** what another section already owns.
  **Decide first:** (only if there is an open decision)
```

The **Job/Say/Skip/Decide** labels are inline bold text inside a single bullet, not
child bullets. That makes one hidden-root unit and one `-n` argument. Never use these
in the bullet: "Per the accepted Rec", plan-decision IDs, "whole-read", "demotion
dial", "survives dictation", "outward outcome", "integration phase". Each bullet should
be ≤ 120 words.

## Proposed guidance bullets (drafts the epic should start from)

These assume the recommended order (see "The arc" below). If you keep the spine's
current order (factories → tree shaker → tokens), only the "beat N" labels and the
Recursive fold's hand-off change.

### 1. `tree_shaker_not_a_jelly_maker` (⚓, beat 1)

> ⚓ Anchor · Conclusion beat 1 of 3 · no folds — **Job:** look back and reframe the
> post. It was a harvest of ideas, not a product pitch, so readers can take the ideas
> without adopting SASE. **Say:** the tree-shaker line plus a half-sentence gloss,
> because it isn't a common idiom. Put "here's some jelly" in the past tense, because
> the reader has just eaten it. Take the proposed edit that drops "(or even individual
> use)": you use SASE every day, and the intro says "~1 user." **Skip:** re-arguing
> readiness, because §4 owns "might never be ready"; and apologizing. Aim for 80–120
> words.

Hide: the 19:17 ⚓ Anchor bullet, the 19:17 PROPOSED CLAIM, and the 12-09 11:54
"Carries: none."

### 2. `swes_only_build_factories_now` (⚓, beat 2)

> ⚓ Anchor · Conclusion beat 2 of 3 · carries
> [[sase_blog_zettel/monorepo_tools_are_trending|Monorepo Tools are Trending]],
> [[sase_blog_zettel/recursive_sase_improvement|Recursive SASE Improvement]] —
> **Job:** the post's thesis, and the answer to the intro's pride paragraph: the job
> you were proud of has narrowed to building the factory, which is why this conclusion
> is "somewhat depressing." **Say:** what moved you from the intro's "our next task" to
> "the ONLY job"; one sentence that answers the obvious objection to "ONLY" (someone
> still reviews, debugs, and talks to users); then Monorepo as the cost and Recursive
> as the turn to beat 3. **Skip:** redefining the factory (the intro does that),
> feature lists, and speedup claims. Aim for 200–280 words, folds included.

Hide: the 19:17 ⚓ Anchor bullet and the 20:22 "Carries:" bullet.

### 3. `monorepo_tools_are_trending` (📎 → factories, beat 2)

> 📎 Fold →
> [[sase_blog_zettel/swes_only_build_factories_now|SWEs Only Build Factories Now]] ·
> beat 2, right after the thesis — **Job:** one or two sentences that give the thesis
> its cost. A factory writes code faster than one person can review, merge, or
> understand it, so even a solo project reaches monorepo scale. **Say:** the lesson,
> not a market forecast: plan for scale early and stay VCS-agnostic so git or GitHub
> can be swapped out when they strain. Spell out that causal link. Point back to the
> intro's commit and line counts instead of re-quoting them. Link the Harjot Gill
> episode your 2026-11-21 note asks for. **Skip:** §4's complexity confession, and the
> cyan idea unless you're ready to announce it.

Hide: the 20:05 📎 Fold bullet, "Receipts" (its children go with it), "VCS-agnostic in
practice", and the PROPOSED CLAIM. Keep your 2026-11-21 note visible. The receipts stay
in the file for the fact-check pass.

### 4. `recursive_sase_improvement` (📎 → factories, end of beat 2)

> 📎 Fold →
> [[sase_blog_zettel/swes_only_build_factories_now|SWEs Only Build Factories Now]] ·
> the last sentence of beat 2 — **Job:** the hinge into the ask. A factory's most
> important product is the next factory, so SASE's real purpose is to build its
> successor, and beat 3 invites readers to shape it. **Decide first:** your open
> 2026-11-22 question (a different name?). If you tease a rename or rewrite, do it here
> or in §4's opener, not both. **Skip:** the phrase "recursive self-improvement,"
> which readers will hear as an AI-takeoff claim.

Hide: the 19:17 📎 Fold bullet. Keep your 2026-11-22 note visible.

### 5. `out_of_tokens` (⚓, beat 3, the last words)

> ⚓ Anchor · Conclusion beat 3 of 3, the post's last words · no folds — **Job:** one
> ask a reader can act on in a minute, then a final line that answers the intro's pride
> paragraph. **Decide first:** polls or one question. The proposed claim drops polls,
> but your launch plan and the Dec 10 sitting prep still list `type:poll` issues.
> GitHub issues have no poll type; Discussions has polls, and Discussions is off on
> sase-org/sase. **Say:** what "out of tokens" means now (paused, or still your daily
> driver?), so the post doesn't read as abandoned. Your 2026-08-07 line, "I need your
> help. I'm out of tokens.", already sounds like you. Consider aiming the ask at the 32
> public decision records. **Skip:** dollar figures.

Hide: the 19:17 ⚓ Anchor, the 19:17 PROPOSED CLAIM, the 19:17 "Stale carry", and the
20:22 "Carries: none".

**After the edits:** 19 hidden notes (14 new). Each record shows exactly one visible
agent bullet. Monorepo and Recursive also show your one note each.

## General guidance for writing the Conclusion

### 1. Write it for the reader who skipped to the end

The post is a long tour (20 anchors, 51 folds). Many Hacker News readers will skim the
abstractions and read the ending. Their comment thread will start from whatever the
ending claims. So the Conclusion must stand alone:

- Use **no SASE vocabulary** in it: no gates, clans, beads, folds, or macros. If a
  sentence needs a glossary term, it belongs in the tour.
- **Synthesize, don't summarize.** Writing guides converge on this: answer "so what?"
  and "now what?" rather than recapping, and avoid the empty "In conclusion" transition
  ([Harvard Writing Center, Ending the Essay](https://writingcenter.fas.harvard.edu/conclusions)).
  One sentence of "here's what all of that adds up to" beats a paragraph listing the
  sections.

### 2. Make it the other half of the intro

Your intro opens with identity: *"I've always been proud to call myself a Software
Engineer… My attempt to take back some control from this thing that seemed like it was
coming for a core part of my identity."* The factory claim is the payoff that paragraph
is waiting for. Did taking back control work? You built the control, and what it
taught you is that the job you were proud of has narrowed to building the factory.

Echoing the opener is the standard way to give an essay closure
([UNC Charlotte Writing Resources Center, crediting Harvard](https://pages.charlotte.edu/unccwrc/blog/2017/06/02/in-conclusion/);
[Howard CC, Conclusions](https://pressbooks.howardcc.edu/engl087/chapter/conclusions/)),
and here it carries the emotional arc of the whole post. Two practical consequences:

- **Write the Conclusion's last line tomorrow, and write the intro's "promise
  sentence" (`^intro-v1`) later to match it.** The plan already has you write the intro
  last, so let the ending set the promise.
- The intro also mentions the escalation. Its fold, *SWEs Build the Software Factory*,
  calls the factory "our next task". The Conclusion upgrades that to "the ONLY job
  left". Make the change of mind visible ("I used to say X; now I think Y"). Don't
  restate the definition.

### 3. The arc: look back, look out, look ahead

![The Conclusion in order: Beat 1 Tree Shaker (what this post was) leads into Beat 2, the thesis — SWEs Only Build Factories, then the Monorepo fold (the cost of the factory), then the Recursive fold (hinge to the ask) — which leads into Beat 3 Out of Tokens (one ask, then the last line). Dashed lines: Tree Shaker leaves readiness to §4 Not Ready; the thesis pays off the Intro's pride paragraph; the Monorepo fold points back to the Intro's stats; Out of Tokens' last line echoes the Intro and does not re-list §5 Future Work.](sase_blog_conclusion_guidance__cld_arc.png)

*Each beat has one job. The dashed lines show what each beat hands off to a section
that already owns the topic, so the Conclusion doesn't repeat it.*

**Why Tree Shaker goes first** (the spine currently puts it second):

- It is a **look-back**. Its own wording is past tense: "This post was never about
  that." It reads naturally right after the tour and before the big claim.
- It frees the **Recursive → Out of Tokens hand-off**. "SASE's purpose is to build the
  next SASE" leads straight into "help shape v2." With the spine's order, Tree Shaker
  sits between them and breaks that link.
- It puts the thesis in the middle, as the climax, and the ending becomes an
  invitation rather than a second disclaimer.

The current spine order still works if you prefer it. You would end the thesis on
Monorepo and let the Recursive line open the Out of Tokens beat instead.

### 4. Budget

The next-steps plan aims at about 150 words per anchor in a 4,500–6,000-word post. For
this section:

| Beat | Words | Share |
| --- | --- | --- |
| Tree Shaker | 80–120 | |
| Factories + Monorepo + Recursive | 200–280 | the climax |
| Out of Tokens + last line | 100–150 | |
| **Total** | **~400–550** | ≈ 7–12% of the post |

If it runs long, there is a ready-made way to cut: **Tree Shaker and Out of Tokens
overlap** ("steal the ideas" appears in both claims). Demote Tree Shaker to a
one-sentence opener of beat 3 before you cut anything from the thesis.

### 5. Who owns what: don't say it twice

| Topic | Owned by | What the Conclusion does |
| --- | --- | --- |
| Commit and line counts, "~1 user" | Intro (footnote `[^b]`) | Points back ("those 19K commits") and never re-quotes |
| What a software factory is | Intro fold *SWEs Build the Software Factory* | Escalates it ("next task" → "only job") |
| "Not ready, might never be" | §4 opener and *SASE is Too Complex* | One clause at most, in Tree Shaker |
| "I should have planned for complexity up front" | §4 *SASE is Too Complex* | Monorepo turns it outward ("if you build a factory, plan for its output") without re-confessing |
| Bob tasks, goals, file snapshots, bead auto-launch | §5 *Bob Task Events* | Nothing. Don't re-list future work in the ask. |
| A renamed or rewritten SASE | Open (your 11-22 note; §4 opener draft "…in its current form and name") | Say it in exactly one place |

### 6. Making "the ONLY job" survive contact with readers

This is the most quotable and most disputable sentence in the post, and it will be the
first thing commenters argue with. Three suggestions:

- **Name the objection and answer it in one sentence.** The obvious one: "someone
  still has to review the output, debug production, and talk to users." Your answer is
  probably that those become parts of the factory (review gates, triage, intent
  capture), or that "only" means "only job that compounds." Either works; leaving it
  unanswered doesn't.
- **"Software factory" is a crowded term by late 2026.** The queued paper in your
  library, *Beyond the Agent Harness: Boundary Criteria for Software-Factory
  Orchestration — A Single-Operator Case Study* ([arXiv:2611.06946](https://arxiv.org/abs/2611.06946),
  Nov 3 2026), is also a one-operator factory study. Its reference list cites StrongDM's
  software factory, Uber's write-up, and Factory's announcement. Skim its abstract
  before the sitting, because a commenter may bring it up. It is about classifying
  mechanisms into agent-harness, factory-harness, and domain layers, and it makes no
  claims about engineers' jobs. That's a contrast you could use: they classify the
  factory, you're saying it's the whole job.
- **No speedup multipliers.** The next-steps plan already rules them out (METR).
  "~1 person, 19K commits" is evidence of volume, not productivity, so keep it that
  way.

### 7. Designing the ask

Requirements for a good closing ask: it can be done in under a minute, it is specific
enough to answer, and it goes somewhere you will actually read.

| Option | Pros | Cons |
| --- | --- | --- |
| **One question in a GitHub issue** (the agents' proposal) | Simple; issues are already on | An issue per opinion gets noisy, and most replies will be on HN anyway |
| **Point at the 32 decision records:** "Here are the 32 decisions I wrote down. Which one is wrong?" | Concrete and answerable; reuses the Memory section's decisions web; flatters the expert reader | Needs a stable link (`sase/memory/decisions/` or the docs page) |
| **GitHub Discussions polls** (your August idea) | Low effort to vote; you get counts | Discussions must be enabled first. With a 6-star repo, an empty poll looks abandoned. It's also one more launch task. |
| **`type:poll` issues** (the launch plan as written) | None that Discussions polls don't do better | Not a real GitHub feature; at best a label plus emoji votes |

**My recommendation: one ask aimed at the decision records, posted where the
conversation happens.** Mirror the question in your HN first comment (already in
`sase_blog_launch`) and stay present for the 2–4 hours the launch plan budgets. If you
still want polls, enable Discussions, run at most two polls on real design forks, and
seed each with your own vote and rationale. Whatever you choose, update or cancel
`^polls-preview` in `sase_blog_launch` so the plan and the post agree.

Also say what "out of time, money, and tokens" means for the project. "I'm pausing
feature work" and "this is my daily driver, but I'm done subsidizing new features" read
very differently from "I'm out." Readers deciding whether to steal an idea want to know
whether the source will still be there.

### 8. Tone

The section stacks three downbeat notes: "somewhat depressing", "not a jelly maker",
and "out of time, money, and tokens." Each is honest, but together they can read like
a resignation letter. Give each beat one forward-facing element:

- **Tree Shaker:** the ideas are good enough to steal.
- **Factories:** it's still engineering, just one level up.
- **Out of Tokens:** v2 is open to the reader.

Writing guides warn against apologizing in a conclusion because it undercuts what came
before. Be humble about the product and confident about the ideas. "I hope it tastes
good, but if not, I'm okay with that" is fine voice, as long as it is the only hedge in
the section.

### 9. Smaller mechanics

- **Heading.** "Conclusion" is a placeholder. The section's own summary, "Where I
  land", is a better heading and costs nothing.
- **New claims.** Monorepo and Recursive are technically new ideas this late. Keeping
  them to one or two sentences each (their fold budget) is what keeps them from becoming
  new arguments.
- **Links.** At most one outward link per beat (the Harjot Gill episode in beat 2, the
  decisions link in beat 3). The Conclusion is not the place for a reading list.

### 10. Five decisions to make before (or at the start of) the sitting

1. **Order:** Tree Shaker first (recommended) or the spine's order?
2. **Polls:** none, Discussions polls, or one question aimed at the decisions? Then
   update `^polls-preview`.
3. **Rename or rewrite tease:** here, in §4's opener, or nowhere?
4. **"Out of tokens":** paused, maintenance-only, or still your daily driver?
5. **The last line:** write it first. It also sets the intro's promise sentence.

## Implementation: the recommended epic

**Two phases, run serially, both `size: medium`.** Phase 1 is pinned to `@xlarge`.
Phase 2 is pinned to an `@xlarge` member from a *different provider* than phase 1's
actual model (for example `codex/gpt-6.1-sol@xhigh` if phase 1 lands on Claude), so the
review isn't anchored on the author.

| Phase | Job | Done when |
| --- | --- | --- |
| `guidance` | Verify each fact the bullets cite: Discussions state, decision count, intro stats, the launch task text. Write the five bullets from the final report's drafts in the template above (≤ 120 words, banned-phrase list). `bob records update sase_blog_zettel <stem> -n '<bullet>' -d` and review the dry run, then write it. Then add ` #hide` to the end of the first line of each listed agent bullet (raw edit; touch nothing else). Run `bob albums sync`, `bob albums check`, `bob records check`. | The close track shows 5 visible agent bullets (one per record) plus your 2 notes; the hidden counts match; no other section's track changed; checks pass |
| `review` | Read **only the regenerated track**, the way you will at the sitting. Score each bullet: (1) says its beat position; (2) links are correct; (3) Skip prevents overlap with the intro, §4, and §5; (4) any open decision is stated; (5) ≤ 120 words; (6) no agent-provenance jargon; (7) every fact checks out. Fix the bullets this epic wrote, in place (same-day agent text), then re-sync. | Every bullet passes the rubric; track regenerated |

**Conventions:**

- No edits to `sase_blog_contents.md`, `claim:` fields, or your notes.
- No article prose.
- Scratch files go outside the workspace.
- Do the CLI appends before the raw `#hide` edits, and confirm `git -C ~/bob status` is
  clean afterwards. Read bob's `docs/records.md` (via `/sase_repo`) for lock and commit
  behavior before mixing the two.
- Follow-ups go in as `PROPOSED FOLLOW-UP:` notes:
  - add the "one live agent bullet per record; hide what you supersede" rule to the
    album note after the pilot;
  - roll the format out to the other six tracks;
  - only if that rollout happens, a `bob records update --hide-note <timestamp>` verb,
    so the next pass needs no raw edits.

**Plan decisions to expose:**

- `close_order` = `shaker_first` (default) | `spine_order`
- `your_notes` = `keep_visible` (default) | `hide_too`
- `rewrite_mode` = `append_and_hide` (default) | `edit_in_place`

The polls question is not an epic decision. It is yours to make while writing, and the
guidance only surfaces it.

## Alternatives considered

- **Literal all-`xlarge` epic.** Rejected: nested plan gates, unlikely to finish before
  Dec 10, and no quality gain over `medium` + `@xlarge`, because the model is the same.
- **One phase per record.** Rejected: it fragments the arc, which is the whole point of
  the guidance.
- **No epic; the lead applies the synthesized bullets directly.** This is the cheapest
  path, and a fine fallback if the epic can't launch tonight. It loses the independent
  review, though, and the review is what catches agent-speak, which is the problem you
  reported.
- **Build a bob hide-note verb first.** Deferred: 14 tokens don't justify new CLI
  surface. Revisit if the format rolls out to all 74 records.
- **Roll out to all seven sections now.** Deferred: the Conclusion is sitting 1, so it
  is the natural pilot. Decide after you've written from the cleaned track once.

## Recommended solution

1. **Adopt the plan with adjustments A1–A7.**
   - Hide only agent-written history.
   - Append one fresh `⚓`/`📎` guidance bullet per record and hide the bullet it
     replaces.
   - Put carries on the anchor line.
   - Carry each proposed-claim decision into the guidance.
2. **Launch a two-phase epic (`guidance`, then `review`), both `size: medium` and
   pinned to `@xlarge`, with the review on a different provider.** Start from the five
   drafted bullets above. Target: done before your Dec 10 sitting.
3. **Use this report's general guidance at the sitting.**
   - Order: Tree Shaker → Factories (+ Monorepo, + Recursive) → Out of Tokens.
   - Length: about 400–550 words.
   - Answer the intro's pride paragraph.
   - Defer readiness to §4 and future work to §5.
   - Settle the polls conflict, and write the last line first.
4. **After the sitting, decide on rollout.** If the cleaned track helped, apply the
   same format to the next sitting's section (§4 Not Ready, Dec 11) and add the
   one-live-bullet rule to the album note.

## Sources

- Vault, read-only:
  - `~/bob/sase_blog_zettel/tracks/section/{close,intro,future,not_ready}.md` and the
    five record files
  - `~/bob/sase_blog_contents.md`, `~/bob/sase_blog.md`, `~/bob/sase_blog_v1_draft.md`,
    `~/bob/sase_blog_launch.md`, `~/bob/done/sase_blog_done.md`
  - Bob's `hide_tag_reading_surfaces` ref source (the `#hide` rule)
- SASE:
  - `sase_sizes.md`, `decisions:size-alias-effort-ladder`
  - `docs/reference/providers/models.md`
  - `plan:202612/sase_blog_anchor_fold_cut.md`
  - `research:202612/sase_blog_next_steps/sase_blog_next_steps.md`
  - `sase/memory/decisions/` (32 files)
- `gh repo view sase-org/sase` (visibility, issues, Discussions), 2026-12-09.
- [GitHub Docs: Participating in a discussion (polls)](https://docs.github.com/en/discussions/collaborating-with-your-community-using-discussions/participating-in-a-discussion)
- [arXiv:2611.06946, *Beyond the Agent Harness*](https://arxiv.org/abs/2611.06946) (abstract only)
- [Harvard College Writing Center: Ending the Essay: Conclusions](https://writingcenter.fas.harvard.edu/conclusions) (seen via search excerpts; the page blocked direct fetch)
- [UNC Charlotte Writing Resources Center: "In Conclusion"](https://pages.charlotte.edu/unccwrc/blog/2017/06/02/in-conclusion/)
- [Howard Community College: Conclusions](https://pressbooks.howardcc.edu/engl087/chapter/conclusions/)
- "Tree shaker, not a jelly maker": I found no published source for the idiom, only
  the related Erasmus line about laying "the egg that Luther hatched"
  ([Christian History Institute](https://christianhistoryinstitute.org/magazine/article/ch-145-dyk-erasmus)).
  That's why the guidance suggests a half-sentence gloss.

Library check: 2 of 2 candidate readings are already in your library (1 finished: the
Harjot Gill episode; 1 queued since 2026-12-03: *Beyond the Agent Harness*).
