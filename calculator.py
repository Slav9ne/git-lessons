# Простой калькулятор
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Ошибка: деление на ноль"
    return a / b

# Обновляем основную программу
if __name__ == "__main__":
    print("Добро пожаловать в калькулятор!")
    print(f"2 + 3 = {add(2, 3)}")
    print(f"5 - 2 = {subtract(5, 2)}")
    print(f"4 * 3 = {multiply(4, 3)}")
    print(f"10 / 2 = {divide(10, 2)}")
    print(f"5 / 0 = {divide(5, 0)}")
def multiply(a, b):
    print(f"Умножаем {a} на {b}")
    return a * b
