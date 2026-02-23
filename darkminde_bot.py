import telebot
from telebot.types import ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery
import logging
import time

# تنظیمات لاگینگ
logger = telebot.logger
telebot.logger.setLevel(logging.INFO)

# ایجاد شیء ربات با توکن
bot = telebot.TeleBot('8502286838:AAEzvDDa7XRHy73IZdbS7xTsX9v-p-CMV_Y')
bot2 = telebot.TeleBot('7333229429:AAF2SFALw1AF-OmDYRoptb8dawdzA6GXOcI')

# آیدی ادمین (شما)
ADMIN_ID = 5715821224

# دیکشنری برای ذخیره موقت اطلاعات بین مراحل پاسخ
pending_replies = {}

# دیکشنری برای ذخیره پیام‌های دریافتی از کاربران
user_messages = {}

# دیکشنری برای ذخیره اطلاعات callback (راه‌حل ۲)
callback_store = {}

#دیکشنری برای ذخیره اعضایی که بات را استارت کرده اند
bot_user = [5715821224]


#ارسال پیام عمومی
@bot.message_handler(commands=['send_message_to_every_one'])
def give_massage(message):
    bot.send_message(ADMIN_ID, text="please enter the message:")
    bot.register_next_step_handler(message=message, callback=send_message_to_every_one)
def send_message_to_every_one(message):
    for user_id in bot_user:
        bot.send_message(chat_id=user_id, text=message.text)
        

# --- تابع شروع ربات ---
@bot.message_handler(commands=['start'])
def start_bot(message):
    #افزودن به لیست کاربران
    if message.from_user.id not in bot_user:
        bot_user.append(message.from_user.id)
        bot2.send_message(ADMIN_ID, f"bot_user has been updated: \n{bot_user}")

    """تابع شروع ربات - نمایش منوی اصلی به کاربر"""
    logger.info(f"Start command from user {message.from_user.id}")
    
    # ایجاد کیبورد inline با دو دکمه
    markup = InlineKeyboardMarkup()
    
    # دکمه اول: تنظیم نام مستعار (فعلاً غیرفعال)
    button_nickname = InlineKeyboardButton(
        text="📝 تنظیم نام مستعار", 
        callback_data="set_nickname"
    )
    
    # دکمه دوم: ارسال پیام به ادمین
    button_send_message = InlineKeyboardButton(
        text="📨 ارسال پیام به ادمین", 
        callback_data="send_message"
    )
    
    # اضافه کردن دکمه‌ها به کیبورد
    markup.add(button_nickname, button_send_message, row_width=1)
    
    # ارسال پیام خوشامدگویی با کیبورد
    welcome_text = (
        "👋 سلام! به ربات پیام خصوصی خوش آمدید.\n\n"
        "📌 می‌توانید پیام خود را به ادمین ارسال کنید و پاسخ دریافت نمایید."
    )
    
    bot.send_message(
        chat_id=message.chat.id,
        text=welcome_text,
        reply_markup=markup
    )


    #ارسال پیام مشاهده پروفایل برای هر استارت بات
    reply = InlineKeyboardMarkup()
    profile_button = InlineKeyboardButton(
        text="👤 مشاهده پروفایل",
        url=f"tg://user?id={message.from_user.id}")
    reply.add(profile_button)

    check_id = message.from_user.username
    if check_id != None:
        bot.send_message(chat_id=ADMIN_ID, 
                         text=f"a user with this username, started the bot: \n @{message.from_user.username}, \n name:{ message.from_user.first_name}", 
                         reply_markup=reply)
    else:
        bot.send_message(chat_id=ADMIN_ID,
                         text=f"a user start the bot. \nname: {message.from_user.first_name or ""}")
    

# --- تابع مدیریت کلیک روی دکمه تنظیم نام مستعار ---
@bot.callback_query_handler(func=lambda call: call.data == "set_nickname")
def handle_set_nickname(call):
    """مدیریت کلیک روی دکمه تنظیم نام مستعار"""
    response_text = (
        "⏳ این قابلیت در حال توسعه است.\n"
        "به زودی امکان تنظیم نام مستعار اضافه خواهد شد."
    )
    
    # پاسخ به callback (حذف ساعت گردان)
    bot.answer_callback_query(callback_query_id=call.id, text="قابلیت در حال توسعه")
    
    # ارسال پیام به کاربر
    bot.send_message(
        chat_id=call.message.chat.id,
        text=response_text
    )

