<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../figs/lockup_compact_omni_v3_dark.png">
    <img src="../../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

<p align="center">
  <a href="../../README.md">← Back to LightMem-Omni</a> &nbsp;·&nbsp;
  <a href="../../README.md#quick-start">Quick Start</a> &nbsp;·&nbsp;
  <b>English</b> &nbsp;·&nbsp; <a href="glasses_zh.md"><b>简体中文</b></a>
</p>

# 👓 Scenario Guide: Rokid AI Glasses

Ask a preset or voice question on the glasses, or type in the browser while the glasses capture video frames and audio. Both use the same session.

<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="../../src/clients/glasses/rokid/assets/glass_1_01.png" width="250" alt="Asking a question on Rokid AI Glasses">
      <br><b>Hands-free on Rokid AI Glasses</b><br>Ask by voice or preset question
    </td>
    <td align="center" width="50%">
      <img src="../../src/clients/glasses/rokid/assets/demo_slide7_cropped_for_emnlp_01.png" width="250" alt="Memory-grounded answer over a real-world scene">
      <br><b>Answers grounded in memory</b><br>Timestamps + visual evidence
    </td>
  </tr>
  <tr>
    <td align="center" colspan="2">
      <img src="../../src/clients/glasses/rokid/assets/frontend_rokid.png" width="620" alt="Asking typed questions about the same live session from the web">
      <br><b>Same session on the web</b><br>Type questions when speaking isn't convenient
    </td>
  </tr>
</table>

## 📦 Install & Connect to a Backend

Use the released APK for the hosted demo. For your own server, [start the backend](../../README.md#quick-start) and build from source.

### Option 1 — Try our hosted demo server (prebuilt APK)

Download `app-release.apk` from the [v1.0.0 release](https://github.com/zjunlp/LightMem-Omni/releases/download/v1.0.0/app-release.apk) and install it over ADB:

```bash
adb devices                       # confirm the glasses are visible
adb install -r app-release.apk
```

> [!WARNING]
> The released `app-release.apk` has `API_BASE_URL` compiled in pointing to our hosted demo server (`https://lightmem-omni.zjukg.cn/api`) and **cannot** be switched to a self-hosted backend at runtime.

### Option 2 — Connect to your own self-hosted backend (build from source)

Requires a JDK compatible with the project's Android Gradle Plugin and the Android SDK (or Android Studio).

1. Edit `API_BASE_URL` in [`LightMemOmniConfig.kt`](../../src/clients/glasses/rokid/app/src/main/java/cn/zjukg/lightmem/glass/lightmem_omni/LightMemOmniConfig.kt) to use an HTTPS address reachable from the glasses. With the [web proxy](../../src/clients/web/deploy/README.md#https-requirement), use `https://your-domain.example.com/api` with your domain. Check `/api/ping` on that domain first.
2. Build and install the debug APK:

```bash
cd src/clients/glasses/rokid
./gradlew assembleDebug        # Windows: .\gradlew.bat assembleDebug
adb install -r app/build/outputs/apk/debug/app-debug.apk
```

> [!WARNING]
> Release builds need a signing keystore, which is **not** included in this repository — only debug builds work out of the box.

## 🕹️ Quick Controls Reference

Launch the app from the glasses launcher or over ADB (`adb shell monkey -p cn.zjukg.lightmem.glass 1`).

| Input | Action |
| :--- | :--- |
| Touchpad, one-finger long press | Start or stop the real-time capture session. |
| Touchpad, one-finger click (running) | Ask the currently selected preset question. |
| Touchpad, one-finger double click | Select the next preset question. |
| Touchpad, two-finger long press | Show the next answer page when an answer has multiple pages. |
| Physical temple button (running) | Start recording a voice question; press again to stop and submit it. |

> [!TIP]
> **Web companion mode** · Start capture on the glasses. Open `/#/collect` on the web UI connected to the same backend, select **Rokid Glass**, and start to join the session and type questions. From `/#/devices`, click **Collect & Ask** first. For voice questions, [enable speech recognition](../../deploy/DOCKER.md#asr) after the quick start.

## 🔗 Related Files & Docs

- Full Android project guide, UI walkthrough, permissions & config table: [`src/clients/glasses/rokid/README.md`](../../src/clients/glasses/rokid/README.md)
- Device profile config: [`configs/devices/rokid.yaml`](../../configs/devices/rokid.yaml)
- Backend deployment & Quick Start: [`README.md#quick-start`](../../README.md#quick-start)
