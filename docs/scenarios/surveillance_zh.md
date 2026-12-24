<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../figs/lockup_compact_omni_v3_dark.png">
    <img src="../../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

<p align="center">
  <a href="../../README_zh.md">← 返回 LightMem-Omni</a> &nbsp;·&nbsp;
  <a href="../../README_zh.md#quick-start">快速开始</a> &nbsp;·&nbsp;
  <a href="surveillance.md"><b>English</b></a> &nbsp;·&nbsp; <b>简体中文</b>
</p>

# 📹 场景指南：监控摄像头与安防回溯

将固定机位的持续视频流或历史监控录像沉淀为可检索、以事件为中心的多模态长期记忆（`M_cur → M_st → M_lt`），无需人工拉进度条即可通过自然语言快速定位事件并查看带时间戳的原始画面证据。

---

## 核心能力

| 场景能力 | 示例问题 |
| :--- | :--- |
| **访客与快递回溯** | “今天下午有没有快递员在门口放包裹？大概几点？” |
| **车辆与目标追踪** | “那辆白色面包车什么时候进的装卸区，停留了多久？” |
| **分时段活动摘要** | “总结一下晚上 18:00 到 21:00 之间进入实验室的人员活动。” |
| **规律与异常发现** | “每天早上门口通常会出现哪些规律性活动？” |

---

## 场景演示

> [!NOTE]
> 监控摄像头场景的完整演示视频与摄像头接入专项教程正在准备中，完成后将在此补充。

---

## 当前可体验的方式

### 方式 1 — 上传监控录像片段（Video Replay）

将监控录像切片直接上传到 `/history-demo/`，自动构建 30 秒情景事件、长期记忆图谱与带时间戳的视觉证据。

- 详细操作见 [上传视频与回放教程](../video_replay_zh.md)。

### 方式 2 — 实时推流接入（基于 SRS 的 RTMP / WHIP）

仓库的 `compose.yaml` 已内置可选的 **SRS** 实时流接入配置（`live` profile），支持将 RTMP / WHIP 视频流实时接入在线记忆构建流水线：

1. 启动包含实时流服务的容器栈（详见 [Docker 实时流配置](../../deploy/DOCKER_zh.md#live-ingest)）：
   ```bash
   docker compose --profile live up --build
   ```
2. 通过 FFmpeg / OBS 或摄像头推流网关将视频推流至 SRS 的 RTMP / WHIP 入口，并按 [在线流式 API 契约](../../src/backend/docs/online_stream_api_contract.md) 绑定会话开始实时记忆构建与问答。

---

## 相关文档

- [上传视频与回放教程](../video_replay_zh.md)
- [记忆工作台与图谱管理](../memory_workspace_zh.md)
- [Docker 实时流与完整部署指南](../../deploy/DOCKER_zh.md)
- [在线流式 API 契约](../../src/backend/docs/online_stream_api_contract.md)
