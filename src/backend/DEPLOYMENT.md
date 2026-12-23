# Deployment Guide

This guide describes how to deploy the Em2Mem Online Server on a new GPU server with internet access. It assumes the API server, workers, model caches, and optional SRS live media service run on the same machine, so no relay or SSH tunnel is required.

## Target Layout

```text
src/backend/
  .venv/             general API, query, memory, visual, and live ingest runtime
  .venv_whisperx/    ASR/preprocess runtime with WhisperX and CUDA packages
  .env               local secrets and deployment configuration
  runtime/online_sessions/   generated runtime sessions, ignored by git
  runtime/online_tasks/      generated task queues, ignored by git
  logs/              worker logs, ignored by git
  models/            optional local model cache, ignored by git
```

Use `.venv` for most services. Use `.venv_whisperx` for `harnesses/em2mem_online/workers/worker.py`, because WhisperX, PyTorch, CUDA, and audio alignment packages often need a separate dependency set. `scripts/start_online_worker.sh` automatically activates `.venv_whisperx` when it exists.

## System Requirements

- Linux server with an NVIDIA GPU and working CUDA driver.
- Python 3.10–3.12. Python 3.11 is recommended for the general server environment.
- `ffmpeg` and `ffprobe` on `PATH`, or explicit `EM2MEM_FFMPEG_BIN` and `EM2MEM_FFPROBE_BIN`.
- Docker if you want to run the bundled SRS live media helper.
- Outbound internet access for Python packages, Hugging Face model downloads, and OpenAI-compatible APIs.
- OpenAI-compatible API key and base URL, or another configured LLM backend supported by the code.

On Debian or Ubuntu, install the system packages below. The following steps assume `python3.11` and its venv module are installed. Adjust the interpreter name to match your installation.

```bash
sudo apt-get update
sudo apt-get install -y python3 python3-venv python3-dev build-essential ffmpeg git curl unzip
```

## Working directory

