# Keyrimation · Keyring2api

[README.md](../../README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md)

**Keyrimation (Keyring2api)** is a zero-dependency Python 3.10+ local OpenAI-compatible HTTP gateway (`/v1/chat/completions`, `/v1/responses`) and local/remote MCP server for [Keyring (`keyringapp.ai`, `com.ilevit.pmf.pepper`)](https://keyringapp.ai/), supporting Android `adb` / `DroidPod` Remote MCP, macOS / iPhone Mirroring Accessibility, bounded workspace file tools, a paid Jelly consent gate (`free_quota_only` by default), and strict payment/action confirmation gates.

```sh
python3 -B keyring2api.py setup --backend droid --adb-serial SERIAL
python3 -B keyring2api.py serve
```

See [API.md](../../API.md), [OPERATIONS.md](../../OPERATIONS.md), and [WORKSPACE.md](../../WORKSPACE.md) for contracts and safety guarantees.
