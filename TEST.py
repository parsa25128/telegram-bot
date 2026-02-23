import telebot
from telebot.types import ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery
id1 = 8467319181
id2 = 1461178363   #che pesari
id3 = 7984839331
id4 = 1461007237
ADMIN_ID = 5715821224
bot = telebot.TeleBot('8502286838:AAEzvDDa7XRHy73IZdbS7xTsX9v-p-CMV_Y')
@bot.message_handler(commands=['start'])
def start(message):
    markup = InlineKeyboardMarkup()
    key1 = InlineKeyboardButton("1" , url=f"tg://user?id={id1}")
    key2 = InlineKeyboardButton("2" , url=f"tg://user?id={id2}")
    key3 = InlineKeyboardButton("3" , url=f"tg://user?id={id3}")
    key4 = InlineKeyboardButton("4" , url=f"tg://user?id={id4}")
    markup.add(key1,key2,key3,key4, row_width=2)
    if message.from_user.id == 5715821224:
        bot.send_message(message.chat.id, "hi", reply_markup=markup)

# --- شروع پولینگ ربات ---
if __name__ == "__main__":
    print("🤖 ربات در حال اجرا است...")
    print(f"🆔 آیدی ادمین: {ADMIN_ID}")
    print("⚡ برای توقف ربات: Ctrl+C")
    
    try:
        bot.infinity_polling()
    except KeyboardInterrupt:
        print("\n🛑 ربات متوقف شد.")