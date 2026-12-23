# Optional legacy demo playback

For this repository's saved-video UI, use [video uploads and replay](../../clients/web/README.md#saved-video-replay-and-upload). The following notes apply only to deployments that supply the separate `demo.api` module. It is not bundled here.

## Check the deployment

Start the regular API with `bash scripts/start_api.sh` from `src/backend`. The [optional route loader](../api/em2mem/app_setup.py) attempts to import `demo.api` unless `EM2MEM_ENABLE_DEMO_ROUTES=0`. Check `/openapi.json` for `POST /demo/upload` before following these steps.

## Legacy frontend flow

### 1. Upload a video

Send `POST /demo/upload` as multipart form data. Use `video` for the file. Recommended options are `sample_fps=1`, `auto_prepare=true` and `enqueue_preprocess=false`. Save the session ID and URLs returned by the service.

```json
{
  "session_id": "demo_xxx",
  "video_url": "/demo/demo_xxx/video",
  "start_url": "/demo/demo_xxx/start",
  "tick_url": "/demo/demo_xxx/tick",
  "ask_stream_url": "/ask/demo_xxx/stream",
  "prepared": true,
  "duration": 30.0,
  "frame_count": 31,
  "preprocess_queued": false
}
```

### 2. Start playback

Set the player source to the returned `video_url`. For a path such as `/demo/demo_xxx/video` behind the same-origin `/api` proxy, prepend `/api` to keep the proxy prefix. When the user starts playback, send this request first.

```http
POST /demo/{session_id}/start
Content-Type: application/json

{
  "current_time": 0,
  "playback_speed": 1
}
```

Then call `video.play()`.

### 3. Synchronize the player before asking

Every 500–1,000 ms during playback and immediately before a question, post the player state to `tick_url`. Wait for the last update before asking about the current frame.

```js
const body = JSON.stringify({
  current_time: video.currentTime,
  paused: video.paused,
  playback_speed: video.playbackRate || 1
})
```

To ask about the current frame only, send a streaming request.

```http
POST /ask/{session_id}/stream
Content-Type: application/json

{
  "question": "现在画面里有什么？",
  "response_mode": "stream",
  "memory_mode": "auto",
  "use_current": true,
  "use_short_term": false,
  "use_long_term": false,
  "use_image_evidence": true
}
```

### 4. Handle replies and errors

Follow the [streaming response contract](ask_streaming_frontend_contract.md). If the stream closes before `done`, reset the loading state and offer a retry.

| Response | Check |
| --- | --- |
| `404` during upload | Confirm the optional module and routes are installed. |
| `409 not_ready` when asking | Check that the latest tick completed for this session. |
| `500` during upload | Check the backend message for a video preparation error. |
