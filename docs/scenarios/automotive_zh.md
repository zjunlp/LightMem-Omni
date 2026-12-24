<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../figs/lockup_compact_omni_v3_dark.png">
    <img src="../../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

<p align="center">
  <a href="../../README_zh.md">← 返回 LightMem-Omni</a> &nbsp;·&nbsp;
  <a href="../../README_zh.md#quick-start">快速开始</a> &nbsp;·&nbsp;
  <a href="automotive.md"><b>English</b></a> &nbsp;·&nbsp; <b>简体中文</b>
</p>

# 🚗 场景指南：智能汽车与座舱助手

为车载多模态助手提供持续记忆能力，融合 **DMS（驾驶员）**、**OMS（舱内）** 与 **前视摄像头** 多路画面，以及车辆状态和长期驾乘习惯记忆。

---

## 核心能力

| 场景能力 | 示例问题 |
| :--- | :--- |
| **舱内物品与乘员回忆** | “刚才乘客上车时把双肩包放哪儿了？” |
| **驾乘偏好与主动建议** | “工作日早高峰通勤时，我一般把空调和音乐设成什么？” |
| **行程与路况事件追溯** | “刚才在服务区停车休息的时候发生了什么？” |
| **多视角同步上下文** | 在同一时间轴融合 DMS、OMS、前视三路视频帧与车辆信号。 |

---

## 场景演示

> [!NOTE]
> 智能汽车 / 座舱场景实拍演示视频正在录制中，完成后将在此补充。

---

## 体验内置智能座舱模拟器

Web 前端已内置 **智能座舱模拟器（Cockpit Simulator）**，无需真实车机硬件即可体验多视角座舱交互：

1. 按 [Docker 快速开始](../../README_zh.md#quick-start)（或 [源码部署](../../deploy/SOURCE_zh.md)）启动前后端服务。
2. 在浏览器打开座舱模拟器：
   - **Docker：** <http://localhost:8080/#/playground?source=cockpit>
   - **源码（Vite）：** <http://localhost:5173/#/playground?source=cockpit>
3. 切换 **通勤 / 下班 / 休息** 三种模拟行程，确认或拒绝系统给出的主动建议（空调温度、晚间歌单、服务区休息提醒）。
4. *（可选）* 分别添加 **1–3 路本地视频**（DMS 驾驶员、OMS 舱内、前视摄像头，推荐 H.264 MP4），界面会按最短片段自动同步播放。
5. 在右侧提问——提问时会自动暂停同步播放，并将当前各路视角画面与模拟车辆信号一并提交给当前会话。

---

## 相关文件与文档

- 座舱模拟器前端实现：[`Cockpit.jsx`](../../src/clients/web/src/scenarios/automotive/Cockpit.jsx) · [`CameraGrid.jsx`](../../src/clients/web/src/scenarios/automotive/CameraGrid.jsx)
- 上传行车记录仪/舱内录像进行回放检索：[上传视频与回放教程](../video_replay_zh.md)
- 平台与 Harness 扩展文档：[`src/backend/docs/platform_v2_zh.md`](../../src/backend/docs/platform_v2_zh.md)
