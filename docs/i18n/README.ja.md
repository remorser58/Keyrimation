# Keyrimation · Keyring2api (킬동화) 日本語

[English](../../README.md) · [한국어](README.ko.md) · **日本語** | [简体中文](README.zh-CN.md)

**Keyrimation (Keyring2api)** は [Keyring (`keyringapp.ai`, `com.ilevit.pmf.pepper`)](https://keyringapp.ai/) を Python 3.10+ 標準ライブラリのみでローカル OpenAI 互換 HTTP/1.1 API およびローカル・リモート MCP サーバーとして公開するゲートウェイです。 [keyring2cli.py](../skills/keyring-cli/SKILL.md) で、端末から質問やファイルを送信できます。

- ブラウザー接続は実験機能です。公開サイトに入力欄はありません。チャット用の `--url` が必要です。ローカル ADB では対象端末で ADB Keyboard を選択してください。
- **有料 Jelly 消費保護 (`free_quota_only`)**: 無料枠超過時の有料 Jelly 消費プロンプトを既定でブロック (`keyring_jelly_required`) し、決済・予約・解約・通話承認は自動操作しません (`action_approval_required`)。

```sh
python3 -B keyring2api.py
python3 -B -m unittest discover -s tests -v
```
