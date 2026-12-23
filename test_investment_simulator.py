import unittest

from investment_simulator import percentile, simulate


class SimulatorTests(unittest.TestCase):
    def test_no_growth_returns_money_paid_in(self):
        self.assertEqual(simulate(1000, 100, 2, 0, 0, runs=1), [3400])

    def test_steady_growth_matches_compound_interest(self):
        result = simulate(1000, 0, 10, 0.07, 0, runs=1)[0]
        self.assertAlmostEqual(result, 1000 * 1.07**10, places=6)

    def test_same_seed_gives_same_results(self):
        first = simulate(1000, 100, 5, 0.07, 0.15, runs=50, seed=1)
        second = simulate(1000, 100, 5, 0.07, 0.15, runs=50, seed=1)
        self.assertEqual(first, second)

    def test_percentile(self):
        values = list(range(101))
        self.assertEqual(percentile(values, 10), 10)
        self.assertEqual(percentile(values, 90), 90)


if __name__ == "__main__":
    unittest.main()
