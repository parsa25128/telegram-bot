import telebot
from telebot.types import ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery



# ایجاد شیء ربات با توکن
bot = telebot.TeleBot('8422104400:AAEjsit1uF15I1F-GfSV2L5wxxC9SkNvR3w')

# آیدی ادمین (شما)
ADMIN_ID = 5715821224



@bot.message_handler(commands=['start'])
def start_bot(message):
    reply = InlineKeyboardMarkup()
    profile_button = InlineKeyboardButton(text="👤 مشاهده پروفایل", callback_data="profile")
    reply.add(profile_button)
    
    bot.send_message(chat_id=ADMIN_ID,
                     text=f"A user started the bot:\n@{message.from_user.username or 'no username'}",
                     reply_markup=reply)





if __name__ == "__main__":
    print("🤖 ربات در حال اجرا است...")
    print(f"🆔 آیدی ادمین: {ADMIN_ID}")
    print("⚡ برای توقف ربات: Ctrl+C")
    
    try:
        bot.infinity_polling()
    except KeyboardInterrupt:
        print("\n🛑 ربات متوقف شد.")