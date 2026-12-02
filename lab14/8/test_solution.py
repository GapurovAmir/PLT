import unittest
from solution import calculate

class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calculate(2, "+", 3), 5)
    def test_subtract_negative_result(self):
        self.assertEqual(calculate(2, "-", 5), -3)
    def test_multiply(self):
        self.assertEqual(calculate(4, "*", 3), 12)
    def test_divide(self):
        self.assertAlmostEqual(calculate(7, "/", 2), 3.5)
    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            calculate(5, "/", 0)
    def test_unknown_operator(self):
        with self.assertRaises(ValueError):
            calculate(5, "^", 2)
    def test_invalid_operand(self):
        with self.assertRaises(ValueError):
            calculate("5", "+", 2)

if __name__ == "__main__":
    unittest.main()
