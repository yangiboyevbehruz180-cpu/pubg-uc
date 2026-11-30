"""
PUBG UC + Telegram Stars sotuv boti
Botni ishga tushirish: python bot.py
Talab: pip install pyTelegramBotAPI
"""
import telebot
from telebot import types

# ⚠️ SHU YERGA O'Z BOT TOKENINGIZNI QO'YING (@BotFather dan olasiz)
BOT_TOKEN = "9291802012:AAEg96mQAscPj3bDx2_mMgpV9p1mhjfLQH8"
# ⚠️ SHU YERGA O'Z ADMIN TELEGRAM ID YOZING (guruhga qo'shilmagan holda ishlashida kerak emas)
ADMIN_ID = 0

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")

# ─────────────────────────────────────────────
# /start buyruqlari
# ─────────────────────────────────────────────
@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_mini = types.KeyboardButton("🚀 Mini Appga kirish", web_app=types.WebAppInfo(url="https://miniapp-production-223bdc5f.up.railway.app/"))
    btn_uc   = types.KeyboardButton("🔥 PUBG UC")
    btn_star = types.KeyboardButton("⭐ Telegram Stars")
    btn_admin= types.KeyboardButton("👨‍💼 Admin bilan bog'lanish")
    markup.row(btn_mini)
    markup.row(btn_uc, btn_star)
    markup.row(btn_admin)

    bot.send_message(
        message.chat.id,
        f"👋 Salom, <b>{message.from_user.first_name}</b>!\n\n"
        "🛒 <b>Do'konimizga xush kelibsiz!</b>\n\n"
        "🔥 <b>PUBG UC</b> — eng tez narxlarda\n"
        "⭐ <b>Telegram Stars</b> — rasmiy narxlarda\n\n"
        "👇 Quyidagi tugmalardan birini tanlang:",
        reply_markup=markup
    )

# ─────────────────────────────────────────────
# Tugmalar
# ─────────────────────────────────────────────
@bot.message_handler(func=lambda m: m.text == "🔥 PUBG UC")
def uc_section(message):
    markup = types.InlineKeyboardMarkup()
    markup.row(types.InlineKeyboardButton("🛒 UC bo'limiga kirish", web_app=types.WebAppInfo(url="https://miniapp-production-223bdc5f.up.railway.app/")))
    markup.row(types.InlineKeyboardButton("👨‍💼 Admin", url=f"https://t.me/FLSLBOSLDJ"))
    bot.send_message(
        message.chat.id,
        "🔥 <b>PUBG UC bo'limi</b>\n\n"
        "💎 60 UC — 15 000 so'm\n"
        "💎 325 UC — 75 000 so'm\n"
        "💎 660 UC — 150 000 so'm\n"
        "💎 1800 UC — 380 000 so'm\n\n"
        "👇 Pastdagi tugma orqali rasmiy narxlarga o'ting:",
        reply_markup=markup
    )

@bot.message_handler(func=lambda m: m.text == "⭐ Telegram Stars")
def stars_section(message):
    markup = types.InlineKeyboardMarkup()
    markup.row(types.InlineKeyboardButton("🛒 Stars bo'limiga kirish", web_app=types.WebAppInfo(url="https://miniapp-production-223bdc5f.up.railway.app/")))
    markup.row(types.InlineKeyboardButton("👨‍💼 Admin", url=f"https://t.me/FLSLBOSLDJ"))
    bot.send_message(
        message.chat.id,
        "⭐ <b>Telegram Stars bo'limi</b>\n\n"
        "✨ 50 Stars — 20 000 so'm\n"
        "✨ 100 Stars — 38 000 so'm\n"
        "✨ 500 Stars — 185 000 so'm\n"
        "✨ 1000 Stars — 360 000 so'm\n\n"
        "👇 Pastdagi tugma orqali rasmiy narxlarga o'ting:",
        reply_markup=markup
    )

@bot.message_handler(func=lambda m: m.text == "👨‍💼 Admin bilan bog'lanish")
def admin(message):
    bot.send_message(message.chat.id, "👨‍💼 Admin: @FLSLBOSLDJ")

# ─────────────────────────────────────────────
# Mini App ichidagi "Sotib olish" tugmasi bosilganda
# ─────────────────────────────────────────────
@bot.message_handler(content_types=['web_app_data'])
def web_app_handler(message):
    try:
        data = eval(message.web_app_data.data)  # JSON
    except Exception:
        data = {}
    item = data.get("item")
    price = data.get("price")
    user = message.from_user

    text = (f"🆕 <b>Yangi buyurtma!</b>\n\n"
            f"👤 Mijoz: <a href='tg://user?id={user.id}'>{user.first_name}</a>\n"
            f"🆔 ID: <code>{user.id}</code>\n"
            f"📦 Mahsulot: <b>{item}</b>\n"
            f"💰 Narx: <b>{price} so'm</b>")

    bot.send_message(message.chat.id, "✅ Buyurtmangiz qabul qilindi!\n\n👨‍💼 Admin bir daqiqada javob beradi.")
    bot.send_message(ADMIN_ID, text)

# ─────────────────────────────────────────────
bot.infinity_polling(skip_pending=True)
