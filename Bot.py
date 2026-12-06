
import os
import telebot

TOKEN = os.environ.get("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN is missing")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "Welcome to JPTN Signals Bot! Your bot is online.")

@bot.message_handler(commands=["help"])
def help_command(message):
    bot.reply_to(message, "JPTN Signals is working!")

bot.infinity_polling()
