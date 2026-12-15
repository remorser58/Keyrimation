# Keyring2api API (`v0.2.0`)

Check `GET /v1/readiness` before creating a turn. A blocked device can return HTTP 503 without queuing a new job. An identical keyed replay can still retrieve a previous job. A connector reports readiness for 60 seconds after worker activity. Set `X-Keyring-Jelly-Policy` to `free_quota_only` or `jelly_spend_opt_in` to require that policy at submission. A mismatch returns HTTP 409 with `keyring_transport_changed`.

A device reply requires the original message history followed by the exact outgoing user text and one assistant message. A DroidPod `screen_read` response must supply ordered `messages` with `role` and `text` or `content`. The new assistant message needs its own completion signal. DroidPod can supply `status: completed` or `complete: true`. Native bridges require a completion label on that answer. A progress bar disappearing or a pause in streaming cannot establish completion. A text-only notification or a reply with no matching question cannot complete a job. If the result is `uncertain`, inspect the original conversation before resuming. Do not submit it under another key.

Use base URL `http://127.0.0.1:8093/v1`, owner key `~/.keyrimation/owner.key`, and model `keyring2api` (or canonical `keyrimation`). Both HTTP listeners speak **HTTP/1.1 keep-alive** and return `X-Should-Retry: false` on errors and `202` pending results.

## Owner Endpoints (`8093`)

| Method | Path | Purpose |
|---|---|---|
| GET | `/v1/models` | Product aliases (`keyring2api`) and canonical `keyrimation` model |
| GET | `/v1/health` | Authenticated process health and version |
| GET | `/v1/capabilities` | Transport binding, limits, local MCP, browser session, and `keyring_jelly_policy` |
| POST | `/v1/chat/completions` | OpenAI-compatible text chat completion (sync or buffered SSE, `X-Worker-Account`) |
| POST | `/v1/responses` | OpenAI Responses API (sync, background, or streamed) |
| GET | `/v1/responses/resp_<uuid>` | Retrieve stored response |
| POST | `/v1/responses/resp_<uuid>/cancel` | Cancel background response |
| POST | `/v1/jobs` | Durable queued job submission (`Idempotency-Key` required) |
| GET | `/v1/jobs/<uuid>?wait=0..25` | Long-poll job status and output |
| POST | `/v1/jobs/<uuid>/cancel` | Cancel pending job |
| GET | `/v1/jobs/<uuid>/runs` | Command audit log for `exec` jobs |
| GET | `/v1/accounts` | Worker/device/browser accounts and 5-hour dispatch counts |
| POST | `/v1/accounts/<name>/pause\|resume` | Per-account hold control |
| GET | `/v1/quota` | Aggregate 5-hour quota and hold state |
| POST | `/v1/quota/keyrimation/pause\|resume` | Route-level hold control |
| GET | `/v1/readiness` | Live bridge readiness, `keyring_jelly_policy`, and `reply_seen_at` |
| GET | `/v1/device/status` | Live macOS, Android, Aside, or Chrome CDP readiness, Jelly gate and approval check |
| GET | `/v1/device/observe` | Current visible UI texts, buttons, Jelly gate and approval prompt |
| POST | `/v1/device/control` | Safe UI navigation action (`open_app`, `refresh`, `scroll_up`, `scroll_down`) |
| POST | `/v1/workspace/<action>` | Local bounded workspace action for owner MCP |

## Connector Endpoints (`8094`)

- `POST /mcp` & `POST /work/{action}`: Long-polling `reserve(wait=0..25)`, `receive`, `report`, optional `skill_read`, and scoped `workspace_*`.
