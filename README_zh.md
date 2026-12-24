<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/hero_lockup_omni_v3_dark.png">
    <img src="./figs/hero_lockup_omni_v3.png" width="100%" alt="LightMem-Omni：面向日常生活的 AI 记忆系统">
  </picture>
</div>

<p align="center">
  <b>为一切“能看能听”的设备与智能体打造的开源、可自托管多模态记忆系统——从智能眼镜、桌面智能体到更多场景。</b>
</p>

<p align="center">
  <a href="https://arxiv.org/abs/2607.11487"><img src="https://img.shields.io/badge/arXiv-2607.11487-b31b1b?logo=arxiv&logoColor=white" alt="arXiv"></a>
  <img src="https://img.shields.io/badge/AAAI%202027%20Demo-Accepted-1f6feb" alt="AAAI 2027 Demo">
  <a href="https://huggingface.co/papers/2607.11487"><img src="https://img.shields.io/badge/HuggingFace-Paper-yellow?logo=huggingface&logoColor=white" alt="Hugging Face Paper"></a>
  <a href="https://arxiv.org/abs/2609.00551"><img src="https://img.shields.io/badge/EM%C2%B2Mem-2609.00551-b31b1b?logo=arxiv&logoColor=white" alt="EM²Mem paper"></a>
  <img src="https://img.shields.io/badge/EMNLP%202026%20Findings-Accepted-blueviolet" alt="EMNLP 2026 Findings">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License: MIT"></a>
</p>

<p align="center">
  <a href="#documentation"><b>📚 文档导航</b></a> &nbsp;·&nbsp;
  <a href="#scenarios"><b>🌍 应用场景</b></a> &nbsp;·&nbsp;
  <a href="#demo"><b>🎬 效果演示</b></a> &nbsp;·&nbsp;
  <a href="#quick-start"><b>🚀 快速开始</b></a> &nbsp;·&nbsp;
  <a href="research/README_zh.md"><b>🔬 科研与结果</b></a>
</p>

<p align="center">
  <a href="README.md"><b>English</b></a> &nbsp;·&nbsp; <b>简体中文</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10--3.12-3776AB?logo=python&logoColor=white" alt="Python 3.10-3.12">
  <img src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/React%2019-61DAFB?logo=react&logoColor=black" alt="React 19">
  <img src="https://img.shields.io/badge/Vite-646CFF?logo=vite&logoColor=white" alt="Vite">
  <img src="https://img.shields.io/badge/Android-3DDC84?logo=android&logoColor=white" alt="Android">
  <img src="https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/MCP-Server-6E56CF" alt="MCP Server">
</p>

<p align="center">
  <b>LightMem-Omni</b> 由 <b>LightMem-Ego</b> 升级演进而来，隶属于 ZJUNLP <a href="https://github.com/zjunlp/LightMem">LightMem</a> 系列，底层长期记忆（<code>M_lt</code>）由 <a href="https://arxiv.org/abs/2609.00551"><b>EM²Mem</b></a>（EMNLP 2026 Findings）驱动。
</p>

---

<a id="documentation"></a>

## 📚 文档与文件导航

按需直达各独立文档：

