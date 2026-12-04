# Record Note for "Alternations": Claim & Section Research

Researcher: mus (5-researcher swarm, `__mus` report) · Date: 2026-12-04

Task under study: `^record-alternations` in `~/bob/sase_blog.md` —
'Add record for "Alternations" to "Prompt Macros" section!'
(assigned alongside `^wait-record`, "The Wait Directive," for the same section).

Reference context: bob-cli project's `glossary:record-note` strand —
a durable item in an album-note's folder with frontmatter `type: "record"`,
schema fields holding facts, optional dated `## Notes` observations, one
claim per record. The `sase_blog_zettel` album (`~/bob/sase_blog_zettel.md`)
defines the section vocabulary; its `macros` value is
"📜 Prompt language (macros)". Bryan's own vault notes add color:
alternations allow for "vibe evals" (2026-06-21) and a June screenshot
(`~/tmp/screenshots/20260619_214831.png`) is flagged as a good example.

## What alternations are (verified in-repo)

- `%{#review | #test | #docs}` launches three branches from one prompt.
  The blog draft (`docs/blog/posts/structured-agentic-software-engineering.md`,
  "Alternations are the direct answer to 'one prompt equals one agent'") and
  `docs/reference/macros/directive-composition.md` agree on the semantics.
- Multiple alternation points form a **Cartesian product**: a focus
  alternation paired with `%{%m:opus | %m:sonnet}` yields one agent per
  focus/model combination. Minimal multi-model benchmark is two lines:
  `%{%m:opus | %m:sonnet}` + "Review this code for edge cases."
- `%{...}` opens **anywhere** outside literal/definition zones: line start,
  mid-word (`foo%{bar | baz}qux`), after punctuation, adjacent groups,
  inside directive values (`%effort:%{medium | high | xhigh}`,
  `%m:op%{us | x}`), and nested (`%{sase-%{core | github} | chezmoi}`).
  `%alt(...)` / `%(...)` remain parse-compatible; new prompts should prefer
  `%{...}`.
- Branches can be **named** (`id=value`): the value enters the child prompt,
  the id becomes the child-agent suffix
  (`%id:review %{sec=... | perf=...}` → `review.sec`, `review.perf`).
- The TUI prompt composer treats alternations as first-class: alt delimiters
  vs. separators are distinctly highlighted, `%` + `{` auto-pairs with
  separator normalization, and a stray opener is an error span
  (`docs/reference/tui/prompt-input.md`).

## Section analysis

The task already names the section ("Prompt Macros"), and the album's
controlled vocabulary confirms the mapping: `section: macros` =
"📜 Prompt language (macros)". All four existing siblings carry exactly
`section: macros` (`agent_control_flow`, `layers_of_prompt_management`,
`model_alias_pools`, `the_prompt_composer`). There is no competing section:
`turn` covers sessions/clans/tribes and swarms, `gate` covers waits and plan
mode. The `^wait-record` sibling going to the same section reinforces it.
**Section recommendation: `macros`.** No ambiguity worth hedging.

## Claim analysis

Existing macros-section claims are one to two sentences, first-person where
Bryan has skin in the game, stating a design conviction (not a manual entry):

- Agent Control Flow (1 sentence): control-flow "should be able to be
  specified deterministically in the prompts used to launch those agents."
- Model Alias Pools (2 sentences): deterministic provider/model spec, then
  the stronger pools/load-balance/fallback opinion.
- Layers of Prompt Management (1 long sentence): abstraction layers from
  composer to macro workflows like `#research_swarm`.

The alternations claim should follow that shape and carry what is
distinctive, in Bryan's voice:

1. The core conviction already exists in his own draft language: alternations
   are "the direct answer to 'one prompt equals one agent'" — one prompt
   fans out to one agent per branch. That is the sentence no other record
   owns (Agent Control Flow owns determinism-in-prompt; Model Alias Pools
   owns model selection; none owns fan-out).
2. The two details that make it SASE-specific rather than generic fan-out:
   Cartesian products (focus × model in one line) and open-anywhere
   placement including directive values and nesting.
3. His own "vibe evals" note is the memorable personal hook and pairs
   naturally with the multi-model benchmark example — but it is garnish,
   not the claim's load-bearing wall. It fits better as a dated `## Notes`
   bullet (matching the existing convention, e.g. the prompt-composer
   record's Notes) than inside the claim.

Candidates considered and rejected:

- Pure-manual phrasing ("`%{a | b}` expands into two prompts…") — reads
  like docs, not a record claim; every macros record states a *should* or
  an *is*, not a syntax description.
- "Alternations are SASE's cheapest eval harness" — overclaims; Bryan's
  note says they *allow* vibe evals, and the evals story belongs to a
  `not_ready`/Future-Work-adjacent record, not the macros section.
- Folding model fan-out into this claim — that territory is already owned
  by the Model Alias Pools record; the alternations claim should cite the
  pairing (`%{%m:opus | %m:sonnet}`) as the payoff example without
  re-litigating alias pools.

## Recommended claim and section

**Section:** `macros` (📜 Prompt language (macros))

**Claim:** "One prompt should be able to launch many agents: `%{...}`
alternations fan a single prompt out into one agent per branch — and multiple
alternations multiply into a Cartesian product — so a multi-angle review or a
multi-model comparison is a one-liner, not a script."

Suggested record title: "Alternations". Suggested dated note to attach:
"Alternations double as my cheapest vibe evals — same prompt, one agent per
model, compared side by side (cf. the 2026-06-19 screenshot)."
