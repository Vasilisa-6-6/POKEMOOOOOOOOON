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
            pokemon = Pokemon(message.from_user.username, 100, 130, 5, 10)
        elif x == 2:
            pokemon = Fighter(message.from_user.username, 110, 120, 13, 20)
        else:
            pokemon = Wizard(message.from_user.username, 130, 150, 10, 15)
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
    

@bot.message_handler(commands=["attack"])
def attack(message):
    if message.reply_to_message:
        if message.from_user.username in Pokemon.pokemons:
            if message.reply_to_messaage.from_user_username in Pokemon.pokemons:
                pokemon = Pokemon.pokemons[message.from_user.username]
                enemy_pokemon = Pokemon.pokemons[message.reply_to_message.from_user_username]
                bot.send_message(message.chat.id, pokemon.attack(enemy_pokemon))
            else:
                bot.send_message(message.chat.id, "У того, с кем ты хочешь сразиться нет покемона")
        else:
            return bot.send_message(message.chat.id, "У тебя ещё нет покемона")
    else:
        bot.send_message(message.chat.id, "Эта команда должна быть отправленна в ответ на того, с кем ты хочешь сразиться")


@bot.message_handler(commands=["feed"])
def feed(message):
    if message.from_user.username in Pokemon.pokemons:
        pokemon = Pokemon.pokemons[message.from_user.username]
        
        bot.send_message(message.chat.id, pokemon.feed())
    else:
        return bot.send_message(message.chat.id, "У тебя ещё нет покемона")

bot.infinity_polling(none_stop=True)
