import telebot

# Bu yerga BotFather'dan olgan tokeningizni joylashtiring
BOT_TOKEN = "8663019311:AAHsMRFL0vcvBc0XO_5ROSmFVcSorV5Cq3g"

bot = telebot.TeleBot(BOT_TOKEN)

# /start va /help buyruqlari uchun handler
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Salom! Men echo botman. Nima yozsangiz, xuddi o'shani qaytaraman! 🤖")

# Kelgan barcha matnli xabarlarni qaytaruvchi handler (Echo)
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

# Botni uzluksiz ishga tushirish
if __name__ == "__main__":
    print("Bot muvaffaqiyatli ishga tushdi...")
    bot.infinity_polling()