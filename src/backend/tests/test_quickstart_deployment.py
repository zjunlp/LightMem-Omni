"""Regression tests for Quick Start deployment, custom OpenAI models, Playground defaults, and graph readiness."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

BACKEND_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = BACKEND_ROOT.parents[1]
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))


def test_video_upload_respects_skip_asr_and_runs_module_from_backend_root(tmp_path, monkeypatch):
    import harnesses.em2mem_online.memory.long_term as online_memory
    import harnesses.em2mem_online.preprocess.evidence_builder as evidence_builder
    import harnesses.em2mem_online.preprocess.processor as online_processor
    import harnesses.em2mem_online.streaming.video_upload as uploads

    runtime_dir = tmp_path / "runtime"
    sessions_dir = runtime_dir / "online_sessions"
    sessions_dir.mkdir(parents=True)
    service = uploads.VideoUploadService(sessions_dir, runtime_dir, schedule=False)
    upload_id = "123456781234123412341234567890ab"
    import io

    state = service.receive(io.BytesIO(b"video"), "clip.mp4", upload_id)
    session = sessions_dir / state["session_id"]

    monkeypatch.setenv("EM2MEM_SKIP_ASR", "1")
    monkeypatch.setenv("EM2MEM_VLM_MODEL", "   ")
    monkeypatch.setenv("EM2MEM_MEMORY_MODEL", " ")
    monkeypatch.delenv("EM2MEM_EXTERNAL_OPENAI_MODEL", raising=False)
    monkeypatch.delenv("EM2MEM_MST_REFINE_MODEL", raising=False)
    monkeypatch.setenv("OPENAI_MODEL", "qwen3-vl-plus")

    seen: dict[str, object] = {}
    monkeypatch.setattr(uploads, "prepare_uploaded_video", lambda *_: {"duration_seconds": 3})
    monkeypatch.setattr(
        online_processor,
        "process_session",
        lambda *a, **kw: seen.update(skip_asr=kw["skip_asr"]),
    )

    def fake_evidence(*args, **kwargs):
        seen["vlm_model"] = kwargs["model"]
        path = session / "evidence.json"
        path.write_text(json.dumps([{"status": "final"}]), encoding="utf-8")
        return path, path

    def fake_memory(*args, **kwargs):
        seen["memory_model"] = kwargs["model_name"]
        mem_dir = session / "em2mem"
        mem_dir.mkdir(exist_ok=True)
        cfg = mem_dir / "memory_config.json"
        cfg.write_text(
            json.dumps({"status": "memory_ready", "memory_version": 1, "retrieval_artifacts_ready": True}),
            encoding="utf-8",
        )
        return cfg

    def fake_subprocess(command, **kwargs):
        seen["cmd"] = command
        seen["cwd"] = kwargs.get("cwd")
        return SimpleNamespace(returncode=0, stderr="")

    monkeypatch.setattr(evidence_builder, "build_session_evidence", fake_evidence)
    monkeypatch.setattr(online_memory, "build_online_em2mem_memory", fake_memory)
    monkeypatch.setattr(uploads.subprocess, "run", fake_subprocess)

    uploads.build_uploaded_video(session, sessions_dir, runtime_dir, lambda *_: None)

    assert seen["skip_asr"] is True
    assert seen["vlm_model"] == "qwen3-vl-plus"
    assert seen["memory_model"] == "qwen3-vl-plus"
    assert seen["cmd"][:3] == [sys.executable, "-m", "harnesses.em2mem_online.workers.memory_worker_subprocess"]
    assert Path(seen["cwd"]).resolve() == BACKEND_ROOT.resolve()


def test_openai_provider_unblocks_non_model_dict_models_across_query_and_cache(tmp_path, monkeypatch):
    from em2mem.llm.openai_gpt import OpenAIModel
    from harnesses.em2mem_online.model_policy import openai_provider_enabled
    from harnesses.em2mem_online.preprocess.io_utils import write_json_atomic
    from harnesses.em2mem_online.query import query_engine as engine
    from harnesses.em2mem_online.reasoning.llm_config import answer_openai_client_kwargs

    for key in (
        "EM2MEM_QUERY_RETRIEVER_MODEL",
        "EM2MEM_QUERY_LLM_MODEL",
        "EM2MEM_QUERY_RESPOND_MODEL",
        "EM2MEM_RESPOND_MODEL",
        "OPENAI_MODEL",
        "EM2MEM_MEMORY_MODEL",
        "EM2MEM_LOCAL_LLM_ENABLED",
    ):
        monkeypatch.delenv(key, raising=False)

    monkeypatch.setenv("EM2MEM_MEMORY_PROVIDER", "OpenAI")
    monkeypatch.setenv("EM2MEM_MEMORY_MODEL", "qwen3-vl-plus")
    monkeypatch.setenv("EM2MEM_QUERY_RESPOND_MODEL", "qwen3-vl-plus")
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setenv("OPENAI_BASE_URL", "https://dashscope.example/v1")
    monkeypatch.setenv("EM2MEM_QUERY_STRICT_LOAD_ONLY", "0")

    assert openai_provider_enabled() is True
    assert answer_openai_client_kwargs().get("session_scoped") is True

    # OpenAIModel accepts non-MODEL_DICT model ID when session_scoped=True
    direct = OpenAIModel("qwen3-vl-plus", session_scoped=True, api_key="test-key", base_url="https://dashscope.example/v1")
    assert direct.model_name == "qwen3-vl-plus"

    # load_query_engine falls back retriever to memory model and sets session_scoped=True
    root = tmp_path / "s"
    event = dict(doc_id="d1", text="Desk check.", start_time="00000000", end_time="00003000", date="DAY1", keyframe_paths=[])
    write_json_atomic(root / "captions/s_30sec.json", [event])
    memory = Mock(embedding_model=None)
    llm_calls = []

    def capture_llm(**kwargs):
        llm_calls.append(kwargs)
        return SimpleNamespace(**kwargs)

    monkeypatch.setattr(engine, "_em2mem_classes", lambda *_: (object, capture_llm, object, Mock(return_value=memory), str))
    config = {
        "status": "memory_ready",
        "memory_version": 1,
        "query_rag_args": {
            "episodic_caption_root": "captions",
            "episodic_sidecar_root": "sidecars",
            "semantic_root": "semantic",
            "visual_root": "visual",
        },
    }
    write_json_atomic(root / "em2mem/memory_config.json", config)
    engine.load_query_engine("s", tmp_path)

    assert len(llm_calls) == 2
    assert llm_calls[0]["model_name"] == "qwen3-vl-plus"
    assert llm_calls[0]["session_scoped"] is True
    assert llm_calls[1]["model_name"] == "qwen3-vl-plus"
    assert llm_calls[1]["session_scoped"] is True


def test_playground_auto_registers_and_selects_configured_openai_model(tmp_path, monkeypatch):
    from bootstrap import build_platform_container

    monkeypatch.setenv("LIGHTMEM_MEDIA_ROOT", str(tmp_path / "sessions"))
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test")
    monkeypatch.setenv("OPENAI_BASE_URL", "https://gateway.example/v1")
    monkeypatch.delenv("EM2MEM_QUERY_RESPOND_MODEL", raising=False)
    monkeypatch.setenv("OPENAI_MODEL", "custom-vision-vlm")

    container = build_platform_container(db_path=tmp_path / "platform.sqlite3")
    try:
        desc = container.model_registry.get("custom-vision-vlm")
        assert desc is not None
        assert desc.provider == "openai_compatible"
        assert desc.available is True

        em2mem_caps = container.harness_registry.get_capabilities("em2mem_online")
        assert em2mem_caps is not None
        assert em2mem_caps.default_model == "custom-vision-vlm"

        ego_profile = container.session_service.profiles["ego_memory"]
        assert ego_profile["model"] == "custom-vision-vlm"
    finally:
        container.close()


def test_build_online_em2mem_memory_publishes_graph_and_semantic_versions(tmp_path, monkeypatch):
    from harnesses.em2mem_online.memory.long_term import build_online_em2mem_memory
    from harnesses.em2mem_online.memory.view.graph_service import LongTermMemoryGraphService

    monkeypatch.setenv("EM2MEM_MEMORY_GENERATION_BACKEND", "rule")
    monkeypatch.setenv("OPENAI_MODEL", "qwen3-vl-plus")
    monkeypatch.delenv("EM2MEM_MEMORY_MODEL", raising=False)
    monkeypatch.delenv("EM2MEM_QUERY_RESPOND_MODEL", raising=False)
    monkeypatch.delenv("EM2MEM_RESPOND_MODEL", raising=False)

    session_id = "video_testgraph"
    session_dir = tmp_path / session_id
    (session_dir / "evidence").mkdir(parents=True)
    (session_dir / "captions").mkdir(parents=True)
    (session_dir / "preprocess").mkdir(parents=True)
    (session_dir / "input.mp4").write_bytes(b"fake")

    evidence = [
        {
            "doc_id": f"session_{session_id}_seg_0",
            "segment_id": "seg_0",
            "start_time": 0.0,
            "end_time": 30.0,
            "fine_caption": "A person places a blue mug on the desk.",
            "scene": "office desk",
            "visual_objects": [{"name": "blue mug", "attributes": ["ceramic"]}],
            "main_actions": [{"action": "places", "actor": "person", "objects": ["blue mug"]}],
            "state_changes": [],
            "transcript": "",
            "transcript_segments": [],
            "keyframe_paths": [],
            "keyframe_captions": [],
            "status": "final",
        }
    ]
    (session_dir / "evidence/session_evidence.json").write_text(json.dumps(evidence), encoding="utf-8")
    (session_dir / "captions/session_30sec_captioned.json").write_text(json.dumps(evidence), encoding="utf-8")
    (session_dir / "preprocess/session_30sec.json").write_text(json.dumps(evidence), encoding="utf-8")
    (session_dir / "preprocess/segments_30s.json").write_text(json.dumps(evidence), encoding="utf-8")

    config_path = build_online_em2mem_memory(
        session_id=session_id,
        sessions_root=tmp_path,
        source="legacy_evidence",
        skip_visual_embedding=True,
        skip_semantic=False,
    )
    config = json.loads(config_path.read_text(encoding="utf-8"))

    assert config["memory_version"] == 1
    assert config["graph_version"] == 1
    assert config["latest_graph_ready_version"] == 1
    assert config["semantic_version"] == 1
    assert config["latest_semantic_ready_version"] == 1
    assert config["query_rag_args"]["retriever_model"] == "qwen3-vl-plus"
    assert config["query_rag_args"]["respond_model"] == "qwen3-vl-plus"

    graph_result = LongTermMemoryGraphService(tmp_path, session_id).load("30sec")
    assert graph_result.payload["status"] == "ok"


def test_reasoning_effort_fallback_recognizes_invalid_and_not_supported():
    from em2mem.llm.openai_gpt import _looks_like_unsupported_reasoning as core_check
    from harnesses.em2mem_online.memory.short_term.episodic_window_builder import (
        _looks_like_unsupported_reasoning as ep_check,
    )
    from harnesses.em2mem_online.memory.short_term.micro_event_refiner import (
        _looks_like_unsupported_reasoning as ref_check,
    )
    from harnesses.em2mem_online.preprocess.vlm_captioner import (
        _looks_like_unsupported_reasoning_effort as vlm_check,
    )
    from harnesses.em2mem_online.reasoning.llm_config import is_unsupported_reasoning_error
    from hipporag.llm.openai_gpt import _looks_like_unsupported_reasoning_effort as hippo_check

    class StatusError(RuntimeError):
        def __init__(self, status_code: int, message: str):
            super().__init__(message)
            self.status_code = status_code

    err_invalid = StatusError(400, "{'error': {'code': 'InvalidParameter', 'message': 'Invalid reasoning_effort value'}}")
    err_not_sup = StatusError(422, "Parameter reasoning_effort is not supported by this model")
    err_responses_api = StatusError(400, "Invalid value for reasoning.effort")
    err_auth_with_reasoning_model = StatusError(401, "Invalid API key for model deepseek-reasoning")
    err_untyped_auth = RuntimeError("Invalid API key for model deepseek-reasoning")
    err_server_500 = StatusError(500, "Internal error handling reasoning_effort")

    for fn in (is_unsupported_reasoning_error, core_check, ep_check, ref_check, vlm_check, hippo_check):
        assert fn is is_unsupported_reasoning_error
        assert fn(err_invalid) is True
        assert fn(err_not_sup) is True
        assert fn(err_responses_api) is True
        assert fn(err_auth_with_reasoning_model) is False
        assert fn(err_untyped_auth) is False
        assert fn(err_server_500) is False
