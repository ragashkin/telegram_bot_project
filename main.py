from dotenv import load_dotenv
import os

import asyncio
import logging

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Загружаем переменные из .env
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Настраиваем логирование (чтобы видеть, что происходит)
logging.basicConfig(level=logging.INFO)

# Создаём объекты бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# Обработчик команды /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("✅ Бот работает! Токен подключён корректно.")


# Обработчик команды /help
@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer("📖 Пока тут нет команд, но бот жив!")


# Функция запуска
async def main():
    print("🚀 Бот запускается...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("✅ Бот работает! Я отвечаю!")