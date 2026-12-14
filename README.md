# Keyrimation · Keyring2api (키링동화)

**English** | [한국어](docs/i18n/README.ko.md) | [日本語](docs/i18n/README.ja.md) | [简体中文](docs/i18n/README.zh-CN.md)

**Keyrimation (Keyring2api · 키링동화 · 키링2api)** exposes [Keyring (`keyringapp.ai`, Levit Inc., `com.ilevit.pmf.pepper`)](https://keyringapp.ai/) as a **local OpenAI-compatible HTTP API (`/v1/chat/completions`, `/v1/responses`)** and a **local/remote MCP server** with Android ADB / [DroidPod](https://github.com/remorser58/droidpod), macOS / iPhone Mirroring Accessibility, bounded workspace manipulation, and a **paid "젤리 (Jelly)" & irreversible action protection gate** — powered purely by Python 3.10+ standard library.

Related sibling projects:
- [Bot Hub (`bothub`)](https://github.com/remorser58/bothub): Unified local orchestrator and shared agent threads across providers and external bots.
- [Picklimation · Pickle2api (피클동화)](https://github.com/remorser58/Picklimation): Pickle local API & MCP bridge.
- [Musemation · Muse2api (뮺동화)](https://github.com/remorser58/Musemation): Meta Muse local API & MCP bridge.
- [Duetomation · Duet2api (듓동화)](https://github.com/remorser58/Duetomation): Claude Duet local API & MCP bridge.

## Start in terminal

```sh
python3 -B keyring2api.py
```

Non-interactive setup & serve examples:

```sh
# 1) Android (ADB or DroidPod Remote MCP for com.ilevit.pmf.pepper) + local workspace MCP
python3 -B keyring2api.py setup --backend droid --adb-serial EMULATOR_ID --workspace /abs/path/to/project --allow-write
python3 -B keyring2api.py serve

# 2) DroidPod Remote MCP
python3 -B keyring2api.py setup --backend droid --droidpod-url https://phone.example.com/mcp --droidpod-key-file ~/.keyrimation/droidpod.key
python3 -B keyring2api.py serve

# 3) macOS / iPhone Mirroring Accessibility bridge
python3 -B keyring2api.py setup --backend macos
python3 -B keyring2api.py serve

# 4) Connector / Remote Worker mode (macOS & Linux)
python3 -B keyring2api.py setup --backend connector --workspace /abs/path/to/project --allow-write --allow-exec
python3 -B keyring2api.py serve
```

## Paid "젤리 (Jelly)" & Action-Approval Protection Gate

By default (`free_quota_only`), Keyrimation **blocks paid Jelly consumption and top-up prompts** (`keyring_jelly_required` / `quota_exhausted`) so free daily quota exhaustion never silently burns paid Jelly. To explicitly opt in to Jelly spend while stopped (in-app purchases, cancellations, and phone/order confirmations ALWAYS remain blocked with `action_approval_required`):

```sh
python3 -B keyring2api.py allow-jelly
python3 -B keyring2api.py revoke-jelly
```

## Owner HTTP API & OpenAI Clients (`http://127.0.0.1:8093/v1`)

| Setting | Value |
|---|---|
| Base URL | `http://127.0.0.1:8093/v1` |
| Model ID | `keyring2api` or `keyrimation` |
| Owner Key | `~/.keyrimation/owner.key` |
| Endpoints | `/v1/chat/completions`, `/v1/responses`, `/v1/jobs`, `/v1/accounts`, `/v1/readiness`, `/v1/capabilities`, `/v1/device/*` |

## Local MCP Manipulation (`python3 -B client.py mcp`)

Generate the MCP config snippet with `python3 -B config.py omp`:
- **Device inspection & safe control**: `keyring_device_status`, `keyring_device_observe`, `keyring_device_control`, `keyring_device_send`
- **Queue tools**: `keyrimation_submit`, `keyrimation_get`, `keyrimation_cancel`, `keyrimation_runs`, `keyrimation_accounts`, `keyrimation_quota`
- **Bounded workspace tools** (when `--workspace` is enabled): `keyring_workspace_list`, `keyring_workspace_read`, `keyring_workspace_search`, `keyring_workspace_write`, `keyring_workspace_edit`, etc.
- **Safety guarantee**: Keyrimation **never** auto-clicks payment, Jelly purchase, order, booking, subscription-cancel, or call-confirmation prompts (`action_approval_required`).

## Offline Verification

```sh
python3 -B -m unittest discover -s tests -v
python3 -B tools/build_release.py --output /tmp/keyrimation-dist
```
