<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/hero_lockup_omni_v3_dark.png">
    <img src="./figs/hero_lockup_omni_v3.png" width="100%" alt="LightMem-Omni: Your AI Memory for Everyday Life">
  </picture>
</div>

<p align="center">
  <b>Open-source, self-hostable multimodal memory for anything with eyes and ears — smart glasses, desktop agents, and beyond.</b>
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
  <a href="#documentation"><b>📚 Navigation</b></a> &nbsp;·&nbsp;
  <a href="#scenarios"><b>🌍 Scenarios</b></a> &nbsp;·&nbsp;
  <a href="#demo"><b>🎬 Demo</b></a> &nbsp;·&nbsp;
  <a href="#quick-start"><b>🚀 Quick Start</b></a> &nbsp;·&nbsp;
  <a href="research/README.md"><b>🔬 Research &amp; Results</b></a>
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
  Evolved from <b>LightMem-Ego</b> within the ZJUNLP <a href="https://github.com/zjunlp/LightMem">LightMem</a> family, <b>LightMem-Omni</b> powers its long-term memory (<code>M_lt</code>) with <a href="https://arxiv.org/abs/2609.00551"><b>EM²Mem</b></a> (EMNLP 2026 Findings).
</p>

---

<a id="documentation"></a>

## 📚 Documentation & File Navigation

Jump directly to the guide you need:

