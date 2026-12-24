from example import greet
from orders import Orders
from tariff import price


if __name__ == "__main__":
    greet()
    book = Orders()
    book.add_order("A1", 3)
    print(price(book.items["A1"]), "RUB")
