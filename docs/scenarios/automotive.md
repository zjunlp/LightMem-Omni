<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../figs/lockup_compact_omni_v3_dark.png">
    <img src="../../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

<p align="center">
  <a href="../../README.md">← Back to LightMem-Omni</a> &nbsp;·&nbsp;
  <a href="../../README.md#quick-start">Quick Start</a> &nbsp;·&nbsp;
  <b>English</b> &nbsp;·&nbsp; <a href="automotive_zh.md"><b>简体中文</b></a>
</p>

# 🚗 Scenario Guide: Automotive & Smart Cockpit

Bring continuous multimodal memory to in-vehicle assistants across cabin and road cameras (**DMS** driver view, **OMS** cabin view, and **Front** road view) together with vehicle state and long-term driver/passenger preferences.

---

## What It Enables

| Capability | Example Question |
| :--- | :--- |
| **Cabin item & passenger recall** | *"Where did the passenger put the backpack when getting into the car?"* |
| **Driver preference & proactive habits** | *"What cabin temperature and playlist do I usually prefer on weekday commutes?"* |
| **Multi-camera trip & road recall** | *"What happened at the service area stop earlier this evening?"* |
| **Multi-view synchronized context** | Combine DMS, OMS, and Front camera frames with simulated/telemetry signals on one timeline. |

---

## Demo

> [!NOTE]
> A dedicated real-world automotive / smart cockpit demo video is coming soon and will be added here.

---

## Try the Built-in Cockpit Simulator

The web frontend already includes a **Cockpit Simulator** for multi-view testing without real vehicle hardware:

1. Start the backend and web UI via [Docker Quick Start](../../README.md#quick-start) (or [Source Setup](../../deploy/SOURCE.md)).
2. Open the Cockpit Simulator in your browser:
   - **Docker:** <http://localhost:8080/#/playground?source=cockpit>
   - **Source (Vite):** <http://localhost:5173/#/playground?source=cockpit>
3. Switch between simulated trip contexts (**Commute**, **After work**, **Rest stop**) and accept or decline proactive suggestions (cabin temperature, evening playlist, rest-stop reminder).
4. *(Optional)* Attach **1–3 synchronized local videos** for **DMS · Driver**, **OMS · Cabin**, and **Front camera** (`H.264 MP4` recommended). Playback synchronizes across all active views.
5. Ask a question in the chat panel — asking pauses playback and sends the synchronized frames together with simulated cabin signals to the active session.

---

## Related Files & Docs

- Cockpit simulator frontend implementation: [`Cockpit.jsx`](../../src/clients/web/src/scenarios/automotive/Cockpit.jsx) · [`CameraGrid.jsx`](../../src/clients/web/src/scenarios/automotive/CameraGrid.jsx)
- Upload & replay recorded driving footage: [Video Replay Guide](../video_replay.md)
- Platform & Harness API: [`src/backend/docs/platform_v2.md`](../../src/backend/docs/platform_v2.md)
