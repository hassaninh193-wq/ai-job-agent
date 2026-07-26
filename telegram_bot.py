import os
from dotenv import load_dotenv

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

from agents.ai_agent import AIAgent
from agents.search_agent import SearchAgent
from services.crawler_service import CrawlerService
from agents.maps_agent import MapsAgent
from agents.company_agent import CompanyAgent


load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

ai = AIAgent()
search_agent = SearchAgent()
crawler = CrawlerService()
company_agent = CompanyAgent()
maps_agent = MapsAgent()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 AI Job Agent جاهز.\n\n"
        "/search bakery Romania\n"
        "/maps bakery Romania"
    )


async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not context.args:
        await update.message.reply_text(
            "مثال:\n/search bakery Romania"
        )
        return

    query = " ".join(context.args)

    await update.message.reply_text("⏳ أبحث...")

    results = search_agent.search(query)

    if not results:
        await update.message.reply_text("لم أجد نتائج.")
        return

    text = "🔎 النتائج:\n\n"

    for link in results[:5]:
        text += f"🔗 {link}\n\n"

    await update.message.reply_text(text)


async def maps(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not context.args:
        await update.message.reply_text(
            "مثال:\n/maps bakery Romania"
        )
        return

    query = " ".join(context.args)

    parts = query.split()

    country = parts[-1]
    job = " ".join(parts[:-1])

    results = maps_agent.search(job, country)

    item = results[0]

    await update.message.reply_text(
        "🗺️ بحث خرائط Google:\n\n"
        f"🔎 {item['query']}\n\n"
        f"🔗 {item['maps_url']}\n\n"
        f"{item.get('data','')[:1000]}"
    )


async def company(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not context.args:
        await update.message.reply_text("مثال:\n/company bakery Romania")
        return

    query = " ".join(context.args)
    parts = query.split()
    country = parts[-1]
    job = " ".join(parts[:-1])

    await update.message.reply_text("⏳ أبحث عن شركات...")

    results = company_agent.search(job, country)

    text = "🏢 الشركات:\n\n"

    for item in results[:5]:
        text += f"🏭 {item['name']}\n"
        text += f"🌐 {item['url']}\n"
        if item.get("emails"):
            text += "📧 " + ", ".join(item["emails"]) + "\n"
        text += "\n"

    await update.message.reply_text(text)


def main():

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("search", search))
    app.add_handler(CommandHandler("maps", maps))
    app.add_handler(CommandHandler("company", company))

    print("🤖 AI Job Agent جاهز.")

    app.run_polling()


if __name__ == "__main__":
    main()
