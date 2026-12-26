import unittest

from pricing import shipping_cents


class ShippingPolicy(unittest.TestCase):
    def test_below(self):
        self.assertEqual(shipping_cents(9999), 600)

    def test_at(self):
        self.assertEqual(shipping_cents(10_000), 0)

    def test_above(self):
        self.assertEqual(shipping_cents(10_001), 0)
