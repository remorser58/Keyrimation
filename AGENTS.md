# Keyrimation maintainers

- Standard library only: keep zero third-party runtime dependencies on Python 3.10+.
- Run `python3 -B -m unittest discover -s tests -v` for the offline suite. Keep live Keyring credentials, installs and network calls out of tests.
- `server.py` isolates the owner (`8093`) and worker/connector (`8094`) HTTP listeners. `ledger.py` holds the durable queue (`user_version` 2/3), Jelly opt-in metadata, account pools, leases and command audit logs.
- `device_bridge.py` drives Android `com.ilevit.pmf.pepper` (`adb` or remote `DroidPod` MCP) or macOS/iPhone Mirroring `Keyring.app` (`osascript` JXA Accessibility via stdin), blocking paid Jelly prompts (`keyring_jelly_required`) by default unless `allow-jelly` is set, and never auto-approving payments, Jelly purchases, orders, bookings, cancellations or calls (`action_approval_required`).
- Do not add `chat.py` divergence: `chat.py` shares the exact canonical parser contract with Bot Hub.
- Route only to `keyrimation` (`keyring2api`). No automatic retry or fallback.
