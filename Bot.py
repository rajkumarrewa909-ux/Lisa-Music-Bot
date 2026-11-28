import os
import telebot

TOKEN = os.getenv("9197767170:AAG4w_JQPVjyjG8ZHs-ipzIZfi4WMHCzBBk")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "🎵 Welcome to Lisa Music Bot! ❤️\n\n"
        "Send /help to see commands."
    )

@bot.message_handler(commands=['help'])
def help(message):
    bot.reply_to(
        message,
        "🎶 Lisa Music Bot\n\n"
        "/start - Start bot\n"
        "/help - Help"
    )

print("Lisa Music Bot Started!")
bot.infinity_polling()
