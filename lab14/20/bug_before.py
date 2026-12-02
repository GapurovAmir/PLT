class Inventory:
    def __init__(self, initial=0):
        self.stock = initial
    def add(self, quantity):
        self.stock += quantity
        return self.stock
    def remove(self, quantity):
        # Initial defect: no check for available stock.
        self.stock -= quantity
        return self.stock
