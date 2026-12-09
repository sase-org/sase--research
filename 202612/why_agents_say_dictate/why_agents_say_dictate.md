# Why research agents keep telling you to dictate

> **Research query:** Why have research agents been so insistent that I dictate the
> sections instead of typing them? (Context: `sase_blog_next_steps` and the related
> reports in this repo.)

![Timeline from June to December 2026. Top lane: research reports that prescribe dictation (Jul 28 with 9 mentions, Aug 2 with 40, Oct 23 with 34, and six December reports with 179), each with an arrow back to a single June task. Bottom lane: what dictation actually did. The Jun 11–14 WisprFlow brain-dump succeeded. The Aug 1 "dictate 18 answers" attempt stalled in a day. Four "dictate ≥150 words" tasks ran from Oct 23 to Nov 20 and were cancelled without being started. Ten dictation sittings are scheduled for Dec 10–19.](dictation_lineage.png)

*Every "dictate" goes back to the same June task. The reports' dictation plans either
stalled or never ran.*

## Bottom line

- **The insistence rests on one data point.** In July, the authorship-gap report found
  that exactly one blog task had finished on time without an agent: the Jun 11–14
  WisprFlow brain-dump. From that, it ruled *"Dictation is non-negotiable."* Each later
  report started from the report before it, and the rule came along each time.
- **Nobody re-tested it.** Dictation plans stalled in August and never ran in
  October–November. Each time, the next report blamed the container (one file, then
  per-card drafts) and kept the verb. By December, 3 of the 6 blog-planning reports say
  "dictate" without citing any evidence at all.
- **It's now written into your vault.** The album schema says *"dictate it in the spine,
  never here,"* and old task titles say *"dictate ≥150 words."* Agents reading the vault
  take that as your own convention, which closes the loop.
- **The microphone was never the point.** What the reports actually need is that you
  write the words, one section per sitting, with no editing or lookups mid-draft. Typing
  does all of that. **Type the sittings, keep those rules, and tell the agents.**

## Where it started

The July report (`first_post_authorship_gap`) made a sharp, correct diagnosis. The 2,417
lines of agent-written blog prose had stalled because *you were being asked to approve
someone else's voice*. To get your own voice onto the page, it reached for the one
method that had worked:

> Dictation is non-negotiable: it is the only blog method in your ledger that ever
> completed on time (the WisprFlow brain-dump, 2026-06-11 → 06-14).

It added a second clue: one of your prompts said *"my Cheetos repo"*, a transcription
slip for "chezmoi". That's real evidence that you **dictate prompts** to agents. It
isn't evidence that dictation is how you **finish prose**.

The weak spot is what the brain-dump actually was: a **list of what the post should
contain**, done in one sitting, with nothing to judge. That's a different job from
drafting a 150-word section, and the evidence can't separate "it was spoken" from "it
was small and low-stakes."

## How it got locked in

![Flowchart: the June brain-dump is cited as proof in the July report, where n = 1 becomes "non-negotiable". That rule is inherited by the next research agent, which reads prior reports and the vault and prescribes dictation again with a new container. The plan stalls or is cancelled; the diagnosis blames the container, which keeps dictation and feeds back to the next agent. The prescription is also written into vault task titles and the album schema, which the next agent reads as your rule.](lock_in_loop.png)

*Two loops feed the next agent: failures get blamed on the container rather than the
method, and the prescription gets written into the vault the next agent reads.*

| Report | What it said about dictation | Evidence it gave |
| --- | --- | --- |
| Jul 28 · authorship gap | "Dictation is non-negotiable" | The June brain-dump; the "Cheetos" slip |
| Aug 2 · directed zettelkasten | "Rules, carried forward because they are correct: dictate (WisprFlow…)" | The July report. R1 had stalled, and the report blamed "1 file instead of 18" |
| Oct 23 · writer's block | "Dictate zero drafts (your WisprFlow brain-dump finished in 3 days)" | The June task again, plus generic "talk it out" writing advice |
| Dec 4 · album → v1 | "The one modality that reliably produces finished writing… is dictation" | Prior reports. The four October dictation tasks had been cancelled two weeks earlier, and it doesn't mention them |
| Dec 6–9 · playbook, verdicts, next steps | "Ten dictation sittings" | None; by now it's assumed |

Research swarms make this look stronger than it is. Five provider drafts (cdx, cld, gem,
grk, mus) each read the same prior reports, so "5/5 agree" is one source repeated five
times, not five independent confirmations.

