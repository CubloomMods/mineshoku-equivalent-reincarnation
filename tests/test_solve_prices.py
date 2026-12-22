import re
import tempfile
import unittest
from pathlib import Path

import support
from economy import solve_prices
from economy.data import SPELL_RANKS
from economy.simulate import default_timeline


class RoundingTest(unittest.TestCase):
    def test_two_significant_digits(self):
        self.assertEqual(solve_prices.round_nice(8_312), 8_300)
        self.assertEqual(solve_prices.round_nice(937_864), 940_000)
        self.assertEqual(solve_prices.round_nice(93_000_001), 93_000_000)

    def test_small_and_zero_values(self):
        self.assertEqual(solve_prices.round_nice(7), 7)
        self.assertEqual(solve_prices.round_nice(0), 0)


class SolverTest(unittest.TestCase):
    def test_the_committed_prices_are_what_the_solver_gives(self):
        """If this fails, the pacing targets or income model changed: run `python tools/economy/solve_prices.py --write`."""
        solved = solve_prices.solve(default_timeline())
        self.assertEqual(solved, [r.price for r in SPELL_RANKS])

    def test_solved_prices_rise(self):
        solved = solve_prices.solve(default_timeline())
        self.assertEqual(solved, sorted(set(solved)))


class WriteTest(unittest.TestCase):
    def test_write_replaces_only_the_prices(self):
        original = Path(solve_prices.DATA_FILE).read_text(encoding='utf-8')
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / 'data.py'
            copy.write_text(original, encoding='utf-8')
            new_prices = [1_000 * (i + 1) for i in range(len(SPELL_RANKS))]
            solve_prices.write(new_prices, path=copy)
            changed = copy.read_text(encoding='utf-8')
        self.assertEqual(re.findall(r"SpellRank\('\w+', ([\d_]+), (\d+|\d_\d+)", changed)[0][0], '1_000')
        for rank, price in zip(SPELL_RANKS, new_prices):
            self.assertIn("SpellRank('%s', %s," % (rank.name, format(price, '_')), changed)
        self.assertEqual(changed.count('SpellRank('), original.count('SpellRank('))
        before = [l for l in original.splitlines() if 'SpellRank(' not in l]
        after = [l for l in changed.splitlines() if 'SpellRank(' not in l]
        self.assertEqual(before, after, 'nothing but the rank lines may change')


if __name__ == '__main__':
    unittest.main()
