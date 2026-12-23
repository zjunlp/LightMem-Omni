<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../figs/lockup_compact_omni_v3_dark.png">
    <img src="../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

<p align="center">
  <a href="../README_zh.md">← 返回 LightMem-Omni</a> &nbsp;·&nbsp;
  <a href="README.md"><b>English</b></a> &nbsp;·&nbsp; <b>简体中文</b>
</p>

<p align="center">
  <a href="https://arxiv.org/abs/2607.11487"><img src="https://img.shields.io/badge/arXiv-2607.11487-b31b1b?logo=arxiv&logoColor=white" alt="arXiv"></a>
  <img src="https://img.shields.io/badge/AAAI%202027%20Demo-Accepted-1f6feb" alt="AAAI 2027 Demo">
  <a href="https://huggingface.co/papers/2607.11487"><img src="https://img.shields.io/badge/HuggingFace-Paper-yellow?logo=huggingface&logoColor=white" alt="Hugging Face Paper"></a>
  <a href="https://arxiv.org/abs/2609.00551"><img src="https://img.shields.io/badge/EM%C2%B2Mem-2609.00551-b31b1b?logo=arxiv&logoColor=white" alt="EM²Mem paper"></a>
  <img src="https://img.shields.io/badge/EMNLP%202026%20Findings-Accepted-blueviolet" alt="EMNLP 2026 Findings">
</p>

# 🔬 学术与研究概览：架构、创新点与实验结果

