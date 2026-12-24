<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../figs/lockup_compact_omni_v3_dark.png">
    <img src="../../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

<p align="center">
  <a href="../../README.md">← Back to LightMem-Omni</a> &nbsp;·&nbsp;
  <a href="../../README.md#quick-start">Quick Start</a> &nbsp;·&nbsp;
  <b>English</b> &nbsp;·&nbsp; <a href="surveillance_zh.md"><b>简体中文</b></a>
</p>

# 📹 Scenario Guide: Surveillance & Monitoring Cameras

Turn continuous fixed-camera video streams or recorded surveillance clips into searchable, event-centric long-term memory (`M_cur → M_st → M_lt`) with timestamped visual evidence — without scanning hours of raw footage manually.

---

## What It Enables

| Capability | Example Question |
| :--- | :--- |
| **Delivery & visitor recall** | *"Did a courier leave a package by the entrance this afternoon? When?"* |
| **Object & vehicle tracking** | *"When did the white van pull into the loading bay, and how long did it stay?"* |
| **Time-range activity summary** | *"Summarize everyone who entered the lab between 18:00 and 21:00."* |
| **Routine & anomaly discovery** | *"What recurring activities usually happen near the doorway in the morning?"* |

---

## Demo

> [!NOTE]
> A dedicated surveillance camera demo video and camera-integration walkthrough are coming soon and will be added here.

---

## Try It Today

### Option 1 — Recorded Surveillance Clips (Video Replay)

Upload a recorded surveillance clip directly on `/history-demo/` to build 30-second episodic memories, long-term semantic graphs, and timestamped visual evidence.

- Follow the step-by-step [Video Upload & Replay Guide](../video_replay.md).

### Option 2 — Live Camera Stream Ingest (RTMP / WHIP via SRS)

LightMem-Omni includes an optional **SRS** live media ingest profile (`compose.yaml` profile `live`) that accepts RTMP and WHIP streams and feeds frames into the online memory pipeline:

1. Start the stack with the `live` profile (see [Docker Live Ingest](../../deploy/DOCKER.md#live-ingest)):
   ```bash
   docker compose --profile live up --build
   ```
2. Push a camera stream (for example via FFmpeg/OBS or an IP camera bridge) to the SRS RTMP/WHIP endpoint and bind it to a session using the [Online Stream API Contract](../../src/backend/docs/online_stream_api_contract.md).

---

## Related Docs

- [Video Upload & Replay Guide](../video_replay.md)
- [Memory Workspace & Graphs](../memory_workspace.md)
- [Docker Live Ingest & Deployment](../../deploy/DOCKER.md)
- [Online Stream API Contract](../../src/backend/docs/online_stream_api_contract.md)
