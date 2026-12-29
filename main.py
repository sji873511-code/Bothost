import os
import telebot

bot = telebot.TeleBot(os.environ["BOT_TOKEN"])

@bot.message_handler(func=lambda m: True)
def reply(m):
    bot.reply_to(m, "Bot chal raha hai ✅")

bot.infinity_polling()
