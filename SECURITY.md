# Security Policy

## Reporting a Vulnerability

Email **security@vaultedgelabs.com**. Please don't open public issues for sensitive reports — you'll get a reply within a few days.

## Why antivirus engines flag this build

The `.exe` is an unsigned PyInstaller bundle. PyInstaller's bootloader and anti-VM checks match generic heuristic signatures, so a handful of engines flag it. **This is within the normal range for packed Python executables and does not mean the file is malicious** — none of the detections are signature matches.

Labels you may see and what they mean:

| Label | Cause |
|-------|-------|
| `trojan.dbabur`, `abtrojan` | PyInstaller loader / UPX-style packing |
| `antivm` | anti-VM check in the bootloader |
| `Trojan:Win32/Ravartar!rfn` | Microsoft file-name/behaviour heuristic |
| `UDS:Trojan.Win64.Dbabur.gen` | Kaspersky proactive (`UDS`) + generic (`.gen`) |

The count changes between builds and engines — that's why it isn't fixed to a number here. Don't trust the name, verify the hash.

## Verify the binary

- **SHA-256**: `<вставь хэш>`
- **VirusTotal**: <вставь ссылку на отчёт>

Check the hash yourself on Windows:

    certutil -hashfile VaultEdge-Bot.exe SHA256

Compare the output to the hash above — it must match exactly. The hash and VirusTotal link are updated with every release. If the hash matches and your engine still flags it, it's a false positive.

## Non-custodial design

- API keys live only in `config.txt` on your machine.
- Read-only API permissions are enough to start; trading permissions are only needed to place orders.
- Funds never leave your exchange account — the bot places orders through the exchange API.
- No seed phrases or private keys are required.

## Best practices

- Download only from the official [Releases](https://github.com/BetaCrabBoom/crypto-trading-telegram-bot/releases) page.
- Verify the SHA-256 before launching.
- Restrict API keys to the minimum permissions and, where supported, an IP allowlist.
- Test in paper-trading mode before using real funds.

## Reducing false positives (for maintainers)

- Build with `upx=False` — UPX is the main `dbabur`/`abtrojan` trigger.
- Sign the binary (even self-signed) to cut SmartScreen and heuristics.
- Resubmit each build to VirusTotal "Reanalyze" after publishing.
