# tests/test_equation.py
import unittest
from calc import equation

CON = range(-10000, 10001)


class CalcReturnsValuesTests(unittest.TestCase):
    def test_two_roots_integer(self):
        roots = equation.Calc(1, 0, -4, CON)
        self.assertSetEqual(set(roots), {-2.0, 2.0})

    def test_two_roots_fractional(self):
        roots = equation.Calc(2, -7, 3, CON)
        self.assertSetEqual(set(roots), {0.5, 3.0})

    def test_one_root(self):
        roots = equation.Calc(1, 2, 1, CON)
        self.assertSetEqual(set(roots), {-1.0})

    def test_no_real_roots(self):
        roots = equation.Calc(1, 0, 1, CON)
        self.assertIsNone(roots)

    def test_all_zero_raises(self):
        with self.assertRaises(ValueError) as cm:
            equation.Calc(0, 0, 0, CON)
        self.assertIn('Нет неизвестного', str(cm.exception))

    def test_linear_b_zero_raises(self):
        with self.assertRaises(ValueError) as cm:
            equation.Calc(0, 0, 5, CON)
        self.assertIn('Нет неизвестного', str(cm.exception))

    def test_out_of_range_raises(self):
        with self.assertRaises(ValueError) as cm:
            equation.Calc(20000, 0, 0, CON)
        self.assertIn('Выход за рамки диапазона', str(cm.exception))

    def test_negative_a(self):
        roots = equation.Calc(-1, 0, 4, CON)
        self.assertSetEqual(set(roots), {-2.0, 2.0})

    def test_large_coefficients_boundary(self):
        roots = equation.Calc(10000, 0, -10000, CON)
        self.assertEqual(roots, (-1.0, 1.0))