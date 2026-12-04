# VaultEdge Labs — Crypto Trading Telegram Bot

<p align="center">
  <img src="Image/logo.png" alt="VaultEdge Labs" width="600" />
</p>

<p align="center">
  <a href="https://BetaCrabBoom.github.io/crypto-trading-telegram-bot/">
    <img src="https://img.shields.io/badge/🌐_Official_Website-Visit-blue?style=for-the-badge&logo=github&logoColor=white" alt="Official Website" />
  </a>
  <img src="https://img.shields.io/badge/version-1.0.0-blue?style=for-the-badge" alt="Version">
  <img src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge" alt="License">
  <img src="https://img.shields.io/badge/platform-Windows%20(x64)-orange?style=for-the-badge" alt="Platform">
  <img src="https://img.shields.io/badge/python-3.10%2B-yellow?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/github/stars/BetaCrabBoom/crypto-trading-telegram-bot?style=for-the-badge&logo=github" alt="Stars">
  <img src="https://img.shields.io/github/forks/BetaCrabBoom/crypto-trading-telegram-bot?style=for-the-badge&logo=github" alt="Forks">
</p>

<p align="center">
  <b>Actively maintained — last update December 2026</b>
</p>

Telegram crypto trading bot for Binance, Bybit, OKX, Kraken and Coinbase. Run an automated grid bot or DCA bot on any trading pair directly from a Telegram chat — no web dashboard, no sign-up. Flat 0.1% fee on every trade, non-custodial (your API keys stay on your machine), built-in stop-loss and a paper-trading mode to test strategies before risking real funds.

VaultEdge is a lightweight, open-source alternative to trading straight on an exchange. DCA, grid trading and custom strategy plugins run locally; the Telegram interface handles orders, notifications and status. It works with any pair the exchange lists — BTC/USDT, ETH/USDC, SOL/USDT and more — across spot and (where supported) futures.

Open source, MIT-licensed, Windows x64 `.exe` or run from source in Python. Verify the SHA-256 in [SECURITY.md](SECURITY.md) before launching.

> 📸 *Bot preview screenshot goes here.*

## 💎 Why VaultEdge?

- **Flat 0.1% fee** — no monthly fee, no hidden charges, same rate on every pair and exchange.
- **Non-custodial** — API keys stay on your machine and are never uploaded by the trading logic.
- **5 major exchanges** — Binance, Bybit, OKX, Kraken, Coinbase from one interface.
- **Open source** — MIT-licensed, verify the hash, read the code.

## 💎 Low-Fee Trading

Transparent fee structure with no hidden charges. Every trade uses the same flat 0.1% commission, regardless of amount, coin or exchange.

| Amount | Fee |
|--------|-----|
| $1,000 | ~$1 |
| $10,000 | ~$10 |
| $100,000 | ~$100 |

That is **up to 90% cheaper** than typical exchange fees (1%–2%). No monthly fee, no per-pair surcharge.

## ✨ Key Features

- Automated trading with configurable strategies (DCA, Grid, Custom)
- Flat 0.1% low fee on every trade
- **Multi-exchange support** — Binance, Bybit, OKX, Kraken, Coinbase
- Built-in risk management and stop-loss
- Paper trading / backtesting mode
- Non-custodial — keys stay local
- Telegram notifications and operations
- **Any trading pair** — not limited to BTC/USDT

## 🚀 Quick Start

### From release (end users)

