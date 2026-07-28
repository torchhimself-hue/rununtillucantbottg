import asyncio
import schedule
from datetime import date

from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

TOKEN = "ТВОЙ_ТОКЕН"

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

users = []


def load_messages():
    messages = {}

    with open("messages.txt", "r", encoding="utf-8") as file:
        for line in file:
            if "|" in line:
                day, text = line.strip().split("|", 1)
                messages[day] = text

    return messages


@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    if message.chat.id not in users:
        users.append(message.chat.id)

    await message.answer(
        "or my lovely pug ❤️"
    )


async def send_notification():
    messages = load_messages()

    today = date.today().strftime("%Y-%m-%d")

    if today in messages:
        for user_id in users:
            await bot.send_message(
                user_id,
                messages[today]
            )


async def scheduler():
    schedule.every().day.at("10:30").do(
        lambda: asyncio.create_task(send_notification())
    )

    while True:
        schedule.run_pending()
        await asyncio.sleep(1)


async def on_startup(_):
    asyncio.create_task(scheduler())


if __name__ == "__main__":
    executor.start_polling(
        dp,
        skip_updates=True,
        on_startup=on_startup
    )