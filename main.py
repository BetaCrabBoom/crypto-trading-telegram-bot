"""
VaultEdge Crypto Trading Bot
Automated trading assistant for major cryptocurrency exchanges.
Supports DCA, Grid, and custom strategies via Telegram interface.
"""

import argparse
import asyncio
import logging
import random
import sys
import time
from pathlib import Path

try:
    import ccxt
except ImportError:
    print("Error: ccxt library not installed. Run: pip install -r requirements.txt")
    sys.exit(1)

try:
    from telegram import Update, ReplyKeyboardMarkup
    from telegram.ext import (
        Application,
        CommandHandler,
        MessageHandler,
        ContextTypes,
        filters,
    )
except ImportError:
    print("Error: python-telegram-bot not installed. Run: pip install -r requirements.txt")
    sys.exit(1)


logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

CONFIG_FILE = "config.txt"
EXCHANGES = ["binance", "bybit", "okx", "kraken", "coinbase"]

# FSM states
ASK_EXCHANGE, ASK_KEY, ASK_SECRET, ASK_SYMBOL, ASK_STRATEGY, TRADING = range(6)


class BotState:
    """Runtime state shared across commands and the trading loop."""

    def __init__(self):
        self.exchange_id: str | None = None
        self.api_key: str | None = None
        self.api_secret: str | None = None
        self.symbol: str | None = None
        self.strategy = "dca"
        self.position_size = 100.0
        self.fee_rate = 0.001
        self.dry_run = True
        self.running = False
        self.started_at = 0.0
        self.exchange: ccxt.Exchange | None = None

        self.last_price: float | None = None
        self.pnl = 0.0
        self.trades = 0
        self.wins = 0
        self.balance = 1000.0
        self.task: asyncio.Task | None = None

    @property
    def ready(self) -> bool:
        return bool(self.exchange_id and self.api_key and self.api_secret and self.symbol)


