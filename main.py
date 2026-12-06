from random import randint

import telebot

from config import token
from logic import Fighter, Pokemon, Wizard

bot = telebot.TeleBot(token)


@bot.message_handler(commands=["go"])
def go(message):
    if message.from_user.username not in Pokemon.pokemons:
        x = randint(1, 3)
        if x == 1:
            pokemon = Pokemon(message.from_user.username)
        elif x == 2:
            pokemon = Fighter(message.from_user.username)
        else:
            pokemon = Wizard(message.from_user.username)
        bot.send_message(message.chat.id, pokemon.info())
        bot.send_photo(message.chat.id, pokemon.show_img())
        bot.send_message(message.chat.id, "Бонус:")
        bot.send_photo(message.chat.id, pokemon.bonus)
    else:
        return bot.send_message(message.chat.id, "У тебя уже есть покемон")
    

@bot.message_handler(commands=["info"])
def info(message):
    
    if message.from_user.username in Pokemon.pokemons:
        pokemon = Pokemon.pokemons[message.from_user.username]
        bot.send_message(message.chat.id, pokemon.info())
        bot.send_photo(message.chat.id, pokemon.show_img())
        bot.send_message(message.chat.id, "Бонус:")
        bot.send_photo(message.chat.id, pokemon.bonus)
    else:
        return bot.send_message(message.chat.id, "У тебя ещё нет покемона")

bot.infinity_polling(none_stop=True)
