import unittest

from display import format_cents


class MoneyFormat(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(format_cents(0), "0.00")

    def test_leading_zero(self):
        self.assertEqual(format_cents(5), "0.05")

    def test_large_integer(self):
        self.assertEqual(format_cents(9_007_199_254_740_993), "90071992547409.93")
