<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/hero_lockup_omni_v3_dark.png">
    <img src="./figs/hero_lockup_omni_v3.png" width="100%" alt="LightMem-Omni: Your AI Memory for Everyday Life">
  </picture>
</div>

<p align="center">
  <b>An open-source, self-hostable multimodal memory system for smart glasses, phones, and desktop agents (via MCP).</b>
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
  <a href="#quick-start"><b>🚀 Quick Start</b></a> &nbsp;·&nbsp;
  <a href="#documentation"><b>📚 Documentation</b></a> &nbsp;·&nbsp;
  <a href="src/mcp/README.md#quick-start"><b>🔌 CUA MCP Server</b></a> &nbsp;·&nbsp;
  <a href="research/README.md"><b>🔬 Research &amp; Results</b></a> &nbsp;·&nbsp;
  <a href="https://www.youtube.com/watch?v=BZuIxn00xlc"><b>🎬 Watch the Demo</b></a> &nbsp;·&nbsp;
  <a href="https://github.com/zjunlp/LightMem-Omni/releases/download/v1.0.0/app-release.apk"><b>📱 Glasses demo APK</b></a>
</p>

<p align="center">
  <b>English</b> &nbsp;·&nbsp; <a href="README_zh.md"><b>简体中文</b></a>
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
  <b>LightMem-Omni</b> (formerly <b>LightMem-Ego</b>) is the end-to-end system; its long-term tier (<code>M_lt</code>) is powered by <a href="https://arxiv.org/abs/2609.00551"><b>EM²Mem</b></a> (EMNLP 2026 Findings), part of the ZJUNLP <a href="https://github.com/zjunlp/LightMem">LightMem</a> project family.
</p>

---

<div id="news"></div>

## 📢 News

