# Keyring2api Operations (`v0.2.0`)

## Quick Start by Backend

1. **Install Python 3.10+** on macOS or Linux.
2. **Android (`droid`)**: Local USB `adb` (`--adb-serial SERIAL`) or [DroidPod](https://github.com/remorser58/droidpod) (`--droidpod-url URL --droidpod-key-file ~/.keyrimation/droidpod.key`).
3. **Aside Browser (`aside`)**: Open Aside Browser signed in at `https://keyringapp.ai/`, find your UUID via `aside host profiles --json`, and run `python3 -B keyring2api.py setup --backend aside --aside-profile <UUID>`.
4. **Chrome DevTools (`cdp`)**: Launch Chrome/Chromium with `--remote-debugging-port=9222` on `127.0.0.1` and run `python3 -B keyring2api.py setup --backend cdp --cdp-port 9222`.
5. **macOS / iPhone Mirroring (`macos`)**: Run `python3 -B keyring2api.py setup --backend macos` and grant Accessibility permission.
6. **Connector (`connector`)**: Run `python3 -B keyring2api.py setup --backend connector --workspace /abs/project --allow-write`.
7. Start the service: `python3 -B keyring2api.py serve`.

## Safety & Jelly Protection Gates

- **Paid Jelly guard**: Free quota is enforced by default across device apps AND web sessions (`free_quota_only` -> `keyring_jelly_required` / `quota_exhausted`). Only opt in via `python3 -B keyring2api.py allow-jelly` while stopped.
- **Human approval gate (`action_approval_required`)**: In-app purchases, Jelly top-ups, bookings, subscription cancellations, and calls never auto-click.
- **Recovery (`uncertain`)**: Interrupted `running` turns hold the route/account on startup (`recover_device`) with SQLite WAL + atomic `0600` single-send `receipt.json`.
