<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../figs/lockup_compact_omni_v3_dark.png">
    <img src="../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

<p align="center">
  <a href="../README.md">← Back to LightMem-Omni</a> &nbsp;·&nbsp;
  <b>English</b> &nbsp;·&nbsp; <a href="README_zh.md"><b>简体中文</b></a>
</p>

<p align="center">
  <a href="https://arxiv.org/abs/2607.11487"><img src="https://img.shields.io/badge/arXiv-2607.11487-b31b1b?logo=arxiv&logoColor=white" alt="arXiv"></a>
  <img src="https://img.shields.io/badge/AAAI%202027%20Demo-Accepted-1f6feb" alt="AAAI 2027 Demo">
  <a href="https://huggingface.co/papers/2607.11487"><img src="https://img.shields.io/badge/HuggingFace-Paper-yellow?logo=huggingface&logoColor=white" alt="Hugging Face Paper"></a>
  <a href="https://arxiv.org/abs/2609.00551"><img src="https://img.shields.io/badge/EM%C2%B2Mem-2609.00551-b31b1b?logo=arxiv&logoColor=white" alt="EM²Mem paper"></a>
  <img src="https://img.shields.io/badge/EMNLP%202026%20Findings-Accepted-blueviolet" alt="EMNLP 2026 Findings">
</p>

# 🔬 Research Overview: Architecture, Innovations & Results

