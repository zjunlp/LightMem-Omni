<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../../../figs/lockup_compact_omni_v3_dark.png">
    <img src="../../../../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

# LightMem-Omni · Rokid AI Glasses App

<p>
  <a href="../../../../README.md">← Back to LightMem-Omni</a> &nbsp;·&nbsp;
  <a href="https://github.com/zjunlp/LightMem-Omni/releases/tag/v1.0.0">Download APK</a> &nbsp;·&nbsp;
  <a href="https://lightmem-omni.zjukg.cn/">Live Demo</a> &nbsp;·&nbsp;
  <a href="../../../backend/README.md">Backend</a>
</p>

The app captures first-person frames and audio using CameraX and AudioRecord. Ask a preset or voice question on the glasses, or type in the [web companion](../../../../docs/scenarios/glasses.md) connected to the same backend.

## 🎬 Demonstration

<table>
  <tr>
    <td align="center" width="50%">
      <img src="assets/demo_slide7_cropped_for_emnlp_01.png" alt="Rokid AI Glass demo view showing a LightMem-Omni answer over the user's real-world scene" width="300" />
      <br><b>User perspective</b><br>An answer over the real-world scene
    </td>
    <td align="center" width="50%">
      <img src="assets/glass_1_01.png" alt="LightMem-Omni glasses UI showing an audio question, answer page, latency, and touch controls" width="300" />
      <br><b>Glasses app UI</b><br>Question, answer page, latency, and touch controls
    </td>
  </tr>
</table>

## 📱 Install The App

### Option 1 — Download the released APK

The released APK uses the hosted demo. To use your own server, build from source instead. Download `app-release.apk` from the [v1.0.0 release](https://github.com/zjunlp/LightMem-Omni/releases/download/v1.0.0/app-release.apk), then install it over ADB:

```bash
adb devices                       # confirm the glasses are visible
adb install -r app-release.apk
```

### Option 2 — Build from source

Set `API_BASE_URL` in [LightMemOmniConfig.kt](app/src/main/java/cn/zjukg/lightmem/glass/lightmem_omni/LightMemOmniConfig.kt) before building. With the [HTTPS proxy](../../web/deploy/README.md#https-requirement), use `https://your-domain.example.com/api` and check `/api/ping` from the device.

```bash
cd src/clients/glasses/rokid
./gradlew assembleDebug           # Windows: .\gradlew.bat assembleDebug
```

The debug APK is written to `app/build/outputs/apk/debug/app-debug.apk`:

```bash
adb install -r app/build/outputs/apk/debug/app-debug.apk
```

> [!WARNING]
> Release builds need a signing keystore, which is **not** included in this repository — only debug builds work out of the box.

## 🚀 Requirements

- Rokid AI Glass with ADB enabled and Android API level 31 or later.
- Android Studio, or the Android SDK command-line tools.
- A JDK compatible with the Android Gradle Plugin used by this project.
- A reachable LightMem-Omni backend API.

## 🕹️ Using The App

Launch it from the glasses launcher, or start it over ADB:

```bash
adb shell monkey -p cn.zjukg.lightmem.glass 1
```

The glasses have two control surfaces: a **touchpad** on the side of the temple arm, and a **physical button** near the front of the temple arm.

<img src="assets/glass_button.png" alt="The two control areas of the Rokid AI Glasses" width="400" />

After launching, you first see the welcome screen:

<img src="assets/welcome_page.png" alt="Welcome page of the app" width="260" />

Press and hold the touchpad to start a session. When the small text below the **“LightMem-Omni”** title shows a specific number of days, the app has connected to the backend; once the Answer section is ready, you can start asking questions:

<img src="assets/start_session.png" alt="After starting a session" width="260" />

For voice questions, [enable speech recognition](../../../../deploy/DOCKER.md#asr). To type instead, open `/#/collect` on the same deployment, select **Rokid Glass** and start to join the session.

<img src="assets/frontend_rokid.png" alt="Asking questions about the live glasses session from the web page" />

## ⌨️ Controls Reference

| Input | Action |
| :--- | :--- |
| Touchpad, one-finger long press | Start or stop the real-time capture session. |
| Touchpad, one-finger click (running) | Ask the currently selected preset question. |
| Touchpad, one-finger double click | Select the next preset question. |
| Touchpad, two-finger long press | Show the next answer page when an answer has multiple pages. |
| Physical temple button (running) | Start recording a voice question; press again to stop and submit it. |

## 🔧 Configuration

Backend endpoint, input mode, preset questions, and capture rates live in one file:

[`app/src/main/java/cn/zjukg/lightmem/glass/lightmem_omni/LightMemOmniConfig.kt`](app/src/main/java/cn/zjukg/lightmem/glass/lightmem_omni/LightMemOmniConfig.kt)

| Setting | Default | Notes |
| :--- | :--- | :--- |
| `API_BASE_URL` | `https://lightmem-omni.zjukg.cn/api` | Change this to your own backend. |
| `INPUT_MODE` | `rokid_frame_audio` | Matches the backend's Rokid adapter path. |
| `PRESET_QUESTIONS` | Four everyday questions | Edit the list to suit your scenario. |
| `FRAME_INTERVAL_MS` | `1000` | Frame upload cadence. |
| `AUDIO_CHUNK_MS` | `1000` | Audio chunk length. |
| `ANSWER_TTS_ENABLED` | `false` | Set `true` to speak answers aloud. |

The app calls `POST /rokid/stream/start` with `input_mode=rokid_frame_audio`. See the [stream contract](../../../backend/docs/online_stream_api_contract.md) for upload fields and timestamps.

## 📁 Project Layout

```text
src/clients/glasses/rokid/
  app/src/main/java/cn/zjukg/lightmem/glass/
    activities/main/            # Android entry activity
    activities/lightmem_omni/    # Glasses UI and session state
    camera/                     # CameraX binding helper
    input/                      # Rokid key and touchpad input dispatcher
    ui/design/                  # Glasses-oriented UI components
    ui/theme/                   # Compose theme
    lightmem_omni/               # API client, audio/image helpers
  app/src/main/AndroidManifest.xml
  gradle/libs.versions.toml
```

## 🔐 Permissions

The [manifest](app/src/main/AndroidManifest.xml) requests `CAMERA`, `RECORD_AUDIO` and `INTERNET`. Allow camera and microphone access on the glasses. Android automatic backup is disabled.
