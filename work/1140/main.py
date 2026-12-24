def read_values():
    values = []
    for token in input().split():
        values.append(int(token))
    if not values:
        raise ValueError("Нет данных")
    return values


def process(values):
    """Сумма положительных."""
    return sum(x for x in values if x > 0)


def display(value):
    print(value)


if __name__ == "__main__":
    try:
        display(process(read_values()))
    except (ValueError, EOFError):
        print("Ошибка ввода")
