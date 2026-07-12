import telebot
from config import token
import telebot.util


bot = telebot.TeleBot(token)

class Car:
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand

    def info(self):
        return f"Цвет машины: {self.color}\nМарка машины: {self.brand}"

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Привет, я бот")

@bot.message_handler(commands=['info'])
def info_handler(message):
    bot.reply_to(message, "Этот бот предназначен для ...")

@bot.message_handler(content_types=['new_chat_members'])
def make_some(message):
    bot.send_message(message.chat.id, 'I accepted a new user!')
    bot.approve_chat_join_request(message.chat.id, message.from_user.id)

@bot.message_handler(commands=['car'])
def car_handler(message):
    args = telebot.util.extract_arguments(message.text).split()

    if len(args) != 2:
        bot.reply_to(message, "Использование: /car цвет марка")
        return

    color, brand = args
    car = Car(color, brand)

    bot.reply_to(message, car.info())

@bot.message_handler(content_types=['photo'])
def photo_handler(message):
    bot.reply_to(message, "📷 Фото получено!")

@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)

bot.infinity_polling()

