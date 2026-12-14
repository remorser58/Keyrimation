# Keyring2api operations

## Quick start

1. Run `python3 -B -m unittest discover -s tests -v` to verify the offline environment.
2. On Android via local `adb` or remote `DroidPod` MCP (`com.ilevit.pmf.pepper`), run `python3 keyring2api.py setup --backend droid --adb-serial SERIAL` or pass `--droidpod-url` and `--droidpod-key-file`.
3. On macOS / iPhone Mirroring (`com.ilevit.pmf.pepper`), run `python3 keyring2api.py setup --backend macos` and grant Accessibility permission if prompted.
4. For Connector / Remote MCP workers (macOS or Linux), run `python3 keyring2api.py setup --backend connector`.
5. Add `--workspace /absolute/path/to/project` (and `--allow-write` if desired) so local MCP clients (`python3 client.py mcp`) can also manipulate local project files alongside Keyring.
6. Run `python3 keyring2api.py serve` to start owner port `8093` and connector port `8094`.

## Safety & Jelly protection gates

- Paid Jelly consumption & top-ups are blocked by default (`free_quota_only` -> `keyring_jelly_required` / `quota_exhausted`). Run `python3 keyring2api.py allow-jelly` while stopped only if you intentionally authorize Jelly spend.
- Any UI confirmation dialog for payment, Jelly purchase, order, booking, subscription cancel, or phone call triggers `action_approval_required`; the owner must inspect and confirm directly inside the Keyring app.
- Crash recovery marks interrupted `running` turns as `uncertain` and pauses the affected account or route so prompts are never double-sent automatically.
- All keys (`~/.keyrimation/owner.key`, `keyrimation.key`) are stored with permissions `0600` inside `0700` directories.
