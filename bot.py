import os
import nest_asyncio
nest_asyncio.apply()

from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from google import genai

# ===== استخدام Environment Variables =====
TELEGRAM_TOKEN = os.environ.get("8591190238:AAH3w5wjyuffL7pdP1xDTcwJ-hLlAkqxUqw8591190238:AAH3w5wjyuffL7pdP1xDTcwJ-hLlAkqxUqw")
GEMINI_API_KEY = os.environ.get("AIzaSyByAcaky6hbgMGcSup2vfXRyaAyxVD4beU")
client = genai.Client(api_key=GEMINI_API_KEY)
model_name = "gemini-1.5-flash"

# ===== دالة شرح الموضوع =====
async def explain(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    level = "Intermediate"
    if "beginner" in text.lower():
        level = "Beginner"
    elif "advanced" in text.lower():
        level = "Advanced"

    topic = text.replace("beginner","").replace("advanced","").replace("intermediate","").replace("Explain:","").strip()

    prompt = f"""
Explain the topic '{topic}' for university students.
Level: {level}
Include:
1. Simple definition
2. Detailed explanation
3. Example
4. Key points
5. Diagram in text format
6. 3 quiz questions
"""

    response = client.models.generate_content(
        model=model_name,
        contents=prompt
    )

    answer = response.text
    await update.message.reply_text(answer)
    print(f"Topic: {topic} | Level: {level}\nAnswer:\n{answer}\n{'-'*50}")

# ===== إعداد البوت =====
app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT, explain))

# ===== تشغيل البوت =====
await app.initialize()
await app.start()
await app.updater.start_polling()
print("✅ Bot is running! Send a message in Telegram to test it.")
