# Live Reply streaming is empty for Antigravity neon, not for the Agents tab

Researcher: `research.74.grk` (independent). Written 2026-12-01 from the
screencast `~/tmp/screencasts/20261201_135303.mp4`, the `research.73.gem` /
`.grk` / `.mus` artifact trees, the SASE Antigravity adapter and Agents-tab
follow code, installed `agy 1.5.21 --help`, and Google's published Headless
mode contract. I did not read peer swarm reports.

**Question.** Why does the Agents-tab Main deck Reply card stay on
`Waiting for agent response...` for a running Gemini neon (`agy`) agent, and
what change would show what that model is doing while it works?

**Short answer.** The Reply follow is healthy. It watches `live_reply.md`.
`AgyProvider` still runs `agy --print` in the default **text** output format
and copies stdout line-by-line into that file. Official headless text mode
prints only the final answer on stdout; diagnostics go to stderr, which SASE
never copies into `live_reply.md`. The neon run in the screencast therefore
spent ~23 minutes with an empty reply file, then dumped 3.7 KiB in the last
~10 seconds. Grok and Muse on the same clan wrote timestamps from the first
minute because they parse a live JSON stream. The fix is in the adapter, not
the TUI: pass `--output-format stream-json`, parse `init` / `step_update` /
`result` with the existing `stream_json_lines` helper, write `text_delta` and
compact tool summaries into `live_reply.md` as they arrive, and treat
`result.response` as the authoritative turn text.

Governing decisions: `decisions:adapters-normalize-harnesses` (the adapter
makes the harness conform; the TUI should not grow an agy-private wait
surface) and `decisions:single-turn-agents` (keep one `--print` turn; do not
open a long-lived `--input-format stream-json` stdin session). Stream parsing
stays in the Python adapter; this is harness glue, not `sase-core` domain
logic (`decisions:rust-core-required`).

---

## 1. What the screencast actually shows

File: `/home/bryan/tmp/screencasts/20261201_135303.mp4` (9.9 s, 958 KiB).
ACE build in the title bar: `sase tui (v0.19.0+437.g558d25db)`.

At `00:00` the selected row is `research.73.grk`, provider `GROK(grok-4.6)`
at `@ xhigh`. The Main deck is paged (`Reply 2/2`). The Reply card already
has timestamped chunks from `13:34:17` local (18:34:17 UTC) through
`13:48:48`. That is live follow working.

Two `j` motions later, at `00:09`, the selected row is `research.73.gem`,
provider `AGY(gemini-4-neon-xhigh)` at `@ xhigh`, status RUNNING, elapsed
about `18m29s`. The Main deck is in SPREAD. The Reply card body is exactly
the empty-state placeholder:

```
Waiting for agent response...
```

The raw prompt card is populated. The identity header, runtime, and model
badge are updating. Only the reply body is empty. This is the same placeholder
`LiveReplyFollowMixin` paints when `live_reply.md` is missing or whitespace
(`_WAITING_REPLY` in
`src/sase/ace/tui/widgets/prompt_panel/_live_reply_follow.py`).

---

## 2. The Agents-tab follow is not the bug

ACE follows one selected in-flight turn by watching two files:

- `live_reply.md` — the streaming buffer
- `live_reply_timestamps.jsonl` — paragraph offsets for the timestamp
  dividers

Those two names are the only live-follow artifacts
(`_LIVE_REPLY_ARTIFACT_NAMES` in
`src/sase/ace/tui/actions/event_refresh/_constants.py`). The watcher treats
them as relevant even when it drops logs, diffs, and `tool_calls.jsonl`. File
events drive the normal update; a one-second stat poll is the backstop;
writes do not reload the Agents roster
(`docs/contribute/llm-invocation.md`).

Empty first paint is intentional: `_snapshot_renderables` renders the dim
italic placeholder when both the timestamped chunks and the raw live text
are empty. As soon as the file gains non-whitespace text, the card replaces
that placeholder in place.

`tool_calls.jsonl` is a different surface. The LLM Calls panel polls and
caches it; it is not a live-follow path, and a `tool_calls.jsonl` write does
not even dirty the agent row. Filling only that file would leave the Reply
card empty. Any live "what is neon doing" signal has to land in
`live_reply.md`.