## What the record actually shows

| Attempt | Method | Outcome |
| --- | --- | --- |
| Jun 11–14 brain-dump (your idea, before any report) | WisprFlow | ✅ Done in 3 days, but it was a list, not prose |
| Aug 1 R1: "dictate 18 answers" | Prescribed dictation | ⚠️ Produced `why_sase.md`, then stalled in a day |
| Oct 23: four "dictate ≥150 words" zero-drafts | Prescribed dictation | ❌ Never started (blocked on a spike that was itself cancelled); cancelled Nov 20 |
| Dec 10–19: ten sittings | Prescribed dictation | ⏳ Not started |

Prescribed dictation is **0 for 2**, with one plan still pending. The October report
found a better predictor in your own ledger, then kept prescribing dictation anyway.
Tasks finished when they had **one concrete artifact and one sitting**. They stalled
when they demanded **open-ended judgment over the whole document**. That describes the
brain-dump better than "it was spoken" does. It also covers things that finished with no
dictation recorded: 17 annotations per Highlights snapshot, and the 74 album claims
written "in my own voice."

## Keep these, whatever you type with

The useful parts of the advice don't depend on the microphone:

1. **You write every sentence; agents never draft prose.** The July ghost-draft
   failure is the real lesson, and it still holds.
2. **Zero-draft discipline.** Don't delete, don't look things up, and drop a
   `[VERIFY: …]` tag instead. Dictation enforced this mechanically, but you can type
   with backspace "off" just as well.
3. **One section per sitting, capped at 1–2 🍅,** with the track page open beside you.
4. **Read the finished draft aloud** on the rewrite pass, and ask of each paragraph,
   "Would you say this out loud?" That's a voice *check*, not a way of drafting, so keep
   it.

Speaking is still a good **fallback**. If a sitting stalls twice, talk through "What
happened the last time I used this?" for ten minutes (the October report's own unblock
rule).

## Recommendation

- **Type the Dec 10–19 sittings.** Read every "dictation sitting" in
  `sase_blog_next_steps` as a "writing sitting". Nothing else in that plan changes.
- **Break the loop so the next agent stops re-prescribing it:**
  - In the album schema (`sase_blog_zettel.md`), change the anchor description from
    "dictate it in the spine" to **"write it in the spine"**.
  - Add a dated note to `sase_blog.md`: *"I draft by typing. Don't prescribe a drafting
    modality."*
- **If typed sittings stall too,** that's the first real evidence about modality in six
  months, and it's worth a dated note. Until then, treat "dictate" in these reports as
  shorthand for "you write it, in one pass, without stopping."

## Sources

Research reports (`research:` refs in this repo):

- `202607/first_post_authorship_gap/first_post_authorship_gap.md` (plus `__b`): the
  origin. R1, "Dictation is non-negotiable," the June ledger table, and the "Cheetos"
  slip.
- `202608/directed_zettelkasten_first_post/directed_zettelkasten_first_post.md`: "rules
  carried forward because they are correct," and R1's stall blamed on one file.
- `202610/sase_blog_writers_block_task_plan/sase_blog_writers_block_task_plan.md`:
  "dictate zero drafts," the four dictation task cards, and the one-artifact/one-sitting
  finding.
- `202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md` (plus `__grk`): the
  "reliably produces finished writing" claim and the lineage list.
- `202612/sase_blog_anchor_fold_playbook/sase_blog_anchor_fold_playbook.md`: the
  dictation beat and the proposed schema wording.
- `202612/sase_blog_next_steps/sase_blog_next_steps.md`: "ten dictation sittings."

Vault state, checked 2026-12-09 (read-only):

- `done/sase_blog_done.md`: the Jun 11–14 brain-dump (done), the four `dictate ≥150
  words` tasks (cancelled 2026-11-20), and "Cancel Spike 0!" (done 2026-11-20).
- `sase_blog_zettel.md`: the anchor status description *"dictate it in the spine, never
  here."*

Counting method: case-insensitive matches of `dictat` across every `.md` file in each
report's directory, drafts included. "Cites no evidence" means no file in the directory
mentions WisprFlow, `first_post_authorship_gap`, or "only blog method." The timeline was
rendered with matplotlib 3.11.2, and the loop with Mermaid CLI 12.0.0 (635 × 758 px, 100%
fit).
