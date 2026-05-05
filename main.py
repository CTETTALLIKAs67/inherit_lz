from car import Car

def main():
    brand = input("Введите марку вашего автомобиля: ")
    model = input("Введите модель вашего автомобиля: ")
    year = int(input("Введите год выпуска вашего автомобиля: "))
    fuel_type = input("Введите тип топлива, которое потребляет ваш автомобиль (бензин, дизель и т. д.): ")
    max_speed = float(input("Введите максимаьную скорость вашего автомобиля (км\ч): "))
    engine_capacity = float(input("Введите объём двигателя (л): "))
    rotation_speed = int(input("Введиет максимальное количество оборотов в минуту: "))
    pe = float(input("Введите коэфицент полезности (0.1, 0.5 и т. д.): "))
    # Создание объекта класса Car
    my_car = Car(brand, model, year, fuel_type, max_speed, engine_capacity, rotation_speed, pe)

    # Демонстрация метода info()
    print("=== Информация об автомобиле ===")
    my_car.info()

    # Демонстрация расчёта мощности
    print("\n=== Расчёт мощности двигателя ===")
    power = my_car.engine_power_calc()
    print(f"Мощность двигателя: {power} л.с.")

if __name__ == "__main__":
    main()