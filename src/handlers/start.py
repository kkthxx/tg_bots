from telegram import Update
from telegram.ext import ContextTypes

async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    bot_id = context.bot_data.get("bot_id")
    await update.message.reply_text(
        f"Welcome! This bot (ID: {bot_id}) is powered by your Scalable Engine."
    )