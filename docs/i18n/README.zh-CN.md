# Keyrimation · Keyring2api (킬동화) 简体中文

[English](../../README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) | **简体中文**

**Keyrimation (Keyring2api)** 使用纯 Python 3.10+ 标准库将 [Keyring (`keyringapp.ai`, `com.ilevit.pmf.pepper`)](https://keyringapp.ai/) 暴露为本地 OpenAI 兼容 HTTP/1.1 API (`/v1/chat/completions`, `/v1/responses`) 与本地/远程 MCP 网关。 可通过 [keyring2cli.py](../skills/keyring-cli/SKILL.md) 从终端提交问题和文件。

- 浏览器连接为实验功能。官网没有聊天输入框，请通过 `--url` 指定实际聊天页面。本地 ADB 需要在目标设备上选择 ADB Keyboard。
- **付费 Jelly 保护 (`free_quota_only`)**: 默认阻止付费 Jelly 扣费 (`keyring_jelly_required`)，支付/充值/预订/退订/通话确认均由人工亲自审批 (`action_approval_required`)。

```sh
python3 -B keyring2api.py
python3 -B -m unittest discover -s tests -v
```
