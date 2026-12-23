<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../figs/lockup_compact_omni_v3_dark.png">
    <img src="../../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

# LightMem-Omni · Backend

<p>
  <a href="../../README.md">← Back to LightMem-Omni</a> &nbsp;·&nbsp;
  <a href="DEPLOYMENT.md">Deployment Guide</a> &nbsp;·&nbsp;
  <a href="../../deploy/DOCKER.md">Docker</a> &nbsp;·&nbsp;
  <a href="docs/online_stream_api_contract.md">API Contract</a>
</p>

The FastAPI service accepts video files, HTTP frames and audio, video chunks, and RTMP/WHIP streams. Workers build current (`M_cur`), short-term (`M_st`) and long-term (`M_lt`) memory. Answers include timestamps and supporting evidence.

## 🚀 Quick Start

### Docker (recommended)

Follow the [quick start](../../README.md#quick-start) from the repository root. The Docker template defaults to local text embeddings and Xfyun ASR. Change those settings before starting if you have no weights or Xfyun credentials. See the [Docker guide](../../deploy/DOCKER.md) for GPU retrieval, ASR, live ingest, and storage.

### From source

Use Linux, Python 3.10–3.12, `ffmpeg`, and `ffprobe`. Follow steps 1 and 2 of the [source guide](../../deploy/SOURCE.md) to configure `src/backend/.env` and start the API and workers. For a dedicated GPU server with WhisperX, see [DEPLOYMENT.md](DEPLOYMENT.md).

Check the API after startup. Look for `"status": "ok"` in the JSON response.

```bash
curl http://127.0.0.1:8000/ping
```

## 🧠 Online Memory Updates

For new clients, start with the [v2 session example](docs/platform_v2.md#minimal-request-flow). For the existing capture clients, use the [stream examples](#api-examples).

The [memory pipeline guide](docs/online_memory_upgrade.md) explains how the service ranks evidence, handles follow-up questions and publishes edits. Queries continue to read a consistent snapshot while a replacement is built.

| Setting | Default | Purpose |
| :--- | :--- | :--- |
| `EM2MEM_EMBED_INFLIGHT` | 3 | Maximum concurrent hosted embedding requests per model client (1–8). [Incremental indexing, merge and replay results](docs/streaming_index_delta.md) |
| `EM2MEM_BUILD_PROFILE` | realtime in the MST worker launcher | [Visual deltas and parallel stream construction](docs/realtime_deltas.md). Use full for model-based aggregation. |
| `EM2MEM_MST_REFINE_MAX_IMAGES` | `8` | Maximum image blocks per short-term refinement call. |
| `EM2MEM_TEMPORAL_PACKING` | 1 | Pair consecutive frames within one event when above the image limit. [Measurements and tradeoffs](docs/image_transport.md) |
| `EM2MEM_FRAME_STREAM_MAX_KEYFRAMES_PER_EVENT` | 16 with packing, 8 otherwise | Retained source captures. An explicit value takes precedence. |
| `EM2MEM_MST_SEMANTIC_ENABLED` | Enabled with the remote text-embedding backend | Enable or disable the additional short-term vector-retrieval path. |
| `EM2MEM_PROMPT_EVIDENCE_TOKENS` | `6000` | Soft evidence-text target; preserve selected event narratives before optional detail units. |
| `EM2MEM_LLM_EVENT_SELECTOR_ENABLED` | `1` | Set to `0` to bypass the query-time LLM event selector; the answer model remains enabled. |

## 🎞️ Historical Video APIs

Uploaded videos use the full-video preprocessing, memory-building, and retrieval
indexing pipeline. They become available for replay and questions after the
memory and indexes are ready; they do not become camera sessions.

| Action | Endpoint |
| :--- | :--- |
| Upload a video (up to 95 MiB) | `POST /video-uploads` |
| Poll upload/build progress | `GET /video-uploads/{upload_id}` |
| Resume a recoverable upload | `POST /video-uploads/{upload_id}/resume` |
| Read video binding and memory coverage | `GET /session/{session_id}/demo-media` |
| Play or seek the bound video | `GET /session/{session_id}/demo-video` |

Video responses support HTTP byte ranges and a media-version parameter. Saved
video questions use generated session memory independently of playback position;
live queries continue to respect their input cutoff. See the
[frontend workflow](../clients/web/README.md) for replay, upload,
memory navigation, and editing.

## 📂 Memory Import & Export

The `/memories/` web workspace can import a UTF-8 JSON or TXT file up to 10 MiB
and 1000 records. Each upload creates a new session; queries become available
after memory construction, retrieval indexing, and query initialization succeed.
Restarting the API recovers interrupted queued or processing imports.

| Action | Endpoint |
| :--- | :--- |
| Upload text memories | `POST /memory-imports` (multipart `file`, `format`, optional `title`) |
| Poll import progress | `GET /memory-imports/{task_id}` |
| Download one memory | `GET /session/{session_id}/memories/{memory_id}/export?format=json` |
| Download using only a memory ID | `GET /memories/{memory_id}/export?format=json` |

Exports read the currently published memory version and preserve full text and
structured record data. Exported JSON can be imported into a new session; media
files, local filesystem paths, and embeddings are not included. Untimed text is
marked as having no observed capture time. See the [format, readiness contract,
examples, and verification instructions](docs/memory_import_export.md).

## 🏗️ Architecture

```text
Input Sources
  |-- full video upload
  |-- chunk fallback stream
  |-- realtime frame/audio HTTP input
  |-- live media ingest (RTMP / WHIP)
        |
        v
Realtime Ingest Adapter
        |
        v
M_cur / M_st / rolling ASR
        |
        v
Refinement / Consolidation
        |
        v
Long-term Memory (M_lt)
        |
        v
Query Worker -> Answer + Evidence
```

| Worker | Role |
| :--- | :--- |
| `harnesses/em2mem_online/workers/worker.py` | Preprocessing and ASR. |
| `harnesses/em2mem_online/workers/stream_worker.py` | Chunk fallback stream processing. |
| `harnesses/em2mem_online/workers/live_ingest_worker.py` | Live media ingest pull for RTMP/WHIP sources. |
| `harnesses/em2mem_online/workers/asr_worker.py` | Standalone ASR tasks. |
| `harnesses/em2mem_online/workers/evidence_worker.py` | Evidence construction. |
| `harnesses/em2mem_online/workers/memory_worker.py` | Long-term memory build and update. |
| `harnesses/em2mem_online/workers/mst_refine_worker.py` | Short-term micro-event refinement. |
| `harnesses/em2mem_online/workers/mst_consolidation_worker.py` | Micro-event consolidation into `M_lt`. |
| `harnesses/em2mem_online/workers/visual_worker.py` | Visual embedding and indexing. |
| `harnesses/em2mem_online/workers/query_worker.py` | Asynchronous query execution. |

<div id="results"></div>

## 📊 Results

### End-to-end pipeline

Evaluated on a small, intentionally balanced set — 27 queries (nine per scenario) over five everyday-life videos, about 45.7 minutes of footage — driven from the phone and glasses-style clients. Retrieval, time to first token and end-to-end QA are reported as P50 / P90; retrieval is scored against the evidence that supports the answer.

**Retrieval accuracy**

| Scenario | R@1 | R@3 | R@5 | MRR |
| :--- | :---: | :---: | :---: | :---: |
| Object finding | 22.2 | 66.7 | 77.8 | 0.454 |
| Conversation recall | 44.4 | 55.6 | 55.6 | 0.481 |
| Life summarization | 88.9 | 100.0 | 100.0 | 0.944 |
| **Overall** | **51.9** | **74.1** | **77.8** | **0.627** |

**Latency** (P50 / P90)

| Stage | Phone P50 | Phone P90 | Glasses P50 | Glasses P90 |
| :--- | :---: | :---: | :---: | :---: |
| *Short-term memory QA* | | | | |
| Retrieval | 76 ms | 131 ms | 44 ms | 87 ms |
| Time to first token | 532 ms | 643 ms | 423 ms | 494 ms |
| Answer generation | 6.13 s | 10.11 s | 6.81 s | 9.14 s |
| **End-to-end** | **6.42 s** | **10.34 s** | **6.95 s** | **9.31 s** |
| *Long-term memory QA* | | | | |
| Retrieval | 2.99 s | 3.84 s | 3.06 s | 3.44 s |
| Time to first token | 4.64 s | 5.44 s | 4.74 s | 5.07 s |
| Answer generation | 5.78 s | 9.56 s | 4.37 s | 9.16 s |
| **End-to-end** | **10.57 s** | **13.93 s** | **8.61 s** | **13.60 s** |

Answer accuracy is 51.9% (LLM-judge) and 55.6% (human) overall — see the [research overview](../../research/README.md#results) for the per-scenario breakdown.

### Long-term memory engine — EM²Mem

The long-term memory tier (`M_lt`) is built by EM²Mem. Average accuracy (%) across three long-video and egocentric benchmarks, as reported in the EM²Mem paper:

| Method | EgoLifeQA | Ego-R1 Bench | Video-MME (L) |
| :--- | :---: | :---: | :---: |
| GPT-5 | 48.6 | 46.3 | 74.3 |
| HippoRAG | 59.6 | 56.0 | 52.1 |
| M3-Agent | 53.5 | 52.0 | 55.3 |
| Ego-R1 | 53.0 | 52.0 | 42.7 |
| WorldMM | 65.6 | 65.3 | 76.6 |
| **EM²Mem** | **66.0** | **67.7** | **76.8** |

Against the strongest baseline (WorldMM, reproduced under the same evaluation setting), EM²Mem also averages **98.21 s** per query versus 459.00 s (**4.67× faster**) and uses **63.7% fewer** total tokens.

See [per-category results](../../research/em2mem/README.md#reported-results) and [reproduction instructions](../../research/em2mem/README.md#reproduce-the-pipeline) for the research implementation.

## ⚙️ Configuration

All settings come from environment variables; the release ships placeholders in [`.env.example`](.env.example).

> [!NOTE]
> The two env files disagree on purpose: the source `.env.example` defaults to ASR backend `whisperx` (a local GPU model), while the Docker stack defaults to `xfyun` (a hosted WebAPI). Pick deliberately via `EM2MEM_STREAM_ASR_BACKEND` / `EM2MEM_AUDIO_ASR_BACKEND`.

<details>
<summary><b>API and pipeline</b></summary>

```bash
EM2MEM_API_HOST=127.0.0.1
EM2MEM_API_PORT=8000
EM2MEM_CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
EM2MEM_PIPELINE_MODE=mst
EM2MEM_AUTO_PREPROCESS=1
EM2MEM_AUTO_MEMORY=1
EM2MEM_AUTO_MST_CONSOLIDATION=1
EM2MEM_AUTO_VISUAL_EMBEDDING=1
```

</details>

<details>
<summary><b>Models and API credentials</b></summary>

```bash
OPENAI_API_KEY=your-api-key
OPENAI_BASE_URL=https://your-provider.example/v1
EM2MEM_MEMORY_MODEL=gpt-5.4
EM2MEM_QUERY_RESPOND_MODEL=gpt-5.4
EM2MEM_MST_REFINE_MODEL=gpt-5.4
EM2MEM_MST_EPISODIC_MODEL=gpt-5.4
```

</details>

<details>
<summary><b>ASR</b></summary>

`EM2MEM_STREAM_ASR_BACKEND` / `EM2MEM_AUDIO_ASR_BACKEND` select the backend — see the note under [Configuration](#-configuration).

```bash
EM2MEM_STREAM_ASR_BACKEND=whisperx      # or xfyun
EM2MEM_AUDIO_ASR_BACKEND=whisperx       # or xfyun
EM2MEM_AUDIO_ASR_WINDOW_MS=5000
EM2MEM_AUDIO_ASR_HOP_MS=5000
EM2MEM_WHISPERX_MODEL=medium
EM2MEM_WHISPERX_DEVICE=cuda
EM2MEM_WHISPERX_MODEL_DIR=/path/to/whisperx
# Xfyun WebAPI credentials (required when the backend is xfyun)
EM2MEM_XFYUN_APP_ID=
EM2MEM_XFYUN_API_KEY=
EM2MEM_XFYUN_API_SECRET=
```

</details>

<details>
<summary><b>Visual and text embeddings</b></summary>

```bash
EM2MEM_VISUAL_BACKEND=remote            # or vlm2vec / mock
EM2MEM_VLM2VEC_MODEL_PATH=/path/to/VLM2Vec-V2.0
EM2MEM_VLM2VEC_EMBED_URL=http://127.0.0.1:18091
EM2MEM_ALLOW_HF_DOWNLOAD=0
```

For caption-based retrieval without local weights, set these keys in `.env`. Use an embedding model served by your OpenAI-compatible endpoint.

```bash
EM2MEM_VISUAL_BACKEND=mock
EM2MEM_TEXT_EMBED_BACKEND=openai
EM2MEM_TEXT_EMBED_MODEL=text-embedding-3-small
```

</details>

<details>
<summary><b>Streaming limits</b></summary>

```bash
EM2MEM_FRAME_STREAM_MAX_BYTES=8388608
EM2MEM_AUDIO_CHUNK_MAX_BYTES=8388608
EM2MEM_FRAME_STREAM_TARGET_FPS=1
EM2MEM_STREAM_PROCESSING_CHUNK_SECONDS=5
EM2MEM_LIVE_RTMP_ENABLED=0
EM2MEM_WEBRTC_WHIP_ENABLED=0
```

</details>

## 🔌 API

[Multi-session capture](docs/multi_session_rokid_api_contract.md) · [Streaming answers](docs/ask_streaming_frontend_contract.md) · [Rokid day tracking](ROKID_SINGLE_SESSION_MIGRATION.md)

| Group | Endpoints |
| :--- | :--- |
| **Health** | `GET /ping`, `GET /runtime`, `GET /pipeline_runtime` |
| **Sessions** | `POST /stream/start`, `POST /rokid/stream/start`, `GET /stream/{session_id}/status`, `POST /stream/{session_id}/end` |
| **Capture** | `POST /stream/{session_id}/frame`, `POST /stream/{session_id}/audio_chunk`, `POST /stream/{session_id}/chunk` |
| **Live ingest** | `POST /stream/{session_id}/live/ingest/start`, `POST /stream/{session_id}/live/ingest/stop` |
| **Memory** | `GET /session/{session_id}/current`, `GET /session/{session_id}/short_term`, `PUT /session/{session_id}/memories/30sec`, `GET /session/{session_id}/memory-graph` |
| **Queries** | `POST /ask/{session_id}`, `POST /ask/{session_id}/stream`, `GET /query_task/{task_id}`, `GET /session/{session_id}/qa_history` |
| **Media** | `GET /session/{session_id}/file?path=...`, `GET /stream/{session_id}/preview`, `POST /upload_video` |

<a id="api-examples"></a>

<details>
<summary><b>curl examples</b></summary>

Start a stream:

```bash
curl -X POST http://127.0.0.1:8000/stream/start \
  -H 'Content-Type: application/json' \
  -d '{"input_mode":"frame_audio_stream"}'
```

Set `SESSION_ID` to the returned `session_id` and use your own image and audio paths. Send the first frame with index 0.

```bash
curl -X POST http://127.0.0.1:8000/stream/${SESSION_ID}/frame \
  -F frame_index=0 \
  -F frame=@/path/to/frame.jpg \
  -F client_ts_ms=1710000000000 \
  -F relative_ts_ms=0
```

Send one audio chunk:

```bash
curl -X POST http://127.0.0.1:8000/stream/${SESSION_ID}/audio_chunk \
  -F audio=@/path/to/audio.wav \
  -F audio_index=0 \
  -F client_ts_ms=1710000000000 \
  -F relative_ts_ms=0 \
  -F duration_ms=1000
```

Ask a question, then set `TASK_ID` to the returned `task_id` before polling.

```bash
curl -X POST http://127.0.0.1:8000/ask/${SESSION_ID} \
  -H 'Content-Type: application/json' \
  -d '{"question":"What is happening now?","memory_mode":"auto"}'

curl http://127.0.0.1:8000/query_task/${TASK_ID}
```

</details>

See the [stream API contract](docs/online_stream_api_contract.md) for accepted modes, frame and audio fields, timestamps and ASR windows. For glasses, start `POST /rokid/stream/start` with `input_mode=rokid_frame_audio` and use the returned upload URLs.

## 🧵 Scripts

| Script | Purpose |
| :--- | :--- |
| `scripts/start_api.sh` | Start the FastAPI server. |
| `scripts/start_online_all_workers.sh` | Start the default worker set. |
| `scripts/start_online_worker.sh` | Preprocessing/ASR worker. |
| `scripts/start_online_stream_worker.sh` | Chunk fallback stream worker. |
| `scripts/start_online_query_worker.sh` | Query worker. |
| `scripts/start_online_memory_worker.sh` | Long-term memory worker. |
| `scripts/start_online_visual_worker.sh` | Visual embedding worker. |
| `scripts/start_online_live_ingest_worker.sh` | Live ingest worker. |
| `scripts/start_online_mst_refine_worker.sh` | Micro-event refinement worker. |
| `scripts/start_online_mst_consolidation_worker.sh` | Micro-event consolidation worker. |
| `scripts/stop_server_and_workers.sh` | Restart the API and workers. Use `--no-start` to stop them or `--keep-api` to restart only workers. |
| `scripts/smoke_test_local_qwen35.py` | Smoke-test a local Qwen3.5 endpoint. |

Run multiple refinement workers with one command:

```bash
EM2MEM_MST_REFINE_WORKER_COUNT=4 scripts/start_online_all_workers.sh
```

## 🖥️ Local Models

See the source guide for [visual and text embeddings](../../deploy/SOURCE.md#visual-retrieval) and [local Qwen3.5-9B answers](../../deploy/SOURCE.md#local-qwen). The answer profile still uses external models for memory construction.

## 🧪 Tests

Run from `src/backend` with the virtual environment active. For timing data, see the [streaming answer benchmark](docs/streaming_answer_performance.md) and [session evaluation export](CHANGELOG_FOR_SERVER.md).

```bash
python -m pip install -e ".[dev]"
python -m pytest -q tests
```

## 📁 Layout

- `main.py` and `bootstrap.py` assemble the FastAPI application and the [platform](docs/platform_v2.md).
- `api/` handles HTTP, SSE and WebSocket endpoints. `api/em2mem/` preserves the original Web and Rokid protocol.
- `services/` manages sessions, interactions and memory access. `services/em2mem/` handles the original ingestion and question flows.
- `contracts/`, `registries/`, `ingress/` and `storage/` define shared types, discover extensions, validate input and persist data.
- `harnesses/em2mem_online/` contains preprocessing, streaming, memory, visual retrieval, query reasoning and workers.
- `harnesses/streamharness/` adapts the installed StreamHarness package. `harnesses/streamharness_auto/` adds optional simulated cockpit replay. `harnesses/api_stream/` houses native live API adapters, including Gemini Live.
- `runtime/online_sessions/` and `runtime/online_tasks/` contain media and queues by default. Set `LIGHTMEM_MEDIA_ROOT` for the API and all workers to use an existing sessions directory. The queue directory is its sibling.
- `src/em2mem/` — runtime memory, LLM, and embedding components used by the server.
- `src/HippoRAG/` — vendored runtime subset used by long-term retrieval.
- `scripts/`, `deploy/srs/srs.conf` — worker/server helpers and a minimal SRS config.

## 🔐 Security And Data

Keep `.env`, session data, task queues, logs and indexes out of version control. Protect shared deployments with access controls and [HTTPS](../clients/web/deploy/README.md#https-requirement).

## ⚠️ Limitations

- Model weights and provider credentials must be supplied separately.
- GPU packages depend on the CUDA, PyTorch, FAISS and WhisperX versions in your environment.
- Live streaming requires [SRS and network configuration](../../deploy/DOCKER.md#asr).

## 📄 Citation And License

If you use this backend in a paper or artifact, cite **LightMem-Omni**. The long-term memory tier (`M_lt`) is built by **EM²Mem** (accepted at **EMNLP 2026 Findings**), so cite it as well when you use that module.

```bibtex
@article{chen2026lightmemego,
  title={LightMem-Ego: Your AI Memory for Everyday Life},
  author={Chen, Yijun and Xiao, Boyi and Zhao, Yixian and Xia, Haoting and Xu, Buqiang and Fang, Jizhan and Li, Yanya and Zheng, Yaqi and Wang, Xuehai and Xue, Zirui and others},
  journal={arXiv preprint arXiv:2607.11487},
  year={2026}
}
```

```bibtex
@article{chen2026em2mem,
  title={EM$^{2}$Mem: Event-Centric Multimodal Memory for Large Language Models},
  author={Chen, Yijun and Zheng, Yaqi and Li, Yanya and Xiao, Boyi and Xu, Buqiang and Qiao, Shuofei and Fang, Jizhan and Deng, Xinle and Yao, Yunzhi and Wang, Xuehai and others},
  journal={arXiv preprint arXiv:2609.00551},
  year={2026}
}
```

Released under the repository [`LICENSE`](../../LICENSE).
