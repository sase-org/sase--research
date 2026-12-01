# Reply-Card Live Streaming for Gemini Neon: Consolidated Root Cause and Fix

> **Research query:** Live output streaming in the Reply card of the main deck on the
> Agents tab seems to be broken, as the accompanying screencast shows. What is the root
> cause, and how can it be made to work so the requester can see, at least to some
> extent, what the Gemini Neon model is doing as it is doing it, ending with a
> recommended solution?

![Infographic titled Why Gemini Neon's Reply card stays quiet: the card is healthy but its input is empty for about 23m44s, three provider gaps stack (a text-only adapter, no thinking in stream-json, a skipped tool scraper), and the fix is stream-json on agy 1.1.15 or later plus a fail-soft thinking tail](agy_neon_reply_card_live_streaming_infographic.png)

## Bottom line

**The TUI is not broken.** The Reply card on the Agents tab renders exactly what the
run's `live_reply.md` contains, via a healthy watcher plus 1-second poll backstop
(`src/sase/ace/tui/widgets/prompt_panel/_live_reply_follow.py`). Grok and Muse streamed
fine in [the very same session](#what-the-screencast-shows). For the Neon run, `live_reply.md` was **empty for
~23m44s** and then received the entire 3.7 KiB final answer in a 7-second burst, so the
card correctly showed `Waiting for agent response...` the whole time.

Three causes stack, all in the provider layer:

1. **The `agy` adapter still speaks the CLI's non-streaming text mode.**
   `AgyProvider.invoke` (`src/sase/llm_provider/agy.py`) builds
   `agy --print-timeout 24h --model <m> --dangerously-skip-permissions --add-dir <ws>
   --print <prompt>` with **no `--output-format`**, so `agy` defaults to `text`, where
   stdout carries only visible assistant text. The module was written as a plain-stdout
   MVP when agy had no documented machine-readable stream. That assumption is obsolete:
   **agy has shipped `--output-format stream-json` since 1.1.8**, and 1.5.21 is
   installed ([what the agy CLI offers](#what-the-agy-cli-offers)). `docs/reference/providers/agy.md` ("Structured Artifacts Parity Gap") and
   the `agy.py` docstring still state the opposite.
2. **Gemini 4 Neon emits essentially zero intermediate assistant text.** In this run,
   only **1 of 63** planner steps carried visible text — the final answer
   ([what the model was actually doing](#what-the-model-was-actually-doing)). Across **151
   historical multi-step agy runs** on this host, `gemini-4-neon-xhigh` produced visible
   intermediate text in **1 of 1,652** steps (0.06%) and `gemini-4-hydrogen-xhigh` in
   **0 of 1,826**. So even a correctly streamed *text* channel shows nothing mid-run.
   What Neon does emit is **thinking summaries**: 48 of this run's 63 planner steps had
   a compact 1–3 paragraph thought (median 371 chars), arriving at a **median 17-second
   cadence** — exactly the progress narration the user wants to see.
3. **The post-run tool-call fallback is silently disabled.** The SQLite trajectory
   extractor (`src/sase/llm_provider/_subprocess_agy.py`) is allowlisted to
   `_SUPPORTED_AGY_TRAJECTORY_VERSIONS = frozenset({"1.0.10"})`; installed agy is
   1.5.21, so no `tool_calls.jsonl` is ever written (the deck footer showed a dimmed
   `tools` lane vs `tools 167` for Grok). Even when it ran, it was post-exit and its
   normalizer decodes only one call per planner step (61 of this run's 147 real calls),
   so it could never feed a live view.

**Recommended solution ([consensus, resolved](#how-the-disagreements-were-resolved)):** rebuild the agy subprocess path on
`agy --output-format stream-json`, parsed with the existing `stream_json_lines`
infrastructure the other providers already use ([Phase 1](#phase-1-structured-stream-json-subprocess-parser) — live tools, usage,
conversation id, structural no-progress), **plus** a fail-soft, display-only
**thinking tail** on Antigravity's per-conversation
`brain/<conversation_id>/.system_generated/logs/transcript.jsonl` ([Phase 2](#phase-2-fail-soft-display-only-thinking-tail) — live
thought summaries in the Reply card, modeled on the shipped `MuseCommentaryTail`).
Phase 1 alone does **not** fix the Reply card for Neon, because stream-json omits
thinking and Neon emits no text deltas; Phase 2 is what puts readable progress in the
card every ~17–30 seconds. Also fix the independently reproduced [buffered-readline
defect in the plain reader](#a-separate-plain-reader-buffering-defect). No TUI or `sase-core` changes are required.

## What the screencast and artifacts establish

### What the screencast shows

The 9.9 s clip (2560×1546, two `j` keystrokes at ~0.87 s and ~3.5 s) walks the
selection `research.73.grk` → `research.73.mus` → `research.73.gem`:

| Selected agent | State | Reply card |
| --- | --- | --- |
| `research.73.grk` (GROK grok-4.6, RUNNING ~19m) | streaming | ~16 timestamped progress chunks, 13:34–13:50 local; footer `tools 167` |
| `research.73.mus` (MUSE, DONE 6m46s) | done | 8 timestamped chunks (commentary + summary) |
| `research.73.gem` (AGY gemini-4-neon-xhigh, RUNNING 18m29s) | **stuck** | `AGENT REPLY / Waiting for agent response...`; `tools` lane empty |

The brief blank card right after each keystroke is the normal asynchronous detail
render, not part of this bug.

### What the run artifacts recorded

Ground truth from the gem run's artifacts
(`~/.sase/projects/gh_bobs-org__bob-cli/artifacts/ace-run/202612/01/20261201133133/`):

| Clock (UTC) | Event |
| --- | --- |
| 18:34:42 | `run_started_at` |
| 18:35:11 | first `provider_running` |
| 18:35:24 | first planner step in Antigravity's own trajectory |
| 18:58:26.799 | **first byte of `live_reply.md`** (first `live_reply_timestamps.jsonl` row) |
| 18:58:33.937 | last timestamp row (5 rows total, 3,680 bytes — the final answer, split on blank lines) |
| 18:58:36.620 | `provider_done` |

No `tool_calls.jsonl`, no `usage.json` (`InvokeResult.usage` is always `None` for agy
today). The screencast was recorded ~18:53 UTC, mid-way through the silent window.
Same-clan peers launched within seconds streamed immediately: grk's first reply chunk at
18:34:17 (394 tool rows), mus's at 18:34:18 (124 tool rows) — proving the TUI pipeline
and the artifact-watcher path work.

### What the model was actually doing

What the model was actually doing (Antigravity's conversation
`f8389c71-6788-40a3-8323-1cda352c51b3`, 214 trajectory steps): 63 planner turns issued
147 tool calls (`run_command` 77, `read_file` 68, `write_file` 1, `manage_task` 1; 30
planner steps issued parallel calls); 48 planner turns carried a thinking summary; only
the last (idx 213, 18:58:20) carried visible text. The lead independently re-parsed
`brain/<id>/.system_generated/logs/transcript.jsonl` and confirmed the same counts
(63 planner records / 48 with `thinking` / 1 with `content`), with record shape
`{step_index, type: "PLANNER_RESPONSE", created_at, thinking, tool_calls, content}` —
plain JSONL, no protobuf.

## What the agy CLI offers

Verified by live probes of the installed `agy` 1.5.21.

Multiple researchers independently probed the installed CLI; findings agree:

| Channel | Text | Tools | Thoughts | Usage | Live? | Contract |
| --- | --- | --- | --- | --- | --- | --- |
| `--print` text (SASE today) | yes, per line, live | no | no | no | yes, text only | documented |
| `--print --output-format stream-json` | yes, `text_delta` | yes, ACTIVE/DONE with params + output | **no** (token counts only) | per step + total | yes | documented since 1.1.8 |
| `--input-format stream-json` (stdin prompt) | same | same | no | same | yes | flag documented; message shape undocumented |
| `agy acp` (JSON-RPC) | `agent_message_chunk` | `tool_call` / `tool_call_update` | **`agent_thought_chunk`, mid-thought** | yes | yes | ACP standard; different process model |
| `brain/<id>/…/logs/transcript.jsonl` | `content` | `tool_calls` | **`thinking`**, flushed at step DONE with zero observed lag | — | yes (append-only JSONL) | private |
| `conversations/<id>.db` (SQLite protobuf) | field 20.1 | field 20.7 / type-132 | field 20.3 | — | readable at step DONE | private, needs protobuf decode |

Key probe facts that shape the design:

- The stream-json contract is `init` (conversation id, model, tools, ~2 s after
  launch), repeated `step_update` (`agent_response` with `text_delta` and per-step
  `usage`; `tool` with `tool_info.parameters`/`output`/`error` and
  `duration_seconds`), and a terminal `result` (`status`, `response`, cumulative
  `usage` incl. `thinking_tokens`, `finished_reason` since 1.4.11). Tool `ACTIVE`
  events arrive the moment a command starts. Stream `step_index` equals the
  trajectory/transcript step index (held across probes).
- **`step_update` never includes thinking**, even with
  `--settings '{"showThinking":true,"verbosity":"high"}'` (verified empirically on
  neon-xhigh). Intermediate Neon `agent_response` steps arrive as DONE events with
  `thinking_tokens` but no `text_delta`.
- `result.response` is the **join of every `agent_response` step's text** — fine for
  Neon (one step), but it means prompt-directed narration would pollute the returned
  answer.
- Text mode is genuinely live for text (a narrating neon-low probe streamed sentences
  seconds apart), so agy does not block-buffer stdout; Neon simply writes nothing.
- Upstream changelog milestones: 1.1.8 stream-json introduced; **1.1.15 fixed non-ASCII
  corruption in streamed deltas**; 1.4.11 `finished_reason`; 1.5.13 status corrected
  after internal retries. Upstream issue antigravity-cli#902: long tool-heavy print
  turns can end `CANCELED`/empty `response` — salvage accumulated deltas.

## How the disagreements were resolved

1. **Does switching to stream-json alone fix the Reply card?** grk and mus assumed text
   deltas plus tool rows would make the card live. cld and gem measured Neon's actual
   behavior (1/1,652 intermediate steps with text) and showed it would not: stream-json
   fixes the tools lane, usage, and metadata, but the Reply card would still sit on
   `Waiting…` until the final answer. **Resolution: the cld/gem evidence wins — a
   thinking source is required for the user's stated goal**, and the counts were
   independently reproduced by two researchers and re-verified by the lead.
2. **Which thinking source?** cld proposed per-step lookups in the private SQLite
   `conversations/<id>.db` (protobuf field 20.3); gem proposed tailing
   `brain/<id>/.system_generated/logs/transcript.jsonl`. The lead verified both exist
   for this conversation and carry the same data. **Resolution: tail
   `transcript.jsonl`** — plain append-only JSONL with named fields, no SQLite
   locking/WAL concerns, no protobuf walker, zero observed flush lag, and dedupable by
   `step_index` against the stream. The DB remains forensic-only.
3. **Python adapter or `sase-core`?** cdx argued event normalization belongs in Rust
   under `decisions:rust-core-required`; cld, grk, and gem kept it in the Python
   adapter. **Resolution: Python.** The decision record itself places "filesystem/
   process side effects" outside the core; every sibling provider stream parser
   (claude, codex, qwen, grok, muse, opencode) lives in `src/sase/llm_provider/`; and
   the cross-frontend contract is the normalized artifact files (`live_reply.md`,
   `tool_calls.jsonl`, `usage.json`), which do not change shape. No `sase-core` or TUI
   change is needed.
4. **Tool lines inside the Reply card?** grk/cdx wanted compact tool lines in
   `live_reply.md`; gem warned they duplicate the LLM Calls card and clutter the
   permanent `AGENT CHAT` after completion. **Resolution: tools go to
   `tool_calls.jsonl` (the Tools lane updates live); the Reply card gets thinking
   chunks.** Keep an optional fallback — a single compact activity line only when >30 s
   pass with tool calls but zero reply bytes — for models that produce neither text nor
   thoughts.
5. **Long-lived transports.** `--input-format stream-json` sessions and `agy acp` both
   conflict with `decisions:single-turn-agents` / `decisions:adapters-normalize-
   harnesses` today (long-lived server, permission RPCs, no `--print-timeout`/exit-code
   contract; ACP also drops `--model` for config options). ACP is the only *documented*
   thinking stream, so it stays on the roadmap as a spike, not the first step.

## A separate plain-reader buffering defect

One additional defect, unique to cdx and reproduced synthetically: the plain reader
(`stream_process_output` in `src/sase/llm_provider/_subprocess_plain.py`) combines
`select()` with buffered `TextIOWrapper.readline()`, so a single multi-line write can
leave all but the first line invisible in Python's buffer until the next OS event or
process exit. It did not cause the 23-minute silence (agy wrote nothing), but it is a
real transport bug for remaining plain-path callers and deserves a regression-tested
fix (the JSON path's bounded `os.read` approach already avoids it).

## Recommended solution

![What feeds the Reply card today versus after the fix?](agy_neon_reply_card_live_streaming__final_pipeline.svg)

**Figure.** Today, text-mode stdout stays silent until exit and the 1.0.10-pinned
scraper is skipped, so both cards are blind; the proposed stream-json parser feeds
tools, usage, and text deltas live, and a display-only tail of Antigravity's
`transcript.jsonl` puts thinking summaries into the Reply card. Rendered size:
631.7 × 938 px; fit scale: 95.2%. Mermaid CLI 12.0.0.

```mermaid
---
title: "What feeds the Reply card today versus after the fix?"
accTitle: "Today versus proposed Antigravity live streaming pipeline"
accDescr: "Today agy runs in text mode so the Reply card waits until exit and the tool scraper is skipped. The proposal parses stream-json events and tails the transcript thinking log into live_reply.md."
config:
  layout: dagre
  flowchart:
    rankSpacing: 14
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TB
  subgraph TODAY["Today: plain text mode"]
    direction TB
    T1["`**agy --print (text)**<br/>stdout silent until exit`"]
    T2["`**Reply card**<br/>Waiting for agent response...`"]
    T3["`**LLM Calls card**<br/>empty: scraper pinned to 1.0.10`"]
    T1 -->|"final answer only"| T2
    T1 -.->|"skipped"| T3
  end
  subgraph PROP["Proposed: stream-json plus thinking tail"]
    direction TB
    P1["`**agy --output-format stream-json**<br/>NDJSON events on stdout`"]
    P2["`**Stream parser**<br/>init, step_update, result`"]
    P3["`**Thinking tail**<br/>brain transcript.jsonl`"]
    P4["`**Reply card**<br/>thoughts and answer live`"]
    P5["`**LLM Calls and usage**<br/>live tools and tokens`"]
    P1 ==>|"NDJSON"| P2
    P2 -.->|"init: conversation id"| P3
    P3 -.->|"display-only chunks"| P4
    P2 -->|"text_delta"| P4
    P2 -->|"tool and usage events"| P5
  end
  TODAY ~~~ PROP
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class T1 focus
  class T2,T3 risk
  class P1 focus
  class P2,P4,P5 outcome
  class P3 outcome
  class P2 proposed
  class P3 proposed
  style TODAY fill:none,stroke:#C0392B
  style PROP fill:none,stroke:#2E7D4F
```

### Phase 1 structured stream-json subprocess parser

Add `"--output-format", "stream-json"` to `base_args` (keep `--print <prompt>` last;
existing tests assert `argv[-2] == "--print"`). Replace
`stream_process_output(..., clean_ansi=True)` with a new
`stream_and_parse_agy_json_output` in `_subprocess_agy_stream.py`, built on
`stream_json_lines(process, handler, suppress_output, on_tick=...)` like the Qwen and
Muse parsers. Event mapping:

| Event | Action |
| --- | --- |
| `init` | Write `conversation_id` + resolved model into `run_metadata.json` (`write_run_metadata_artifact`); bind the [Phase 2](#phase-2-fail-soft-display-only-thinking-tail) thinking tail. |
| `agent_response` with `text_delta` | `append_stream_delta(..., new_chunk=(step_index != open_step))` — one timestamped chunk per step, coalescing ACTIVE/DONE fragments; mark the step as having visible text so the tail never duplicates it. |
| `agent_response` DONE | Close the chunk; accumulate per-step `usage`. |
| `tool` ACTIVE | Append a `ToolUse` row to `tool_calls.jsonl` (`source="stream"`, `tool_use_id=f"{conversation_id}:{step_index}"`, name via display-name map, input via `summarize_tool_input`). The Tools lane updates live. |
| `tool` DONE | Append the matching `ToolResult` (`status` from `tool_info.error`, `duration_seconds`, output summary). Track counts and pending state for structural no-progress. |
| `result` | `InvokeResult.content = result.response` (salvage concatenated deltas if missing/empty — upstream #902); write `usage.json` (`cache_read_tokens` → `cache_read_input_tokens`); map `status != SUCCESS` / `finished_reason` into stderr-style diagnostics so existing retry and usage-limit patterns still match. Do not re-append `result.response` over deltas already written. |
| Unknown event / bad JSON | Bounded diagnostic, never raise; skip. |

Supporting changes: build `AgyTurnProgress` from stream tool counts (replacing the
1.0.10 SQLite diff for modern CLIs); `finalize_pending_tool_calls()` on stream close so
interrupted runs leave no dangling rows; keep the interrupt monitor, completion
watchdog, `--dangerously-skip-permissions`, `--add-dir`, `--print-timeout 24h`,
`TERM=dumb`/`NO_COLOR=1` unchanged. Gate on the cached `_agy_version()`: use
stream-json at **≥ 1.1.15** (1.1.8 introduced the format; 1.1.15 fixed non-ASCII delta
corruption) and keep today's text path as the fallback below the floor.

### Phase 2 fail-soft display-only thinking tail

Add `_agy_thinking_tail.py` modeled line-for-line on
`src/sase/llm_provider/_muse_commentary_tail.py` (the shipped precedent for tailing a
harness-private log for display only):

- Resolve `<agy_home>/brain/<conversation_id>/.system_generated/logs/transcript.jsonl`
  using the adapter's existing home-dir precedence, once `init` supplies the id.
- Poll via `stream_json_lines(..., on_tick=...)` (rate-limited ~0.25 s; `drain()`
  before writing real deltas or the result; `finish()` in `finally`). Binary bounded
  reads, split on newlines, prefilter for `"PLANNER_RESPONSE"` + `"thinking"` before
  `json.loads`.
- Deduplicate by `step_index`; skip steps whose `content` is non-empty (the stream
  already handled them).
- Write each thought to `live_reply.md` + `live_reply_timestamps.jsonl` as a **closed,
  display-only chunk**, visually distinct (blockquote, e.g. `> *…*`), capped around
  900 chars (p75 of observed thoughts) so rare 4 KiB blocks don't dominate the chat
  view. Also append raw records to an `agy_thinking.jsonl` shaped like
  `codex_thinking.jsonl` for any future thinking view.
- **Never** feed tailed thinking into `InvokeResult.content`, `response.md`, salvage
  buffers, no-progress heuristics, or host finalizers (the Muse rule). Every failure
  mode (missing file, schema drift, malformed record) emits at most one bounded
  collector diagnostic and disables the tail for the rest of the run; the turn still
  succeeds with Phase 1's output intact.

[The thinking-tail routing diagram](#figure-thinking-tail-routing) shows the proposed
tail's branches: it skips duplicate or visible-text steps, displays other thoughts, and
on unusable input disables itself while Phase 1 output stays intact.

<div id="figure-thinking-tail-routing">

```mermaid
---
title: "Which thoughts reach the Reply card?"
accTitle: "Proposed thinking-tail filtering and failure isolation"
accDescr: "The proposed tail disables itself on missing, malformed or changed input, skips duplicate and visible-text steps, and keeps other thoughts for display only."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TD
  subgraph TAIL["Proposed transcript tail"]
    INPUT["`**Thinking tail**<br/>Reads planner thoughts`"]
    VALID{{"`**Input usable?**`"}}
    SEEN{{"`**Duplicate or visible text?**`"}}
    OFF["`**Tail disabled**<br/>At most one diagnostic<br/>Phase 1 intact`"]
    SKIP["`**Skip thought**<br/>Avoid duplicate display`"]
    KEEP["`**Display-only thought**<br/>Capped reply chunk + raw record`"]
    INPUT -.->|"check input"| VALID
    VALID -.->|"missing, malformed<br/>or schema drift"| OFF
    VALID -.->|"usable"| SEEN
    SEEN -.->|"yes"| SKIP
    SEEN -.->|"no"| KEEP
  end
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class INPUT,OFF,SKIP muted
  class VALID,SEEN decision
  class KEEP outcome
  class INPUT,VALID,SEEN,OFF,SKIP,KEEP proposed
  style TAIL fill:none,stroke:#6B7280
```

_The proposed tail skips duplicate or visible-text steps; collector failure preserves stream-json output, and thoughts never enter the returned answer._

</div>

For the screencast run this yields ~48 timestamped thought chunks at a median
17-second cadence — the Grok-like experience in the clip's first frame — e.g.:

> *"Audit metrics reveal a perfect 36-day streak with zero unlabeled, unconfigured, or
> miscellaneous entries across 738 total pomodoros…"*

### Phase 3 adjacent fixes and optional polish

- **Fix the [plain-reader buffering defect](#a-separate-plain-reader-buffering-defect)** (`_subprocess_plain.py`): a `select()` +
  buffered `readline()` loop hides lines written in one burst until the next OS event.
  Reproduced with a synthetic child; adopt the JSON path's bounded `os.read` approach
  for remaining plain callers and add the burst case as a regression test.
- **Docs**: rewrite the "Structured Artifacts Parity Gap" section of
  `docs/reference/providers/agy.md`, the matching paragraph in
  `docs/reference/tui/agents-deck-panels.md`, and the stale `agy.py` docstring (read
  `docs_writing` memory first).
- **Tests**: fixture NDJSON from the recorded probes; cover delta coalescing, parallel
  tool calls (several ACTIVE before their DONEs — 30 occurrences in this run alone),
  `result` status/`finished_reason` mapping, missing `result`, version fallback, and
  tail dedup/fail-soft. Add a gated synthetic-CLI acceptance test (child emits events
  then blocks until released) asserting `live_reply.md` and `tool_calls.jsonl` grow
  **before** process exit, modeled on
  `tests/ace/tui/test_live_reply_follow_mounted_reply.py`.
- **Optional TUI empty state** (any provider): when a running agent has live tool rows
  but no reply bytes, show "N tool calls · last: `run_command …` (12 s ago)" instead of
  bare `Waiting…`. Requires following `tool_calls.jsonl`; read `tui` memory first.
  With Phase 2 in place this is polish, not necessity.
- **Separate follow-ups**: wire agy's now-real `--effort` flag
  (`invocation_option_args` still claims `supported={}`; related open bead `sase-1st`);
  spike `agy acp` for documented mid-thought streaming and same-conversation
  continuation if the single-turn contract can be preserved; revisit
  `--input-format stream-json` for the 120 KiB argv limit only once upstream documents
  the stdin message schema.

### Stopgaps until the fix lands

- `SASE_AGY_TOOL_TRAJECTORY_VERSION_ALLOWLIST=1.5.21` restores *post-run* tool rows
  (partially — ~41% of calls due to the parallel-call decode gap) and structural
  no-progress detection. Nothing live.
- Prompt-directed narration ("write one short sentence before each tool batch") does
  stream in text mode, but agy concatenates the narration into `result.response`
  (polluting the returned answer) and it can trip the `wait`/`background` no-progress
  regex. Stopgap only.

## Risks and open questions

- **Private-format drift (Phase 2 only).** `transcript.jsonl` is undocumented and was
  verified on 1.5.21 only. The tail is strictly display-only and fail-closed to "no
  thought"; Phase 1's documented-contract output never depends on it. Pin a recorded
  fixture transcript in tests.
- **stream-json schema versioning.** The event vocabulary is help-text-documented but
  not formally versioned; parse defensively (ignore unknown `event`/`step_type`), and
  record bounded diagnostics (event counts, last-event time, parse errors).
- **`result.response` joins all steps.** Harmless for Neon today; if future Neon
  builds narrate, decide then whether to return only the final `agent_response` step.
- **`subagent_info`.** Upstream says stream-json carries child-conversation metadata;
  no probe exercised it. Record, don't drop.
- **Acceptance evidence still owed:** one controlled real Neon run through the new
  parser (event shapes and timing), plus the gated synthetic burst test [above](#phase-3-adjacent-fixes-and-optional-polish), before
  tightening any latency target (initial target: visible activity within ~2 s of an
  event, leaving headroom over the 1 s poll backstop).

## Inputs and provenance

Lead consolidation of swarm `research.74` (researchers cdx, cld, grk, mus, gem plus the
lead's own verification), 2026-12-01. Input: `~/tmp/screencasts/20261201_135303.mp4`,
agent `research.73.gem` (`agy` / `gemini-4-neon-xhigh`), sase `v0.19.0+437.g550d2d5db`
(`550d2d5db0`), Antigravity CLI `agy 1.5.21`. The five individual reports live beside
this file as `agy_neon_reply_card_live_streaming__<suffix>.md`.

All five researchers independently converged on the text-mode root cause and the
stream-json Phase 1. Distinct contributions: **cdx** — reproduced plain-reader
buffering defect; changelog archaeology; acceptance-evidence rigor. **cld** — trajectory
decode proving 1/63 visible steps; thought-timing probes; option matrix; stopgaps.
**grk** — artifact clock tables across the clan; watcher-architecture analysis;
decision framing; `--effort`/docs gaps. **mus** — minimal stream-json probes (text and
tool); sibling-parser inventory; fallback-on-unknown-flag idea. **gem** — 151-run fleet
survey quantifying Neon silence; `showThinking` negative probe; `transcript.jsonl`
discovery; ACP probe; the thinking-tail design this consolidation adopts. **Lead** —
read the governing decision records; verified both private thinking sources exist with
matching counts and the transcript's plain-JSONL shape; confirmed installed CLI flags,
adapter argv, allowlist pin, `stream_json_lines(on_tick=...)`, and the
`MuseCommentaryTail` precedent in the sase tree at `550d2d5db0`.
