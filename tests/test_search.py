import unittest

from calc.arrays import search


class SearchTests(unittest.TestCase):
    def test_found(self):
        values = [2, 4, 4, 7, 9]
        index = search(values, 4)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 4)

    def test_found_first(self):
        self.assertEqual(search([1, 2, 3], 1), 0)

    def test_absent(self):
        values = [2, 4, 6, 8]
        self.assertIsNone(search(values, 5))
        self.assertIsNone(search(values, 10))
        self.assertIsNone(search([], 1))