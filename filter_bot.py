import asyncio
import logging
import os
import re

from aiogram import Bot, Dispatcher, types
from aiogram import F  # ✅ ПРАВИЛЬНО!
from aiogram.filters import Command, CommandObject
from aiogram.types import Message
from aiogram.filters import Filter
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# === 1. Фильтр Command ===
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "🌟 Добро пожаловать!\n"
        "Доступные команды:\n"
        "/start - приветствие\n"
        "/help - помощь\n"
        "/secret - секретная команда (только для админов)\n"
        "/sum a b - сложить два числа\n"
        "/sub a b - вычесть два числа\n"
        "/mul a b - умножить два числа"
    )


@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer(
        "📖 Я умею:\n"
        "• Понимать команды\n"
        "• Реагировать на ключевые слова\n"
        "• Распознавать email и номера телефонов\n"
        "• Считать сумму чисел\n\n"
        "Попробуй написать 'Привет' или 'Погода'"
    )


# === 2. Command с аргументами ===
@dp.message(Command("sum"))
async def cmd_sum(message: types.Message, command: CommandObject):
    """Сложение двух чисел через /sum 5 10"""
    if not command.args:
        await message.answer("❌ Использование: /sum число1 число2")
        return
    
    try:
        # Разбиваем аргументы и преобразуем в числа
        args = command.args.split()
        if len(args) != 2:
            await message.answer("❌ Нужно ровно 2 числа!")
            return
        
        a, b = map(float, args)
        result = a + b
        await message.answer(f"🧮 {a} + {b} = {result}")
    except ValueError:
        await message.answer("❌ Введите корректные числа!")

# === 2. Command с аргументами №2 ===
@dp.message(Command("sub"))
async def cmd_sub(message: types.Message, command: CommandObject):
    """Вычитание двух чисел через /sub 5 10"""
    if not command.args:
        await message.answer("❌ Использование: /sub число1 число2")
        return
    
    try:
        # Разбиваем аргументы и преобразуем в числа
        args = command.args.split()
        if len(args) != 2:
            await message.answer("❌ Нужно ровно 2 числа!")
            return
        
        a, b = map(float, args)
        result = a - b
        await message.answer(f"🧮 {a} - {b} = {result}")
    except ValueError:
        await message.answer("❌ Введите корректные числа!")

@dp.message(Command("mul"))
async def cmd_mul(message: types.Message, command: CommandObject):
    """Умножение двух чисел через /mul 5 10"""
    if not command.args:
        await message.answer("❌ Использование: /mul число1 число2")
        return

    try:
        # Разбиваем аргументы и преобразуем в числа
        args = command.args.split()
        if len(args) != 2:
            await message.answer("Нужно ровна 2 числа!")
            return

        a, b = map(float, args)
        result = a * b
        await message.answer(f"{a} * {b} = {result}")
    except ValueError:
        await message.answer("❌ Введите корректные числа!")

# === 3. Фильтр Text (точное совпадение) ===
@dp.message(F.text == "Привет")
async def echo_hello(message: types.Message):
    await message.answer("👋 И тебе привет! Как дела?")


@dp.message(F.text == "Погода")
async def echo_weather(message: types.Message):
    await message.answer(
        "☀️ Сегодня отличная погода!\n"
        "🌡️ Температура: +22°C\n"
        "💨 Ветер: 5 м/с"
    )


# === 4. Magic Filter (F) - гибкая проверка ===

@dp.message(F.text.startswith("Кто"))
async def answer_who(message: types.Message):
    await message.answer("🤖 Я бот! А ты?")


@dp.message(F.text.contains("python") | F.text.contains("Python"))
async def answer_python(message: types.Message):
    await message.answer("🐍 Python - отличный язык для ботов!")


@dp.message(F.text.regexp(r"@\w+"))  # Упоминание другого пользователя
async def answer_mention(message: types.Message):
    await message.answer("👀 Я вижу упоминание! Вы кого-то ищете?")


# === 5. Комбинированные фильтры ===
@dp.message(Command("secret") & F.from_user.id == int(os.getenv("ADMIN_IDS", "0").split(",")[0]))
async def cmd_secret(message: types.Message):
    await message.answer("🔐 Секретная информация для админа!")


@dp.message(Command("secret"))  # Этот сработает, если пользователь не админ
async def cmd_secret_no_access(message: types.Message):
    await message.answer("⛔ Доступ запрещён! Вы не админ.")


# === 6. Собственный кастомный фильтр ===
class EmailFilter(Filter):
    """Фильтр, проверяющий наличие email в тексте"""
    async def __call__(self, message: types.Message) -> bool:
        if not message.text:
            return False
        # Простейшая проверка на email
        return bool(re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", message.text))


@dp.message(EmailFilter())
async def handle_email(message: types.Message):
    # Находим email в тексте
    email = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", message.text).group()
    await message.answer(f"📧 Я нашёл email: {email}\nХотите, я отправлю туда письмо? (шучу)")


# === 7. Обработка любых других текстовых сообщений ===
@dp.message(F.text)
async def catch_all_text(message: types.Message):
    await message.answer(
        f"🤔 Я не понимаю: \"{message.text}\"\n"
        f"Попробуй /help для списка команд"
    )


# === 8. Обработка не-текстовых сообщений ===
@dp.message(~F.text)  # Тильда - отрицание
async def handle_non_text(message: types.Message):
    content_type = "неизвестный тип"
    if message.photo:
        content_type = "фото"
    elif message.document:
        content_type = "документ"
    elif message.sticker:
        content_type = "стикер"
    elif message.voice:
        content_type = "голосовое"
    
    await message.answer(f"📎 Я получил {content_type}, но пока не умею его обрабатывать!")


async def main():
    print("🤖 Бот с фильтрами запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())