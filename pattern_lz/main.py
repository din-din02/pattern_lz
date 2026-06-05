from task1 import Car
from task2 import Naushniki, badnaushnik, Krutou, Phone, KrutoyPhone

def main():
    #Первое задание
    #Создаем обьект- машину
    car1 = Car("Tesla", "Model S", "Pink")
    print(f"Первая машина: {car1.brand} {car1.model}, ее цвет: {car1.color}")
    #Пытаемся создать вторую машину с другими параметрами
    car2 = Car("BMW", "M5", "White")
    print(f"Вторая машина: {car2.brand} {car2.model},ee цвет: {car2.color}")
    #Проверка
    print(f"Объект не изменился? {car1 is car2}")
    #Второе задание
    #Берем проводные наушники
    wired = badnaushnik()
    # Подключаем их к обычному телефону
    phone1 = Phone(wired)
    phone1.play_music("67")
    #Крутые беспроводные наушники
    wireless = Krutou()
    # Теперь подключаем эти же беспроводные наушники к крутому телефону
    phone2 = KrutoyPhone(wireless)
    phone2.play_music("пэпэ")

if __name__ == '__main__':
    main()
