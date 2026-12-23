import unittest
import circle
import rectangle
import square
import triangle


class CircleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(circle.area(3), 28.2743338823)

    def test_area_zero(self):
        self.assertEqual(circle.area(0), 0)

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(3), 18.8495559215)

    def test_perimeter_zero(self):
        self.assertEqual(circle.perimeter(0), 0)


class RectangleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(rectangle.area(5, 4), 20)

    def test_area_zero(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_perimeter(self):
        self.assertEqual(rectangle.perimeter(5, 4), 18)

    def test_perimeter_equal_sides(self):
        self.assertEqual(rectangle.perimeter(3, 3), 12)


class SquareTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(square.area(5), 25)

    def test_area_zero(self):
        self.assertEqual(square.area(0), 0)

    def test_perimeter(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_perimeter_fraction(self):
        self.assertEqual(square.perimeter(2.5), 10)


class TriangleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(triangle.area(5, 3), 7.5)

    def test_area_zero_height(self):
        self.assertEqual(triangle.area(5, 0), 0)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_equal_sides(self):
        self.assertEqual(triangle.perimeter(4, 4, 4), 12)
