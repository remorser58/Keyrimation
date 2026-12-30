# Keyring2api Operations (`v0.3.0`)

## Quick Start by Backend

For local ADB, select ADB Keyboard (`com.android.adbkeyboard/.AdbIME`) on the intended device. The bridge checks the entered text before sending. Use DroidPod if you cannot enable that keyboard.

Browser modes are experimental. The public homepage is a download page. Use `--url` only with a signed-in chat on the provider’s domain that exposes author roles, a Send button and generation state. Check `status` before sending. CDP selects a debugging port, so use a separate port for each account.

Run `python3 -B keyring2api.py status` in another terminal. `ready` indicates availability. `reply_seen_at` records a past completed turn. A connector needs worker activity within 60 seconds. `serve --no-workspace` disables saved workspace access for one run. `serve --require-idle` refuses unfinished work.

To prepare a draft on GitHub, select the version tag in Offline CI and enable `draft_release`. The workflow verifies the tag, checksum and commit before creating a draft. Publication is manual.

1. **Install Python 3.10+** on Windows, macOS or Linux.
2. **Android (`droid`)**: Local USB `adb` (`--adb-serial SERIAL`) or [DroidPod](https://github.com/remorser58/droidpod) (`--droidpod-url URL --droidpod-key-file ~/.keyrimation/droidpod.key`).
3. For experimental Aside access, run `python3 -B keyring2api.py setup --backend aside --aside-profile "$ASIDE_UUID" --url "$CHAT_URL"`.
4. For experimental CDP access, run `python3 -B keyring2api.py setup --backend cdp --cdp-port 9222 --url "$CHAT_URL"`.
5. **macOS / iPhone Mirroring (`macos`)**: Run `python3 -B keyring2api.py setup --backend macos` and grant Accessibility permission.
6. **Connector (`connector`)**: Run `python3 -B keyring2api.py setup --backend connector --workspace /abs/project --allow-write`.
7. Start the service: `python3 -B keyring2api.py serve`.

## Native Windows

- Use `python` in place of `python3` and `$env:NAME` for environment variables in PowerShell. For redirected text use UTF-8. Windows PowerShell 5.1 may convert pipeline input to ASCII. Set `$OutputEncoding = [System.Text.UTF8Encoding]::new($false)` before piping non-ASCII text or pass a UTF-8 file with `-f`.
- Let setup create `$HOME\.keyrimation` or specify a new directory with `--home` on a local NTFS volume. The gateway checks ownership and Windows access control lists. Only the owner, SYSTEM and administrators should have access. Keep private keys and the database out of shared or linked directories. Back up an existing home while stopped before changing its permissions.
- Use `--port` and `--worker-port` for custom loopback ports. The CLI reads the saved owner port when using the local key. For a different home or a temporary port, set `KEYRIMATION_HOME` and `KEYRIMATION_PORT` in the client environment. Use Ctrl+C or Ctrl+Break for an orderly stop.
- For Android, put `adb.exe` on PATH or point `ANDROID_HOME` or `ANDROID_SDK_ROOT` at the SDK. The Windows Android SDK under Local App Data is also checked. Alternatively configure DroidPod with a private key file in an owner-only folder.
- The Aside CLI is found on PATH or in its installed CLI directory. For CDP, start a compatible browser separately with a dedicated profile and a loopback debugging port. Supply the matching `--cdp-port` and signed-in chat URL. The gateway never starts a browser to discover accounts.
- Local MCP and connector workspace file tools accept an absolute Windows project directory. Tool paths inside that directory use forward slashes. Keyring.app, iPhone Mirroring and confined `workspace_exec` require macOS.


## Safety & Jelly Protection Gates

- **Paid Jelly guard**: Free quota is enforced by default across device apps AND web sessions (`free_quota_only` -> `keyring_jelly_required` / `quota_exhausted`). Only opt in via `python3 -B keyring2api.py allow-jelly` while stopped.
- **Manual approval**. When the bridge detects a confirmation prompt, inspect it in the app. UI automation cannot verify the provider’s billing or guarantee detection of every prompt.
- **Uncertain delivery**. Check the previous job and conversation in Keyring before resuming. Do not submit the same task with a new key. Run `python3 -B client.py accounts` with the server's home and owner port. If `route_paused` is set, use `python3 -B client.py resume`. Check the list again and use `python3 -B client.py account-resume NAME` only for a remaining account hold you have resolved. Resuming may release queued work. Bot Hub has its own holds, visible in `bothub.py doctor --only keyring`.
