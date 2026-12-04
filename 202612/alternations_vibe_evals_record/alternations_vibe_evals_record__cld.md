# A `claim` and `section` for the "Alternations" Zettel Record (cld)

> **Research query:** Help me choose the best possible `claim` (one to four sentences) and `section` for a new
> `~/bob/sase_blog_zettel/` record note about **Alternations**: the `^record-alternations` task in `~/bob/sase_blog.md`,
> read alongside the bob-cli glossary's *Record Note* strand.

## Bottom line

**Recommended `section`:** `macros` (📜 Prompt language (macros)). This matches the task ("Add record for 'Alternations'
to 'Prompt Macros' section!").

**Recommended `claim`:**

```text
An alternation like `%{A | B | C}` launches one agent per branch, and several alternations multiply into every combination. That turns a "vibe eval" (the same task on my own code, run side by side across models, effort levels, or with and without one instruction) into a few keystrokes instead of a project. Cheap comparison is how comparing models stopped being an experiment and became a habit.
```

Three sentences, about 390 characters. The order is mechanism, payoff, consequence. The idea at its center, *"Alternations
allow for 'vibe evals',"* is Bryan's own line: he highlighted it in his 2026-10-19 notes and commented **"YES"**. Every
factual clause was checked against the current docs, the git history, and the prompt history (see
[Verified facts](#verified-facts-the-claim-rests-on)).

---

## 1. What a record note needs from a `claim`

The bob-cli glossary's *Record Note* strand defines a record as a durable item in an album folder, with frontmatter
`type: "[[record]]"` and `parent` pointing to the album. The **schema-defined fields hold facts about the item**, and
optional `## Notes` bullets hold observations. The `sase_blog_zettel` album schema makes `status`, `claim`, and `section`
required. The album has `index_facets: [status, claim]` and `index_group_by: section`, so the album index shows **the
claim text verbatim under its section heading**. That has two consequences for the claim:

1. **It is a thesis, not a description.** The album summary says *"one claim per record, in my own voice."* The album
   guide (`ref/chat/sase_blog_zettel_album_guide`) says a 🌱 Seed is *"a title and a real one-sentence claim."* The best
   existing claims take a position: *A Gate Never Blocks an Agent*, *Jobs are Deterministic*, *Every Command Is a
   Record*.
2. **It must stand next to its section neighbors without repeating them.** The `macros` section already holds four
   records, and a fifth (*The Wait Directive*, `^wait-record`) is planned:

| Record | Its claim's territory | How "Alternations" must differ |
| --- | --- | --- |
| Agent Control Flow | Coordination between agents, set deterministically in prompts | Alternation branches are **independent**. Nothing coordinates; I compare. |
| Layers of Prompt Management | Prompts managed at several abstraction levels (composer → stash → workflows) | Alternations are one *syntax* layer. Don't retell the layer stack. |
| Model Alias Pools | A model alias is a pool to **pick one** model from (weights, fallbacks) | An alternation **runs all of them**. A pool picks one; an alternation fans out to every branch. |
| The Prompt Composer | Polishing the PIW (placeholders, `g<`, LSP) | Editing support for `%{` belongs to that record. |
| *(planned)* The Wait Directive | `%wait`, fan-in and sequencing | `%{…}` is fan-out and `%wait` is fan-in. Together they are "one prompt → programs." Keep them as two records. |

The adjacent records in other sections matter too. *Multi-provider Swarms* (`turn`) covers models from different labs
**collaborating**, with a lead that synthesizes. *Evals* (`future`) says *"SASE lacks any agent evals at the moment."*
An alternation claim built on **vibe evals** fills the gap between those two: Bryan compares the results himself, and
does it today, before real evals exist.

## 2. What alternations are (verified against HEAD)

From `docs/reference/macros/directive-composition.md` § *Alt Directive*:

- `%{A | B | …}` splits one prompt into **N variant prompts, each launched as a separate agent**. Branches can be any
  text: macro references, directives, plain instructions, or `[[text blocks]]`. The legacy `%alt(…)` and `%(…)` forms
  still parse, but the docs say new prompts should use `%{…}`.
- **Multiple alternations form a Cartesian product.** For example, `%{Focus on security | Focus on perf}
  %{%m:opus | %m:sonnet}` launches 2 × 2 = 4 agents.
- **A single-branch alternation is a with/without split.** `%{Also check for security issues.}` launches one agent with
  the sentence and one without it. That is an **ablation of one instruction**.
- **Directive values can fan out:** `%effort:%{medium | high | xhigh}` and `%m:%{opus | sonnet}`.
- **Named branches** (`%{sec=… | perf=…}`) become child suffixes (`review.sec`, `review.perf`). Repeated ids across
  groups are **zipped** instead of multiplied.
- Groups also open **mid-word** (`sase-%{core | github}`) and **nest** (`%{sase-%{core | github} | chezmoi}`).
- A **model fan-out** names its agents by runtime (`foo.cld` / `foo.cdx`, or `foo.cld-opus` / `foo.cld-sonnet`). The
  children share one name prefix, so they form one **agent hood** (glossary: *"a group of agents that are all named with
  the same `<name>.` prefix"*) and show up together.

### Origin: alternations started as model comparison

- `5623183997` (2026-04-12), *"feat: add %alt directive for prompt splitting with arbitrary text variations."* Its plan
  (`plan:202604/alt_directive.md`) states the problem: *"`%m(opus,sonnet)` is a special-cased directive that spawns
  multiple agents (one per model)… Users need a general mechanism to run the same prompt with arbitrary text
  variations — not just model names."* The multi-model special case was rewritten as `%alt(%m:a, %m:b)`.
- `fb29d05514` (same day) added the single-argument with/without split. The commit's example is `%alt(%m:opus)`: *"one
  agent with the opus model and one with the default."*
- `70e5453f4b` (04-13) added the Cartesian product. `f98fb3db25` (05-01) added named fan-out. `2cb2239e40` (06-20)
  added the `%{…}` brace shorthand; prior research `research:202606/alternation_shorthand_syntax.md` chose it explicitly
  on the model of **Bash brace expansion** and regex `|`. `6d26305994` (06-23) added directive-value fan-out.
  `0266fe4a12`, `f02c3273e4`, and `ff39548590` (09-29/30) added mid-word grammar and editing parity.

So the feature *began* as "run this prompt against several models and compare." The vibe-eval reading is the
feature's original purpose, not something attached to it later.

## 3. How Bryan actually uses them (prompt history)

`sase prompt search` covers local history since 2026-07-06: 12,793 prompts, most of them machine-generated. These counts
are a **lower bound**. Archive matches for `%{` came back at 0, which suggests the archive stores expanded text, and
alternations also hide inside macros.

**Typed `%{…}` prompts (17).** These sort into four use patterns:

| Pattern | Example (abridged) | Count |
| --- | --- | --- |
| **Model comparison / second opinion** | `Describe this repo. %{ %m:claude-haiku-5-5 \| %m:claude-haiku-4-5 }` (2026-10-09, a new release tried on his own repo); `#research %{ %m:@xlarge \| %m:gpt-6-astra }` | 4 |
| **Batch dispatch over a task list** | `Can you help me complete the work associated with %{ the ^fix-j-k-in-prop-editor task … \| the ^fix-cmd-z task … \| the ^fix-highlighting-text task … }? #plan` | 5 |
| **Fan-out over prior sessions** | `%{ #fork:research.d.final \| #fork:research.e.final } …` | 2 |
| Feature dogfooding / misc | `Describe the sase-%{ 2g \| 2e } epic beads!` (mid-word), latency tests | 6 |

**Alternation macros in `~/.config/sase/sase.yml`.** Bryan wrapped model comparison in one-token macros:
`m_opus_codex: "%{%m:opus | %m:#codex}"`, `m_opus_sonnet`, `m_agy_pro_flash`, and
`m_swarm: "%{%m:opus | %m:#codex | %m:agy/gemini-3.7-flash-high}"`. **`#m_opus_codex` was used 25 times, 23 of them in
July 2026.** The uses were design reviews, naming debates, and root-cause diagnoses. They are a second opinion from a
second lab, added with one word at the end of the prompt.

**The graduation path.** On 2026-07-24 Bryan chained a model-pair alternation into a judge:
`%w:jw.cdx,jw.cld Can you help me review the chats of the jw.cdx and jw.cld sase agents … #m_opus_codex`. That is
fan-out, then fan-in, then a judge, written by hand. `#research_swarm` then took over: 45 uses in July, 77 in August,
97 in September, and 159 in October (410 in total). The swarm macro, `research_swarm.md` in sase-research-artifacts, is
**not** built on `%{…}`. It is a Jinja loop over researchers that emits `---` segments, plus a `.final` lead. So
alternations were the cheap, inline form of comparison, and once the pattern proved itself it became a reusable macro
swarm.

**What follows from the data:**

- The vibe-eval use (model versus model on my own task) is the **dominant** use when you count the macro wrappers, and
  it is the original reason the feature exists.
- Batch dispatch over a task list is real and common, but it is the *mechanism* showing through ("one prompt ≠ one
  agent"), not the thesis. It belongs in the note's body or in a dated note.
- The strongest *consequence* is behavioral. Comparison became cheap, so it became routine, and that routine grew into
  multi-provider research swarms. This is what the third sentence of the claim captures.

## 4. External context for "vibe evals" (light touch)

"Vibes" is the informal but widespread way practitioners actually judge LLMs. Olshansky argues that vibe checks are how
*"99% of LLM 'evals' are done in practice."* RunLLM's essay is titled *"In defense of vibes-based evaluations."* Hamel
Husain, via The Pragmatic Engineer, warns about the *"vibes-based development"* trap, where you can't tell whether a
change made things better. Alternations don't contradict that warning. They make the vibe **controlled**: the same
task, the same repo state, and one varied dimension, viewed side by side. That is why the claim can say "vibe eval"
without apology. It also leaves *Evals* (`future`) with the honest point that real, metric-backed evals are still
missing.

## 5. Candidate claims considered

| # | Candidate | Verdict |
| --- | --- | --- |
| A | *"Alternations allow for 'vibe evals'."* (Bryan's original line) | Correct thesis but too bare for an index line. It needs the mechanism so a reader knows what an alternation is. **Kept as the core.** |
| B | *"Alternations are Bash brace expansion for agents: `%{A \| B}` launches one agent per branch, and multiple groups form a Cartesian product."* | Accurate and vivid, but descriptive. It reads like docs, not a position. Brace expansion fits the body. |
| C | *"One prompt should be able to launch many agents."* | This repeats the existing blog post (*"Alternations are the direct answer to 'one prompt equals one agent'"*) and overlaps *Agent Control Flow*. Too generic. |
| D | *"I mostly use alternations to dispatch the same instruction over a list of tasks."* | True for typed prompts, but it misses the `#m_opus_codex` volume and the origin. It is a usage note, not a thesis. |
| E | *"An alternation is a swarm where I am the lead researcher."* | A memorable line, but it leans on the *Multi-provider Swarms* / *Research Swarms* records to make sense. **Use it as a dated note or a body line.** |
| **F** | Mechanism → vibe eval → habit (recommended) | It keeps A's thesis, gives the reader the syntax, names the three axes the docs actually support (model, effort, with/without), and adds the history-backed consequence. |

**Shorter fallbacks**, if Bryan wants something closer to his terse claims:

- One sentence: *"Alternations (`%{A | B}`) launch one agent per branch, which turns a 'vibe eval' (the same task, side
  by side, across models or prompt variants) into a few keystrokes instead of a project."*
- Two sentences: *"An alternation like `%{A | B | C}` launches one agent per branch, and several alternations multiply
  into every combination. That makes 'vibe evals' cheap: the same task on my own code, side by side, across models,
  effort levels, or with and without one instruction."*

## 6. Section choice

| Section | Case for | Case against | Verdict |
| --- | --- | --- | --- |
| **`macros`** 📜 Prompt language | The task names it. Alternations are prompt-language syntax (`%{…}` sits beside `%wait`, `%m`, `%repeat`). The section's records all argue that the prompt itself should express launch-time intent. The planned *Wait Directive* record pairs naturally with it as fan-out and fan-in. | It already has 4 records (5 with Wait). | **Recommended** |
| `turn` 🔁 Turn < Session < Clan < Tribe | Fan-out children form a hood or clan, and *Multi-provider Swarms* lives there. | Alternations are syntax, not an agent-grouping concept, and that section is already the largest (7). | No |
| `how_i_use_sase` 🔍 | The vibe-eval habit is a usage story. | It is the feature's design point, not just Bryan's workflow. *Research Swarms* there can link back. | No, but link it from *Research Swarms* |
| `future` 🔮 | It relates to *Evals*. | Alternations ship today. | No |

## Verified facts the claim rests on

- **"launches one agent per branch"**: `directive-composition.md` § Alt Directive (*"each launched as a separate
  agent"*). Plan `alt_directive.md`.
- **"several alternations multiply into every combination"**: § Cartesian Product. Commit `70e5453f4b`. Repeated named
  ids zip instead, a nuance the claim doesn't need.
- **"side by side"**: shared-prefix naming (`foo.cld` / `foo.cdx`, `review.sec` / `review.perf`) puts the children in
  one hood. § Multi-Model Fan-Out describes them as launching *"in parallel."*
- **"across models, effort levels, or with and without one instruction"**: `%{%m:… | %m:…}`; `%effort:%{medium | high
  | xhigh}` (commit `6d26305994`); the single-branch with/without split (commit `fb29d05514`).
- **"my own code"**: every comparison runs in Bryan's workspace on his repo. The 2026-10-09 Haiku 5.5 versus 4.5
  *"Describe this repo"* prompt is the clean example.
- **"stopped being an experiment and became a habit"**: `#m_opus_codex` ×23 in July 2026, then `#research_swarm` grew
  from 45 to 159 uses a month through October. This is the claim's only interpretive step, and the usage data supports
  it.
- **Naming hygiene** (album guide: *"Macros, not Xprompts"*): the claim uses `%{…}`, never `%alt(…)` or "xprompt."

## Suggested companions (optional, for the record body)

- **Title / file:** `Alternations` → `sase_blog_zettel/alternations.md`. *"Alternations Are Vibe Evals"* is a punchier
  title if Bryan wants the thesis in the index link.
- **Dated `## Notes` seeds:**
  - The proof screenshot `~/tmp/screenshots/20260619_214831.png` is **gone**. It was flagged as missing on
    2026-07-28 and again in `directed_zettelkasten_first_post`. Re-shoot an opus vs. codex (or Haiku 5.5 vs. 4.5)
    alternation in the Agents tab.
  - The design lineage: `%m(opus,sonnet)` → `%alt` → `%{…}` (Bash brace expansion) → mid-word and nested groups.
  - The graduation path: `#m_opus_codex` → `%w:jw.cdx,jw.cld` judge → `#research_swarm`. *"An alternation is a swarm
    where I am the lead researcher."*
  - The with/without split as a one-sentence prompt ablation (`%{Also check for security issues.}`).
  - Link to *Evals* (`future`) and *Multi-provider Swarms* (`turn`). Pair with *The Wait Directive* (fan-out / fan-in).
  - The open multi-line alternations task (`sase_better_macros#^multi-line-alternations`) as a known gap.

## Recommendation

**`section`:** `macros`

**`claim`:**

```text
An alternation like `%{A | B | C}` launches one agent per branch, and several alternations multiply into every combination. That turns a "vibe eval" (the same task on my own code, run side by side across models, effort levels, or with and without one instruction) into a few keystrokes instead of a project. Cheap comparison is how comparing models stopped being an experiment and became a habit.
```

## Sources

- Vault: `~/bob/sase_blog.md` (`^record-alternations`), `~/bob/sase_blog_zettel.md` (album schema and index), existing
  records in `~/bob/sase_blog_zettel/`, `ref/notes/sase_blog_261019.md` (the "vibe evals" highlight and its YES
  comment), `ref/chat/sase_launch_post_outline.md` (Page 10), `ref/chat/sase_blog_zettel_album_additions.md` (Page 8),
  `ref/chat/sase_blog_zettel_album_guide.md`, `done/sase_done.md` (the `^harden-alt` and `^new-alt-syntax` history).
- bob-cli glossary: `glossary:Record Note`. sase glossary: `Macro`, `Macro Swarm`, `Agent Hood`. The decisions roster
  has no decision governing alternations.
- sase repo: `docs/reference/macros/directive-composition.md`,
  `docs/blog/posts/structured-agentic-software-engineering.md`, and commits `5623183997`, `fb29d05514`, `70e5453f4b`,
  `f98fb3db25`, `2cb2239e40`, `6d26305994`, `0266fe4a12`.
- Artifacts: `plan:202604/alt_directive.md`, `research:202606/alternation_shorthand_syntax.md`.
- sase-research-artifacts: `src/sase_research_artifacts/xprompts/research_swarm.md`.
- `sase prompt search` / `sase prompt stats` (local history since 2026-07-06). `~/.config/sase/sase.yml` alternation
  macros.
- Web: [Vibe Checks Are All You Need](https://olshansky.substack.com/p/vibe-checks-are-all-you-need) ·
  [In defense of vibes-based evaluations](https://frontierai.substack.com/p/in-defense-of-vibes-based-evaluations) ·
  [The Pragmatic Engineer: evals](https://newsletter.pragmaticengineer.com/p/evals) ·
  [VibeCheck (arXiv 2410.12851)](https://arxiv.org/pdf/2410.12851)
