import telebot
from telebot import types

bot = telebot.TeleBot('6380397793:AAFVV3_2g3UDBcQYyE7m-rLU41_JxcLutg4')

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "hi :)")

@bot.message_handler(commands=["about_us"])
def send_about(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = types.Keyboardbutton("Join Channel")
    item2 = types.Keyboardbutton("")
    markup.add(item1, item2)

    bot.send_message(message.chat.id, "", reply_markup=markup)


if __name__ == "__main__":
    bot.polling()