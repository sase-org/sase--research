---
title: "Alternations: one shared task, explicit agent variations"
date: 2026-12-04
researcher: cdx
subject: "sase_blog.md#^record-alternations"
---

The new record should explain the useful abstraction: **write the shared task once, specify what varies, and let SASE expand it into separate agent runs.** Put it in `macros`, the album's existing **📜 Prompt language (macros)** section. This placement is explicit in the task, and it also fits the feature's role: alternations are a launch construct in the prompt language.

I researched this independently using the task, the album schema and neighboring records, the Bob CLI glossary, SASE documentation, and the implementation and tests in `sase-core`. I did not consult the other researchers' reports, transcripts, summaries, or findings. I have not created the proposed Bob record or changed its task.

The task at `[[sase_blog#^record-alternations]]` says: “Add record for ‘Alternations’ to ‘Prompt Macros’ section!” The task query returned no child lines, so there is no additional task-specific argument to preserve. `bob records show sase_blog_zettel -f json` identifies `claim` as a required text field and `section` as a required choice field. Its exact stored choice is `macros`; “Prompt Macros” is the task's prose label, not a different field value.

The Bob CLI `glossary:record note` strand defines a record as a durable item in an album's folder, with schema-defined facts in its fields and optional observations under `## Notes`. The album defines its schema and owns the generated index. This suggests a compact claim that survives changes in syntax examples, with demonstrations and qualifications in the record's notes. The glossary does not prescribe a one-sentence limit. Both projects' decision rosters were consulted; no decision there requires a different placement or a specific rhetorical claim about alternations.

The surrounding records give this one a clear job:

| Existing record | Its argument | What the alternations record adds |
| --- | --- | --- |
| `[[sase_blog_zettel/agent_control_flow]]` | Coordination should be specified deterministically in launch prompts. | A small, concrete example of that principle: the prompt declares its variants. |
| `[[sase_blog_zettel/layers_of_prompt_management]]` | Prompt management ranges from composing one prompt to complex workflows. | The intermediate step from one task to several related runs. |
| `[[sase_blog_zettel/model_alias_pools]]` | Prompts can specify models, including configurable pools and fallbacks. | Explicitly enumerating several runs, including runs across models. |
| `[[sase_blog_zettel/multi_provider_swarms]]` and `[[sase_blog_zettel/research_swarms]]` | Multi-provider work and the author's workflow progression. | The language mechanism that can support such workflows, without repeating their broader story. |

