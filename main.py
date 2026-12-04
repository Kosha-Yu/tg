import asyncio
import logging

from aiogram import Bot, Dispatcher

from src.handlers import router_main

token_month3 = "8173342671:AAEeuORK-T-TZcrBEAsDf1siuEiqITN0xV0"


async def main():
    bot = Bot(token=token_month3)
    dp = Dispatcher()
    dp.include_router(router_main)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())