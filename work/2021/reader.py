def read_values():
    values = []
    for token in input().split():
        values.append(int(token))
    if not values:
        raise ValueError("Нет данных")
    return values
