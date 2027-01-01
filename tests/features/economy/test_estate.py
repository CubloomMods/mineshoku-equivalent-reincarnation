import json
import unittest

from tools.core.constants.paths import DATA
from tools.features.economy.estate import HOLDINGS, REPLACED


class EstateTests(unittest.TestCase):
    """Class Estate behaves correctly"""

    def test_six_holdings_replace_the_mods_five(self) -> None:
        self.assertEqual((len(HOLDINGS), len(REPLACED)), (6, 5))
        self.assertEqual({holding.id for holding in HOLDINGS} & set(REPLACED), set())

    def test_names_fit_the_page_and_icons_exist(self) -> None:
        items = set(json.loads((DATA / 'all_items.json').read_text(encoding='utf-8'))['items'])
        for holding in HOLDINGS:
            self.assertLessEqual(len(holding.name), 16, holding.name)
            self.assertIn(holding.icon, items)

    def test_a_dearer_holding_earns_more(self) -> None:
        costs = [holding.base_cost for holding in HOLDINGS]
        incomes = [holding.income_per_minute for holding in HOLDINGS]
        self.assertEqual((costs, incomes), (sorted(costs), sorted(incomes)))


if __name__ == '__main__':
    unittest.main()
