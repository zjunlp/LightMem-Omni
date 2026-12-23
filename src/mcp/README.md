# LightMem-Omni MCP for desktop agents

[Home](../../README.md) · **English** · [简体中文](README_zh.md)

Record actions and screenshots during one task. In the next task, reuse the workspace to find an earlier step and check the original screenshot.

## Quick start

1. Start the API and workers with [Docker](../../README.md#quick-start) or [from source](../../deploy/SOURCE.md) (steps 1–2). Check [API health](http://127.0.0.1:8000/ping).
2. In another terminal, run this from the repository root with Python 3.10 or later.

```bash
python -m pip install -e ./src/mcp
```

3. For **stdio**, add the following entry to the client's `mcpServers`. The client starts the server. Replace `python` with the full path to the interpreter from step 2 if needed.

```json
{
  "mcpServers": {
    "lightmem-omni": {
      "command": "python",
      "args": ["-m", "lightmem_mcp", "--transport", "stdio"],
      "env": {
        "LIGHTMEM_BASE_URL": "http://127.0.0.1:8000",
        "LIGHTMEM_WORKSPACE_ID": "my_desktop"
      }
    }
  }
}
```

For **Streamable HTTP**, start the server yourself and connect to `http://127.0.0.1:8765/mcp`. See the [client examples](examples/mcp_client_configs/generic_mcp_client.json) for both transports.

```bash
python -m lightmem_mcp --transport streamable-http --host 127.0.0.1 --port 8765
```

## Try a second task

The client should list eight tools. For a first test, record where a report was saved, finish the task, then start another task in the same workspace and ask for the path.

| Tool | When to use it |
| --- | --- |
| `start_memory_session` | Start or resume a workspace and get a new `task_run_id` and `frame_upload_url`. |
| `record_observation` | Log an instruction, action, result or error with an optional screenshot. |
| `finish_memory_session` | Finish recording and consolidate memory. Set `wait=false` to return immediately. |
| `get_memory_build_status` | Check progress after an asynchronous build. |
| `search_screen_memory` | Ask a question and inspect timestamps, `evidence_available` and `evidence_refs`. |
| `get_recent_events` | Review recent steps and their evidence. |
| `get_semantic_routines` | Find repeated actions and preferences in the memory graph. |
| `get_evidence_frames` | Fetch screenshots with signed references from the same session. File paths are rejected. |

For occasional screenshots, pass `screenshot_base64` to `record_observation`. For frequent captures, use [DesktopCaptureBridge](collectors/desktop_bridge.py) to upload via `POST /v2/sessions/{session_id}/frames`. Pass the returned `payload_ref` as `screenshot_ref`.

## Server settings

Set these variables in the MCP process. `--base-url` and `--workspace-id` override their environment values. A workspace ID selects data. Protect access to the service separately.

| Variable | Default or use |
| --- | --- |
| `LIGHTMEM_BASE_URL` | Backend URL, default `http://127.0.0.1:8000`. |
| `LIGHTMEM_WORKSPACE_ID` | Reuse this ID across tasks. |
| `LIGHTMEM_MODEL_ID` | Optional model ID listed by the [backend](http://127.0.0.1:8000/v2/capabilities). |
| `LIGHTMEM_API_TOKEN` | Optional backend token. Keep it out of shared files. |
| `LIGHTMEM_SESSION_ID`, `LIGHTMEM_STRICT_SESSION_PIN` | Set the ID and use `1` to enforce the pin. |
| `LIGHTMEM_REQUEST_TIMEOUT_S`, `LIGHTMEM_QUERY_TIMEOUT_S`, `LIGHTMEM_CONSOLIDATE_TIMEOUT_S` | Request, query and consolidation timeouts in seconds, respectively 30, 90 and 180. |
| `LIGHTMEM_MAX_EVIDENCE_FRAMES` | 4 frames per call by default, range 1–8. |

## Examples and tests

[Qwen Open Computer Use](examples/mcp_client_configs/qwen_open_computer_use.json) · [cua-driver demo](examples/cua_driver_dual_mcp_demo.py) · [trycua/cua](examples/mcp_client_configs/trycua_cua.json) · [OpenSky](examples/OPENSKY_INTEGRATION.md)

Run a scripted replay with the backend running. The script starts its own stdio server and saves screenshots and a JSON report locally.

```bash
python src/mcp/examples/replay_cua_trajectory.py \
  --base-url http://127.0.0.1:8000 \
  --save-evidence-dir ./evidence_out \
  --output-json ./benchmark_report.json
```

Run the unit tests without a live backend.

```bash
python -m pip install pytest pytest-asyncio fastapi python-multipart
python -m pytest -v src/mcp/tests/test_mcp_server.py
```
