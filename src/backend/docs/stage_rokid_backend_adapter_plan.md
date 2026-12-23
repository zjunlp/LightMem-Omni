# Stage Rokid Backend Adapter Plan

The [Android app](../../clients/glasses/rokid/README.md) captures frames and audio and uploads them over HTTP. The backend uses the same memory, transcription and question pipeline as browser capture. See the [current stream contract](online_stream_api_contract.md) for tested requests.

## Connector Recommendations

- Video: upload JPEG or WebP frames. Recommended first version: JPEG, width around 640 px, quality around 75, 1 FPS.
- Audio: upload WAV 16 kHz mono chunks around 1000 ms. Raw `pcm_s16le` is supported when `sample_rate`, `channels`, and `sample_width=2` are provided, but WAV is simpler and preferred.
- Timestamps: use the same stream origin for video and audio:

```text
relative_ts_ms = Android SystemClock.elapsedRealtime() - streamStartElapsedMs
```

If the SDK provides `NV21`, convert `NV21 -> JPEG` inside the connector before upload. Backend raw `NV21` support is optional and currently disabled with a clear error message.

## Status State

Rokid sessions write a lightweight `stream/rokid_state.json`:

```json
{
  "input_mode": "rokid_frame_audio",
  "device_type": "rokid",
  "transport": "phone_sdk",
  "timestamp_mode": "connector_relative_ts_ms",
  "latest_frame_relative_ts_ms": 12000,
  "latest_audio_relative_ts_ms": 11500,
  "timestamp_warnings": 0
}
```

`GET /rokid/{session_id}/status` exposes this as a `rokid` block and still includes the standard `frame_stream`, `audio_stream`, `frame_mst`, `memory`, and task blocks.
