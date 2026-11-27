import telebot
from dotenv import load_dotenv
import os
import utils


load_dotenv()
token = os.getenv("TOKEN")


bot = telebot.TeleBot(token)
print("Бот запущено!")


@bot.message_handler(commands=["start"])
def start_message(message):
    name = message.from_user.first_name
    bot.send_message(message.chat.id, f"{name}, І тобі перший привіт!")


@bot.message_handler(commands=["password"])
def password_message(message):
    result = utils.generate_password()
    bot.send_message(message.chat.id, f"ось надійний пароль {result}")


@bot.message_handler(commands=["joke"])
def joke_message(message):
    result = utils.generate_joke()
    bot.send_message(message.chat.id, f"ось шутка {result}")


@bot.message_handler(commands=["future"])
def future_message(message):
    result = utils.predict_future()
    bot.send_message(message.chat.id, f"гадаю гадаю!!! ....... {result}!")


@bot.message_handler(commands=["quote"])
def quote_message(message):
    result = utils.generate_quote()
    bot.send_message(message.chat.id, f" {result}")


@bot.message_handler(commands=["coin"])
def coin_message(message):
    result = utils.flip_coin()
    bot.send_message(message.chat.id, f"на монетці випало {result}")


@bot.message_handler(commands=["dice"])
def dice_message(message):
    result = utils.roll_dice()
    bot.send_message(message.chat.id, f"на кубику випало {result}")


@bot.message_handler(commands=["help"])
def help_message(message):
    bot.send_message(message.chat.id, "А шо ти хочеш, чим допомогти?")


@bot.message_handler(content_types=["text"])
def text_message(message):
    text = message.text
    if text == "Привіт":
        bot.send_message(message.chat.id, "Привіт!!!")
    elif text == "Папа":
        bot.send_message(message.chat.id, "Папа!")
    else:
        bot.send_message(message.chat.id, "Я тебе не поняв(((")


bot.infinity_polling()
