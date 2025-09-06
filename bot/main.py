import asyncio
import os
from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand
from dotenv import load_dotenv

# импортируем роутеры
from bot.handlers import start, myapps

# Загружаем переменные окружения (.env)
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")


async def set_commands(bot: Bot):
    """
    Устанавливаем команды в меню Telegram.
    """
    commands = [
        BotCommand(command="/start", description="Запуск бота"),
        BotCommand(command="/myapps", description="Мои заявки"),
        # можно позже добавить:
        # BotCommand(command="/allapps", description="Все заявки (админ)"),
    ]
    await bot.set_my_commands(commands)


async def main():
    """
    Точка входа для запуска бота.
    """
    bot = Bot(token=BOT_TOKEN, parse_mode="HTML")
    dp = Dispatcher()

    # подключаем обработчики
    dp.include_router(start.router)
    dp.include_router(myapps.router)

    await set_commands(bot)

    print("🚀 Бот запущен. Нажмите Ctrl+C для остановки.")
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("🛑 Бот остановлен.")
