import os
import json
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils import executor
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# Логирование
logging.basicConfig(level=logging.INFO)

# Настройки бота
BOT_TOKEN = os.getenv("BOT_TOKEN")
TABLE_ID = os.getenv("TABLE_ID")  # ID Google Sheets
GOOGLE_CREDS = os.getenv("GOOGLE_CREDS")  # JSON в виде строки

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

# Авторизация Google Sheets через ENV
def get_gsheet_client():
    creds_dict = json.loads(GOOGLE_CREDS)
    scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
    credentials = ServiceAccountCredentials.from_json_keyfile_dict(creds_dict, scope)
    client = gspread.authorize(credentials)
    return client

# Главная клавиатура
def main_menu():
    kb = InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton("✅ Завершить смену", callback_data="finish_shift"))
    return kb

@dp.message_handler(commands=["start"])
async def start_command(message: types.Message):
    await message.answer("Привет! Этот бот интегрирован с Google Sheets.", reply_markup=main_menu())

@dp.callback_query_handler(lambda c: c.data == "finish_shift")
async def finish_shift(callback: types.CallbackQuery):
    try:
        client = get_gsheet_client()
        sheet = client.open_by_key(TABLE_ID).sheet1
        sheet.append_row(["Смена завершена", callback.from_user.full_name])
        await callback.message.answer("✅ Смена завершена. Данные добавлены в Google Sheets.")
    except Exception as e:
        await callback.message.answer(f"Ошибка: {e}")

if __name__ == "__main__":
    logging.info("Bot is running on Railway!")
    executor.start_polling(dp, skip_updates=True)
