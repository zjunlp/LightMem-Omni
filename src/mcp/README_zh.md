# 桌面智能体接入 LightMem-Omni MCP

[返回首页](../../README_zh.md) · [English](README.md) · **简体中文**

在一次任务中记录操作和截图。下次使用同一工作区时，智能体可以查找之前的操作，并调出原始截图核对。

<a id="quick-start"></a>

## 快速开始

1. 用 [Docker](../../README_zh.md#quick-start) 或[源码指南](../../deploy/SOURCE_zh.md)前两步启动 API 和后台进程，确认 [API 可访问](http://127.0.0.1:8000/ping)。
2. 另开终端，在仓库根目录使用 Python 3.10 或以上版本安装 MCP 服务。

```bash
python -m pip install -e ./src/mcp
```

3. 使用 **stdio** 时，将下方的服务条目合并到客户端的 `mcpServers`。客户端会自动启动服务。如果找不到模块，请将 `python` 改为第 2 步所用解释器的完整路径。

```json
{
  "mcpServers": {
    "lightmem-omni": {
      "command": "python",
      "args": ["-m", "lightmem_mcp", "--transport", "stdio"],
      "env": {
        "LIGHTMEM_BASE_URL": "http://127.0.0.1:8000",
        "LIGHTMEM_WORKSPACE_ID": "my_desktop"
      }
    }
  }
}
```

如果选用 **Streamable HTTP**，先运行下方命令，再让客户端连接 `http://127.0.0.1:8765/mcp`。两种连接方式的配置见[客户端示例](examples/mcp_client_configs/generic_mcp_client.json)。

```bash
python -m lightmem_mcp --transport streamable-http --host 127.0.0.1 --port 8765
```

## 验证跨任务记忆

连接后应能看到 8 个工具。第一次可以记录报表的保存位置，结束任务后，在同一工作区开启新任务并询问保存路径。

| 工具 | 用途 |
| --- | --- |
| `start_memory_session` | 创建或继续使用工作区，取得本次的 `task_run_id` 和 `frame_upload_url`。 |
| `record_observation` | 记录指令、操作、结果或错误，可附截图。 |
| `finish_memory_session` | 结束记录并构建长期记忆。设为 `wait=false` 可立即返回。 |
| `get_memory_build_status` | 异步构建时检查进度及图谱是否就绪。 |
| `search_screen_memory` | 提问，查看时间戳、是否有证据（`evidence_available`）和证据引用（`evidence_refs`）。 |
| `get_recent_events` | 查看最近的操作及证据。 |
| `get_semantic_routines` | 从记忆图谱查找重复操作和偏好。 |
| `get_evidence_frames` | 用同一会话返回的签名引用调取截图，不接受文件路径。 |

偶尔附图时，直接向 `record_observation` 传入 `screenshot_base64`。连续采集时，用 [DesktopCaptureBridge](collectors/desktop_bridge.py) 通过 `POST /v2/sessions/{session_id}/frames` 上传，再将返回的 `payload_ref` 作为 `screenshot_ref` 传给记录工具。

## 服务配置

在 MCP 进程中设置以下变量。命令行的 `--base-url` 和 `--workspace-id` 优先。工作区 ID 用于选择数据，服务访问权限需单独配置。

| 环境变量 | 默认值或用法 |
| --- | --- |
| `LIGHTMEM_BASE_URL` | 后端地址，默认 `http://127.0.0.1:8000`。 |
| `LIGHTMEM_WORKSPACE_ID` | 跨任务复用的工作区 ID。 |
| `LIGHTMEM_MODEL_ID` | 可选，填写[后端能力列表](http://127.0.0.1:8000/v2/capabilities)中的模型 ID。 |
| `LIGHTMEM_API_TOKEN` | 可选的后端访问令牌，请勿写入共享文件。 |
| `LIGHTMEM_SESSION_ID`、`LIGHTMEM_STRICT_SESSION_PIN` | 指定会话 ID 并将后者设为 `1`，限制为该会话。 |
| `LIGHTMEM_REQUEST_TIMEOUT_S`、`LIGHTMEM_QUERY_TIMEOUT_S`、`LIGHTMEM_CONSOLIDATE_TIMEOUT_S` | 普通请求、查询和记忆构建的超时分别为 30、90 和 180 秒。 |
| `LIGHTMEM_MAX_EVIDENCE_FRAMES` | 每次默认返回最多 4 帧，可设为 1–8。 |

## 示例与测试

[Qwen Open Computer Use](examples/mcp_client_configs/qwen_open_computer_use.json) · [cua-driver demo](examples/cua_driver_dual_mcp_demo.py) · [trycua/cua](examples/mcp_client_configs/trycua_cua.json) · [OpenSky](examples/OPENSKY_INTEGRATION.md)

保持后端运行，在仓库根目录执行轨迹回放。脚本会启动独立的 stdio 服务，将截图和 JSON 报告写入本地。

```bash
python src/mcp/examples/replay_cua_trajectory.py \
  --base-url http://127.0.0.1:8000 \
  --save-evidence-dir ./evidence_out \
  --output-json ./benchmark_report.json
```

单元测试不需要启动实际后端。

```bash
python -m pip install pytest pytest-asyncio fastapi python-multipart
python -m pytest -v src/mcp/tests/test_mcp_server.py
```
