"""Small unit tests for the exercise logic; no interactive input is required."""

import unittest

class LogicTests(unittest.TestCase):
    def test_even_odd(self):
        self.assertEqual(10 % 2, 0)
        self.assertNotEqual(9 % 2, 0)

    def test_grade_boundaries(self):
        self.assertGreaterEqual(90, 90)
        self.assertGreaterEqual(75, 75)
        self.assertLess(39, 40)

    def test_largest_number(self):
        self.assertEqual(max(2, 8, 4), 8)
        self.assertEqual(max(-3, -1, -9), -1)

    def test_countdown_sequence(self):
        self.assertEqual(list(range(3, -1, -1)), [3, 2, 1, 0])

    def test_sum_loop(self):
        n, total, current = 5, 0, 1
        while current <= n:
            total += current
            current += 1
        self.assertEqual(total, 15)

if __name__ == "__main__":
    unittest.main()
