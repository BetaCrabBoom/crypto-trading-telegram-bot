# Contributing to VaultEdge Labs — Crypto Trading Telegram Bot

Thank you for your interest in contributing to **VaultEdge Crypto Trading Bot**! Community contributions—from bug fixes and documentation updates to new trading strategies and exchange integrations—are always welcome.

## Table of Contents
- [Security Policy](#security-policy)
- [Reporting Bugs](#reporting-bugs)
- [Suggesting Enhancements](#suggesting-enhancements)
- [Development Setup](#development-setup)
- [Pull Request Process](#pull-request-process)
- [Coding & Commit Guidelines](#coding--commit-guidelines)

---

## Security Policy

Because this project interacts with cryptocurrency exchanges and wallets, security is our top priority:
- **Never commit real API keys, secret keys, or `.env` files.** Always use `.env.example` with placeholder values.
- **Do not open public issues for security vulnerabilities.** Instead, report them privately to `security@vaultedgelabs.com`.

---

## Reporting Bugs

Before submitting a bug report, please search the [Issues](https://github.com) tab to ensure it hasn't already been reported.

When creating a bug report, please include:
1. **Clear description** of the issue.
2. **Steps to reproduce** the behavior.
3. **Expected vs. actual behavior.**
4. **Environment details:** OS (Windows, Linux, macOS), Python version (3.10+), and the exchange/strategy involved (remove any sensitive keys from logs).

---

## Suggesting Enhancements

For major changes, new trading strategies (e.g., DCA, Grid, Arbitrage), or additional exchange integrations, please open an [Issue](https://github.com) first to discuss your idea:
- Explain the use case and problem it solves.
- Describe how it should behave from the user's perspective.
- Note any dependencies or API requirements.

---

## Development Setup

1. **Fork and clone** the repository:
   ```bash
   git clone https://github.com/<your-username>/crypto-trading-telegram-bot.git
   cd crypto-trading-telegram-bot
   ```

2. **Create a virtual environment** (Python 3.10+ required):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your environment:**
   ```bash
   cp .env.example .env
   ```
   Fill in your testnet/sandbox API keys in `.env` for local testing.

5. **Run the bot** (use paper trading / backtesting mode when testing changes):
   ```bash
   python main.py
   ```

---

## Pull Request Process

1. Create a new branch from `main`:
   ```bash
   git checkout -b feat/your-feature-name
   ```
   *(Use `fix/` for bug fixes, `docs/` for documentation, and `refactor/` for code refactoring).*

2. Make your changes and test them thoroughly in **paper trading / sandbox mode**.

3. Verify that `git status` does not include `.env` or any local database/log files containing sensitive data.

4. Commit and push your branch:
   ```bash
   git add .
   git commit -m "feat: add support for new strategy"
   git push origin feat/your-feature-name
   ```

5. Open a **Pull Request** against the `main` branch. Reference any related issue (e.g., `Closes #15`) and summarize your changes.

---

## Coding & Commit Guidelines

- **Code Style:** Follow [PEP 8](https://python.org) conventions. Keep functions modular and add docstrings/comments for complex trading or risk-management logic.
- **Commit Messages:** Follow [Conventional Commits](https://conventionalcommits.org):
  - `feat:` — a new feature or strategy
  - `fix:` — a bug fix
  - `docs:` — documentation changes
  - `refactor:` — code refactoring without behavior changes
  - `test:` — adding or updating tests
- **Focused PRs:** Keep each Pull Request focused on a single feature or bug fix to make code review faster.
