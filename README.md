# Binance BTC/USDT Price Tracker Bot

Telegram bot that tracks Bitcoin (BTC) to Tether (USDT) price updates from Binance Futures WebSocket API and sends notifications to a Telegram chat at 5-second intervals.

## 📌 Features

- Real-time BTC/USDT price tracking via Binance WebSocket
- Automated 5-second interval price updates
- Telegram bot integration with aiogram framework
- Asynchronous architecture using asyncio

## 📦 Requirements

```bash
pip install aiogram websockets python-dotenv
```

## ⚙️ Configuration
Create config.py file with your bot token from `.env` file:

```
BOT_TOKEN=your_telegram_bot_token
```

```Python
# config.py
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr


class Settings(BaseSettings):
    bot_token: SecretStr
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )

config = Settings()
```

## ▶️ Usage
1. Replace bot token in configuration
2. Install requirements
3. Run the script:

```bash
python main.py
```

4. Start the bot in your Telegram client

## 📝 Notes
The bot uses Binance's fast stream (fstream.binance.com) for low-latency updates
Message rate limiting ensures only one update every 5 seconds
WebSocket connection is automatically re-established on disconnection

The bot will send updates to `chat_id = your_chat_id` by default. You can change this in `send_message_to_tg` function.

⚠️ Make sure your bot is added to the target chat before running