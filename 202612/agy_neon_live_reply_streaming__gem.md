# Live Output Streaming for Antigravity (`agy`) Gemini 4 Neon in the Agents Tab Reply Card

## Executive Summary

Live output streaming in the Agents tab **Reply** card is **not broken in the TUI or in SASE's `live_reply.md` follower**. The live-reply watcher (`src/sase/ace/tui/widgets/prompt_panel/_live_reply_follow.py`), `ArtifactWatcher`, and even plain-stdout streaming (`stream_process_output` in `src/sase/llm_provider/_subprocess_plain.py`) all work as designed.

Instead, the symptom in `~/tmp/screencasts/20261201_135303.mp4` — where `research.73.gem` (`AGY(gemini-4-neon-xhigh)`) sits at `Waiting for agent response...` for 18+ minutes while its Grok and Muse peers stream steady timestamped updates — is caused by a **three-part interaction**:

1. **Primary cause (model behavior):** Across **151 historical multi-step `agy` runs** on this host (8,351 intermediate model turns before `2026-12-01T19:00:00Z`), Antigravity Gemini 4 models emit **virtually zero intermediate assistant text** during tool-calling loops: **`1 / 1,652` (`0.06%`)** intermediate turns for `gemini-4-neon-xhigh` and **`0 / 1,826` (`0.00%`)** for `gemini-4-hydrogen-xhigh`. In `research.73.gem` specifically, **62 of 63** model steps had `content_len = 0`; the first byte of stdout did not arrive until **23m44s** into the 24-minute run. Meanwhile, **`86.6%`** of `gemini-4-neon-xhigh` intermediate turns (`48 / 62` in `research.73.gem`, median arrival gap **17 seconds**) emitted concise, human-readable **`thinking` summaries** alongside `tool_calls`.
2. **Provider integration lag (`agy` `1.0.10` MVP vs. `1.5.21` installed):** `AgyProvider` (`src/sase/llm_provider/agy.py`) still invokes `agy --print` in plain `text` mode under the outdated assumption that `agy` lacks a structured JSON stream. As a result, stdout is silent whenever the model emits no intermediate text, `usage.json` is absent, `conversation_id` is never captured, and the post-run SQLite tool-call scraper (`_subprocess_agy.py`) is silently disabled because its version allowlist is hardcoded to `{"1.0.10"}` while the installed CLI is `1.5.21`.
3. **Upstream `stream-json` omission (verified empirically):** Simply switching `AgyProvider` to `agy --output-format stream-json` fixes live `tool_calls.jsonl`, `usage.json`, and `conversation_id` capture, **but does not by itself populate the Reply card on Gemini 4 Neon**. Controlled live probes on `agy 1.5.21` confirm that `step_update` events in `--output-format stream-json` omit `thinking` completely — even with `--settings '{"showThinking":true,"verbosity":"high"}'`. However, `agy` writes each `PLANNER_RESPONSE` step's `thinking` summary synchronously (zero observed lag, append-only, stable inode) to `~/.gemini/antigravity-cli/brain/<conversation_id>/.system_generated/logs/transcript.jsonl`, and `stream-json`'s `init` event delivers the exact `conversation_id` within ~1–2 seconds of launch.

**Recommended solution:** Upgrade `AgyProvider` to **`agy --output-format stream-json`** (and optionally `--input-format stream-json` to remove the 120 KiB argv limit) parsed via SASE's shared `stream_json_lines(..., on_tick=...)`, paired with a fail-soft, display-only **`AgyTranscriptThinkingTail`** modeled directly on SASE's shipped `MuseCommentaryTail` (`src/sase/llm_provider/_muse_commentary_tail.py`). This streams Gemini 4 Neon's thought summaries into `live_reply.md` / `live_reply_timestamps.jsonl` as visually distinct display-only chunks (without ever polluting `InvokeResult.content`, `response.md`, or host finalizers), simultaneously enables live `LLM Calls` (`tool_calls.jsonl`) and `usage.json`, and requires **zero TUI or `sase-core` changes**.

---

