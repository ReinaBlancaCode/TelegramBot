from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

TOKEN = "PASS"

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

from database import SessionLocal, User

@dp.message_handler(commands=["register"])
async def register(message: types.Message):
    session = SessionLocal()
    user = session.query(User).filter_by(telegram_id=message.from_user.id).first()
    if not user:
        user = User(telegram_id=message.from_user.id, username=message.from_user.username)
        session.add(user)
        session.commit()
        await message.answer("Вы зарегистрированы!")
    else:
        await message.answer("Вы уже зарегистрированы.")

@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    await message.answer("Привет! Я ваш Telegram-бот.")

@dp.message_handler()
async def echo(message: types.Message):
    await message.answer(f"Вы сказали: {message.text}")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
