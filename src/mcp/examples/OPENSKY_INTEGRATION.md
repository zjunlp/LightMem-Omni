# Integrating OpenSky (`saadkamal/opensky`) with LightMem-Omni MCP

Follow the [MCP setup](../README.md#quick-start) to start the backend and install the package. Run [the sidecar](opensky_memory_sidecar.py) alongside OpenSky from the repository root. It starts its own MCP client.

## Record and recall

1. Allow screen capture on the desktop running the script. Close sensitive windows. This command captures a screenshot every three seconds for 30 seconds, uploads the frames and requests consolidation.

   ```bash
   python src/mcp/examples/opensky_memory_sidecar.py record \
     --base-url http://127.0.0.1:8000 \
     --workspace-id opensky_user1 \
     --task-goal "Export quarterly report and sync to server" \
     --duration-s 30 --interval-s 3
   ```
2. Reuse the workspace to look up the report. Review the returned `opensky_custom_instructions` before adding it to OpenSky's instructions.

   ```bash
   python src/mcp/examples/opensky_memory_sidecar.py context \
     --base-url http://127.0.0.1:8000 \
     --workspace-id opensky_user1 \
     --query "Where was the Q4 report saved and what export settings do I prefer?"
   ```

## Using two MCP servers

If your OpenSky deployment exposes an MCP server, connect it and LightMem-Omni to the same host. Use LightMem-Omni to look up past actions, run approved desktop actions through OpenSky and record their results with `record_observation`. The [cua-driver example](cua_driver_dual_mcp_demo.py) shows this pattern with a different desktop client.
