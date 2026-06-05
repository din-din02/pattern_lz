class Car:
    _k = None  # Приватная переменная для хранения единственного экземпляра

    def __new__(cls, *args, **kwargs):
        if cls._k is None:
            # Создаем экземпляр, если он еще не создан
            cls._k = super(Car, cls).__new__(cls)
        return cls._k
    def __init__(self, brand, model, color):
        # Защита: инициализируем свойства машины строго ОДИН раз
        if not hasattr(self, '_initialized'):
            self.brand = brand
            self.model = model
            self.color = color
            self._initialized = True
            print(f"Машина {self.brand} {self.model} добавлена")



