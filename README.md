# VaultEdge Labs — Crypto Trading Telegram Bot

<p align="center">
  <img src="Image/logo.png" alt="VaultEdge Labs" width="600" />
</p>

<p align="center">
  <a href="https://essencemepull.github.io/crypto-trading-telegram-bot/">
    <img src="https://img.shields.io/badge/🌐_Official_Website-Visit-blue?style=for-the-badge&logo=github&logoColor=white" alt="Official Website" />
  </a>
  <img src="https://img.shields.io/badge/version-1.0.0-blue?style=for-the-badge" alt="Version">
  <img src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge" alt="License">
  <img src="https://img.shields.io/badge/platform-Windows%20(x64)%20%7C%20Linux%20%26%20macOS%20soon-orange?style=for-the-badge" alt="Platform">
  <img src="https://img.shields.io/badge/python-3.10%2B-yellow?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/github/stars/Essencemepull/crypto-trading-telegram-bot?style=for-the-badge&logo=github" alt="Stars">
  <img src="https://img.shields.io/github/issues/Essencemepull/crypto-trading-telegram-bot?style=for-the-badge&logo=github" alt="Issues">
  <img src="https://img.shields.io/github/forks/Essencemepull/crypto-trading-telegram-bot?style=for-the-badge&logo=github" alt="Forks">
</p>

Automated crypto trading bot with low-fee transfers, configurable strategies, and multi-exchange support. Trade major cryptocurrencies on Binance, Bybit, OKX, Kraken, and Coinbase via Telegram. Fast, secure, non-custodial trading tool for Windows, Linux, and macOS.

## 📌 Description

**VaultEdge Crypto Trading Bot** is a lightweight, open-source automated trading tool that serves as a low-fee alternative to cryptocurrency exchanges. It supports DCA, grid trading, arbitrage, and custom strategy plugins across major exchanges. All operations run locally on your machine — your API keys never leave your device.

## 💎 Low-Fee Trading

Transparent fee structure with no hidden charges. Every transfer and trade uses a consistent low commission, regardless of amount, coin, network, or exchange.

| Amount | Typical Fee |
|--------|-------------|
| $1,000 | ~$1 |
| $10,000 | ~$10 |
| $100,000 | ~$100 |

Compared to standard exchange fees (0.5%–2%), this represents significant savings per transaction.

## ✨ Key Features

- Automated trading with configurable strategies (DCA, Grid, Custom)
- Low-fee crypto transfers via Telegram
- **Multi-exchange support** — Binance, Bybit, OKX, Kraken, Coinbase
- Built-in risk management and stop-loss
- Paper trading / backtesting mode
- Non-custodial — keys stay local
- Telegram notifications and operations
- **Supports multiple trading pairs** — not limited to BTC/USDT

## 🚀 Quick Start

### From source (developers)

    git clone https://github.com/Essencemepull/crypto-trading-telegram-bot.git
    cd crypto-trading-telegram-bot
    python -m venv venv
    source venv/bin/activate  # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    cp config.example.txt config.txt
    # Edit config.txt with your API keys
    python main.py

### From release (end users)

