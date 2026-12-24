<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../figs/lockup_compact_omni_v3_dark.png">
    <img src="../../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

<p align="center">
  <a href="../../README.md">← Back to LightMem-Omni</a> &nbsp;·&nbsp;
  <a href="../../README.md#quick-start">Quick Start</a> &nbsp;·&nbsp;
  <b>English</b> &nbsp;·&nbsp; <a href="cua_zh.md"><b>简体中文</b></a>
</p>

# 🔌 Scenario Guide: Desktop Computer-Using Agents (CUA)

Give desktop Computer-Using Agents (`cua-driver`, `trycua/cua`, OpenSky, and generic MCP clients) **persistent, workspace-isolated, visually verifiable long-term memory** across tasks via the LightMem-Omni MCP server.

---

## What It Enables

| Capability | Example Agent Query |
| :--- | :--- |
| **Cross-task file & state recall** | *"Where did I save the Q3 sales report in the previous task?"* |
| **Preference & routine discovery** | *"What export settings and folder structure does the user usually choose?"* |
| **Visual evidence verification** | *"Fetch the exact screenshot of the error dialog from the earlier deployment run."* |
| **Workspace isolation** | Keep separate `workspace_id` timelines across projects with signed, session-scoped `evidence_refs`. |

---

## Demo

> [!NOTE]
> A full desktop CUA demo video is coming soon and will be added here. In the meantime, you can run the scripted end-to-end trajectory replay (`src/mcp/examples/replay_cua_trajectory.py`) documented in the MCP guide.

---

## Setup & Usage

All installation steps, `stdio` / `streamable-http` MCP server startup commands, the 8 exposed MCP tools, `DesktopCaptureBridge` frame upload, client configuration examples, and unit tests are maintained in the dedicated MCP documentation:

- **Full CUA MCP Server Guide:** [`src/mcp/README.md`](../../src/mcp/README.md)
- **Client Config Examples:** [`generic_mcp_client.json`](../../src/mcp/examples/mcp_client_configs/generic_mcp_client.json) · [`qwen_open_computer_use.json`](../../src/mcp/examples/mcp_client_configs/qwen_open_computer_use.json) · [`trycua_cua.json`](../../src/mcp/examples/mcp_client_configs/trycua_cua.json)
- **Integration Examples:** [`OPENSKY_INTEGRATION.md`](../../src/mcp/examples/OPENSKY_INTEGRATION.md) · [`cua_driver_dual_mcp_demo.py`](../../src/mcp/examples/cua_driver_dual_mcp_demo.py)

---

[Back to Main README](../../README.md) · [Docker Quick Start](../../README.md#quick-start) · [Memory Workspace](../memory_workspace.md)
