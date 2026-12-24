def price(units):
    """Return the total in whole rubles."""
    if type(units) is not int or units <= 0:
        raise ValueError("Positive integer required")
    return units * 18 + 50
