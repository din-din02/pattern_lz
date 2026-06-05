from task1 import Car
from task2 import badnaushnik, Krutou, Phone, KrutoyPhone
from task3 import Telegram, People, Company

def main():
    print('Первое задание: реализация паттерна "Одиночка"')
    #Создаем обьект- машину
    car1 = Car("Tesla", "Model S", "Pink")
    print(f"Первая машина: {car1.brand} {car1.model}, ее цвет: {car1.color}")
    #Пытаемся создать вторую машину с другими параметрами
    car2 = Car("BMW", "M5", "White")
    print(f"Вторая машина: {car2.brand} {car2.model}, ee цвет: {car2.color}")
    #Проверка
    print(f"Объект не изменился? {car1 is car2}")
    

    print('Второе задание: реализация паттерна "Мост"')
    #Берем проводные наушники
    wired = badnaushnik()
    # Подключаем их к обычному телефону
    phone1 = Phone(wired)
    phone1.play_music("Знаки")
    #Крутые беспроводные наушники
    wireless = Krutou()
    # Теперь подключаем эти же беспроводные наушники к крутому телефону
    phone2 = KrutoyPhone(wireless)
    phone2.play_music("Февраль")


    print('Третье задание: реализация паттерна "Посетитель"')
    # База клиентов
    clients = [
        People("Маша"),
        Company("Сладость")
    ]
    print("Рассылка через Telegram")
    tg_sender = Telegram()
    for client in clients:
        client.accept(tg_sender)

if __name__ == '__main__':
    main()
