# LightMem-Omni Application Wire Protocols

Version: `1.0.0`

These JSON Schemas describe shared data structures. For request URLs and examples, see the [v2 session API](../backend/docs/platform_v2.md#minimal-request-flow) and [HTTP capture API](../backend/docs/online_stream_api_contract.md).

## Schemas

- [`observation`](schemas/observation.schema.json) — Unified multimodal Observation envelope (`image`, `video`, `audio`, `text`, `sensor`) with source/arrival timestamps and clock domain ID.
- [`stream`](schemas/stream.schema.json) — Stream lifecycle and ingest ack / status contract.
- [`session`](schemas/session.schema.json) — Agent Session creation, frozen configuration snapshot, and bound harness metadata.
- [`capture_profile`](schemas/capture_profile.schema.json) — Client capture budget & telemetry feedback contract.
- [`capability`](schemas/capability.schema.json) — Harness, Model, and Transport capability descriptor for compatibility negotiation.
- [`memory`](schemas/memory.schema.json) — Capability-driven memory record envelope.
- [`event`](schemas/event.schema.json) — Session-scoped bidirectional agent event envelope (`agent.response`, `agent.proactive_alert`, `task.updated`, `memory.updated`, `stream.status`).
