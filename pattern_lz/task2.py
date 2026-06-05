from abc import ABC, abstractmethod

#Наушники(это реалицация)
class Naushniki(ABC):
    @abstractmethod
    def play_sound(self, track_name: str):
        pass

class badnaushnik(Naushniki):
    def play_sound(self, track_name: str):
        print(f" В Проводных наушниках звучит трек: '{track_name}' звук хороший")

class Krutou(Naushniki):
    def play_sound(self, track_name: str):
        print(f" В Bluetooth-наушниках звучит трек: '{track_name}' сигнал нормалек")

#Телефоны(это абстракция)

class Phone:
    def __init__(self, headphones: Naushniki):
        self.headphones = headphones  # Мост: связываем телефон с наушниками

    def play_music(self, track: str):
        #Телефон дает звук через наушники
        self.headphones.play_sound(track)

class KrutoyPhone(Phone):
    def share_audio(self, track: str):
        print(f"Смартфон делится музычкой")
        self.headphones.play_sound(track)

