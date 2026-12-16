def parse_duration(text):
    units = {"s": 1, "m": 60, "h": 3600}
    if not text or text[-1] not in units:
        raise ValueError(f"bad duration: {text!r}")
    return int(text[:-1]) * units[text[-1]]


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