## 1. Screencast Forensics (`20261201_135303.mp4`)

Inspecting `~/tmp/screencasts/20261201_135303.mp4` (`9.9s`, `2560×1546`, two `j` keystrokes at `0.874s` and `3.505s` in the WebVTT `Keystrokes` stream) alongside the on-disk artifacts for `research.73` (`~/.sase/projects/gh_bobs-org__bob-cli/artifacts/ace-run/202612/01/20261201133127`–`20261201133133`) establishes exact ground truth:

- **`0.5s` (`research.73.grk` — `GROK(grok-4.6) @ xhigh`, `RUNNING` `19m30s`):** The Main deck **Reply** card displays 16 timestamped live progress updates (`13:34:17` through `13:50:11`), and the deck footer reports `tools 167`.
- **`2.5s–3.0s` (`research.73.mus` — `MUSE(muse-spark-1.3-contributor) @ xhigh`, `DONE` `6m46s`):** The Reply card displays 8 timestamped chunks (7 live commentary entries tailed by `MuseCommentaryTail` plus the final report summary), and the footer reports `tools 62`.
- **`5.0s–9.5s` (`research.73.gem` — `AGY(gemini-4-neon-xhigh) @ xhigh`, `RUNNING` `18m29s`):** The Reply card displays only `AGENT REPLY / Waiting for agent response...`, and the deck footer reports `tools 1` (workflow setup metadata only; no `tool_calls.jsonl` file exists).

Cross-checking the completed artifacts for all five researchers in `research.73` confirms what happened over the full run:

| Agent | Provider / Model | Started (UTC) | First `live_reply.md` write | Delay to first reply | Timestamped chunks | `tool_calls.jsonl` rows | `usage.json` |
| --- | --- | --- | --- | ---: | ---: | ---: | --- |
| `research.73.cdx` | `codex` / `gpt-6-astra` | `18:32:32` | `18:32:57` | `25s` | 7 | 110 | no |
| `research.73.cld` | `claude` / `opus` | `18:32:38` | `18:34:01` | `83s` | 14 | 150 | yes |
| `research.73.grk` | `grok` / `grok-4.6` | `18:33:32` | `18:34:17` | `45s` | 18 | 394 | yes |
| `research.73.mus` | `muse` / `muse-spark-1.3-contributor` | `18:33:40` | `18:34:18` | `38s` | 8 | 124 | yes |
| **`research.73.gem`** | **`agy` / `gemini-4-neon-xhigh`** | **`18:34:42`** | **`18:58:26`** | **`23m44s`** | **5** (all within 7.1s at exit) | **none** | **no** |

All five timestamps in `research.73.gem`'s `live_reply_timestamps.jsonl` span `18:58:26.799Z`–`18:58:33.937Z` — a 7.1-second burst at the very end of the 24-minute run, where `_subprocess_plain._handle_stdout_line()` split the final markdown answer into five chunks on blank lines (`if timestamps_file and prev_line_blank and line.strip():`).

Inspecting `research.73.gem`'s Antigravity conversation transcript (`~/.gemini/antigravity-cli/brain/f8389c71-6788-40a3-8323-1cda352c51b3/.system_generated/logs/transcript.jsonl`, 214 total steps) explains why stdout was silent for 23m44s:

- **63 `PLANNER_RESPONSE` model turns** occurred between `18:35:24Z` and `18:58:20Z`.
- **62 of 63** were intermediate tool-calling steps (`read_file`, `run_command`, `write_file`, `manage_task`) with **`content_len == 0`**.
- **Only step 213** (`18:58:20Z`, 0 tools) emitted assistant `content` (`3,653` characters).
- **48 of the 62 silent intermediate steps (`77.4%`)** contained crisp 1–3 paragraph **`thinking` summaries**, arriving with a `min=6s`, **`median=17s`**, `p90=78s`, `max=194s` cadence throughout the entire run.

---

## 2. Root-Cause Analysis

### 2.1 Why the TUI Pipeline Is Healthy

