import asyncio
import os
from aiohttp import web
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Токен бота
TOKEN = "8874295002:AAG1LjCninGU731q-zhuIAKae2bC22PqRZY"
bot = Bot(token=TOKEN)
dp = Dispatcher()

# Функция-заглушка для Render (чтобы он видел открытый порт)
async def handle(request):
    return web.Response(text="Bot is running")

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Я тебя слышу! Бот работает в облаке.")

async def main():
    # Запускаем веб-сервер на порту, который выдает Render
    port = int(os.environ.get("PORT", 10000))
    app = web.Application()
    app.add_routes([web.get('/', handle)])
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()
    print(f"--- Веб-сервер запущен на порту {port} (для Render) ---")

    # Запускаем бота
    print("--- Бот успешно запущен и ждет команды /start ---")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