# --- تابع مدیریت کلیک روی دکمه ارسال پیام ---
@bot.callback_query_handler(func=lambda call: call.data == "send_message")
def handle_send_message(call):
    """مدیریت کلیک روی دکمه ارسال پیام - درخواست پیام از کاربر"""
    # پاسخ به callback (حذف ساعت گردان)
    bot.answer_callback_query(callback_query_id=call.id, text="لطفاً پیام خود را بنویسید")
    
    # درخواست پیام از کاربر
    prompt_text = (
        "📝 لطفاً پیام خود را وارد کنید:\n\n"
        "✅ پس از ارسال پیام، ادمین در اسرع وقت پاسخ خواهد داد."
    )
    
    bot.send_message(
        chat_id=call.message.chat.id,
        text=prompt_text
    )
    
    # ثبت تابع بعدی برای دریافت پیام کاربر
    bot.register_next_step_handler(
        message=call.message,
        callback=process_user_message
    )

# --- تابع پردازش پیام کاربر ---
def process_user_message(message):
    """دریافت و پردازش پیام کاربر و ارسال آن به ادمین"""
    
    # اگر پیام خالی باشد
    if not message.text or message.text.strip() == "":
        bot.send_message(
            chat_id=message.chat.id,
            text="⚠️ پیام نمی‌تواند خالی باشد. لطفاً پیام معتبری ارسال کنید."
        )
        bot.register_next_step_handler(message, process_user_message)
        return
    
    # اطلاعات کاربر
    user_id = message.from_user.id
    username = message.from_user.username or "بدون_نام_کاربری"
    first_name = message.from_user.first_name or ""
    last_name = message.from_user.last_name or ""
    full_name = f"{first_name} {last_name}".strip()
    
    # محدود کردن طول رشته‌ها
    username = username[:30]  # حداکثر 30 کاراکتر
    full_name = full_name[:30] if full_name else ""
    
    # متن پیام کاربر
    user_message = message.text[:1000]  # حداکثر 1000 کاراکتر
    
    # ایجاد کلید منحصر به فرد برای این پیام
    timestamp = int(time.time())
    message_key = f"{user_id}_{timestamp}"
    
    # ذخیره پیام در دیکشنری
    user_messages[message_key] = {
        'user_id': user_id,
        'username': username,
        'full_name': full_name,
        'original_message': user_message,
        'timestamp': timestamp
    }
    
    # ایجاد یک کلید ساده برای callback store
    store_key = f"cb_{timestamp}_{user_id % 1000}"  # کوتاه و ساده
    
    # ذخیره اطلاعات در callback_store
    callback_store[store_key] = {
        'message_key': message_key,
        'user_id': user_id,
        'username': username,
        'full_name': full_name,
        'message_preview': user_message[:50]  # فقط 50 کاراکتر اول
    }
    
    # پاکسازی callback_store قدیمی (اختیاری)
    cleanup_callback_store()
    
    # ایجاد دکمه پاسخ برای ادمین
    reply_markup = InlineKeyboardMarkup()
    
    # دکمه پاسخ به کاربر
    reply_button = InlineKeyboardButton(
        text=f"📤 پاسخ به {full_name[:15] if full_name else username[:15]}",
        callback_data=f"r_{store_key}"  # خیلی کوتاه!
    )
    
    # دکمه مشاهده پروفایل کاربر
    profile_button = InlineKeyboardButton(
        text="👤 مشاهده پروفایل",
        url=f"tg://user?id={user_id}"
    )
    
    # اضافه کردن دکمه‌ها به کیبورد
    reply_markup.add(reply_button)
    reply_markup.add(profile_button)
    
    # متن پیام برای ادمین (ساده و بدون Markdown)
    admin_message_text = (
        f"📩 پیام جدید دریافت شد\n\n"
        f"👤 فرستنده:\n"
        f"نام: {full_name or 'نامشخص'}\n"
        f"آیدی: {user_id}\n"
        f"کاربری: @{username if username != 'بدون_نام_کاربری' else 'ندارد'}\n\n"
        f"🕒 زمان: {time.ctime(timestamp)}\n\n"
        f"📝 پیام:\n{user_message}\n\n"
        f"🔑 کد: {message_key}"
    )
    
    # ارسال پیام به ادمین
    try:
        bot.send_message(
            chat_id=ADMIN_ID,
            text=admin_message_text,
            reply_markup=reply_markup
        )
    except Exception as e:
        logger.error(f"Error sending to admin: {e}")
        # تلاش مجدد بدون دکمه
        bot.send_message(
            chat_id=ADMIN_ID,
            text=f"پیام جدید از {full_name}: \n{user_message[:300]}"
        )
    
    # تأیید ارسال به کاربر
    confirmation_text = (
        "✅ پیام شما با موفقیت ارسال شد!\n\n"
        "🔔 ادمین در اسرع وقت پاسخ شما را خواهد داد."
    )
    
    bot.send_message(
        chat_id=message.chat.id,
        text=confirmation_text
    )

