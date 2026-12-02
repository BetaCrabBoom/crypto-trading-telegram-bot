"""
VaultEdge Crypto Trading Bot
Automated trading assistant for major cryptocurrency exchanges.
Supports DCA, Grid, and custom strategies via Telegram interface.
"""

import argparse
import logging
import sys
from pathlib import Path

try:
    import ccxt
except ImportError:
    print("Error: ccxt library not installed. Run: pip install -r requirements.txt")
    sys.exit(1)

try:
    from telegram import Update
    from telegram.ext import Application, CommandHandler, ContextTypes
except ImportError:
    print("Error: python-telegram-bot not installed. Run: pip install -r requirements.txt")
    sys.exit(1)


logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

CONFIG_FILE = "config.txt"


def load_config(path: str = CONFIG_FILE) -> dict:
    """Load configuration from config.txt file."""
    config = {}
    config_path = Path(path)
    if not config_path.exists():
        logger.error(f"Configuration file not found: {path}")
        logger.error("Copy config.example.txt to config.txt and fill in your values.")
        sys.exit(1)

    with open(config_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                key, value = line.split("=", 1)
                config[key.strip()] = value.strip()

    required_keys = ["EXCHANGE", "API_KEY", "API_SECRET", "SYMBOL"]
    missing = [k for k in required_keys if k not in config]
    if missing:
        logger.error(f"Missing required config keys: {missing}")
        sys.exit(1)

    return config


def get_exchange(config: dict) -> ccxt.Exchange:
    """Initialize exchange connection using ccxt."""
    exchange_id = config["EXCHANGE"].lower()
    if exchange_id not in ccxt.exchanges:
        logger.error(f"Unsupported exchange: {exchange_id}")
        sys.exit(1)

    exchange_class = getattr(ccxt, exchange_id)
    exchange = exchange_class({
        "apiKey": config["API_KEY"],
        "secret": config["API_SECRET"],
        "enableRateLimit": True,
    })
    logger.info(f"Connected to {exchange_id.upper()}")
    return exchange


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /start command."""
    await update.message.reply_text(
        "Welcome to VaultEdge Trading Bot!\n"
        "Use /status to check bot status.\n"
        "Use /help for available commands."
    )


async def status_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /status command."""
    await update.message.reply_text("Bot is running. Trading is active.")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /help command."""
    text = (
        "Available commands:\n"
        "/start - Start the bot\n"
        "/status - Check bot status\n"
        "/help - Show this help\n"
        "/balance - Show account balance\n"
        "/stop - Stop trading"
    )
    await update.message.reply_text(text)


def run_bot(config: dict) -> None:
    """Main bot loop with Telegram interface."""
    telegram_token = config.get("TELEGRAM_TOKEN")
    if not telegram_token:
        logger.warning(
            "TELEGRAM_TOKEN not set in config. Bot will run in CLI mode only."
        )
        logger.info("Trading loop started (CLI mode). Press Ctrl+C to stop.")
        try:
            while True:
                pass
        except KeyboardInterrupt:
            logger.info("Bot stopped.")
            return

    application = Application.builder().token(telegram_token).build()
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("status", status_command))
    application.add_handler(CommandHandler("help", help_command))

    logger.info("Telegram bot started.")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


def main() -> None:
    """Entry point."""
    parser = argparse.ArgumentParser(description="VaultEdge Crypto Trading Bot")
    parser.add_argument(
        "--config",
        default=CONFIG_FILE,
        help="Path to configuration file (default: config.txt)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Run in paper trading mode without real orders",
    )
    args = parser.parse_args()

    logger.info("VaultEdge Crypto Trading Bot starting...")
    config = load_config(args.config)

    if args.dry_run:
        logger.info("Running in DRY-RUN (paper trading) mode")

    exchange = get_exchange(config)
    logger.info(f"Trading pair: {config.get('SYMBOL', 'N/A')}")
    logger.info(f"Strategy: {config.get('STRATEGY', 'dca')}")

    run_bot(config)


if __name__ == "__main__":
    main()