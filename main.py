import os
import telebot
from config import BOT_TOKEN, BOT_USERNAME

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start_cmd(message):
    chat_id = message.chat.id
    first_name = message.from_user.first_name
    
    welcome = f"""<tg-emoji emoji-id="5386626765781221291">🌟</tg-emoji> <b>HELLO I AM NOOB</b> <tg-emoji emoji-id="5386626765781221291">🌟</tg-emoji>"""
    
    bot.send_message(chat_id, welcome, parse_mode='HTML')

if __name__ == '__main__':
    print(f"Bot @{BOT_USERNAME} started!")
    bot.remove_webhook()
    bot.infinity_polling()
