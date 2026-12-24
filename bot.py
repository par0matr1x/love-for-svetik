import os
import asyncio
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = os.environ["BOT_TOKEN"]
LOVE_PAGE_URL = os.environ["LOVE_PAGE_URL"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("💗 Открыть моё сердечко 💗", url=LOVE_PAGE_URL)]]
    await update.message.reply_text(
        "Светик, это маленькое спасибо за целый год рядом. 🌷❤️\n\n"
        "Нажми на кнопочку — там кое-что от всего моего сердца.",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    asyncio.set_event_loop(asyncio.new_event_loop())
    main()