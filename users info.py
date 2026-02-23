import sqlite3
import time

# ایجاد دیتابیس منحصر به فرد برای هر ربات
def create_unique_db():
    # ایجاد نام منحصر به فرد برای دیتابیس
    db_name = f"db_{int(time.time())}.db"
    conn = sqlite3.connect(db_name)
    return conn

# ایجاد جدول برای ذخیره اطلاعات کاپل‌ها
def create_couples_table():
    conn = create_unique_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS couples(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            requester_user_id INTEGER,
            requester_username TEXT,
            requester_fullname TEXT,
            partner_user_id INTEGER,
            partner_username TEXT,
            partner_fullname TEXT,
            relationship_start_date TEXT,
            bot_start_date TEXT,
            requester_birthday TEXT,
            partner_birthday TEXT
        );
    """)
    conn.commit()
    conn.close()

# فراخوانی برای ایجاد جدول
create_couples_table()
print("Table created successfully!")
