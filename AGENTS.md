# Keyrimation maintainers

- Standard library only: keep zero third-party runtime dependencies on Python 3.10+.
- Run `python3 -B -m unittest discover -s tests -v` for the offline suite. Keep live Keyring credentials, installs and network calls out of tests.
- `server.py` isolates the owner (`8093`) and worker/connector (`8094`) HTTP/1.1 keep-alive listeners. `ledger.py` holds the durable WAL queue (`user_version` 2/3), long-poll arrivals (`wait=0..25`), Jelly opt-in metadata, account pools, leases and command audit logs.
- `device_bridge.py` drives Android `com.ilevit.pmf.pepper` (`adb` or remote `DroidPod` MCP) or macOS/iPhone Mirroring `Keyring.app` (`osascript` JXA Accessibility via stdin); `browser_bridge.py` drives `keyringapp.ai` via `aside mcp --profile <uuid>` or loopback Chrome CDP WebSocket. Both block paid Jelly prompts (`keyring_jelly_required`) by default unless `allow-jelly` is set, and never auto-approve payments, Jelly purchases, orders, bookings, cancellations or calls (`action_approval_required`).
- Do not add `chat.py` divergence: `chat.py` shares the exact canonical parser contract with Bot Hub.
- Route only to `keyrimation` (`keyring2api`). No automatic retry or fallback.
- Every error code passed to `require`, `Problem`, or `valid_text` must name a remediation hint in `HINTS` in `server.py`.
