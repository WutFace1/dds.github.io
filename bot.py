# Python 3.10+ · bot.py · aiogram 3.x · Telegram
import asyncio
import os
from urllib.parse import urlsplit

from aiogram import Bot, Dispatcher, F
from aiogram.enums import ChatType
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message, WebAppInfo

# Токен от @BotFather задайте в переменной окружения BOT_TOKEN.
BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
# Замените пример на публичную HTTPS-ссылку на index.html или задайте WEB_APP_URL.
WEB_APP_URL = os.getenv("WEB_APP_URL", "https://ВАШ_САЙТ.vercel.app").strip()

dp = Dispatcher()


@dp.message(CommandStart(), F.chat.type == ChatType.PRIVATE)
async def start(message: Message) -> None:
    button = InlineKeyboardButton(
        text="🎇 Открыть открытку", web_app=WebAppInfo(url=WEB_APP_URL)
    )
    await message.answer(
        "🎄 <b>С Новым годом!</b>\n\n"
        "Пусть дома будет тепло, рядом — любимые люди, а в новом году "
        "найдётся время на всё, о чём давно мечталось.\n\n"
        "Кот уже зажёг бенгальский огонь. Загадай желание "
        "и коснись открытки — искры разлетятся во все стороны! ✨",
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[[button]]),
    )


async def main() -> None:
    if not BOT_TOKEN:
        raise SystemExit("Задайте BOT_TOKEN — токен бота от @BotFather.")
    url = urlsplit(WEB_APP_URL)
    if url.scheme != "https" or not url.hostname or "ВАШ_САЙТ" in WEB_APP_URL:
        raise SystemExit("Укажите в WEB_APP_URL публичный HTTPS-адрес открытки.")
    async with Bot(BOT_TOKEN) as bot:
        await bot.delete_webhook(drop_pending_updates=False)
        await dp.start_polling(bot, close_bot_session=False)


if __name__ == "__main__":
    asyncio.run(main())
