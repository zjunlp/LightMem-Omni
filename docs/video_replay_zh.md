<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../figs/lockup_compact_omni_v3_dark.png">
    <img src="../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

<p align="center">
  <a href="../README_zh.md">← 返回 LightMem-Omni</a> &nbsp;·&nbsp;
  <a href="../README_zh.md#quick-start">快速开始</a> &nbsp;·&nbsp;
  <a href="video_replay.md"><b>English</b></a> &nbsp;·&nbsp; <b>简体中文</b>
</p>

# 🎞️ 上传视频与回放教程（Video Replay）

上传任意录好的本地视频，即可自动构建完整的三层多模态记忆（`M_cur → M_st → M_lt`）与情景/语义图谱，并在网页端边回放视频边提问、核对带时间戳的视觉证据。

> [!NOTE]
> 上传视频需要同时运行后端 API 与后台 Worker。请先按 [Docker 快速开始](../README_zh.md#quick-start) 或 [源码部署指南](../deploy/SOURCE_zh.md) 启动服务。

---

## 1. 打开视频回放页

- **Docker 部署：** 打开 <http://localhost:8080/history-demo/>
- **源码启动（Vite）：** 打开 <http://localhost:5173/history-demo/>

开始前可先访问 <http://localhost:8080/api/ping>（Docker）或 <http://127.0.0.1:8000/ping>（源码），确认返回 `{"status": "ok"}`。

---

## 2. 上传本地视频

1. 在 `/history-demo/` 页面点击 **上传视频（Upload video）**，选择一个本地视频文件。
2. **支持格式：** `MP4`、`MOV`、`M4V`、`WebM`、`MKV`、`AVI`。
3. **文件大小限制：** 单个文件不超过 **95 MiB**。
4. **建议时长：** 至少 **30 秒以上**（推荐 1–3 分钟），以便至少闭合一个 30 秒情景窗口，完整生成长期记忆（`M_lt`）和记忆图谱。

---

## 3. 等待记忆与索引构建

上传后，后台 Worker 会异步执行以下阶段：

1. **全视频预处理** — 抽帧采样（如已开启 ASR，则会同步转写音频）
2. **多尺度记忆构建** — 30 秒短期事件精炼（`M_st`）与长期记忆整合（`M_lt`）
3. **检索索引与预热** — 构建文本（及可选视觉）向量索引并预热查询引擎

> [!TIP]
> 上传任务回执会保存在浏览器本地；等待期间刷新页面不会丢失进度，重新打开会自动继续轮询构建状态。

---

## 4. 回放视频并提问

会话状态变为 **就绪（ready）** 后：

1. **选择该会话**，加载对应的视频播放器与问答区。
2. **自由播放、暂停或拖动进度条**，回放进度与历史问答都会保留。
3. **输入问题提问**（例如：“视频开头发生了什么？”、“塑料瓶放在哪里了？”）。
4. **核对证据** — 查看回答中附带的时间戳、事件描述和关键帧缩略图，并直接跳回原视频对应时间点核验。

> [!IMPORTANT]
> **当前播放进度条不会限制检索范围。** 提问默认检索整段视频已构建好的全部记忆；如果想限定某个时间段，直接在问题里说明时间范围即可。

---

## 5. 查看与编辑记忆图谱

- 点击页面中的会话记忆入口（跳转到 `/memories/?memory_session=<session-id>`），即可浏览该视频生成的 **情景图谱**（按时间轴展开事件与实体）和 **语义图谱**（稳定事实与习惯）。
- 展开任意 30 秒事件可核对关键帧与转写、导出单条 JSON 记录，或开启管理员模式编辑描述并支持版本回滚。详见 [记忆工作台指南](memory_workspace_zh.md)。

---

## 常见问题排查

- **上传一直排队或卡住：** 检查后台 Worker 是否正常运行（Docker 运行 `docker compose logs -f backend-api backend-workers`；源码部署运行 `python -m scripts.monitor_online_pipeline --watch` 并查看 `src/backend/logs/`）。
- **视频里说的话没有被检索到：** 最小快速开始默认关闭语音识别（`EM2MEM_SKIP_ASR=1`）。如需转写人声，请参考 [Docker 语音识别配置](../deploy/DOCKER_zh.md#asr) 或 [源码部署指南](../deploy/SOURCE_zh.md)。
- **构建较慢或向量报错：** 构建过程会调用配置的视觉模型与 Embedding 接口，排查方式见 [Docker 故障排查](../deploy/DOCKER_zh.md#troubleshooting) 或 [源码常见坑排查](../deploy/SOURCE_zh.md#pitfalls)。

---

[记忆工作台](memory_workspace_zh.md) · [Docker 指南](../deploy/DOCKER_zh.md) · [源码指南](../deploy/SOURCE_zh.md) · [Web 前端](../src/clients/web/README.md)
