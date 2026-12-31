"""Foreground bootstrap for Keyrimation. No credential export, remote registration or inference."""
import argparse
from datetime import datetime, timezone
import http.client
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
import webbrowser

import host_os
import private_state
import api_product
import client
import config
import omp_profile
import server
import targets
from ledger import is_device_transport


MODEL, = server.MODELS
ENV = MODEL.upper()
ACCOUNT = "https://keyringapp.ai/"


def valid_host(name):
    labels = name.split(".")
    return (len(name) <= 253 and len(labels) >= 2 and not labels[-1].isdigit()
            and all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", s)
                    for s in labels))


def cli():
    p = argparse.ArgumentParser(allow_abbrev=False, description="로컬 연결을 준비하고 전경에서 실행합니다.")
    action = p.add_mutually_exclusive_group()
    action.add_argument("--prepare", action="store_true", help="키와 설정 파일만 준비합니다.")
    action.add_argument("--check", action="store_true", help="모델 호출 없이 실행 중인 API를 확인합니다.")
    p.add_argument("--open", action="store_true", help="실행 시 공식 Keyring 페이지를 브라우저에서 엽니다.")
    p.add_argument("--omp-profile", action="store_true",
                   help="server.py omp-profile build로 만든 OMP 프로필을 작업마다 함께 전달합니다.")
    p.add_argument("--port", type=int, default=os.getenv(ENV + "_PORT"))
    p.add_argument("--worker-port", type=int, default=os.getenv(ENV + "_WORKER_PORT"))
    p.add_argument("--host", type=str.lower, help="이미 운영 중인 HTTPS 프록시의 DNS 이름")
    p.add_argument("--device-transport", choices=("macos", "droid", "aside", "cdp"))
    p.add_argument("--app-path")
    p.add_argument("--adb-serial")
    p.add_argument("--droidpod-url")
    p.add_argument("--droidpod-key-file")
    p.add_argument("--aside-profile")
    p.add_argument("--chrome-profile")
    p.add_argument("--cdp-port", type=int)
    p.add_argument("--browser-url")
    a = p.parse_args()
    a.home = Path(os.getenv(ENV + "_HOME") or server.DEFAULT_HOME).expanduser().absolute()
    if a.port is None or (a.worker_port is None and not a.check):
        api_product.listener_ports(a, api_product.read_config(a.home))
    if a.open and (a.check or a.prepare):
        p.error("--open은 서버를 시작할 때만 사용하세요.")
    if not 1 <= a.port <= 65535:
        p.error("API 포트 범위는 1~65535입니다.")
    if a.check:
        if a.host is not None or a.omp_profile or a.device_transport:
            p.error("--check에는 연결 설정을 지정하지 마세요.")
        return a
    if a.worker_port == a.port or not 1 <= a.worker_port <= 65535:
        p.error("별도의 작업자 포트를 1~65535에서 지정하세요.")
    if a.host is not None and not valid_host(a.host):
        p.error("스킴, 포트, 경로를 제외한 DNS 이름을 지정하세요.")
    return a


def read_fragment(path):
    try:
        raw, _ = host_os.read_private(path, 131072)
    except (OSError, host_os.NotPrivate):
        raise SystemExit("본인 전용 일반 파일만 사용하세요. 링크는 허용하지 않습니다.") from None
    return raw


# Fingerprints of shipped plain and profiled connectors, with the owner's host normalized.
EARLIER = frozenset({
    "afdbd749d69c7ef4e5f62850b53b1a0952a775e61903856f34ae66658836470d",
    "6d46e51489d048b99c5b580e504234d1d3a0590a16f69f95bba634ad15c8653e",
    "ea0773f1adee0c85af7515bdd677c15828e689075697d27404b9cb91add273c6",
    "b67a5afae748f1ae8d6b756535a62966b381c864708c32eac33cfc68034174a0",
    "12d8f52efaf1f8b043ba5365a6c5b7742426d7c78314aad96ba91bc67e8d6f65",
    "33748fb7d73e802bb7478e38355323a764f5cca50bc52bc9a9db26f10d82bd53",
})


