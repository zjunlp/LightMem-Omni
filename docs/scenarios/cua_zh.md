<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../figs/lockup_compact_omni_v3_dark.png">
    <img src="../../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

<p align="center">
  <a href="../../README_zh.md">← 返回 LightMem-Omni</a> &nbsp;·&nbsp;
  <a href="../../README_zh.md#quick-start">快速开始</a> &nbsp;·&nbsp;
  <a href="cua.md"><b>English</b></a> &nbsp;·&nbsp; <b>简体中文</b>
</p>

# 🔌 场景指南：桌面操作智能体（CUA / MCP）

通过内置的 LightMem-Omni MCP Server，为桌面操作智能体（如 `cua-driver`、`trycua/cua`、OpenSky 及通用 MCP 客户端）提供**跨任务、工作区隔离、可调取原始截图核验的长期记忆**。

---

## 核心能力

| 场景能力 | 典型智能体查询 |
| :--- | :--- |
| **跨任务路径与状态回忆** | “上次任务中把季度报表保存到哪个目录了？” |
| **操作习惯与偏好沉淀** | “用户平时导出表格偏好什么格式和目录结构？” |
| **视觉证据原图核验** | “调出上一次部署报错时的弹窗截图确认错误码。” |
| **多工作区严格隔离** | 通过 `workspace_id` 隔离不同项目的时间轴，并通过带签名的 `evidence_refs` 保障截图访问边界。 |

---

## 场景演示

> [!NOTE]
> 桌面 CUA 完整演示视频正在录制中，完成后将在此补充。目前可以先运行 MCP 目录下的脚本化轨迹回放（`src/mcp/examples/replay_cua_trajectory.py`）体验跨任务记忆与截图取证。

---

## 安装、启动与集成教程

MCP Server 的安装、`stdio` / `streamable-http` 启动方式、8 个 MCP 工具说明、`DesktopCaptureBridge` 截图上传、各客户端配置示例与单元测试均在独立文档中维护：

- **CUA MCP Server 完整使用文档：** [`src/mcp/README_zh.md`](../../src/mcp/README_zh.md)
- **客户端配置示例：** [`generic_mcp_client.json`](../../src/mcp/examples/mcp_client_configs/generic_mcp_client.json) · [`qwen_open_computer_use.json`](../../src/mcp/examples/mcp_client_configs/qwen_open_computer_use.json) · [`trycua_cua.json`](../../src/mcp/examples/mcp_client_configs/trycua_cua.json)
- **框架集成示例：** [`OPENSKY_INTEGRATION.md`](../../src/mcp/examples/OPENSKY_INTEGRATION.md) · [`cua_driver_dual_mcp_demo.py`](../../src/mcp/examples/cua_driver_dual_mcp_demo.py)

---

[返回主 README](../../README_zh.md) · [Docker 快速开始](../../README_zh.md#quick-start) · [记忆工作台](../memory_workspace_zh.md)
