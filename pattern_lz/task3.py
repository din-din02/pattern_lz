from abc import ABC, abstractmethod

#Интерфейс Посетителя (Способ отправки)
class Posetitel(ABC):
    @abstractmethod
    def visit_person(self, person: "People"):
        pass

    @abstractmethod
    def visit_company(self, company: "Company"):
        pass

#Классы Клиентов (Элементы)
class Client(ABC):
    @abstractmethod
    def accept(self, visitor: Posetitel):
        pass

class People(Client):
    #Обычный человек 
    def __init__(self, name):
        self.name = name

    def accept(self, visitor: Posetitel):
        visitor.visit_person(self)  # Передаем  в метод для обычного человека

class Company(Client):
    #Организация
    def __init__(self, company_name):
        self.company_name = company_name


    def accept(self, visitor: Posetitel):
        visitor.visit_company(self)  # Передаем в метод для компаний

#Реализация отправки
class Telegram(Posetitel):
    def visit_person(self, person: People):
        print(f"Сообщение в тг для {person.name}")

    def visit_company(self, company: Company):
        print(f"Тг пост в канал {company.company_name}")








