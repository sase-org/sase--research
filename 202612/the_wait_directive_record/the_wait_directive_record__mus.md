# The Wait Directive — record-note claim and section (independent research)

> **Research query:** Best possible claim (1–4 sentences) and `section` for a new
> `~/bob/sase_blog_zettel/` record note for the `^wait-record` task in
> `~/bob/sase_blog.md` ("Add 'The Wait Directive' to 'Prompt Macros' section!"),
> read against the bob-cli `record note` glossary strand.
> Prior peer reports in this swarm (`__cdx`, `__cld`, `__grk`, `__gem`) were not
> consulted.

**Date:** 2026-12-04 · **Researcher:** `mus` (independent swarm member)

## Scope and method

- Read the task line itself: `~/bob/sase_blog.md` line 38,
  `- [*] #task Add "The Wait Directive” to "Prompt Macros” section! [created::2026-12-04] ^wait-record`.
- Read the album contract: `~/bob/sase_blog_zettel.md` (album note, `record:` block,
  `section:` enum, `walk_by: section`) and `~/bob/sase_blog_zettel.base` (views).
- Read the bob-cli glossary strand `record-note` via audited read
  (`sase memory read glossary:record-note -p bob-cli -r "Need record note definition
  for wait-record zettel research"`): durable item in an album folder, frontmatter
  `type: "[[record]]"` + `parent` linking album, schema fields hold facts, optional
  `## Notes`, generated index catalogs it.
- Sampled existing record shape directly: `~/bob/sase_blog_zettel/one_workspace_per_agent.md`,
  `the_fork_macro.md`, `research_swarms.md`, `a_gate_never_blocks_an_agent.md`,
  `agent_control_flow.md`, `layers_of_prompt_management.md`.
- Grounded `%wait` mechanics in this workspace at SASE HEAD:
  `sase/memory/macros.md` (Directives table), `docs/reference/macros/directive-launch.md`
  (Agent Names, Waits, and Queue Admission), `docs/reference/agents/agent-clans.md`,
  `docs/reference/agents/agent-sessions.md`, plus the `sase_blog.md` open-notes
  screenshot hint for `%wait`.

No filenames under `research/202612/` beyond the directory listing were opened for
this swarm's peers; only existence was checked to avoid overwrite.

## What a record note must be

From the bob-cli `record-note` strand and the album definition:

- Location: a file in `~/bob/sase_blog_zettel/` (e.g. `the_wait_directive.md`).
- Frontmatter: `parent: "[[sase_blog_zettel]]"`, `type: "[[record]]"`,
  `title:`, `status:` (all 61 current zettels are `🌱 Seed`), `claim:` (required),
  `section:` (required, one of the 16 enum values), `created:`.
- Body: one walk line (`‹ prev · ↑ index · next ›`); optional `## Notes` (the album
  sets `dated_notes: true`).
