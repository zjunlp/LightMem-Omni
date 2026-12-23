<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../figs/lockup_compact_omni_v3_dark.png">
    <img src="../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

<p align="center">
  <a href="../README.md">← Back to LightMem-Omni</a> &nbsp;·&nbsp;
  <b>English</b> &nbsp;·&nbsp; <a href="memory_workspace_zh.md"><b>简体中文</b></a>
</p>

# 🧠 Memory Workspace

<a id="playground"></a>

## Try a sample without an API key

If the local site is running, skip to step 1. Otherwise, run these commands from the repository root. The first build downloads dependencies.

```bash
test -f .env || cp deploy/.env.example .env
docker compose up --build backend-api frontend
```

1. Open the [smart glasses sample](http://localhost:8080/#/playground?harness=em2mem_online&source=sample&story=04) in English. Select **EM²Mem Online** and **Sample video**. For [source installs](../deploy/SOURCE.md) use port 5173.
2. Before creating a session, open **Settings → Backbone** and choose **Mock VLM (Offline Deterministic)**. Click **Create & Open Session**.
3. Send `passenger`. The reply should include **16:07** and **Hanghai Inter-city Metro Station** from the [sample note](../src/clients/web/src/scenarios/everyday/stories.js).

The first question submits the sample note and current frame. `mock-vlm` matches text keywords and does no visual reasoning. If you see `No observations.`, check the language, clip and keyword. Public sites may hide this model. The separate `EM2MEM_VISUAL_BACKEND=mock` setting controls visual retrieval.

## Choose a page

| Task | Page |
| --- | --- |
| Compare models or ask about sample footage | `/#/playground` · [Harness and model options](../src/backend/docs/platform_v2.md) |
| Browse four clips or simulate a drive | `/#/scenarios` |
| Set up glasses or browser capture | `/#/devices` · [Rokid guide](scenarios/glasses.md) |
| Capture live input and ask about it | `/#/collect` |
| Upload or replay a video and check the evidence | `/history-demo/` · [Start the full stack](../README.md#quick-start) |
| Find active Playground sessions and archives together | `/#/memory` |
| Browse archived graphs, edit events or transfer records | `/memories/` |

**Video uploads** require workers. Use an MP4, MOV, M4V, WebM, MKV or AVI file up to 95 MiB. Wait for indexing to finish. Answers can use the entire recording regardless of playback position. Include a time range in your question to narrow the search.

## Check and edit memories

- Open a 30-second event to check its transcript, keyframes and timestamps. Where supported, you can rename a session without changing the media.
- Save a correction to rebuild summaries, facts, graphs and indexes. Queries use the published version until the update is ready. You can roll back the latest eligible edit.
- Import a UTF-8 `.json` or `.txt` file (up to 10 MiB and 1,000 records) into a new session. Export a published record as JSON with text and annotations only. See [formats and build status](../src/backend/docs/memory_import_export.md).

> Administrator mode unlocks editing in the current tab. The local code defaults to `lightmem-admin` and can be set via `window.__LIGHTMEM_ADMIN_CODE__`. Backend version and edit checks still apply.

<div align="center">
  <img src="../figs/web_memory_studio.jpg" width="95%" alt="Memory Studio: global M_lt catalog listing sessions with M_lt, episodic, semantic and visual versions, active Playground sessions switcher, and Import Memory entry">
</div>

*Memory Studio (`/#/memory`): inspect active Playground sessions alongside the global `M_lt` catalog, import text memories, and open any session's `M_lt`, episodic, semantic and visual versions.*

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../figs/graph_visualize_dark.png">
    <img src="../figs/graph_visualize.png" width="100%" alt="The episodic graph laid out as an event timeline with entities expanded, beside the semantic graph of facts with support-weighted edges">
  </picture>
</div>

*Both graphs at once. The episodic graph lays a session out as an event timeline, and selecting an event expands its entities; the semantic graph holds the stable facts, with edge width showing how much evidence supports each relation.*

<table align="center">
  <tr>
    <td align="center" width="50%">
      <picture><source media="(prefers-color-scheme: dark)" srcset="../figs/episodic_dark.png"><img src="../figs/episodic.png" width="100%" alt="An episodic event opened to its description, visual summary, scene and visual objects"></picture>
      <br><b>Open any event</b><br>Description, visual summary, scene,<br>and the objects it contains
    </td>
    <td align="center" width="50%">
      <picture><source media="(prefers-color-scheme: dark)" srcset="../figs/graph_dark.png"><img src="../figs/graph.png" width="100%" alt="Session memory records with per-tier counts, readiness tags and a JSON export button"></picture>
      <br><b>Read the records</b><br>Per-tier counts, readiness,<br>and one-click JSON export
    </td>
  </tr>
</table>

[Web UI](../src/clients/web/README.md) · [Backend](../src/backend/README.md)