- `LiveReplyFollowMixin` (`src/sase/ace/tui/widgets/prompt_panel/_live_reply_follow.py`) watches `live_reply.md` and `live_reply_timestamps.jsonl` via `ArtifactWatcher` (`src/sase/ace/tui/actions/event_refresh/_watcher.py`) with a 1.0s stat backstop and 0.3s render throttle.
- When `live_reply.md` is empty, `_snapshot_renderables()` and `_agent_display_render_main.py` render `Waiting for agent response...`.
- Both `AgentPromptPanel` (`RUNNING` → `AGENT REPLY` and `DONE` → `AGENT CHAT`) consume `get_timestamped_reply_chunks()`, which slices `live_reply.md` using byte offsets from `live_reply_timestamps.jsonl` (`src/sase/agent/artifact_files_cache.py`).
- No `sase-core` Rust bindings participate in live-reply file writing or reading (`decisions:rust-core-required` does not require moving subprocess I/O into `sase-core`).

### 2.2 Cause 1 — Antigravity Gemini 4 Models Do Not Emit Intermediate Assistant Text

A full survey of all **151 pre-swarm multi-step `agy` transcripts** on this host (`~/.gemini/antigravity-cli/brain/*/.system_generated/logs/transcript.jsonl`, `mtime < 2026-12-01T19:00:00Z`, ≥3 `PLANNER_RESPONSE` steps) confirms this is not a one-off anomaly — it is systematic across every Antigravity Gemini 4 model:

