import os

import telebot
from dotenv import load_dotenv

# Завантажуємо змінні з файлу .env
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise SystemExit("Помилка: не знайдено BOT_TOKEN у файлі .env")

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        f"Привіт, {message.from_user.first_name}! Я ехо-бот 🤖\n"
        "Напиши мені будь-що, і я це повторю."
    )


@bot.message_handler(content_types=['text'])
def echo(message):
    bot.send_message(message.chat.id, message.text)


def main():
    print("Бот запущений...")
    bot.infinity_polling()


# Точка входу
if __name__ == "__main__":
    main()