```mermaid
---
title: "Why does the Main Reply card stay empty for agy?"
accTitle: "Empty Reply card cause chain for Antigravity"
accDescr: "The Agents-tab follow is healthy. agy print-mode text keeps live_reply.md empty until the turn ends, so the card keeps its waiting placeholder."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TD
  SEL["`**Agents tab row**<br/>research.73.gem RUNNING`"]
  FOLLOW["`**Reply follow**<br/>watch live_reply.md`"]
  FILE{{"`**Does live_reply.md<br/>have text yet?**`"}}
  WAIT["`**Waiting for agent<br/>response...**`"]
  SHOW["`**Replace Reply body**<br/>from the file`"]
  TEXT["`**agy --print text mode**<br/>stdout silent until end`"]
  STREAM["`**stream-json step_update**<br/>would fill the file live`"]
  SEL --> FOLLOW
  FOLLOW --> FILE
  FILE -->|No| WAIT
  FILE -->|Yes| SHOW
  TEXT -.->|feeds empty file| FILE
  STREAM -.->|proposed| FILE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class SEL,FOLLOW focus
  class FILE decision
  class SHOW outcome
  class WAIT,TEXT risk
  class STREAM outcome
  class STREAM proposed
```

**Figure 1.** The Reply card stays on the waiting placeholder because
`live_reply.md` has no text yet. The follow itself is doing what it was
built to do.

![Why does the Main Reply card stay empty for agy?](agents_tab_agy_neon_live_reply_streaming__grk_empty_reply.svg)

Rendered size: 825.328 × 588 px; fit scale: 79.1%. Mermaid CLI 12.0.0.

---

## 3. Artifact clocks from the same clan

The screencast gem is `research.73.gem`, artifacts
`~/.sase/projects/gh_bobs-org__bob-cli/artifacts/ace-run/202612/01/20261201133133/`.
`agent_meta.json` records `llm_provider: "agy"`, `model: "gemini-4-neon-xhigh"`,
sase `0.19.0` at `550d2d5db0b78670c8a058a4b9c6a903081bf628`.

| Clock | UTC |
| --- | --- |
| `run_started_at` | 18:34:42 |
| first `provider_running` | 18:35:11 |
| first `live_reply_timestamps.jsonl` row | 18:58:26.799 |
| last timestamp row | 18:58:33.937 |
| `provider_done` | 18:58:36.620 |

That is **1396 seconds** of provider-running with no reply bytes, then a
**10-second** dump of the whole 3680-byte `live_reply.md` (five timestamp
rows). There is **no** `tool_calls.jsonl` in the directory after the run
completed.

Same-clan peers, launched within two seconds, streamed immediately:

| Agent | Provider | First live_reply timestamp | Last | `live_reply.md` | `tool_calls.jsonl` |
| --- | --- | --- | --- | --- | --- |
| `research.73.grk` (`…133131`) | grok | 18:34:17 | 19:00:04 | 4223 B, 18 timestamp rows | 394 records |
| `research.73.mus` (`…133132`) | muse | 18:34:18 | 18:39:45 | 1444 B, 8 timestamp rows | 124 records |
| `research.73.gem` (`…133133`) | agy | 18:58:26 | 18:58:33 | 3680 B, 5 timestamp rows | missing |

Grok's first live_reply chunk is already a working sentence ("I'll research
capture-panel task-type completion…"). Muse's first chunk is the same kind of
progress commentary. Gem's `live_reply.md` opens with the **finished**
report summary. The neon model was working for those 23 minutes; SASE had
no stdout to copy.

---

## 4. Why the adapter produces that empty window

`AgyProvider` is still documented and implemented as a plain-stdout MVP
(`src/sase/llm_provider/agy.py`):

```
agy --print-timeout <duration> --model <model> \
    --dangerously-skip-permissions --add-dir <workspace> --print <prompt>
```

There is no `--output-format`. Default is `text`. `_run_subprocess` launches
with `stdout=PIPE`, `stderr=PIPE`, `TERM=dumb`, `NO_COLOR=1`, then
`stream_process_output(..., clean_ansi=True)`. That helper
(`src/sase/llm_provider/_subprocess_plain.py`) `select`s both pipes,
`readline`s stdout, and on every non-empty line writes the line to
`live_reply.md` and flushes. Stderr is printed to the console and **never**
appended to the reply file.

