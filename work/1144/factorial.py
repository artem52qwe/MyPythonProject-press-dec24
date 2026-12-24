import math


def calculate_factorial(n):
    """Факториал целого неотрицательного числа."""
    if type(n) is not int or n < 0:
        raise ValueError("Нужно целое число от нуля")
    return math.factorial(n)


if __name__ == "__main__":
    try:
        # Ввод ограничен для вывода результата в десятичной записи.
        number = int(input())
        if number > 1000:
            raise ValueError("Предел консоли 1000")
        print(calculate_factorial(number))
    except ValueError:
        print("Ошибка ввода")
