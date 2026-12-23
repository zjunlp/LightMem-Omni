<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../figs/lockup_compact_omni_v3_dark.png">
    <img src="../../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

<p align="center">
  <a href="../../README_zh.md">← 返回 LightMem-Omni</a> &nbsp;·&nbsp;
  <a href="../../README_zh.md#quick-start">快速开始</a> &nbsp;·&nbsp;
  <a href="glasses.md"><b>English</b></a> &nbsp;·&nbsp; <b>简体中文</b>
</p>

# 👓 场景指南：Rokid AI 眼镜

眼镜采集第一视角画面和声音。你可以在眼镜上选择预设问题、用语音提问，也可以在网页端加入同一会话打字提问。

<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="../../src/clients/glasses/rokid/assets/glass_1_01.png" width="250" alt="在 Rokid AI 眼镜上提问">
      <br><b>在眼镜上提问</b><br>支持语音提问或预设问题
    </td>
    <td align="center" width="50%">
      <img src="../../src/clients/glasses/rokid/assets/demo_slide7_cropped_for_emnlp_01.png" width="250" alt="基于真实场景记忆的回答">
      <br><b>查看回答依据</b><br>时间戳 + 视觉证据
    </td>
  </tr>
  <tr>
    <td align="center" colspan="2">
      <img src="../../src/clients/glasses/rokid/assets/frontend_rokid.png" width="620" alt="在网页端针对同一实时会话输入文字提问">
      <br><b>网页端共享同一会话</b><br>不便说话时可直接打字提问
    </td>
  </tr>
</table>

## 📦 安装与连接后端

体验官方演示可直接安装 APK。连接自己的服务器时，先[启动后端](../../README_zh.md#quick-start)，再按方式 2 编译。

### 方式 1 — 体验官方演示服务器（预编译 APK）

从 [v1.0.0 release](https://github.com/zjunlp/LightMem-Omni/releases/download/v1.0.0/app-release.apk) 下载 `app-release.apk`，通过 ADB 安装：

```bash
adb devices                       # 确认已识别到眼镜设备
adb install -r app-release.apk
```

> [!WARNING]
> 发布的 `app-release.apk` 固定连接官方演示服务器（`https://lightmem-omni.zjukg.cn/api`），**运行时无法切换到自托管后端**。

### 方式 2 — 连接自托管后端（从源码编译）

需要安装与项目 Android Gradle Plugin 兼容的 JDK 及 Android SDK（或 Android Studio）。

1. 修改 [`LightMemOmniConfig.kt`](../../src/clients/glasses/rokid/app/src/main/java/cn/zjukg/lightmem/glass/lightmem_omni/LightMemOmniConfig.kt) 中的 `API_BASE_URL`，请使用眼镜能访问的 HTTPS 地址。通过[网页反向代理](../../src/clients/web/deploy/README.md#https-requirement)连接时填写 `https://你的域名/api`。先访问同一域名的 `/api/ping` 检查服务。
2. 编译并安装 debug APK：

```bash
cd src/clients/glasses/rokid
./gradlew assembleDebug        # Windows: .\gradlew.bat assembleDebug
adb install -r app/build/outputs/apk/debug/app-debug.apk
```

> [!WARNING]
> Release 构建需要签名 keystore，仓库**未**包含该文件——开箱仅支持 debug 构建。

## 🕹️ 快捷操作参考

在眼镜启动器中打开应用，或通过 ADB 启动（`adb shell monkey -p cn.zjukg.lightmem.glass 1`）。

| 操作 | 功能 |
| :--- | :--- |
| 触控板，单指长按 | 开始或停止实时采集会话。 |
| 触控板，单指单击（运行中） | 发送当前选中的预设问题。 |
| 触控板，单指双击 | 切换到下一个预设问题。 |
| 触控板，双指长按 | 当回答有多页时，翻到下一页。 |
| 镜腿实体按键（运行中） | 开始录制语音问题；再次按下停止并提交。 |

> [!TIP]
> **网页协同模式**　先在眼镜上开始采集，再打开连接到同一后端的 `/#/collect`，选择 **Rokid Glass** 并启动，即可加入会话并打字提问。从 `/#/devices` 进入时，先点「采集与问答」。快速开始默认关闭语音识别，语音提问需另行[配置转写服务](../../deploy/DOCKER_zh.md#asr)。

## 🔗 相关文件与文档

- 完整 Android 工程说明、界面指引、权限与配置表：[`src/clients/glasses/rokid/README.md`](../../src/clients/glasses/rokid/README.md)
- 设备 Profile 配置：[`configs/devices/rokid.yaml`](../../configs/devices/rokid.yaml)
- 后端部署与快速开始：[`README_zh.md#quick-start`](../../README_zh.md#quick-start)
