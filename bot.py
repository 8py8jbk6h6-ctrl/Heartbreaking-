
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

import os

TOKEN = os.getenv("BOT_TOKEN")
URL = "https://8py8jbk6h6-ctrl.github.io/Heartbreaking-/"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[
        InlineKeyboardButton("Открыть ❤️", web_app=WebAppInfo(url=URL))
    ]]

    await update.message.reply_text(
        "Для тебя есть секретное сообщение ❤️",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.run_polling()
