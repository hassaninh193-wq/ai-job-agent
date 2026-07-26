import os
import json
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

from agents.ai_agent import AIAgent

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

ai = AIAgent()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 AI Job Agent جاهز.")


async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not context.args:
        await update.message.reply_text("مثال:\n/search bakery Romania")
        return

    query = " ".join(context.args)

    await update.message.reply_text("⏳ أفكر...")

    prompt = f"""
استخرج المعلومات التالية من الطلب.

الطلب:
{query}

أجب بصيغة JSON فقط.

مثال:

{{
  "job":"bakery",
  "country":"Romania",
  "city":null
}}
"""

    answer = ai.ask(prompt)

    print("Gemini Response:")
    print(answer)

    answer = answer.replace("```json", "").replace("```", "").strip()

    try:
        data = json.loads(answer)
    except Exception:
        await update.message.reply_text(
            "❌ Gemini لم يرجع JSON صحيح.\n\n"
            + answer
        )
        return

    await update.message.reply_text(
        f"✅\n\nJob: {data['job']}\nCountry: {data['country']}\nCity: {data['city']}"
    )


app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("search", search))

print("Bot Started...")

app.run_polling()