From a [LightMem-Omni checkout](../../README.md#quick-start), run the remaining commands in the backend directory. If using a standalone backend archive, start in its directory containing `pyproject.toml` and `scripts/`.

```bash
cd src/backend
```

## Create `.venv`

The `.venv` environment runs the API, query worker, memory worker, visual worker, stream worker, and live ingest worker.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
python -m pip install -e .
```

If you use a custom CUDA wheel index, set `PYTORCH_INDEX_URL` to the index compatible with your driver before running this command.

```bash
python -m pip install torch torchvision --index-url "$PYTORCH_INDEX_URL"
```

If you want all optional GPU packages in this environment:

```bash
python -m pip install -e ".[gpu]"
```

## Create `.venv_whisperx`

The `.venv_whisperx` environment runs `harnesses/em2mem_online/workers/worker.py`, including video preprocessing, chunk ASR, realtime audio ASR, WhisperX, partial transcript storage, and transcript backfill.

```bash
python3.11 -m venv .venv_whisperx
source .venv_whisperx/bin/activate
python -m pip install --upgrade pip setuptools wheel
python -m pip install -e ".[asr,gpu]"
deactivate
source .venv/bin/activate
```

If WhisperX or PyTorch needs a specific CUDA wheel, install that wheel first, then reinstall WhisperX. Keep `.venv_whisperx` separate from `.venv` when ASR dependencies conflict with query or visual dependencies.

## Configure `.env`

Create a local `.env` from the template:

```bash
test -f .env || cp .env.example .env
```

Replace the template placeholders, including the optional admin token. The launch scripts source `.env` in Bash. Keep any existing token or leave it empty for local testing. Set the four vision model names to models your provider serves. For text embeddings, follow the [source guide](../../deploy/SOURCE.md#visual-retrieval) or set `EM2MEM_TEXT_EMBED_BACKEND=openai` and `EM2MEM_TEXT_EMBED_MODEL` to your provider’s embedding model.

```bash
EM2MEM_API_HOST=0.0.0.0
EM2MEM_API_PORT=8000
EM2MEM_CORS_ORIGINS=http://localhost:5173,https://your-frontend.example.com

OPENAI_API_KEY=your-api-key
OPENAI_BASE_URL=https://your-provider.example/v1
EM2MEM_RUNTIME_ADMIN_TOKEN=

EM2MEM_FFMPEG_BIN=ffmpeg
EM2MEM_FFPROBE_BIN=ffprobe

EM2MEM_ALLOW_HF_DOWNLOAD=1
TRANSFORMERS_OFFLINE=0
HF_HUB_OFFLINE=0
HF_DATASETS_OFFLINE=0
HF_HOME=/data/em2mem/hf

EM2MEM_WHISPERX_MODEL=medium
EM2MEM_WHISPERX_DEVICE=cuda
EM2MEM_WHISPERX_COMPUTE_TYPE=float16
EM2MEM_WHISPERX_MODEL_DIR=/data/em2mem/models/whisperx
EM2MEM_WHISPERX_ALIGN_MODEL_DIR=/data/em2mem/models/whisperx/alignment

EM2MEM_VLM2VEC_MODEL_PATH=/data/em2mem/models/VLM2Vec-V2.0
EM2MEM_VISUAL_BACKEND=vlm2vec
EM2MEM_VLM2VEC_DEVICE=cuda
EM2MEM_VLM2VEC_DTYPE=float16
```

Do not commit `.env`. Keep API keys, tokens, local model paths, and hostnames in `.env` or a deployment secret manager.

## Live Media Without Relay

When SRS and the workers run on the same server, leave the worker pull override empty:

```bash
EM2MEM_LIVE_PULL_BASE_URL=
```

Use direct local/internal pull URLs instead:

```bash
EM2MEM_LIVE_RTMP_ENABLED=1
EM2MEM_WEBRTC_WHIP_ENABLED=1
EM2MEM_LIVE_RTMP_SCHEME=rtmp
EM2MEM_LIVE_RTMP_DOMAIN=your-domain.example.com
EM2MEM_LIVE_RTMP_PUBLIC_PORT=1935
EM2MEM_LIVE_RTMP_INTERNAL_PULL_BASE=rtmp://127.0.0.1:1935/live

EM2MEM_WEBRTC_WHIP_SCHEME=http
EM2MEM_WEBRTC_WHIP_DOMAIN=your-domain.example.com
EM2MEM_WEBRTC_WHIP_PUBLIC_PORT=1985
EM2MEM_WEBRTC_WHIP_PATH=/rtc/v1/whip/
EM2MEM_WEBRTC_WHIP_APP=live
```

If API, SRS, and workers are split across machines later, set `EM2MEM_LIVE_PULL_BASE_URL` only for the worker machine. For the single-server deployment described here, it should stay empty.

## Local Qwen3.5-9B LLM

Follow [the local Qwen3.5 setup](../../deploy/SOURCE.md#local-qwen) after starting the API. The default deployment uses GPU 2, a 16K context window, two active sequences and up to nine images per prompt. The backend sends at most three images per evidence segment.

Return to the remote endpoint configured in `.env`:

```bash
scripts/select_llm_profile.sh remote
scripts/stop_server_and_workers.sh --keep-api
```

## Rolling Audio ASR Defaults

Realtime live audio remains sliced into short ingest chunks, but ASR tasks are scheduled on stable 5 second windows:

```bash
EM2MEM_LIVE_INGEST_AUDIO_SEGMENT_MS=1500
EM2MEM_AUDIO_ASR_ENABLED=1
EM2MEM_AUDIO_ASR_BACKEND=whisperx
EM2MEM_AUDIO_ASR_WINDOW_MS=5000
EM2MEM_AUDIO_ASR_HOP_MS=5000
EM2MEM_AUDIO_ASR_MIN_WINDOW_MS=4500
EM2MEM_AUDIO_ASR_FLUSH_MIN_MS=2000
EM2MEM_AUDIO_ASR_MAX_WINDOW_MS=7000
EM2MEM_AUDIO_ASR_MAX_PENDING_WINDOWS=3
```

On live ingest stop, remaining buffered audio of at least `EM2MEM_AUDIO_ASR_FLUSH_MIN_MS` is queued as a final flush ASR window. Shorter tails are recorded as dropped tail duration in stream status.

## Start SRS

For a local SRS test deployment:

```bash
source .venv/bin/activate
scripts/start_srs_docker.sh
```

Open or proxy these ports as needed:

- `1935/tcp`: RTMP publish and pull.
- `1985/tcp`: SRS HTTP API and WHIP endpoint in the bundled helper.
- `8080/tcp`: SRS HTTP server, if enabled.
- `8000/tcp` for the EM²Mem API and `8000/udp` for SRS WebRTC media.

Production deployments should add TLS, authentication, reverse proxy rules, and firewall policy outside this repository.

## Start The API And Workers

From `src/backend`, start the API and worker group once. The launcher includes preprocessing and activates `.venv_whisperx` for that worker when available.

```bash
source .venv/bin/activate
scripts/start_api.sh
scripts/start_online_all_workers.sh
```

To change the number of refinement workers, set `EM2MEM_MST_REFINE_WORKER_COUNT` in `.env` before startup. For individual processes see the [worker scripts](README.md#-scripts). To stop without restarting, run `scripts/stop_server_and_workers.sh --no-start`.

## Smoke Tests

Health and stream creation:

```bash
curl http://127.0.0.1:8000/ping
curl -X POST http://127.0.0.1:8000/stream/start \
  -H 'Content-Type: application/json' \
  -d '{"input_mode":"frame_audio_stream"}'
```

Upload [a frame or audio chunk](README.md#api-examples) first. Set `SESSION_ID` to the returned `session_id`, submit a question, then set `TASK_ID` to the returned task ID before polling.

```bash
curl -X POST http://127.0.0.1:8000/ask/${SESSION_ID} \
  -H 'Content-Type: application/json' \
  -d '{"question":"What is happening now?","memory_mode":"auto"}'
curl http://127.0.0.1:8000/query_task/${TASK_ID}
```

Audit live audio ASR windows without triggering ASR:

```bash
python scripts/audit_live_audio_asr_windows.py --session-id "$SESSION_ID" --json
```

Monitor the pipeline:

```bash
python -m scripts.monitor_online_pipeline --watch
```

## Generated Data

The following are generated at runtime and intentionally excluded from the release zip:

- `runtime/online_sessions/`
- `runtime/online_tasks/`
- `runtime/`
- `logs/`
- model weights and Hugging Face caches
- generated media, FAISS indexes, pickle caches, checkpoints, and uploads

Back up these directories separately if you need to preserve sessions or memory indexes.