| Topic | Guides | What's inside |
| :--- | :--- | :--- |
| **Quick Start & Deployment** | [Docker Quick Start](#quick-start) · [Docker Full Guide](deploy/DOCKER.md) · [Run from Source & Pitfalls](deploy/SOURCE.md) | Minimal Docker stack, source setup, GPU retrieval, ASR, local Qwen3.5, and troubleshooting |
| **Video Replay & Memory UI** | [Video Upload & Replay](docs/video_replay.md) · [Memory Workspace](docs/memory_workspace.md) · [Import / Export](src/backend/docs/memory_import_export.md) | Upload videos to build memory & replay, inspect episodic/semantic graphs, edit with rollback, JSON/TXT transfer |
| **Application Scenarios** | [Rokid AI Glasses](docs/scenarios/glasses.md) · [Desktop Agents (CUA / MCP)](docs/scenarios/cua.md) · [Smart Vehicle / Cockpit](docs/scenarios/automotive.md) · [Surveillance Cameras](docs/scenarios/surveillance.md) | Per-scenario demos, setup guides, hardware/client usage, and integration workflows |
| **Research & Benchmarks** | [Research Overview](research/README.md) · [EM²Mem](research/em2mem/README.md) · [StreamHarness](research/streamharness/README.md) | System architecture, experimental results, comparison table, and benchmark reproduction |
| **Developer Docs** | [Platform & Harnesses](src/backend/docs/platform_v2.md) · [Backend](src/backend/README.md) · [Web Frontend](src/clients/web/README.md) · [MCP Server](src/mcp/README.md) · [Protocols](src/protocols/README.md) | Unified v2 session API, pluggable harnesses, backend/frontend config, MCP tools, and schemas |

<div id="repository-layout"></div>

<details>
<summary><b>📦 Repository Layout</b></summary>

| Path | What's inside | Docs |
| :--- | :--- | :--- |
| [`docs/`](docs/) | Feature & per-scenario guides (Video Replay, Memory Workspace, Glasses, CUA, Automotive, Surveillance) | [Video Replay](docs/video_replay.md) · [Memory Workspace](docs/memory_workspace.md) · [Scenarios](docs/scenarios/) |
| [`deploy/`](deploy/), [`compose.yaml`](compose.yaml) | Docker Compose stack, `.env` template, Docker & Source deployment guides | [DOCKER.md](deploy/DOCKER.md) · [SOURCE.md](deploy/SOURCE.md) |
| [`src/backend/`](src/backend/) | Modular FastAPI platform service and EM²Mem Online workers | [README](src/backend/README.md) · [Platform Guide](src/backend/docs/platform_v2.md) |
| [`src/clients/web/`](src/clients/web/) | Web platform UI (Home, Playground, Memory Studio, Scenarios, Devices, Video Replay, Graphs) | [README](src/clients/web/README.md) |
| [`src/clients/glasses/rokid/`](src/clients/glasses/rokid/) | Android app for Rokid AI Glasses (Kotlin, Jetpack Compose, CameraX) | [README](src/clients/glasses/rokid/README.md) |
| [`src/mcp/`](src/mcp/) | CUA MCP server (`lightmem_mcp`), `DesktopCaptureBridge`, client configs, and cross-task demos | [README](src/mcp/README.md) |
| [`src/protocols/`](src/protocols/) | Cross-client observation, session, and event JSON Schemas | [README](src/protocols/README.md) |
| [`configs/`](configs/) | Declarative model, harness, device, and profile registries | [`default_models.yaml`](configs/models/default_models.yaml) |
| [`research/`](research/) | Academic overview, results, offline EM²Mem benchmarks, and StreamHarness reproduction | [Overview](research/README.md) · [EM²Mem](research/em2mem/README.md) |

</details>

---

<div id="why"></div>
<div id="scenarios"></div>

## 🎯 What LightMem-Omni Does & Application Scenarios

Text memory systems only know what you typed, live assistants only see the current frame, and video tools only let you search afterwards. **LightMem-Omni** turns continuous multimodal streams (video, audio, screen actions, and sensor context) into structured, queryable memory across devices and agents:

- **Three-tier memory (`M_cur → M_st → M_lt`)** — combines rolling *current* context, *short-term* 30-second micro-events, and consolidated *long-term* episodic & semantic graphs (routines, facts, and preferences).
- **Aligned multimodal timeline & verifiable evidence** — keeps frames, transcripts, and metadata on one multi-session timeline so every answer returns timestamps and visual evidence you can verify against the source.
- **Inspectable, editable memory workspace** — explore episodic and semantic graphs visually, correct event descriptions with versioning and rollback, and transfer text memories via JSON/TXT (see [Memory Workspace](docs/memory_workspace.md)).
- **One pluggable platform for products & research** — decouples input sources, agent harnesses, and model backbones so one backend serves wearables, desktop agents, vehicles, and cameras, while researchers can plug in or compare new memory algorithms without rebuilding capture or UI.
- **Self-hostable & privacy-first** — media and memories stay in local directories, with optional local models for embeddings, visual retrieval, ASR, and answering. See [How It Compares](research/README.md#comparison).

### Application Scenarios & What You Can Ask

| Scenario | Example Questions | Memory Used | Dedicated Guide |
| :--- | :--- | :--- | :--- |
| **👓 Smart Glasses & Mobile** | *"Where did I leave my badge?"* · *"What did the doctor tell me?"* · *"What did I do this afternoon?"* | Current + short-term + long-term | [Rokid AI Glasses Guide](docs/scenarios/glasses.md) |
| **🔌 Desktop Agents (CUA)** | *"Where did I save last week's report?"* · *"What export settings do I usually prefer?"* · *"Show the earlier error dialog."* | Cross-task episodic + semantic + screenshot evidence | [CUA Scenario Guide](docs/scenarios/cua.md) · [MCP Docs](src/mcp/README.md) |
| **📹 Surveillance Cameras** | *"Did a courier leave a package by the entrance this afternoon?"* · *"Summarize who entered the lab after 6 PM."* | Short-term + long-term + timestamped keyframes | [Surveillance Guide](docs/scenarios/surveillance.md) |
| **🚗 Automotive & Smart Cockpit** | *"Where did the passenger put the backpack?"* · *"What cabin temperature and playlist do I prefer on commutes?"* | Multi-camera context + long-term semantic routines | [Automotive Guide](docs/scenarios/automotive.md) |
| **🎞️ Recorded Video & Live QA** | *"What am I looking at right now?"* · *"What happened at the start of this clip?"* | Current + full-video episodic & semantic memory | [Video Replay Guide](docs/video_replay.md) · [Memory Workspace](docs/memory_workspace.md) |

---

<div id="demo"></div>

## 🎬 Demo

### Smart Glasses Live Memory Demo

Ask the glasses a question in the middle of your day and get an answer grounded in what you actually saw and heard — or join the same live session from the web UI.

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
  More demos and scenario walkthroughs: <a href="docs/scenarios/glasses.md"><b>Glasses</b></a> · <a href="docs/scenarios/cua.md"><b>CUA (coming soon)</b></a> · <a href="docs/scenarios/automotive.md"><b>Automotive (coming soon)</b></a> · <a href="docs/scenarios/surveillance.md"><b>Surveillance (coming soon)</b></a> · <a href="docs/memory_workspace.md"><b>Memory Workspace</b></a>
</p>

<h5 align="center">⭐ If LightMem-Omni is useful to you, a star helps more people find it.</h5>

---

<a id="quick-start"></a>
<a id="docker"></a>

## 🚀 Quick Start (Docker)

Bring up the basic web frontend and backend with **Docker Compose v2+** and one OpenAI-compatible API endpoint supporting **vision** and **text embeddings** (`/v1/embeddings`). No glasses, GPU, or speech recognition required.

### 1. Clone and copy the environment file

```bash
git clone https://github.com/zjunlp/LightMem-Omni.git
cd LightMem-Omni
cp deploy/.env.example .env
```

### 2. Configure your model endpoint

Update these entries in `.env` with your API URL, key, and model names (the remaining Quick Start defaults — OpenAI text embeddings, `EM2MEM_MEMORY_PROVIDER=openai`, and ASR disabled — are already preconfigured):

```dotenv
OPENAI_BASE_URL=https://your-provider.example/v1
OPENAI_API_KEY=your-api-key
OPENAI_MODEL=gpt-4o-mini
EM2MEM_MEMORY_PROVIDER=openai
EM2MEM_TEXT_EMBED_BACKEND=openai
EM2MEM_TEXT_EMBED_MODEL=text-embedding-3-small
EM2MEM_SKIP_ASR=1
EM2MEM_STREAM_ASR_ENABLED=0
EM2MEM_AUDIO_ASR_ENABLED=0
```

### 3. Start the frontend and backend

```bash
docker compose up --build
```

Once started, open the web UI at **<http://localhost:8080>** and verify API health at **<http://localhost:8080/api/ping>** (`{"status": "ok"}`).

**Next steps (separate guides):**
- **Upload a video & try replay:** [Video Upload & Replay Guide](docs/video_replay.md)
- **Explore memory graphs & Playground:** [Memory Workspace](docs/memory_workspace.md)
- **Run from source or check deployment pitfalls:** [Run from Source & Pitfalls](deploy/SOURCE.md)
- **Add GPU visual retrieval, ASR, live RTMP/WHIP, or Alibaba Cloud Model Studio:** [Docker Full Guide](deploy/DOCKER.md)

---

<div id="news"></div>

## 📢 News

- **[2026-12]** 🔌 **CUA MCP Server** — adds persistent, visually verifiable cross-task long-term memory for desktop Computer-Using Agents. See the [CUA scenario guide](docs/scenarios/cua.md) and [MCP docs](src/mcp/README.md).
- **[2026-12]** 🧩 **Modular Platform Refactor** — refactors the system into a pluggable multi-harness platform with a redesigned Web **Playground**. See the [platform guide](src/backend/docs/platform_v2.md).
- **[2026-11]** 🎉🎉🎉 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://arxiv.org/abs/2607.11487) has been accepted to **AAAI 2027 Demo**!
- **[2026-11]** 🖥️ Web workspace adds **saved-video replay & uploads**, **memory browser**, administrator-gated **editing & rollback**, and JSON/TXT **import/export**. See [Video Replay](docs/video_replay.md) and [Memory Workspace](docs/memory_workspace.md).
- **[2026-09]** ✨ **Multi-session** support, online memory **editing**, and streaming answers land in the backend and web UI.
- **[2026-08]** 🎉🎉🎉 [**EM²Mem: Event-Centric Multimodal Memory for Large Language Models**](https://arxiv.org/abs/2609.00551) has been accepted to **EMNLP 2026 Findings**!
- **[2026-07]** 📄 [**LightMem-Ego**](https://arxiv.org/abs/2607.11487) released on arXiv and **v1.0.0** shipped with [Docker](deploy/DOCKER.md) and [Rokid AI Glasses](docs/scenarios/glasses.md).
- **[2026-05]** 🎉 [**LightMem-Ego**](https://github.com/zjunlp/LightMem-Omni) is open-sourced.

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

The long-term memory tier (`M_lt`) of the backend is built by **EM²Mem**, accepted to **EMNLP 2026 Findings**. Please cite it as well when you use that module:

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
