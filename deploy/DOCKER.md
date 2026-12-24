# Docker deployment

[Home](../README.md) · **English** · [简体中文](DOCKER_zh.md)

Install Docker Engine and Compose v2 or later. Run commands from the repository root. For a first video, follow the [quick start](../README.md#quick-start).

| Goal | Local GPU | Setup |
| --- | --- | --- |
| Try a built-in example without a key | No | [Playground with Mock VLM](../docs/memory_workspace.md#playground) |
| Ask about your own videos | No | [Vision and embedding APIs](#configure) |
| Transcribe audio or ask by voice | No | [Xfyun credentials](#asr) |
| Match frames by visual similarity | NVIDIA | [VLM2Vec and Qwen3 embeddings](#visual-retrieval) |
| Generate answers locally | NVIDIA | [Qwen3.5-9B from source](SOURCE.md#local-qwen) |

<a id="configure"></a>

## 1. Configure the models

On a fresh checkout, copy the template once. If you have a root `.env`, edit it in place.

```bash
cp deploy/.env.example .env
```

The template is preconfigured for an API-only trial (OpenAI-compatible text embeddings, `EM2MEM_MEMORY_PROVIDER=openai`, and speech recognition disabled). Fill in your endpoint, key, and model in `.env` following the [quick-start settings](../README.md#quick-start) and keep all unrelated settings. All vision and memory roles inherit `OPENAI_MODEL` unless you uncomment per-role overrides (`EM2MEM_*_MODEL`). The embedding client reuses `OPENAI_BASE_URL` and `OPENAI_API_KEY`, so the same provider must support image input and `/embeddings`.

<a id="bailian"></a>

### Alibaba Cloud Model Studio example

For Beijing, replace `YOUR_WORKSPACE_ID` and the key with values from the same workspace. For another region, use its [OpenAI-compatible URL](https://help.aliyun.com/zh/model-studio/qwen-vl-compatible-with-openai). Update matching keys and add any missing ones.

```dotenv
OPENAI_BASE_URL=https://YOUR_WORKSPACE_ID.cn-beijing.maas.aliyuncs.com/compatible-mode/v1
OPENAI_API_KEY=your-dashscope-key
OPENAI_MODEL=qwen3-vl-plus
EM2MEM_MEMORY_PROVIDER=openai
EM2MEM_TEXT_EMBED_BACKEND=openai
EM2MEM_TEXT_EMBED_MODEL=text-embedding-v4
EM2MEM_TEXT_EMBED_BATCH_SIZE=10
EM2MEM_SKIP_ASR=1
EM2MEM_STREAM_ASR_ENABLED=0
EM2MEM_AUDIO_ASR_ENABLED=0
```

Check access to [Qwen3-VL Plus](https://help.aliyun.com/zh/model-studio/qwen3-vl-plus) and [text embeddings](https://help.aliyun.com/zh/model-studio/embedding) in your workspace. V4 accepts up to 10 texts per request. If your region offers `text-embedding-v3`, you can choose it before building the index. Keep the same embedding model for indexing and queries.

## 2. Start and verify

```bash
docker compose up --build
```

1. The first build downloads images and dependencies and may take several minutes. Check [API health through the web proxy](http://localhost:8080/api/ping) for `"status": "ok"`. This checks connectivity only.
2. Open [Video replay](http://localhost:8080/history-demo/) and upload a short clip up to 95 MiB. Wait for the memory and retrieval index to finish, then ask what happened at the start.
3. Allow time for model requests. In a [CPU replay benchmark](../src/backend/docs/video_performance.md), a 31-second clip took about 109 seconds to build with transcription enabled. The benchmark excluded upload, browser, and queue time. Your provider and settings affect timing.

After editing `.env`, rerun the startup command to recreate affected containers. Stop the stack with `docker compose down` from another terminal. Use the same profiles and Compose files when stopping optional services.

<a id="troubleshooting"></a>

### Troubleshooting

| Symptom | What to check |
| --- | --- |
| Web page fails | Compare the [backend](http://localhost:8000/ping) and [web proxy](http://localhost:8080/api/ping). Check container state with `docker compose ps`. |
| Port in use | Change `FRONTEND_PORT` or `BACKEND_PORT`. For direct cross-origin requests, update `EM2MEM_CORS_ORIGINS`. |
| Upload stalls | Run `docker compose logs -f backend-api backend-workers`. Check `preprocess.log`, `refine.log`, `memory.log`, and `query.log` under `docker-data/logs/`. |
| Embedding errors | Check the URL, model, and batch limit. If the provider lacks embeddings, use [local weights](#visual-retrieval). |
| Camera or mic blocked | On phones use [HTTPS](../src/clients/web/deploy/README.md#https-requirement). On desktops, run `ssh -L 8080:127.0.0.1:8080 user@server` with your SSH destination and open [local capture](http://localhost:8080/#/collect). |

<a id="visual-retrieval"></a>

## 3. Local embeddings and visual retrieval

The default `EM2MEM_VISUAL_BACKEND=mock` retrieves by captions and available transcripts. For local text embeddings only, download the first model and set the following keys in `.env`. Use the normal startup command in step 2.

```dotenv
EM2MEM_VISUAL_BACKEND=mock
EM2MEM_TEXT_EMBED_BACKEND=local
EM2MEM_TEXT_EMBED_MODEL=/data/em2mem/models/Qwen3-Embedding-4B
```

For frame matching, download both models. The [GPU image](../docker/model.Dockerfile) uses CUDA 13.0.2. Check `nvidia-smi` for a [driver in the R580 family or newer](https://docs.nvidia.com/deploy/cuda-compatibility/latest/minor-version-compatibility.html) and install NVIDIA Container Toolkit. We recommend at least 24 GB of VRAM for the two services together.

<a id="weights"></a>

### Download weights

Run from the repo root using the default `MODEL_DIR`. If you changed it, adjust the two destination paths. The containers mount this directory read-only.

```bash
python -m pip install -U huggingface_hub
hf download Qwen/Qwen3-Embedding-4B --local-dir docker-data/models/Qwen3-Embedding-4B
hf download VLM2Vec/VLM2Vec-V2.0 --local-dir docker-data/models/VLM2Vec-V2.0
```

If direct downloads are slow, prefix either command with [`HF_ENDPOINT`](https://github.com/huggingface/huggingface_hub/blob/main/src/huggingface_hub/constants.py) in Bash. Replace the example domain with a trusted Hub-compatible mirror. The override applies to this command only.

```bash
HF_ENDPOINT=https://mirror.example.org hf download Qwen/Qwen3-Embedding-4B --local-dir docker-data/models/Qwen3-Embedding-4B
```

### Start both GPU services

Set these keys in `.env`. Here `remote` means the workers contact separate containers on the Compose network. To use existing servers instead, supply their URLs and omit the `models` profile.

```dotenv
EM2MEM_TEXT_EMBED_BACKEND=remote
EM2MEM_VISUAL_BACKEND=remote
EM2MEM_TEXT_EMBED_URL=http://text-embedding:18096
EM2MEM_VLM2VEC_EMBED_URL=http://vlm2vec:18091
```

```bash
docker compose --profile models up --build
```

The workers normally use CPU. Only add the override if they also need access to the GPU.

```bash
docker compose -f compose.yaml -f compose.gpu.yaml --profile models up --build
```

<a id="asr"></a>

## 4. Speech and live streaming

For transcription and voice questions, fill in your [Xfyun OST](https://www.xfyun.cn/) credentials in the local `.env` and enable speech. Keep the template’s `xfyun` backend settings. Audio is sent to Xfyun over HTTPS. Recreate the containers after editing.

```dotenv
EM2MEM_SKIP_ASR=0
EM2MEM_STREAM_ASR_ENABLED=1
EM2MEM_AUDIO_ASR_ENABLED=1
EM2MEM_XFYUN_APP_ID=your-app-id
EM2MEM_XFYUN_API_KEY=your-api-key
EM2MEM_XFYUN_API_SECRET=your-api-secret
```

<a id="live-ingest"></a>

Only RTMP or WebRTC ingest needs SRS. Browser frame uploads and the standard Rokid app use HTTP.

The `live` profile adds SRS. In `.env` also enable `EM2MEM_LIVE_RTMP_ENABLED=1` or `EM2MEM_WEBRTC_WHIP_ENABLED=1`. Set the corresponding `_DOMAIN` to a host reachable by the sender. For the bundled SRS set `EM2MEM_LIVE_RTMP_INTERNAL_PULL_BASE=rtmp://srs/live`. See [live settings](../src/backend/.env.example).

```bash
docker compose --profile live up --build
```

## 5. Data storage

`docker compose down` leaves `docker-data/` intact. Back up `sessions/` (media, memories, indexes), `tasks/` and `tasks-aborted/` (queues), `runtime/` (state), `logs/`, and any local weights in `models/` as needed. Keep `.env` private. For shared deployments configure HTTPS, access control, encryption at rest, recording consent, and retention rules. Remote inference sends inputs to the configured provider.