| 主题 | 独立指南 | 内容说明 |
| :--- | :--- | :--- |
| **快速开始与部署** | [Docker 一键启动](#quick-start) · [Docker 完整指南](deploy/DOCKER_zh.md) · [源码部署与避坑指南](deploy/SOURCE_zh.md) | 最简 Docker 启动、源码部署全流程、GPU 视觉检索、ASR、本地 Qwen3.5 及常见坑排查 |
| **视频回放与记忆管理** | [上传视频与回放教程](docs/video_replay_zh.md) · [记忆工作台](docs/memory_workspace_zh.md) · [导入导出格式](src/backend/docs/memory_import_export.md) | 上传视频构建记忆与回放提问、浏览情景/语义图谱、版本化编辑与回滚、JSON/TXT 迁移 |
| **应用场景指南** | [Rokid AI 眼镜](docs/scenarios/glasses_zh.md) · [桌面智能体（CUA / MCP）](docs/scenarios/cua_zh.md) · [智能汽车与座舱](docs/scenarios/automotive_zh.md) · [监控摄像头](docs/scenarios/surveillance_zh.md) | 各场景演示、接入方式、客户端使用与集成教程 |
| **科研与实验复现** | [科研概览与结果](research/README_zh.md) · [EM²Mem](research/em2mem/README.md) · [StreamHarness](research/streamharness/README.md) | 系统架构设计、实验指标、对比分析与基准复现 |
| **开发者文档** | [平台与 Harness](src/backend/docs/platform_v2_zh.md) · [后端文档](src/backend/README.md) · [Web 前端](src/clients/web/README.md) · [MCP Server](src/mcp/README_zh.md) · [协议规范](src/protocols/README.md) | 统一 v2 会话 API、可插拔 Harness、前后端配置、MCP 工具与协议 Schema |

<div id="repository-layout"></div>

<details>
<summary><b>📦 仓库目录导航</b></summary>

| 路径 | 内容说明 | 文档 |
| :--- | :--- | :--- |
| [`docs/`](docs/) | 功能与各场景独立指南（视频回放、记忆工作台、眼镜、CUA、汽车、监控） | [视频回放](docs/video_replay_zh.md) · [记忆工作台](docs/memory_workspace_zh.md) · [场景目录](docs/scenarios/) |
| [`deploy/`](deploy/)、[`compose.yaml`](compose.yaml) | Docker Compose 编排、`.env` 模板、Docker 与源码部署指南 | [DOCKER_zh.md](deploy/DOCKER_zh.md) · [SOURCE_zh.md](deploy/SOURCE_zh.md) |
| [`src/backend/`](src/backend/) | 模块化 FastAPI 平台服务与 EM²Mem Online Workers | [README](src/backend/README.md) · [平台指南](src/backend/docs/platform_v2_zh.md) |
| [`src/clients/web/`](src/clients/web/) | Web 平台前端（首页、Playground、Memory Studio、Scenarios、Devices、视频回放、图谱） | [README](src/clients/web/README.md) |
| [`src/clients/glasses/rokid/`](src/clients/glasses/rokid/) | Rokid AI 眼镜 Android 应用（Kotlin、Jetpack Compose、CameraX） | [README](src/clients/glasses/rokid/README.md) |
| [`src/mcp/`](src/mcp/) | CUA MCP Server（`lightmem_mcp`）、`DesktopCaptureBridge`、客户端配置与跨任务示例 | [README](src/mcp/README_zh.md) |
| [`src/protocols/`](src/protocols/) | 跨端统一的观测、会话与事件 JSON Schema 协议 | [README](src/protocols/README.md) |
| [`configs/`](configs/) | 声明式模型、Harness、设备与 Profile 注册配置 | [`default_models.yaml`](configs/models/default_models.yaml) |
| [`research/`](research/) | 科研概览、实验结果、EM²Mem 离线基准及 StreamHarness 复现 | [概览](research/README_zh.md) · [EM²Mem](research/em2mem/README.md) |

</details>

---

<div id="why"></div>
<div id="scenarios"></div>

## 🎯 能干啥 & 应用场景（Why LightMem-Omni）

纯文本记忆系统只知道你输入过的文字，实时助手只看到当前画面，而视频系统只能事后检索。**LightMem-Omni** 将持续的多模态输入（视频、音频、桌面操作与传感器上下文）沉淀为跨端、可追溯的结构化记忆：

- **三层记忆架构（`M_cur → M_st → M_lt`）** — 融合滚动更新的*当前上下文*、*短期 30 秒微事件*，以及整合后的*长期情景与语义图谱*（稳定事实、习惯与偏好）。
- **统一多模态时间轴与可核验证据** — 多会话内视频帧、语音转写与元数据共享同一时间轴，回答附带时间戳与原始画面证据，随时回溯核对。
- **白盒可视、可编辑的记忆工作台** — 在网页端直观浏览情景与语义图谱，支持人工纠错编辑、版本回滚以及 JSON/TXT 记忆导入导出（详见[记忆工作台](docs/memory_workspace_zh.md)）。
- **一套可插拔平台，兼顾多场景与科研** — 将输入源、Agent Harness 与底座模型解耦：既能用同一套后端服务眼镜、桌面智能体、车载与监控等多类场景，也方便研究者直接接入新记忆算法或复现对比，无需重写采集与 UI。
- **隐私优先、可自托管** — 媒体与记忆均保存在本地目录，支持按需将向量、视觉检索、语音识别与问答模型全部本地化。逐系统对比见[对比其他系统](research/README_zh.md#comparison)。

### 应用场景与示例问题

| 应用场景 | 可以问什么（示例） | 使用的记忆层 | 独立场景文档 |
| :--- | :--- | :--- | :--- |
| **👓 智能眼镜与手机** | “我的工牌放哪儿了？” · “医生看完报告后说了什么？” · “今天下午我都做了什么？” | 当前 + 短期 + 长期 | [Rokid AI 眼镜指南](docs/scenarios/glasses_zh.md) |
| **🔌 桌面智能体（CUA）** | “上次任务把季度报表存哪儿了？” · “用户平时偏好什么导出设置？” · “调出上次报错弹窗截图。” | 跨任务情景 + 语义 + 截图证据 | [CUA 场景指南](docs/scenarios/cua_zh.md) · [MCP 文档](src/mcp/README_zh.md) |
| **📹 监控摄像头** | “今天下午快递员把包裹放门口了吗？” · “总结晚上 6 点以后进入实验室的人员活动。” | 短期 + 长期 + 带时间戳关键帧 | [监控场景指南](docs/scenarios/surveillance_zh.md) |
| **🚗 智能汽车与座舱** | “乘客上车时把双肩包放哪儿了？” · “我平时早高峰通勤偏好什么空调温度和歌单？” | 多路摄像头上下文 + 长期习惯语义 | [汽车场景指南](docs/scenarios/automotive_zh.md) |
| **🎞️ 视频录像回放与实时问答** | “我现在正看着什么？” · “这段视频开头发生了什么？” | 当前 + 整段视频情景与语义记忆 | [视频回放教程](docs/video_replay_zh.md) · [记忆工作台](docs/memory_workspace_zh.md) |

---

<div id="demo"></div>

## 🎬 效果演示

### 智能眼镜实时记忆演示

在日常生活中直接向眼镜提问，即可获得基于你实际所见、所闻的回答；不方便说话时，也可以在网页端加入同一个实时会话打字提问。

<p align="center">
  <a href="https://www.bilibili.com/video/BV1oANw62EA3/"><img src="./figs/demo_v2.gif" width="85%" alt="眼镜录制；用户询问塑料瓶放在哪里；回答附带时间戳证据"></a>
</p>

<div align="center">
  <a href="https://www.bilibili.com/video/BV1oANw62EA3/"><picture><source media="(prefers-color-scheme: dark)" srcset="./figs/demo_caption_v3_dark.png"><img src="./figs/demo_caption_v3.png" width="81%" alt="在眼镜上提问，在 HUD 上获取基于记忆的回答——观看完整演示。"></picture></a>
</div>

<p align="center">
  <a href="https://www.youtube.com/watch?v=BZuIxn00xlc"><picture><source media="(prefers-color-scheme: dark)" srcset="./figs/watch_youtube_dark.png"><img src="./figs/watch_youtube.png" height="34" alt="在 YouTube 上观看完整演示"></picture></a>
  &nbsp;&nbsp;<a href="https://www.bilibili.com/video/BV1oANw62EA3/"><picture><source media="(prefers-color-scheme: dark)" srcset="./figs/watch_bilibili_dark.png"><img src="./figs/watch_bilibili.png" height="34" alt="在 Bilibili 上观看完整演示"></picture></a>
</p>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/feature_strip_v2_dark.png">
    <img src="./figs/feature_strip_v2.png" width="100%" alt="支持眼镜与手机；可自托管；带时间戳证据；三层记忆">
  </picture>
</div>

<p align="center">
  更多场景演示与界面截图：<a href="docs/scenarios/glasses_zh.md"><b>智能眼镜</b></a> · <a href="docs/scenarios/cua_zh.md"><b>CUA（即将上线）</b></a> · <a href="docs/scenarios/automotive_zh.md"><b>智能汽车（即将上线）</b></a> · <a href="docs/scenarios/surveillance_zh.md"><b>监控摄像头（即将上线）</b></a> · <a href="docs/memory_workspace_zh.md"><b>记忆工作台</b></a>
</p>

<h5 align="center">⭐ 如果 LightMem-Omni 对你有帮助，欢迎点一个 Star 让更多人发现它。</h5>

---

<a id="quick-start"></a>
<a id="docker"></a>

## 🚀 快速开始（Docker 一键启动）

使用 **Docker Compose v2+** 和一个同时支持**视觉模型**与**文本向量**（`/v1/embeddings`）的 OpenAI 兼容接口，即可跑通最基本的前后端服务（无需眼镜、GPU 或语音识别）。

### 1. 克隆仓库并复制配置

```bash
git clone https://github.com/zjunlp/LightMem-Omni.git
cd LightMem-Omni
cp deploy/.env.example .env
```

### 2. 配置模型接口

在 `.env` 中修改以下几项，填入你的接口地址、密钥和模型名，其余保持默认：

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
```

### 3. 一键启动前后端

```bash
docker compose up --build
```

启动完成后，打开网页前端 **<http://localhost:8080>**，并可访问 **<http://localhost:8080/api/ping>** 检查后端健康状态（应返回 `{"status": "ok"}`）。

**下一步（独立文档）：**
- **上传视频体验回放与问答：** [上传视频与回放教程](docs/video_replay_zh.md)
- **浏览记忆图谱与 Playground：** [记忆工作台指南](docs/memory_workspace_zh.md)
- **从源码启动或查看常见部署坑：** [源码部署与避坑指南](deploy/SOURCE_zh.md)
- **启用 GPU 视觉检索、语音识别（ASR）、实时推流或阿里云百炼配置：** [Docker 完整指南](deploy/DOCKER_zh.md)

---

<div id="news"></div>

## 📢 最新动态

- **[2026-12]** 🔌 **CUA MCP Server** — 为桌面操作智能体新增跨任务、视觉可核验的长期记忆能力。详见 [CUA 场景指南](docs/scenarios/cua_zh.md) 与 [MCP 文档](src/mcp/README_zh.md)。
- **[2026-12]** 🧩 **模块化平台重构** — 重构为可插拔多 Harness 研究平台并推出全新 Web **Playground**。详见 [平台指南](src/backend/docs/platform_v2_zh.md)。
- **[2026-11]** 🎉🎉🎉 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://arxiv.org/abs/2607.11487) 被 **AAAI 2027 Demo** 录用！
- **[2026-11]** 🖥️ Web 工作台新增**已保存视频回放与上传**、独立**记忆浏览器**、管理员门控**编辑与回滚**及 JSON/TXT **导入导出**。详见 [视频回放教程](docs/video_replay_zh.md) 与 [记忆工作台](docs/memory_workspace_zh.md)。
- **[2026-09]** ✨ 后端与 Web UI 新增**多会话**支持、在线记忆**编辑**与流式回答。
- **[2026-08]** 🎉🎉🎉 后端长期记忆引擎 [**EM²Mem: Event-Centric Multimodal Memory for Large Language Models**](https://arxiv.org/abs/2609.00551) 被 **EMNLP 2026 Findings** 录用！
- **[2026-07]** 📄 [**LightMem-Ego**](https://arxiv.org/abs/2607.11487) 发布于 arXiv，并发布 **v1.0.0**（含 [Docker](deploy/DOCKER_zh.md) 与 [Rokid AI 眼镜](docs/scenarios/glasses_zh.md)）。
- **[2026-05]** 🎉 [**LightMem-Ego**](https://github.com/zjunlp/LightMem-Omni) 正式开源。

---

<div id="citation"></div>

## 📄 引用

如果 LightMem-Omni 对你有帮助，请引用我们的论文：

```bibtex
@article{chen2026lightmemego,
  title={LightMem-Ego: Your AI Memory for Everyday Life},
  author={Chen, Yijun and Xiao, Boyi and Zhao, Yixian and Xia, Haoting and Xu, Buqiang and Fang, Jizhan and Li, Yanya and Zheng, Yaqi and Wang, Xuehai and Xue, Zirui and others},
  journal={arXiv preprint arXiv:2607.11487},
  year={2026}
}
```

后端的长期记忆层（`M_lt`）由 **EM²Mem** 构建，该论文已被 **EMNLP 2026 Findings** 录用。使用该模块时请一并引用：

```bibtex
@article{chen2026em2mem,
  title={EM$^{2}$Mem: Event-Centric Multimodal Memory for Large Language Models},
  author={Chen, Yijun and Zheng, Yaqi and Li, Yanya and Xiao, Boyi and Xu, Buqiang and Qiao, Shuofei and Fang, Jizhan and Deng, Xinle and Yao, Yunzhi and Wang, Xuehai and others},
  journal={arXiv preprint arXiv:2609.00551},
  year={2026}
}
```

---

<div id="related-works"></div>

## 🔗 相关项目

本仓库隶属于 ZJUNLP **LightMem** 系列，专注于解决长周期 LLM 智能体中的上下文膨胀、Token 消耗过高与缓存利用率低下问题：

- [LightMem](https://github.com/zjunlp/LightMem) — 面向 LLM 与 AI 智能体的轻量高效记忆管理框架
- [LightRSI](https://github.com/zjunlp/LightRSI) — 面向长程 LLM 智能体递归自我改进的模块化框架
- [EM²Mem](https://arxiv.org/abs/2609.00551) **（EMNLP 2026 Findings）** — 面向长视频问答的以事件为中心的多模态记忆，也是本系统的长期记忆引擎（[代码概览](https://github.com/zjunlp/LightMem/blob/main/EM2Mem.md)）

---

<div id="acknowledgements"></div>

## 🙏 致谢

LightMem-Omni 受益于记忆增强智能体、第一视角多模态理解与可穿戴 AI 助手领域的诸多研究工作。感谢所有参与系统研发与协作的贡献者。

---

<div id="license"></div>

## ⚖️ 许可证

本项目基于 [MIT License](LICENSE) 开源。

---

<div id="privacy"></div>

## 🔐 隐私说明

LightMem-Omni 会处理摄像头画面、麦克风音频、转写文本以及生成的记忆数据。本项目面向研究与演示发布；如需用于生产环境，请自行补充 HTTPS、访问控制、静态加密、数据留存/删除策略与明确的用户知情同意。运行时媒体与记忆数据仅写入本地被 Git 忽略的目录。

---

<div id="star-history"></div>

## ⭐ Star History

<p align="center">
  <a href="https://github.com/zjunlp/LightMem-Omni"><img src="https://img.shields.io/github/stars/zjunlp/LightMem-Omni?style=social" alt="GitHub Stars"></a>
</p>

<div align="center">
  <a href="https://star-history.com/#zjunlp/LightMem-Omni&Date"><img src="https://api.star-history.com/svg?repos=zjunlp/LightMem-Omni&type=Date" width="70%" alt="Star history chart"></a>
</div>
