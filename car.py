class Vehicle:
    def __init__(self, brand, model,  year):
        self.brand = brand
        self.model = model
        self.year = year

    def info(self):
            print(f"Марка: {self.brand}")
            print(f"Модель: {self.model}")
            print(f"Год выпуска: {self.year}")


class Car(Vehicle):
    def __init__(self, brand, model, year, fuel_type, max_speed, engine_capacity, rotation_speed, pe):
        super().__init__(brand, model, year)
        self.fuel_type = fuel_type
        self.max_speed = max_speed
        self.engine_capacity = engine_capacity
        self.rotation_speed = rotation_speed
        self.pe = pe

    def info(self):
        super().info()
        print(f"Тип топлива: {self.fuel_type}")
        print(f"Макс. скорость: {self.max_speed} км/ч")
        print(f"Объём двигателя: {self.engine_capacity} л")
        print(f"Обороты: {self.rotation_speed} об/мин")
        print(f"Коэффициент PE: {self.pe}")

    def engine_power_calc(self):
        # Для реалистичного результата используется эмпирический коэффициент 100
        power_hp = (self.engine_capacity * self.rotation_speed * self.pe) / 100
        return power_hp