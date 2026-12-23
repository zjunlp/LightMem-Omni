# Evaluation Recording Patch Notes

## Purpose

The backend records query traces for synchronous, asynchronous and streaming requests. Use [the exporter](scripts/build_session_eval.py) to collect a session's answers, evidence and timing data in `eval.json`.

## Files Changed

- `src/em2mem/llm/openai_gpt.py`
  - Records API request start, first token for streaming, response finish, duration, request path, model, attempt, and errors in `last_debug.api_timing`.

- `harnesses/em2mem_online/query/query_engine.py`
  - Adds `eval_trace` with query/retrieval/prompt/generation timestamps.
  - Adds eval metadata to final selected evidence: `eval_rank`, `eval_score`, `eval_score_source`, `eval_evidence_type`.
  - Stores LLM API timing under `result.eval_trace.llm_api`.

- `api/em2mem/questions.py`
  - Makes synchronous `/ask` also write a complete query task JSON to `runtime/online_tasks/query_done` or `runtime/online_tasks/query_failed`.
  - Adds that generated task id to `qa_history.jsonl`.

- `scripts/ask_session_wait.py`
  - Keeps using async `/session/{session_id}/ask`, so it benefits from worker/query trace.
  - Adds `--client-source` and `--input-method`, defaulting to `script` and `cli`.

- `scripts/build_session_eval.py`
  - New offline exporter.
  - Writes `runtime/online_sessions/{session_id}/eval.json` by default.

## Verification

Run in `src/backend` with the backend environment active. Set `SESSION_ID` to an existing session with completed questions.

```bash
python -m py_compile api/em2mem/__init__.py harnesses/em2mem_online/query/query_engine.py src/em2mem/llm/openai_gpt.py scripts/ask_session_wait.py scripts/build_session_eval.py
python scripts/build_session_eval.py --session-id "$SESSION_ID" --pretty
```

Then inspect:

- `runtime/online_tasks/query_done/<task_id>.json` contains `result.eval_trace`.
- `result.raw.llm_debug` contains `api_timing` when the OpenAI wrapper is used.
- `runtime/online_sessions/<SESSION_ID>/eval.json` contains `questions`, `memory_tasks`, `latency_tables`, and metric placeholders.

## Known Historical Limitations

- Old synchronous QA records that never wrote full query task files cannot recover evidence or detailed latency.
- Old tasks without `eval_trace` use existing `latency.*_ms` fields as fallback.
- Gold evidence, gold answers, and scenario labels are intentionally not recorded.