The documentation describes `%{A | B}` as producing variant prompts, each launched as its own agent. The selected branch replaces the alternation, while surrounding prompt text is reused. Branches can contain instructions, macro references, or directives, including model selection. Independent groups enumerate combinations; repeated explicit branch names can instead pair corresponding values. This is an implemented capability, not proposed future work. [SASE: directive composition and fan-out](https://sase.sh/reference/macros/directive-composition/#alt-directive).

The implementation corroborates the documentation. Python's `split_prompt_for_alternatives` delegates to the Rust launch planner. Rust builds the variation axes, expands nested variants, computes the combinations, and renders the resulting prompt strings. No language-model judgment is involved in that expansion. The named-branch grouping logic and regression tests establish the qualification on the Cartesian rule. Sources: [Python adapter](https://github.com/sase-org/sase/blob/dc4887d32fbc40e18008b712354daf457bde077b/src/sase/macro/_directive_alt.py#L102), [Rust expansion](https://github.com/sase-org/sase-core/blob/9311bc4b1bff8dad8cc013484d2d988ae19ea163/crates/sase_core/src/agent_launch/fanout.rs#L460), and [Rust correlation logic](https://github.com/sase-org/sase-core/blob/9311bc4b1bff8dad8cc013484d2d988ae19ea163/crates/sase_core/src/agent_launch/fanout.rs#L571). These repository sources were read from their authorized local checkouts; the links identify the inspected revisions.

For the eventual blog, the simplest demonstration is ordinary prose:

```text
Review this change for %{security | performance}.
```

It expands to two prompts:

```text
Review this change for security.
Review this change for performance.
```

Then add a model dimension:

```text
%{%m:opus | %m:sonnet}
Review this change for %{security | performance}.
```

| Model selector | Review focus |
| --- | --- |
| `opus` | security |
| `opus` | performance |
| `sonnet` | security |
| `sonnet` | performance |

The example uses documented selectors; their actual model mappings depend on configuration. It illustrates two models, not two providers. The reader can understand the feature without learning macro definitions first. A cross-provider example can come later when the article introduces the relevant configured model names.

I checked these examples by calling the read-only `plan_agent_launch_fanout` function with the workspace's Python environment. No agents were launched. The observed counts were:

| Check | Input shape | Observed result |
| --- | --- | --- |
| Shared prompt | Two review angles | 2 prompts with the surrounding text preserved |
| Independent dimensions | Two models × two angles | 4 prompts covering all combinations |
| Matching names | `sec` / `perf` repeated in instruction and filename groups | 2 prompts, each with the matching filename |
| Optional instruction | One unnamed branch | 2 prompts: with and without the instruction |

The paired-name check used this exact input:

```text
%{sec=Review security | perf=Review performance}. Write %{sec=security.md | perf=performance.md}.
```

It returned `Review security. Write security.md.` and `Review performance. Write performance.md.` This is a good optional note: branch names can keep two changing parts of a prompt aligned. The core tests separately cover [independent Cartesian products and named correlation](https://github.com/sase-org/sase-core/blob/9311bc4b1bff8dad8cc013484d2d988ae19ea163/crates/sase_core/src/agent_launch/tests/fanout.rs#L213) and [the single-branch with/without case](https://github.com/sase-org/sase-core/blob/9311bc4b1bff8dad8cc013484d2d988ae19ea163/crates/sase_core/src/agent_launch/tests/fanout.rs#L623). I inspected those tests; I did not run the full suite. The first probes used the unrelated shell Python and could not import the project/runtime; rerunning with `.venv/bin/python` succeeded.

The editorial choice is how much of that mechanism belongs in the claim. Three possible emphases have different tradeoffs:

| Emphasis | Strength | Limitation |
| --- | --- | --- |
| “One prompt can launch many agents.” | Immediate and accessible. | Also describes multi-prompt separators and higher-level workflows; it misses what alternations specifically preserve. |
| “Alternations build a matrix of model and task combinations.” | Concrete and technically distinctive. | Overweights model comparisons and requires the independent-groups qualification. |
| “Write the shared task once and specify the variations.” | Captures the compositional benefit and works for instructions, macros, and models. | Needs one example to make the expansion tangible. |

I recommend the third emphasis, followed by a short explanation of pre-launch expansion and combinations. It turns the feature into an argument about prompt design rather than a list of syntactic forms. It also gives this record a distinct contribution next to Agent Control Flow and Model Alias Pools. In the eventual article, it would work well after those concepts and before the planned Wait Directive record: first describe which runs exist, then describe when they may proceed. That is an editorial sequence, not a request to change the album's generated ordering.

Keep five boundaries clear in the supporting prose:

- **Expansion is deterministic; answers are not.** The claim concerns the construction of runs, not reproducible model output or guaranteed agreement.
- **Independent groups multiply; matching named branches can correlate.** Avoid an unconditional “multiple alternations always form a Cartesian product.”
- **Separate runs need not begin simultaneously.** Dependencies and runner capacity still govern execution. “Parallel work” describes the available structure, not an instant start guarantee.
- **Alternation is not automatic synthesis.** Comparison, critique, voting, or a final combined answer require additional instructions or workflow steps. Distinct prompts do not by themselves guarantee independent findings or better results.
- **A short prompt can request substantial work.** Two models and two focuses mean four runs. The notation reduces duplicated authoring, not the number of agent invocations or their total cost.

These qualifications should not all be squeezed into the claim. Nor should the claim enumerate nesting, legacy spellings, naming rules, or the with/without shorthand. The new record is strongest as a reusable explanation of one idea, accompanied by the two-angle example and, if useful, the four-run table.

**Recommended claim**

> Alternations let me write the shared task once and mark what should vary: the model, the instructions, or the macros. SASE expands those choices into separate agent runs before any model starts; independent alternations give me every combination. That makes parallel review and model comparison part of the prompt itself.

**Recommended section:** `macros` — 📜 Prompt language (macros).