Google's Headless mode page states the text-mode contract in those same
words ([Headless mode](https://antigravity.google/docs/cli/headless)):

- The response goes to stdout.
- Diagnostics — errors, authentication prompts, **progress**, and permission
  notices — go to stderr.
- `--output-format` is `text` (default), `json` (one envelope at completion),
  or `stream-json` (NDJSON events as the run progresses).

So three facts stack:

1. **Text mode is final-answer-only on stdout.** A 23-minute neon turn that
   spends most of its time thinking and calling tools emits nothing the
   adapter will copy until it prints the report.
2. **Stderr progress is discarded for live follow.** Even the human
   diagnostics Google already emits cannot reach the Reply card.
3. **`readline` plus a non-TTY Go stdout adds delay if anything *were*
   written without a newline.** Go fully buffers `os.Stdout` when it is not
   a terminal. Combined with Python `readline()`, a partial last line sits
   until process exit. For text mode this is secondary: the official contract
   already withholds the answer until the end.

The print-mode prompt wrapper makes this worse for live follow. It tells the
model to "Put the final user-facing answer directly in stdout" and not to
narrate a plan. That is the right instruction for a captured result. It is
the wrong instruction if stdout is also the live-follow pipe.

---

## 5. The documented stream SASE is not using

Installed `agy --version` is **1.5.21**. `agy --help` lists:

```
--output-format   Output format for print mode (text, json, stream-json) (default text)
--effort          Reasoning effort … (low|medium|high|xhigh|max)
--input-format    Input format for print mode (text, stream-json)
```

SASE already passes `--output-format json` on the usage probe
(`agy -p /usage --output-format json --mode plan --sandbox --print-timeout 15s`
in `src/sase/llm_provider/usage/agy.py`). The flag is in the tree. The agent
invoke path does not use it.

The stream-json contract, from the same Headless page:

| Event | When | Live-follow payload |
| --- | --- | --- |
| `init` | once, at start | conversation id, tools, permission mode — a heartbeat |
| `step_update` | each step / delta | `text_delta` on `agent_response`; `tool_name` + `tool_info` on `tool` |
| `result` | once, at end | same envelope as `--output-format json`: `status`, `response`, `usage` |

`agent_response` streams as `ACTIVE` events with partial `text_delta`, then
a final `DONE`. Tool steps carry `tool_info.name`, `parameters`, and
`output`. Official extraction for live text is:

```
jq -j 'select(.event=="step_update") | .step_update.text_delta // empty'
```

Qwen, Claude, Codex, Grok, and Muse already parse JSONL with
`stream_json_lines` and `append_stream_delta` /
`append_stream_text`. Qwen's argv is the template:

```
qwen --input-format text --output-format stream-json --yolo --model <model>
```

Agy has the same shape available and is still on the plain helper.

```mermaid
---
title: "How should agy feed the Reply card?"
accTitle: "Today versus proposed agy live-reply path"
accDescr: "Today copies print-mode text into live_reply.md after the turn. The proposal parses stream-json events during the turn."
config:
  layout: dagre
  flowchart:
    rankSpacing: 12
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TB
  subgraph TODAY["Today"]
    direction TB
    T1["`**agy --print**<br/>output-format text`"]
    T2["`**stdout PIPE**<br/>final answer only`"]
    T3["`**live_reply.md**<br/>written at exit`"]
    T1 --> T2 --> T3
  end
  subgraph PROPOSED["Proposed"]
    direction TB
    P1["`**agy --print**<br/>output-format stream-json`"]
    P2["`**NDJSON events**<br/>init, step_update, result`"]
    P3["`**live_reply.md live**<br/>plus tool_calls.jsonl`"]
    P1 --> P2 --> P3
  end
  T3 -.->|"Reply follow<br/>already works"| P3
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class T1,T2 muted
  class T3 focus
  class P1,P2,P3 outcome
  style TODAY fill:none,stroke:#6B7280
  style PROPOSED fill:none,stroke:#2E7D4F
```

**Figure 2.** Keep the existing Reply follow. Change what the adapter writes
into `live_reply.md`. Today (right) copies text-mode stdout at exit. The
proposal (left) parses stream-json during the turn.

![How should agy feed the Reply card?](agents_tab_agy_neon_live_reply_streaming__grk_today_vs_proposed.svg)

Rendered size: 566.031 × 462 px; fit scale: 100%. Mermaid CLI 12.0.0.

---

## 6. Why the post-run trajectory extractor did not fill the gap

SASE already knows agy tool calls exist somewhere. `_subprocess_agy.py`
snapshots `~/.gemini/antigravity-cli/conversations/*.db` before the turn and,
on the way out, may decode protobuf `steps.step_payload` rows into
`tool_calls.jsonl` with `source="trajectory"`. That path is:

- **Version-allowlisted to `1.0.10` only.** Installed agy is `1.5.21`, so
  `prepare_agy_tool_call_extraction` returns `None` and writes nothing.
  That matches the missing `tool_calls.jsonl` on `research.73.gem`.
- **Post-exit.** Even on 1.0.10 it cannot feed the Reply card during the
  turn.
- **Private format.** `decisions:adapters-normalize-harnesses` already
  rejected parsing a harness's private session log as the host's wait
  surface. Stream-json is the public contract; the DB is a fallback.

Docs still describe this as a permanent stdout limitation
(`docs/reference/providers/agy.md`, "Structured Artifacts Parity Gap"):

> The Antigravity CLI exposes no stable machine-readable stdout contract:
> there is no documented `--output-format stream-json` or JSON event mode.

That sentence is false on 1.5.21 and has been false since at least agy
1.1.8 (other integrators already consume `text_delta` / `tool_info`). The
usage probe in this same repo contradicts it.

---

## 7. Alternatives that do not fix neon visibility

**TUI-only change (spinner, stderr pane, follow `tool_calls.jsonl`).**
The placeholder is already honest: the file is empty. A prettier empty
state still hides the model. Following `tool_calls.jsonl` from the Reply
card fights the watcher design, and agy does not write that file today.

**PTY instead of PIPE.** A TTY might line-buffer Go stdout, and it might
mix stderr into the captured stream. Text mode still withholds the answer
until the end. You would at best see diagnostics, not `text_delta` or tool
steps, and you would have to strip ANSI again.

**Copy stderr into `live_reply.md`.** Progress and permission notices are
not "what neon is doing." They would pollute the card that later becomes
the chat transcript.

**`--input-format stream-json` long session.** That mode holds one process
open and reads `user` events from stdin. SASE is a single `--print` turn
with interrupt/no-progress recovery that **restarts** the process
(`decisions:single-turn-agents`). Do not take that on to fix live follow.

**Live-poll the trajectory DB.** Private protobuf, version-pinned, and the
kind of harness-private wait `decisions:adapters-normalize-harnesses`
rejected. Keep it as a best-effort post-run fallback after widening the
allowlist, not as the live path.

**Ask the model to narrate in text mode.** The print-mode wrapper currently
forbids that, and narration is not a tool timeline. Stream-json already
emits tool steps without extra tokens of "I am now going to…".

---

## 8. Recommended solution

Switch `AgyProvider` from plain text stdout to **`--output-format stream-json`**
on the existing `--print` invoke, and parse that stream the way Qwen/Claude
already parse theirs. Leave the Agents-tab follow alone.

### Adapter behavior

1. Add `--output-format stream-json` to `base_args`. Keep `--print <prompt>`
   last and adjacent; `tests/llm_provider/test_agy_artifacts.py` already
   asserts `argv[-2] == "--print"`. Do not send the prompt on stdin.
2. Replace `stream_process_output` with `stream_json_lines` plus an agy
   event handler (new `_subprocess_agy_stream.py`, or a section of
   `_subprocess_agy.py`). Use `os.read` JSONL dispatch, not `readline`.
3. Skip non-JSON stdout lines. Integrators already see warnings interleaved
   with NDJSON; one bad line must not kill the turn.
4. Map events:
   - `init` — write a short heartbeat into `live_reply.md` (model, permission
     mode, conversation id) so the waiting placeholder clears within a
     second of process start.
   - `step_update` / `agent_response` / `text_delta` — `append_stream_delta`
     with `new_chunk` on the first delta of a step, then concatenate. This
     is the live prose.
   - `step_update` / `tool` / `tool_info` — append a **compact** markdown
     line to `live_reply.md` (`- **Bash** `echo hello``) and write a
     normalized `tool_calls.jsonl` row with `runtime="agy"` and
     `source="stream"`. Do not dump full tool output into the reply file.
     Neon can spend many minutes in tools with no `text_delta`; the tool
     line is how the Reply card shows life during those minutes.
   - `result` — `InvokeResult.content = result.response` (authoritative).
     Write `usage.json` / `InvokeResult.usage` from `result.usage`. If
     `status` is `CANCELED` or `response` is empty, salvage the concatenated
     `text_delta` (upstream [issue 902](https://github.com/google-antigravity/antigravity-cli/issues/902)
     on long tool-using print turns). Do not append `result.response` on
     top of deltas that are already in `live_reply.md` (Qwen's "result only
     when no assistant text" rule).
5. Keep no-progress recovery and interrupt restart as process restarts.
   Stream-json does not change that loop; it just gives
   `analyze_agy_turn_progress` live tool counts instead of a post-hoc DB
   diff.
6. Keep `--dangerously-skip-permissions`, `--add-dir`, `--print-timeout 24h`,
   `TERM=dumb`.

### What you will see for neon, and what you will not

You will see: an immediate heartbeat, tool names as they start, and answer
tokens as `text_delta` arrives. That is "to some extent" what the neon
model is doing.

You will not see internal thinking text from this contract. `usage` counts
`thinking_tokens`, but Headless mode does not document a thought
`text_delta`. Do not promise a thinking pane from stream-json alone.

### Tests and docs

- Extend the fake-agy fixture to emit `init` / `step_update` / `result`
  NDJSON and assert `live_reply.md` grows before process exit, that tool
  rows land, and that `InvokeResult.content` is `result.response`.
- Keep a version floor around the usage-probe floor (`agy >= 1.1.11`);
  stream-json predates that. No text-mode fallback on current hosts.
- Rewrite `docs/reference/providers/agy.md` "Structured Artifacts Parity
  Gap" and the matching paragraph in
  `docs/reference/tui/agents-deck-panels.md`. Route those as Reference
  behavior updates (`docs_writing.md`).
- Optionally widen `_SUPPORTED_AGY_TRAJECTORY_VERSIONS` as a **post-run**
  fallback for hosts that cannot stream; do not block the live path on it.

### Secondary gaps, not the live-follow fix

- `invocation_option_args` still uses `supported={}` and claims agy has no
  `--effort`. `agy --help` lists `--effort low|medium|high|xhigh|max`. The
  neon slug `gemini-4-neon-xhigh` already encodes effort in the model name,
  which is why today's run reached xhigh. Wire the flag separately.
- `docs/reference/providers/agy.md` still says Antigravity's own
  `--print-timeout` default is `5m`; 1.5.21 help says default `0s` (wait
  until complete). SASE's `24h` override remains fine.
- Trajectory allowlist `1.0.10` vs installed `1.5.21` is why LLM Calls is
  empty even after a finished agy run. Stream-json tool rows replace most
  of that need.

---

## 9. Suggested implementation slice

Keep this in the Python adapter (`src/sase/llm_provider/agy.py` and a stream
parser next to `_subprocess_qwen.py`). Per
`decisions:adapters-normalize-harnesses` and
`decisions:rust-core-required`, do not wait on a sase-core wire change:
live-reply bytes and `tool_calls.jsonl` are already adapter-owned, and no
other frontend needs a new API to match the TUI.

A tight first PR:

1. Parser + fake-CLI tests for heartbeat, `text_delta`, tool summary, result
   salvage, non-JSON skip.
2. Switch `_run_subprocess` to the parser; update `test_agy_artifacts.py`
   and the `stream_process_output` patches in `test_agy_provider_core.py` /
   `test_agy_no_progress.py`.
3. Docs: agy structured-artifacts section and LLM Calls panel paragraph.

That is enough for the neon Reply card to leave `Waiting for agent
response...` as soon as `init` lands, then show tools and answer tokens for
the rest of the turn.

---

## Sources

- Screencast `/home/bryan/tmp/screencasts/20261201_135303.mp4` (9.9 s).
- Artifacts `…/ace-run/202612/01/20261201133131` (grok), `…133132` (muse),
  `…133133` (agy/neon).
- `src/sase/llm_provider/agy.py`, `_subprocess_plain.py`,
  `_subprocess_stream.py`, `_subprocess_agy.py`, `_subprocess_qwen.py`,
  `_subprocess_artifacts.py`.
- `src/sase/ace/tui/widgets/prompt_panel/_live_reply_follow.py`,
  `src/sase/ace/tui/actions/event_refresh/_constants.py`,
  `_artifact_paths.py`.
- `docs/reference/providers/agy.md`,
  `docs/reference/tui/agents-deck-panels.md`,
  `docs/contribute/llm-invocation.md`.
- Installed `agy 1.5.21 --help` / `--version`.
- [Antigravity CLI Headless mode](https://antigravity.google/docs/cli/headless)
  (stream-json `init` / `step_update` / `result`, text-mode stdout vs stderr).
- [antigravity-cli#902](https://github.com/google-antigravity/antigravity-cli/issues/902)
  (long stream-json turns ending `CANCELED` or empty `response`).
- Decisions: `adapters-normalize-harnesses`, `single-turn-agents`,
  `instructions-per-invocation`, `rust-core-required`.
