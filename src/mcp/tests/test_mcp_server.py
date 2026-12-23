from __future__ import annotations

import base64
import io
import json
from pathlib import Path
import sys
from typing import Any

from fastapi import FastAPI, HTTPException, Request, UploadFile, File, Form
from fastapi.responses import Response
import httpx
from PIL import Image
import pytest

MCP_ROOT = Path(__file__).resolve().parents[1]
if str(MCP_ROOT) not in sys.path:
    sys.path.insert(0, str(MCP_ROOT))

from lightmem_mcp.client import LightMemBackendClient
from lightmem_mcp.config import LightMemMCPConfig
from lightmem_mcp.evidence import EvidenceRegistry
from lightmem_mcp.server import create_mcp_server


def _jpeg_bytes(color: tuple[int, int, int], size: tuple[int, int] = (1600, 900)) -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", size, color=color).save(buf, format="JPEG")
    return buf.getvalue()


def _build_fake_platform_v2_app() -> FastAPI:
    """Cross-platform in-memory LightMem-Omni Platform v2 stub faithfully matching /v2/* contracts."""
    app = FastAPI()
    workspaces: dict[str, str] = {}
    sessions: dict[str, dict[str, Any]] = {}
    events_by_sid: dict[str, list[dict[str, Any]]] = {}
    episodes_by_sid: dict[str, list[dict[str, Any]]] = {}
    media_by_sid: dict[str, dict[str, bytes]] = {}
    graphs_by_sid: dict[str, dict[str, Any]] = {}

    @app.post("/v2/sessions")
    async def create_session(request: Request):
        body = await request.json()
        ws = body.get("workspace_id")
        if ws and ws in workspaces:
            sid = workspaces[ws]
            sess = sessions[sid]
            sess["status"] = "running"
            sess["active"] = True
            return {"status": "ok", "session": {**sess, "resumed": True}}

        sid = f"sess_em2m_{len(sessions) + 1:04d}"
        sess = {
            "session_id": sid,
            "workspace_id": ws,
            "harness_id": body.get("harness_id", "em2mem_online"),
            "model_id": body.get("model_id", "gpt-4o-mini"),
            "status": "running",
            "active": True,
            "resumed": False,
        }
        sessions[sid] = sess
        if ws:
            workspaces[ws] = sid
        events_by_sid[sid] = []
        episodes_by_sid[sid] = []
        media_by_sid[sid] = {}
        return {"status": "ok", "session": sess}

    @app.get("/v2/sessions/by-workspace/{workspace_id}")
    async def by_workspace(workspace_id: str):
        sid = workspaces.get(workspace_id)
        if not sid:
            raise HTTPException(404, "Workspace not found")
        return {"status": "ok", "session": sessions[sid]}

    @app.post("/v2/sessions/{sid}/resume")
    async def resume(sid: str):
        if sid not in sessions:
            raise HTTPException(404, "Session not found")
        sessions[sid]["status"] = "running"
        sessions[sid]["active"] = True
        return {"status": "ok", "session": {**sessions[sid], "resumed": True}}

    @app.post("/v2/sessions/{sid}/stop")
    async def stop(sid: str):
        if sid not in sessions:
            raise HTTPException(404, "Session not found")
        sessions[sid]["status"] = "stopped"
        sessions[sid]["active"] = False
        return {"status": "ok", "session": sessions[sid]}

    @app.post("/v2/sessions/{sid}/frames")
    async def upload_frame(sid: str, frame: UploadFile = File(...), sequence_id: int = Form(0)):
        if sid not in sessions:
            raise HTTPException(404, "Session not found")
        idx = len(media_by_sid[sid]) + 1
        rel = f"stream/frames/frame_{idx:06d}.jpg"
        media_by_sid[sid][rel] = await frame.read()
        return {"status": "ok", "ack": {"accepted": True, "status": "accepted"}, "payload_ref": rel}

    @app.post("/v2/sessions/{sid}/cua/observations")
    async def cua_obs(sid: str, request: Request):
        if sid not in sessions or not sessions[sid]["active"]:
            raise HTTPException(404, "Session not active")
        body = await request.json()
        frame_ref = body.get("screenshot_ref")
        if body.get("screenshot_base64"):
            raw = base64.b64decode(body["screenshot_base64"])
            idx = len(media_by_sid[sid]) + 1
            frame_ref = f"stream/frames/frame_{idx:06d}.jpg"
            media_by_sid[sid][frame_ref] = raw
        ev_idx = len(events_by_sid[sid]) + 1
        ts = float(ev_idx * 3.0)
        ev_id = f"note_{ev_idx:04d}"
        text = " ; ".join(
            bit
            for bit in (
                body.get("app"),
                body.get("instruction"),
                str(body.get("action") or ""),
                body.get("result"),
                body.get("summary"),
            )
            if bit
        )
        events_by_sid[sid].append(
            {
                "memory_id": ev_id,
                "session_id": sid,
                "tier": "M_st",
                "content": text,
                "payload_ref": frame_ref or "",
                "metadata": {
                    "start_time": ts,
                    "end_time": ts + 0.25,
                    "status": "refined",
                    "task_run_id": body.get("task_run_id"),
                    "cua_observation": {
                        "kind": body.get("kind"),
                        "app": body.get("app"),
                        "instruction": body.get("instruction"),
                        "action": body.get("action"),
                        "result": body.get("result"),
                    },
                    "keyframes": [{"timestamp": ts, "path": frame_ref}] if frame_ref else [],
                },
            }
        )
        return {
            "status": "ok",
            "ack": {"accepted": True, "status": "accepted"},
            "event_id": ev_id,
            "timeline_seconds": ts,
            "frame_ref": frame_ref,
        }

    @app.post("/v2/sessions/{sid}/memories/consolidate")
    async def consolidate(sid: str):
        if sid not in sessions:
            raise HTTPException(404, "Session not found")
        evs = events_by_sid[sid]
        ep_id = f"mst_ep_{len(episodes_by_sid[sid]) + 1:04d}"
        episodes_by_sid[sid].append({"episode_id": ep_id, "event_ids": [e["memory_id"] for e in evs]})
        first_frame = next((e["payload_ref"] for e in evs if e.get("payload_ref")), None)
        graphs_by_sid[sid] = {
            "schema_version": "1.0",
            "status": "ok",
            "session_id": sid,
            "memory_version": len(episodes_by_sid[sid]),
            "semantic": {
                "nodes": [
                    {"id": "ent_user", "kind": "entity", "label": "User"},
                    {"id": "ent_dir", "kind": "entity", "label": "/reports/q4_finance_2026.csv"},
                    {"id": "ent_csv", "kind": "entity", "label": "CSV Export Format"},
                ],
                "edges": [
                    {
                        "id": "fact_export_dir",
                        "kind": "semantic_fact",
                        "source": "ent_user",
                        "target": "ent_dir",
                        "relation": "exports quarterly finance reports to",
                        "habit_strength": "strong",
                        "support_count": 3,
                        "confidence": 0.92,
                        "support_days": ["DAY1", "DAY2"],
                        "support_doc_ids": [ep_id],
                        "support_event_ids": ["evt_1"],
                        "first_seen": {"date": "DAY1", "start_time": "09:00"},
                        "last_seen": {"date": "DAY2", "start_time": "14:00"},
                    },
                    {
                        "id": "fact_csv",
                        "kind": "semantic_fact",
                        "source": "ent_user",
                        "target": "ent_csv",
                        "relation": "prefers format",
                        "habit_strength": "medium",
                        "support_count": 2,
                        "confidence": 0.80,
                        "support_days": ["DAY1"],
                        "support_doc_ids": [ep_id],
                        "support_event_ids": ["evt_1"],
                    },
                ],
                "timeline": [],
            },
            "documents": {
                ep_id: {
                    "doc_id": ep_id,
                    "event_id": "evt_1",
                    "keyframes": (
                        [{"thumbnail_url": f"/session/{sid}/file?path={first_frame}", "timestamp_seconds": 3.0}]
                        if first_frame
                        else []
                    ),
                }
            },
        }
        return {
            "status": "ok",
            "session_id": sid,
            "consolidation": {
                "generated_episode_count": 1,
                "updated_em2mem": True,
                "em2mem_update_mode": "incremental_append",
            },
        }

    @app.get("/v2/sessions/{sid}/memories/status")
    async def mem_status(sid: str):
        if sid not in sessions:
            raise HTTPException(404, "Session not found")
        has_lt = len(episodes_by_sid[sid]) > 0
        return {
            "status": "ok",
            "session_id": sid,
            "exists": True,
            "active": sessions[sid]["active"],
            "m_cur_frames": len(media_by_sid[sid]),
            "m_st_events": len(events_by_sid[sid]),
            "m_lt_ready": has_lt,
            "memory_version": len(episodes_by_sid[sid]) if has_lt else None,
            "episodic_count": len(episodes_by_sid[sid]),
            "semantic_facts_count": len((graphs_by_sid.get(sid) or {}).get("semantic", {}).get("edges", [])),
        }

    @app.get("/v2/sessions/{sid}/memories")
    async def list_memories(sid: str, tier: str | None = None, limit: int = 100):
        if sid not in sessions:
            raise HTTPException(404, "Session not found")
        items = list(reversed(events_by_sid[sid]))[:limit]
        return {"status": "ok", "session_id": sid, "count": len(items), "memories": items}

    @app.get("/v2/sessions/{sid}/memories/graph")
    async def get_graph(sid: str, scale: str = "30sec"):
        if sid not in graphs_by_sid:
            raise HTTPException(503, "memory_graph_not_ready")
        return graphs_by_sid[sid]

    @app.post("/v2/sessions/{sid}/query")
    async def query_mem(sid: str, request: Request):
        if sid not in sessions:
            raise HTTPException(404, "Session not found")
        if not sessions[sid]["active"]:
            raise HTTPException(409, "Session is closed")
        body = await request.json()
        q = body["question"].lower()
        tokens = [t for t in q.replace("?", " ").split() if len(t) >= 3]
        matches = [
            e for e in events_by_sid[sid] if any(tok in e["content"].lower() for tok in tokens)
        ]
        if not matches:
            return {
                "status": "ok",
                "answer": "No observations.",
                "session_id": sid,
                "evidence": [],
                "latency_ms": 12.5,
                "metadata": {"retrieval_mode": "auto", "evidence_frames": []},
            }
        frames = [
            {"path": e["payload_ref"], "timestamp": e["metadata"]["start_time"], "memory_id": e["memory_id"]}
            for e in matches
            if e.get("payload_ref")
        ]
        return {
            "status": "ok",
            "answer": " | ".join(e["content"] for e in matches),
            "session_id": sid,
            "evidence": matches,
            "latency_ms": 18.4,
            "metadata": {"retrieval_mode": "hybrid", "evidence_frames": frames},
        }

    @app.get("/v2/sessions/{sid}/media/{payload_ref:path}")
    async def get_media(sid: str, payload_ref: str):
        raw = (media_by_sid.get(sid) or {}).get(payload_ref)
        if not raw:
            raise HTTPException(404, "Media not found")
        return Response(content=raw, media_type="image/jpeg")

    return app


