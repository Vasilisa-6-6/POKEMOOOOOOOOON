from random import randint, choice
from typing import ClassVar

import requests


bonus = ['https://i.pinimg.com/originals/d7/dc/33/d7dc33f66deeae2669d3280874a7e2a8.jpg?nii=t', 'https://i.pinimg.com/736x/b7/95/2a/b7952ad78be10e4c8e2eadf6ed37b36f.jpg', 'https://avatars.mds.yandex.net/i?id=98c5070c6531d3907233b9097118e7e7_l-8236365-images-thumbs&n=13', 'https://masterpiecer-images.s3.yandex.net/1d2154f52b0011ee9e70522415d39c57:upscaled', 'https://i.pinimg.com/originals/b2/b2/3d/b2b23dfbfcac07641c2ca85ae3c3da48.jpg', 'https://i.pinimg.com/736x/f5/b9/a1/f5b9a1c00be7ead0a2fb5f3a7756f0d9.jpg']


class Pokemon:
    pokemons:ClassVar[dict] = {}
    # Инициализация объекта (конструктор)
    def __init__(self, pokemon_trainer):

        self.pokemon_trainer = pokemon_trainer   

        self.pokemon_number = randint(1,1000)
        self.img = self.get_img()
        self.name = self.get_name()
    
        if self.pokemon_number < 11:
            self.bonuss = choice(bonus)
            self.bonus = self.get_bonus()
        else:
            self.bonuss = 'https://multiwork.org/wp-content/uploads/2025/01/unnamed-75.jpg'
            self.bonus = self.get_bonus()
        Pokemon.pokemons[pokemon_trainer] = self

    # Метод для получения картинки покемона через API
    def get_img(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['sprites']['other']['official-artwork']['front_default'])
        else:
            return "https://http.cat/images/418.jpg"
    
    # Метод для получения имени покемона через API
    def get_name(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['forms'][0]['name'])
        else:
            return "Pikachu"


    # Метод класса для получения информации
    def info(self):
        return f"Имя твоего покеомона: {self.name}"

    # Метод класса для получения картинки покемона
    def show_img(self):
        return self.img

    def get_bonus(self):
        return self.bonuss

