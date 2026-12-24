# Run LightMem-Omni from source

[Back to the project](../README.md) · **English** · [简体中文](SOURCE_zh.md)

The startup scripts target Linux x86_64. Install Python 3.10–3.12 (3.11 recommended), FFmpeg including `ffprobe`, Node.js 20+, and npm. On Windows, use WSL2 or follow the [Docker guide](DOCKER.md).

## 1. Install the backend

Start in the repository root. If your default Python is 3.13 or later, use `python3.11` to create the virtual environment.

```bash
cd src/backend
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
test -f .env || cp .env.example .env
```

The source template enables WhisperX and visual retrieval. For a CPU trial, edit or add these keys in `src/backend/.env` and keep the other settings. Supply your endpoint, key, and models. The endpoint must support both vision and `/v1/embeddings`. Remote services receive video frames and text.

```dotenv
OPENAI_BASE_URL=https://your-provider.example/v1
OPENAI_API_KEY=your-api-key
EM2MEM_MEMORY_MODEL=gpt-4o-mini
EM2MEM_QUERY_RESPOND_MODEL=gpt-4o-mini
EM2MEM_MST_REFINE_MODEL=gpt-4o-mini
EM2MEM_MST_EPISODIC_MODEL=gpt-4o-mini
EM2MEM_TEXT_EMBED_BACKEND=openai
EM2MEM_TEXT_EMBED_MODEL=text-embedding-3-small
EM2MEM_SKIP_ASR=1
EM2MEM_STREAM_ASR_ENABLED=0
EM2MEM_AUDIO_ASR_ENABLED=0
EM2MEM_VISUAL_BACKEND=mock
EM2MEM_STREAM_ASR_BACKEND=xfyun
EM2MEM_AUDIO_ASR_BACKEND=xfyun
EM2MEM_WHISPERX_PRELOAD=0
EM2MEM_RUNTIME_ADMIN_TOKEN=
```

The launchers read `.env` with Bash. Replace all angle-bracket placeholders. Leave the admin token empty for a first local run or keep your existing token.

