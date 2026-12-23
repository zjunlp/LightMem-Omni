from __future__ import annotations

import base64
import json
from typing import Any

from mcp import types as mcp_types

try:
    from mcp.server.mcpserver import MCPServer as _BaseMCPServer
except ImportError:  # pragma: no cover - compatibility with mcp v1.x
    from mcp.server.fastmcp import FastMCP as _BaseMCPServer

from .client import LightMemBackendClient, LightMemBackendError
from .config import LightMemMCPConfig


def _json_text(payload: dict[str, Any]) -> str:
    return json.dumps(payload, ensure_ascii=False, indent=2)


def _make_image_content(raw_bytes: bytes, image_format: str) -> mcp_types.ImageContent:
    b64 = base64.b64encode(raw_bytes).decode("ascii")
    mime = f"image/{(image_format or 'jpeg').lower()}"
    if "mimeType" in mcp_types.ImageContent.model_fields:  # MCP SDK v1
        return mcp_types.ImageContent(type="image", data=b64, mimeType=mime)
    return mcp_types.ImageContent(type="image", data=b64, mime_type=mime)


def create_mcp_server(
    *,
    config: LightMemMCPConfig | None = None,
    backend_client: LightMemBackendClient | None = None,
    name: str = "lightmem-omni",
) -> tuple[Any, LightMemBackendClient]:
    """Create a configured LightMem-Omni MCP server exposing all 8 CUA memory tools."""
    cfg = config or LightMemMCPConfig.from_env()
    client = backend_client or LightMemBackendClient(cfg)
    mcp = _BaseMCPServer(name)

    @mcp.tool()
    async def start_memory_session(
        workspace_id: str | None = None,
        task_goal: str | None = None,
        task_run_id: str | None = None,
        harness_id: str | None = None,
        model_id: str | None = None,
        title: str | None = None,
    ) -> str:
        """Create or resume a persistent LightMem-Omni memory space for a CUA workspace.

        Call this at the beginning of a desktop task. Passing the same workspace_id across
        tasks shares long-term memory across tasks on a monotonic timeline, while different
        workspace_ids stay strictly isolated.
        """
        try:
            res = await client.start_memory_session(
                workspace_id=workspace_id,
                task_goal=task_goal,
                task_run_id=task_run_id,
                harness_id=harness_id,
                model_id=model_id,
                title=title,
            )
            return _json_text(res)
        except LightMemBackendError as exc:
            return _json_text(exc.to_dict())

    @mcp.tool()
    async def record_observation(
        instruction: str | None = None,
        action: dict[str, Any] | str | None = None,
        result: str | None = None,
        summary: str | None = None,
        kind: str = "agent_action",
        app: str | None = None,
        url: str | None = None,
        task_run_id: str | None = None,
        session_id: str | None = None,
        workspace_id: str | None = None,
        timestamp_ms: int | None = None,
        screenshot_ref: str | None = None,
        screenshot_base64: str | None = None,
        screenshot_encoding: str = "jpeg",
    ) -> str:
        """Record a structured CUA desktop action, error, or screen observation into memory.

        High-frequency screenshots should be uploaded directly to the HTTP frame endpoint
        returned by start_memory_session and linked here via screenshot_ref. Low-frequency
        screenshots may optionally be passed inline via screenshot_base64.
        """
        try:
            res = await client.record_observation(
                session_id=session_id,
                workspace_id=workspace_id,
                task_run_id=task_run_id,
                kind=kind,
                app=app,
                url=url,
                instruction=instruction,
                action=action,
                result=result,
                summary=summary,
                timestamp_ms=timestamp_ms,
                screenshot_ref=screenshot_ref,
                screenshot_base64=screenshot_base64,
                screenshot_encoding=screenshot_encoding,
            )
            return _json_text(res)
        except LightMemBackendError as exc:
            return _json_text(exc.to_dict())

    @mcp.tool()
    async def finish_memory_session(
        session_id: str | None = None,
        workspace_id: str | None = None,
        consolidate: bool = True,
        wait: bool = True,
        stop_session: bool = False,
        skip_semantic: bool = False,
        skip_visual_embedding: bool = False,
        backend: str = "auto",
        generation_backend: str | None = None,
    ) -> str:
        """Finalize the current task run and consolidate short-term events (M_st) into long-term memory (M_lt).

        Call this when a CUA task completes so the recorded trajectory becomes searchable in future tasks.
        """
        try:
            res = await client.finish_memory_session(
                session_id=session_id,
                workspace_id=workspace_id,
                consolidate=consolidate,
                wait=wait,
                stop_session=stop_session,
                skip_semantic=skip_semantic,
                skip_visual_embedding=skip_visual_embedding,
                backend=backend,
                generation_backend=generation_backend,
            )
            return _json_text(res)
        except LightMemBackendError as exc:
            return _json_text(exc.to_dict())

    @mcp.tool()
    async def get_memory_build_status(
        session_id: str | None = None,
        workspace_id: str | None = None,
    ) -> str:
        """Inspect ingestion, short-term refinement (M_st), and long-term consolidation (M_lt) status."""
        try:
            res = await client.get_memory_build_status(session_id=session_id, workspace_id=workspace_id)
            return _json_text(res)
        except LightMemBackendError as exc:
            return _json_text(exc.to_dict())

    @mcp.tool()
    async def search_screen_memory(
        query: str,
        session_id: str | None = None,
        workspace_id: str | None = None,
        mode: str = "auto",
        max_evidence: int = 5,
    ) -> str:
        """Search past desktop screen experiences and actions with natural language.

        Returns a concise answer, matched memory snippets with time ranges, and controlled
        evidence_refs that can be visually inspected with get_evidence_frames.
        """
        try:
            res = await client.search_screen_memory(
                query=query,
                session_id=session_id,
                workspace_id=workspace_id,
                mode=mode,
                max_evidence=max_evidence,
            )
            return _json_text(res)
        except LightMemBackendError as exc:
            return _json_text(exc.to_dict())

    @mcp.tool()
    async def get_recent_events(
        session_id: str | None = None,
        workspace_id: str | None = None,
        limit: int = 10,
        task_run_id: str | None = None,
        tier: str = "M_st",
    ) -> str:
        """List recent short-term desktop events (M_st) with timestamps, structured actions, and evidence_refs."""
        try:
            res = await client.get_recent_events(
                session_id=session_id,
                workspace_id=workspace_id,
                limit=limit,
                task_run_id=task_run_id,
                tier=tier,
            )
            return _json_text(res)
        except LightMemBackendError as exc:
            return _json_text(exc.to_dict())

    @mcp.tool()
    async def get_semantic_routines(
        query: str | None = None,
        session_id: str | None = None,
        workspace_id: str | None = None,
        min_support_count: int = 1,
        limit: int = 15,
    ) -> str:
        """Retrieve recurring user preferences, habits, and workflows from the long-term semantic memory graph."""
        try:
            res = await client.get_semantic_routines(
                session_id=session_id,
                workspace_id=workspace_id,
                query=query,
                min_support_count=min_support_count,
                limit=limit,
            )
            return _json_text(res)
        except LightMemBackendError as exc:
            return _json_text(exc.to_dict())

    @mcp.tool()
    async def get_evidence_frames(
        evidence_refs: list[str],
        session_id: str | None = None,
        workspace_id: str | None = None,
        include_image: bool = True,
        max_width: int = 1024,
    ) -> list[mcp_types.TextContent | mcp_types.ImageContent]:
        """Fetch verifiable screen evidence frames referenced by prior LightMem-Omni memory queries.

        Only controlled evidence_refs returned by search_screen_memory, get_recent_events,
        record_observation, or get_semantic_routines are accepted.
        """
        try:
            frames = await client.get_evidence_frames(
                evidence_refs=evidence_refs,
                session_id=session_id,
                workspace_id=workspace_id,
                include_image=include_image,
                max_width=max_width,
            )
        except LightMemBackendError as exc:
            return [mcp_types.TextContent(type="text", text=_json_text(exc.to_dict()))]

        blocks: list[mcp_types.TextContent | mcp_types.ImageContent] = [
            mcp_types.TextContent(
                type="text",
                text=_json_text(
                    {
                        "status": "ok",
                        "count": len(frames),
                        "available_count": sum(1 for f in frames if f.available),
                        "frames": [f.to_metadata() for f in frames],
                    }
                ),
            )
        ]
        if include_image:
            for frame in frames:
                if frame.available and frame.image_bytes:
                    blocks.append(_make_image_content(frame.image_bytes, frame.image_format or "jpeg"))
        return blocks

    return mcp, client
