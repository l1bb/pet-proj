from telebot import TeleBot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
import os
from dotenv import load_dotenv, find_dotenv
import requests
import json
import datetime
from pycbrf import ExchangeRates


load_dotenv(find_dotenv())
name = {
    "Данные": "данные"
}
AP = os.getenv('api_wth')
bot = TeleBot(os.getenv('TOKEN'))
@bot.message_handler(commands=["start"])
def send_welcome(message):
    markup = ReplyKeyboardMarkup(row_width=1)
    for new_name in name.keys():
        item_button = KeyboardButton(new_name)
        markup.add(item_button)
    bot.send_message(message.chat.id, "Запускай", reply_markup=markup)

@bot.message_handler(content_types=['text'])
def send_data(message):
    res = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q=Moscow&appid={AP}')
    dat = json.loads(res.text)
    a = dat["main"]["temp"] - 273
    b = dat['wind']['speed']
    c = dat['clouds']['all']
    rate = ExchangeRates(str(datetime.datetime.now())[:10])
    val1 = rate['USD']
    val2 = rate['EUR']
    current_date_time = datetime.datetime.now()
    bot.reply_to(message, f'Сейчас {current_date_time} \nПогода: {round(a)} ℃ \n{b} м/с \nОблачность:{c}% \n \nКурсы валют: \nEUR: {val2.value} рублей \nUSD: {val1.value} рублей')

bot.infinity_polling()