- **[2026-12]** 🔌 **CUA MCP Server** — adds persistent, visually verifiable cross-task long-term memory for desktop Computer-Using Agents. See the [MCP guide](src/mcp/README.md).
- **[2026-12]** 🧩 **Modular Platform Refactor** — refactors the system into a pluggable multi-harness platform with a redesigned Web **Playground** where you can switch agent harnesses, input sources, and models independently. See the [platform guide](src/backend/docs/platform_v2.md).
- **[2026-11]** 🎉🎉🎉 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://arxiv.org/abs/2607.11487) has been accepted to **AAAI 2027 Demo**!
- **[2026-11]** 🖥️ The web workspace adds **saved-video replay and uploads**, a standalone **memory browser**, administrator-gated **editing**, and JSON/TXT **memory import** and JSON **export**. Online **memory updates** refine retrieval, timestamped **evidence selection**, and versioned publication. See the [Memory Workspace guide](docs/memory_workspace.md), [frontend guide](src/clients/web/README.md), and [backend update notes](src/backend/docs/online_memory_upgrade.md).
- **[2026-09]** ✨ **Multi-session** support, online memory **editing**, and streaming answers land in the backend and web UI.
- **[2026-08]** 🎉🎉🎉 [**EM²Mem: Event-Centric Multimodal Memory for Large Language Models**](https://arxiv.org/abs/2609.00551) — the long-term memory engine behind this backend — has been accepted to **EMNLP 2026 Findings**!
- **[2026-07-13]** 📄 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://arxiv.org/abs/2607.11487) is released on arXiv.
- **[2026-07]** 📦 **v1.0.0 released** — [download the Rokid AI Glass APK](https://github.com/zjunlp/LightMem-Omni/releases/tag/v1.0.0) and reproduce the full stack with [Docker](deploy/DOCKER.md).
- **[2026-05]** 🎉 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://github.com/zjunlp/LightMem-Omni) is open-sourced.

---


<div id="demo"></div>

## 🎬 Demo

Ask the glasses a question in the middle of your day, and get an answer grounded in what you actually saw and heard. Prefer typing? Join the same live session from the web page.

<p align="center">
  <a href="https://www.youtube.com/watch?v=BZuIxn00xlc"><img src="./figs/demo_v2.gif" width="85%" alt="The glasses record; the user asks where a plastic bottle was placed; the answer comes back with the timestamped evidence"></a>
</p>

<div align="center">
  <a href="https://www.youtube.com/watch?v=BZuIxn00xlc"><picture><source media="(prefers-color-scheme: dark)" srcset="./figs/demo_caption_v3_dark.png"><img src="./figs/demo_caption_v3.png" width="81%" alt="Ask on the glasses, get a memory-grounded answer on the HUD — watch the full demo."></picture></a>
</div>

<p align="center">
  <a href="https://www.youtube.com/watch?v=BZuIxn00xlc"><picture><source media="(prefers-color-scheme: dark)" srcset="./figs/watch_youtube_dark.png"><img src="./figs/watch_youtube.png" height="34" alt="Watch the full demo on YouTube"></picture></a>
  &nbsp;&nbsp;<a href="https://www.bilibili.com/video/BV1oANw62EA3/"><picture><source media="(prefers-color-scheme: dark)" srcset="./figs/watch_bilibili_dark.png"><img src="./figs/watch_bilibili.png" height="34" alt="Watch the full demo on Bilibili"></picture></a>
</p>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/feature_strip_v2_dark.png">
    <img src="./figs/feature_strip_v2.png" width="100%" alt="Runs on glasses and phones; self-hostable; timestamped evidence; three-tier memory">
  </picture>
</div>

<p align="center">
  See more screenshots in the <a href="docs/scenarios/glasses.md"><b>Rokid AI Glasses guide</b></a> and the <a href="docs/memory_workspace.md"><b>Memory Workspace guide</b></a>.
</p>

<h5 align="center">⭐ If LightMem-Omni is useful to you, a star helps more people find it.</h5>

---

<div id="scenarios"></div>

## 💬 What You Can Ask

| Scenario | Example question | Memory used |
| :--- | :--- | :--- |
| **Object finding** | "Where did I leave my badge?" | Current + short-term |
| **Conversation recall** | "What did the doctor tell me after checking the report?" | Short-term + transcript |
| **Day summarization** | "What did I do this afternoon?" | Short-term + long-term |
| **Routine discovery** | "What do I usually do after arriving at the office?" | Long-term semantic |
| **Live assistance** | "What am I looking at right now?" | Current |

---

<a id="quick-start"></a>
<a id="docker"></a>

## Quick start · Ask about a video

You’ll need **Docker Compose v2+** and one OpenAI-compatible endpoint that supports both **vision** and **text embeddings** (`/v1/embeddings`). You can try this without glasses, a GPU, or speech recognition.

### 1. Clone the repo and copy the configuration

```bash
git clone https://github.com/zjunlp/LightMem-Omni.git
cd LightMem-Omni
cp deploy/.env.example .env
```

### 2. Configure the models

Edit only these entries in `.env`. Use your endpoint, API key, and model names. The four vision settings can all use the same model. Keep the other defaults.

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

### 3. Start the stack and ask a question

```bash
docker compose up --build
```

Open [Video replay](http://localhost:8080/history-demo/) and upload a short clip (up to **95 MiB**). Once the memory and index are ready, ask **“What happened at the start of the video?”** Check the timestamps in the answer against the recording.

[Check API health](http://localhost:8080/api/ping) · [Troubleshoot setup](deploy/DOCKER.md#troubleshooting) · [Explore the memory graph](http://localhost:8080/memories/)

<a id="documentation"></a>

## Guides

| Goal | Start here |
| --- | --- |
| Ask live from a phone or glasses | [Browser capture](http://localhost:8080/#/collect) · [Rokid guide](docs/scenarios/glasses.md) · [Demo APK](https://github.com/zjunlp/LightMem-Omni/releases/download/v1.0.0/app-release.apk) |
| Review, edit, or export memories | [Memory workspace](docs/memory_workspace.md) · [Import and export formats](src/backend/docs/memory_import_export.md) |
| <a id="mcp-server"></a>Recall past desktop actions | [CUA MCP server](src/mcp/README.md) · [Client examples](src/mcp/examples/mcp_client_configs/generic_mcp_client.json) |
| <a id="visual-retrieval"></a>Transcribe speech or match frames | [Speech recognition](deploy/DOCKER.md#asr) · [GPU visual retrieval](deploy/DOCKER.md#visual-retrieval) |
| <a id="building-from-source"></a>Run or modify the code | [Source setup](deploy/SOURCE.md) · <a id="local-qwen"></a>[Local Qwen](deploy/SOURCE.md#local-qwen) · [Backend](src/backend/README.md) · [Web UI](src/clients/web/README.md) |
| Switch models or compare memory systems | [Playground](http://localhost:8080/#/playground) · [Platform and harnesses](src/backend/docs/platform_v2.md) · [Results](research/README.md#results) · [Reproduction](research/README.md#reproduction) |

The localhost links work on the Docker host. On a phone, open the server’s domain over [HTTPS](src/clients/web/deploy/README.md#https-requirement) to enable camera and microphone access.

---

<div id="why"></div>

## 🎯 Why LightMem-Omni

- 🎥 **Always-on egocentric capture** — streams first-person camera frames and microphone audio from Rokid AI Glasses or a phone.
- 🧠 **Three-tier memory** — a rolling *current* memory, *short-term* micro-events, and consolidated *long-term* episodes, routines, and preferences.
- ⏱️ **Aligned multimodal timeline** — within each session, frames, audio chunks, ASR transcripts, and metadata share one unified timeline, with full multi-session support.
- 🔍 **Memory-grounded answers** — use timestamps to review relevant frames and, with speech recognition enabled, check transcripts.
- 🖥️ **Video and memory workspace** — replay saved videos, upload new ones, inspect memory graphs, and edit event descriptions with versioning and rollback. The pages share Chinese/English, light/dark themes, and font-size preferences. See [Memory Workspace](docs/memory_workspace.md).
- 📂 **Portable text memories** — import JSON/TXT into a new queryable session and export individual memory records as JSON.
- 👓 **Glasses and web, one session** — start capture on the glasses, keep asking from the web page in the same live session.
- 🧩 **Pluggable multi-harness platform** — decouples input sources (glasses, browser, videos), agent harnesses, and model backbones so researchers can plug in new memory algorithms or reproduce other papers without rebuilding capture, replay, or UI infrastructure.
- 🔌 **MCP server for Computer-Using Agents (CUAs)** — ships a lightweight Model Context Protocol (`stdio` / `streamable-http`) server (`src/mcp/`) that gives desktop agents (`cua-driver`, `trycua/cua`, OpenSky, and generic MCP clients) persistent, workspace-isolated, visually verifiable long-term memory. See [CUA MCP Server](src/mcp/README.md#quick-start).
- 🔒 **Privacy-first & self-hostable** — self-hosting stores media and memories locally. To keep inference data on your network, run the vision, embedding, and speech models locally too. See [Privacy](#privacy) for production hardening.

Text memory systems only know what you typed, live assistants only know the current scene, and video systems only let you search afterwards. LightMem-Omni covers all three — the system-by-system table is in [How It Compares](research/README.md#comparison).

---

<div id="repository-layout"></div>

<details>
<summary><b>📦 Repository Layout</b></summary>

| Path | What's inside | Docs |
| :--- | :--- | :--- |
| [`docs/`](docs/) | Feature & scenario guides (Memory Workspace, Rokid AI Glasses) | [Memory Workspace](docs/memory_workspace.md) · [Glasses](docs/scenarios/glasses.md) |
| [`research/`](research/) | Academic overview, architecture & results, offline EM²Mem benchmarks, and StreamHarness reproduction | [Overview](research/README.md) · [EM²Mem](research/em2mem/README.md) · [StreamHarness](research/streamharness/README.md) |
| [`configs/`](configs/) | Declarative model, harness, device, and profile registries (`models/`, `harnesses/`, `devices/`, `profiles/`, `app.yaml`) | [`default_models.yaml`](configs/models/default_models.yaml) |
| [`src/protocols/`](src/protocols/) | Cross-client observation, session, and event protocol schemas | [README](src/protocols/README.md) |
| [`src/backend/`](src/backend/) | Modular FastAPI platform service (`api/`, `ingress/`, `services/`, `registries/`, `contracts/`, `harnesses/`, `storage/`) and EM²Mem Online workers | [README](src/backend/README.md) · [Platform guide](src/backend/docs/platform_v2.md) |
| [`src/clients/web/`](src/clients/web/) | Web platform UI (Home, Playground, Memory Studio, Scenarios, Devices, replay/uploads, graphs, editing, import/export) | [README](src/clients/web/README.md) |
| [`src/clients/glasses/rokid/`](src/clients/glasses/rokid/) | Android app for Rokid AI Glasses (Kotlin, Jetpack Compose, CameraX) | [README](src/clients/glasses/rokid/README.md) |
| [`src/mcp/`](src/mcp/) | CUA MCP server (`lightmem_mcp`), `DesktopCaptureBridge`, client configs, and cross-task demos | [README](src/mcp/README.md) |
| [`compose.yaml`](compose.yaml), [`deploy/`](deploy/) | Docker Compose stack and deployment notes | [DOCKER.md](deploy/DOCKER.md) |

</details>

---

<div id="citation"></div>

## 📄 Citation

If you find LightMem-Omni useful, please cite our paper:

```bibtex
@article{chen2026lightmemego,
  title={LightMem-Ego: Your AI Memory for Everyday Life},
  author={Chen, Yijun and Xiao, Boyi and Zhao, Yixian and Xia, Haoting and Xu, Buqiang and Fang, Jizhan and Li, Yanya and Zheng, Yaqi and Wang, Xuehai and Xue, Zirui and others},
  journal={arXiv preprint arXiv:2607.11487},
  year={2026}
}
```

The long-term memory tier (`M_lt`) of the backend is built by **EM²Mem**, which has been accepted to **EMNLP 2026 Findings**. Please cite it as well when you use that module:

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

## 🔗 Related Projects

This repository belongs to the ZJUNLP **LightMem** series, which targets context bloat, excessive token consumption, and low cache utilization in long-running LLM agents:

- [LightMem](https://github.com/zjunlp/LightMem) — a lightweight and efficient memory management framework for LLMs and AI agents
- [LightRSI](https://github.com/zjunlp/LightRSI) — a modular framework for recursive improvement in long-horizon LLM agents
- [EM²Mem](https://arxiv.org/abs/2609.00551) **(EMNLP 2026 Findings)** — event-centric multimodal memory for long-video QA, and the long-term memory engine behind this system ([code overview](https://github.com/zjunlp/LightMem/blob/main/EM2Mem.md))

---

<div id="acknowledgements"></div>

## 🙏 Acknowledgements

LightMem-Omni builds on the broader line of work on memory-augmented agents, egocentric multimodal understanding, and wearable AI assistants. We thank all contributors and collaborators who helped develop the system.

---

<div id="license"></div>

## ⚖️ License

Released under the [MIT License](LICENSE).

---

<div id="privacy"></div>

## 🔐 Privacy

LightMem-Omni processes camera frames, microphone audio, transcripts, and generated memories. It is released for research and demonstration; a production deployment needs HTTPS, access control, encryption at rest, a data retention/deletion policy, and explicit user consent. Runtime media and memory are written to local, Git-ignored directories.

---

<div id="star-history"></div>

## ⭐ Star History

<p align="center">
  <a href="https://github.com/zjunlp/LightMem-Omni"><img src="https://img.shields.io/github/stars/zjunlp/LightMem-Omni?style=social" alt="GitHub Stars"></a>
</p>

<div align="center">
  <a href="https://star-history.com/#zjunlp/LightMem-Omni&Date"><img src="https://api.star-history.com/svg?repos=zjunlp/LightMem-Omni&type=Date" width="70%" alt="Star history chart"></a>
</div>
