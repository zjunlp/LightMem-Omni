# LightMem-Omni v2 Platform

**English** · [简体中文](platform_v2_zh.md)

For a first test, try the [sample in the browser](../../../docs/memory_workspace.md#playground) or the [API example](#minimal-request-flow). A Harness controls how a session processes inputs, stores memory and answers questions. Use `GET /v2/capabilities` to check the available Harnesses, models and transports.

| Harness | Input & Answering | Storage & Boundaries |
| --- | --- | --- |
| `em2mem_online` | Frames, audio, text, or MP4 chunks using EM²Mem routing and evidence-grounded QA | Reuses `M_cur`, `M_st`, and `M_lt` files, task queues, and QA history. Long-term memory requires background workers |
| `streamharness` | Handled by the standalone Python package for observations, tasks, and proactive decisions | Auto-registered once `streamharness` is installed. Optional `low_resource` profile for offline tests |
| `streamharness_auto` | After installing StreamHarness, set `LIGHTMEM_AUTO_SIMULATION=1` to enable cockpit simulation | Reuses StreamHarness capabilities with simulated signals and single-/multi-camera video replay. Disable this flag when deploying a private plugin with the same name |
| `api_chat` (non-public deployments only; set `LIGHTMEM_ENABLE_CHAT_API=1`) | Observations enter a bounded queue; each question sends one multimodal Chat Completions streaming request | Recent text and images share a window of length `min(max_images_per_call, 16)`. Does not store raw media |
| `api_stream` + `gemini_live` | Maintains one upstream WebSocket per session, streaming JPEG frames and mono 16 kHz PCM16 or WAV audio; the latest 16 text observations are submitted with the next question | Explicit questions close the current input turn and return incremental transcripts of the model's speech. Capture pauses while awaiting a reply; full-duplex barge-in, auto-reconnect, and audio playback are not yet supported |

Neither direct-API mode supports memory editing or proactive tasks, though the platform still records final QA events. Native Live uses the [Gemini Live protocol](https://ai.google.dev/api/live); specific model IDs and availability depend on your provider.

## Web Routes

See the [workspace guide](../../../docs/memory_workspace.md) for page URLs, upload limits and editing. When deploying, check three boundaries.

- Settings (`/#/settings`) adjust model and capture options. Device registration does not pair physical glasses.
- Platform sessions and the long-term archive can use separate storage. A session from one service does not appear automatically in another service's archive.
- Protect session credentials and catalogs at the reverse proxy. Spoken replay answers also require `/api/cabin-lab/tts`.

## Running Locally

Run commands from the repository root. Follow the [backend guide](../README.md) to prepare Python, inference dependencies, and `ffmpeg`. The example below assumes a standalone `StreamHarness` checkout alongside this repo; omit installing it if you only need built-in memory and direct APIs.

```bash
cd src/backend
# Optional for StreamHarness only
# python -m pip install -e ../../../StreamHarness
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

In another terminal, start the web dev server and open `http://localhost:5173/#/home`. Vite proxies `/api` to `127.0.0.1:8000` by default; override with `LIGHTMEM_BACKEND_URL`.

```bash
cd src/clients/web
npm ci
npm run dev
```

- Set `OPENAI_BASE_URL` (including version path, e.g., `https://your-provider.example/v1`) and optional `OPENAI_API_KEY` before starting the backend. Gemini Live uses a separate `GEMINI_API_KEY` and optional `GEMINI_LIVE_URL` (full bidirectional WebSocket URL).
- Only protected development APIs accept a per-session `api_key`. The web UI no longer exposes credential or endpoint inputs. Use only on trusted HTTPS backends. Keys are never stored in session snapshots or forwarded to separate workers. Overriding `base_url` on OpenAI-compatible requests requires supplying a key and exact matching against the server's comma-separated HTTPS allowlist `LIGHTMEM_API_ENDPOINTS`. Live always uses the server-configured endpoint.
- Under the default storage layout, full EM²Mem processing additionally requires running `bash scripts/start_online_all_workers.sh` in `src/backend` with model, embedding, ASR, and worker settings configured per the backend guide. To verify immediate frame and text QA only, disable `EM2MEM_AUDIO_ASR_ENABLED` and `EM2MEM_FRAME_STREAM_ENQUEUE_REFINE`, and run `python -m harnesses.em2mem_online.workers.stream_worker` separately for chunking and finalization.
- The default SQLite database lives at `runtime/platform_state.sqlite3` (override with `LIGHTMEM_PLATFORM_DB`). If you change `LIGHTMEM_MEDIA_ROOT`, point EM²Mem workers' `--sessions-root` to the same directory and `--project-root` to its parent; tasks live in the sibling `online_tasks` directory. Stopping a session releases its runtime instance. Deleting session indexes and events leaves raw EM²Mem files under the legacy retention policy.

## Public Playground Mode

Build the web UI with `VITE_PUBLIC_PLAYGROUND=1` and launch the backend with `LIGHTMEM_PUBLIC_PLAYGROUND=1`. Configure your reverse proxy to forward only `/api/play/v2/sessions` (and its subpaths) to `/play/v2/sessions`, keeping `/api/v2/sessions` and device registration behind access control. See [HTTPS deployment notes](../../clients/web/deploy/README.md).

Sessions are created on demand upon the first question or observation. Demo videos include bilingual scenario notes that are sent with the current frame when asking. Continuous sampling must be turned on manually. Cockpit simulation loads driver, cabin, or front-view clips independently and replays them in sync up to the shortest video's length; asking sends one current frame per active view along with simulated signals, and scenario switches or accepting/rejecting suggestions emit text observations. The simulation does not connect to any vehicle. Installed private automotive plugins register only in their corresponding deployments.

Visitors access their own sessions via a same-site secure cookie: up to 3 active sessions per browser, 24 per process, stopped after 30 minutes idle. Stopping an instance does not delete persisted media. Visitor routes reject private Harnesses, device binding, custom keys, and custom upstream URLs. Administrator mode keeps edit-UI gating; the legacy catalog retains its own service permissions and storage policy.

Public deployments configure `OPENAI_BASE_URL` and `OPENAI_API_KEY` on the backend and bear inference costs. Visitor text and frames are sent to the hosted model. Rate limits allow up to 12 questions/proactive checks and 330 observations per minute per browser (60 and 1,200 total per process). Configure provider-side spend caps as well.

`LIGHTMEM_HOSTED_MODELS` is a comma-separated allowlist of model IDs. See [application defaults](../../../configs/app.yaml) and [model filtering](../playground_policy.py). Each Harness's `metadata.model_ids` is served by the backend and re-validated on session creation. Models must also satisfy protocol compatibility and server credential requirements.

| Public Entry | Default Model | Other Optional Models |
| --- | --- | --- |
| EM²Mem Online | GPT-4o Mini | GPT-4.1 Mini, Qwen3-VL Plus, Qwen3.5 27B, Qwen3.5 Flash, GLM-4.6V, local Qwen3-VL-8B-Instruct |
| StreamHarness / Auto simulation | Qwen3-VL Plus | Qwen3.5 27B, Qwen3.5 Flash, GLM-4.6V, local Qwen3-VL-8B-Instruct |
| Streaming API | Gemini 3.1 Flash Live | Gemini 3.8 Live, Gemini 4 Live |

StreamHarness writes and retrieves memory inside the local active session. With hosted models, observations and retrieved results may be sent to the provider with inference requests; cross-request KV-cache reuse depends on the upstream service. Selecting local Qwen requires a separately configured `EM2MEM_LOCAL_LLM_BASE_URL` — the platform does not spawn an inference process.

Gemini Live is integrated via `harnesses/api_stream/gemini.py`. The server authenticates with `GEMINI_API_KEY`, and uses `GEMINI_LIVE_PROXY` if an outbound proxy is required. The frontend lists only native-streaming models; typed questions trigger one response turn. MiniCPM and OneStreamer are currently planned.

## Minimal Request Flow

Run this in Bash against the local development API. The built-in mock model matches the word `keycard` and returns the sentence about the blue box. No model key is needed. The optional `direct_api` profile requires `LIGHTMEM_ENABLE_CHAT_API=1` and provider credentials.

```bash
api=http://127.0.0.1:8000/v2
sid=$(curl -fsS "$api/sessions" -H 'Content-Type: application/json' \
  -d '{"harness_id":"em2mem_online","model_id":"mock-vlm","transport_id":"http_frame_audio"}' | python -c 'import json,sys; print(json.load(sys.stdin)["session"]["session_id"])')
curl -fsS "$api/sessions/$sid/text" -H 'Content-Type: application/json' \
  -d '{"sequence_id":1,"text":"The keycard is inside the blue box on the desk."}'
curl -fsS "$api/sessions/$sid/query" -H 'Content-Type: application/json' \
  -d '{"question":"Where is the keycard?","include_evidence":true}'
curl -fsS -X POST "$api/sessions/$sid/stop"
```

All paths below are relative to `/v2/sessions/{session_id}`:

- `POST /observations` accepts unified JSON. Alternatively upload multipart fields `frame`, `audio`, or `video` via `/frames`, `/audio`, or `/chunks`. Sequence IDs must increase per source/stream. `video_chunks` must be uploaded consecutively starting at `0`. HTTP `429` signals backpressure — wait and retry.
- Subscribe to `GET /events/stream` or connect to `/ws` before asking. For direct-API models, `agent.response.delta` is streamed live only, while the final `agent.response` can be read from `/events`. After a disconnect, treat the final answer received by the client as authoritative.
- Active sessions expose `GET /memories?tier=M_cur`, `M_st`, or `M_lt`. Short-term records support `PUT` and `DELETE /memories/{memory_id}`. Long-term graphs use `GET /memories/graph`, and versioned editing/rollback uses `PUT /memories/30sec` and `POST /memories/30sec/rollback` with the original payload and `Idempotency-Key`.
- `GET /stream/metrics` reports ingest results and runtime status. Frame QA `metadata` includes retrieval mode, number of images sent to the model, and candidate evidence frames (candidates may outnumber sent frames).

## Extension & Deployment

1. For already-supported providers, add the model, capabilities, credential env vars, and optional `revision` in [model config](../../../configs/models/default_models.yaml), add presets in [profiles](../../../configs/profiles), and restart. For a new upstream protocol, implement connect, observe, streaming response, and cleanup in `harnesses/api_stream`, then register the provider.
2. For a new algorithm, implement the [Harness contract](../contracts/harness.py) and register a factory and capabilities through the plugin entry point below. Optional memory and task capabilities are described by separate protocols. Devices and transports only normalize input into `Observation` — keep model logic out of route handlers.
3. `harnesses/em2mem_online` owns memory, retrieval, visual, segmentation, and preprocessing implementations. Run workers via `python -m harnesses.em2mem_online.workers.<module>` and tools via `python -m scripts.<module>`. Legacy routes and services live in `api/em2mem` and `services/em2mem`. Existing `/stream`, Rokid, RTMP, WHIP, and historical-video workflows continue to use their original endpoints.
4. Active sessions, model connections, and event subscriptions live inside a single API process; restarting requires recreating sessions. In production, enforce access control at the reverse proxy with HTTPS, WebSocket Upgrade, and unbuffered SSE. The shared admin entry does not provide per-user data isolation.
5. Run `npm run build` in `src/clients/web` and publish the home, memory, video, and static assets from that single build to the site root. Legacy `/platform/` URLs redirect to home. When splitting backends, proxy `/api/v2/` to the platform service's `/v2/` and route other `/api/` traffic to the service holding historical data. A public home page only needs the platform's `health`, `capabilities`, and `models/check` endpoints exposed. See [client deployment notes](../../clients/web/deploy/README.md).

Run regression tests with `python -m pytest -q tests ../../tests` in `src/backend`, and `npm test`, `npm run test:history`, and `npm run test:browser` in `src/clients/web`. Full regression requires `StreamHarness`, `pytest`, `jsonschema`, Chromium, and `ffmpeg`.

### Standalone Packages & Private Deployments

`EM²Mem Online` ships in this repository. `StreamHarness` is installed via `pip` and bridged by this repo's adapter. Gemini Live uses a WebSocket client and OpenAI-compatible APIs use an HTTP client; both share the same session and event logic. External algorithm packages can declare an entry point in their own `pyproject.toml`:

```toml
[project.entry-points."lightmem_omni.harnesses"]
streamharness_auto = "streamharness_auto.integration:registration"
```

`registration()` returns a 2-tuple `(HarnessCapabilities, factory)` where `capabilities.id` must equal the entry-point name. `factory(config)` receives the server-assembled session config and returns a `Harness`. The server loads only the entry points explicitly listed in `LIGHTMEM_HARNESS_PLUGINS` (comma-separated). Missing, duplicate, built-in-shadowing, or mismatched declarations prevent the instance from starting. Keep this variable empty on public deployments; session creation and preset lists always follow the server registry.

Private services should use a separate protected domain/gateway, database, and media directory. Enabled entry points apply to the entire service instance; per-user authorization within one instance requires additional authentication and policy layers. Do not expose a private instance's capabilities or historical records to a public site.

For private frontend builds, place components and a `manifest.js` or `manifest.ts` inside `src/clients/web/src/harness_plugins/<id>/`. Public builds exclude them:

```js
export default {
  id: 'streamharness_auto',
  inputs: { http_frame_audio: { zh: '多路视频重放', en: 'Multi-camera replay' } },
  scenarios: [{
    profile: 'automotive',
    title: { zh: '车载', en: 'Automotive' },
    body: { zh: '回放车载多路视频', en: 'Replay synchronized camera feeds' }
  }],
  InputPanel: MultiCameraPanel,
  panels: [
    { id: 'habits', capability: 'habit_learning', Component: HabitPanel },
    { id: 'audit', capability: 'action_audit', Component: ActionAuditPanel }
  ]
}
```

A scenario's `profile` maps to the private deployment's `configs/profiles/automotive.yaml`, whose `harness` matches the manifest ID. Input components receive `session` and `onError` and may send multi-camera feeds via the existing frame endpoint with distinct `streamId` values. Extra panels also receive `events` and `memories`. A panel declaring `capability` renders only when the session's `capabilities.metadata.features` includes that capability. The frontend loads only build-time bundled components and never executes scripts returned by the backend.

### Forwarding a Local API over SSH

When Nginx and the API run on separate machines, run `bash scripts/platform_tunnel.sh <user>@<cloud-host> <key-path> 18091` on the API host (the third argument is the local listen port). If a proxy is needed, set `LIGHTMEM_TUNNEL_HTTP_PROXY` to the loopback address and port of a local HTTP CONNECT proxy; the script checks the port on each connection and connects directly if the proxy is not running. On the cloud host, enable Unix-socket forwarding and create `/var/lib/nginx/lightmem-v2` owned by the deploy user, group set to the Nginx worker group, with mode `2750`.

Point Nginx to `proxy_pass http://unix:/var/lib/nginx/lightmem-v2/api.sock:/v2/;` while preserving access control, SSE, and WebSocket headers. Each connection creates a new socket and atomically replaces `api.sock` after a remote health check succeeds, allowing a new connection to take over even if the previous one is still draining. Run it under a process supervisor with `Restart=always` and `RestartSec=3`. Reconnecting does not restore interrupted upstream model sessions.

Verify `/v2/health` on the API host and `/api/v2/health` on the site separately. If only the local health check succeeds, inspect the tunnel service, remote socket permissions, and Nginx logs.
