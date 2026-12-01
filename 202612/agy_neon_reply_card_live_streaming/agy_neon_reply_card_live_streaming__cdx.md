# Gemini Neon live Reply output: an outdated AGY adapter, plus a reproduced pipe-buffering defect

Independent investigation by **cdx**, 2026-12-01. Scope: diagnose the supplied screencast and recommend an implementation direction; no product code was changed. No reports, transcripts, or findings from the other researchers in swarm `research.74` were consulted.

## Finding

**The strongest explanation is that SASE is asking Antigravity for the wrong output interface.** Neon runs through the `agy` provider, which still uses an MVP plain-text subprocess adapter. The installed AGY 1.5.21 supports structured incremental output, but SASE does not request or parse it. Its optional tool collector runs only after the subprocess finishes and, by default, only supports AGY 1.0.10.

**A second, independently reproduced defect makes the old path worse:** SASE's plain reader combines descriptor readiness with buffered `TextIOWrapper.readline()`. A single write containing several lines can leave all but the first hidden in Python's buffer until another OS-level event or process exit. The existing JSON reader already avoids this failure.

Confidence is high in both code-level findings. Attribution of every blank frame in the recording is less certain: the clip does not include a contemporaneous raw provider stream or the contents of `live_reply.md`. There could also be a short selection/rendering delay. Increasing the TUI refresh frequency would not address either upstream problem.

## What the recording establishes

The input is `~/tmp/screencasts/20261201_135303.mp4`, duration 9.9 seconds, 2560×1546, with no audio. I examined a contact sheet and a full-resolution frame. The subtitle track records `j` at approximately 0.874 and 3.505 seconds.

- Initially, the selected `research.73.grk` Reply contains timestamped progress messages. The UI can display existing live-output material.
- Navigation moves through another researcher and then selects `research.73.gem`.
- The Neon row is RUNNING, roughly 18 minutes into execution. Its header explicitly identifies **`AGY(gemini-4-neon-xhigh)`**.
- Its Reply is initially blank; the later frames show **“Waiting for agent response...”**. The layout also changes from paged cards to spread during that interval.
- The displayed SASE version ends in `g550d2d5db`, matching the source revision inspected here.

This is not a Gemini CLI `gemini -o stream-json` integration. Commands or schemas for that different harness should not be substituted for AGY's protocol.

The clip is too short to distinguish a persistent rendering defect from delayed first paint, and it does not show a nonempty Neon reply failing to repaint. It does establish the user's practical problem: an active model provides no useful progress in the main deck.

## Evidence and the data path

SASE source was inspected at `550d2d5db0b78670c8a058a4b9c6a903081bf628`.

