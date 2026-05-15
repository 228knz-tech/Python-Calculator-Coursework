import math

class ScientificCalculator:
    # Инициализатор (Конструктор)
    def __init__(self, brand):
        self.brand = brand  # Свойство на обекта
        self.history = []   # Списък, който ще пази всички операции

    # Метод 1: Основни изчисления
    def calculate(self, operation, a, b=None):
        """
        Приема вид операция и две числа. 
        Използва условни конструкции (if-elif), за да реши какво да прави.
        """
        if operation == "add":
            result = a + b
        elif operation == "subtract":
            result = a - b
        elif operation == "multiply":
            result = a * b
        elif operation == "divide":
            if b == 0:
                return "Грешка: Делене на нула!"
            result = a / b
        else:
            return "Невалидна операция"
        
        # Записваме операцията в историята
        self.history.append(f"{operation.capitalize()}: {a} и {b} = {result}")
        return result

    # Метод 2: Корен квадратен (Допълнителен метод 1)
    def square_root(self, number):
        if number < 0:
            return "Грешка: Отрицателно число"
        result = math.sqrt(number)
        self.history.append(f"Корен квадратен от {number} = {result}")
        return result

    # Метод 3: Работа с данни (Допълнителен метод 2)
    def get_sorted_history(self):
        """
        Този метод демонстрира сортиране на данни. 
        Връща хронологията, подредена по азбучен ред.
        """
        return sorted(self.history)