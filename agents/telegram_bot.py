import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

from agents.ai_agent import AIAgent

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

ai = AIAgent()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 AI Job Agent جاهز.\n\n"
        "استخدم:\n"
        "/search bakery Romania"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/start\n"
        "/help\n"
        "/search <بحث>"
    )


async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text(
            "مثال:\n/search bakery Romania"
        )
        return

    query = " ".join(context.args)

    await update.message.reply_text("⏳ أفكر...")

    answer = ai.ask(
        f"""
حلل هذا الطلب:

{query}

وأجب بهذا الشكل فقط:

المهنة:
الدولة:
المدينة:
"""
    )

    await update.message.reply_text(answer)


app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("search", search))
