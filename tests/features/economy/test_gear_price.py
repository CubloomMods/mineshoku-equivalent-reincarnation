import json
import unittest

from tools.core.constants.paths import DATA
from tools.features.economy.gear import MATERIAL_PRICES, PARTS, QUALITY_TIMES, gear_values, prices

# What one unit of each material costs a player at least, in copper: a raw ore, a bone or an ingot's inputs.
UNIT_COSTS = {
    'copper': 150,
    'bone': 225,
    'iron': 400,
    'steel': 400,
    'black_iron': 400,
    'magic_steel': 400,
    'gold': 1600,
    'mithril': 3000,
    'netherite': 20000,
    'dragon_bone': 20000,
}


class GearPriceTests(unittest.TestCase):
    """Class GearPrice behaves correctly"""

    def test_every_forged_item_exists(self) -> None:
        items = set(json.loads((DATA / 'all_items.json').read_text(encoding='utf-8'))['items'])
        self.assertEqual(sorted(set(gear_values()) - items), [])

    def test_no_forged_item_sells_for_more_than_its_materials(self) -> None:
        """The worst case: the best quality with every part of the same priced material."""
        best = max(QUALITY_TIMES.values())
        for item, parts in PARTS.items():
            for material, price in prices(item).items():
                with self.subTest(item=item, material=material):
                    self.assertLessEqual(price * len(parts) * best, sum(parts) * UNIT_COSTS[material])

    def test_every_material_has_a_cost_to_compare_with(self) -> None:
        self.assertEqual(set(MATERIAL_PRICES), set(UNIT_COSTS))

    def test_a_small_item_sells_for_half(self) -> None:
        self.assertEqual(prices('dagger')['copper'], 37)
        self.assertEqual(prices('war_hammer')['copper'], 75)

    def test_forged_gear_cannot_be_bought(self) -> None:
        for entry in gear_values().values():
            self.assertFalse(entry['learns'])
            self.assertNotIn('value', entry)


if __name__ == '__main__':
    unittest.main()