For [Alibaba Cloud Model Studio](DOCKER.md#bailian), copy the provider, model and embedding settings into `src/backend/.env`. Keep the other source settings above.

## 2. Start the API and workers

```bash
bash scripts/start_api.sh
bash scripts/start_online_all_workers.sh
python -m scripts.monitor_online_pipeline --watch
```

Look for `status=ready, pid=True, last_error=-` and check logs under `src/backend/logs/`. Ctrl+C exits the monitor. The services keep running until you run `bash scripts/stop_server_and_workers.sh --no-start` in `src/backend`.

Without `--no-start`, the script restarts services after stopping them. Separate model servers keep running.

## 3. Start the web UI

Open a new terminal at the repository root.

```bash
cd src/clients/web
npm ci
npm run dev
```

Open the URL printed by Vite (default [localhost:5173](http://localhost:5173)). Upload a clip on the [replay page](http://localhost:5173/history-demo/) and ask a question once indexing finishes.

- Vite proxies `/api` to `http://127.0.0.1:8000`. To change ports, edit `EM2MEM_API_PORT` in the backend `.env`, restart the backend, and use `LIGHTMEM_BACKEND_URL=http://127.0.0.1:8001 npm run dev` with the matching port.
- For direct requests, set `VITE_API_BASE_URL=http://127.0.0.1:8000` in `src/clients/web/.env.local` and include the frontend origin in the backend’s `EM2MEM_CORS_ORIGINS`.

<a id="visual-retrieval"></a>

## Optional GPU visual retrieval and local text embeddings

Run `nvidia-smi` and check [driver compatibility](https://docs.nvidia.com/deploy/cuda-compatibility/latest/minor-version-compatibility.html) with your PyTorch CUDA build. Run these commands in `src/backend`. For slow downloads see [mirror settings](DOCKER.md#weights), keeping the `models/` paths below.

```bash
source .venv/bin/activate
python -m pip install -e ".[gpu]"
hf download Qwen/Qwen3-Embedding-4B --local-dir models/Qwen3-Embedding-4B
hf download VLM2Vec/VLM2Vec-V2.0 --local-dir models/VLM2Vec-V2.0
```

Update `src/backend/.env` and keep the template’s `127.0.0.1` service URLs.

```dotenv
EM2MEM_VISUAL_BACKEND=remote
EM2MEM_VLM2VEC_MODEL_PATH=models/VLM2Vec-V2.0
EM2MEM_TEXT_EMBED_BACKEND=remote
EM2MEM_TEXT_EMBED_MODEL=models/Qwen3-Embedding-4B
```

The launcher distributes workers over GPUs 0–3. Set `EM2MEM_VLM2VEC_DEVICE` to an available device such as `cuda:0` and check the following assignments. Use `0` for all four on a single GPU.

```dotenv
EM2MEM_ASR_CUDA_VISIBLE_DEVICES=0
EM2MEM_STREAM_ASR_CUDA_VISIBLE_DEVICES=0
EM2MEM_TEXT_EMBED_CUDA_VISIBLE_DEVICES=0
EM2MEM_QUERY_CUDA_VISIBLE_DEVICES=0
```

Stop the services and repeat step 2. The launcher starts `vlm2vec_embedding` and `qwen3_embedding` alongside the workers.

<a id="local-qwen"></a>

## Optional answer generation with local Qwen3.5-9B

The `local-qwen35` profile runs answer generation locally. Memory construction, refinement, and retrieval still use the remote API. Keep `OPENAI_API_KEY` and `OPENAI_BASE_URL`. Leave `EM2MEM_EXTERNAL_OPENAI_MODEL` blank or set it to your remote vision model.

The [profile script](../src/backend/scripts/llm_profile.sh) redirects `OPENAI_BASE_URL` to local vLLM. If you used `openai` embeddings in step 1, first switch to [a separate embedding service](#visual-retrieval) or local weights.

For the default vLLM settings, use a dedicated NVIDIA GPU with at least 24 GB of VRAM. In `src/backend`, create `.venv_vllm` and download the model from ModelScope.

```bash
bash scripts/setup_local_qwen35_env.sh
bash scripts/download_local_qwen35_model.sh
```

Set `EM2MEM_LOCAL_LLM_MODEL_PATH=models/Qwen3.5-9B` in `src/backend/.env` and change `EM2MEM_LOCAL_LLM_CUDA_VISIBLE_DEVICES` from `2` to an available GPU ID. If sharing a GPU with retrieval, reduce `EM2MEM_LOCAL_LLM_GPU_MEMORY_UTILIZATION` to leave enough VRAM.

Keep the API from step 2 running, switch profiles, restart the workers, and verify the model.

```bash
bash scripts/select_llm_profile.sh local-qwen35
bash scripts/stop_server_and_workers.sh --keep-api
bash scripts/local_qwen35_health.sh
.venv/bin/python scripts/smoke_test_local_qwen35.py
```

<a id="pitfalls"></a>

## Common pitfalls & troubleshooting

| Symptom / Pitfall | Cause & Fix |
| --- | --- |
| **Python 3.13+ install errors** | Dependencies target **Python 3.10–3.12** (3.11 recommended). Create the venv explicitly with `python3.11 -m venv .venv`. |
| **Running startup `.sh` scripts on Windows** | The shell scripts assume Linux x86_64 Bash. On Windows, run inside **WSL2** or use the [Docker quick start](../README.md#quick-start). |
| **Video upload fails immediately** | Ensure both `ffmpeg` and `ffprobe` are on `PATH`, or set `EM2MEM_FFMPEG_BIN` and `EM2MEM_FFPROBE_BIN` explicitly in `src/backend/.env`. |
| **`.env` parse errors on launch** | Launchers source `.env` with Bash. Replace all angle-bracket placeholders (`<...>`), avoid unquoted spaces/special characters, and keep `EM2MEM_RUNTIME_ADMIN_TOKEN=` empty for a local trial. |
| **Embedding errors / batch limit exceeded** | The `openai` embedding backend reuses `OPENAI_BASE_URL` and `OPENAI_API_KEY`, so your provider must support both vision and `/v1/embeddings`. For Alibaba Cloud Model Studio `text-embedding-v4`, set `EM2MEM_TEXT_EMBED_BATCH_SIZE=10`. |
| **Embeddings break after enabling `local-qwen35`** | `scripts/llm_profile.sh` redirects `OPENAI_BASE_URL` to local vLLM, which does not serve `/v1/embeddings`. Switch to [local/remote embeddings](#visual-retrieval) before enabling `local-qwen35`. |
| **`stop_server_and_workers.sh` restarts services** | Running `bash scripts/stop_server_and_workers.sh` without flags stops and **restarts** all processes. Pass `--no-start` to stop only. |
| **GPU OOM or invalid CUDA device ID** | Default scripts spread workers across GPUs 0–3 (`EM2MEM_LOCAL_LLM_CUDA_VISIBLE_DEVICES=2`, etc.). On a single-GPU host, set `EM2MEM_VLM2VEC_DEVICE=cuda:0` and all `*_CUDA_VISIBLE_DEVICES=0`; if sharing VRAM with vLLM, lower `EM2MEM_LOCAL_LLM_GPU_MEMORY_UTILIZATION`. |
| **Workers stay stuck / answers never return** | Run `python -m scripts.monitor_online_pipeline --watch` in `src/backend` and inspect `src/backend/logs/` (`preprocess.log`, `refine.log`, `memory.log`, `query.log`). |
| **CORS errors or frontend hits wrong port** | Vite proxies `/api` to `http://127.0.0.1:8000` by default; override with `LIGHTMEM_BACKEND_URL`. If using `VITE_API_BASE_URL` directly, add the frontend origin to `EM2MEM_CORS_ORIGINS` and restart the API. |
| **Camera or microphone blocked in browser** | Browsers only allow `getUserMedia` on `localhost` or over **HTTPS**. On a phone, serve via [HTTPS reverse proxy](../src/clients/web/deploy/README.md#https-requirement); on a remote desktop, forward locally with `ssh -L 5173:127.0.0.1:5173 user@server` and open `http://localhost:5173/#/collect`. |

[Backend configuration](../src/backend/README.md) · [GPU deployment](../src/backend/DEPLOYMENT.md) · [Web UI](../src/clients/web/README.md) · [Video Replay](../docs/video_replay.md)