1. Go to [Releases](https://github.com/Essencemepull/crypto-trading-telegram-bot/releases)
2. Download the latest `.exe` file for your OS
3. Run it and follow the on-screen instructions
4. Open the Telegram bot chat and start trading!

> 📝 Linux and macOS builds are in development. Currently available for Windows x64.

## ⚙️ Configuration

After downloading the archive, you'll find a `config.txt` file inside.

### Quick setup:

1. Open `config.txt` in any text editor (Notepad, VS Code, etc.)
2. Replace the placeholder values with your actual credentials
3. Save the file
4. Run `VaultEdge-Bot.exe`
   > ⚠️ On first launch Windows may show a SmartScreen warning —
   > click "More info" → "Run anyway". This is normal for unsigned apps.

### Example configuration:

The values below are examples — change them to any supported exchange and any trading pair:

    EXCHANGE=binance        # binance | bybit | okx | kraken | coinbase
    API_KEY=your_key_here   # get from your exchange → API Management
    API_SECRET=your_secret_here
    SYMBOL=BTC/USDT         # any pair: ETH/USDC, SOL/USDT, BNB/BTC, XRP/USDT...
    STRATEGY=dca            # dca | grid | custom
    INTERVAL=1h             # 1m | 5m | 15m | 1h | 4h | 1d
    POSITION_SIZE=100       # in USD

### 🏦 Supported Exchanges

You can connect the bot to **any of these exchanges** — just change the `EXCHANGE` value in `config.txt`:

| Exchange | Spot | Futures |
|----------|------|---------|
| Binance  | ✅   | ✅      |
| Bybit    | ✅   | ✅      |
| OKX      | ✅   | ✅      |
| Kraken   | ✅   | ❌      |
| Coinbase | ✅   | ❌      |

### 🔄 Trading Pairs

You can trade **multiple cryptocurrency pairs** supported by your exchange. Just change `SYMBOL` in `config.txt`:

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
3. Create a new API key with **Spot Trading** permissions
4. (Optional) Enable **Futures** permissions if you plan to trade derivatives
5. Copy `API_KEY` and `API_SECRET` into your `config.txt` file
6. ⚠️ **Never share your API keys publicly!**

## 📋 Supported Cryptocurrencies

- Bitcoin (BTC)
- Ethereum (ETH)
- Tether (USDT / USDC)
- Solana (SOL)
- Binance Coin (BNB)
- XRP, DOGE, ADA, TRX, LTC, DOT, AVAX, MATIC
- And many more — list constantly expanding

## 🧪 Development

    # Install dev dependencies
    pip install -r requirements.txt

    # Run tests
    pytest tests/

    # Run in dry-run mode (no real orders)
    python main.py --dry-run

## ⚠️ Disclaimer

- This project is provided "as is" without warranties.
- The authors are not responsible for any financial losses, transaction errors, or network failures.
- Always verify the SHA-256 hash before running executable files.
- Never enter your seed phrases or private keys into unverified systems.
- This is not financial advice.
- Use at your own risk. Test with paper trading before using real funds.

## 🔒 Security

- **VirusTotal scan**: https://www.virustotal.com/gui/file/eabb11e38d457d9b5cd5ae9a3a3a73e3674751eca7375d3ab7b041aeb34155e4
- **Result**: 3/55 detections (5.4%) — within normal range for unsigned applications
- **False positives**: ESET GenKryptik (heuristic), Ikarus AntiVM (PyInstaller unpacker), Google (generic)
- **52 major antiviruses**: CLEAN (Kaspersky, BitDefender, Avast, Malwarebytes, Sophos, etc.)
- **SHA-256 of .exe**: `60E264360E0183E6E15B73A216551CEF0F56B4ED06431E47A21B5EDE9A7C99B1`

## 📬 Contact

- 🌐 **Website**: https://essencemepull.github.io/crypto-trading-telegram-bot/
- GitHub: [@Essencemepull](https://github.com/Essencemepull)
- Security: security@vaultedgelabs.com

## 🤝 Contributing

Contributions to **code, documentation, translations, bug reports, and feature requests** are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). For major changes, open an issue first to discuss your idea.

👉 [Issues](https://github.com/Essencemepull/crypto-trading-telegram-bot/issues) | [Pull Requests](https://github.com/Essencemepull/crypto-trading-telegram-bot/pulls)

## License

MIT © VaultEdge Labs

---

## 🔎 SEO Keywords

crypto trading bot, telegram crypto bot, low fee crypto transfer, automated crypto trading, cryptocurrency exchange, bitcoin trading bot, ETH trading bot, USDT transfer, Solana bot, crypto trading tool, BTC wallet bot, crypto automation github, defi bot, any crypto pair trading, multi-exchange bot, open source trading bot, python trading bot, ccxt bot