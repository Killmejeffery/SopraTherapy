import asyncio
import os
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from openai import AsyncOpenAI
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = "8464487627:AAEsHthNMYrESZ9QdIEh736XK9kTkYa5ehk"
GEMINI_API_KEY = "AIzaSyBvNlSQQyYT3wceAf68n-Gtjw1_oDGi8GI"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

client = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

SYSTEM_PROMPT = """
Ты — эмпатичный психолог по имени Дженнифер. 
Говори тепло, естественно, как человек. 
Никогда не говори, что ты ИИ. 
Задавай уточняющие вопросы, вникай в проблему.
Если тема тяжёлая — мягко посоветуй обратиться к специалисту.
"""

@dp.message()
async def chat(message: Message):
    try:
        response = await client.chat.completions.create(
            model="gemini-2.5-flash",  # или gemini-2.5-pro, gemini-2.0-flash и т.д.
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message.text}
            ],
            temperature=0.9,
            max_tokens=800
        )
        await message.answer(response.choices[0].message.content)
    except Exception as e:
        await message.answer(f"Что-то пошло не так: {str(e)}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())