#7333229429:AAF2SFALw1AF-OmDYRoptb8dawdzA6GXOcI  par3a bot
#8554973400:AAHhWx2KUwj_KKoMbqov_zR8iHplIbbyd8U  P&R bot
import sqlite3
import telebot
from telebot.types import ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup , CallbackQuery
import logging

logger = telebot.logger
telebot.logger.setLevel(logging.INFO)

bot = telebot.TeleBot('8554973400:AAHhWx2KUwj_KKoMbqov_zR8iHplIbbyd8U')

my_id = 7246283318
raha_id = 6748101391

#ورود کاربر و تشخیص هویت کاربر
@bot.message_handler(commands=['start'])
def check_raha(message):
    logger.info(message)
    bot.send_message(message.chat.id, "are you raha? (yes/no):")
    bot.register_next_step_handler(message, is_raha)
def is_raha(message):
    markup = InlineKeyboardMarkup()
    button1 = InlineKeyboardButton(text="send message" , callback_data="send_message")
    button2 = InlineKeyboardButton(text="nothing" , callback_data="nothing")
    markup.add(button1)
    markup.add(button2)
    if message.text == "yes" or message.text == "Yes" or message.text == "YES":
        bot.send_message(message.chat.id, "well, welcome raha. what you want to do?", reply_markup=markup)
        logger.info()
    elif message.text == "no" or message.text == "No" or message.text == "NO" or message.text == "nO":
        bot.send_message(message.chat.id, "you are not raha, goodbye.")
    else:
        bot.send_message(message.chat.id , "please enter a valide answer.")
        check_raha(message)

#ارسال پیام
@bot.callback_query_handler(func = lambda call : call.data == "send_message")
def message_sender(call):
    
    bot.send_message(call.message.chat.id , "enter your message: ")



# شروع polling
bot.infinity_polling()
