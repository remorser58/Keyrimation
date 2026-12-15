# Keyrimation · Keyring2api (키링동화 · 키링쫀쿠)

**English** | [한국어](docs/i18n/README.ko.md) | [日本語](docs/i18n/README.ja.md) | [简体中文](docs/i18n/README.zh-CN.md)

**Keyrimation (Keyring2api · 키링동화 · 키링쫀쿠)** exposes [Keyring (`keyringapp.ai`, Levit Inc., `com.ilevit.pmf.pepper`)](https://keyringapp.ai/) as a **local OpenAI-compatible HTTP/1.1 API (`/v1/chat/completions`, `/v1/responses`)** and a **local/remote MCP gateway** with a **paid "젤리 (Jelly)" & irreversible action protection gate** — powered purely by Python 3.10+ standard library.

## Connection requirements

For local ADB, select ADB Keyboard (`com.android.adbkeyboard/.AdbIME`) on the intended device. The bridge checks the entered text before sending. Use DroidPod if you cannot enable that keyboard.

Browser modes are experimental. The public homepage is a download page. Use `--url` only with a signed-in chat on the provider’s domain that exposes author roles, a Send button and generation state. Check `status` before sending. CDP selects a debugging port, so use a separate port for each account.

Start the server, then run `python3 -B keyring2api.py status` in a second terminal. If `ready` is false, follow the returned `hint`. A connector needs an active worker polling for jobs.
- **Android / DroidPod (`--backend droid`)**: Local `adb` UIAutomator or remote authenticated [DroidPod](https://github.com/remorser58/droidpod) MCP (`com.ilevit.pmf.pepper`).
- **Experimental browser modes**. Use an explicitly selected Aside profile or loopback CDP port with a compatible chat URL.
- **macOS**. Use Keyring.app or experiment with iPhone Mirroring when macOS exposes the chat through Accessibility.
- **Connector / Remote Worker (`--backend connector`)**: Long-polling (`/work/reserve?wait=...`) HTTP & MCP worker queue with bounded local workspace manipulation & `sandbox-exec`.

Related sibling projects:
- [Bot Hub (`bothub`)](https://github.com/remorser58/bothub): Unified local orchestrator and shared agent threads across providers and external bots.
- [Picklimation · Pickle2api (피클동화)](https://github.com/remorser58/Picklimation): Pickle local API & MCP bridge.
- [Musemation · Muse2api (뮺동화)](https://github.com/remorser58/Musemation): Meta Muse local API & MCP bridge.
- [Duetomation · Duet2api (듓동화)](https://github.com/remorser58/Duetomation): Claude Duet local API & MCP bridge.

## Interactive start

```sh
python3 -B keyring2api.py
```

Choose one backend below. Set each environment variable to its real value first. For a connector, start an MCP worker separately.

```sh
# 1) Android (ADB or DroidPod Remote MCP for com.ilevit.pmf.pepper)
python3 -B keyring2api.py setup --backend droid --adb-serial "$DEVICE_SERIAL"
python3 -B keyring2api.py serve

# 2) Experimental. Set CHAT_URL to the signed-in chat and ASIDE_UUID to the selected profile.
python3 -B keyring2api.py setup --backend aside --aside-profile "$ASIDE_UUID" --url "$CHAT_URL"
python3 -B keyring2api.py serve

# 3) Chrome CDP debugging port on loopback (`--remote-debugging-port=9222`)
python3 -B keyring2api.py setup --backend cdp --cdp-port 9222 --url "$CHAT_URL"
python3 -B keyring2api.py serve

# 4) iPhone Mirroring (experimental, keep the Keyring chat in front)
python3 -B keyring2api.py setup --backend macos --app-path "/System/Applications/iPhone Mirroring.app"
python3 -B keyring2api.py serve

# 5) Connector / Remote Worker mode (macOS & Linux)
python3 -B keyring2api.py setup --backend connector
python3 -B keyring2api.py serve
```

## Paid "젤리 (Jelly)" & Action-Approval Protection Gate

The default `free_quota_only` policy blocks detected Jelly prompts. Verify actual usage in the app. Finish or cancel pending device work and stop the server before opting in. Confirmations for purchases remain manual.

```sh
python3 -B keyring2api.py allow-jelly
python3 -B keyring2api.py revoke-jelly
```

## Owner HTTP API & OpenAI Clients (`http://127.0.0.1:8093/v1`)

| Setting | Value |
|---|---|
| Base URL | `http://127.0.0.1:8093/v1` |
| Model ID | `keyring2api` or `keyrimation` |
| Owner Key | `~/.keyrimation/owner.key` (`0600`) |
| Endpoints | `/v1/chat/completions`, `/v1/responses`, `/v1/jobs`, `/v1/accounts`, `/v1/quota`, `/v1/readiness`, `/v1/health`, `/v1/capabilities`, `/v1/device/*`, `/v1/workspace/*` |
| Transport | HTTP/1.1 persistent keep-alive, SQLite WAL + instant condition wakeup |

## Offline Verification & Release Build

```sh
python3 -B -m unittest discover -s tests -v
python3 -B config.py connector connector.example.com > connector.openapi.json
python3 -B tools/build_release.py --output /tmp/keyrimation-dist
```

## CLI (`keyring2cli.py`, 2cli)

Agent-native CLI wrapper around the local `keyring2api` / `server.py` owner API with piped stdin, `-f <file>` context, interactive REPL (`/observe`, `/device`, `/control`), and semantic exit codes (`0` OK, `1` error, `2` usage, `3` auth, `4` `keyring_jelly_required`/quota, `5` `action_approval_required`) — see [SKILL.md](docs/skills/keyring-cli/SKILL.md).

```sh
python3 -B keyring2cli.py install-cli --json   # Install ~/.local/bin/keyring
keyring status --json
keyring observe --json
keyring ask --json "Summarize recent activity"
git diff | keyring ask -f README.md --json "Review this change"
```
