# Antigravity Live Output: Why the Reply Card Stays Empty for Gemini Neon, and How to Fix It

*Researcher: cld · 2026-12-01 · Input: `~/tmp/screencasts/20261201_135303.mp4`,
agent `research.73.gem` (`agy/gemini-4-neon-xhigh`), sase `v0.19.0+437.g550d2d5db`,
Antigravity CLI `agy 1.5.21`*

## Bottom Line

The Agents-tab Reply card is not broken. It renders exactly what is in
`live_reply.md`, and for the Gemini Neon run that file stayed **empty for about 23
minutes**, then filled in about 7 seconds when the final answer arrived. Three
problems stack up to cause this:

1. **SASE runs `agy` in plain-text print mode.** The adapter
   (`src/sase/llm_provider/agy.py`) was written as an "MVP plain-stdout provider" when
   Antigravity "does not currently document a machine-readable JSON/stream output
   mode." In text mode, `agy --print` writes only *visible assistant text* to stdout.
   It writes nothing for tool calls and nothing for thinking.
2. **Gemini 4 Neon XHigh writes no visible text until its final answer.** Its trajectory
   for this run has 63 planner steps, 147 tool calls and 48 thought summaries, but only
   **one** visible message: the final one. Grok narrates between tool calls ("I'll open
   the research checkout…"), so Grok's Reply card looks alive while Neon's does not.
3. **The fallback tool timeline is switched off without any warning.** The post-run
   trajectory extractor only runs for `agy` versions on an allowlist, which contains
   just `1.0.10`. The installed version is `1.5.21`, so no `tool_calls.jsonl` is ever
   written. That is why the deck footer shows a dimmed `tools` entry with no count for
   gem, against `tools 167` for grk.

The pieces SASE assumed were missing now ship with `agy`. Since **agy 1.1.8**,
`--print` supports `--output-format stream-json`. It emits typed NDJSON events: text
deltas per step, tool start and finish with parameters and output, per-step token
usage, and a final result. `agy acp` additionally streams **thought summaries** live.

**Recommendation:** rebuild the `agy` adapter's subprocess path on
`--output-format stream-json`. Use the same `stream_json_lines` infrastructure that Qwen
and Muse already use, and route events into `live_reply.md`, `tool_calls.jsonl` and
`usage.json` as they happen. Then add a small best-effort **thought-summary lookup**.
When each planner step finishes, read that step's thought summary from Antigravity's
trajectory DB, keyed exactly by the stream's `conversation_id` and `step_index`, and
append it to `live_reply.md` as a separate chunk. Phase 1 alone makes every tool call
visible live. Phase 2 puts readable text in the Reply card about every 30 seconds even
for a model that never narrates. Making Agent Client Protocol (ACP) the long-term
transport is the follow-up, not the first step.

## What the Screencast Shows

The 9.9-second clip has two `j` keystrokes, which move the selection
`research.73.grk` → `research.73.mus` → `research.73.gem`.

| Time | Selected agent | Reply card |
| --- | --- | --- |
| 0.0 s | `research.73.grk` (Grok 4.6, running) | ~15 timestamped interim messages, 13:34–13:50 local |
| 2.0 s | `research.73.mus` (done) | Blank `PAGE CARDS` Reply 2/2 while it renders |
| 5.0 s | `research.73.gem` (Antigravity, Gemini 4 Neon XHigh, running 18m24s) | Blank Reply 2/2 |
| 6–9.9 s | `research.73.gem` (`SPREAD` layout) | `AGENT REPLY` / *Waiting for agent response...* (steady) |

For gem, the deck footer reads `main 2 · files 1 · tools · final 1`, with `tools`
dimmed and no count. For grk it reads `tools 167`.

The short blank card right after each `j` comes from the asynchronous detail render.
It looks the same for the finished `mus` agent and is not part of this bug. The steady
*Waiting for agent response...* is the bug the user saw.

## Evidence Chain

### 1. The TUI shows exactly what is on disk

The Reply card is filled by `LiveReplyFollowMixin`
(`src/sase/ace/tui/widgets/prompt_panel/_live_reply_follow.py`). It watches
`<artifacts>/live_reply.md` and `live_reply_timestamps.jsonl`, polls their signatures
once a second as a backstop, and renders `_WAITING_REPLY = "Waiting for agent
response...\n"` when both are empty.

The gem run's artifacts directory is
`~/.sase/projects/gh_bobs-org__bob-cli/artifacts/ace-run/202612/01/20261201133133/`.
Its timestamps file shows the first byte arriving at **18:58:26 UTC**:

```text
{"byte_offset": 0,    "timestamp": "2026-12-01T18:58:26.799311+00:00"}
{"byte_offset": 367,  "timestamp": "2026-12-01T18:58:27.749716+00:00"}
{"byte_offset": 390,  "timestamp": "2026-12-01T18:58:27.980160+00:00"}
{"byte_offset": 2118, "timestamp": "2026-12-01T18:58:32.304548+00:00"}
{"byte_offset": 2741, "timestamp": "2026-12-01T18:58:33.937320+00:00"}
```

The run's first tool call (`read_file` of the `sase_memory_read` skill) was stamped
`Created At: 2026-12-01T18:35:37Z` in its trajectory row. So stdout was silent from
about 18:35:20 to 18:58:26, and the whole 3.7 KB of `live_reply.md` is the final
summary. The screencast was recorded at 13:53 local time (18:53 UTC), in the middle of
that silent window. The artifacts directory has no `tool_calls.jsonl` and no
`usage.json`.

### 2. The adapter only sees text-mode stdout

`AgyProvider.invoke` builds this command:

```text
agy --print-timeout 24h --model <m> --dangerously-skip-permissions --add-dir <ws> --print <prompt>
```

There is no `--output-format`, so `agy` defaults to `text`. `_run_subprocess` passes
the process to the shared `stream_process_output()` in `_subprocess_plain.py`. That
function does stream correctly: it writes each stdout line to `live_reply.md` with a
paragraph timestamp as soon as the line arrives. The plumbing works; the stream it
reads carries nothing until the end.

A text-mode probe confirms that `agy` does stream *visible* text live. A
`gemini-4-neon-low` run told to narrate printed its three sentences 8.5 s and 4.4 s
apart:

```text
19:02:16.840  I am starting the requested probe now.
19:02:25.345  The command printed `probe-ok` followed by `probe-done`.
19:02:29.720  FINISHED
```

So text mode is live *for text*. The Neon XHigh run simply produced no text.

### 3. Gemini 4 Neon XHigh is silent between tool calls

Antigravity stores each conversation in
`~/.gemini/antigravity-cli/conversations/<conversation_id>.db`, a SQLite table `steps`
with protobuf payloads. `cache/last_conversations.json` maps the gem workspace
(`bob-cli_19`) to conversation `f8389c71-…`. I decoded that DB read-only:

| Measure | Count |
| --- | --- |
| Trajectory steps | 214 (idx 0–213) |
| Planner steps (`step_type` 15) | 63 |
| Tool-result steps (`step_type` 132) | 147 |
| Tool calls issued (`run_command` 77, `read_file` 68, `write_file` 1, `manage_task` 1) | 147 |
| Planner steps that issued more than one tool call at once | 30 |
| Planner steps with a **thought summary** (payload field `20.3`) | 48 |
| Planner steps with **visible response text** (payload field `20.1`) | **1** (idx 213, the final answer) |

Thought summaries are short prose in fields that the user never saw, for example (idx 1):

> *Reviewing execution parameters requires adherence to synchronous runtime constraints
> and direct output delivery. Directing execution flow to fulfill requirements
> immediately without background task delegation. Targeting the capture panel t…*

A fresh `stream-json` probe on `gemini-4-neon-xhigh` showed the same pattern. Planner
steps 1 and 3 arrived as `agent_response` `DONE` events with `thinking_tokens` but **no
`text_delta`**. Only the final step 5 carried text.

### 4. The fallback tool timeline is gated off

`_subprocess_agy.py` sets `_SUPPORTED_AGY_TRAJECTORY_VERSIONS = frozenset({"1.0.10"})`.
`prepare_agy_tool_call_extraction()` returns `None` unless `agy --version` is on that
list or `SASE_AGY_TOOL_TRAJECTORY_VERSION_ALLOWLIST` overrides it. With 1.5.21 that
means:

- `append_agy_tool_call_events()` writes nothing. There is no `tool_calls.jsonl`, the
  `tools` lane stays empty during the run and stays empty afterward.
- `analyze_agy_turn_progress()` returns `None`, so the no-progress guard falls back to
  the regex heuristic `_looks_like_no_progress()` instead of the structural tool count.

Widening the allowlist would not fix the problem anyway. I ran SASE's own
`normalize_agy_trajectory_steps()` against the gem DB, and it produced **61** tool-use
and result pairs out of **147** real calls. The normalizer decodes one call per planner
step, but 30 planner steps made parallel calls. It also runs only after `agy` exits, so
it can never feed a live view.

### 5. The documentation is out of date

`docs/reference/providers/agy.md`, section *Structured Artifacts Parity Gap*, says:
"The Antigravity CLI exposes no stable machine-readable stdout contract: there is no
documented `--output-format stream-json` or JSON event mode." The `agy` changelog shows
that was fixed upstream in **1.1.8**:

> Added the `stream-json` output format: a strongly-typed NDJSON event stream that emits
> typed `init`, `step_update`, and terminal `result` events with a stable,
> closed-vocabulary `step_type` discriminator, so consumers receive progress
> incrementally instead of waiting for the whole run to finish.

Later releases added more: per-tool `tool_info` (1.1.8), `cache_read_tokens` (1.1.8),
`--input-format stream-json` (1.1.15), `finished_reason` on results (1.4.11), and
`status` corrected to `SUCCESS` after internal retries (1.5.13). No sase bead tracks
moving to it. `sase bead search "agy stream"` returns nothing. The related open bead
`sase-1st` covers the separate `--effort` gap.

## What `agy` 1.5.21 Offers Now

All of these were checked with live probes on apollo against the installed binary.

| Channel | Visible text | Tool calls | Thought summaries | Usage | Live? | Contract |
| --- | --- | --- | --- | --- | --- | --- |
| `--print` text (SASE today) | yes, per line | no | no | no | yes, text only | documented |
| `--print --output-format stream-json` | yes, deltas | yes, start and done, with params and output | **no** (counts only) | per step and total | yes | documented since 1.1.8 |
| `--input-format stream-json` (stdin) | same as above | same | no | same | yes | flag documented; message shape found by probing |
| `agy acp` (JSON-RPC over stdio) | `agent_message_chunk` | `tool_call` / `tool_call_update` | **`agent_thought_chunk`** | `usage_update` and prompt result | yes | ACP standard |
| Trajectory DB `conversations/<id>.db` | field `20.1` | `20.7` calls, type-132 results | field `20.3` | — | readable at each step `DONE` | private protobuf |

### `stream-json` event shape (probe, `gemini-4-neon-low`)

```json
{"event":"init","conversation_id":"1b610dcc-…","init":{"model":"gemini-4-neon-low","cwd":"/tmp/cld_rs/probe","tools":["…"]}}
{"event":"step_update","step_update":{"conversation_id":"1b610dcc-…","step_index":0,"state":"DONE","step_type":"user_input"}}
{"event":"step_update","step_update":{"step_index":1,"state":"ACTIVE","step_type":"agent_response","text_delta":"I am startin"}}
{"event":"step_update","step_update":{"step_index":1,"state":"DONE","step_type":"agent_response","text_delta":"\n","duration_seconds":3.90,"usage":{"input_tokens":11491,"output_tokens":170,"thinking_tokens":110,"cache_read_tokens":0,"total_tokens":11661}}}
{"event":"step_update","step_update":{"step_index":2,"state":"ACTIVE","step_type":"tool","tool_name":"run_command","tool_info":{"name":"run_command","parameters":{"CommandLine":"echo probe-ok && sleep 3 && echo probe-done"}}}}
{"event":"step_update","step_update":{"step_index":2,"state":"DONE","step_type":"tool","tool_name":"run_command","duration_seconds":3.88,"tool_info":{"name":"run_command","parameters":{"…":"…"},"output":"Created At: …\nCommand exited with code 0.\n\nCommand output:\nprobe-ok\r\nprobe-done\r\n"}}}
{"event":"result","result":{"conversation_id":"1b610dcc-…","status":"SUCCESS","response":"I am starting the probe now.\nThe command printed `probe-ok` followed by `probe-done`.\nFINISHED\n","duration_seconds":12.99,"num_turns":1,"usage":{"input_tokens":16020,"output_tokens":260,"thinking_tokens":144,"cache_read_tokens":19136,"total_tokens":16280}}}
```

Observations that matter for the design:

- The tool `ACTIVE` event arrives the moment a command starts. The 3-second `sleep`
  shows up as an `ACTIVE`…`DONE` gap of 3.8 s.
- `result.response` joins the text of **every** `agent_response` step. That matches
  today's text-mode stdout, so using it keeps behavior the same.
- Stream `step_index` equals the trajectory DB `idx`. This held in both probes:
  planner rows sat at idx 1, 3, 5, matching the stream's `agent_response` indices.

### Thought summaries are readable when each step finishes

On another `gemini-4-neon-xhigh` stream-json probe, I queried
`steps WHERE idx = step_index` **at the moment** each `agent_response` `DONE` event
arrived:

```text
+ 7.7s agent_response DONE idx 1 immediate thought: 'Request requires immediate tool execution without introductory text. Planning the command sequence…'
+ 7.7s tool ACTIVE run_command
+16.7s agent_response DONE idx 3 immediate: no thought (none after 0.5 s either)
+21.7s agent_response DONE idx 5 immediate thought: 'Target file located in the probe directory contains the required text…'
```

When a thought exists, it is already in the DB when the stream reports the step
finished, so no polling loop is needed. Some planner steps have no thought at all
(48 of 63 in the gem run had one). The lookup must treat a missing thought as normal.

### ACP streams thoughts officially

An `agy acp --dangerously-skip-permissions` probe ran `initialize`, then `session/new`,
then `session/set_model gemini-4-neon-xhigh`, then `session/prompt`. It streamed:

```text
19:04:33 agent_thought_chunk  "Testing divisibility across candidates reveals 399 is divisible by three…"
19:04:36 tool_call            run_command {"CommandLine": "python3 -c …", "toolSummary": "Verify primality of numbers"} status=in_progress
19:04:37 tool_call_update     status=completed
19:04:40 agent_message_chunk  "Of 391, 39" … "7 × 23 and 399 = 3 × 7 × 19)."
result: {"stopReason":"end_turn","usage":{"inputTokens":14281,"outputTokens":741,"thoughtTokens":591,…}}
```

ACP is the only *documented* channel that exposes thinking text. It is also a
different process model: a long-lived JSON-RPC server with permission requests,
`session/cancel` and multi-turn prompts, which differs from SASE's one-shot subprocess
model.

### Stdin prompt transport also works

`--input-format stream-json` accepts
`{"event":"user","message":{"role":"user","content":"…"}}` on stdin. I found this shape
by trial and error, guided by error strings. The help text does not document it. This
could later remove the adapter's 120 KiB argv guard (`_AGY_PRINT_PROMPT_ARGV_BYTE_LIMIT`)
and let no-progress nudges and interrupts become follow-up turns in the same
conversation, instead of rebuilding the context into a new prompt.

## Options Considered

| Option | Live text | Live tools | Live thoughts | Cost | Verdict |
| --- | --- | --- | --- | --- | --- |
| A. Prompt Neon to narrate before each tool batch (no code) | only if the model complies | no | no | Output tokens. Narration also lands in the returned reply and can trip `_NO_PROGRESS_WAIT_RE` (`wait`, `background`) in the regex guard. | Stopgap only |
| B. Add `1.5.21` to the trajectory allowlist | no | no (post-run, 61/147) | no | One env var | Does not address "live" |
| C. Switch the adapter to `stream-json` | yes | **yes** | no | Medium: new parser plus tests | **Do (Phase 1)** |
| D. C plus thought lookup by step index | yes | yes | **yes, when each step finishes** | Small, on top of C. Reads one field of a private format. | **Do (Phase 2)** |
| E. Move the adapter to `agy acp` | yes | yes | yes, streaming | Large: JSON-RPC client, permissions, lifecycle, timeout and error remapping, watchdog changes | Follow-up spike |
| F. TUI shows the latest tool calls when the reply is empty, for any provider | — | display only | — | Small to medium TUI change | Optional polish |

Two decisions frame these options. `decisions:adapters-normalize-harnesses` says the
provider adapter makes its CLI harness fit SASE's contract, so the fix belongs in
`llm_provider/agy.py` and its helpers, not in the TUI. The Rust core boundary is not
crossed: every provider's stream parser (Claude, Codex, Qwen, OpenCode, Muse, Grok)
lives in Python under `src/sase/llm_provider/`, so no `sase-core` change is needed.

## Recommended Solution

### Phase 1: Run the `agy` adapter on `stream-json`

Add `--output-format stream-json` to `base_args`. Replace
`stream_process_output(..., clean_ansi=True)` with a new
`stream_and_parse_agy_json_output(process, suppress_output)` in
`_subprocess_agy_stream.py`, built on `stream_json_lines()` like the Qwen and Muse
parsers. Map each event as follows:

| `agy` event | SASE action |
| --- | --- |
| `init` | Save `conversation_id` and the resolved `init.model` to `run_metadata.json` via `write_run_metadata_artifact`. Phase 2 needs the conversation id, and it replaces the mtime and cwd guessing in `_resolve_agy_conversation_dbs`. |
| `agent_response` `ACTIVE` + `text_delta` | `append_stream_delta(text, …, new_chunk=step_index != open_step)`: one timestamped `live_reply.md` chunk per step, the same pattern Muse uses for deltas. |
| `agent_response` `DONE` | Close the chunk. Add `usage` to the running totals: input, output, `cache_read_tokens` mapped to `cache_read_input_tokens`, with thinking tokens counted as output or kept separately. This is where Phase 2 hooks in. |
| `tool` `ACTIVE` | Append a `ToolUse` row (`source="stream"`, `tool_use_id=f"{conversation_id}:{step_index}"`, name mapped through `_AGY_TOOL_DISPLAY_NAMES`, input summarized with `summarize_tool_input`). The `tools` lane updates live. |
| `tool` `DONE` | Append a `ToolResult` row with `duration_seconds` and an output summary (`summarize_tool_response` / `_tail_command_output`). Count the tool use and remember whether the last `run_command` finished or went to the background. |
| `result` | Use `result.response` as the returned content, which matches today's text-mode stdout. Write `usage.json` from `result.usage`. Map `status` != `SUCCESS` and `finished_reason` (`print_timeout`, `interrupted`, `error`) and `denied_actions` into stderr diagnostics so the existing retry and usage-limit patterns still match. |
| Anything else, or bad JSON | `record_stdout_json_decode_diagnostic("agy", …)` or a bounded collector diagnostic. Never raise. |

Supporting changes:

- **Structural no-progress from the stream.** Build `AgyTurnProgress` from the stream's
  tool counts and last-`run_command` state. Delete the DB-diff path and the
  `1.0.10` version gate, or keep them only as a fallback for old `agy` versions.
- **Version floor.** Use `stream-json` when `_agy_version()` ≥ 1.1.8. Otherwise keep
  today's text path unchanged. The version lookup is already cached with `lru_cache`.
- **Console output.** With `suppress_output=False`, print text deltas the way Muse
  does (`append_stream_delta` already handles Rich's `FileProxy`). Optionally print a
  one-line `▸ run_command: <cmd>` for each tool start.
- **Interrupts and watchdog.** These work unchanged. `start_interrupt_monitor` still
  terminates the process, and `start_completion_watchdog` still watches
  `final_submission.json`. The parser must flush partial text into the accumulated
  response when a run is interrupted.
- **Docs.** Rewrite *Structured Artifacts Parity Gap* in
  `docs/reference/providers/agy.md`. Tool timeline, usage and live text become
  supported. Read `docs_writing` memory before editing `docs/`.
- **Tests.** Record the probe NDJSON in the appendix as fixtures. Cover text-delta
  chunking, parallel tool calls (several `ACTIVE` events before their `DONE` events,
  which the gem run had 30 times), `result` status mapping, a missing `result`, and the
  version fallback.

This phase alone fixes the screencast's "tools" problem. Every `sase memory read …`,
`sase repo open …` and `read_file` call would appear in the tools lane as it happened,
instead of 23 minutes of nothing.

### Phase 2: Thought summaries in the Reply card

Phase 1 still leaves the Reply card on *Waiting for agent response...* for a model that
never narrates. To fix that, in the `agent_response` `DONE` handler, when the step
produced no `text_delta`:

1. Open `~/.gemini/antigravity-cli/conversations/<conversation_id>.db` read-only, using
   the same path resolution as `_agy_conversations_dir()`.
2. Run `SELECT step_type, step_payload FROM steps WHERE idx = ?` with the event's
   `step_index`.
3. If `step_type == 15`, decode only payload field `20` → `3` with the bounded protobuf
   walker already in `_tool_call_agy.py`.
4. If a summary exists, write it to `live_reply.md` as its own chunk with a visible
   marker, such as a `> *thinking:* …` blockquote, so it reads as narration and not as
   reply text. Also append it to an `agy_thinking.jsonl` file shaped like
   `codex_thinking.jsonl` (`text`, `timestamp`, `following_action`), ready for any
   later thinking view.

This follows the Muse precedent: commentary goes to `live_reply.md` as display-only
chunks and "never enters the returned reply, salvage buffers, or host finalizers." Any
error (DB locked, schema drift, missing field) becomes one collector diagnostic and
then turns the lookup off for the rest of the run. It never fails the turn. For the gem
run, this would have shown 48 timestamped thought summaries, about one every 30
seconds. That matches the Grok-like experience in the screencast's first frame.

**Why not ACP right away?** ACP is the cleanest source of thoughts. But it replaces the
whole subprocess model: a long-lived server, `session/request_permission` replies,
`session/cancel` for interrupts, no `--print-timeout` or `AGY_ERROR` exit-code
contract, and a watchdog that must close the server itself. Phase 1 reuses existing,
tested infrastructure. Phase 2 is a small, isolated, best-effort add-on that can be
deleted cleanly if ACP replaces it later.

### Phase 3 (optional): Better empty state, and an ACP spike

- **TUI empty state.** When an in-flight agent has tool rows but no reply bytes, the
  Reply card could say "*47 tool calls so far · last: `run_command sase repo open …`
  (12 s ago)*" instead of "Waiting for agent response...". This helps every quiet
  provider, Codex at high effort included, but it requires the live-reply follower to
  also watch `tool_calls.jsonl`. Read `tui` memory first.
- **ACP spike.** Measure whether an ACP-based adapter can keep SASE's single-turn,
  watchdog and interrupt contracts. If it can, it also gives same-conversation
  continuation, as does stdin `--input-format stream-json`, and live thought chunks
  without reading a private DB.

## Stopgaps Until Phase 1 Lands

- **See tool calls after a run:** set
  `SASE_AGY_TOOL_TRAJECTORY_VERSION_ALLOWLIST=1.5.21` (or `*`) in the environment the
  SASE agents run in. This restores the post-run `tools` rows, partially (about 41% of
  calls with parallel tools), and restores structural no-progress detection. It does
  nothing for the live view.
- **See the live trajectory by hand:** while an `agy` agent runs, find its conversation
  id in `~/.gemini/antigravity-cli/cache/last_conversations.json` under the agent's
  workspace path. Then decode new rows of `conversations/<id>.db` read-only. The scratch
  scripts used for this report, `dump_steps.py` and `agg15.py`, do this.
- **Get narration through prompting:** add "Before each group of tool calls, write one
  short sentence about what you are doing." Text mode will then stream those sentences
  into the Reply card. Expect the narration to also appear in the final reply, and
  watch for the `wait`/`background` regex guard misfiring.

## Risks and Open Questions

- **Private-format drift (Phase 2 only).** Field `20.3` and step type 15 are reverse
  engineered and were checked only on 1.5.21. The lookup must fail closed to "no
  thought" and should be covered by a fixture DB from a recorded run.
- **`result.response` vs the last message.** Keeping the full join preserves today's
  behavior. For models that narrate, a later decision could return only the last
  `agent_response` step, as Grok and Muse effectively do.
- **Subagents.** Upstream says `stream-json` carries `subagent_info` (child
  `conversation_id`, `log_uri`). Neither probe exercised it. Phase 1 should record
  these and not drop them.
- **Stdin input format** is undocumented beyond the flag's one-line help. Do not build
  on it before upstream documents the message schema.
- **Cost of probing.** This research ran five small `agy` turns (two `neon-low`, two
  `neon-xhigh` print runs, one `neon-xhigh` ACP session) and three trivial stdin-format
  attempts on the user's Antigravity quota.

## Appendix: Reproduction

```bash
# 1. Confirm the empty live reply for the gem run
A=~/.sase/projects/gh_bobs-org__bob-cli/artifacts/ace-run/202612/01/20261201133133
cat $A/live_reply_timestamps.jsonl; ls $A/tool_calls.jsonl   # first byte 18:58:26; no tool rows

# 2. Installed CLI vs the extractor allowlist
agy --version                                                 # 1.5.21
grep -n _SUPPORTED_AGY_TRAJECTORY_VERSIONS src/sase/llm_provider/_subprocess_agy.py   # {"1.0.10"}

# 3. Event stream (cheap model, scratch dir)
mkdir -p /tmp/agyprobe && cd /tmp/agyprobe
agy --model gemini-4-neon-low --dangerously-skip-permissions --add-dir . \
    --output-format stream-json --print "Say hi, run: echo ok, then say bye."
```

Source locations referenced: `src/sase/llm_provider/agy.py` (`invoke`,
`_run_subprocess`, `_AGY_PRINT_MODE_DIRECTIVE`, `_classify_agy_no_progress`);
`src/sase/llm_provider/_subprocess_agy.py`; `src/sase/llm_provider/_tool_call_agy.py`;
`src/sase/llm_provider/_subprocess_plain.py` (`stream_process_output`);
`src/sase/llm_provider/_subprocess_stream.py` (`stream_json_lines`);
`src/sase/llm_provider/_subprocess_artifacts.py` (`append_stream_delta`,
`write_run_metadata_artifact`); `src/sase/llm_provider/_subprocess_muse.py` (the
commentary-chunk precedent); `src/sase/ace/tui/widgets/prompt_panel/_live_reply_follow.py`;
`docs/reference/providers/agy.md`. Upstream: the `agy changelog` entries for 1.1.8,
1.1.15, 1.4.11, 1.5.13 and 1.5.20.