@pytest.mark.asyncio
async def test_mcp_full_cross_task_loop_and_security():
    app = _build_fake_platform_v2_app()
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://lightmem.local") as http_client:
        cfg = LightMemMCPConfig(base_url="http://lightmem.local", default_image_max_width=640)
        backend = LightMemBackendClient(cfg, http_client=http_client)
        mcp_server, _ = create_mcp_server(config=cfg, backend_client=backend)

        # Verify all 8 tools are registered on MCP server
        tools = await mcp_server.list_tools()
        tool_names = {t.name for t in tools}
        assert tool_names == {
            "start_memory_session",
            "record_observation",
            "finish_memory_session",
            "get_memory_build_status",
            "search_screen_memory",
            "get_recent_events",
            "get_semantic_routines",
            "get_evidence_frames",
        }

        def _blocks(res: Any) -> list[Any]:
            if hasattr(res, "content"):
                return list(res.content)
            return list(res[0]) if isinstance(res, tuple) else list(res)

        async def call_json(name: str, args: dict[str, Any]) -> dict[str, Any]:
            blocks = _blocks(await mcp_server.call_tool(name, args))
            return json.loads(blocks[0].text)

        # 1. Task A starts workspace "alpha"
        s_a = await call_json("start_memory_session", {"workspace_id": "alpha", "task_run_id": "task_a"})
        assert s_a["status"] == "ok"
        assert s_a["resumed"] is False
        sid_a = s_a["session_id"]

        # Semantic graph before consolidation gracefully returns not_ready
        pre_graph = await call_json("get_semantic_routines", {"session_id": sid_a})
        assert pre_graph["ready"] is False

        # Upload screenshot via HTTP collector (outside MCP), then link via record_observation
        big_img = _jpeg_bytes((30, 140, 210), size=(1600, 900))
        up = await http_client.post(
            f"/v2/sessions/{sid_a}/frames",
            files={"frame": ("desktop.jpg", big_img, "image/jpeg")},
            data={"sequence_id": "1"},
        )
        assert up.status_code == 200
        frame_ref = up.json()["payload_ref"]

        obs_res = await call_json(
            "record_observation",
            {
                "app": "LibreOffice Calc",
                "instruction": "Export Q4 finance report",
                "action": {"type": "click", "target": "Export CSV"},
                "result": "Saved to /reports/q4_finance_2026.csv",
                "screenshot_ref": frame_ref,
            },
        )
        assert obs_res["accepted"] is True
        assert obs_res["evidence_ref"].startswith("evref:")

        # Finish Task A with consolidation + stop session
        fin = await call_json("finish_memory_session", {"consolidate": True, "wait": True, "stop_session": True})
        assert fin["status"] == "ok"
        assert fin["stopped"] is True
        assert fin["memory_status"]["m_lt_ready"] is True

        # 2. Workspace "beta" is strictly isolated
        s_beta = await call_json("start_memory_session", {"workspace_id": "beta", "task_run_id": "task_beta"})
        sid_beta = s_beta["session_id"]
        assert sid_beta != sid_a
        beta_search = await call_json("search_screen_memory", {"query": "Where is q4_finance_2026.csv?", "session_id": sid_beta})
        assert beta_search["found"] is False
        assert beta_search["evidence_available"] is False

        # Cross-session evidence_ref injection must be rejected!
        cross_frame_res = await mcp_server.call_tool(
            "get_evidence_frames",
            {"evidence_refs": [obs_res["evidence_ref"]], "session_id": sid_beta},
        )
        cross_meta = json.loads(_blocks(cross_frame_res)[0].text)
        assert cross_meta["available_count"] == 0
        assert "does not match" in cross_meta["frames"][0]["error"]

        # Arbitrary path traversal must be rejected!
        bad_path_res = await mcp_server.call_tool(
            "get_evidence_frames",
            {"evidence_refs": ["../../etc/passwd"], "session_id": sid_a},
        )
        bad_meta = json.loads(_blocks(bad_path_res)[0].text)
        assert bad_meta["available_count"] == 0
        assert "Invalid evidence_ref" in bad_meta["frames"][0]["error"]

        # 3. Task B resumes workspace "alpha" and recalls Task A + fetches downscaled ImageContent
        s_b = await call_json("start_memory_session", {"workspace_id": "alpha", "task_run_id": "task_b"})
        assert s_b["session_id"] == sid_a
        assert s_b["resumed"] is True

        search_b = await call_json("search_screen_memory", {"query": "Where was q4_finance_2026.csv exported?"})
        assert search_b["found"] is True
        assert "q4_finance_2026.csv" in search_b["answer"]
        assert search_b["evidence_available"] is True
        assert len(search_b["evidence_refs"]) >= 1

        # Fetch verifiable screen evidence frame and confirm downscaling (1600 -> 640px wide)
        frame_res = await mcp_server.call_tool(
            "get_evidence_frames",
            {"evidence_refs": search_b["evidence_refs"], "include_image": True, "max_width": 640},
        )
        blocks = _blocks(frame_res)
        meta = json.loads(blocks[0].text)
        assert meta["available_count"] == 1
        assert meta["frames"][0]["width"] == 640
        assert len(blocks) == 2
        assert blocks[1].type == "image"
        assert blocks[1].model_dump(by_alias=True)["mimeType"] == "image/jpeg"
        decoded_img = Image.open(io.BytesIO(base64.b64decode(blocks[1].data)))
        assert decoded_img.size[0] == 640

        # 4. Recent events and semantic routines
        recent = await call_json("get_recent_events", {"limit": 5, "task_run_id": "task_a"})
        assert recent["count"] == 1
        assert recent["events"][0]["cua_observation"]["app"] == "LibreOffice Calc"

        routines = await call_json("get_semantic_routines", {"query": "finance"})
        assert routines["ready"] is True
        assert routines["count"] == 1
        top = routines["routines"][0]
        assert top["head"] == "User"
        assert top["habit_strength"] == "strong"
        assert top["support_count"] == 3
        assert len(top["evidence_refs"]) == 1

        # 5. Unrelated query returns found=False cleanly
        miss = await call_json("search_screen_memory", {"query": "quantum teleportation submarine"})
        assert miss["found"] is False
        assert miss["evidence_available"] is False


