# Live Reply streaming is dead for `agy` (Gemini Neon): root cause and fix

Researcher: mus · Date: 2026-12-01 · Question: why does the Reply card of the
main deck on the Agents tab never stream for the gemini neon model, and how do
we make it show what the model is doing while it runs?

## TL;DR

This is a **provider bug, not a TUI rendering bug**. The Reply card renders
exactly what `live_reply.md` contains, and every JSON-streaming provider
(grok, claude, codex, qwen, muse, opencode) appends to that file incrementally,
so their Reply cards stream. The Antigravity provider
(`src/sase/llm_provider/agy.py`, `AgyProvider`) shells out to
`agy --print <prompt>` in the CLI's **default `text` output mode**, which
emits the final answer **once, at process exit**. All intermediate activity
(tool calls, thinking) goes to a stderr spinner and a private SQLite trajectory
DB that SASE only reads **after** the run. So for a long agentic turn the Reply
card correctly displays its empty state — `Waiting for agent response...` —
for the whole run. The fix is to switch the provider to the streaming mode the
CLI already supports: `agy --print ... --output-format stream-json`, and parse
its events incrementally into `live_reply.md` / `tool_calls.jsonl` / usage.
I verified on this machine (`agy` 1.5.21) that `stream-json` emits incremental
`step_update` text deltas, live tool ACTIVE/DONE events with parameters and
output, and a `result` event with real token usage (which SASE currently
reports as `usage=None` for agy).

## What the screencast shows

`~/tmp/screencasts/20261201_135303.mp4` (9.9 s, two `j` keystrokes) shows the
`sase tui` Agents tab with the main deck's Reply card selected:

- `research.73.grk` (GROK) Reply card: full of timestamped assistant-text
  chunks — live streaming works.
- `research.73.gem` (`AGV(gemini-4-neon-xhigh)`) Reply card:
  `AGENT REPLY / Waiting for agent response...`, stuck there while the agent
  row reads `RUNNING` at 18m+ (`13:40:27 … 18m27s` across frames). Selecting it
  and pressing `j` changes nothing; the card is empty, not merely unscrolled.

So streaming infrastructure works (grok proves it); the gemini/agy path never
writes anything to display until the turn ends.

## How Reply live streaming works (TUI side — healthy)

- The Reply card's live region is fed by two artifact files in the turn's
  artifacts dir: `live_reply.md` and `live_reply_timestamps.jsonl`
  (`src/sase/ace/tui/widgets/prompt_panel/_live_reply_follow.py`:
  `_build_live_reply_source`, `_collect_live_reply_snapshot`,
  `_snapshot_renderables`).
- Updates arrive two ways: a file-watcher routes matching artifact paths to
  `on_live_reply_artifact_change`, plus a 1 s signature-poll backstop
  (`maybe_probe_live_reply_drift`); collection renders on a worker thread
  (`src/sase/ace/tui/actions/event_refresh/_watcher.py`, `_route_live_reply_artifact_paths`).
- The empty state is literal: `_WAITING_REPLY = "Waiting for agent response...\n"`
  (also rendered from `_agent_display_render_main.py` and
  `_agent_display_hint_body.py`). An empty `live_reply.md` **correctly**
  renders as the Waiting line. There is no evidence of a TUI-side failure to
  pick up writes — grok's card in the same session updates fine.

## How providers feed `live_reply.md` (the actual divergence)

- JSON-streaming providers all pass a streaming output flag and parse events
  incrementally, calling `append_stream_text` / `append_stream_delta`
  (`src/sase/llm_provider/_subprocess_artifacts.py`) per event, which appends
  to `live_reply.md` + timestamps file as the model works. Examples:
  - qwen: `--input-format text --output-format stream-json` (`qwen.py`);
  - claude: `--output-format stream-json` (`claude.py`);
  - grok: `--output-format streaming-messages-json` with stdin prompt file
    (`_grok_invocation.py`), parsed by `stream_and_parse_messages_json_output`.
