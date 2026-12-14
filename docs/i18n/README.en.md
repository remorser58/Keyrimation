# Keyrimation · Keyring2api (English Reference)

[English](../../README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) | [简体中文](README.zh-CN.md)

**Keyrimation (Keyring2api)** exposes [Keyring (`keyringapp.ai`, Levit Inc., `com.ilevit.pmf.pepper`)](https://keyringapp.ai/) as a local OpenAI-compatible HTTP/1.1 API (`/v1/chat/completions`, `/v1/responses`) and local/remote MCP gateway using only Python 3.10+ stdlib.

## Transports & Safety Policy

- `droid`: Android `adb` (`--adb-serial`) or remote [DroidPod](https://github.com/remorser58/droidpod) MCP (`--droidpod-url`, `--droidpod-key-file`).
- `aside`: Signed-in Aside Browser profile via `aside mcp --profile <UUID>`.
- `cdp`: Loopback Chrome/Chromium CDP WebSocket (`--cdp-port`, `--chrome-profile`).
- `macos`: macOS / iPhone Mirroring Accessibility (`osascript` JXA via stdin).
- `connector`: Remote worker / MCP queue with long-polling `reserve(wait=0..25)`, `--workspace`, and `sandbox-exec`.
- Default `free_quota_only` policy blocks paid Jelly consumption across both device and browser transports (`keyring_jelly_required`). Opt in only with `python3 -B keyring2api.py allow-jelly` while stopped.
