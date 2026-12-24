# Docker 部署

[返回首页](../README_zh.md) · [English](DOCKER.md) · **简体中文**

准备 Docker Engine 和 Compose v2 或更高版本。以下命令在仓库根目录运行。第一次上传视频可直接按[快速开始](../README_zh.md#quick-start)操作。

| 目标 | 本机 GPU | 配置入口 |
| --- | --- | --- |
| 无密钥试用内置样例 | 无需 | [Playground 模拟问答](../docs/memory_workspace_zh.md#playground) |
| 上传自己的视频提问 | 无需 | [视觉模型与文本向量 API](#configure) |
| 转写音频或语音提问 | 无需 | [讯飞转写](#asr) |
| 按画面相似度检索 | NVIDIA | [VLM2Vec 与 Qwen3 向量服务](#visual-retrieval) |
| 在本机生成回答 | NVIDIA | [源码部署 Qwen3.5-9B](SOURCE_zh.md#local-qwen) |

<a id="configure"></a>

## 1. 配置模型

首次部署时执行一次复制命令。根目录已有 `.env` 时，直接修改已有文件。

```bash
cp deploy/.env.example .env
```

模板默认加载本地文本向量模型，并调用讯飞转写。只用 API 试跑时，按[快速开始](../README_zh.md#quick-start)修改模型和三个语音开关，保留其他设置。四个视觉任务可以共用一个模型。文本向量请求复用 `OPENAI_BASE_URL` 和 `OPENAI_API_KEY`，因此同一接口需支持图片输入和 `/embeddings`。

<a id="bailian"></a>

### 阿里云百炼示例

以下以北京地域为例。将 `YOUR_WORKSPACE_ID` 和密钥换成同一业务空间的实际值。其他地域请使用[对应的兼容接口地址](https://help.aliyun.com/zh/model-studio/qwen-vl-compatible-with-openai)。修改已有字段，缺少的字段再补上。

```dotenv
OPENAI_BASE_URL=https://YOUR_WORKSPACE_ID.cn-beijing.maas.aliyuncs.com/compatible-mode/v1
OPENAI_API_KEY=your-dashscope-key
EM2MEM_MEMORY_MODEL=qwen3-vl-plus
EM2MEM_QUERY_RESPOND_MODEL=qwen3-vl-plus
EM2MEM_MST_REFINE_MODEL=qwen3-vl-plus
EM2MEM_MST_EPISODIC_MODEL=qwen3-vl-plus
EM2MEM_TEXT_EMBED_BACKEND=openai
EM2MEM_TEXT_EMBED_MODEL=text-embedding-v4
EM2MEM_TEXT_EMBED_BATCH_SIZE=10
EM2MEM_SKIP_ASR=1
EM2MEM_STREAM_ASR_ENABLED=0
EM2MEM_AUDIO_ASR_ENABLED=0
```

先确认业务空间已开通 [Qwen3-VL Plus](https://help.aliyun.com/zh/model-studio/qwen3-vl-plus) 和[文本向量模型](https://help.aliyun.com/zh/model-studio/embedding)。V4 单次最多接收 10 条文本。若所在地域提供 `text-embedding-v3`，也可在建索引前选用。建立索引与查询时应使用同一向量模型。

## 2. 启动与验证

```bash
docker compose up --build
```

1. 首次构建要下载镜像和依赖，可能需要几分钟。打开 [Web 代理健康检查](http://localhost:8080/api/ping)，看到 `"status": "ok"` 表示前后端已连通。模型调用还需单独验证。
2. 打开[视频回放页](http://localhost:8080/history-demo/)，上传不超过 95 MiB 的短片。等记忆和索引就绪后，问「视频开头发生了什么？」。
3. 视频处理可能比播放时长更久。一次[CPU 回放测试](../src/backend/docs/video_performance.md)中，31 秒的短片开启转写后，优化版构建耗时约 109 秒。这个数字不含上传、浏览器和排队时间，实际耗时取决于模型服务和配置。

修改 `.env` 后重新执行启动命令，使容器读取新配置。在另一个终端执行 `docker compose down` 可停止基础服务。关闭可选服务时带上启动时使用的 profile 和 Compose 文件。

<a id="troubleshooting"></a>

### 常见问题

| 现象 | 检查方法 |
| --- | --- |
| 网页打不开 | 对照[后端](http://localhost:8000/ping)和 [Web 代理](http://localhost:8080/api/ping)的响应，运行 `docker compose ps` 检查容器。 |
| 端口冲突 | 修改 `FRONTEND_PORT` 或 `BACKEND_PORT`。跨域直连后端时同步调整 `EM2MEM_CORS_ORIGINS`。 |
| 上传后进度不动 | 运行 `docker compose logs -f backend-api backend-workers`，并检查 `docker-data/logs/` 中的 `preprocess.log`、`refine.log`、`memory.log` 和 `query.log`。 |
| 文本向量请求失败 | 检查地址、模型名和单批条数。服务商不提供向量接口时，可改用[本地权重](#visual-retrieval)。 |
| 摄像头或麦克风不可用 | 手机使用 [HTTPS](../src/clients/web/deploy/README.md#https-requirement)。电脑可将 `ssh -L 8080:127.0.0.1:8080 user@server` 中的目标换成实际 SSH 地址，再打开[本地采集页](http://localhost:8080/#/collect)。 |

<a id="visual-retrieval"></a>

## 3. 本地向量与视觉检索

默认的 `EM2MEM_VISUAL_BACKEND=mock` 按画面描述和已有转写检索。只需本地文本向量时，下载下面第一个模型，在 `.env` 中设置以下字段，按第 2 节启动即可。

```dotenv
EM2MEM_VISUAL_BACKEND=mock
EM2MEM_TEXT_EMBED_BACKEND=local
EM2MEM_TEXT_EMBED_MODEL=/data/em2mem/models/Qwen3-Embedding-4B
```

如需帧级匹配，请下载两个模型。[GPU 镜像](../docker/model.Dockerfile)使用 CUDA 13.0.2。运行 `nvidia-smi` 核对[驱动版本为 R580 或更高](https://docs.nvidia.com/deploy/cuda-compatibility/latest/minor-version-compatibility.html)，并安装 NVIDIA Container Toolkit。两个模型同时运行建议至少 24 GB 显存。

<a id="weights"></a>

### 下载权重

以下命令在仓库根目录运行。若修改过 `MODEL_DIR`，请同步调整下载目录。容器只读挂载该目录。

```bash
python -m pip install -U huggingface_hub
hf download Qwen/Qwen3-Embedding-4B --local-dir docker-data/models/Qwen3-Embedding-4B
hf download VLM2Vec/VLM2Vec-V2.0 --local-dir docker-data/models/VLM2Vec-V2.0
```

下载较慢时，可在 Bash 中为单条命令指定 [`HF_ENDPOINT`](https://github.com/huggingface/huggingface_hub/blob/main/src/huggingface_hub/constants.py)。把示例域名换成你信任的、兼容 Hugging Face Hub 的镜像地址。设置仅对本次下载生效。

```bash
HF_ENDPOINT=https://mirror.example.org hf download Qwen/Qwen3-Embedding-4B --local-dir docker-data/models/Qwen3-Embedding-4B
```

### 启动两个 GPU 服务

在 `.env` 中修改以下字段。这里的 `remote` 表示 Worker 通过 Compose 网络访问独立容器。若已有向量服务，填入实际服务地址并省略 `models` profile。

```dotenv
EM2MEM_TEXT_EMBED_BACKEND=remote
EM2MEM_VISUAL_BACKEND=remote
EM2MEM_TEXT_EMBED_URL=http://text-embedding:18096
EM2MEM_VLM2VEC_EMBED_URL=http://vlm2vec:18091
```

```bash
docker compose --profile models up --build
```

默认由模型容器使用 GPU。若 Worker 也要访问 GPU，改用以下命令。

```bash
docker compose -f compose.yaml -f compose.gpu.yaml --profile models up --build
```

<a id="asr"></a>

## 4. 语音与直播

需要转写或语音提问时，在本地 `.env` 中填入[讯飞录音文件转写极速版（OST）](https://www.xfyun.cn/)凭据，保留模板中的 `xfyun` 后端设置。音频通过 HTTPS 发往讯飞。修改后重新执行启动命令。

```dotenv
EM2MEM_SKIP_ASR=0
EM2MEM_STREAM_ASR_ENABLED=1
EM2MEM_AUDIO_ASR_ENABLED=1
EM2MEM_XFYUN_APP_ID=your-app-id
EM2MEM_XFYUN_API_KEY=your-api-key
EM2MEM_XFYUN_API_SECRET=your-api-secret
```

<a id="live-ingest"></a>

仅 RTMP 或 WebRTC 推流需要 SRS。浏览器逐帧采集和默认眼镜客户端通过 HTTP 上传。

`live` 配置只额外启动 SRS。在 `.env` 中还需按协议开启 `EM2MEM_LIVE_RTMP_ENABLED=1` 或 `EM2MEM_WEBRTC_WHIP_ENABLED=1`，将对应的 `_DOMAIN` 设为推流端能访问的主机名。使用内置 SRS 时设置 `EM2MEM_LIVE_RTMP_INTERNAL_PULL_BASE=rtmp://srs/live`。完整字段见[后端模板](../src/backend/.env.example)。

```bash
docker compose --profile live up --build
```

## 5. 数据存储

`docker compose down` 会保留 `docker-data/`。按需备份 `sessions/`（媒体、记忆、索引）、`tasks/` 和 `tasks-aborted/`（队列）、`runtime/`（运行状态）、`logs/` 和 `models/`（本地权重）。请妥善保管 `.env`。共享部署需配置 HTTPS、访问控制、静态加密、录制授权与数据留存规则。远程推理会将输入发送给所选服务商。
