<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../figs/lockup_compact_omni_v3_dark.png">
    <img src="../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

<p align="center">
  <a href="../README.md">← Back to LightMem-Omni</a> &nbsp;·&nbsp;
  <a href="../README.md#quick-start">Quick Start</a> &nbsp;·&nbsp;
  <b>English</b> &nbsp;·&nbsp; <a href="video_replay_zh.md"><b>简体中文</b></a>
</p>

# 🎞️ Video Upload & Replay Guide

Upload any recorded video to build a complete three-tier multimodal memory (`M_cur → M_st → M_lt`) with episodic/semantic graphs, then replay the footage and ask memory-grounded questions with timestamped visual evidence.

> [!NOTE]
> Video uploads require both the API service and background workers. Start the stack first using [Docker Quick Start](../README.md#quick-start) or [Run from Source](../deploy/SOURCE.md).

---

## 1. Open the Video Replay Page

- **Docker stack:** open <http://localhost:8080/history-demo/>
- **Source dev server (Vite):** open <http://localhost:5173/history-demo/>

Check API health first at <http://localhost:8080/api/ping> (Docker) or <http://127.0.0.1:8000/ping> (source) — it should return `{"status": "ok"}`.

---

## 2. Upload a Video

1. Click **Upload video** on `/history-demo/` and choose a local video file.
2. **Supported formats:** `MP4`, `MOV`, `M4V`, `WebM`, `MKV`, `AVI`.
3. **File size limit:** up to **95 MiB** per upload.
4. **Recommended length:** at least **30 seconds** (ideally 1–3 minutes) so the pipeline closes at least one 30-second episodic window and builds long-term memory (`M_lt`) and graphs.

---

## 3. Wait for Memory & Index Construction

After upload, the backend processes the video asynchronously through:

1. **Preprocessing** — frame sampling (and optional speech transcription if ASR is enabled)
2. **Memory building** — 30-second short-term refinement (`M_st`) and long-term consolidation (`M_lt`)
3. **Retrieval indexing** — text (and optional visual) index construction & query warmup

> [!TIP]
> The upload task receipt is saved in the browser. Refreshing `/history-demo/` resumes status polling for the same upload without restarting it.

---

## 4. Replay & Ask Questions

Once the session status turns **ready**:

1. **Select the session** in `/history-demo/` to load its bound video player and memory view.
2. **Play, pause, or seek** freely — playback position and Q&A history are preserved.
3. **Ask a question** in the Q&A panel (for example: *"What happened at the start of the video?"* or *"Where was the bottle placed?"*).
4. **Verify evidence** — inspect the returned timestamps, captions, and keyframe thumbnails, and seek back to the exact moment in the video.

> [!IMPORTANT]
> **Playback position does not restrict retrieval.** Questions search the entire built memory of the selected session regardless of where the player cursor currently sits. To focus on a specific period, mention the time range explicitly in your question.

---

## 5. Inspect & Edit the Memory Graph

- Click the session's memory link (opens `/memories/?memory_session=<session-id>`) to view its **Episodic Graph** (event timeline + entities) and **Semantic Graph** (stable facts & routines).
- Open any 30-second record to check keyframes and transcripts, export a single record as JSON, or enter administrator mode to edit descriptions with versioning and rollback. See the [Memory Workspace guide](memory_workspace.md) for details.

---

## Troubleshooting

- **Upload stays queued or stalls:** verify workers are running (`docker compose logs -f backend-api backend-workers` for Docker, or `python -m scripts.monitor_online_pipeline --watch` and `src/backend/logs/` for source).
- **Spoken dialogue is not in the answer:** the minimal Quick Start disables ASR (`EM2MEM_SKIP_ASR=1`). To transcribe speech, enable ASR in [Docker Guide](../deploy/DOCKER.md#asr) or [Source Guide](../deploy/SOURCE.md).
- **Slow processing:** building memory calls your configured vision and embedding endpoints for sampled frames. See the [Docker troubleshooting table](../deploy/DOCKER.md#troubleshooting) for provider and batch-size tips.

---

[Memory Workspace](memory_workspace.md) · [Docker Guide](../deploy/DOCKER.md) · [Source Guide](../deploy/SOURCE.md) · [Web Frontend](../src/clients/web/README.md)