def cleanup_callback_store():
    """پاکسازی callback_store قدیمی"""
    current_time = int(time.time())
    keys_to_delete = []
    
    for key, data in callback_store.items():
        # اگر با cb_ شروع می‌شود و timestamp را می‌توان استخراج کرد
        if key.startswith('cb_'):
            try:
                # استخراج timestamp از کلید (فرمت: cb_TIMESTAMP_RANDOM)
                parts = key.split('_')
                if len(parts) >= 2:
                    key_time = int(parts[1])
                    # اگر بیش از 24 ساعت گذشته باشد
                    if current_time - key_time > 86400:
                        keys_to_delete.append(key)
            except:
                pass
    
    for key in keys_to_delete:
        del callback_store[key]
    
    if keys_to_delete:
        logger.info(f"Cleaned up {len(keys_to_delete)} old callback entries")

# --- تابع مدیریت کلیک ادمین روی دکمه پاسخ ---
@bot.callback_query_handler(func=lambda call: call.data.startswith('r_'))
def handle_admin_reply_callback(call):
    """مدیریت کلیک ادمین روی دکمه پاسخ"""
    
    # فقط ادمین می‌تواند پاسخ دهد
    if call.from_user.id != ADMIN_ID:
        bot.answer_callback_query(
            callback_query_id=call.id,
            text="❌ فقط ادمین می‌تواند پاسخ دهد",
            show_alert=True
        )
        return
    
    try:
        # استخراج store_key از callback_data
        store_key = call.data[2:]  # حذف 'r_'
        
        # بررسی وجود store_key در callback_store
        if store_key not in callback_store:
            bot.answer_callback_query(
                callback_query_id=call.id,
                text="❌ این پیام منقضی شده است",
                show_alert=True
            )
            return
        
        # دریافت اطلاعات از callback_store
        callback_data = callback_store[store_key]
        message_key = callback_data['message_key']
        target_user_id = callback_data['user_id']
        target_username = callback_data['username']
        target_full_name = callback_data['full_name']
        message_preview = callback_data['message_preview']
        
        # حذف از callback_store (اختیاری)
        # del callback_store[store_key]
        
        # ذخیره اطلاعات در pending_replies
        current_time = int(time.time())
        pending_replies[ADMIN_ID] = {
            'message_key': message_key,
            'target_user_id': target_user_id,
            'target_username': target_username,
            'target_full_name': target_full_name,
            'store_key': store_key,
            'timestamp': current_time
        }
        
        # پاسخ به callback
        bot.answer_callback_query(
            callback_query_id=call.id,
            text="✅ لطفاً پاسخ خود را بنویسید"
        )
        
        # درخواست پاسخ از ادمین
        prompt_text = (
            f"📝 در حال پاسخ به:\n"
            f"👤 {target_full_name or target_username}\n"
            f"📄 پیام: {message_preview}...\n\n"
            f"✏️ لطفاً پاسخ خود را وارد کنید:\n"
            f"(برای لغو /cancel را ارسال کنید)"
        )
        
        bot.send_message(
            chat_id=call.message.chat.id,
            text=prompt_text
        )
        
        # ثبت تابع بعدی برای دریافت پاسخ ادمین
        bot.register_next_step_handler(
            message=call.message,
            callback=process_admin_reply
        )
        
    except Exception as e:
        logger.error(f"Error in handle_admin_reply_callback: {e}")
        bot.answer_callback_query(
            callback_query_id=call.id,
            text="❌ خطا در پردازش درخواست",
            show_alert=True
        )