- `AgyProvider.invoke` (`agy.py`, `base_args`) passes **no `--output-format`**:
  `--print-timeout … --model … --dangerously-skip-permissions --add-dir … --print <prompt>`.
  The CLI default is `--output-format text` (confirmed by `agy --print --help`
  on agy 1.5.21). Stdout is consumed by the shared plain-text streamer
  (`_subprocess_plain.py::stream_process_output` → `_handle_stdout_line`),
  which can only forward lines the CLI actually emits — and text mode emits
  the answer once at the end (possibly block-buffered when piped, so not even
  partial lines arrive).
- Agy's intermediate signal exists but never reaches the TUI live:
  - stderr gets the interactive spinner/progress (never written to
    `live_reply.md` by design);
  - tool trajectory lands in `~/.gemini/antigravity-cli/conversations/*.db`,
    which SASE snapshots before the run and decodes **after** it
    (`_subprocess_agy.py::prepare_agy_tool_call_extraction` /
    `append_agy_tool_call_events`, normalized by `_tool_call_agy.py`) — a
    post-mortem, not a stream.
- The module docstring in `agy.py` still claims the CLI "does not currently
  document a machine-readable JSON/stream output mode" — **stale**. agy 1.5.21
  documents `--output-format (text, json, stream-json)` and
  `--input-format (text, stream-json)` for print mode.

## Proof: `agy --output-format stream-json` streams everything we need

Two minimal probes on apollo, 2026-12-01, `agy` 1.5.21 (models
`gemini-4-neon-low`, cwd `/tmp` for the tool probe):

1. Text probe — `agy --model gemini-4-neon-low … --print "Reply with exactly:
   STREAM_PROBE_OK" --output-format stream-json` returned incremental events:
   `{"event":"init",…}`, `step_update … "state":"ACTIVE","step_type":"agent_response","text_delta":"STREAM_PROBE_OK"`,
   then `DONE`, then `result … "response":"STREAM_PROBE_OK\n" … "usage":{"input_tokens":15091,…}}`.
   The delta arrived **before** process exit — exactly the incrementality
   `live_reply.md` needs.
2. Tool probe — prompt requiring the `run_command` tool to run
   `echo hello_tool_probe` returned, in order: `init`, `user_input DONE`,
   `agent_response DONE`, `tool ACTIVE {"tool_name":"run_command",
   "tool_info":{"parameters":{"CommandLine":"echo hello_tool_probe"}}}`,
   `tool DONE {… "output":"…hello_tool_probe…"}`, `agent_response ACTIVE
   {"text_delta":"DONE_PROBE"}`, `result SUCCESS` with per-step and total
   `usage` (input/output/thinking/cache_read tokens).

So the CLI already provides (a) incremental assistant deltas, (b) live tool
start/finish with parameters and output, (c) real token usage. SASE uses none
of it today (`usage=None` for agy).

## Root cause (one sentence)

`AgyProvider` speaks agy's non-streaming text mode, so `live_reply.md` stays
empty until the turn completes and the Reply card faithfully shows Waiting the
entire time.

## Options considered

1. **Switch agy to `--output-format stream-json` + incremental parser
   (recommended).** Makes Reply stream text deltas, surfaces live tool
   activity, and yields real usage. Medium work: one new event parser modeled
   on `_subprocess_claude.py` / `_subprocess_qwen.py`, wired into `agy.py`
   (`--output-format stream-json`, keep text input), mapping `step_update`
   agent_response deltas → `append_stream_delta`, tool ACTIVE/DONE →
   `tool_calls.jsonl` writer (+ short human progress line), `result` →
   final response + `write_usage_artifact`. Keep the SQLite extractor as a
   backfill for old CLIs. Gate on CLI capability: if the CLI rejects the flag
   (unknown-flag error), fall back to today's text path.
2. **Poll the trajectory SQLite DB during the run.** Would show tool starts
   without changing CLI flags, but assistant text deltas still would not
   stream (they are not in the DB as they are produced), the DB format is
   private and version-gated (allowlist currently `1.0.10` vs installed
   `1.5.21`), and polling SQLite from the provider loop risks locking
   contention. Inferior to using the documented stream.
