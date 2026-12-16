class Inventory:
    def __init__(self):
        self.stock = {}

    def add(self, sku, quantity):
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        self.stock[sku] = self.stock.get(sku, 0) + quantity

    def remove(self, sku, quantity):
        available = self.stock.get(sku, 0)
        if quantity > available:
            raise KeyError(sku)
        self.stock[sku] = available - quantity
        return self.stock[sku]


def chunk(items, size=10):
    if size <= 0:
        raise ValueError("size must be positive")
    return [items[i:i + size] for i in range(0, len(items), size)]
