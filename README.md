# Delivery Bot for Railway + Google Sheets (ENV Mode)

## 🚀 Установка
1. Залей проект на GitHub.
2. Деплой на Railway.
3. Добавь переменные окружения в Railway:
   - BOT_TOKEN (токен Telegram)
   - TABLE_ID (ID Google Sheets)
   - GOOGLE_CREDS (JSON сервисного аккаунта как строка)

## ✅ Как получить TABLE_ID:
Из URL Google Sheets: https://docs.google.com/spreadsheets/d/<TABLE_ID>/edit

## ✅ Как вставить GOOGLE_CREDS:
Скопируй весь JSON из файла сервисного аккаунта и вставь в переменную.

## Запуск локально:
```bash
pip install -r requirements.txt
python delivery_bot.py
```
