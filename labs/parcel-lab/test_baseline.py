import unittest

from display import format_cents
from pricing import shipping_cents


class ExistingBehavior(unittest.TestCase):
    def test_small(self):
        self.assertEqual(shipping_cents(0), 600)

    def test_large(self):
        self.assertEqual(shipping_cents(12_000), 0)

    def test_typical_format(self):
        self.assertEqual(format_cents(1234), "12.34")

    def test_reject_negative(self):
        with self.assertRaises(ValueError):
            shipping_cents(-1)
        with self.assertRaises(ValueError):
            format_cents(-1)
