def calculate_sum(a, b):
    """Сложить целые значения счётчиков."""
    # Логические значения не считаются показаниями.
    if type(a) is not int or type(b) is not int:
        raise TypeError("Integers required")
    return a + b


if __name__ == "__main__":
    assert calculate_sum(5, 3) == 8
    assert calculate_sum(-3, 3) == 0
    for pair in (("5", "3"), (True, 1)):
        try:
            calculate_sum(*pair)
        except TypeError:
            continue
        raise AssertionError(pair)
    print("8, 0, TypeError, TypeError")
