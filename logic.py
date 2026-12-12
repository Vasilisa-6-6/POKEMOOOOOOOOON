from datetime import datetime, timedelta
from random import choice, randint
from typing import ClassVar

import requests

bonus = ['https://i.pinimg.com/originals/d7/dc/33/d7dc33f66deeae2669d3280874a7e2a8.jpg?nii=t', 'https://i.pinimg.com/736x/b7/95/2a/b7952ad78be10e4c8e2eadf6ed37b36f.jpg', 'https://avatars.mds.yandex.net/i?id=98c5070c6531d3907233b9097118e7e7_l-8236365-images-thumbs&n=13', 'https://masterpiecer-images.s3.yandex.net/1d2154f52b0011ee9e70522415d39c57:upscaled', 'https://i.pinimg.com/originals/b2/b2/3d/b2b23dfbfcac07641c2ca85ae3c3da48.jpg', 'https://i.pinimg.com/736x/f5/b9/a1/f5b9a1c00be7ead0a2fb5f3a7756f0d9.jpg']


class Pokemon:
    pokemons:ClassVar[dict] = {}
    # Инициализация объекта (конструктор)
    def __init__(self, pokemon_trainer, hp1, hp2, po1, po2):

        self.pokemon_trainer = pokemon_trainer   
        self.last_feed_time = datetime.now()
        self.pokemon_number = randint(1,1000)
        self.img = self.get_img()
        self.name = self.get_name()
        self.hp =  randint(hp1, hp2)
        self.power = randint(po1, po2)
    
        self.bonus = self.get_bonus()
        Pokemon.pokemons[pokemon_trainer] = self


    def attack(self, enemy):
        if isinstance(enemy, Wizard):
            x = randint(1, 10)
            if x <= 5:
                return 'Покемон-волшебник применил щит. Атака была отвергнута!'
        if enemy.hp > self.power:
            enemy.hp -= self.power
            return f"Сражение @{self.pokemon_trainer} с @{enemy.pokemon_trainer}"
        else:
            enemy.hp = 0
            self.hp = self.hp2
            return f"Победа @{self.pokemon_trainer} над @{enemy.pokemon_trainer}! Теперь у покемона {self.pokemon_trainer} полные hp - {self.hp}!"

    def feed(self, feed_interval = 20, hp_increase = 10 ):
        current_time = datetime.now()  
        delta_time = timedelta(seconds=feed_interval)  
        if (current_time - self.last_feed_time) > delta_time:
            self.hp += hp_increase
            self.last_feed_time = current_time
            return f"Здоровье покемона увеличено. Текущее здоровье: {self.hp}"
        else:
            return f"Следующее время кормления покемона: {current_time+delta_time}"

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
        if isinstance(self, Wizard):
            return f"Имя твоего покеомона: {self.name}, у него {self.hp} жизней, у него сила атаки: {self.power}, класс: Волшебник🔮🪄"
        elif isinstance(self, Fighter):
            return f"Имя твоего покеомона: {self.name}, у него {self.hp} жизней, у него сила атаки: {self.power}, класс: Боец🥊"
        else:
            return f"Имя твоего покеомона: {self.name}, у него {self.hp} жизней, у него сила атаки: {self.power}, класс: Нету🤷"

    # Метод класса для получения картинки покемона
    def show_img(self):
        return self.img

    def get_bonus(self):
        if self.pokemon_number < 11:
            return choice(bonus)
        else:
            return 'https://multiwork.org/wp-content/uploads/2025/01/unnamed-75.jpg'
            

class Wizard(Pokemon):
    def feed(self):
        return super().feed(hp_increase=30)


class Fighter(Pokemon):
    def attack(self, enemy):
        x = randint(1, 10)
        if x <= 4:
            self.power *= 2
            ctr = super().attack(enemy) + '. Была применена супер-атака! Сила увеличилась вдвое'
            self.power = self.power // 2
            return ctr
        else: 
            return super().attack(enemy)
    def feed(self):
        return super().feed(feed_interval=10)


if __name__ == '__main__':
    wizard = Wizard("username1")
    fighter = Fighter("username2")
    while wizard.hp > 0 and fighter.hp > 0:
        print(wizard.info())
        print()
        print(fighter.info())
        print()
        print(fighter.attack(wizard))
        print()
        print(wizard.attack(fighter))
        print()
        print(wizard.info())
        print()
        print(fighter.info())