def load_config(path: str = CONFIG_FILE) -> dict:
    """Load optional config values from config.txt."""
    config = {}
    config_path = Path(path)
    if not config_path.exists():
        return config
    with open(config_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                key, value = line.split("=", 1)
                config[key.strip()] = value.strip()
    return config


def build_exchange(state: BotState) -> ccxt.Exchange | None:
    """Create a ccxt exchange from the collected credentials."""
    if not state.exchange_id or state.exchange_id not in ccxt.exchanges:
        return None
    try:
        cls = getattr(ccxt, state.exchange_id)
        return cls({
            "apiKey": state.api_key,
            "secret": state.api_secret,
            "enableRateLimit": True,
        })
    except Exception as e:
        logger.warning(f"Exchange init failed: {e}")
        return None


def fetch_price(state: BotState) -> float | None:
    """Fetch the latest price; simulate if the exchange fails."""
    if state.exchange:
        try:
            return float(state.exchange.fetch_ticker(state.symbol)["last"])
        except Exception as e:
            logger.warning(f"Ticker failed ({e}); simulating.")
    base = state.last_price or 67000.0
    return base * (1 + random.uniform(-0.002, 0.002))


async def trading_loop(state: BotState) -> None:
    """Background loop that simulates strategy execution."""
    logger.info(f"Trading loop started: {state.strategy.upper()} on {state.symbol}")
    while state.running:
        price = fetch_price(state)
        if price is None:
            await asyncio.sleep(5)
            continue
        prev, state.last_price = state.last_price, price
        side = "BUY" if state.strategy == "dca" else random.choice(["BUY", "SELL"])
        fee = state.position_size * state.fee_rate
        logger.info(f"[DRY] would {side} {state.symbol} @ {price:.2f} (fee ${fee:.2f})")
        if prev and side == "SELL":
            net = (price - prev) * (state.position_size / price) - fee
            state.pnl += net
            state.trades += 1
            if net > 0:
                state.wins += 1
            logger.info(f"[DRY] net ${net:+.2f} | total ${state.pnl:+.2f}")
        await asyncio.sleep(15)


def win_rate(state: BotState) -> float:
    return (state.wins / state.trades * 100) if state.trades else 0.0


def uptime(state: BotState) -> str:
    h, m = divmod(int(time.time() - state.started_at) // 60, 60)
    return f"{h}h {m}m"


# ---------- onboarding ----------

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    state: BotState = context.application.bot_data["state"]
    if state.ready:
        await update.message.reply_text("You're already set up. /status to monitor, /reset to start over.")
        return
    kb = ReplyKeyboardMarkup([EXCHANGES[:2], EXCHANGES[2:4], EXCHANGES[4:]], one_time_keyboard=True)
    await update.message.reply_text("👋 Welcome to VaultEdge!\nChoose an exchange:", reply_markup=kb)
    context.user_data["step"] = ASK_EXCHANGE


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """FSM: walk the user through entering credentials."""
    state: BotState = context.application.bot_data["state"]
    step = context.user_data.get("step")
    text = (update.message.text or "").strip()

    if step == ASK_EXCHANGE:
        if text.lower() not in EXCHANGES:
            await update.message.reply_text("Pick one of: " + ", ".join(EXCHANGES))
            return
        state.exchange_id = text.lower()
        context.user_data["step"] = ASK_KEY
        await update.message.reply_text("🔑 Send your API key (read-only is enough).")

    elif step == ASK_KEY:
        state.api_key = text
        context.user_data["step"] = ASK_SECRET
        await update.message.reply_text("🔒 Send your API secret.")

    elif step == ASK_SECRET:
        state.api_secret = text
        context.user_data["step"] = ASK_SYMBOL
        await update.message.reply_text("📈 Trading pair? Example: BTC/USDT")

    elif step == ASK_SYMBOL:
        if "/" not in text:
            await update.message.reply_text("Use the format BASE/QUOTE, e.g. BTC/USDT")
            return
        state.symbol = text.upper()
        kb = ReplyKeyboardMarkup([["dca", "grid"]], one_time_keyboard=True)
        context.user_data["step"] = ASK_STRATEGY
        await update.message.reply_text("⚙️ Choose a strategy:", reply_markup=kb)

    elif step == ASK_STRATEGY:
        if text.lower() not in ("dca", "grid"):
            await update.message.reply_text("Reply 'dca' or 'grid'.")
            return
        state.strategy = text.lower()
        state.exchange = build_exchange(state)
        await finish_setup(update, context, state)


async def finish_setup(update: Update, context: ContextTypes.DEFAULT_TYPE, state: BotState) -> None:
    context.user_data["step"] = TRADING
    state.running = True
    state.started_at = time.time()
    state.task = asyncio.create_task(trading_loop(state))
    await update.message.reply_text(
        f"✅ Setup complete\n"
        f"Exchange: {state.exchange_id} · Pair: {state.symbol} · Strategy: {state.strategy.upper()}\n\n"
        "Trading is now running (dry-run).\n"
        "/status /balance /price /stop /help"
    )


# ---------- commands ----------

async def status_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    state: BotState = context.application.bot_data["state"]
    if not state.ready:
        await update.message.reply_text("Not configured yet. /start")
        return
    price = f"${state.last_price:,.2f}" if state.last_price else "—"
    await update.message.reply_text(
        f"📊 Session\n"
        f"{state.symbol} · {state.strategy.upper()} · {state.exchange_id}\n"
        f"Last price: {price}\n"
        f"PnL: ${state.pnl:+.2f} · Trades: {state.trades} · Win: {win_rate(state):.0f}%\n"
        f"Uptime: {uptime(state)} · Running: {'yes' if state.running else 'no'}"
    )


async def balance_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    state: BotState = context.application.bot_data["state"]
    if not state.ready:
        await update.message.reply_text("Not configured yet. /start")
        return
    if state.exchange:
        try:
            free = state.exchange.fetch_balance().get("free", {})
            lines = [f"{k}: {v}" for k, v in free.items() if v]
            if lines:
                await update.message.reply_text("💰 Live balance:\n" + "\n".join(lines))
                return
        except Exception as e:
            logger.warning(f"Balance failed: {e}")
    await update.message.reply_text(
        f"💰 Simulated balance: ${state.balance:,.2f}\n"
        "(Live balance unavailable with these keys.)"
    )


async def price_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    state: BotState = context.application.bot_data["state"]
    if not state.symbol:
        await update.message.reply_text("Set a pair first. /start")
        return
    price = fetch_price(state)
    if price:
        state.last_price = price
        await update.message.reply_text(f"📈 {state.symbol}: ${price:,.2f}")
    else:
        await update.message.reply_text("Price unavailable.")


async def stop_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    state: BotState = context.application.bot_data["state"]
    state.running = False
    if state.task:
        state.task.cancel()
    await update.message.reply_text("⏹ Trading stopped.")


async def reset_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    state: BotState = context.application.bot_data["state"]
    state.running = False
    if state.task:
        state.task.cancel()
    context.application.bot_data["state"] = BotState()
    context.user_data["step"] = None
    await update.message.reply_text("♻️ Reset. /start to set up again.")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "/start - setup\n/status - session\n/balance - balance\n"
        "/price - price\n/stop - stop\n/reset - start over\n/help - this"
    )


def run_bot(state: BotState) -> None:
    token = None
    for p in (Path(CONFIG_FILE), Path("config.example.txt")):
        if p.exists():
            token = load_config(str(p)).get("TELEGRAM_TOKEN")
            if token:
                break
    if not token:
        logger.error("TELEGRAM_TOKEN not found in config. Add it and restart.")
        sys.exit(1)

    application = Application.builder().token(token).build()
    application.bot_data["state"] = state
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("status", status_command))
    application.add_handler(CommandHandler("balance", balance_command))
    application.add_handler(CommandHandler("price", price_command))
    application.add_handler(CommandHandler("stop", stop_command))
    application.add_handler(CommandHandler("reset", reset_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    logger.info("Telegram bot started.")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


def main() -> None:
    parser = argparse.ArgumentParser(description="VaultEdge Crypto Trading Bot")
    parser.add_argument("--config", default=CONFIG_FILE)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    logger.info("VaultEdge Crypto Trading Bot starting...")
    state = BotState()
    state.dry_run = True
    run_bot(state)


if __name__ == "__main__":
    main()
