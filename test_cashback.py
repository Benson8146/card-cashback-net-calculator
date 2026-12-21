import unittest

from cashback import calculate


class TestCashback(unittest.TestCase):
    def test_headline_rate_without_cap_or_fees(self):
        result = calculate(spend=10000, rate_percent=8)
        self.assertEqual(result.net, 800)
        self.assertEqual(result.net_rate_percent, 8)

    def test_cap_and_fx_fee_reduce_net_rate(self):
        # 8% of 10,000 = 800, capped at 200, minus 3% fee = -100 net.
        result = calculate(spend=10000, rate_percent=8, cap=200,
                           fx_fee_percent=3)
        self.assertTrue(result.capped)
        self.assertEqual(result.net, -100)
        self.assertEqual(result.net_rate_percent, -1)

    def test_fixed_fee(self):
        result = calculate(spend=1000, rate_percent=5, fixed_fee=10)
        self.assertEqual(result.net, 40)

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            calculate(spend=0, rate_percent=5)


if __name__ == "__main__":
    unittest.main()
