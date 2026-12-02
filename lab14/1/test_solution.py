import unittest
from solution import rectangle_area

class RectangleAreaTests(unittest.TestCase):
    def test_regular(self):
        self.assertEqual(rectangle_area(4, 5), 20)
    def test_fractional_sides(self):
        self.assertAlmostEqual(rectangle_area(2.5, 4), 10)
    def test_equal_sides(self):
        self.assertEqual(rectangle_area(3, 3), 9)
    def test_zero_side_rejected(self):
        with self.assertRaises(ValueError):
            rectangle_area(0, 5)
    def test_negative_side_rejected(self):
        with self.assertRaises(ValueError):
            rectangle_area(4, -2)
    def test_invalid_type_rejected(self):
        with self.assertRaises(ValueError):
            rectangle_area("4", 2)

if __name__ == "__main__":
    unittest.main()
