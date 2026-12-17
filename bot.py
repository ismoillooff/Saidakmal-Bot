"""/start bosilganda saidakmal.nyrosoft.uz mini app tugmasini yuboruvchi bot."""
import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
    WebAppInfo,
)
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

BOT_TOKEN = os.environ["BOT_TOKEN"]
WEBAPP_URL = os.environ.get("WEBAPP_URL", "https://saidakmal.nyrosoft.uz")

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("saidakmal")

dp = Dispatcher()


@dp.message(CommandStart())
async def on_start(message: Message) -> None:
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="🚀 Ilovani ochish", web_app=WebAppInfo(url=WEBAPP_URL))]]
    )
    await message.answer(
        "Assalomu alaykum! Ilovani ochish uchun quyidagi tugmani bosing 👇",
        reply_markup=keyboard,
    )
    log.info("/start: %s (@%s)", message.from_user.id, message.from_user.username)


async def main() -> None:
    bot = Bot(BOT_TOKEN)
    await dp.start_polling(bot, allowed_updates=["message"])


if __name__ == "__main__":
    asyncio.run(main())
