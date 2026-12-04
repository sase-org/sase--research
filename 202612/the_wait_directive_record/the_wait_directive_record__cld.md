# A `claim` and `section` for "The Wait Directive" (sase_blog_zettel)

> **Research query:** What is the best `claim` (one to four sentences) and `section` for the
> new `~/bob/sase_blog_zettel/` record note asked for by the `^wait-record` task in
> `~/bob/sase_blog.md` ("Add 'The Wait Directive' to 'Prompt Macros' section!"), given
> the bob-cli project's `glossary:record-note` strand?
>
> Researcher: cld (one of five). Date: 2026-12-04.

## Bottom line

**Section:** `macros` (📜 Prompt language (macros)).

**Claim:**

```text
In SASE, agents never wait on each other; their prompts do. One line like %w:planner parks a new agent, holding no model, workspace, or runner slot, until the work it names has succeeded, so I can type the next step the moment I think of it instead of babysitting the current one. Epics, research swarms, and %repeat chains are all built from that same line.
```

Three sentences, about 370 characters. The first sentence is the hook, the second gives
the mechanism and what it saves me, and the third shows the scale. Every factual clause
is checked against the current sase HEAD and my prompt history (see
[Verified facts](#verified-facts-the-claim-rests-on)). The claim has no backticks, so it
renders cleanly in the album's `[!records]` callout and in the Base views (see
[Formatting](#formatting-and-field-hygiene)).

## What the record has to be

From bob-cli's `glossary:record-note` strand and `~/bob/sase_blog_zettel.md`:

- A record note is a durable item in an album's folder. Its frontmatter schema holds facts,
  and dated `## Notes` bullets hold observations. This album sets `dated_notes: true`.
- The album's contract is *"Topic-sized pieces of my SASE posts, one claim per record, in
  my own voice."* `claim` and `section` are both required. `claim` is an `index_facets`
  entry, so it appears as the record's one-line blurb in the generated index
  (`Title — 🌱 Seed · <claim>`). It has to read as a standalone dek, not a topic label.
- The album guide's 🌱 Seed bar is "a title and a real one-sentence claim." Evidence,
  screenshots, and counts go in `## Notes` and later `## Draft`, not in the claim.
- Use current names: "Macros, not Xprompts". `%wait` is a **directive** (`%`-prefixed,
  stripped before the model sees the prompt), not a macro (`#`-prefixed). The title "The
  Wait Directive" is already correct.

## Where the record sits

The `macros` section currently walks in title order:

1. *Agent Control Flow*: "Agent control-flow … should be able to be specified
   deterministicly in the prompts used to launch those agents."
2. *Layers of Prompt Management*
3. *Model Alias Pools*: "The provider/model pair … should be able to be specified
   deterministicly in prompts…"
4. *The Prompt Composer*
5. **The Wait Directive** (new; sorts last, because "W" comes after "P")

(The pending `^record-alternations` record, "Alternations", will sort first.)

This placement has three consequences for the claim:

- **Don't restate *Agent Control Flow*.** That record states the principle that
  coordination belongs in the launch prompt. This record is its proof by example: the
  concrete directive that delivers on the principle, and what that buys in practice.
  Avoid "deterministically" so the two adjacent blurbs don't echo each other. *Model
  Alias Pools* already repeats that word.
- **Don't steal *Agents Are Single-Turn* or *A Gate Never Blocks an Agent*.** Those records
  are about a *running* agent's own continuation (monitors, gates, handoffs). `%wait` is
  about an agent that has *not started yet*. That is a different moment in the lifecycle,
  so "holding no model, workspace, or runner slot" doesn't conflict with them.
- **Don't re-argue *Mayor vs Cockpit*.** It already lists "waits" among the things SASE
  keeps out of LLM hands. This claim should show what that looks like from my keyboard,
  not repeat the contrast with Gas Town.

## Why the recommended claim

- **Sentence 1, the hook: "agents never wait on each other; their prompts do."** It is
  arguable, quotable, and specific to SASE. In subagent and orchestrator designs, an
  agent, or a supervising LLM, does the waiting: it polls, sleeps, or holds a session
  open. In SASE the dependency is declared in the follower's launch prompt and the host
  enforces it before the follower's turn ever starts. The sentence also pairs with the
  `single-turn-agents` decision ("continuation is always mechanical, never a promise to
  resume") without restating it.
- **Sentence 2, mechanism plus payoff.**
  - "One line like %w:planner" shows how small the syntax is. `%w` is the real alias.
  - "Holding no model, workspace, or runner slot" is the cost story, and it is verified:
    workspace claiming has been deferred for WAITING agents since 2026-03-10, and the
    runner-capacity gate is the last admission stage, after dependencies.
  - "Until the work it names has succeeded" carries the strict, success-only semantics
    without jargon. A failed, killed, or crashed dependency never releases a waiter, and
    there is no fail-open.
  - "Type the next step the moment I think of it instead of babysitting the current one"
    is the 😈 pain / 😇 SASE move from the old Wave-1 CARD ("😈/😇 bullets for `%wait`
    and `#fork`"), compressed into one clause. It is also what my prompt history shows I
    actually do (see [usage](#how-i-actually-use-it)).
- **Sentence 3, scale.** Without it, `%wait` reads as a convenience flag. With it, the
  claim says SASE's biggest multi-agent structures are built from the same one-line
  primitive I type by hand. That holds for epic phase prompts, the research-swarm macro
  that produced this report, and `%repeat` chains. It is the strongest thing a reader can
  take away, and it gives the Draft an obvious follow-on: AXE chops, Telegram, and the
  TUI's fork actions also emit `%wait` lines, and the Agents tab draws clan waves from
  them.
- **It doesn't go stale quickly.** No counts, no keyword list (`bead=`, `hood=`,
  `for_epic=`, `target=`), and no claims about remote machines, which are still an open
  task. Those details will change. The three sentences describe behavior that has been
  stable since February.

## Alternatives considered

| # | Claim | Verdict |
|---|-------|---------|
| A | *One %wait line lets me queue the next agent before the current one finishes; the host parks it, holding no model, workspace, or runner slot, until the work it names has succeeded.* | **Best one-sentence fallback.** It meets the Seed bar exactly but drops the "same line builds epics" scale point. |
| B | *Every multi-agent pipeline in SASE (epics, research swarms, %repeat chains, and the follow-ups I type by hand) is built from one directive, %wait, which says what must succeed before an agent may start.* | Strong architecture claim, but it loses the human payoff, and "every" overstates it, because session-child `%id(…, session=)` launches also wait on their parent. |
| C | *A %wait never fails open: an agent starts only after its dependency succeeds, and a dependency that can never succeed raises an alarm instead of letting the next step run on bad output.* | True and distinctive, but it's a supporting property, not the headline. Put it in `## Notes` / `## Draft`. |
| D | *About one in five prompts I type carries a %wait, usually "plan from that research once it lands", because the directive lets me write tomorrow's step today and walk away.* | The most personal option, but it puts a count in the claim, and counts go stale. Keep the statistic as a dated note. |
| E | *%wait grew by absorbing every "wait for X" I needed (agents, clans, hoods, tribes, beads, epics, time) and shrank once, when "how many may run" moved out into %queue.* | Good **lesson** for the Draft ("what must finish first" and "how much runs at once" are different questions), but it's a history, not a claim. |

## Section

**Recommend `macros`.** The task names the section explicitly, and the fit is right on
the merits:

- The record is about a prompt-language construct: a `%` directive with colon,
  parenthesized, and bare forms, parsed and stripped by the macro layer. It sits directly
  under *Agent Control Flow*, which states the principle it implements.
- Alternatives I rejected:
  - `turn` (🔁 Turn < Session < Clan < Tribe), where *The Fork Macro* lives. `#fork`
    belongs there because its claim is about continuing a session. `%wait`'s claim is
    about declaring a dependency in the prompt. Clan waves and the WAITING lane are
    *consequences* of that, shown in the turn/clan presentation. They belong in this
    record's Draft, not in its section.
  - `automation` (⚙️ Services), because AXE's `wait_checks` job resolves waits. That is
    the implementation, not the point of the record. A reader meets `%wait` in a prompt,
    not in AXE.
- Side note, out of scope: `#fork` implies `%wait` (done 2026-06-19), and the old CARD
  paired them. If the published post merges the Macros and Turn sections, these two
  records should end up adjacent. The `section` field doesn't need to change for that.

## Verified facts the claim rests on

All checked on 2026-12-04 against the sase repo at HEAD `dc4887d32f`, the docs under
`docs/reference/macros/directive-launch.md`, and the vault.

- **What it is.** `%wait:<n>` (alias `%w`) declares a launch dependency. Bare `%wait` means
  "the last named agent." `#t:<time>` is shorthand for `%wait(time=…)`. Source: sase
  `macros.md` reference memory, directives table.
- **Success-only, never fails open.** A named wait unblocks only when the newest matching
  run's `done.json` outcome is `"completed"`. Failed, killed, crashed, still-running,
  malformed, or missing artifacts do not satisfy it. For a clan, session, or workflow
  target, every member has to succeed. When a blocker can never succeed, AXE's
  `wait_checks` posts a red "Wait dependency can never self-resolve" notification naming
  every parked waiter. Nothing expires waiters automatically. Sources:
  `directive-launch.md` §Agent Names, Waits, and Queue Admission, and blog draft
  `axe-background-daemon.md` ("there is no 'fail open' on `%wait`").
- **Free while waiting.**
  - Admission order is *dependencies → time floor → runner-capacity gate*, and "primary
    and linked-workspace preparation starts only after admission" (`directive-launch.md`).
  - Commit `828677c314` (2026-03-10): "Defer workspace claiming for WAITING agents."
  - What exists while waiting is a sleeping runner process. No provider turn runs, so
    "no model" is accurate. "Nothing is spent" would overstate it slightly, which is why
    the claim says "holding no model, workspace, or runner slot."
- **The same line builds the big structures.**
  - *Epics:* `src/sase/bead/work_prompt.py` emits `%w(<phase agents>, for_epic=false)` and
    `%w(bead=<blocker>)` lines into each phase's prompt segment.
  - *`%repeat`:* `src/sase/agent/repeat_launcher.py` prefixes slot *k* with
    `%wait:<slot k-1>`.
  - *Research swarms:* the `#research_swarm` macro (`sase macro show research_swarm`) has
    the `.final` lead `%wait` on each researcher, the image agent `%wait` on `.final`, and
    the linker `%wait` on `.final` plus the image and audio agents.
  - *Also:* AXE chop proposals (`src/sase/axe/chop_proposal_models.py`), the
    Telegram/mobile summary action (`_mobile_agent_summary.py`), and the TUI fork actions
    (`_fork_actions.py`) all emit plain `%wait`/`%w` lines.
- **Presentation follows the waits.** Clan waves (glossary `clan-wave`) are computed from
  members' declared waits: wave 1 has no in-generation waits, and each later wave is one
  more than the highest wave it waits on.
- **History.**
  - `%wait` landed on 2026-02-21 (`1425bcf831`, "Add %name and %wait prompt directives"),
    one week after the sase repo's first commit (2026-02-14). It is one of SASE's oldest
    directives.
  - About 148 commits mention it since then.
  - Vault `done/sase_done.md` traces its growth: `#fork` implies `%wait` (2026-06-19);
    `%time` folded into `%wait(time=)` (2026-06-25); `runners=` (2026-07-13) and
    `priority=` (2026-07-24) were added, then moved out to `%queue` (2026-09-08,
    "retire wait_queue flag"); `bead=` (2026-07-23); `for_epic=` (2026-10-07); and
    `target=session|turn` (2026-10-31).

### How I actually use it

Counted from `~/.sase/prompt_history/*.json`. Only `origin: "typed"` prompts are counted;
origin tagging starts in late September.

| Period | Typed prompts | With `%wait`/`%w` | Share |
|--------|---------------|-------------------|-------|
| Oct 2026 | 501 | 91 | 18% |
| Nov 2026 | 440 | 91 | 21% |
| All typed (Sep–Dec 4) | 1,031 | 196 | 19% |

- 179 of the 196 typed waits (91%) sit in planning prompts (`#plan`, `#if_not_plan`,
  `#if_so_plan`).
- 122 typed waits target a research swarm's `.linker`, 42 are `bead=` waits, and 39 target
  other named agents.
- The dominant shape is `#plan %m:@xlarge %w:research.<id>.linker`. In plain terms: "plan
  from that research as soon as it lands," typed while the swarm is still running.
- Counting every launch prompt, including generated and older untagged ones, 613 of
  1,777 (34%) carry a `%wait`.

This usage is what grounds the "type the next step the moment I think of it" clause.

### Screenshot proof

`~/tmp/screenshots/20260616_115015.png` shows a land-epic agent `sase-4q` WAITING on
`%w:sase-4q.1,sase-4q.2,sase-4q.3,sase-4q.4`. Three phases are DONE and one is RUNNING.
Beside it is a five-deep chain of WAITING follow-ups
(`sase-4q.pretty.w2.w2.f1.f1.w1`) whose names come from the derived `.w`/`.f`
templates. The old vault notes already flag this as "excellent example of how `%wait`
can be useful," and it should be re-shot before Ready, as the directed-zettelkasten
review warned.

## Formatting and field hygiene

- Keep the claim on one line in YAML, double-quoted, with no embedded double quotes and no
  backticks. Existing claims that use backticks (*The Fork Macro*, *Layers of Prompt
  Management*) render as escaped literal backticks in the `[!records]` callout. Plain
  `%wait` and `%w:planner` read fine without code formatting.
- Suggested frontmatter:

  ```yaml
  title: The Wait Directive
  status: seed
  claim: "In SASE, agents never wait on each other; their prompts do. One line like %w:planner parks a new agent, holding no model, workspace, or runner slot, until the work it names has succeeded, so I can type the next step the moment I think of it instead of babysitting the current one. Epics, research swarms, and %repeat chains are all built from that same line."
  section: macros
  ```

  Slug: `the_wait_directive` (parallels `the_fork_macro`). Capture with
  `The Wait Directive @sase_blog_zettel/`, or create it with `bob records new`.

## Suggested `## Notes` seeds

These are dated bullets for the record. They keep the evidence out of the claim.

- PROOF: `~/tmp/screenshots/20260616_115015.png`, a land-epic agent parked on four phase
  agents, plus a five-deep WAITING chain (re-shoot before Ready).
- 😈 watching a terminal so I can paste the next prompt · 😇 one `%w` line, launched now.
- DATA: about 1 in 5 prompts I typed in Oct–Nov 2026 carried a `%wait`. Nine in ten of
  those were "plan once that research lands" (`#plan … %w:research.<id>.linker`).
- STRICT: never fails open. A dead blocker raises "Wait dependency can never
  self-resolve" instead of letting the next step run on bad output.
- LESSON: `%wait` briefly owned `runners=`/`priority=` before they moved to `%queue`.
  "What must finish first" and "how much runs at once" are different questions.
- LINK: [[sase_blog_zettel/agent_control_flow]] (the principle),
  [[sase_blog_zettel/the_fork_macro]] (`#fork` implies `%wait`),
  [[sase_blog_zettel/mayor_vs_cockpit]] (waits are boring code),
  [[sase_blog_zettel/turn_session_clan_tribe]] (clan waves are drawn from waits).
- FUTURE: remote-machine waits (`%wait:athena.foobar`, open in `sase_post_blog`), waiting
  on artifacts or global vars, and `before`/`after` time windows (open in `sase.md`).

## Recommendation

- **Section:** `macros` (📜 Prompt language (macros))
- **Claim:** *In SASE, agents never wait on each other; their prompts do. One line like
  %w:planner parks a new agent, holding no model, workspace, or runner slot, until the
  work it names has succeeded, so I can type the next step the moment I think of it
  instead of babysitting the current one. Epics, research swarms, and %repeat chains are
  all built from that same line.*
- **If you want a single sentence:** *One %wait line lets me queue the next agent before
  the current one finishes; the host parks it, holding no model, workspace, or runner
  slot, until the work it names has succeeded.*
