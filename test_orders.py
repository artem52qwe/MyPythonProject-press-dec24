import unittest

from orders import Orders
from tariff import price


class Checks(unittest.TestCase):
    def test_order(self):
        book = Orders()
        book.add_order("a", 3)
        self.assertEqual(price(book.items["a"]), 104)
        with self.assertRaises(ValueError):
            book.add_order("a", 4)

    def test_invalid(self):
        for count in (False, 0, -2, 1.5):
            with self.assertRaises(ValueError):
                Orders().add_order("b", count)
            with self.assertRaises(ValueError):
                price(count)

    def test_ten(self):
        self.assertEqual(price(10), 230)
