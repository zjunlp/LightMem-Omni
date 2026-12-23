# Stage 11W Live Media Ingest Plan

Current live media ingest accepts `live_pusher_rtmp` and `web_webrtc_whip` sessions, stores SRS/live source metadata, and uses `harnesses/em2mem_online/workers/live_ingest_worker.py` to pull media and call the shared realtime ingest adapters.

For Rokid RTMP use `POST /rokid/stream/start` with `rokid_live_rtmp`. The standard Android app uses direct HTTP uploads with `rokid_frame_audio` and does not need the live ingest worker.

See the [capture contract](online_stream_api_contract.md) for request paths, ASR windows and audio buffering. See [live deployment](../../../deploy/DOCKER.md#asr) for SRS and protocol settings.
