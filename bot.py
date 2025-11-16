import telebot
import os

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = os.getenv("ADMIN_ID")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda message: True)
def forward_to_admin(message):
    text = f"پیام جدید:\n\n{message.text}\n\nاز طرف: @{message.from_user.username}"
    bot.send_message(ADMIN_ID, text)

bot.infinity_polling()