3. **Mirror stderr spinner text into `live_reply.md`.** Cheap but low-value:
   spinner lines are carriage-return rewrites and progress chrome, not model
   output; would need heavy sanitizing (`strip_ansi` already exists) and still
   would not show real deltas or tool semantics.
4. **TUI-only change (placeholder/progress line while empty).** Treats the
   symptom: the card would look less dead (e.g. "working: `run_command`
   started …" derived from live `tool_calls.jsonl`), but with today's provider
   even `tool_calls.jsonl` is only written post-run, so there would still be
   nothing live to show. Worth doing as a complement once the provider streams.

## Recommended solution

1. In `AgyProvider.invoke`'s `base_args`, add `"--output-format", "stream-json"`
   (input stays argv text — no `--input-format` change needed).
2. Add `_subprocess_agy_stream.py` (or extend `_subprocess_agy.py`) with a
   `stream_and_parse_agy_json_output` loop built on the existing
   `stream_json_lines` helper (`_subprocess_stream.py`), handling:
   - `step_update.agent_response` `text_delta` → `append_stream_delta`
     (new-chunk on ACTIVE-with-empty-so-far, continue otherwise) so timestamps
     chunk the Reply card like grok's;
   - `step_update.tool` ACTIVE/DONE → live `tool_calls.jsonl` rows via the
     existing `normalize_agy_trajectory_steps` shape (or a small stream-native
     writer) plus a one-line progress entry the Reply/Tool-Runs decks can show;
   - `result` → final `response` as the turn result + `write_usage_artifact`
     from its `usage` (fixing `usage=None`);
   - `init` → `write_run_metadata_artifact` (model, conversation_id).
3. Keep `prepare_agy_tool_call_extraction` / `append_agy_tool_call_events` as a
   post-run backfill, and fall back to the current text path when the CLI does
   not accept `--output-format` (detect "unknown flag" on stderr, retry
   without it once).
4. Update the stale `agy.py` docstring ("no machine-readable mode") and add
   parser unit tests using the captured event shapes above (no live CLI in
   tests): delta concatenation across ACTIVE→DONE, tool ACTIVE→DONE pairing,
   result usage mapping, and fallback on unknown-flag error.
5. Small TUI complement (optional, separate change): when a turn is in flight
   but `live_reply.md` is still empty, render the latest live tool-call line
   instead of bare Waiting, so even pre-stream CLIs look alive.

## Risks / notes

- agy 1.5.21 emits clearly-schematized events, but the schema is only
  CLI-`--help`-documented, not versioned; pin parsing defensively (ignore
  unknown `event`/`step_type` values) and keep the text fallback.
- The probes' `input_tokens` (11–15k on trivial prompts) suggest agy injects
  large ambient context; real usage reporting will make that visible — a
  feature, but expect questions.
- No TUI changes are required for the core fix: the watcher + 1 s poll +
  `_replace_live_reply_region` path already streams any provider that writes
  incrementally, as the grok card in the same screencast demonstrates.

## Key paths

- Provider: `src/sase/llm_provider/agy.py` (`AgyProvider.invoke`, `base_args`,
  `_run_subprocess` → `stream_process_output`); trajectory post-extract:
  `src/sase/llm_provider/_subprocess_agy.py`, `_tool_call_agy.py`.
- Stream helpers to reuse: `src/sase/llm_provider/_subprocess_stream.py`
  (`stream_json_lines`), `_subprocess_artifacts.py` (`append_stream_delta`,
  `append_stream_text`, `write_usage_artifact`).
- Sibling streaming examples: `src/sase/llm_provider/qwen.py`,
  `claude.py`, `_grok_invocation.py`, `_subprocess_claude.py`.
- TUI Reply live path: `src/sase/ace/tui/widgets/prompt_panel/_live_reply_follow.py`,
  `src/sase/ace/tui/actions/event_refresh/_watcher.py`,
  `src/sase/ace/tui/widgets/prompt_panel/_agent_display_content.py`
  (`render_agent_reply_content`).
- Screencast: `~/tmp/screencasts/20261201_135303.mp4`; contact-sheet analysis
  in `/tmp/mus_vid/` + `/tmp/mus_frames/` (scratch, not committed).
