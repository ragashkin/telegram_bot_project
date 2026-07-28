import asyncio
import logging
import os
from datetime import datetime

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "👋 Привет! Я бот-анализатор.\n"
        "Отправь мне что-нибудь, и я расскажу о твоём сообщении!"
    )


@dp.message(Command("info"))
async def cmd_info(message: types.Message):
    """Показывает информацию о пользователе"""
    user = message.from_user
    text = (
        f"👤 Информация о вас:\n"
        f"ID: {user.id}\n"
        f"Имя: {user.first_name}\n"
        f"Фамилия: {user.last_name or 'Не указана'}\n"
        f"Username: @{user.username or 'Не задан'}\n"
        f"Язык: {user.language_code or 'Не определён'}"
    )
    await message.answer(text)


# Главный хэндлер для всех текстовых сообщений (кроме команд)
@dp.message()
async def echo_with_info(message: types.Message):
    # Проверяем, есть ли текст
    if message.text:
        # Вычисляем длину текста
        text_len = len(message.text)
        
        # Проверяем, является ли сообщение ответом на другое
        is_reply = "Да" if message.reply_to_message else "Нет"
        
        # Собираем информацию
        response = (
            f"📝 Текст: {message.text}\n"
            f"📏 Длина: {text_len} символов\n"
            f"🆔 ID сообщения: {message.message_id}\n"
            f"👤 Отправитель: @{message.from_user.username or 'без username'}\n"
            f"⏰ Время: {message.date.strftime('%H:%M:%S')}\n"
            f"↩️ Ответ на другое сообщение: {is_reply}\n"
        )
        
        # Если есть пересылка, покажем откуда
        if message.forward_from:
            response += f"🔄 Переслано от: @{message.forward_from.username or 'скрыто'}"
        
        await message.answer(response)
    else:
        await message.answer("📭 Это не текстовое сообщение!")


async def main():
    print("🤖 Бот-анализатор запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())