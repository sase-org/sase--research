# A `claim` and `section` for the "Agent Hijack" zettel

> **Research query:** Help me find the best `claim` (one to four sentences) and `section`
> for a new `~/bob/sase_blog_zettel/` record note about Agent Hijack (task
> `^agent-hijack-record` in `~/bob/sase_blog.md`), using bob-cli's `glossary:record-note`
> strand for context. End with a recommended claim and section.

_Researcher: cld · 2026-12-04 · sase `dc4887d32f`_

## Bottom line

```text
A SASE agent runs headless, so there's no Esc key to hit when one stalls, and killing it gives up the work along with the process. A hijack stops the turn but keeps the work — its workspace, half-finished diff, and place in the session — so I choose who takes the next turn: the same model, the same model with a hint, or a smarter one, even from another lab.
```

**Section:** `turn` (🔁 Turn < Session < Clan < Tribe). This is the section the task
already names, and it holds up on the evidence.

The claim is two sentences, 359 characters, and 71 words. The first sentence states the
problem, and the second gives the mechanism and the payoff. It describes what hijack is
*for*. It does not say that hijack is dependable today, because it is not yet (see
[what the claim must not overstate](#what-the-claim-must-not-overstate)). It survives
`bob records new … --dry-run` unchanged (see [ready-to-run capture](#ready-to-run-capture)).

## What a good claim has to do here

These rules come from the album note, bob-cli's `glossary:record-note`, and the album
guide.

- **It is the blurb.** `index_facets: [status, claim]` puts the claim after the title in
  the generated `[!records]` index, in record cards, and in the Base view. It has to
  stand alone as a dek, not read as a topic label.
- **One argument, in my own voice.** The album's contract is "one claim per record, in
  my own voice". The album guide says that if you can't state the point, it isn't a
  topic yet. Evidence goes in dated `## Notes` bullets, not in the claim.
- **Length.** The existing claims run from one line to about 400 characters. The turn
  section's neighbours sit between about 130 and 290 characters, and *Glossary and
  Decisions Memory Webs* reaches 414. A record that introduces a mechanism plus a choice
  can justify two sentences.
- **Hygiene.** Use a single line with no backticks and no embedded double quotes, so it
  renders identically in YAML, the callout, and Base. Em dashes are already used across
  the album.
- **Add something the section lacks.** The turn section already has single-turn agents,
  finalizers, `#fork`, the turn/session/clan/tribe ladder, swarms, subagents, and the
  Codex-app comparison. None of these records says what *I* can do when a turn goes
  wrong. That gap is what this record fills.

## Why this claim

**Sentence 1: the problem, in terms any Claude Code or Codex user knows.**

- In an interactive agent CLI you press Esc, steer, and maybe `/model`. A SASE agent is a
  headless single-turn run (`decisions:single-turn-agents`), so that affordance doesn't
  exist. The repo's docs show no other way to steer a running agent. I searched for
  steer/interject/attach and found nothing.
- Before hijack, every stop path gave the workspace back to the pool: `x` kill, `,x`
  kill-and-edit, `sase agent restart`, and auto-restart. The 2026-11-02 design report
  says a stalled run's partial diff survives "only by accident". "Gives up the work
  along with the process" is present tense on purpose, because kill still behaves that
  way.
- This sentence also answers the question the neighbouring records raise. *Agents Are
  Single-Turn* says nothing ever promises to resume, so the reader wonders what happens
  when a turn goes off the rails. This record is the answer.

**Sentence 2: the mechanism and the payoff, in turn vocabulary.**

- "Stops the turn but keeps the work" is a plain-English version of the line both
  hijack reports led with: a hijack separates **stopping execution** from **giving up
  the work**. The glossary says the same thing: it "stops a session's occupying turn
  while retaining its numbered workspace claim, agent node, and recovery evidence."
- "Place in the session" covers the details that make this more than a stash:
  - waiters stay parked and then follow the successor;
  - the bead claim, goal, and commit baseline are inherited;
  - the successor is the next turn of the *same* session.
- "I choose who takes the next turn" is the recovery panel's keep-the-work group:
  - *Continue* runs the same model.
  - *Instruct* runs the same model with a continuation prompt I edit, which is the hint.
  - *Escalate* moves up the `escalation_ladder` (`@large` → `@xlarge`) and becomes
    *Switch* at the top rung.
- "Even from another lab" is accurate. The size aliases span providers (the default
  `@xlarge` example is `claude/opus || codex/gpt-6.1-sol || grok/grok-4.7`, per
  `decisions:size-alias-effort-ladder`), and *Switch* picks the first candidate whose
  provider or model differs. This is the meta-harness payoff: Claude Code can't hand a
  stalled Codex turn's diff to Opus, but SASE can. The claim states it as a possibility
  ("even"), not a guarantee.
- It is in my voice. The original Keep idea (2026-10-30) was: *"These will allow me to
  kill a running agent and then run a smarter agent in the same workspace to finish up
  the work when necessary."* The claim is that sentence, explained to a reader.

**What it deliberately leaves out:** latches, safe boundaries, monitor and gate hijacks,
snapshots, exit codes, and the 120-second force bound. Those are true and hard-won, but
they belong in `## Notes` or the draft, not in a one-argument blurb.

## Why `turn` is the right section

| Candidate | Case for | Case against | Verdict |
| --- | --- | --- | --- |
| **`turn`** (🔁 Turn < Session < Clan < Tribe) | Hijack is defined entirely in turn terms. It stops the *occupying turn*. It latches at turn boundaries (finalizing turns, staged handoffs, executing gates, settled monitors). The successor is the *next turn of the same session*. The 2026-11-02 report put it this way: "in the glossary's transcript metaphor, a hijack is the human's move." The task names this section. | Its title sorts first in the section, so the Bob walk shows it before *Agents Are Single-Turn*. | **Recommended.** The walk order is only navigation; the album guide says `sase_blog_contents.md` alone sets article order, so place it after the single-turn and ladder records there. |
| `the_agent_clis` (🤖 Agent CLIs) | My 2026-12-04 highlight comment on the album-additions report said "the_agent_clis? This might be ready now." Cross-provider escalation is an agent-CLI story, and it pairs well with *Auto-Retry Agent Failure*: auto-retry handles failures you can *predict*, hijack handles the ones you can't. | That section is about integrating provider CLIs (installs, retries, usage limits, model-agnosticism). Hijack's core idea, stop versus give up, is about turns and custody, not about any one CLI. | Runner-up. Use it as a cross-link: add a note on *Auto-Retry Agent Failure* pointing here. |
| `not_ready` (🛑) | The 2026-11-25 album-additions synthesis said that, for the launch post, hijack is "a limitation bullet … not a brag", because "Fix agent hijacking!" was my top open task. | That advice came before the November 16–17 dependability epic and the December 3 fix. A limitation bullet doesn't need its own record. | Don't use for this record. If needed, mention hijack in a not-ready record's notes instead. |
| `future` (🔮) | *Delete Stuff* already lives there and names hijack as deletion candidate #1. | The feature exists and is in use. Future Work is for things SASE doesn't do yet. | No. |

## Verified facts the claim rests on

| Fact | Evidence |
| --- | --- |
| A hijack stops the occupying turn but keeps the workspace claim, the agent node, and the recovery evidence. The turn settles as `hijacked` (⏏ HIJACKED) and waiters stay parked. | `glossary:agent-hijack`; `docs/reference/glossary.md#agent-hijack` |
| Every other stop path releases the workspace. | 2026-11-02 consolidated design report ("Agent Hijack: Stop the Turn, Keep the Work"); user guide "Kill vs. hijack" table (2026-11-05) |
| The recovery actions are Continue, Escalate, Instruct, Re-run command, Restart, Edit, and Dismiss. Continue, Escalate, and Instruct keep the workspace and preserve the goal, the bead claim, repo responsibilities, the commit baseline, and autonomy. | `docs/reference/agents/agent-sessions.md` § Hijack recovery |
| The successor gets the predecessor's transcript by default (`successor_context: fork`), falling back to a brief when the transcript is too large. | `src/sase/default_config.yml` lines 127–140 |
| Escalate moves up `["@large", "@xlarge"]` and becomes Switch (a different provider or model) on the top rung. The size aliases span labs. | `default_config.yml:136`, `:2008`; `decisions:size-alias-effort-ladder` |
| A SASE agent is one provider turn, and continuation is always a new turn launched by the host. | `decisions:single-turn-agents`, `decisions:handoffs-end-through-host-completion` |
| No steering or interjection mechanism exists for a running agent. | `grep` of `docs/reference` for steer, interject, and attach found only unrelated provider-pool usages |
| The origin is my own idea: "kill a running agent and then run a smarter agent in the same workspace". | `~/bob/done/sase_done.md` `^agent-hijack-turns` (Keep idea, 2026-10-30; completed 2026-11-15) |

## What the claim must not overstate

The claim makes no reliability promise, and these points are why. They also belong in
the record's notes so the draft stays honest.

- **"Fix agent hijacking!" is still open.** `~/bob/sase.md` `^fix-agent-hijacking` is
  high priority, scheduled for 2026-12-08, and was created 2026-11-15 with an apollo
  screenshot.
- **The 2026-11-15 dependability report found hijack "broken for every real agent".**
  "No hijack has ever succeeded on apollo." The tests passed only because they faked
  exactly the inputs that were broken in production. The four-phase fix (canary, durable
  latch, monitor and waiter coverage, hardening) landed on 2026-11-16 and 2026-11-17.
- **Apollo still has no hijack records today.** `~/.sase/agent_hijacks/` holds only lock
  files.
- **Athena has exactly one hijack record, and it is unresolved.**
  - Agent: `bob-cli-tk.1--2` (Codex, `gpt-6-luna`, effort xhigh).
  - It was hijacked on 2026-12-03 at 08:28, after about 14 minutes, with its last tool
    an `Edit` 28 seconds earlier.
  - It is still in state `held`, carrying the error "owner liveness or process identity
    is uncertain; retain latch custody".
  - The same morning, the task "Fix 'provider disabled' message when escalating hijacked
    agent!" was filed from athena, and commit `dcfe8c6e3b` "fix(hijack): allow
    soft-disabled recovery targets" landed at 09:58. That task closed on 2026-12-04.
  - I am inferring from timing and host that this escalation was the one that hit the
    bug. I did not confirm it from the transcript.
- **Cost.** Hijack accounts for:
  - about 88 commits mentioning hijack, almost all between 2026-11-03 and 2026-12-03;
  - 73 modules and about 19.4k lines of Python in `src/sase/agent/hijack/`;
  - about 3.6k lines of TUI code;
  - about 21.6k lines of hijack tests.

  This does not count the Rust side in sase-core.

So the honest framing is that the *idea* is ready to claim and the *implementation* is
still earning it. That matches my own 2026-12-04 comment, "This might be ready now."

## The tension with *Delete Stuff*

*Delete Stuff* (section `future`, created 2026-11-29) currently claims: "I should
probably delete a bunch of features like agent hijacking before implementing anything
new." If both records ship unchanged, the post praises hijack in one section and
volunteers it for deletion in another. Pick one of these:

1. **Swap the example in *Delete Stuff*** for a feature I don't defend elsewhere in the
   post. This is the simplest fix.
2. **Keep both and make the contradiction the point.** Hijack is my best recovery story
   and also the most expensive keypress in SASE (the line counts above). That fits *SASE
   Is Too Complex* well, as a dated note there or on this record. I lean toward this
   one: the post is candid about complexity, and this is the most concrete example of
   it.

Either way, the new record's claim should stay single-argument. Don't fold the
contradiction into it.

## Runners-up

1. **"Two buttons".** This is the principle-first version, and the one to use if the
   Esc-key metaphor feels too cute.

   > Stopping an agent and giving up its work should be two different buttons. A hijack
   > ends a stalled agent's turn but keeps its workspace, half-finished diff, and place
   > in the session, so the next turn can pick up where it left off, on the same model
   > or a smarter one.

   It is crisper as a principle. It loses the why-SASE-needs-this setup (headless means
   no Esc) and the other-lab payoff.

2. **Turn-boundary framing.** This is the most "section-native" version.

   > Because a SASE agent is a chain of turns rather than one long process, taking over
   > a stalled one is just another turn boundary: the hijack is my move, and the next
   > turn inherits the workspace, the half-finished diff, and the session.

   It is elegant for readers who have already absorbed the turn ladder, but it is
   abstract for a blurb read cold in the index.

3. **One-liner,** if I want it under the section median.

   > Stopping a stalled agent shouldn't mean giving up its work: a hijack ends its turn
   > but keeps its workspace and half-finished diff, so a smarter model can take the
   > next turn right where it left off.

4. **The candid version (not recommended as the claim).**

   > Hijack is my favorite recovery story and the most expensive keypress in SASE.

   This is two arguments. Keep it for a note or for *SASE Is Too Complex*.

## Suggested `## Notes` for the record

These are dated note bullets, so evidence stays out of the claim:

- Origin, in my words: "kill a running agent and then run a smarter agent in the same
  workspace to finish up the work when necessary" (Keep, 2026-10-30).
- The `,k` mnemonic is "kill, keep". The kill dialog also offers "Hijack instead", so I
  find it at the moment I reach for `x`.
- Pairs with *Auto-Retry Agent Failure*: auto-retry covers failures I can predict, and
  hijack covers the ones I can't.
- Pairs with *The Fork Macro*: Escalate's successor inherits the hijacked turn's
  transcript by default, which is a fork onto a different model in the same workspace.
- Cost and status as of 2026-12-04: about 88 commits, about 19.4k plus 3.6k lines of
  code, about 21.6k lines of tests, one real hijack on athena still `held`, and "Fix
  agent hijacking!" still open. Decide how this squares with *Delete Stuff*.
- Screenshot to find for the draft: a ⏏ HIJACKED row and the recovery panel.

## Ready-to-run capture

I dry-ran this exact claim with `--dry-run`, so nothing was written. The output came out
clean and puts the record first in the 🔁 section. The default stem works; `--stem
agent_hijack` is refused because explicit stems allow only `[A-Za-z0-9-]`.

```bash
bob records new zettel 'Agent Hijack' \
  --set status=seed --set section=turn \
  --set claim="A SASE agent runs headless, so there's no Esc key to hit when one stalls, and killing it gives up the work along with the process. A hijack stops the turn but keeps the work — its workspace, half-finished diff, and place in the session — so I choose who takes the next turn: the same model, the same model with a hint, or a smarter one, even from another lab." \
  --dry-run
```

Or capture it from Bob with `Agent Hijack @sase_blog_zettel/`.

## Sources

- `~/bob/sase_blog.md` `^agent-hijack-record`; `~/bob/sase_blog_zettel.md` (album schema,
  section labels, 61-record index); the turn-section records and `delete_stuff.md`.
- bob-cli memory `glossary:record-note` (via `sase memory read -p bob-cli`).
- sase memory `glossary:agent-hijack` (and its depth-1 terms), `roster:decisions`.
- sase docs: `docs/reference/glossary.md`,
  `docs/reference/agents/agent-sessions.md` § Hijack recovery;
  `src/sase/default_config.yml` (`agent_hijack`, size aliases); `src/sase/agent/hijack/`;
  `git log --grep=hijack`.
- Bob references, read through `bob ref code --source`:
  - `agent_hijack_held_workspace_recovery` (2026-11-02 consolidated design report);
  - `agent_hijack_user_guide` (2026-11-05);
  - `agent_hijack_dependability` (2026-11-15);
  - `sase_blog_zettel_album_additions` (2026-11-25, plus my highlight comment);
  - `glossary_decisions_webs_zettel_claim` (format precedent);
  - `sase_blog_zettel_section_schema`;
  - `sase_blog_zettel_album_guide`.
- Task history: `~/bob/sase.md` (`^fix-agent-hijacking`, `^fix-hijack-provider-disabled`)
  and `~/bob/done/sase_done.md` (`^agent-hijack-turns`).
- Hijack ledgers: `~/.sase/agent_hijacks/` on apollo (empty) and on athena (one `held`
  record, read over Tailscale SSH).
- No web research. The comparison with interactive CLIs (Esc to interrupt, `/model` to
  switch) is general knowledge of Claude Code and Codex, and the claim doesn't depend on
  it.

## Recommended claim and section

**Claim:**

> A SASE agent runs headless, so there's no Esc key to hit when one stalls, and killing
> it gives up the work along with the process. A hijack stops the turn but keeps the
> work — its workspace, half-finished diff, and place in the session — so I choose who
> takes the next turn: the same model, the same model with a hint, or a smarter one,
> even from another lab.

**Section:** `turn` (🔁 Turn < Session < Clan < Tribe).