| Model | Runs | Intermediate steps | Steps with `content` text | Steps with `thinking` summary | `thinking` coverage | Steps with `tool_calls` | `thinking` truncated (`>4 KiB`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `gemini-4-neon-xhigh` | 53 | 1,652 | **1 (`0.06%`)** | 1,431 | **86.6%** | 1,651 | 92 (`6.4%`) |
| `gemini-4-hydrogen-xhigh` | 39 | 1,826 | **0 (`0.00%`)** | 1,628 | **89.2%** | 1,826 | 106 (`6.5%`) |
| Older/untagged `agy` runs | 59 | 4,873 | **0 (`0.00%`)** | 1,456 | 29.9% | 4,873 | 69 (`4.7%`) |
| **Total** | **151** | **8,351** | **1 (`0.012%`)** | **4,515** | **54.1%** | **8,350** | **267** |

For `gemini-4-neon-xhigh`, the `thinking` summaries in `transcript.jsonl` are compact, readable third-person progress notes (`min=42`, `p25=253`, **`median=371`**, `p75=898`, `p90=2,491`, `max=4,119` chars), e.g. from `research.73.gem`:

> *"Audit metrics reveal a perfect 36-day streak with zero unlabeled, unconfigured, or miscellaneous entries across 738 total pomodoros. This consistency suggests rigid adherence to formatting standards, though confirming actual tracking quality requires cross-referencing individual log timestamps."*

Unlike Grok, Claude, Codex, and Muse — which naturally emit brief user-facing commentary messages between tool calls — Gemini 4 Neon puts all intermediate planning and findings into its `thinking` channel and emits zero visible `content` text until the final step.

### 2.3 Cause 2 — `AgyProvider` Still Uses the `agy 1.0.10` Plain-Stdout MVP

`src/sase/llm_provider/agy.py` and `docs/reference/providers/agy.md` were written when `agy` was at `1.0.10` and had no documented JSON stream format:

- `AgyProvider.invoke()` launches `agy --print-timeout 24h --model <model> --dangerously-skip-permissions --add-dir <workspace> --print <prompt>` with default `--output-format text`, piped to `_subprocess_plain.stream_process_output()`.
- `_subprocess_agy.py` gates its SQLite trajectory extractor on `_SUPPORTED_AGY_TRAJECTORY_VERSIONS = frozenset({"1.0.10"})`. Because installed `agy` is **`1.5.21`**, `prepare_agy_tool_call_extraction()` always returns `None`. Even if allowlisted, it runs strictly post-run (`append_agy_tool_call_events` is called after `_run_subprocess` returns), so it could never provide live visibility.
- `InvokeResult.usage` is always `None` and no `usage.json` or `run_metadata.json` (`conversation_id`) is written.
- `_subprocess_plain._handle_stdout_line()` only stamps `live_reply_timestamps.jsonl` after a blank line (`prev_line_blank`), meaning single-newline progress lines would not even get separate timestamps, while the final multi-paragraph response gets artificially fragmented into multiple timestamp dividers milliseconds apart.

### 2.4 Cause 3 — Controlled Live Probes on `agy 1.5.21`

Four controlled experiments were run directly against installed `agy 1.5.21` (`https://antigravity.google/docs/cli/headless.md` and `https://antigravity.google/docs/cli/acp.md`):

| Probe | Command / Mode | Key Empirical Finding |
| --- | --- | --- |
| **Probe 1 (`stream-json` baseline)** | `agy --model gemini-4-neon-low --output-format stream-json --print ...` | Emits `init` (`conversation_id`, `model`, `cwd`, `tools`, `permission_mode`) at ~`2.1s`; emits live `step_update` for every `tool` (`ACTIVE` with `tool_info.parameters`, `DONE` with `tool_info.output` + `duration_seconds`), every `agent_response` (`text_delta`, per-step `usage`), and terminal `result` (`status`, `response`, cumulative `usage` incl. `thinking_tokens`). |
| **Probe 2 (`stream-json` + `neon-xhigh` + `showThinking`)** | `agy --model gemini-4-neon-xhigh --output-format stream-json --settings '{"showThinking":true,"verbosity":"high"}' --print ...` | **`step_update` NEVER includes `thinking`**, even with `showThinking: true` and `verbosity: "high"`. Intermediate `agent_response` steps carry `text_delta = None`. **However**, `brain/<conversation_id>/.system_generated/logs/transcript.jsonl` had its `PLANNER_RESPONSE` line (with full `thinking` text) flushed to disk **at the exact timestamp (`17.39s`) the `step_update` `DONE` event arrived** (zero lag, strictly append-only, stable inode). |
| **Probe 3 (Prompt-directed narration, `text` & `stream-json`)** | `neon-low` and `neon-xhigh` told: *"Before each tool call, write a short one-sentence progress update..."* | Both `neon-low` and `neon-xhigh` obeyed on a 2-tool prompt, streaming `text_delta` incrementally in **both** `stream-json` and plain `text` mode (`agy` does **not** buffer stdout until exit). **Critical drawback:** `agy` concatenates all intermediate prose into `result.response` (`"I am running echo stepA next.\nI am running echo stepB next.\nDONE\n"`), polluting `InvokeResult.content`. |
| **Probe 4 (`--input-format stream-json`)** | `agy --input-format stream-json --output-format stream-json` + JSON prompt on `stdin` | Works cleanly with `--model`, `--dangerously-skip-permissions`, `--print-timeout 24h`, and `--add-dir`, emitting the identical `init` / `step_update` / `result` stream while bypassing Linux's 128 KiB single-argv limit (`_AGY_PRINT_PROMPT_ARGV_BYTE_LIMIT`). |
| **Probe 5 (`agy acp` JSON-RPC)** | `agy acp --dangerously-skip-permissions --add-dir ...` (`initialize` → `session/new` → `session/prompt`) | Streams `agent_thought_chunk` **mid-thought** (`5.44s`, even before `tool_call` at `6.16s`), plus `tool_call`, `tool_call_update`, `agent_message_chunk`, `usage_update`, and final `usage` (`inputTokens`, `outputTokens`, `cachedReadTokens`, `thoughtTokens`). **Tradeoffs:** bidirectional stateful JSON-RPC server; no `--model`, `--effort`, `--print-timeout`, `--disable-slash-commands`, or `--settings` flags; splits `configOptions` into model family + thinking level; docs restrict third-party models (`claude-*`, `gpt-oss-*`) to named IDEs. |

---

## 3. Architecture: Today vs. Proposed

```mermaid
---
title: "Why is Reply empty on Neon, and how does the proposal fix it?"
accTitle: "Today versus proposed Antigravity live streaming pipeline"
accDescr: "Stacked comparison of today's silent plain-text agy pipeline above the proposed stream-json parser and display-only transcript.jsonl thinking tail."
config:
  layout: dagre
  flowchart:
    rankSpacing: 16
    nodeSpacing: 18
    wrappingWidth: 190
---
flowchart TB
  subgraph TODAY["Today: plain-stdout MVP"]
    direction TB
    T_AGY["`**agy --print (text)**<br/>0 intermediate text on Neon`"]
    T_REP["`**Reply card**<br/>Waiting for agent response...`"]
    T_TLS["`**LLM Calls card**<br/>Empty (SQLite pinned 1.0.10)`"]
    T_AGY -->|"silent stdout"| T_REP
    T_AGY -.->|"scraper skipped"| T_TLS
  end

  subgraph PROP["Proposed: stream-json + transcript tail"]
    direction TB
    P_AGY["`**agy --output-format stream-json**<br/>NDJSON stdout + transcript.jsonl`"]
    P_PAR["`**Agy stream parser**<br/>init, step_update, result`"]
    P_TAIL["`**Transcript thinking tail**<br/>brain/id/transcript.jsonl`"]
    P_REP["`**Reply card**<br/>Live thoughts + text`"]
    P_TLS["`**LLM Calls + Usage**<br/>Live tools + tokens`"]
    P_RES["`**InvokeResult.content**<br/>Clean final reply`"]
    P_AGY ==>|"NDJSON"| P_PAR
    P_PAR -.->|"init conv id"| P_TAIL
    P_TAIL -.->|"display-only"| P_REP
    P_PAR -->|"text_delta"| P_REP
    P_PAR -->|"tool + usage"| P_TLS
    P_PAR -->|"result.response"| P_RES
  end

  TODAY ~~~ PROP

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3

  class T_AGY,P_AGY focus
  class T_REP,T_TLS risk
  class P_PAR,P_TAIL,P_REP,P_TLS,P_RES outcome
  class P_PAR proposed
  class P_TAIL proposed

  style TODAY fill:none,stroke:#C0392B
  style PROP fill:none,stroke:#2E7D4F
```

*Caption: Today, Gemini 4 Neon emits no intermediate text on plain stdout and the `1.0.10`-pinned SQLite scraper is skipped, leaving both the Reply and LLM Calls cards blind until exit; switching to `--output-format stream-json` plus a display-only `transcript.jsonl` tail feeds both cards live while keeping `InvokeResult.content` clean.*

---

## 4. Comparison of Candidate Solutions

| Option | Live Reply visibility on Neon | Clean `InvokeResult.content`? | Live `LLM Calls` & `usage.json`? | Fits SASE architecture & conventions? | Key Risks / Tradeoffs |
| --- | --- | --- | --- | --- | --- |
| **1. `stream-json` + `AgyTranscriptThinkingTail` (Recommended)** | **High** — thought summaries every ~17s median (`86.6%` of steps) + any real `text_delta` | **Yes** (display-only tail, never enters returned content) | **Yes** (live `tool` ACTIVE/DONE + cumulative `usage`) | **Exact match** — mirrors shipped `MuseCommentaryTail` + `stream_json_lines(..., on_tick=...)` | Depends on `brain/<id>/.system_generated/logs/transcript.jsonl` path (documented in `agy`'s own system prompt; fail-soft); models without thinking (e.g., `neon-low` trivial steps) rely on `LLM Calls` unless optional silence fallback is added. |
| **2. `agy acp` JSON-RPC client** | **Highest** — streams `agent_thought_chunk` even *mid-thought* before tool execution | **Yes** | **Yes** | **Poor fit** — bidirectional JSON-RPC daemon does not fit `stream_json_lines` | Drops `--model`, `--print-timeout`, `--settings`, `SASE_AGY_*_ARGS`, and `AGY_ERROR` exit-3 semantics; requires mapping slug → `configOptions`; ACP docs restrict third-party models (`claude-*`, `gpt-oss-*`); server-to-client RPC deadlock surface. |
| **3. Prompt-directed narration in `_AGY_PRINT_MODE_DIRECTIVE`** | **Medium** — works on short runs, decays on 50+ step runs | **No** — `agy` appends narration into `result.response`, breaking structured/terse callers | **No** (unless paired with `stream-json`) | **Violates `decisions:adapters-normalize-harnesses`** (prompt-only wish instead of mechanical adapter work) | Pollutes `InvokeResult.content`, adds output tokens, alters model trajectories, and may fire on single-shot prompts. |
| **4. Synthesize Reply lines purely from `stream-json` `tool` events** | **Low** — shows mechanical tool calls (`Read foo.py`), not reasoning or findings | **Yes** | **Yes** | **Good fit**, 100% documented stdout contract | Duplicates the Tools deck's `LLM Calls` card inside `Reply` with noisy low-level churn; hides *why* the model is acting and *what* it found. |
| **5. Live-poll `conversations/<id>.db` SQLite WAL** | **Medium** | **Yes** | Fragile | **Rejected precedent** — already broke when `agy` moved past `1.0.10` | Private protobuf schema, SQLite lock/WAL churn, version-allowlist fragility. |

---

## 5. Recommended Solution

Implement **Option 1**: upgrade `AgyProvider` from plain stdout to **`agy --output-format stream-json`** (with **`AgyTranscriptThinkingTail`** for live display-only thought summaries), following the exact architectural blueprint already proven in `src/sase/llm_provider/_subprocess_muse.py` and `src/sase/llm_provider/_muse_commentary_tail.py` (commit `cf9b9dbf39`).

### Governing Decisions & Boundaries

- **`decisions:adapters-normalize-harnesses` & `decisions:single-turn-agents`:** Keep all harness normalization inside `src/sase/llm_provider/` (`AgyProvider` and its private subprocess/tail modules). Do not rely on prompt-only narration wishes, and keep single-turn structural progress checks mechanical (now sourced directly from `stream-json` tool steps instead of `1.0.10` SQLite scraping).
- **`decisions:rust-core-required`:** Subprocess I/O, NDJSON parsing, and provider-private log tailing are host side-effects that stay in Python under `src/sase/llm_provider/`. The TUI (`_live_reply_follow.py`, `artifact_files_cache.py`), CLI (`sase agents show`), and `sase-core` need **zero changes** because all output lands in the existing standard artifacts (`live_reply.md`, `live_reply_timestamps.jsonl`, `tool_calls.jsonl`, `usage.json`, `run_metadata.json`).

### Phase 1 — Structured `agy --output-format stream-json` Subprocess Parser

Add `src/sase/llm_provider/_subprocess_agy_stream.py` (or evolve `_subprocess_agy.py`) driven by `stream_json_lines(process, handler, suppress_output, on_tick=...)`:

1. **Command construction (`src/sase/llm_provider/agy.py`):**
   - Add `"--output-format", "stream-json"` to `base_args`.
   - Keep `NO_COLOR=1` and `TERM=dumb`, and remove the obsolete `clean_ansi=True` plain-stdout path for `stream-json` runs.
   - *(Optional clean follow-up in the same change or Phase 3)*: Switch prompt delivery to `--input-format stream-json` (omitting `--print`, writing `{"event":"user","message":{"content": print_prompt}}\n` to `stdin`, then closing `stdin`). Verified in Probe 4: this eliminates the 120 KiB argv guard (`_AGY_PRINT_PROMPT_ARGV_BYTE_LIMIT`) and aligns `agy` with stdin-capable providers. Note that `headless.md` treats leading CLI slash commands like `/model` as exit-2 errors under `--input-format stream-json`, which is safe here because `_wrap_agy_print_prompt()` always prepends `SASE Antigravity print-mode instructions:`.
2. **Event handling rules:**
   - **`event == "init"`:** Extract `conversation_id` (and `init.model`, `init.permission_mode`), merge `{"agy_conversation_id": conversation_id, "runtime": "agy", ...}` into `run_metadata.json` via `write_run_metadata_artifact()`, and bind the `AgyTranscriptThinkingTail` to that exact `conversation_id`.
   - **`event == "step_update"` (`step_type == "agent_response"`):**
     - If `text_delta` is non-empty, coalesce `ACTIVE` and `DONE` deltas for the same `step_index` into one timestamped `live_reply.md` chunk via `append_stream_delta(..., new_chunk=(open_step != step_index))` (identical to `_subprocess_muse.py`). Record that `step_index` emitted user-facing text so the thinking tail does not duplicate it.
     - If a future `agy` release adds a native `thinking` or `thought_delta` field on `step_update`, consume it directly from stdout and mark `step_index` seen so the disk tail automatically de-duplicates it.
   - **`event == "step_update"` (`step_type == "tool"`):**
     - On `state == "ACTIVE"`: emit a normalized `ToolUse` (`status="pending"`, `runtime="agy"`, `source="stream"`, `tool_use_id=f"{conversation_id}:{step_index}"`, `tool_name` mapped via `_AGY_TOOL_DISPLAY_NAMES`, `tool_input_summary` from `tool_info.parameters`) to `tool_calls.jsonl`.
     - On `state == "DONE"`: emit the matching `ToolResult` (`status="failure"` if `tool_info.error` else `"success"`, `duration_ms=int(duration_seconds * 1000)`, `tool_response_summary` from `tool_info.output`/`error`) to `tool_calls.jsonl`.
     - Track `tool_use_count` and last-tool pending state directly in stream state so `analyze_agy_turn_progress` works on every modern `agy` version without SQLite!
   - **`event == "result"`:**
     - Authoritative reply: `result.response` (falling back to concatenated `text_delta` buffers only if missing, with a bounded schema diagnostic).
     - If `result.response` is non-empty and no `text_delta` was streamed for the final step, write it to `live_reply.md` as a closed timestamped chunk.
     - Capture `result.status` / `result.error` into `error_events` (surfaced via `append_error_events` on non-zero exit or `status != "SUCCESS"`, preserving `retry_config` and `usage_limit_config` matching).
     - Map `result.usage` (`input_tokens`, `output_tokens`, `cache_read_tokens` → `cache_read_input_tokens`, keeping `cache_creation_input_tokens: 0`) into `usage.json` and `InvokeResult.usage`!
   - **Pending tool finalization:** Call `finalize_pending_tool_calls()` on stream close so interrupted/killed runs never leave dangling `wait` rows.

### Phase 2 — Fail-Soft Live `AgyTranscriptThinkingTail` (Display-Only)

Add `src/sase/llm_provider/_agy_thinking_tail.py`, directly paralleling `src/sase/llm_provider/_muse_commentary_tail.py`:

1. **Deterministic path resolution (no guessing):**
   - Resolve `<agy_home>` with the same precedence `_subprocess_agy.py` already uses: `SASE_AGY_HOME` → `ANTIGRAVITY_HOME` → `AGY_HOME` → `~/.gemini/antigravity-cli`.
   - Target `<agy_home>/brain/<conversation_id>/.system_generated/logs/transcript.jsonl` once `init` supplies `conversation_id`.
2. **Zero-thread polling via `stream_json_lines(..., on_tick=...)`:**
   - Rate-limited `tick()` every `0.25s` (plus `drain()` right before writing real `text_delta` or `result.response`, and `finish()` in `finally:`), mirroring `MuseCommentaryTail` exactly.
   - Open in binary unbuffered mode (`rb`, `buffering=0`), read bounded chunks (`_MAX_READ_BYTES = 1 MiB`), split on `\n`, prefilter lines containing `b'"PLANNER_RESPONSE"'` and `b'"thinking"'` before `json.loads`.
   - Deduplicate by `step_index` (integer set `_seen_steps`). Skip any `step_index` whose `content` is non-empty (final answer or real narration already handled by stdout `text_delta`).
3. **Clean formatting & strict display-only boundary:**
   - Format each accepted `thinking` summary as a visually distinct Markdown blockquote (e.g., prefixing each paragraph with `> *...*` or `> ` with a compact `Thinking` or italic treatment) and cap unusually long summaries (e.g., first 2 paragraphs or ~900 chars with `…`, which preserves >75% of Gemini 4 Neon thoughts verbatim since `p75 = 898 chars` while preventing rare 4 KiB blocks from dominating `AGENT CHAT` after `DONE`).
   - Write each thought summary to `live_reply.md` + `live_reply_timestamps.jsonl` as a closed display-only chunk via `_append_closed_live_reply_chunk` (identical to `_subprocess_muse._append_commentary`).
   - Also append the raw `{"text": thinking, "timestamp": created_at, "following_action": ...}` record to `codex_thinking.jsonl` for parity with Grok and Codex.
   - **Never** feed tailed thinking into `InvokeResult.content`, `response.md`, delta salvage buffers, no-progress text heuristics, or host finalizers.
4. **Fail-soft guarantees:**
   - Every public method (`bind`, `tick`, `drain`, `finish`) swallows filesystem/JSON errors and emits at most one bounded `agy_thinking_tail_unavailable` collector diagnostic (`transcript_not_found`, `read_error`, `malformed_record`, `unexpected_error`), matching `MUSE_COMMENTARY_TAIL_UNAVAILABLE`.
   - If `transcript.jsonl` is ever moved or removed in a future `agy` version, the run still succeeds cleanly with live `tool_calls.jsonl`, `usage.json`, and streamed final `text_delta` intact.

### Phase 3 — Handling Silent Non-Thinking Steps & Documentation/Tests

1. **Silent non-thinking models (e.g., `gemini-4-neon-low` on simple steps):**
   - With Phase 1 in place, the **Tools** deck (`LLM Calls` card) already updates live on every tool call (`ACTIVE` → `DONE`), giving immediate visibility even when a model produces neither `text_delta` nor `thinking`.
   - Avoid unconditionally dumping synthetic tool-call lines into `Reply` when `thinking` summaries are flowing — that would add clutter to `AGENT CHAT`. If silence on non-thinking models is later felt in practice, a small optional fallback (emitting a single compact activity line only if >30s pass with tool calls and zero `live_reply.md` writes) can be added cleanly without changing the design.
2. **Testing & Documentation:**
   - Capture real `agy 1.5.21` fixture JSONL files (`tests/llm_provider/fixtures/agy_stream_json_1.5.21.jsonl` + `agy_transcript_1.5.21.jsonl`) mirroring `muse_exec_commentary_R6996.1.jsonl` and `muse_session_log_commentary_R6996.1.jsonl`.
   - Unit-test stream parsing (`init`, `ACTIVE`/`DONE` `text_delta` coalescing, `tool` ACTIVE/DONE normalization, `usage` accumulation, `ERROR` status handling, no-progress structural classification), `AgyTranscriptThinkingTail` (incremental reads, `step_index` deduplication, fail-soft diagnostics, strict exclusion from `InvokeResult.content`), and live-reply TUI follow compatibility.
   - Update `docs/reference/providers/agy.md` and `docs/reference/tui/agents-deck-panels.md` to retire the outdated "plain-stdout MVP / no stream-json" notes and document the new `stream-json` + `transcript.jsonl` contract.

### Expected User Experience After Implementation

On a run identical to `research.73.gem` (`AGY(gemini-4-neon-xhigh)`):
- **At `t ≈ 2s`:** `init` captures `conversation_id`, arms the thinking tail, and records `run_metadata.json`.
- **At `t ≈ 15–40s` (and every ~17s median thereafter):** The Main deck **Reply** card transitions off `Waiting for agent response...` and streams timestamped, blockquoted thought summaries showing exactly what Gemini 4 Neon just inspected, discovered, and plans to do next.
- **Continuously throughout the run:** The **Tools** deck (`LLM Calls` card) populates live (`ok` / `wait` / `fail`, tool arguments, outputs, durations) instead of showing `tools 1`.
- **At completion:** The final answer streams token-by-token into `Reply` (clearly visually distinct from the earlier blockquoted thoughts), `InvokeResult.content` / `response.md` contains **only** the clean final answer, and `usage.json` records exact token counts.
