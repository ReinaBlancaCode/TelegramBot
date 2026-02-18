from fastapi import FastAPI, Request
import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.types import Update

TOKEN = "PASS"

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

app = FastAPI()

logging.basicConfig(level=logging.INFO)

@app.post("/webhook")
async def webhook(update: dict):
    telegram_update = Update(**update)
    await dp.process_update(telegram_update)
    return {"status": "ok"}

@app.get("/")
async def home():
    return {"message": "Telegram Bot is running"}
