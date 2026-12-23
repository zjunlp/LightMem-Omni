# Online Stream API Contract

Use these endpoints for the browser capture page and the [Rokid Android client](../../clients/glasses/rokid/README.md). For Playground sessions use the [v2 API](platform_v2.md#minimal-request-flow).

| Start endpoint | Accepted `input_mode` | HTTP frame and audio prefix |
| --- | --- | --- |
| `POST /stream/start` | `frame_audio_stream` (alias `frame_stream`), `chunk`, `live_pusher_rtmp`, `web_webrtc_whip` | `/stream/{session_id}` |
| `POST /rokid/stream/start` | `rokid_frame_audio`, `rokid_live_rtmp` | `/rokid/{session_id}` |

For ordinary HTTP capture, follow the [curl examples](../README.md#api-examples). Sending a Rokid mode to `/stream/start` returns an error.

## Rokid Start

The Android app captures frames and audio with CameraX and AudioRecord. Direct HTTP uploads require neither SRS nor a vendor SDK on the backend. To test the same API from Bash, start the backend and workers, then run the following command.

```bash
SESSION_ID=$(curl -fsS http://127.0.0.1:8000/rokid/stream/start \
  -H 'Content-Type: application/json' \
  -d '{"input_mode":"rokid_frame_audio"}' | python -c 'import sys,json; print(json.load(sys.stdin)["session_id"])')
echo "$SESSION_ID"
```

Use the returned `session_id` for uploads. Clients can also read `frame_upload_url` and `audio_upload_url` from the response. Replace the file paths below and choose either WAV or PCM for each audio chunk.

## Rokid Frame Upload

`POST /rokid/{session_id}/frame`

Multipart fields:

- `frame`: required file field
- `frame_index`: required integer; gaps are allowed
- `relative_ts_ms`: recommended for alignment (see [Timeline](#timeline-contract))
- `client_ts_ms`: optional wall-clock client timestamp
- `device_ts_ms` or `source_ts_ms`: optional device timestamp
- `format`: `jpg`, `jpeg`, `png`, `webp`; `nv21` returns a clear unsupported raw-frame error
- `source`: defaults to `rokid_sdk_video` for Rokid sessions
- `width`, `height`: optional metadata

Example:

```bash
curl -X POST http://127.0.0.1:8000/rokid/$SESSION_ID/frame \
  -F "frame=@/path/to/frame_001.jpg" \
  -F "frame_index=1" \
  -F "relative_ts_ms=1000" \
  -F "client_ts_ms=1710000000000" \
  -F "format=jpg" \
  -F "source=rokid_sdk_video"
```

Convert raw NV21 frames to JPEG or WebP before uploading. The server rejects raw NV21.

## Rokid Audio Upload

`POST /rokid/{session_id}/audio_chunk`

Multipart fields:

- `audio`: required file field
- `audio_index`: required integer; gaps are allowed
- `relative_ts_ms`: recommended for alignment (see [Timeline](#timeline-contract))
- `duration_ms`: recommended
- `format`: `wav`, `pcm`, `aac`, `m4a`, or `mp3`
- `sample_rate`: recommended, required for raw PCM
- `channels`: recommended, required for raw PCM
- `sample_width`: required for raw PCM; must be `2`
- `encoding`: raw PCM supports `pcm_s16le`
- `source`: defaults to `rokid_sdk_audio` for Rokid sessions

Example WAV upload:

```bash
curl -X POST http://127.0.0.1:8000/rokid/$SESSION_ID/audio_chunk \
  -F "audio=@/path/to/audio_001.wav" \
  -F "audio_index=1" \
  -F "relative_ts_ms=1000" \
  -F "duration_ms=1000" \
  -F "format=wav" \
  -F "sample_rate=16000" \
  -F "channels=1" \
  -F "source=rokid_sdk_audio"
```

Example raw PCM upload:

```bash
curl -X POST http://127.0.0.1:8000/rokid/$SESSION_ID/audio_chunk \
  -F "audio=@/path/to/audio_001.pcm" \
  -F "audio_index=1" \
  -F "relative_ts_ms=1000" \
  -F "duration_ms=1000" \
  -F "format=pcm" \
  -F "sample_rate=16000" \
  -F "channels=1" \
  -F "sample_width=2" \
  -F "encoding=pcm_s16le" \
  -F "source=rokid_sdk_audio"
```

Prefer 16 kHz mono WAV. The backend wraps `pcm_s16le` in WAV and buffers short slices in `stream/audio_buffer_index.json`. When ASR is enabled, the `stream_asr` worker transcribes grouped windows asynchronously.

### ASR window sizes

The [source template](../.env.example) configures five-second windows. When a variable is absent the [audio pipeline](../harnesses/em2mem_online/streaming/pipeline/audio_stream.py) uses its fallback value.

| Variable | Source template | Fallback |
| --- | ---: | ---: |
| `EM2MEM_AUDIO_ASR_WINDOW_MS` | 5000 | 3000 |
| `EM2MEM_AUDIO_ASR_HOP_MS` | 5000 | 3000 |
| `EM2MEM_AUDIO_ASR_MIN_WINDOW_MS` | 4500 | 2000 |
| `EM2MEM_AUDIO_ASR_FLUSH_MIN_MS` | 2000 | 1000 |
| `EM2MEM_AUDIO_ASR_MAX_WINDOW_MS` | 7000 | 4000 |
| `EM2MEM_AUDIO_ASR_MAX_PENDING_WINDOWS` | 3 | 5 |

At stream end, the remaining audio is queued if it reaches the flush minimum.

`stream/audio_chunks/` and `stream/audio_asr/windows/` are not one-to-one:

- `stream/audio_chunks/` contains the raw uploaded or live-ingested short slices.
- `stream/audio_asr/windows/` contains grouped ASR windows, concat manifests, temporary wav parts, window-level temporary sources, and final wav files.

Fragmented `.m4a`/`.mp4` chunks may not be independently decodable because only the first chunk has `ftyp`/`moov` initialization metadata while later chunks contain media fragments. The ASR worker first tries the normal per-chunk transcode path, then can fall back to a window-level source with an init segment for mp4-like audio containers.

## Timeline Contract

The connector must use one shared stream-start origin for frames and audio:

```text
relative_ts_ms = SystemClock.elapsedRealtime() - streamStartElapsedMs
```

`relative_ts_ms` is written into frame state, audio buffer state, ASR windows, current memory, and short-term frame events. If a timestamp is missing, the backend falls back to server receive elapsed time, clamps through existing monotonic stream logic, records a warning, and keeps accepting future media.

## Status and stop

Read `rokid.frames_received`, `rokid.audio_chunks_received`, timestamps and warnings to check ingestion. The status request is read-only. Both session types use the same stop endpoint. Pass an empty JSON object to use the defaults.

```bash
curl -fsS "http://127.0.0.1:8000/rokid/$SESSION_ID/status"
curl -fsS "http://127.0.0.1:8000/stream/$SESSION_ID/end" -H 'Content-Type: application/json' -d '{}'
```
