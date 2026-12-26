import unittest

from order import quote


class OrderContract(unittest.TestCase):
    def test_at(self):
        self.assertEqual(quote(10_000), "shipping=0.00 total=100.00")

    def test_below(self):
        self.assertEqual(quote(9905), "shipping=6.00 total=105.05")

    def test_above(self):
        self.assertEqual(quote(10_001), "shipping=0.00 total=100.01")
