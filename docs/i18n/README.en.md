# Keyrimation · Keyring2api (킬동화)

[English](../../README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) | [简体中文](README.zh-CN.md)

**Keyrimation (킬동화)** connects [Keyring](https://keyringapp.ai/) to a local OpenAI-compatible API for Chat Completions and Responses, a Python CLI and an MCP server. Use [keyring2cli.py](../skills/keyring-cli/SKILL.md) to submit prompts, pipe text and attach files. Jelly spending is blocked by default. Requires Python 3.10+ on Windows, macOS or Linux.

For native Windows, see [PowerShell setup](../../README.md#native-windows-setup). Only macOS supports Keyring.app, iPhone Mirroring and command execution with `sandbox-exec`.

## Connection requirements

For local ADB, select ADB Keyboard (`com.android.adbkeyboard/.AdbIME`) on the intended device. The bridge checks the entered text before sending. Use DroidPod if you cannot enable that keyboard.

Browser modes are experimental. The public homepage is a download page. Use `--url` only with a signed-in chat on the provider’s domain that exposes author roles, a Send button and generation state. Check `status` before sending. CDP selects a debugging port, so use a separate port for each account.

Start the server, then run `python3 -B keyring2api.py status` in a second terminal. If `ready` is false, follow the returned `hint`. A connector needs an active worker polling for jobs.

- `droid`: Android `adb` (`--adb-serial`) or remote [DroidPod](https://github.com/remorser58/droidpod) MCP (`--droidpod-url`, `--droidpod-key-file`).
- `aside`: Signed-in Aside Browser profile via `aside mcp --profile <UUID>`.
- `cdp`: Loopback Chrome/Chromium CDP WebSocket (`--cdp-port`, `--chrome-profile`).
- `macos`: macOS / iPhone Mirroring Accessibility (`osascript` JXA via stdin).
- `connector`: Remote worker / MCP queue with long-polling `reserve(wait=0..25)`, `--workspace`, and optional macOS `sandbox-exec`.
- Default `free_quota_only` policy blocks paid Jelly consumption across both device and browser transports (`keyring_jelly_required`). Opt in only with `python3 -B keyring2api.py allow-jelly` while stopped.
