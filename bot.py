import os
import telebot
from telebot import types

TOKEN = os.getenv('BOT_TOKEN', '8539648134:AAHjaBG--f8WSg4JPUZNzxYmVX3ckPPAlHA')
bot = telebot.TeleBot(TOKEN)

def main_menu():
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    btn1 = types.KeyboardButton('🎯 خرید اشتراک')
    btn2 = types.KeyboardButton('📊 اشتراک‌های من')
    btn3 = types.KeyboardButton('💰 افزایش اعتبار')
    btn4 = types.KeyboardButton('🎁 اعتبار رایگان')
    btn5 = types.KeyboardButton('👤 حساب کاربری')
    btn6 = types.KeyboardButton('🆘 پشتیبانی')
    markup.add(btn1, btn2, btn3, btn4, btn5, btn6)
    return markup

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "✅ بات فعال شد!", reply_markup=main_menu())

print("🤖 بات اجرا شد...")
bot.polling(none_stop=True) 
اضافه کردن بات فارسی