本页汇总了 **LightMem-Omni**（原名 **LightMem-Ego**，AAAI 2027 Demo，[arXiv:2607.11487](https://arxiv.org/abs/2607.11487)）及其长期记忆引擎 **EM²Mem**（EMNLP 2026 Findings，[arXiv:2609.00551](https://arxiv.org/abs/2609.00551)）的核心设计、架构创新、实验结果与对比分析。

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../figs/research_strip_dark.png">
    <img src="../figs/research_strip.png" width="88%" alt="EM²Mem 对比最强基线：Video-MME (L) 76.8、Ego-R1 Bench 67.7、EgoLifeQA 66.0，单次查询快 4.67 倍">
  </picture>
</div>

<details open>
<summary><b>📑 目录</b></summary>
<ul>
  <li><a href="#architecture">🏗️ 工作原理与核心创新</a></li>
  <li><a href="#platform">🧩 平台架构</a></li>
  <li><a href="#results">📊 实验结果</a></li>
  <li><a href="#comparison">🆚 对比其他系统</a></li>
  <li><a href="#reproduction">🔁 离线基准复现</a></li>
  <li><a href="#citation">📄 引用</a></li>
</ul>
</details>

---

<div id="architecture"></div>

## 🏗️ 工作原理与核心创新

<div align="center">
  <img src="../figs/system_design.png" width="90%" alt="LightMem-Omni 系统设计">
</div>

```text
Rokid AI Glasses ─┐
                  ├─► Stream API ─► M_cur ─► M_st ─► M_lt ─► Retrieval ─► Answer + Evidence
Browser (web) ────┘                 current  short   long
```

| 记忆层 | 范围 | 示例 |
| :--- | :--- | :--- |
| **`M_cur`** 当前记忆 | 随画面实时更新的当前场景 | "我现在在看什么？" |
| **`M_st`** 短期记忆 | 近期微事件、动作与对话 | "她刚才跟我说了什么？" |
| **`M_lt`** 长期记忆 | 整合后的情景、习惯、偏好与语义事实 | "我周五通常做什么？" |

**EM²Mem** 以事件为单位构建长期记忆。每个 30 秒单元保存画面描述、转写、关键帧和时间戳。情景图谱和语义图谱把事件关联起来，提问时可直接查到对应证据。

<div align="center">
  <img src="../figs/em2mem_architecture.png" width="100%" alt="EM²Mem 架构：以事件为中心的多模态记忆模式、事件关联图谱构建与轻量检索">
</div>

---

<div id="platform"></div>

## 🧩 平台架构

对比两种方法时，在 Playground 中选用同一段录像，分别创建会话。如果两种方法都支持，保持模型和采样参数一致。

```text
Clients (Rokid Glasses / Web / Video / CUA MCP)
    ─► Unified Protocols & Ingress   (src/protocols/, ingress/)
    ─► Session Services & Registries (services/, registries/, configs/)
    ─► Pluggable Agent Harness       (em2mem_online | streamharness | api_stream | 外部 entry-point 插件)
    ─► Model Backbones               (OpenAI 兼容 VLM / 本地 vLLM / Gemini Live)
    ─► Unified Events & Memory Workspace
```

- 接入新的记忆方法时，实现 [Harness 接口](../src/backend/contracts/harness.py)并注册工厂。外部包可使用 `lightmem_omni.harnesses` 入口。
- 模型使用已有协议时，在[模型列表](../configs/models/default_models.yaml)注册，按需添加[预设](../configs/profiles/)。新的协议还需实现后端适配器。

<div align="center">
  <img src="../figs/web_playground.jpg" width="95%" alt="LightMem-Omni Playground 界面：支持独立选择 Agent Harness、Input Source 与模型，并动态展示当前后端能力标签">
</div>

*可选输入、模型和记忆控件取决于 `GET /v2/capabilities` 返回的能力。*

完整的扩展契约、插件入口与 API 参考详见 [`src/backend/docs/platform_v2_zh.md`](../src/backend/docs/platform_v2_zh.md)。

---

<div id="results"></div>

## 📊 实验结果

### 端到端系统 — LightMem-Omni (LightMem-Ego)

> [!NOTE]
> 以下数据来自一个规模较小、刻意均衡的测试集——**5 段日常生活视频（总计约 45.7 分钟）上的 27 个查询（每个场景 9 个）**——采集自**论文使用的手机与眼镜客户端配置**。在开源版本中，手机端为运行在**手机浏览器**中的 Web 前端（调用手机自身摄像头和麦克风）。这些数字用于衡量当前原型表现，而非公开榜单。结果报告自 [LightMem-Ego 论文](https://arxiv.org/abs/2607.11487)。

**检索准确率** — 检索记忆条目的 Recall@k 以及首个相关命中的 MRR：

| 场景 | R@1 | R@3 | R@5 | MRR |
| :--- | :---: | :---: | :---: | :---: |
| Object finding（物品查找） | 22.2 | 66.7 | 77.8 | 0.454 |
| Conversation recall（对话回顾） | 44.4 | 55.6 | 55.6 | 0.481 |
| Life summarization（生活总结） | 88.9 | 100.0 | 100.0 | 0.944 |
| **Overall（总计）** | **51.9** | **74.1** | **77.8** | **0.627** |

**回答准确率** — 日常场景经历问答：

| 场景 | LLM-Judge | Human |
| :--- | :---: | :---: |
| Object finding（物品查找） | 44.4 | 55.6 |
| Conversation recall（对话回顾） | 33.3 | 33.3 |
| Life summarization（生活总结） | 77.8 | 77.8 |
| **Overall（总计）** | **51.9** | **55.6** |

**延迟** — 两种客户端配置下的 P50 / P90：

| 阶段 | Phone P50 | Phone P90 | Glasses P50 | Glasses P90 |
| :--- | :---: | :---: | :---: | :---: |
| *短期记忆问答* | | | | |
| Retrieval（检索） | 76 ms | 131 ms | 44 ms | 87 ms |
| Time to first token（首字延迟） | 532 ms | 643 ms | 423 ms | 494 ms |
| Answer generation（回答生成） | 6.13 s | 10.11 s | 6.81 s | 9.14 s |
| **End-to-end（端到端）** | **6.42 s** | **10.34 s** | **6.95 s** | **9.31 s** |
| *长期记忆问答* | | | | |
| Retrieval（检索） | 2.99 s | 3.84 s | 3.06 s | 3.44 s |
| Time to first token（首字延迟） | 4.64 s | 5.44 s | 4.74 s | 5.07 s |
| Answer generation（回答生成） | 5.78 s | 9.56 s | 4.37 s | 9.16 s |
| **End-to-end（端到端）** | **10.57 s** | **13.93 s** | **8.61 s** | **13.60 s** |

*Glasses 列为眼镜端配置。短期查询保持近交互式延迟；长期查询以延迟换取更长的时间覆盖范围。*

### 长期记忆引擎 — EM²Mem

长期记忆层（`M_lt`）由 EM²Mem 构建。下表为 EM²Mem 论文报告的三个长视频与第一视角基准的平均准确率（%）：

| 方法 | EgoLifeQA | Ego-R1 Bench | Video-MME (L) |
| :--- | :---: | :---: | :---: |
| GPT-5 | 48.6 | 46.3 | 74.3 |
| HippoRAG | 59.6 | 56.0 | 52.1 |
| M3-Agent | 53.5 | 52.0 | 55.3 |
| Ego-R1 | 53.0 | 52.0 | 42.7 |
| WorldMM | 65.6 | 65.3 | 76.6 |
| **EM²Mem** | **66.0** | **67.7** | **76.8** |

与最强基线（相同评测设置下复现的 WorldMM）对比：

| 指标 | EM²Mem | WorldMM | 提升 |
| :--- | :---: | :---: | :---: |
| 单次查询平均延迟 | **98.21 s** | 459.00 s | 提速 4.67× |
| 评测总挂钟时间 | **6,138 s** | 229,502 s | 提速 37.4× |
| 总 Token 消耗 | **15.27M** | 42.03M | 减少 63.7% |

EM²Mem 将多模态对齐与图谱组织前移到离线记忆构建阶段，因此推理时可直接读取预构建的事件索引记忆单元，无需重新对齐孤立片段。完整的分类别表格见 [EM²Mem 研究 README](em2mem/README.md#reported-results)；在线后端详情见[后端 README](../src/backend/README.md#results)。

---

<div id="comparison"></div>

## 🆚 对比其他系统

代表性商业助手、纯文本记忆系统与第一视角多模态助手的能力对比（基于公开描述，而非实测性能）：

| 系统 | 平台与输入 | 实时音视频流 | 当前/短期多模态记忆 | 长期情景记忆 | 长期语义记忆 | 带时间戳证据 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| ChatGPT Memory | 文本对话 | — | — | — | Partial | — |
| Mem0-style memory | 文本与智能体记忆 | — | Partial | — | ✓ | Partial |
| Memories.ai | 视频归档与视觉记忆 | Partial | Partial | ✓ | Partial | Partial |
| Gemini Live | 手机 | ✓ | Partial | — | — | — |
| Ray-Ban Meta AI Glasses | 眼镜 | Partial | Partial | — | — | — |
| Vinci | 手机或可穿戴相机 | ✓ | ✓ | Partial | Partial | Partial |
| VisualClaw | 流式视频 + Agent 工作台 | Partial | Partial | — | Partial | Partial |
| VisionClaw | 智能眼镜 | ✓ | Partial | — | — | Partial |
| Egocentric Co-Pilot | 智能眼镜 + Web Agent | ✓ | ✓ | Partial | Partial | Partial |
| EgoButler | AI 眼镜第一视角音视频 | Partial | Partial | Partial | Partial | ✓ |
| **LightMem-Omni (LightMem-Ego)** | **手机与眼镜风格客户端** | **✓** | **✓** | **✓** | **✓** | **✓** |

**✓** 作为显式一等组件实现 · **Partial** 有限、隐式、离线、会话级或模态受限 · **—** 未明确支持或未公开描述。改编自 [LightMem-Ego 论文](https://arxiv.org/abs/2607.11487)。*Phone 为论文评测客户端——开源客户端为浏览器前端与 Rokid AI 眼镜 App。*

---

<div id="reproduction"></div>

## 🔁 离线基准复现

- **EM²Mem 离线评测基准**（EgoLifeQA、Ego-R1 Bench、Video-MME (L)）：[`research/em2mem/README.md`](em2mem/README.md)
- **StreamHarness 复现说明**（独立外部包）：[`research/streamharness/README.md`](streamharness/README.md)
- **LightMem-Ego 端到端评测数据集与复现文件**：[Google Drive 复现资源](https://drive.google.com/drive/folders/1YZCp8O7Sje-kh3mFpcwnzz19x0tUvELD)
- **记忆性能说明**：[`src/backend/docs/memory_performance.md`](../src/backend/docs/memory_performance.md)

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
