import os
from dotenv import load_dotenv
from telegram import Bot
import asyncio

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def main():
    bot = Bot(TOKEN)

    me = await bot.get_me()

    print("Bot Name:", me.first_name)
    print("Username:", me.username)

asyncio.run(main())
