import logging
import os
from aiogram import Bot, Dispatcher, types
from aiogram.types import Message
from aiogram.utils import executor

BOT_TOKEN = os.getenv("BOT_TOKEN")
OWNER_ID = int(os.getenv("OWNER_ID"))

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

active_user_id = None


@dp.message_handler()
async def handle_all(message: Message):
    global active_user_id

    # если пишет владелец
    if message.from_user.id == OWNER_ID:
        if message.reply_to_message:
            if message.reply_to_message.forward_from:
                target_id = message.reply_to_message.forward_from.id

                if message.text:
                    await bot.send_message(target_id, message.text)
                else:
                    await bot.copy_message(
                        chat_id=target_id,
                        from_chat_id=message.chat.id,
                        message_id=message.message_id
                    )
        return

    # если пишет посторонний
    if active_user_id and message.from_user.id != active_user_id:
        await message.reply("Бот доступен только одному пользователю.")
        return

    active_user_id = message.from_user.id

    await bot.forward_message(
        OWNER_ID,
        message.chat.id,
        message.message_id
    )


if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
