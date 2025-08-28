import asyncio
import json
import time

from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command
import websockets

from config import config

BINANCE_URL: str = "wss://fstream.binance.com/ws/btcusdt@aggTrade"
bot = Bot(
    token=config.bot_token.get_secret_value()
)
dp = Dispatcher()
is_send_ready: bool = True
last_send_time = 0


@dp.message(Command("start", prefix="/"))
async def send_message_to_tg(msg: str):
    await bot.send_message(
        chat_id="",
        text=msg
    )


async def fetch_binance_trades(url: str) -> None:
    global last_send_time
    async with websockets.connect(url) as ws:
        async for msg in ws:
            data = json.loads(msg)
            price = data["p"]
            if time.time() - last_send_time > 5:
                await send_message_to_tg(
                    msg=f"Последняя цена BTC/USDT: {price}"
                )
                last_send_time = time.time()


async def main() -> None:
    async with asyncio.TaskGroup() as task_group:
        task_group.create_task(fetch_binance_trades(url=BINANCE_URL))
        task_group.create_task(dp.start_polling(bot, handle_signals=False))


if __name__ == "__main__":
    asyncio.run(main())