- The `claim` is the unit of value: one topic-sized, blog-usable assertion in Bryan's
  voice. Existing macros claims are short, declarative, and normative
  ("should be able to be specified deterministically...", "SASE manages prompts at
  various levels...").

The album (`sase_blog_zettel.md` lines 28–31) defines the target section as:

```yaml
macros: 📜 Prompt language (macros)
```

`section: macros` is the only valid value for "Prompt Macros". The task line names
that section explicitly, so there is no real section choice — the research question
reduces to confirming `macros` is correct and spending all judgment on the `claim`.

## Prompt Macros section today

From `sase_blog_zettel.md` lines 67–71, `macros` has exactly 4 records:

- `agent_control_flow` — "Agent control-flow (i.e. coordination with other agents)
  should be able to be specified deterministicly in the prompts used to launch those
  agents."
- `layers_of_prompt_management` — "SASE manages prompts at various levels of
  abstraction, starting at the current prompt ... and ending with complicated macro
  workflows..."
- `model_alias_pools` — provider/model pair specifiable deterministically; aliases
  pool across providers with weights/fallbacks.
- `the_prompt_composer` — "I've spent a lot of time polishing the prompt composer...
  Maybe too much time?"

`agent_control_flow` states the principle; no record shows the mechanism. `%wait` is
that mechanism. `mayor_vs_cockpit` (in `what`, lines 62) already name-drops "waits,
queues, gates, finalizers, triggers" as the deterministic core, but it is a contrast
claim against GasTown's LLM Mayor, not a `%wait` reference. A Wait Directive record
therefore fills the one concrete gap in `macros` without duplicating either.

## What `%wait` actually is

`%` directives are stripped before the model sees the prompt and use macro arg
grammar (`sase/memory/macros.md` lines 36–38). The Directives table row
(line 46) is the whole contract in one line:

> `%wait:<n>` (`%w`) — Dependency; bare = last named; `%wait(time=5m)` / `#t:5m`
> time floor; `%wait(agent, target=session|turn)` pins session or current turn.

What I verified in `docs/reference/macros/directive-launch.md` and callers:

- **Host-owned parking.** Named `%wait` unblocks only after the newest matching run
  has `done.json` outcome `"completed"` (failed/killed/crashed/missing never
  satisfies it; waiter stays parked; `wait_checks` posts the red "can never
  self-resolve" notice). A bare session target additionally ignores a failed
  `--mon`/`--gate` turn once its `-0` retry exists, but the retry must still succeed.
- **Bare means previous.** Bare `%wait` resolves to the most recently named agent;
  multi-value `%wait:agent_a,agent_b` equals two directives; `#t:<time>` is
  shorthand for `%wait(time=<time>)`.
- **Composes.** Time floors (`5m`, `1430`, `yymmdd/HHMM`), repeatable `bead=<id>`
  closure, `hood=<name>` snapshot of members at launch, `for_epic=` follow
  (default true: `%wait(planner)` waits for the agent *plus the epics it launched*;
  `for_epic=false` opts out), `target=session|turn` pinning (turn captures the
  session's current turn — e.g. a pending gate — and ignores later turns).
- **Not the model, not the runner.** The directive never reaches the model; the
  waiter is `WAITING`, not burning a turn. It is distinct from `%queue`
  (`capacity=`/`priority=`/`weight=`, which moved off `%wait` with a migration
  error) and the reverse of `%hold` (which makes *other* work wait).
- **Clan/session native.** `%wait:release.build,release.test` after two clan
  members (`agent-clans.md` example); `%wait:<session>` / `%wait(session)` waits
  the whole generation; derived names (`<name>.w0`) keep serial chains readable.
- **Blog evidence already exists.** `sase_blog.md` lines 182–184 keep
  `~/tmp/screenshots/20260616_115015.png` as "excellent example of how `%wait` can
  be useful" — the record this task creates is the text that screenshot will hang
  off.

So the claim must land three facts in one breath: (1) dependencies are prompt
syntax, (2) the host parks without a live model/runner, (3) bare + composed forms
cover the real uses. Anything less undersells it; anything more belongs in
`## Notes` or the docs page.

## Candidate claims considered

1. **Minimalist:** "`%wait:<name>` waits for the named agent to complete."
   True but flat. Loses the host-owns-the-wait insight that makes it blog-worthy
   and collides with the `a_gate_never_blocks_an_agent` moral without restating it.
2. **Kitchen-sink:** enumerate every keyword (`time=`, `bead=`, `hood=`,
   `for_epic=`, `target=`). Accurate, undigestible. A zettel claim is a hook, not
   a man page; the keywords belong in `## Notes` or the `directive-launch.md` link.
3. **Mayor-contrast:** "Unlike GasTown's Mayor, SASE waits deterministically."
   That is `mayor_vs_cockpit`'s job. Repeating it here wastes the one new slot in
   `macros`.
4. **Chosen (below):** normative first sentence (dependencies belong in the prompt,
   host parks, no live model, stripped before the model) + compact second sentence
   (bare = previous; same syntax composes time/bead/hood/epic-follow). Two
   sentences, one idea, in the voice of the neighboring `agent_control_flow` claim.

Section alternatives were checked and rejected: `turn` (Turn < Session < Clan <
Tribe) is about identity/lifecycle, `gate` about human checkpoints, `automation`
about monitors/services. The task says Prompt Macros, the directive is `%`-syntax,
and the gap is in `macros`. `section: macros` is unambiguous.

## Recommended claim and section

- **Title:** `The Wait Directive`
- **Stem:** `the_wait_directive` (verified absent from `~/bob/sase_blog_zettel/` on
  2026-12-04; no `wait` stem exists there today)
- **Section:** `macros` (📜 Prompt language (macros))
- **Status:** `seed`
- **Claim:**

> Agent dependencies belong in the prompt, not in the model's judgment: `%wait:<name>` parks the launch as WAITING until the named agent completes successfully — no live model turn, no runner slot burned — and the directive is stripped before the model ever sees it. Bare `%wait` means "after the previous agent", and the same syntax composes time floors, bead closures, hood snapshots, and epic-follow.

Frontmatter sketch for the future capture (for the implementer, not part of the
claim):

```yaml
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "The Wait Directive"
status: seed
claim: "Agent dependencies belong in the prompt, not in the model's judgment: `%wait:<name>` parks the launch as WAITING until the named agent completes successfully — no live model turn, no runner slot burned — and the directive is stripped before the model ever sees it. Bare `%wait` means \"after the previous agent\", and the same syntax composes time floors, bead closures, hood snapshots, and epic-follow."
section: macros
```
