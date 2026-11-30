import telebot

from config import token
from logic import Pokemon

bot = telebot.TeleBot(token)


@bot.message_handler(commands=["go"])
def go(message):
    pokemon = Pokemon(message.from_user.username)
    bot.send_message(message.chat.id, pokemon.info())
    bot.send_photo(message.chat.id, pokemon.show_img())
    if pokemon.pokemon_number < 11:
        bot.send_message(message.chat.id, 'Бонус есть:')
        bot.send_photo(message.chat.id, pokemon.get_bonus())
    else:
        bot.send_message(message.chat.id, 'Бонус:')
        bot.send_photo(message.chat.id, pokemon.get_bonus())


bot.infinity_polling(none_stop=True)
