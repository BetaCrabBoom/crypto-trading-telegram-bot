# Security Policy

## Reporting a Vulnerability

Found a security issue? Email **security@vaultedgelabs.com** with a description and, if possible, reproduction steps. Please do not open a public issue for sensitive reports — you'll get a reply within a few days.

## Verifying the Release Binary

Before running any `.exe`, verify it matches the published build:

- **VirusTotal report**: <https://www.virustotal.com/gui/file/eabb11e38d457d9b5cd5ae9a3a3a73e3674751eca7375d3ab7b041aeb34155e4>
- **SHA-256**: `<60E264360E0183E6E15B73A216551CEF0F56B4ED06431E47A21B5EDE9A7C99B1>`

Check the hash yourself on Windows:

    certutil -hashfile VaultEdge-Bot.exe SHA256

Compare the output to the hash above — they must match exactly. The hash and VirusTotal link are updated on every release.

## Antivirus False Positives

Unsigned PyInstaller binaries regularly trigger 2–5 heuristic detections (ESET GenKryptik, Ikarus AntiVM, generic "Google" labels). This is expected for packed Python executables and does not mean the file is malicious. The hash + VirusTotal report above let you confirm the exact build.

## Non-Custodial Design

- API keys are stored only in `config.txt` on your machine.
- Read-only API permissions are enough to start; trading permissions are only needed to place orders.
- Funds never leave your exchange account — the bot places orders through the exchange API.
- No seed phrases or private keys are required.

## Best Practices

- Download only from the official [Releases](https://github.com/BetaCrabBoom/crypto-trading-telegram-bot/releases) page.
- Verify the SHA-256 before launching.
- Restrict API keys to the minimum permissions and, where supported, an IP allowlist.
- Test in paper-trading mode before using real funds.