def test_evidence_registry_rejects_tampered_and_unsafe_paths():
    reg = EvidenceRegistry()
    assert reg.mint(session_id="s1", raw_path="../../secret.jpg") is None
    assert reg.mint(session_id="s1", raw_path="/etc/passwd") is None
    assert reg.mint(session_id="s1", raw_path="stream/notes.txt") is None
    valid = reg.mint(session_id="s1", raw_path="stream/frames/frame_000001.jpg")
    assert valid is not None
    with pytest.raises(ValueError):
        reg.resolve(valid[:-4] + "dead", expected_session_id="s1")
    with pytest.raises(PermissionError):
        reg.resolve(valid, expected_session_id="s2")


@pytest.mark.asyncio
async def test_strict_session_pin_blocks_cross_session_access():
    app = _build_fake_platform_v2_app()
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://lightmem.local") as http_client:
        cfg = LightMemMCPConfig(
            base_url="http://lightmem.local",
            pinned_session_id="sess_pinned_only",
            strict_session_pin=True,
        )
        backend = LightMemBackendClient(cfg, http_client=http_client)
        mcp_server, _ = create_mcp_server(config=cfg, backend_client=backend)
        res = await mcp_server.call_tool(
            "search_screen_memory",
            {"query": "test", "session_id": "sess_other"},
        )
        blocks = list(res.content) if hasattr(res, "content") else list(res[0])
        payload = json.loads(blocks[0].text)
        assert payload["status"] == "error"
        assert payload["error_code"] == "session_scope_violation"


@pytest.mark.asyncio
async def test_desktop_capture_bridge_uploads_frame_and_returns_payload_ref():
    from collectors.desktop_bridge import DesktopCaptureBridge

    app = _build_fake_platform_v2_app()
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://lightmem.local") as http_client:
        create = await http_client.post("/v2/sessions", json={"workspace_id": "bridge_ws"})
        sid = create.json()["session"]["session_id"]

        bridge = DesktopCaptureBridge(f"http://lightmem.local/v2/sessions/{sid}/frames")
        bridge._client = http_client
        uploaded = await bridge.upload_frame(_jpeg_bytes((10, 200, 90), size=(320, 240)), filename="cap.jpg")
        assert uploaded["payload_ref"].startswith("stream/frames/frame_")
        assert uploaded["sequence_id"] == 1
        assert uploaded["upload_latency_ms"] >= 0.0


