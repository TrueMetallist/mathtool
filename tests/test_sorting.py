# test_sort.py
import unittest
from calc import sort


class TestBubble(unittest.TestCase):
    def test_asc(self):
        data = [5, 3, 1, 4, 2]
        self.assertEqual(sort.bubble(data[:], False), [1, 2, 3, 4, 5])

    def test_desc(self):
        data = [5, 3, 1, 4, 2]
        self.assertEqual(sort.bubble(data[:], True), [5, 4, 3, 2, 1])

    def test_empty(self):
        self.assertEqual(sort.bubble([], False), [])

    def test_sorted_no_swaps(self):
        data = [1, 2, 3, 4, 5]
        self.assertEqual(sort.bubble(data[:], False), [1, 2, 3, 4, 5])


class TestSelection(unittest.TestCase):
    def test_asc(self):
        data = [5, 3, 1, 4, 2]
        self.assertEqual(sort.selection(data[:], False), [1, 2, 3, 4, 5])

    def test_desc(self):
        data = [5, 3, 1, 4, 2]
        self.assertEqual(sort.selection(data[:], True), [5, 4, 3, 2, 1])


class TestInsertion(unittest.TestCase):
    def test_asc(self):
        data = [5, 3, 1, 4, 2]
        self.assertEqual(sort.insertion(data[:], False), [1, 2, 3, 4, 5])

    def test_desc(self):
        data = [5, 3, 1, 4, 2]
        self.assertEqual(sort.insertion(data[:], True), [5, 4, 3, 2, 1])


class TestCounting(unittest.TestCase):
    def test_asc(self):
        data = [5, 3, 1, 4, 2]
        self.assertEqual(sort.counting(data[:], False), [1, 2, 3, 4, 5])

    def test_desc(self):
        data = [5, 3, 1, 4, 2]
        self.assertEqual(sort.counting(data[:], True), [5, 4, 3, 2, 1])

    def test_negative(self):
        data = [-2, -5, 0, 3]
        self.assertEqual(sort.counting(data[:], False), [-5, -2, 0, 3])


class TestQuick(unittest.TestCase):
    def test_asc(self):
        data = [5, 3, 1, 4, 2]
        sort.quick(data, descending=False)
        self.assertEqual(data, [1, 2, 3, 4, 5])

    def test_desc(self):
        data = [5, 3, 1, 4, 2]
        sort.quick(data, descending=True)
        self.assertEqual(data, [5, 4, 3, 2, 1])

    def test_empty(self):
        data = []
        sort.quick(data)
        self.assertEqual(data, [])

    def test_single(self):
        data = [42]
        sort.quick(data)
        self.assertEqual(data, [42])


class TestMerge(unittest.TestCase):
    def test_asc(self):
        data = [5, 3, 1, 4, 2]
        sort.merge(data, False)
        self.assertEqual(data, [1, 2, 3, 4, 5])

    def test_desc(self):
        data = [5, 3, 1, 4, 2]
        sort.merge(data, True)
        self.assertEqual(data, [5, 4, 3, 2, 1])


class TestHeap(unittest.TestCase):
    def test_asc(self):
        data = [5, 3, 1, 4, 2]
        sort.heap(data, descending=False)
        self.assertEqual(data, [1, 2, 3, 4, 5])

    def test_desc(self):
        data = [5, 3, 1, 4, 2]
        sort.heap(data, descending=True)
        self.assertEqual(data, [5, 4, 3, 2, 1])


class TestEarlier(unittest.TestCase):
    def test_asc(self):
        self.assertTrue(sort.earlier(1, 5, False))
        self.assertFalse(sort.earlier(5, 1, False))

    def test_desc(self):
        self.assertTrue(sort.earlier(5, 1, True))
        self.assertFalse(sort.earlier(1, 5, True))


if __name__ == '__main__':
    unittest.main()