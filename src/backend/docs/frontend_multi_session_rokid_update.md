# Multi-session capture in the web client

Keep the `session_id` and upload URLs returned by each start request. For separate devices, use the [multi-session API](multi_session_rokid_api_contract.md) and [upload examples](online_stream_api_contract.md).

| Source | Start request | Mode |
| --- | --- | --- |
| Phone or browser | `POST /stream/start` | `frame_audio_stream` |
| Glasses | `POST /rokid/stream/start` | `rokid_frame_audio` |
| Glasses using RTMP | `POST /rokid/stream/start` | `rokid_live_rtmp` |

A Rokid mode sent to `/stream/start` returns HTTP 400. A non-Rokid session sent to a Rokid upload endpoint returns HTTP 409. Check the stored mode and session ID before retrying. Use `POST /ask/{session_id}/stream` for [streaming answers](ask_streaming_frontend_contract.md).

## Frontend State Model

Recommended frontend state shape:

```ts
type DeviceKind = "phone" | "rokid" | "demo";

type ActiveSession = {
  sessionId: string;
  deviceKind: DeviceKind;
  ownerId?: string;
  deviceId?: string;
  inputMode?: string;
  frameUploadUrl?: string | null;
  audioUploadUrl?: string | null;
  statusUrl?: string;
  askStreamUrl: string;
};
```

Do not store a single global active session unless the UI explicitly only supports one tab/device. If the UI can show multiple devices, store a map:

```ts
Record<string, ActiveSession>
```

where the key can be `deviceKind:deviceId` or a backend `session_id`.

## Acceptance Tests

1. Start a phone stream and a Rokid stream at the same time.
2. Confirm phone uses `/stream/*` URLs and Rokid uses `/rokid/*` URLs.
3. Upload phone frames and Rokid frames concurrently.
4. Ask `/ask/{phone_session_id}/stream` and confirm it answers from phone session.
5. Ask `/ask/{rokid_session_id}/stream` and confirm it answers from Rokid session.
6. Confirm starting the Rokid stream does not make phone session return `inactive_session`.
7. Confirm `/stream/active` is not needed for the normal UI.
