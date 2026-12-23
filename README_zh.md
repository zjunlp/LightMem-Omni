<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/hero_lockup_omni_v3_dark.png">
    <img src="./figs/hero_lockup_omni_v3.png" width="100%" alt="LightMem-Omni：面向日常生活的 AI 记忆系统">
  </picture>
</div>

<p align="center">
  <b>面向智能眼镜、手机与桌面智能体（MCP）的开源、可自托管多模态记忆系统。</b>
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
  <a href="#quick-start"><b>🚀 快速开始</b></a> &nbsp;·&nbsp;
  <a href="#documentation"><b>📚 文档导航</b></a> &nbsp;·&nbsp;
  <a href="src/mcp/README_zh.md#quick-start"><b>🔌 CUA MCP Server</b></a> &nbsp;·&nbsp;
  <a href="research/README_zh.md"><b>🔬 科研与结果</b></a> &nbsp;·&nbsp;
  <a href="https://www.bilibili.com/video/BV1oANw62EA3/"><b>🎬 观看演示视频</b></a> &nbsp;·&nbsp;
  <a href="https://github.com/zjunlp/LightMem-Omni/releases/download/v1.0.0/app-release.apk"><b>📱 眼镜演示 APK</b></a>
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
  <b>LightMem-Omni</b>（原名 <b>LightMem-Ego</b>）是端到端系统；其长期记忆层（<code>M_lt</code>）由 <a href="https://arxiv.org/abs/2609.00551"><b>EM²Mem</b></a>（EMNLP 2026 Findings）驱动，隶属于 ZJUNLP <a href="https://github.com/zjunlp/LightMem">LightMem</a> 项目系列。
</p>

---

<div id="news"></div>

## 📢 最新动态

