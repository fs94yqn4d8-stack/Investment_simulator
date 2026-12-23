"""Simulate how regular investing could grow over time.

Runs many random market scenarios (a Monte Carlo simulation) and reports
the range of outcomes. Uses only the Python standard library.
"""

import argparse
import random
import statistics

MONTHS_PER_YEAR = 12


def simulate_once(initial, monthly, years, annual_return, volatility, rng):
    """Return the final balance of one random scenario."""
    monthly_return = (1 + annual_return) ** (1 / MONTHS_PER_YEAR) - 1
    monthly_volatility = volatility / MONTHS_PER_YEAR**0.5

    balance = initial
    for _ in range(years * MONTHS_PER_YEAR):
        # A month can never lose more than 100% of the balance.
        change = max(rng.gauss(monthly_return, monthly_volatility), -1.0)
        balance = balance * (1 + change) + monthly
    return balance


def simulate(initial, monthly, years, annual_return, volatility, runs, seed=None):
    """Return the final balances of many scenarios, sorted from low to high."""
    rng = random.Random(seed)
    return sorted(
        simulate_once(initial, monthly, years, annual_return, volatility, rng)
        for _ in range(runs)
    )


def percentile(sorted_values, percent):
    """Return the value at the given percentile (0-100) of a sorted list."""
    index = round((len(sorted_values) - 1) * percent / 100)
    return sorted_values[index]


def print_histogram(sorted_values, bins=10, width=40):
    """Print a text histogram, leaving out the top 5% so it stays readable."""
    low, high = sorted_values[0], percentile(sorted_values, 95)
    step = (high - low) / bins
    if step == 0:
        return

    counts = [0] * bins
    for value in sorted_values:
        if value <= high:
            counts[min(int((value - low) / step), bins - 1)] += 1

    print("\nDistribution of outcomes (lowest 95%):")
    for i, count in enumerate(counts):
        bar = "#" * round(count / max(counts) * width)
        print(f"{low + i * step:>14,.0f} | {bar}")


def non_negative(text):
    value = float(text)
    if not 0 <= value < float("inf"):
        raise argparse.ArgumentTypeError("must be zero or more")
    return value


def positive_int(text):
    value = int(text)
    if value < 1:
        raise argparse.ArgumentTypeError("must be 1 or more")
    return value


def return_percent(text):
    value = float(text)
    if not -100 < value < float("inf"):
        raise argparse.ArgumentTypeError("must be greater than -100")
    return value


def parse_args():
    parser = argparse.ArgumentParser(description="Simulate investment growth.")
    parser.add_argument("--initial", type=non_negative, default=1000, help="starting amount")
    parser.add_argument("--monthly", type=non_negative, default=100, help="amount added each month")
    parser.add_argument("--years", type=positive_int, default=20, help="years to invest")
    parser.add_argument("--return", dest="annual_return", type=return_percent, default=7,
                        help="average yearly return in percent")
    parser.add_argument("--volatility", type=non_negative, default=15,
                        help="yearly volatility in percent")
    parser.add_argument("--runs", type=positive_int, default=5000, help="number of scenarios")
    parser.add_argument("--seed", type=int, help="set this to get repeatable results")
    return parser.parse_args()


def main():
    args = parse_args()
    results = simulate(args.initial, args.monthly, args.years,
                       args.annual_return / 100, args.volatility / 100,
                       args.runs, args.seed)
    invested = args.initial + args.monthly * args.years * MONTHS_PER_YEAR
    losses = sum(value < invested for value in results) / len(results)

    print(f"Scenarios:          {args.runs:>14,}")
    print(f"Total paid in:      {invested:>14,.2f}")
    print(f"Bad case (10%):     {percentile(results, 10):>14,.2f}")
    print(f"Median:             {statistics.median(results):>14,.2f}")
    print(f"Good case (90%):    {percentile(results, 90):>14,.2f}")
    print(f"Chance of a loss:   {losses:>14.1%}")
    print_histogram(results)


if __name__ == "__main__":
    main()
