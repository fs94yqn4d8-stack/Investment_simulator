# Investment Growth Simulator

A command-line tool that shows how regular investing could grow over time.
It runs thousands of random market scenarios (a Monte Carlo simulation) and
reports a bad case, a median, a good case and the chance of losing money.

It needs Python 3.8 or newer and no extra packages.

## Usage

```bash
python investment_simulator.py
```

With your own numbers:

```bash
python investment_simulator.py --initial 500 --monthly 50 --years 10 --return 6 --volatility 12
```

| Option | Meaning | Default |
| --- | --- | --- |
| `--initial` | Starting amount | 1000 |
| `--monthly` | Amount added each month | 100 |
| `--years` | Years to invest | 20 |
| `--return` | Average yearly return, % | 7 |
| `--volatility` | Yearly volatility, % | 15 |
| `--runs` | Number of scenarios | 5000 |
| `--seed` | Number that makes results repeatable | none |

## How it works

Each month's return is drawn from a normal distribution. The balance grows or
shrinks by that return, then the monthly amount is added. Repeating this many
times gives a range of possible results instead of a single guess.

## Tests

```bash
python -m unittest
```

## Limitations

This is a simplified model for learning. It ignores fees, taxes and inflation,
and real markets have more extreme months than a normal distribution predicts.
It is not financial advice.
