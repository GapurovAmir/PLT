import unittest
from solution import Inventory

class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.inventory = Inventory(10)
    def test_initial_stock(self):
        self.assertEqual(self.inventory.stock, 10)
    def test_add_stock(self):
        self.assertEqual(self.inventory.add(5), 15)
    def test_remove_stock(self):
        self.assertEqual(self.inventory.remove(4), 6)
    def test_remove_all_stock(self):
        self.assertEqual(self.inventory.remove(10), 0)
    def test_cannot_remove_more_than_available(self):
        with self.assertRaises(ValueError):
            self.inventory.remove(11)
    def test_zero_quantity_rejected(self):
        with self.assertRaises(ValueError):
            self.inventory.add(0)
    def test_negative_quantity_rejected(self):
        with self.assertRaises(ValueError):
            self.inventory.remove(-2)
    def test_fractional_quantity_rejected(self):
        with self.assertRaises(ValueError):
            self.inventory.add(1.5)

if __name__ == "__main__":
    unittest.main()