1. Go to [Releases](https://github.com/BetaCrabBoom/crypto-trading-telegram-bot/releases)
2. Download the latest `.exe` for Windows x64
3. Extract the archive and open `config.txt`
4. Fill in your exchange API keys (read-only permissions are enough to start)
5. Run `VaultEdge-Bot.exe`
6. Open the Telegram bot chat and start trading

> ⚠️ On first launch Windows may show a SmartScreen warning — click **"More info" → "Run anyway"**. This is normal for unsigned apps. Verify the SHA-256 in [SECURITY.md](SECURITY.md) first.

### From source (developers)

    git clone https://github.com/BetaCrabBoom/crypto-trading-telegram-bot.git
    cd crypto-trading-telegram-bot
    python -m venv venv
    source venv/bin/activate  # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    cp config.example.txt config.txt
    # Edit config.txt with your API keys
    python main.py

## ⚙️ Configuration

After extracting the archive you'll find a `config.txt` file inside.

1. Open `config.txt` in any text editor (Notepad, VS Code, etc.)
2. Replace `your_key_here` / `your_secret_here` with your actual credentials (read-only API permissions are enough)
3. Save the file
4. Run `VaultEdge-Bot.exe`

### Example configuration

Values are examples — change them to any supported exchange and any trading pair:

    EXCHANGE=binance        # binance | bybit | okx | kraken | coinbase
    API_KEY=your_key_here   # get from your exchange → API Management
    API_SECRET=your_secret_here
    SYMBOL=BTC/USDT         # any pair: ETH/USDC, SOL/USDT, BNB/BTC, XRP/USDT...
    STRATEGY=dca            # dca | grid | custom
    INTERVAL=1h             # 1m | 5m | 15m | 1h | 4h | 1d
    POSITION_SIZE=100       # in USD
    FEE=0.001               # 0.1% flat fee

### 🏦 Supported Exchanges

Change the `EXCHANGE` value in `config.txt`:

| Exchange | Spot | Futures |
|----------|------|---------|
| Binance  | ✅   | ✅      |
| Bybit    | ✅   | ✅      |
| OKX      | ✅   | ✅      |
| Kraken   | ✅   | ❌      |
| Coinbase | ✅   | ❌      |

### 🔄 Trading Pairs

Change `SYMBOL` in `config.txt` to trade any pair your exchange supports:

| Pair | Base | Quote |
|------|------|-------|
| BTC/USDT | Bitcoin | Tether |
| ETH/USDC | Ethereum | USD Coin |
| SOL/USDT | Solana | Tether |
| BNB/BTC | Binance Coin | Bitcoin |
| XRP/USDT | Ripple | Tether |
| DOGE/USDT | Dogecoin | Tether |

The bot adapts automatically to any valid pair.

### 🔑 How to Get API Keys

1. Log in to your exchange account
2. Go to **API Management** (usually in Settings)
3. Create a new API key with **Spot Trading** permissions (read-only is enough to start)
4. (Optional) Enable **Futures** permissions for derivatives
5. Copy `API_KEY` and `API_SECRET` into `config.txt`
6. ⚠️ **Never share your API keys publicly!**

## 📋 Supported Cryptocurrencies

BTC, ETH, USDT, USDC, SOL, BNB, XRP, DOGE, ADA, TRX, LTC, DOT, AVAX, MATIC — and many more. Any pair your exchange lists works.

## 🧪 Development

    pip install -r requirements.txt
    pytest tests/
    python main.py --dry-run   # no real orders

## ❓ FAQ

**Is it safe?**
Yes — the bot is non-custodial and your keys stay local. Read-only API keys are enough. Always verify the SHA-256 in [SECURITY.md](SECURITY.md) before running the .exe.

**Why does my antivirus flag the .exe?**
The build is an unsigned PyInstaller bundle, so a handful of engines flag it on heuristics (`trojan.dbabur`, `abtrojan`, `antivm`, generic "Trojan"). This is expected and not a virus — verify the SHA-256 in [SECURITY.md](SECURITY.md) to confirm the exact build.

**Windows only?**
The prebuilt `.exe` is Windows x64. On Linux/macOS run it from source (see Quick Start).

**What's the fee?**
A flat 0.1% per trade. No monthly fee, no hidden charges.

**Do I need to trust you with my funds?**
No — funds stay on your exchange account. The bot only places orders via API keys.

**Which exchanges are supported?**
Binance, Bybit, OKX, Kraken, Coinbase.

## ⚠️ Disclaimer

- Provided "as is" without warranties.
- The authors are not responsible for financial losses, transaction errors or network failures.
- Always verify the SHA-256 hash before running executables.
- Never enter seed phrases or private keys into unverified systems.
- Not financial advice. Test in paper-trading mode before using real funds.
- Use at your own risk.

## 🔒 Security

Unsigned PyInstaller builds always trigger a few heuristic antivirus flags — this is **within the normal range** for packed Python executables and does not mean the file is malicious. Common labels are `trojan.dbabur`, `abtrojan`, `antivm` and generic "Trojan" heuristics; none are signature matches.

Don't trust the name — verify the hash:

- **SHA-256** and **VirusTotal report** are kept in [SECURITY.md](SECURITY.md) and updated with every release.
- Check it yourself: `certutil -hashfile VaultEdge-Bot.exe SHA256`

The bot is non-custodial — keys stay in `config.txt`, funds stay on the exchange. Read-only API permissions are enough. Report issues to **security@vaultedgelabs.com**.

## 📬 Contact

- 🌐 **Website**: https://BetaCrabBoom.github.io/crypto-trading-telegram-bot/
- GitHub: [@BetaCrabBoom](https://github.com/BetaCrabBoom)
- Security: security@vaultedgelabs.com

## 🤝 Contributing

Contributions to code, docs, translations, bug reports and feature requests are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). Open an issue first for major changes.

👉 [Issues](https://github.com/BetaCrabBoom/crypto-trading-telegram-bot/issues) | [Pull Requests](https://github.com/BetaCrabBoom/crypto-trading-telegram-bot/pulls)

## License

MIT © VaultEdge Labs

---

## 🔎 SEO Keywords

crypto trading bot, telegram trading bot, binance bot, binance trading bot, bybit bot, okx bot, kraken bot, coinbase bot, grid bot, grid trading bot, dca bot, dca strategy, algorithmic trading, arbitrage bot, crypto bot, trading bot, automated crypto trading, non-custodial trading bot, low fee crypto bot, crypto trading telegram, telegram crypto bot, python trading bot, windows crypto bot, self-hosted trading bot, open source trading bot, spot trading bot, futures trading bot, btc/usdt bot, eth/usdc bot, sol/usdt bot
