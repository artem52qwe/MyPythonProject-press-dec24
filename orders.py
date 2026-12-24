class Orders:
    """Register one positive quantity per order code."""

    def __init__(self):
        self.items = {}

    def add_order(self, key, count):
        if not key.strip() or key.strip() in self.items:
            raise ValueError("Invalid or duplicate code")
        if type(count) is not int or count < 1:
            raise ValueError("Invalid count")
        self.items[key.strip()] = count
