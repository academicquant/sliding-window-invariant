import random
import unittest

from window import longest_at_most, shortest_at_least, shortest_at_least_window


def brute_longest(a, k):
    return max([j - i + 1 for i in range(len(a)) for j in range(i, len(a)) if sum(a[i:j + 1]) <= k], default=0)


def brute_shortest(a, k):
    return min([j - i + 1 for i in range(len(a)) for j in range(i, len(a)) if sum(a[i:j + 1]) >= k], default=0)


class TestWindow(unittest.TestCase):
    def test_lesson_example(self):
        self.assertEqual(longest_at_most([3, 1, 2, 1, 4, 1, 1], 5), 3)

    def test_window_breaks_on_negatives(self):
        a = [1, -5, 4, 4]
        self.assertEqual(shortest_at_least_window(a, 8), 0)   # the wrong answer
        self.assertEqual(shortest_at_least(a, 8), 2)          # [4, 4]

    def test_positive_against_brute_force(self):
        rng = random.Random(7)
        for _ in range(3000):
            a = [rng.randint(1, 9) for _ in range(rng.randint(0, 14))]
            k = rng.randint(0, 40)
            self.assertEqual(longest_at_most(a, k), brute_longest(a, k))
            self.assertEqual(shortest_at_least_window(a, k or 1), brute_shortest(a, k or 1))
            self.assertEqual(shortest_at_least(a, k or 1), brute_shortest(a, k or 1))

    def test_deque_with_negatives(self):
        rng = random.Random(11)
        for _ in range(3000):
            a = [rng.randint(-9, 9) for _ in range(rng.randint(0, 14))]
            k = rng.randint(1, 30)
            self.assertEqual(shortest_at_least(a, k), brute_shortest(a, k))

    def test_rejects_non_positive(self):
        with self.assertRaises(ValueError):
            longest_at_most([2, 0, 1], 3)


if __name__ == "__main__":
    unittest.main()
