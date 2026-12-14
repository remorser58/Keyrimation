# Keyrimation · Keyring2api (키링동화 · 키링2api)

[English](../../README.md) · **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md)

**Keyrimation (Keyring2api · 키링동화 · 키링2api)**는 [키링 (`keyringapp.ai`, Levit, `com.ilevit.pmf.pepper`)](https://keyringapp.ai/)을 **OpenAI 호환 로컬 HTTP API (`/v1/chat/completions`, `/v1/responses`)** 와 **로컬·원격 MCP 서버**로 노출하는 Python 3.10+ 표준 라이브러리 기반 브릿지입니다.

- **Android / DroidPod 제어 (`--backend droid`)**: 로컬 `adb` 또는 [DroidPod](https://github.com/remorser58/droidpod) 원격 MCP로 `com.ilevit.pmf.pepper` UI를 안전하게 조회하고 요청을 보냅니다.
- **macOS / iPhone 미러링 제어 (`--backend macos`)**: Apple Silicon macOS 앱 / iPhone 미러링 창 Accessibility(JXA stdin 파이프)를 지원합니다.
- **로컬 MCP 조작 (`python3 -B client.py mcp`)**: `keyring_device_status`, `keyring_device_observe`, `keyring_device_control`, `keyring_device_send` 및 `--workspace` 기반 `keyring_workspace_*` 도구로 로컬 프로젝트 파일·디바이스를 함께 다룹니다.
- **유료 젤리(Jelly) & 액션 승인 가드**: 기본 모드(`free_quota_only`)에서는 무료 한도 소진 후 유료 젤리 차감·충전 팝업(`keyring_jelly_required`)을 자동 차단합니다. `python3 -B keyring2api.py allow-jelly` 로 명시 허용할 수 있으며, 젤리 결제·주문·예약·구독 해지·전화 승인 팝업(`action_approval_required`)은 어떤 경우에도 절대 자동 승인하지 않습니다.
