class Inventory:
    """Simple inventory with positive integer stock changes."""
    def __init__(self, initial=0):
        if not isinstance(initial, int) or isinstance(initial, bool) or initial < 0:
            raise ValueError("initial stock must be a non-negative integer")
        self.stock = initial

    def add(self, quantity):
        self._validate_quantity(quantity)
        self.stock += quantity
        return self.stock

    def remove(self, quantity):
        self._validate_quantity(quantity)
        if quantity > self.stock:
            raise ValueError("insufficient stock")
        self.stock -= quantity
        return self.stock

    @staticmethod
    def _validate_quantity(quantity):
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError("quantity must be a positive integer")
