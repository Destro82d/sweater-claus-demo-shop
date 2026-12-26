import unittest
from shop import apply_discount, total_with_tax


class TestShop(unittest.TestCase):
    def test_discount_10_percent(self):
        self.assertEqual(apply_discount(100, 10), 90.0)

    def test_discount_zero(self):
        self.assertEqual(apply_discount(50, 0), 50.0)

    def test_tax(self):
        self.assertEqual(total_with_tax(100), 118.0)


if __name__ == "__main__":
    unittest.main()
