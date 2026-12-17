import unittest
import sort


METHODS = ["bubble", "selection", "insertion", "counting", "quick", "merge", "heap"]


class SortingTests(unittest.TestCase):
    def test_methods(self):
        cases = [
            ([3, 1, 2], False),
            ([3, 1, 2], True),
            ([5], False),
            ([5], True),
            ([1, 2, 3, 4], False),
            ([4, 3, 2, 1], True),
            ([2, 2, -1, 5, 2], False),
            ([2, 2, -1, 5, 2], True),
        ]
        for name in METHODS:
            fn = getattr(sort, name)
            for original, descending in cases:
                with self.subTest(method=name, descending=descending):
                    values = original[:]
                    result = fn(values, "asc" if not descending else "desc", None)
                    self.assertIsNone(result, f"{name} должен вернуть None")
                    self.assertEqual(
                        values, sorted(original, reverse=descending),
                        f"{name}: список на месте отсортирован не в ту сторону",
                    )