def canonical(spec, host=None):
    if host is not None:
        spec = {**spec, "servers": [{**spec["servers"][0], "url": "https://" + host}, *spec["servers"][1:]]}
    return json.dumps(spec, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def fragment_update(path, data, *, preserve=False, alternates=()):
    if not os.path.lexists(path):
        return True, None
    raw = read_fragment(path)
    try:
        old = client.decode(raw)
        forms = [data]
        if path.name != "omp.json":
            url = old["servers"][0]["url"]
            if not url.startswith("https://") or not valid_host(url[8:]):
                raise ValueError
            forms += list(alternates)
            if preserve:
                for form in forms:
                    form["servers"][0]["url"] = url
        if canonical(old) == canonical(data):
            return False, raw
        if path.name == "omp.json":
            previous = old["mcpServers"][MODEL]
            launch = data["mcpServers"][MODEL]
            if (previous.get("args") != launch["args"] and
                    raw != (json.dumps(old, ensure_ascii=False, indent=2) + "\n").encode()):
                raise ValueError
            if not config.relocate_omp(previous, launch):
                raise ValueError
            if canonical(old) != canonical(data):
                raise ValueError
            if raw == (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode():
                return False, raw
        elif (canonical(old, "HOST") not in {canonical(form, "HOST") for form in forms}
              and hashlib.sha256(canonical(old, "HOST").encode()).hexdigest() not in EARLIER):
            raise ValueError
        return True, raw
    except (ValueError, KeyError, IndexError, TypeError, AttributeError, RecursionError):
        raise SystemExit(f"{path.name}이 변경되었거나 잘못된 형식입니다. 원본을 보존하고 중지합니다.") from None


def publish(path, data, previous):
    encoded = (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    with private_state.staged(path, encoded) as temp:
        if previous is None:
            os.link(temp, path)
            temp.unlink()
        else:
            if read_fragment(path) != previous:
                raise SystemExit("설정이 변경되어 덮어쓰지 않았습니다.")
            host_os.replace_file(temp, path)


def prepare(home, host, profiled=False):
    if profiled:
        try:
            omp_profile.load(str(home))
        except omp_profile.ProfileError as exc:
            raise SystemExit(str(exc)) from None
    server.private(home)
    lock = home / "server.lock"
    with server.instance(home):
        path = home / "jobs.sqlite3"
        staging = omp_profile.STAGING
        files = {f.name for f in home.iterdir()
                 if not (f.name.startswith(staging[0]) and f.name.endswith(staging[1]))}
        files -= {lock.name, omp_profile.FILE}
        required = {path.name} | {name + ".key" for name in server.KEYS}
        if files and not required <= files:
            raise SystemExit("기존 키 또는 작업 기록이 누락됐습니다. 원본을 복원하세요.")
        db = server.Ledger(path, create=not files)
        server.keys(home, create=not files)
        with db.tx(read_only=True) as conn:
            if conn.execute("SELECT 1 FROM jobs WHERE state IN ('queued','offered','running') LIMIT 1").fetchone():
                raise SystemExit("미완료 작업이 있어 중지합니다.")
        omp = home / "omp.json", config.omp()
        spec = home / "connector.openapi.json", config.connector(host or "connector.example.com", skills=profiled)
        other = config.connector(host or "connector.example.com", skills=not profiled)
        change_omp, old_omp = fragment_update(*omp)
        change_spec, old_spec = fragment_update(*spec, preserve=host is None, alternates=[other])
        if change_omp:
            if old_omp is not None:
                old = client.decode(old_omp)
                if old["mcpServers"][MODEL]["args"] != omp[1]["mcpServers"][MODEL]["args"]:
                    backup = home / ("omp.json." + hashlib.sha256(old_omp).hexdigest()[:16] + ".bak")
                    if os.path.lexists(backup):
                        if read_fragment(backup) != old_omp:
                            raise SystemExit("기존 OMP 백업을 확인하세요. 설정은 변경하지 않았습니다.")
                    else:
                        publish(backup, old, None)
                    print("이전 실행 경로 백업", backup)
            publish(*omp, old_omp)
        if change_spec:
            publish(*spec, old_spec)
        return not files


def seen(value):
    if value is None:
        return "기록 없음"
    if type(value) is not int or value < 0:
        raise ValueError
    return datetime.fromtimestamp(value, timezone.utc).isoformat(timespec="seconds")


def check():
    port, token = client.owner_config()
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    try:
        conn.request("GET", "/v1/capabilities", headers={"Authorization": "Bearer " + token})
        res = conn.getresponse()
        if res.status != 200 or res.headers.get_content_type() != "application/json":
            raise ValueError
        raw = res.read(65537)
        if len(raw) > 65536:
            raise ValueError
        cap = client.decode(raw)
    finally:
        conn.close()
    mode = cap["transport"][MODEL]
    if cap["fallback"] is not False or cap["transport"] != {MODEL: mode} or not (
            mode == "connector" or is_device_transport(mode)):
        raise ValueError
    evidence = cap.get("connection", {})
    if evidence.get("transport", mode) != mode:
        raise ValueError
    last_worker = seen(evidence.get("worker_seen_at"))
    last_reply = seen(evidence.get("reply_seen_at"))
    print(f"{MODEL} 로컬 API 응답 확인 ({mode})")
    print(f"마지막 작업자 접속  {last_worker}\n마지막 응답 기록    {last_reply}")


def main():
    host_os.utf8_streams()
    args = cli()
    os.environ[ENV + "_PORT"] = str(args.port)
    if args.check:
        check()
        return
    os.umask(0o077)
    home = args.home
    targets.check_backend(args.device_transport)
    if args.host:
        targets.check_worker_host(args.host, args.device_transport or api_product.read_config(home).get("backend"))
    first_setup = prepare(home, args.host, args.omp_profile)
    print("OMP 설정 조각", home / "omp.json")
    print("서비스 확인", ACCOUNT)
    if first_setup:
        api_product.nudge_star_once(True)
    opts = ["serve", "--require-idle", "--port", str(args.port), "--worker-port", str(args.worker_port)]
    if args.omp_profile:
        opts.append("--omp-profile")
    if args.device_transport:
        opts += ["--device-transport", args.device_transport]
        for key in ("app_path", "adb_serial", "droidpod_url", "droidpod_key_file", "aside_profile",
                    "chrome_profile", "cdp_port", "browser_url"):
            value = getattr(args, key)
            if value is not None:
                opts += ["--" + key.replace("_", "-"), str(value)]
    if args.host:
        opts += ["--public-host", args.host]
        print(f"원격 MCP  https://{args.host}/mcp")
        print("보안 인증란에만 사용할 작업자 키 파일", home / (MODEL + ".key"))
    if args.prepare:
        print("준비 완료.")
        return
    if args.open and not webbrowser.open(ACCOUNT, new=2):
        print("브라우저에서 위 주소를 여세요.")
    command = host_os.command("-B", "connect.py", "--check", "--port", str(args.port))
    print(f"종료는 Ctrl+C, 상태 확인은 {command}", flush=True)
    sys.argv = [server.__file__, *opts]
    server.main()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
    except (OSError, host_os.NotPrivate, RuntimeError, sqlite3.Error, ValueError, KeyError, OverflowError,
            TypeError, AttributeError, client.ClientError, http.client.HTTPException, webbrowser.Error):
        raise SystemExit("연결 실패. 저장소 권한, 키, 포트와 로컬 API 상태를 확인하세요.") from None
