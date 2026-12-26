import json
import unittest

from tools.core.constants.paths import ROOT
from tools.features.economy import data


class LibraryPricesTests(unittest.TestCase):
    """Class LibraryPrices behaves correctly"""

    def test_every_rank_in_the_spell_dump_is_priced(self) -> None:
        spells = json.loads((ROOT / 'data/spells.json').read_text(encoding='utf-8'))
        self.assertLessEqual({s['rank'] for s in spells}, {r.name for r in data.RANK_PRICES})

    def test_prices_are_positive(self) -> None:
        for r in data.RANK_PRICES:
            self.assertGreater(r.per_knowledge, 0, r.name)
            self.assertGreater(r.spell_price, 0, r.name)

    def test_the_chat_filter_hides_both_lines_the_library_makes_mineshoku_print(self) -> None:
        import re

        patterns = [re.compile(p) for p in data.HIDDEN_CHAT]
        for line in (
            'Learned spell: mushoku_tensei:water_ball',
            'WATER knowledge: 40.00',
            'DETOXIFICATION knowledge: 12.50',
        ):
            self.assertTrue(any(p.search(line) for p in patterns), line)
        for line in ('You learned Water Ball.', 'Water knowledge is great'):
            self.assertFalse(any(p.search(line) for p in patterns), line)
