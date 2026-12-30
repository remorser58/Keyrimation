# Keyrimation · Keyring2api (킬동화 · 킬쫀쿠)

**English** | [한국어](docs/i18n/README.ko.md) | [日本語](docs/i18n/README.ja.md) | [简体中文](docs/i18n/README.zh-CN.md)

<p align="center">
  <a href="https://keyringapp.ai/"><img src="keyring.webp" alt="Keyring characters gathered around a phone" width="80%"></a>
</p>

**Keyrimation (킬동화)** connects [Keyring](https://keyringapp.ai/) to a local OpenAI-compatible API for Chat Completions and Responses, a Python CLI and an MCP server. Use [keyring2cli.py](docs/skills/keyring-cli/SKILL.md) to submit prompts, pipe text and attach files. Jelly spending is blocked by default. Requires Python 3.10+ on Windows, macOS or Linux.

**킬동화(Keyrimation)**는 [키링(Keyring)](https://keyringapp.ai/)을 로컬 OpenAI 호환 API와 MCP 서버로 연결합니다. [keyring2cli.py](docs/skills/keyring-cli/SKILL.md)로 터미널에서 질문하거나 파일과 표준 입력을 함께 보낼 수 있습니다. 젤리 사용은 기본적으로 차단합니다. Windows, macOS, Linux에서 Python 3.10 이상으로 실행하며 외부 Python 패키지가 필요 없습니다.

## Connection requirements

For local ADB, select ADB Keyboard (`com.android.adbkeyboard/.AdbIME`) on the intended device. The bridge checks the entered text before sending. Use DroidPod if you cannot enable that keyboard.

Browser modes are experimental. The public homepage is a download page. Use `--url` only with a signed-in chat on the provider’s domain that exposes author roles, a Send button and generation state. Check `status` before sending. CDP selects a debugging port, so use a separate port for each account.

Start the server, then run `python3 -B keyring2api.py status` in a second terminal. If `ready` is false, follow the returned `hint`. A connector needs an active worker polling for jobs.
- **Android / DroidPod (`--backend droid`)**: Local `adb` UIAutomator or remote authenticated [DroidPod](https://github.com/remorser58/droidpod) MCP (`com.ilevit.pmf.pepper`).
- **Experimental browser modes**. Use an explicitly selected Aside profile or loopback CDP port with a compatible chat URL.
- **macOS**. Use Keyring.app or experiment with iPhone Mirroring when macOS exposes the chat through Accessibility.
- **Connector / Remote Worker (`--backend connector`)**: Long-polling (`/work/reserve?wait=...`) HTTP & MCP worker queue with bounded local workspace manipulation and optional macOS `sandbox-exec`.

Related sibling projects:
- [Bot Hub (`bothub`)](https://github.com/remorser58/bothub): Unified local orchestrator and shared agent threads across providers and external bots.
- [Picklimation · Pickle2api (핔동화)](https://github.com/remorser58/Picklimation): Pickle local API & MCP bridge.
- [Musemation · Muse2api (뮺동화)](https://github.com/remorser58/Musemation): Meta Muse local API & MCP bridge.
- [Duetomation · Duet2api (듓동화)](https://github.com/remorser58/Duetomation): Claude Duet local API & MCP bridge.

## Native Windows setup

Use PowerShell in the checkout with Python 3.10 or newer. The example uses the connector backend. Start a connector worker separately to process requests.

```powershell
python -B keyring2cli.py install-cli --json
$env:Path = "$HOME\.local\bin;$env:Path"
python -B keyring2api.py setup --backend connector
python -B keyring2api.py serve
```

Use `python -B keyring2api.py status` in a second terminal. The optional `keyring.cmd` launcher points to this checkout and interpreter. Add its folder to your user PATH for other terminals. Use Ctrl+C to stop the server. [Windows operating notes](OPERATIONS.md#native-windows) cover Android discovery, browser sessions, UTF-8 and private state.

On Windows, `cmd.exe` can expand `%TEMP%` and similar text in a `.cmd` argument, even from PowerShell. To keep the text literal, run `python -B keyring2cli.py ask 'Explain %TEMP%'` from the repository in PowerShell. For arbitrary input, pipe UTF-8 text to `python -B keyring2cli.py ask -`.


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

# 5) Connector / Remote Worker mode (Windows, macOS, Linux)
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
| Owner Key | `~/.keyrimation/owner.key` (Windows owner-only ACL or POSIX `0600`) |
| Endpoints | `/v1/chat/completions`, `/v1/responses`, `/v1/jobs`, `/v1/accounts`, `/v1/quota`, `/v1/readiness`, `/v1/health`, `/v1/capabilities`, `/v1/device/*`, `/v1/workspace/*` |
| Transport | HTTP/1.1 persistent keep-alive, SQLite WAL + instant condition wakeup |

## Offline Verification & Release Build

```sh
python3 -B -m unittest discover -s tests -v
python3 -B config.py connector connector.example.com > connector.openapi.json
python3 -B tools/build_release.py --output /tmp/keyrimation-dist
```

## CLI (`keyring2cli.py`, 2cli)

Start the Keyring2api server first. The [Keyring CLI guide](docs/skills/keyring-cli/SKILL.md) covers the interactive shell, files, standard input and exit codes. If `keyring` is already installed by another program, use `python3 -B keyring2cli.py` directly or choose a separate directory with `--bin-dir`.

```sh
python3 -B keyring2cli.py install-cli --json   # Install ~/.local/bin/keyring
keyring status --json
keyring observe --json
keyring ask --json "Summarize recent activity"
git diff | keyring ask -f README.md --json "Review this change"
```
