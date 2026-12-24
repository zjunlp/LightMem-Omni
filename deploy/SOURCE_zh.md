# 从源码运行 LightMem-Omni

[返回首页](../README_zh.md) · [English](SOURCE.md) · **简体中文**

启动脚本适用于 Linux x86_64。请准备 Python 3.10–3.12（推荐 3.11）、FFmpeg（含 `ffprobe`）、Node.js 20+ 和 npm。Windows 可使用 WSL2，或参考 [Docker 指南](DOCKER_zh.md)。

## 1. 安装后端

在仓库根目录执行以下命令。若系统默认 Python 为 3.13 或以上，请用 `python3.11` 创建虚拟环境。

```bash
cd src/backend
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
test -f .env || cp .env.example .env
```

源码模板默认启用 WhisperX 和视觉检索。先用 CPU 试跑时，在 `src/backend/.env` 修改或补充以下字段，保留其他配置。将地址、密钥和模型名替换成自己的。接口须同时支持视觉输入和 `/v1/embeddings`，远程服务会收到视频帧和文本。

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

启动脚本用 Bash 读取 `.env`。请替换模板中所有带尖括号的占位符。首次本地试跑可将管理令牌留空，已有令牌请保留。

使用[阿里云百炼](DOCKER_zh.md#bailian)时，将示例中的地址、密钥、模型名和向量配置填入 `src/backend/.env`，保留上方其他源码设置。

## 2. 启动 API 和后台进程

```bash
bash scripts/start_api.sh
bash scripts/start_online_all_workers.sh
python -m scripts.monitor_online_pipeline --watch
```

检查进程状态是否为 `status=ready, pid=True, last_error=-`。日志位于 `src/backend/logs/`。按 Ctrl+C 退出监控，服务会继续运行。需要停止服务时，在 `src/backend` 运行 `bash scripts/stop_server_and_workers.sh --no-start`。

不带 `--no-start` 时，该脚本会在停止后自动重启服务。独立的模型服务不受此命令影响。

## 3. 启动网页

另开一个终端，从仓库根目录运行以下命令。

```bash
cd src/clients/web
npm ci
npm run dev
```

打开 Vite 打印的地址（默认 [localhost:5173](http://localhost:5173)），进入[视频回放页](http://localhost:5173/history-demo/)上传短片，等待索引完成后提问。

- Vite 默认把 `/api` 转发到 `http://127.0.0.1:8000`。如需更换端口，在后端 `.env` 修改 `EM2MEM_API_PORT`，重启后端，并用 `LIGHTMEM_BACKEND_URL=http://127.0.0.1:8001 npm run dev` 启动前端，端口按实际值填写。
- 如需绕过代理，在 `src/clients/web/.env.local` 设置 `VITE_API_BASE_URL=http://127.0.0.1:8000`，并确保后端 `EM2MEM_CORS_ORIGINS` 包含前端地址。

<a id="visual-retrieval"></a>

## 可选 · GPU 视觉检索与本地文本向量

运行 `nvidia-smi`，按 PyTorch 使用的 CUDA 版本核对[驱动兼容性](https://docs.nvidia.com/deploy/cuda-compatibility/latest/minor-version-compatibility.html)。在 `src/backend` 中执行以下命令。下载较慢时可参考[镜像设置](DOCKER_zh.md#weights)，保留下方的 `models/` 路径。

```bash
source .venv/bin/activate
python -m pip install -e ".[gpu]"
hf download Qwen/Qwen3-Embedding-4B --local-dir models/Qwen3-Embedding-4B
hf download VLM2Vec/VLM2Vec-V2.0 --local-dir models/VLM2Vec-V2.0
```

在 `src/backend/.env` 修改以下字段，保留模板中的 `127.0.0.1` 服务地址。

```dotenv
EM2MEM_VISUAL_BACKEND=remote
EM2MEM_VLM2VEC_MODEL_PATH=models/VLM2Vec-V2.0
EM2MEM_TEXT_EMBED_BACKEND=remote
EM2MEM_TEXT_EMBED_MODEL=models/Qwen3-Embedding-4B
```

启动脚本默认将不同进程分配到 GPU 0–3。按空闲卡号设置 `EM2MEM_VLM2VEC_DEVICE`（例如 `cuda:0`），并核对下列变量。单卡机器可将它们都设为 `0`。

```dotenv
EM2MEM_ASR_CUDA_VISIBLE_DEVICES=0
EM2MEM_STREAM_ASR_CUDA_VISIBLE_DEVICES=0
EM2MEM_TEXT_EMBED_CUDA_VISIBLE_DEVICES=0
EM2MEM_QUERY_CUDA_VISIBLE_DEVICES=0
```

停止服务后重新执行第 2 步。脚本会随后台进程启动 `vlm2vec_embedding` 和 `qwen3_embedding`。

<a id="local-qwen"></a>

## 可选 · 用本地 Qwen3.5-9B 生成回答

`local-qwen35` 仅在本地生成回答。记忆构建、精炼和检索仍依赖远程 API。保留 `OPENAI_API_KEY` 和 `OPENAI_BASE_URL`，将 `EM2MEM_EXTERNAL_OPENAI_MODEL` 留空或填入远程视觉模型名。

[切换脚本](../src/backend/scripts/llm_profile.sh)会把 `OPENAI_BASE_URL` 指向本地 vLLM。如果第 1 步用了 `openai` 文本向量，请先改用[独立向量服务](#visual-retrieval)或本地权重。

默认 vLLM 配置建议独占一张至少 24 GB 显存的 NVIDIA GPU。以下脚本在 `src/backend` 创建 `.venv_vllm`，并从 ModelScope 下载模型。

```bash
bash scripts/setup_local_qwen35_env.sh
bash scripts/download_local_qwen35_model.sh
```

在 `src/backend/.env` 中设置 `EM2MEM_LOCAL_LLM_MODEL_PATH=models/Qwen3.5-9B`，将 `EM2MEM_LOCAL_LLM_CUDA_VISIBLE_DEVICES` 从默认的 `2` 改为可用卡号。与视觉检索共用一张卡时，调低 `EM2MEM_LOCAL_LLM_GPU_MEMORY_UTILIZATION`，预留足够显存。

保持第 2 步的 API 运行，切换配置，重启后台进程并验证。

```bash
bash scripts/select_llm_profile.sh local-qwen35
bash scripts/stop_server_and_workers.sh --keep-api
bash scripts/local_qwen35_health.sh
.venv/bin/python scripts/smoke_test_local_qwen35.py
```

<a id="pitfalls"></a>

## 常见部署坑与排查

| 现象 / 常见坑 | 原因与解决方法 |
| --- | --- |
| **Python 3.13+ 安装依赖失败** | 后端依赖仅支持 **Python 3.10–3.12**（推荐 3.11）。请显式使用 `python3.11 -m venv .venv` 创建虚拟环境。 |
| **Windows 直接跑 `.sh` 脚本报错** | 启动脚本面向 Linux x86_64 Bash。Windows 环境下请使用 **WSL2**，或直接采用 [Docker 快速开始](../README_zh.md#quick-start)。 |
| **上传视频立即失败 / 无法抽帧** | 确认 `ffmpeg` 和 `ffprobe` 已在 `PATH` 中，或在 `src/backend/.env` 中显式配置 `EM2MEM_FFMPEG_BIN` 与 `EM2MEM_FFPROBE_BIN`。 |
| **启动时 `.env` 解析报错** | 启动脚本通过 Bash `source` 读取 `.env`。务必替换所有带尖括号的占位符（`<...>`），避免未加引号的空格/特殊字符；首次本地试跑将 `EM2MEM_RUNTIME_ADMIN_TOKEN=` 留空。 |
| **向量接口报错 / 批大小超限** | `openai` 向量后端会复用 `OPENAI_BASE_URL` 和 `OPENAI_API_KEY`，因此同一服务商须同时支持视觉输入与 `/v1/embeddings`。使用阿里云百炼 `text-embedding-v4` 时，需设置 `EM2MEM_TEXT_EMBED_BATCH_SIZE=10`。 |
| **开启 `local-qwen35` 后向量检索失效** | `scripts/llm_profile.sh` 会将 `OPENAI_BASE_URL` 重定向到本地 vLLM，而 vLLM 不提供 `/v1/embeddings`。启用前请先切换为[本地/独立向量服务](#visual-retrieval)。 |
| **运行 `stop_server_and_workers.sh` 后服务又起来了** | 该脚本不带参数时默认“停止并重启”。仅停止服务必须加 `--no-start`。 |
| **显存不足（OOM）或 GPU 卡号无效** | 默认模板假设存在 0–3 号多卡（如 `EM2MEM_LOCAL_LLM_CUDA_VISIBLE_DEVICES=2`）。单卡机器请将 `EM2MEM_VLM2VEC_DEVICE=cuda:0` 及所有 `*_CUDA_VISIBLE_DEVICES=0`；与 vLLM 共卡时调低 `EM2MEM_LOCAL_LLM_GPU_MEMORY_UTILIZATION`。 |
| **上传卡住或提问一直无回复** | 在 `src/backend` 运行 `python -m scripts.monitor_online_pipeline --watch`，并查看 `src/backend/logs/` 下的 `preprocess.log`、`refine.log`、`memory.log`、`query.log`。 |
| **跨域（CORS）报错或前端连错端口** | Vite 默认将 `/api` 代理到 `http://127.0.0.1:8000`，改端口时通过 `LIGHTMEM_BACKEND_URL` 指定。若使用 `VITE_API_BASE_URL` 直连，需将前端地址加入后端 `EM2MEM_CORS_ORIGINS` 并重启 API。 |
| **浏览器无法打开摄像头或麦克风** | 浏览器仅在 `localhost` 或 **HTTPS** 下开放 `getUserMedia`。手机访问需配置 [HTTPS 反向代理](../src/clients/web/deploy/README.md#https-requirement)；远程桌面开发可用 `ssh -L 5173:127.0.0.1:5173 user@server` 转发后打开 `http://localhost:5173/#/collect`。 |

[后端配置](../src/backend/README.md) · [GPU 部署](../src/backend/DEPLOYMENT.md) · [前端指南](../src/clients/web/README.md) · [视频回放教程](../docs/video_replay_zh.md)
