<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../figs/lockup_compact_omni_v3_dark.png">
    <img src="../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

<p align="center">
  <a href="../README_zh.md">← 返回 LightMem-Omni</a> &nbsp;·&nbsp;
  <a href="memory_workspace.md"><b>English</b></a> &nbsp;·&nbsp; <b>简体中文</b>
</p>

# 🧠 记忆工作台

<a id="playground"></a>

## 不用 API Key 试问一次

本地服务已启动时，直接从第 1 步开始。首次使用可在仓库根目录运行以下命令，构建时需要联网下载依赖。

```bash
test -f .env || cp deploy/.env.example .env
docker compose up --build backend-api frontend
```

1. 打开[智能眼镜样例](http://localhost:8080/#/playground?harness=em2mem_online&source=sample&story=04)，切换到中文。选择 **EM²Mem Online** 和 **演示视频**。[源码启动](../deploy/SOURCE_zh.md)时将端口换成 5173。
2. 创建会话前，打开「实验配置」，在 **Backbone** 中选择 **Mock VLM (Offline Deterministic)**，再点「创建并打开会话」。
3. 发送 `上车前`。回复中应出现[样例说明](../src/clients/web/src/scenarios/everyday/stories.js)里的 **16:07** 和 **杭海城际地铁站**。

首次提问会提交样例说明和当前帧。`mock-vlm` 只匹配说明中的关键词，无法判断画面内容。出现 `No observations.` 时，检查界面语言、样例和关键词。公开站点可能隐藏该模型。配置文件中的 `EM2MEM_VISUAL_BACKEND=mock` 只控制视觉检索。

## 按任务选择页面

| 想做什么 | 页面 |
| --- | --- |
| 试用样例、对比模型 | `/#/playground` · [处理方式与模型选择](../src/backend/docs/platform_v2_zh.md) |
| 浏览四段实录或模拟驾驶 | `/#/scenarios` |
| 连接眼镜或了解浏览器采集 | `/#/devices` · [Rokid 指南](scenarios/glasses_zh.md) |
| 实时采集并提问 | `/#/collect` |
| 上传、回放视频并核对证据 | `/history-demo/` · [启动完整服务](../README_zh.md#quick-start) |
| 同时查看活跃的 Playground 会话和历史归档 | `/#/memory` |
| 查看归档图谱、修改事件、导入导出记忆 | `/memories/` |

**上传视频**需要后台进程。支持 MP4、MOV、M4V、WebM、MKV 和 AVI，单个文件不超过 95 MiB。等索引就绪后再提问。回答可引用整段视频，拖动进度条不会限定检索范围，需要时请把时间段写进问题。

## 查看和修改记忆

- 打开一条 30 秒事件，核对转写、关键帧和时间戳。后端支持时可重命名会话，原始媒体保持不变。
- 修改描述并保存后，系统会重建摘要、语义事实、图谱和索引。更新完成前，查询仍使用已发布版本。可回滚最近一次符合条件的修改。
- 导入 UTF-8 编码的 `.json` 或 `.txt` 文件会创建新会话，文件上限 10 MiB，最多 1,000 条。单条已发布记录可导出为 JSON，仅含文本和标注。详见[文件格式与构建状态](../src/backend/docs/memory_import_export.md)。

> 管理员模式仅在当前标签页解锁编辑控件。本地默认口令为 `lightmem-admin`，可通过 `window.__LIGHTMEM_ADMIN_CODE__` 修改。后端仍会检查版本和记录是否可编辑。

<div align="center">
  <img src="../figs/web_memory_studio.jpg" width="95%" alt="Memory Studio 界面：展示全局 M_lt 目录中各会话的 M_lt、情景、语义与视觉版本、活跃 Playground 会话入口及 Import Memory 导入按钮">
</div>

*Memory Studio（`/#/memory`）：集中查看活跃 Playground 会话与全局 `M_lt` 归档目录、导入文本记忆，并按会话打开各自的 `M_lt`、情景、语义与视觉版本。*

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../figs/graph_visualize_dark.png">
    <img src="../figs/graph_visualize.png" width="100%" alt="情景图谱按事件时间轴展开并显示实体，右侧为边宽体现支持度的语义事实图谱">
  </picture>
</div>

*双图并行展示。情景图谱按事件时间轴布局，选中事件即可展开相关实体；语义图谱保存稳定事实，连线粗细表示支持该关系的证据量。*

<table align="center">
  <tr>
    <td align="center" width="50%">
      <picture><source media="(prefers-color-scheme: dark)" srcset="../figs/episodic_dark.png"><img src="../figs/episodic.png" width="100%" alt="展开后的情景事件：包含描述、视觉摘要、场景与视觉对象"></picture>
      <br><b>展开任意事件</b><br>描述、视觉摘要、场景<br>以及所含对象
    </td>
    <td align="center" width="50%">
      <picture><source media="(prefers-color-scheme: dark)" srcset="../figs/graph_dark.png"><img src="../figs/graph.png" width="100%" alt="会话记忆记录：显示各层级计数、就绪状态与 JSON 导出按钮"></picture>
      <br><b>查看记忆记录</b><br>各层级数量、就绪标签<br>与一键 JSON 导出
    </td>
  </tr>
</table>

[前端指南](../src/clients/web/README.md) · [后端配置](../src/backend/README.md)
