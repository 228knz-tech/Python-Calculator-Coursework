from models import ScientificCalculator

def run_app():
    # 1. Създаване на обект (Инстанция)
    my_calc = ScientificCalculator("Titanium-X")
    
    # 2. Списък с данни за масова обработка
    test_data = [4, 9, -1, 16, 25]
    
    print(f"Стартиране на калкулатор: {my_calc.brand} - main.py:10")
    print("" * 30)

    # 3. Използване на цикъл (for) и условна конструкция (if)
    print("Обработка на списък с числа за корен квадратен: - main.py:14")
    for num in test_data:
        if num < 0:
            print(f"Пропускане на {num}: Не може да се изчисли корен от отрицателно число. - main.py:17")
        else:
            res = my_calc.square_root(num)
            print(f"Число: {num} > Резултат: {res} - main.py:20")

    # 4. Изпълнение на конкретна задача (Умножение)
    val1, val2 = 12, 5
    product = my_calc.calculate("multiply", val1, val2)
    print(f"\nТест на умножение: {val1} * {val2} = {product} - main.py:25")

    # 5. Сортиране и извеждане на крайния резултат
    print("\n Отчет на извършените операции (Сортиран) - main.py:28")
    sorted_logs = my_calc.get_sorted_history()
    for log in sorted_logs:
        print(f"[LOG]: {log} - main.py:31")

if __name__ == "__main__":
    run_app()