This page gathers the academic and research content behind **LightMem-Omni** (formerly **LightMem-Ego**, AAAI 2027 Demo, [arXiv:2607.11487](https://arxiv.org/abs/2607.11487)) and its long-term memory engine **EM²Mem** (EMNLP 2026 Findings, [arXiv:2609.00551](https://arxiv.org/abs/2609.00551)).

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../figs/research_strip_dark.png">
    <img src="../figs/research_strip.png" width="88%" alt="EM²Mem versus the strongest baseline: 76.8 Video-MME (L), 67.7 Ego-R1 Bench, 66.0 EgoLifeQA, 4.67 times faster per query">
  </picture>
</div>

<details open>
<summary><b>📑 Contents</b></summary>
<ul>
  <li><a href="#architecture">🏗️ How It Works &amp; Core Innovations</a></li>
  <li><a href="#platform">🧩 Platform Architecture</a></li>
  <li><a href="#results">📊 Experimental Results</a></li>
  <li><a href="#comparison">🆚 How It Compares</a></li>
  <li><a href="#reproduction">🔁 Offline Benchmark Reproduction</a></li>
  <li><a href="#citation">📄 Citation</a></li>
</ul>
</details>

---

<div id="architecture"></div>

## 🏗️ How It Works & Core Innovations

<div align="center">
  <img src="../figs/system_design.png" width="90%" alt="LightMem-Omni system design">
</div>

```text
Rokid AI Glasses ─┐
                  ├─► Stream API ─► M_cur ─► M_st ─► M_lt ─► Retrieval ─► Answer + Evidence
Browser (web) ────┘                 current  short   long
```

| Memory tier | Scope | Example |
| :--- | :--- | :--- |
| **`M_cur`** current memory | The ongoing scene, updated as frames arrive | "What am I looking at?" |
| **`M_st`** short-term memory | Recent micro-events, actions, and conversations | "What did she just tell me?" |
| **`M_lt`** long-term memory | Consolidated episodes, routines, preferences, semantic facts | "What do I usually do on Fridays?" |

**EM²Mem** builds long-term memory around events. Each 30-second unit keeps descriptions, transcripts, keyframes and timestamps together. Episodic and semantic graphs link events so a query can retrieve the supporting evidence directly.

<div align="center">
  <img src="../figs/em2mem_architecture.png" width="100%" alt="EM²Mem architecture: event-centric memory schema, event-linked graph construction, and lightweight retrieval">
</div>

---

<div id="platform"></div>

## 🧩 Platform Architecture

To compare two methods, reuse a recorded clip in Playground and create a session for each Harness. Keep the model and sampling settings fixed when both support them.

```text
Clients (Rokid Glasses / Web / Video / CUA MCP)
    ─► Unified Protocols & Ingress   (src/protocols/, ingress/)
    ─► Session Services & Registries (services/, registries/, configs/)
    ─► Pluggable Agent Harness       (em2mem_online | streamharness | api_stream | external entry-point plugins)
    ─► Model Backbones               (OpenAI-compatible VLMs / local vLLM / Gemini Live)
    ─► Unified Events & Memory Workspace
```

- To add a memory method, implement the [Harness interface](../src/backend/contracts/harness.py) and register its factory. External packages can use the `lightmem_omni.harnesses` entry point.
- For a model using an existing protocol, update the [model registry](../configs/models/default_models.yaml) and optional [profiles](../configs/profiles/). A new protocol also needs a backend adapter.

<div align="center">
  <img src="../figs/web_playground.jpg" width="95%" alt="LightMem-Omni Playground UI with independent Agent Harness, Input Source, and Model selectors plus dynamic capability badges">
</div>

*Available inputs, models and memory controls follow `GET /v2/capabilities`.*

See [`src/backend/docs/platform_v2.md`](../src/backend/docs/platform_v2.md) for the full extension contract, plugin entry-points, and API reference.

---

<div id="results"></div>

## 📊 Experimental Results

### End-to-end system — LightMem-Omni (LightMem-Ego)

> [!NOTE]
> These numbers come from a small, intentionally balanced set — **27 queries (nine per scenario) over five everyday-life videos, about 45.7 minutes of footage** — collected with the **phone and glasses client profiles used in the paper**. In the open-source release the phone client is the web frontend running in a **mobile browser**, capturing from the phone's own camera and microphone. It measures the current prototype rather than a public leaderboard. Reported in the [LightMem-Ego paper](https://arxiv.org/abs/2607.11487).

**Retrieval accuracy** — Recall@k over the retrieved memory entries, with MRR for the first relevant hit:

| Scenario | R@1 | R@3 | R@5 | MRR |
| :--- | :---: | :---: | :---: | :---: |
| Object finding | 22.2 | 66.7 | 77.8 | 0.454 |
| Conversation recall | 44.4 | 55.6 | 55.6 | 0.481 |
| Life summarization | 88.9 | 100.0 | 100.0 | 0.944 |
| **Overall** | **51.9** | **74.1** | **77.8** | **0.627** |

**Answer accuracy** — experience QA over daily scenarios:

| Scenario | LLM-Judge | Human |
| :--- | :---: | :---: |
| Object finding | 44.4 | 55.6 |
| Conversation recall | 33.3 | 33.3 |
| Life summarization | 77.8 | 77.8 |
| **Overall** | **51.9** | **55.6** |

**Latency** — P50 / P90 across two client profiles:

| Stage | Phone P50 | Phone P90 | Glasses P50 | Glasses P90 |
| :--- | :---: | :---: | :---: | :---: |
| *Short-term memory QA* | | | | |
| Retrieval | 76 ms | 131 ms | 44 ms | 87 ms |
| Time to first token | 532 ms | 643 ms | 423 ms | 494 ms |
| Answer generation | 6.13 s | 10.11 s | 6.81 s | 9.14 s |
| **End-to-end** | **6.42 s** | **10.34 s** | **6.95 s** | **9.31 s** |
| *Long-term memory QA* | | | | |
| Retrieval | 2.99 s | 3.84 s | 3.06 s | 3.44 s |
| Time to first token | 4.64 s | 5.44 s | 4.74 s | 5.07 s |
| Answer generation | 5.78 s | 9.56 s | 4.37 s | 9.16 s |
| **End-to-end** | **10.57 s** | **13.93 s** | **8.61 s** | **13.60 s** |

*Glasses columns are the glasses-style client profile. Short-term queries stay near-interactive; long-term ones trade latency for temporal coverage.*

### Long-term memory engine — EM²Mem

The long-term tier (`M_lt`) is built by EM²Mem. Average accuracy (%) across three long-video and egocentric benchmarks, as reported in the EM²Mem paper:

| Method | EgoLifeQA | Ego-R1 Bench | Video-MME (L) |
| :--- | :---: | :---: | :---: |
| GPT-5 | 48.6 | 46.3 | 74.3 |
| HippoRAG | 59.6 | 56.0 | 52.1 |
| M3-Agent | 53.5 | 52.0 | 55.3 |
| Ego-R1 | 53.0 | 52.0 | 42.7 |
| WorldMM | 65.6 | 65.3 | 76.6 |
| **EM²Mem** | **66.0** | **67.7** | **76.8** |

Against the strongest baseline (WorldMM, reproduced under the same evaluation setting):

| Metric | EM²Mem | WorldMM | Gain |
| :--- | :---: | :---: | :---: |
| Avg. latency per query | **98.21 s** | 459.00 s | 4.67× faster |
| Wall-clock evaluation time | **6,138 s** | 229,502 s | 37.4× faster |
| Total tokens | **15.27M** | 42.03M | 63.7% fewer |

EM²Mem moves multimodal alignment and graph organization into offline memory construction, so inference reads from pre-built event-indexed memory cells instead of re-aligning isolated fragments. Full per-category tables are in the [EM²Mem research README](em2mem/README.md#reported-results); the online backend details are in the [backend README](../src/backend/README.md#results).

---

<div id="comparison"></div>

## 🆚 How It Compares

Representative commercial assistants, text-based memory systems, and egocentric multimodal assistants. This compares publicly described capabilities rather than measured performance.

| System | Platform & input | Real-time A/V stream | Current / short-term MM memory | Long-term episodic | Long-term semantic | Timestamped evidence |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| ChatGPT Memory | Text chat | — | — | — | Partial | — |
| Mem0-style memory | Text and agent memory | — | Partial | — | ✓ | Partial |
| Memories.ai | Video archives and visual memory | Partial | Partial | ✓ | Partial | Partial |
| Gemini Live | Phone | ✓ | Partial | — | — | — |
| Ray-Ban Meta AI Glasses | Glasses | Partial | Partial | — | — | — |
| Vinci | Phone or wearable camera | ✓ | ✓ | Partial | Partial | Partial |
| VisualClaw | Streaming video with agent workspace | Partial | Partial | — | Partial | Partial |
| VisionClaw | Smart glasses | ✓ | Partial | — | — | Partial |
| Egocentric Co-Pilot | Smart glasses with web agents | ✓ | ✓ | Partial | Partial | Partial |
| EgoButler | AI-glasses egocentric video and audio | Partial | Partial | Partial | Partial | ✓ |
| **LightMem-Omni (LightMem-Ego)** | **Phone and glasses-style client** | **✓** | **✓** | **✓** | **✓** | **✓** |

**✓** implemented as an explicit first-class component · **Partial** limited, implicit, offline, session-level, or modality-restricted · **—** not explicitly supported or not publicly described. Adapted from the [LightMem-Ego paper](https://arxiv.org/abs/2607.11487). *Phone was the paper's evaluation client — the open-source clients are the browser frontend and the Rokid AI Glasses app.*

---

<div id="reproduction"></div>

## 🔁 Offline Benchmark Reproduction

- **EM²Mem offline benchmarks** (EgoLifeQA, Ego-R1 Bench, Video-MME (L)): [`research/em2mem/README.md`](em2mem/README.md)
- **StreamHarness reproduction** (standalone external package): [`research/streamharness/README.md`](streamharness/README.md)
- **LightMem-Ego end-to-end evaluation dataset & artifacts**: [Google Drive reproduction artifacts](https://drive.google.com/drive/folders/1YZCp8O7Sje-kh3mFpcwnzz19x0tUvELD)
- **Memory performance notes (中文)**: [`src/backend/docs/memory_performance.md`](../src/backend/docs/memory_performance.md)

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
