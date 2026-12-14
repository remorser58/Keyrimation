# Keyring2api API

Use base URL `http://127.0.0.1:8093/v1`, owner key `~/.keyrimation/owner.key`, and model `keyring2api` (or canonical `keyrimation`).

## Owner endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | `/v1/models` | Product aliases and canonical `keyrimation` model |
| POST | `/v1/chat/completions` | OpenAI-compatible text chat completion (sync or buffered SSE) |
| POST | `/v1/responses` | OpenAI Responses API (sync, background, or streamed) |
| GET | `/v1/responses/resp_<uuid>` | Retrieve stored response |
| POST | `/v1/responses/resp_<uuid>/cancel` | Cancel background response |
| POST | `/v1/jobs` | Durable queued job submission (`Idempotency-Key` required) |
| GET | `/v1/jobs/<uuid>` | Poll job status (`?wait=0..25`) |
| POST | `/v1/jobs/<uuid>/cancel` | Cancel pending job |
| GET | `/v1/jobs/<uuid>/runs` | Command audit log for `exec` jobs |
| GET | `/v1/accounts` | Worker/device accounts and 5-hour dispatch counts |
| GET | `/v1/readiness` | Live bridge readiness, Jelly policy, and verification timestamp |
| GET | `/v1/device/status` | Live macOS/Android Keyring app readiness, Jelly gate and approval check |
| GET | `/v1/device/observe` | Current visible UI texts, buttons, Jelly gate and approval prompt |
| POST | `/v1/device/control` | Safe UI navigation action (`open_app`, `refresh`, `scroll_up`, `scroll_down`) |
| POST | `/v1/workspace/<action>` | Local bounded workspace action for owner MCP |