| Layer | Observed behavior | Source |
|---|---|---|
| AGY launch | Builds `--model`, permission, workspace and timeout arguments, followed by `--print`; does not select an output format by default. | [agy.py, launch arguments](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/llm_provider/agy.py#L490) |
| Provider transport | Pipes stdout/stderr and invokes `stream_process_output(..., clean_ansi=True)`. | [agy.py, subprocess](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/llm_provider/agy.py#L609) |
| Reply writer | Writes and flushes stdout into `live_reply.md`; stderr is collected separately. | [_subprocess_plain.py](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/llm_provider/_subprocess_plain.py#L299) |
| Tool visibility | Extracts local trajectory tool rows only after `_run_subprocess` returns. | [agy.py, post-run extraction](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/llm_provider/agy.py#L574) |
| Legacy eligibility | Default private-format allowlist contains only `1.0.10`; unsupported versions produce no extraction snapshot. | [_subprocess_agy.py](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/llm_provider/_subprocess_agy.py#L24) |
| TUI live follow | Watches the two reply files, collects snapshots off-thread, and replaces only the selected reply region; 0.3-second throttle and 1-second polling backstop. | [_live_reply_follow.py](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/ace/tui/widgets/prompt_panel/_live_reply_follow.py#L159) |
| Empty presentation | Shows the waiting placeholder when neither timestamped chunks nor reply text exists. | [_agent_display_render_main.py](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/ace/tui/widgets/prompt_panel/_agent_display_render_main.py#L467) |

The AGY module's opening comment explicitly says machine-readable streaming is undocumented and tool/usage/thinking artifacts are unsupported from stdout. That assumption is obsolete. Existing fake-CLI tests assert the old plain-output contract, so passing those tests cannot establish that current AGY progress is integrated.

### Installed capabilities, verified without a model invocation

On this host:

```text
agy --version
1.5.21
```

`agy --help` advertises `--output-format` with `text`, `json`, and `stream-json`. It also advertises `--input-format stream-json`; that separate, persistent-input mode is unnecessary for this fix. The official [CLI reference](https://antigravity.google/docs/cli/reference) confirms the output-format flag.

The locally installed `agy changelog` supplies the history:

- **1.1.8:** introduced machine-readable print output and incremental typed events.
- **1.1.15:** fixed corruption of non-ASCII text in streamed deltas.
- **1.4.11:** added `finished_reason` to distinguish early termination.
- **1.5.13:** corrected terminal status after successful internal retries.

I also ran the read-only built-in command:

```sh
agy --output-format stream-json --print /help
```

It exited successfully and emitted JSON events named `command_result` and `result`. This verifies that the installed executable accepts and emits this format. It is **not** a live Neon generation test and does not prove the latency of model deltas. It also demonstrates why a parser should tolerate recognized auxiliary events rather than assume every command starts with a model-turn initialization.

Google documents the model stream as `init`, repeated `step_update`, and `result`. Assistant updates carry incremental `text_delta`; a response may have ACTIVE fragments followed by DONE, or arrive in one DONE. Tool steps expose `tool_info`, including arguments, output and errors. The terminal result contains the response and usage. [Official headless protocol](https://antigravity.google/docs/cli/headless#streaming-json).

### Historical run corroboration and limits

A targeted `sase agent show research.73.gem` resolved the exact run from the recording. It is now completed. Its artifact directory is:

```text
/home/bryan/.sase/projects/gh_bobs-org__bob-cli/artifacts/ace-run/202612/01/20261201133133
```

File metadata at inspection showed `live_reply.md` existed with 3,680 bytes and a last modification at 18:58:36 UTC; `live_reply_timestamps.jsonl` existed with 350 bytes; `tool_calls.jsonl` was absent. Completion was recorded around 18:59:19 UTC. These observations fit a plain-output run with no structured tool capture, but final mtimes cannot establish when its first bytes arrived.

I attempted an audited read of the timestamp file. The artifact resolver filtered the absolute file reference because the configured file roots exclude runtime artifact directories, and an indexed-artifact query for this agent's live reply returned no entries. I did not bypass that restriction or read the transcript. Consequently, the report does not claim a measured first-output latency for that historical run.

## Reproduced secondary defect: buffered lines remain invisible

The plain-output loop checks `select()` and then reads one line from a buffered text wrapper. That read can pull multiple lines out of the OS pipe while returning only one. A subsequent `select()` sees an empty OS pipe even though Python still holds unread text. See [_subprocess_plain.py, lines 340–366](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/llm_provider/_subprocess_plain.py#L340).

A synthetic child, with no LLM, wrote all three lines in a single `os.write()` and then waited on stdin. A thread ran the real `stream_process_output` from this checkout. After 0.5 seconds, while the child was still alive:

```text
child_alive_at_observation: true
live_before_exit: "first line\n"
```

After releasing the child:

```text
returned_after_exit: "first line\nsecond line\nthird line\n"
exit_code: 0
```

The mechanism is reproducible with this child body:

```python
import os, sys
os.write(1, b"first line\nsecond line\nthird line\n")
sys.stdin.read(1)
```

This is an actual transport defect, not a hypothesis about model verbosity. It can stall or partially display available output. It does **not**, by itself, establish why the recorded run had no visible first message: the provider may simply not have emitted useful text yet.

The JSON transport already uses bounded `os.read()` calls, incremental decoding, a decoded-record backlog, and fair servicing of stderr. Its documentation explicitly identifies hidden text-wrapper buffering as the problem it avoids. Reuse [stream_json_lines](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/llm_provider/_subprocess_stream.py#L151).

## Verification completed

I ran:

```sh
.venv/bin/python -m pytest -q \
  tests/llm_provider/test_subprocess_utf8_decode.py \
  tests/ace/tui/widgets/test_live_reply_follow.py
```

**24 passed in 24.16 seconds.** These cover burst delivery before child release, backlog draining, split UTF-8, stderr fairness, targeted Reply replacement, empty placeholders, watcher routing and workflow-agent eligibility. This supports using the existing JSON transport and Reply-follow infrastructure. It is not a full mounted-TUI reproduction of the screencast.

An existing mounted Muse test is a useful model for the missing AGY acceptance test: [test_live_reply_follow_mounted_reply.py](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/tests/ace/tui/test_live_reply_follow_mounted_reply.py#L49) withholds terminal completion while asserting that earlier content reaches the actual Reply card.

## Implementation direction

### Integrate public AGY events

Select `--output-format stream-json` in the AGY adapter and add a dedicated event consumer on the existing JSON transport. Merely injecting the flag through `SASE_AGY_LARGE_ARGS` is insufficient: today's plain adapter would display JSON as reply prose, return it as the answer and feed it to textual completion heuristics.

The new consumer should maintain explicit run/attempt identity, fence events to the current conversation, and track message and tool step identity. Use source event identifiers where available. Do not deduplicate text by string equality: repeated words can be legitimate deltas. Keep display output distinct from the canonical returned answer, and reconcile the terminal answer without duplicating already-displayed text.

Use the existing `append_stream_delta` helper for partial messages, with a timestamp only when a new message chunk opens. Calling `append_stream_text` for every fragment would introduce spurious blank lines and timestamps. Preserve partial reply material on failure; terminal status, process exit and early-termination metadata must agree before reporting success. Missing terminal output should leave a visible diagnostic, not silently become a successful empty response.

Write normalized tool lifecycle events into `tool_calls.jsonl` as they occur. Feed actual tool progress to no-progress classification rather than depending on an unsupported private DB extractor. Preserve the existing interrupt monitor and completion watchdog. Normalize usage once under a clear accounting rule; do not add terminal totals to the step counts that already contributed to those totals.

Record bounded diagnostic evidence: installed CLI version, selected transport, event counts, last-event time, last-text time, terminal status and parse-error counts. Unknown event types should be observable and safely skipped unless they invalidate completion or identity. Avoid unbounded raw-event logging by default.

### Make useful progress visible in the main deck

Assistant text alone can remain quiet during lengthy tool work. For the user's stated goal, add a compact activity indication to Reply—such as the active tool, its start time, and the time of the most recent provider event—while retaining full tool details in LLM Calls.

Keep that indication separate from authored response Markdown and the final answer. Suggested states include “Starting provider”, “Running command · 12s”, and “No provider event for 45s”. A quiet channel is not proof that the agent is stuck, and a RUNNING process is not proof of continued model progress. Expose the evidence the harness supplies. Do not promise a continuous view of the model's internal reasoning.

Keep refreshes on the existing selected-panel path, coalesce updates, and preserve scroll position and card/session selection. No per-token whole-fleet reloads or synchronous JSON parsing on the UI thread are needed.

### Respect the backend boundary

The shared event interpretation, identity, deduplication, terminal-status and normalized progress semantics should live in **`sase_core`**, with wire types, a PyO3 binding and tests. Python should own process I/O and writing the resulting artifacts; Textual should own presentation. This follows `decisions:rust-core-required` and `decisions:adapters-normalize-harnesses`.

I opened and inspected the linked core checkout at `d7b8758153a79dcf1d94bfd12ade4107caa9936c`; the current SASE CI pin is `8d2188317ea36dbfd386d9352986a78164877f8a`. An implementation adding a binding must advance `sase-core-revision.txt` past the corresponding core commit. Existing Python provider parsers are useful interface examples, not an exemption from the current ownership rule.

Cache capability detection outside the TUI hot path. Older AGY versions can retain an explicit reduced-capability path; do not silently claim live tool visibility when running that path. The installed version already supports streaming, so upgrading AGY is not the main missing step here.

### Required acceptance evidence

1. A controlled real Neon run confirms the exact current event shapes and timing; capture assistant text, a harmless tool, and a final answer. This remains to be done.
2. A gated synthetic AGY process emits an entire initial burst and then waits. Text and tool activity must appear before the gate opens, before `result`, and before subprocess exit.
3. Mount the real Agents/Main/Reply UI, exercise watcher and polling paths separately, and assert fresh content without selection changes or manual refresh.
4. Cover short DONE-only replies, fragmented Unicode, repeated step updates, auxiliary/unknown events, interleaved stderr, cancellation, timeout, nonzero exit, missing result and final-answer duplication.
5. Test tool-only periods: the main deck must still show concrete activity without fabricating assistant prose. Check final response and usage independently from live display material.
6. Fix the plain reader with the reproduced burst case as a regression test. Its remaining callers should receive all already-written bytes while the child is still running.

After integration, measure provider-event-to-file and file-to-render latency separately. A reasonable initial idle-UI acceptance target is visibility within roughly two seconds, leaving headroom over the existing one-second polling fallback; measure before tightening it.

## Recommended solution

**Implement AGY's public JSON streaming adapter on the existing nonblocking JSON transport, backed by Rust-owned event normalization, and feed both assistant text and a compact tool-activity indication into the main Reply experience.** Keep the established watcher/polling renderer and verify delivery with a child that cannot finish until the UI has shown its output. Fix the independently reproduced plain-reader buffering defect alongside that work. This addresses the obsolete provider integration and the missing progress visibility directly, without depending on private conversation-database scraping or faster full-screen refreshes.
