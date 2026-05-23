import os
from dotenv import load_dotenv
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# .env faylidan tokenni yuklash
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Botni reashtirish
bot = telebot.TeleBot(BOT_TOKEN)

# Ma'lumot matni (HTML formatida)
INFO_TEXT = (
    "┌─────────────────────────┐\n"
    "│    <b>NURALI DOSCHANOV</b>    │\n"
    "├─────────────────────────┤\n"
    "│ 👤 <b>Toliq ism:</b> Nurali Doschanov  │\n"
    "│ 💬 <b>Telegram:</b> @DoschanovNurali   │\n"
    "│ 🐙 <b>GitHub:</b> nuralidoschanov  │\n"
    "│ 📧 <b>Gmail:</b> nuralidoschanov69 │\n"
    "└─────────────────────────┘"
)

# Inline tugmalarni shakllantirish funksiyasi
def get_portfolio_keyboard():
    markup = InlineKeyboardMarkup(row_width=1)
    # Eslatma: Portfolio websaytingiz to'liq manzilini "https://namuna.vercel.app" ko'rinishida kiriting
    btn_portfolio = InlineKeyboardButton("🌐 Portfolio Websayt", url="https://vercel.com") 
    btn_github = InlineKeyboardButton("🐙 GitHub", url="https://github.com/nuralidoschanov")
    btn_telegram = InlineKeyboardButton("💬 Telegram Aloqa", url="https://t.me") # To'g'ri Telegram havola formati
    
    markup.add(btn_portfolio, btn_github, btn_telegram)
    return markup

# /start komandasi uchun handler
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id, INFO_TEXT, parse_mode='HTML', reply_markup=get_portfolio_keyboard())

# Salomlashish so'zlari uchun handler
@bot.message_handler(func=lambda msg: msg.text and msg.text.lower() in ["salom", "assalomu aleykum", "assalomu alaykum", "assalom alaykum"])
def send_greeting_and_portfolio(message):
    bot.send_message(message.chat.id, f"🤝 <b>Valeykum assalom!</b>\n\n{INFO_TEXT}", parse_mode='HTML', reply_markup=get_portfolio_keyboard())

# Boshqa barcha matnli xabarlar uchun handler
@bot.message_handler(func=lambda msg: True)
def send_portfolio_info(message):
    bot.send_message(message.chat.id, INFO_TEXT, parse_mode='HTML', reply_markup=get_portfolio_keyboard())

# Botni uzluksiz ishga tushirish
if __name__ == "__main__":
    print("Bot muvaffaqiyatli ishga tushdi...")
    bot.infinity_polling()