- **[2026-12]** 🔌 **CUA MCP Server** — 为桌面操作智能体新增跨任务、视觉可核验的长期记忆能力。详见 [MCP 文档](src/mcp/README_zh.md)。
- **[2026-12]** 🧩 **模块化平台重构** — 将系统重构为可插拔多 Harness 研究平台，并推出全新 Web **Playground**，支持独立切换 Agent Harness、输入源与模型。详见[平台指南](src/backend/docs/platform_v2_zh.md)。
- **[2026-11]** 🎉🎉🎉 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://arxiv.org/abs/2607.11487) 被 **AAAI 2027 Demo** 录用！
- **[2026-11]** 🖥️ Web 工作台新增**已保存视频回放与上传**、独立**记忆浏览器**、管理员门控**编辑**以及 JSON/TXT **记忆导入**与 JSON **导出**。在线**记忆更新**优化了检索、带时间戳的**证据选择**与版本化发布。详见[记忆工作台指南](docs/memory_workspace_zh.md)、[前端指南](src/clients/web/README.md)与[后端更新说明](src/backend/docs/online_memory_upgrade.md)。
- **[2026-09]** ✨ 后端与 Web UI 新增**多会话**支持、在线记忆**编辑**与流式回答。
- **[2026-08]** 🎉🎉🎉 后端长期记忆引擎 [**EM²Mem: Event-Centric Multimodal Memory for Large Language Models**](https://arxiv.org/abs/2609.00551) 被 **EMNLP 2026 Findings** 录用！
- **[2026-07-13]** 📄 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://arxiv.org/abs/2607.11487) 发布于 arXiv。
- **[2026-07]** 📦 **v1.0.0 发布** — [下载 Rokid AI 眼镜 APK](https://github.com/zjunlp/LightMem-Omni/releases/tag/v1.0.0)，并使用 [Docker](deploy/DOCKER_zh.md) 复现完整服务栈。
- **[2026-05]** 🎉 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://github.com/zjunlp/LightMem-Omni) 正式开源。

---


<div id="demo"></div>

## 🎬 效果演示

在日常生活中直接向眼镜提问，即可获得基于你实际所见、所闻的回答。不方便说话时，也可以在网页端加入同一个实时会话打字提问。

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
  更多实拍与界面截图见 <a href="docs/scenarios/glasses_zh.md"><b>Rokid AI 眼镜指南</b></a> 与 <a href="docs/memory_workspace_zh.md"><b>记忆工作台指南</b></a>。
</p>

<h5 align="center">⭐ 如果 LightMem-Omni 对你有帮助，欢迎点一个 Star 让更多人发现它。</h5>

---

<div id="scenarios"></div>

## 💬 可以问什么

| 场景 | 示例问题 | 使用的记忆层 |
| :--- | :--- | :--- |
| **物品查找** | "我的工牌放哪儿了？" | 当前 + 短期 |
| **对话回顾** | "医生看完报告后跟我说了什么？" | 短期 + 转写 |
| **日程总结** | "我今天下午都做了什么？" | 短期 + 长期 |
| **习惯发现** | "我到办公室之后通常先做什么？" | 长期语义 |
| **实时辅助** | "我现在正看着什么？" | 当前 |

---

<a id="quick-start"></a>
<a id="docker"></a>

## 快速开始 · 用一段视频试试

准备好 **Docker Compose v2+** 和一个同时支持**视觉模型**与**文本向量**（`/v1/embeddings`）的 OpenAI 兼容接口。这个示例无需眼镜、GPU 或语音识别。

### 1. 下载项目并复制配置

```bash
git clone https://github.com/zjunlp/LightMem-Omni.git
cd LightMem-Omni
cp deploy/.env.example .env
```

### 2. 配置模型

在 `.env` 中只修改以下各项，保留其他默认值。填入你的接口地址和密钥，将示例模型名换成服务商支持的名称。四个视觉模型可以用同一个。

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

### 3. 启动并提问

```bash
docker compose up --build
```

打开[视频回放页](http://localhost:8080/history-demo/)，上传一段不超过 **95 MiB** 的短片。等记忆和索引构建完成后，试着问 **“视频开头发生了什么？”**，再对照回答中的时间戳回看原片。

[检查服务状态](http://localhost:8080/api/ping) · [排查启动问题](deploy/DOCKER_zh.md#troubleshooting) · [浏览记忆图谱](http://localhost:8080/memories/)

<a id="documentation"></a>

## 使用指南

| 我想… | 从这里开始 |
| --- | --- |
| 用手机或眼镜实时提问 | [浏览器采集](http://localhost:8080/#/collect) · [Rokid 眼镜指南](docs/scenarios/glasses_zh.md) · [演示 APK](https://github.com/zjunlp/LightMem-Omni/releases/download/v1.0.0/app-release.apk) |
| 查看、编辑或导出记忆 | [记忆工作台](docs/memory_workspace_zh.md) · [导入导出格式](src/backend/docs/memory_import_export.md) |
| <a id="mcp-server"></a>让桌面智能体记住上次操作 | [CUA MCP Server](src/mcp/README_zh.md) · [客户端配置示例](src/mcp/examples/mcp_client_configs/generic_mcp_client.json) |
| <a id="visual-retrieval"></a>启用语音转写或按画面检索 | [语音识别](deploy/DOCKER_zh.md#asr) · [GPU 视觉检索](deploy/DOCKER_zh.md#visual-retrieval) |
| <a id="building-from-source"></a>从源码运行或修改项目 | [源码部署](deploy/SOURCE_zh.md) · <a id="local-qwen"></a>[本地 Qwen](deploy/SOURCE_zh.md#local-qwen) · [后端](src/backend/README.md) · [前端](src/clients/web/README.md) |
| 切换模型或对比记忆算法 | [Playground](http://localhost:8080/#/playground) · [平台与 Harness](src/backend/docs/platform_v2_zh.md) · [实验结果](research/README_zh.md#results) · [复现指南](research/README_zh.md#reproduction) |

表中的本地链接适用于运行 Docker 的电脑。手机请用服务器的域名访问，并使用 [HTTPS](src/clients/web/deploy/README.md#https-requirement) 才能调用摄像头和麦克风。

---

<div id="why"></div>

## 🎯 为什么选择 LightMem-Omni

- 🎥 **全天候第一视角采集** — 从 Rokid AI 眼镜或手机持续推流第一视角画面与麦克风音频。
- 🧠 **三层记忆架构** — 滚动更新的*当前记忆*（current）、*短期微事件*（short-term），以及汇总后的*长期情景、习惯与偏好*（long-term）。
- ⏱️ **多模态统一时间轴** — 支持多会话，每个会话内的视频帧、音频分块、ASR 转写与元数据共享同一条对齐的时间轴。
- 🔍 **有据可查的记忆问答** — 可按时间戳回看相关画面，开启语音识别后还可核对转写内容。
- 🖥️ **视频与记忆工作台** — 回放已保存视频、上传新视频、浏览记忆图谱，并支持带版本控制和回滚的事件描述编辑。各页面共享中/英文、明/暗主题与字号偏好。详见[记忆工作台](docs/memory_workspace_zh.md)。
- 📂 **可移植的文本记忆** — 支持将 JSON/TXT 导入为可查询的新会话，也支持将单条记忆记录导出为 JSON。
- 👓 **眼镜与网页共享会话** — 在眼镜端开始采集，即可在网页端加入同一实时会话继续提问。
- 🧩 **可插拔多 Harness 研究平台** — 将输入源（眼镜、浏览器、视频）、Agent Harness 与底座模型彻底解耦，研究人员接入新记忆算法或复现其他论文时，无需重写采集、回放与 UI 基础设施。
- 🔌 **面向桌面智能体（CUA）的 MCP Server** — 内置轻量 Model Context Protocol（`stdio` / `streamable-http`）服务（`src/mcp/`），为桌面智能体（`cua-driver`、`trycua/cua`、OpenSky 及通用 MCP 客户端）提供跨任务、工作区隔离、视觉可核验的长期记忆。详见 [CUA MCP Server](src/mcp/README_zh.md#quick-start)。
- 🔒 **隐私优先、可全本地部署** — 自托管时，媒体与记忆保存在本地。若要让数据留在内网，请将视觉模型、文本向量和语音识别都配置为本地服务。生产环境安全加固见[隐私说明](#privacy)。

纯文本记忆系统只知道你输入过的文字，实时助手只看到当前画面，而视频系统只能事后检索。LightMem-Omni 同时覆盖了这三类能力——逐系统对比见[对比其他系统](research/README_zh.md#comparison)。

---

<div id="repository-layout"></div>

<details>
<summary><b>📦 仓库结构</b></summary>

| 路径 | 内容说明 | 文档 |
| :--- | :--- | :--- |
| [`docs/`](docs/) | 功能与场景使用指南（记忆工作台、Rokid AI 眼镜） | [记忆工作台](docs/memory_workspace_zh.md) · [眼镜](docs/scenarios/glasses_zh.md) |
| [`research/`](research/) | 科研概览、架构创新与实验结果、EM²Mem 离线基准及 StreamHarness 复现 | [概览](research/README_zh.md) · [EM²Mem](research/em2mem/README.md) · [StreamHarness](research/streamharness/README.md) |
| [`configs/`](configs/) | 声明式模型、Harness、设备与 Profile 注册配置（`models/`、`harnesses/`、`devices/`、`profiles/`、`app.yaml`） | [`default_models.yaml`](configs/models/default_models.yaml) |
| [`src/protocols/`](src/protocols/) | 跨端统一的观测、会话与事件协议定义 | [README](src/protocols/README.md) |
| [`src/backend/`](src/backend/) | 模块化 FastAPI 平台服务（`api/`、`ingress/`、`services/`、`registries/`、`contracts/`、`harnesses/`、`storage/`）及 EM²Mem Online Workers | [README](src/backend/README.md) · [平台指南](src/backend/docs/platform_v2_zh.md) |
| [`src/clients/web/`](src/clients/web/) | Web 平台前端（首页、Playground、Memory Studio、Scenarios、Devices、回放/上传、图谱、编辑与导入导出） | [README](src/clients/web/README.md) |
| [`src/clients/glasses/rokid/`](src/clients/glasses/rokid/) | Rokid AI 眼镜 Android 应用（Kotlin、Jetpack Compose、CameraX） | [README](src/clients/glasses/rokid/README.md) |
| [`src/mcp/`](src/mcp/) | CUA MCP Server（`lightmem_mcp`）、`DesktopCaptureBridge`、客户端配置与跨任务演示 | [README](src/mcp/README_zh.md) |
| [`compose.yaml`](compose.yaml)、[`deploy/`](deploy/) | Docker Compose 栈与部署说明 | [DOCKER_zh.md](deploy/DOCKER_zh.md) |

</details>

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
