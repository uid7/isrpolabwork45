import unittest

from rectangle import area, perimeter


class RectangleTestCase(unittest.TestCase):
    def test_zero_area(self):
        result = area(10, 0)
        self.assertEqual(result, 0)

    def test_square_area(self):
        result = area(10, 10)
        self.assertEqual(result, 100)

    def test_rectangle_area(self):
        result = area(5, 8)
        self.assertEqual(result, 40)

    def test_zero_width_perimeter(self):
        result = perimeter(0, 5)
        self.assertEqual(result, 10)

    def test_rectangle_perimeter(self):
        result = perimeter(5, 8)
        self.assertEqual(result, 26)


if __name__ == "__main__":
    unittest.main()
