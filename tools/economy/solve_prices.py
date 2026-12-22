"""Solves the Library prices from the pacing targets.   python tools/economy/solve_prices.py [--write]

For each rank, from the first upward, finds the spell price at which an efficient adventuring player (simulate.py) can first afford the
whole chain that leads to a spell of that rank, exactly at the rank's target hour (CHAIN_TARGET_HOURS). Prices are rounded to two
significant digits. With --write the result replaces the prices in tools/economy/data.py; a test fails if the file and the solver disagree.
"""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from economy.data import CHAIN_TARGET_HOURS, SPELL_RANKS
from economy.simulate import chain_cost, default_timeline

DATA_FILE = Path(__file__).resolve().parent / 'data.py'


def round_nice(value, digits=2):
    if value <= 0:
        return 0
    scale = 10 ** (math.floor(math.log10(value)) - digits + 1)
    return int(round(value / scale) * scale)


def solve(timeline, ranks=SPELL_RANKS, targets=CHAIN_TARGET_HOURS):
    prices = []
    for i, rank in enumerate(ranks):
        low, high = 1.0, 1e14
        for _ in range(100):
            mid = (low + high) / 2
            hours = timeline.hours_to_afford(chain_cost(prices + [mid], i))
            low, high = (mid, high) if hours < targets[rank.name] else (low, mid)
        prices.append(round_nice(high))
    return prices


def write(prices, ranks=SPELL_RANKS, path=DATA_FILE):
    text = path.read_text(encoding='utf-8')
    for rank, price in zip(ranks, prices):
        text, n = re.subn(r"(SpellRank\('%s', )[\d_]+(, )" % rank.name, lambda m: '%s%s%s' % (m.group(1), format(price, '_'), m.group(2)), text)
        assert n == 1, rank.name
    path.write_text(text, encoding='utf-8', newline='\n')


def main(argv):
    prices = solve(default_timeline())
    for rank, price in zip(SPELL_RANKS, prices):
        print('%-14s %16s   (was %s)' % (rank.name, format(price, ','), format(rank.price, ',')))
    if '--write' in argv:
        write(prices)
        print('written to', DATA_FILE)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
