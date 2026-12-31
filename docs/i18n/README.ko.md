# Keyrimation · Keyring2api (킬동화 · 킬쫀쿠)

[English](../../README.md) · **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md)

**킬동화(Keyrimation)**는 [키링(Keyring)](https://keyringapp.ai/)을 로컬 OpenAI 호환 API와 MCP 서버로 연결합니다. [keyring2cli.py](../skills/keyring-cli/SKILL.md)로 터미널에서 질문하거나 파일과 표준 입력을 함께 보낼 수 있습니다. 젤리 사용은 기본적으로 차단합니다. Windows, macOS, Linux에서 Python 3.10 이상으로 실행하며 외부 Python 패키지가 필요 없습니다.

이 프로젝트는 [MIT 라이선스](../../LICENSE)로 배포됩니다. 관련 형제 저장소:
- [Bot Hub (`bothub`)](https://github.com/remorser58/bothub): 여러 2API 제공자와 봇을 하나의 로컬 작업 큐 및 공유 스레드로 통합하는 오케스트레이터
- [Picklimation · Pickle2api (핔동화)](https://github.com/remorser58/Picklimation): 피클(`pickle.com`, `com.pickle.client`) 로컬 API 및 MCP 브릿지
- [Musemation · Muse2api (뮺동화)](https://github.com/remorser58/Musemation): Meta Muse 로컬 API 및 MCP 브릿지
- [Duetomation · Duet2api (듓동화)](https://github.com/remorser58/Duetomation): Claude Duet 로컬 API 및 MCP 브릿지

---

Windows에서는 [PowerShell 설치 예시](../../README.md#native-windows-setup)를 참고하세요. `python3` 대신 `python`을 사용하며, `install-cli`는 `keyring.cmd`를 만듭니다. 앱 직접 제어, iPhone 미러링, `workspace_exec` 명령 실행은 macOS 전용입니다.

## 1. 연결 방식과 준비 조건

로컬 ADB를 쓰려면 `adb devices`에서 기기 번호를 확인하고 해당 기기에서 ADB Keyboard(`com.android.adbkeyboard/.AdbIME`)를 선택하세요. 입력 원문을 확인할 수 없으면 전송하지 않습니다. 키보드를 사용할 수 없으면 DroidPod를 선택하세요.

기기 화면에서 채팅 입력창을 식별할 수 있어야 합니다. 문의·검색 양식이나 전송 버튼만 있는 화면에서는 원문을 입력하지 않습니다. `device_composer_unavailable`이 표시되면 해당 앱의 채팅 화면을 전면에 열고 `status`를 다시 확인하세요.

웹 연결은 실험 기능입니다. 공개 홈페이지에는 채팅 입력창이 없습니다. 작성자와 생성 상태를 구분할 수 있는 실제 대화 주소가 있을 때만 `--url`로 지정하세요. CDP는 포트별로 연결하므로 계정마다 별도 포트가 필요합니다.

서버를 실행한 뒤 다른 터미널에서 `python3 -B keyring2api.py status`를 실행하세요. `ready`가 거짓이면 `hint`를 확인하세요. 커넥터는 최근 60초 안에 작업자가 접속해야 준비 상태가 됩니다. `uncertain`이면 앱에서 직전 요청을 확인한 뒤 재개하세요.

| 백엔드 (`--backend`) | 대상 환경 | 전달 방식 | 특징 |
|---|---|---|---|
| `droid` | Android `com.ilevit.pmf.pepper` | 로컬 `adb` UIAutomator 또는 원격 DroidPod MCP | USB 디버깅 및 폰 원격 제어 모두 지원 |
| `aside` | Aside Browser (`keyringapp.ai`) | `aside mcp --profile <UUID>` stdio JSON-RPC | 이미 로그인된 Aside 프로필에 전용 탭 1개 연결 |
| `cdp` | Chrome / Chromium (`keyringapp.ai`) | `127.0.0.1:<cdp-port>` HTTP + RFC 6455 WebSocket | 이미 열린 Chrome 디버깅 세션 직접 제어 |
| `macos` | macOS `Keyring.app` / iPhone 미러링 | `osascript` JXA stdin 파이프 (Accessibility) | 명령 인자(argv)로 프롬프트를 노출하지 않음 |
| `connector` | 원격 워커 / OMP / CLI | HTTP/1.1 & MCP 장기 폴링 (`wait=0..25`) | `--workspace` 파일 편집 지원, `sandbox-exec`는 macOS 전용 |

---

## 2. 유료 젤리(Jelly) 소진 방지 및 안전 게이트

기본 설정은 `free_quota_only`입니다. 화면에 유료 젤리 사용 안내가 감지되면 작업을 멈춥니다. 앱의 실제 잔액이나 차감 내역은 확인할 수 없습니다. 서버를 중지하고 대기 중인 기기 작업을 정리한 뒤에만 유료 사용을 허용할 수 있습니다.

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

처음 실행하면 설치된 앱과 연결된 Android 기기를 확인하고 커넥터를 포함한 선택지를 보여 줍니다. 웹 연결은 대화 주소를 지정했을 때만 메뉴에 나타납니다.

---

## 4. 자동화 / 비대화형 CLI 설정 (`setup` + `serve`)

```sh
# 1) Android ADB / DroidPod 원격 MCP
python3 -B keyring2api.py setup --backend droid --adb-serial "$DEVICE_SERIAL"
# USB ADB 대신 DroidPod를 쓰는 경우에만 실행
python3 -B keyring2api.py setup --backend droid --droidpod-url https://phone.example.com/mcp --droidpod-key-file ~/.keyrimation/droidpod.key
python3 -B keyring2api.py serve

# 2) Aside 브라우저 프로필 연결
aside host profiles --json
python3 -B keyring2api.py setup --backend aside --aside-profile "$ASIDE_UUID" --url "$CHAT_URL"
python3 -B keyring2api.py serve

# 3) Chrome CDP 웹 세션 연결
python3 -B keyring2api.py setup --backend cdp --cdp-port 9222 --url "$CHAT_URL"
python3 -B keyring2api.py serve

# 4) iPhone 미러링 (실험 기능, 키링 채팅을 전면에 띄우세요)
python3 -B keyring2api.py setup --backend macos --app-path "/System/Applications/iPhone Mirroring.app"
python3 -B keyring2api.py serve

# 5) 원격 커넥터 / 워커
python3 -B keyring2api.py setup --backend connector
python3 -B keyring2api.py serve
```

---

## 5. OpenAI 호환 HTTP/1.1 API (`http://127.0.0.1:8093/v1`)

| 항목 | 값 |
|---|---|
| Base URL | `http://127.0.0.1:8093/v1` |
| 모델 ID | `keyring2api` 또는 `keyrimation` |
| 인증 키 파일 | `~/.keyrimation/owner.key` (Windows 소유자 전용 ACL, POSIX `0600`) |
| Chat Completions | `POST /v1/chat/completions` (`stream=true`, `--keyless-chat`) |
| Responses API | `POST /v1/responses`, `GET /v1/responses/{id}`, `POST .../cancel` |
| 준비 상태 | `GET /v1/readiness` (`python3 -B keyring2api.py status`, `keyring_jelly_policy` 포함) |
| 디바이스/브라우저 조회 | `GET /v1/device/status`, `GET /v1/device/observe`, `POST /v1/device/control` |
| 작업 폴더 조작 | `POST /v1/workspace/{action}` |

### 다중 계정 풀 관리

서버를 중지한 뒤 현재 연결 방식에 맞는 명령 하나를 선택하세요. 동일한 기기나 프로필을 계정 두 개에 등록할 수 없습니다.
```sh
python3 -B keyring2api.py account-add --account phone2 --droidpod-url https://phone2.example.com/mcp --droidpod-key-file ~/.keyrimation/phone2.key
# Aside로 설정한 경우에만 실행
python3 -B keyring2api.py account-add --account web2 --aside-profile "$SECOND_UUID"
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

- SQLite WAL과 HTTP/1.1 연결 재사용을 지원합니다.

```sh
python3 -B keyring2api.py doctor
python3 -B -m unittest discover -s tests -v
python3 -B config.py connector connector.example.com > connector.openapi.json
python3 -B tools/build_release.py --output /tmp/keyrimation-dist
```
