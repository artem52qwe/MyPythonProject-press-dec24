def read_values():
    values = []
    for token in input().split():
        values.append(int(token))
    if not values:
        raise ValueError("Нет данных")
    return values


def process(values):
    """Повторы."""
    return len(values) - len(set(values))


def display(value):
    print(value)
    with open("results.txt", "w", encoding="utf-8") as file:
        file.write(str(value))


if __name__ == "__main__":
    try:
        display(process(read_values()))
    except (ValueError, EOFError):
        print("Ошибка ввода")
