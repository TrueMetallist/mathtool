import unittest
from calc.arrays import statistic


class StatisticTests(unittest.TestCase):
    def test_duplicates(self):
        values = [5, 2, 2, 9]
        self.assertEqual(statistic(values, 2, seed=1), 2)

    def test_invalid_rank(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 0)

    def test_example_array(self):
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        expected = {1: 11, 4: 35, 9: 87}
        for k, want in expected.items():
            with self.subTest(k=k):
                values = original[:]
                self.assertEqual(statistic(values, k, seed=1), want)
                self.assertEqual(sorted(values), sorted(original))

    def test_small_cases(self):
        cases = [
            ([5], 1, 5),
            ([2, 9], 1, 2), ([2, 9], 2, 9),
            ([9, 2], 1, 2), ([9, 2], 2, 9),
            ([-3, -1, 7], 2, -1),
            ([5, 2, 2, 9], 2, 2),
            ([4, 4, 4, 4], 3, 4),
            ([1, 2, 3, 4, 5], 3, 3),
            ([5, 4, 3, 2, 1], 3, 3),
        ]
        for original, k, want in cases:
            with self.subTest(k=k, values=original):
                values = original[:]
                self.assertEqual(statistic(values, k, seed=1), want)
                self.assertEqual(sorted(values), sorted(original))

    def test_invalid_k_raises(self):
        cases = [
            ([], 1),
            ([1, 2, 3], 0), ([1, 2, 3], -1), ([1, 2, 3], 4),
            ([1, 2, 3], 1.5), ([1, 2, 3], True),
        ]
        for values, k in cases:
            with self.subTest(k=k):
                with self.assertRaises(ValueError):
                    statistic(values[:], k)

    def test_all_ranks(self):
        original = [5, -1, 2, 2]
        expected = sorted(original)
        for k in range(1, len(original) + 1):
            with self.subTest(k=k):
                values = original[:]
                result = statistic(values, k, seed=1)
                self.assertEqual(result, expected[k - 1])
                self.assertEqual(sorted(values), expected)

    def test_seeds_reproducible(self):
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        for seed in (1, 2, 42):
            with self.subTest(seed=seed):
                a, b = original[:], original[:]
                self.assertEqual(statistic(a, 4, seed=seed), statistic(b, 4, seed=seed))
                self.assertEqual(sorted(a), sorted(original))