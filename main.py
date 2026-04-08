import os
import telebot
from flask import Flask
from threading import Thread

# التوكن الخاص بك
API_TOKEN = '8661351322:AAGeC5Prid5LG1lQ1mZkIHz1qmj-LtPjz88'
bot = telebot.TeleBot(API_TOKEN)

# اسم القناة الجديد
CHANNEL_NAME = "C-20 TECH"

# سيرفر Flask لإبقاء البوت يعمل 24 ساعة على الاستضافة
app = Flask('')

@app.route('/')
def home():
    return f"سيرفر {CHANNEL_NAME} يعمل بنجاح!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# رد البوت على الرسائل
@bot.message_handler(func=lambda message: True)
def handle_messages(message):
    user_text = message.text
    
    # رسالة ترحيبية باسم القناة الجديد
    reply = (f"مرحباً بك في بوت {CHANNEL_NAME} التقني! 🤖\n\n"
             f"لقد استلمت طلبك: ({user_text})\n\n"
             "أنا حالياً في مرحلة البرمجة لأتمكن من صنع السكربتات والرد على استفساراتكم بذكاء. انتظرونا!")
    
    bot.reply_to(message, reply)

if __name__ == "__main__":
    keep_alive() # تشغيل سيرفر الويب
    print(f"بوت {CHANNEL_NAME} بدأ العمل...")
    bot.polling(none_stop=True)