# --- تابع پردازش پاسخ ادمین ---
def process_admin_reply(message):
    """دریافت و پردازش پاسخ ادمین و ارسال آن به کاربر"""
    
    # بررسی لغو توسط ادمین
    if message.text and message.text.strip() == '/cancel':
        if ADMIN_ID in pending_replies:
            del pending_replies[ADMIN_ID]
        bot.send_message(
            chat_id=message.chat.id,
            text="❌ پاسخ‌دهی لغو شد."
        )
        return
    
    # بررسی وجود pending reply
    if ADMIN_ID not in pending_replies:
        bot.send_message(
            chat_id=message.chat.id,
            text="❌ جلسه پاسخ‌دهی منقضی شده است."
        )
        return
    
    try:
        # دریافت اطلاعات از pending_replies
        reply_info = pending_replies[ADMIN_ID]
        message_key = reply_info['message_key']
        target_user_id = reply_info['target_user_id']
        target_username = reply_info['target_username']
        target_full_name = reply_info['target_full_name']
        store_key = reply_info.get('store_key', '')
        
        # متن پاسخ ادمین
        admin_reply_text = message.text
        
        # حذف از pending_replies
        del pending_replies[ADMIN_ID]
        
        # حذف از callback_store (اگر وجود دارد)
        if store_key and store_key in callback_store:
            del callback_store[store_key]
        
        # ارسال پاسخ به کاربر
        try:
            user_reply_text = (
                f"📬 شما یک پاسخ جدید دارید!\n\n"
                f"📝 پاسخ ادمین:\n{admin_reply_text}\n\n"
                f"💬 برای ادامه مکالمه، پیام جدید ارسال کنید."
            )
            
            bot.send_message(
                chat_id=target_user_id,
                text=user_reply_text
            )
            
            # تأیید به ادمین
            confirmation_text = (
                f"✅ پاسخ شما با موفقیت ارسال شد!\n\n"
                f"👤 به: {target_full_name or target_username}\n"
                f"📝 پاسخ شما: {admin_reply_text[:100]}..."
            )
            
            bot.send_message(
                chat_id=message.chat.id,
                text=confirmation_text
            )
            
        except Exception as send_error:
            # اگر کاربر ربات را بلاک کرده باشد
            logger.error(f"Error sending to user: {send_error}")
            bot.send_message(
                chat_id=message.chat.id,
                text=f"❌ خطا در ارسال پاسخ. ممکن است کاربر ربات را بلاک کرده باشد."
            )
        
    except Exception as e:
        logger.error(f"Error in process_admin_reply: {e}")
        bot.send_message(
            chat_id=message.chat.id,
            text=f"❌ خطا در ارسال پاسخ: {str(e)[:100]}"
        )

# --- تابع مدیریت command پاسخ (قدیمی) ---
@bot.message_handler(commands=['answer'])
def handle_old_answer_command(message):
    """مدیریت دستور قدیمی answer - فقط برای اطلاع‌رسانی"""
    
    if message.from_user.id == ADMIN_ID:
        info_text = (
            "⚠️ روش پاسخ‌دهی تغییر کرده است!\n\n"
            "📌 از این پس برای پاسخ دادن:\n"
            "1. روی دکمه 📤 'پاسخ به ...' در پیام کاربر کلیک کنید\n"
            "2. سپس پاسخ خود را بنویسید\n\n"
            "✅ نیازی به استفاده از دستور /answer نیست."
        )
    else:
        info_text = (
            "⚠️ این دستور فقط برای ادمین قابل استفاده است."
        )
    
    bot.send_message(
        chat_id=message.chat.id,
        text=info_text
    )

# --- تابع پاک‌سازی دوره‌ای ---
def periodic_cleanup():
    """پاک‌سازی دوره‌ای داده‌های قدیمی"""
    current_time = int(time.time())
    
    # پاک‌سازی pending_replies قدیمی
    keys_to_delete = []
    for admin_id, reply_info in pending_replies.items():
        if current_time - reply_info.get('timestamp', 0) > 3600:  # 1 ساعت
            keys_to_delete.append(admin_id)
    
    for key in keys_to_delete:
        del pending_replies[key] 
    
    if keys_to_delete:
        logger.info(f"Cleaned {len(keys_to_delete)} old pending replies")
    
    # پاک‌سازی user_messages قدیمی 

# --- شروع پولینگ ربات ---
if __name__ == "__main__":
    print("🤖 ربات در حال اجرا است...")
    print(f"🆔 آیدی ادمین: {ADMIN_ID}")
    print("⚡ برای توقف ربات: Ctrl+C")
    
    try:
        bot.infinity_polling()
    except KeyboardInterrupt:
        print("\n🛑 ربات متوقف شد.")