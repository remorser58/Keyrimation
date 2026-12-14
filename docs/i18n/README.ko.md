# Keyrimation · Keyring2api (키링동화 · 키링쫀쿠)

[English](../../README.md) · **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md)

**Keyrimation(Keyring2api · 키링동화 · 키링쫀쿠)**는 (주)레빗의 AI 비서 서비스 [키링(`keyringapp.ai`, `com.ilevit.pmf.pepper`)](https://keyringapp.ai/)을 **로컬 OpenAI 호환 HTTP/1.1 API(`/v1/chat/completions`, `/v1/responses`)** 와 **로컬·원격 MCP 게이트웨이**로 연결하는 순수 Python 3.10+ 표준 라이브러리 프로젝트입니다. 외부 Python 패키지나 Node 설치 없이 바로 동작합니다.

이 프로젝트는 [MIT 라이선스](LICENSE)로 배포됩니다. 관련 형제 저장소:
- [Bot Hub (`bothub`)](https://github.com/remorser58/bothub): 여러 2API 제공자와 봇을 하나의 로컬 작업 큐 및 공유 스레드로 통합하는 오케스트레이터
- [Picklimation · Pickle2api (피클동화)](https://github.com/remorser58/Picklimation): 피클(`pickle.com`, `com.pickle.client`) 로컬 API 및 MCP 브릿지
- [Musemation · Muse2api (뮺동화)](https://github.com/remorser58/Musemation): Meta Muse 로컬 API 및 MCP 브릿지
- [Duetomation · Duet2api (듓동화)](https://github.com/remorser58/Duetomation): Claude Duet 로컬 API 및 MCP 브릿지

---

## 1. 지원하는 5가지 연결 백엔드

| 백엔드 (`--backend`) | 대상 환경 | 전달 방식 | 특징 |
|---|---|---|---|
| `droid` | Android `com.ilevit.pmf.pepper` | 로컬 `adb` UIAutomator 또는 원격 DroidPod MCP | USB 디버깅 및 폰 원격 제어 모두 지원 |
| `aside` | Aside Browser (`keyringapp.ai`) | `aside mcp --profile <UUID>` stdio JSON-RPC | 이미 로그인된 Aside 프로필에 전용 탭 1개 연결 |
| `cdp` | Chrome / Chromium (`keyringapp.ai`) | `127.0.0.1:<cdp-port>` HTTP + RFC 6455 WebSocket | 이미 열린 Chrome 디버깅 세션 직접 제어 |
| `macos` | macOS `Keyring.app` / iPhone 미러링 | `osascript` JXA stdin 파이프 (Accessibility) | 명령 인자(argv)로 프롬프트를 노출하지 않음 |
| `connector` | 원격 워커 / OMP / CLI | HTTP/1.1 & MCP 장기 폴링 (`wait=0..25`) | `--workspace` 파일 편집 및 `sandbox-exec` 지원 |

---

## 2. 유료 젤리(Jelly) 소진 방지 및 안전 게이트

Keyrimation은 **기본값(`free_quota_only`)에서 유료 젤리 소비 및 충전 화면을 차단**합니다 (`keyring_jelly_required` / `quota_exhausted`). Android/macOS 앱뿐 아니라 Aside/Chrome CDP 웹 세션에도 동일하게 `device_bridge.classify_texts(..., allow_jelly=...)` 규칙이 적용됩니다.

```sh
# 서버가 중지된 상태에서 유료 젤리 사용 허용 (결제·충전 승인 버튼은 여전히 자동 클릭 안 함)
python3 -B keyring2api.py allow-jelly

# 다시 무료 한도 전용 모드로 복귀 (기본값)
python3 -B keyring2api.py revoke-jelly
```

- **결제·젤리 구매·예약·구독 해지·전화 승인 (`action_approval_required`)**: 어떤 모드(`allow-jelly` 포함)에서도 결제 진행, 젤리 충전, 예약 확정, 해지, 통화 승인 버튼은 절대 자동으로 클릭하지 않습니다.

---

## 3. 터미널에서 바로 시작하기 (대화형 마법사)

```sh
python3 -B keyring2api.py
```

대화형 마법사가 연결된 ADB Android 기기, 실행 중인 Aside 프로필(`aside host profiles --json`), 열려 있는 Chrome CDP 디버깅 포트(`9222`/`9223`), macOS 앱을 자동 탐색하고 포트 충돌 시 빈 포트를 안내해 `~/.keyrimation/api-product.json`(`0600`)으로 저장한 뒤 실행합니다.

---

## 4. 자동화 / 비대화형 CLI 설정 (`setup` + `serve`)

```sh
# 1) Android ADB / DroidPod 원격 MCP
python3 -B keyring2api.py setup --backend droid --adb-serial <DEVICE_SERIAL>
python3 -B keyring2api.py setup --backend droid --droidpod-url https://phone.example.com/mcp --droidpod-key-file ~/.keyrimation/droidpod.key
python3 -B keyring2api.py serve

# 2) Aside 브라우저 프로필 연결
aside host profiles --json
python3 -B keyring2api.py setup --backend aside --aside-profile <ASIDE_UUID>
python3 -B keyring2api.py serve

# 3) Chrome CDP 웹 세션 연결
python3 -B keyring2api.py setup --backend cdp --cdp-port 9222 --chrome-profile "Profile 1"
python3 -B keyring2api.py serve

# 4) macOS / iPhone 미러링
python3 -B keyring2api.py setup --backend macos --workspace /abs/path/to/project --allow-write
python3 -B keyring2api.py serve

# 5) 원격 커넥터 / 워커
python3 -B keyring2api.py setup --backend connector --workspace /abs/path/to/project --allow-write --allow-exec
python3 -B keyring2api.py serve
```

---

## 5. OpenAI 호환 HTTP/1.1 API (`http://127.0.0.1:8093/v1`)

| 항목 | 값 |
|---|---|
| Base URL | `http://127.0.0.1:8093/v1` |
| 모델 ID | `keyring2api` 또는 `keyrimation` |
| 인증 키 파일 | `~/.keyrimation/owner.key` (`0600`) |
| Chat Completions | `POST /v1/chat/completions` (`stream=true`, `--keyless-chat`) |
| Responses API | `POST /v1/responses`, `GET /v1/responses/{id}`, `POST .../cancel` |
| 준비 상태 | `GET /v1/readiness` (`python3 -B keyring2api.py status`, `keyring_jelly_policy` 포함) |
| 디바이스/브라우저 조회 | `GET /v1/device/status`, `GET /v1/device/observe`, `POST /v1/device/control` |
| 작업 폴더 조작 | `POST /v1/workspace/{action}` |

### 다중 계정 풀 관리
```sh
python3 -B keyring2api.py account-add --account phone2 --droidpod-url https://phone2.example.com/mcp --droidpod-key-file ~/.keyrimation/phone2.key
python3 -B keyring2api.py account-add --account web2 --aside-profile <SECOND_UUID>
python3 -B keyring2api.py serve --account-cap 5 --dispatch-cap 10
```
- `X-Worker-Account` 헤더 또는 `POST /v1/jobs` `"account"` 필드로 특정 계정을 고정할 수 있습니다.

---

## 6. 로컬 MCP 도구 (`python3 -B client.py mcp`)

```sh
python3 -B config.py omp
```
- **작업 큐**: `keyrimation_submit`, `keyrimation_get`, `keyrimation_cancel`, `keyrimation_runs`, `keyrimation_accounts`, `keyrimation_quota`
- **디바이스/웹 제어**: `keyring_device_status`, `keyring_device_observe`, `keyring_device_control`, `keyring_device_send`
- **작업 폴더**: `keyring_workspace_list`, `keyring_workspace_read`, `keyring_workspace_search`, `keyring_workspace_write`, `keyring_workspace_edit`, `keyring_workspace_exec`

---

## 7. 성능 및 오프라인 검증

- **SQLite WAL + `busy_timeout=5000` + `Condition` 즉시 기상** + **HTTP/1.1 Keep-Alive**로 지연 없이 동작합니다.

```sh
python3 -B keyring2api.py doctor
python3 -B -m unittest discover -s tests -v
python3 -B config.py connector connector.example.com > connector.openapi.json
python3 -B tools/build_release.py --output /tmp/keyrimation-dist
```
