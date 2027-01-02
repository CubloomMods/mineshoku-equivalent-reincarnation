"""The pack's own numbers keep their promises against the game's dumps."""

import json
import unittest

from packwright.integrations.mushoku_tensei.economy_content.gear_values import part_rules
from packwright.integrations.mushoku_tensei.economy_content.item_values import item_values
from packwright.integrations.mushoku_tensei.economy_content.magic_schools import school_files, taught

from tools.core.constants.paths import DATA, ROOT

CONTENT = ROOT / 'content' / 'economy'
VALUES = json.loads((CONTENT / 'values.json').read_text(encoding='utf-8'))
GEAR = json.loads((CONTENT / 'gear.json').read_text(encoding='utf-8'))
SCHOOLS = json.loads((CONTENT / 'schools.json').read_text(encoding='utf-8'))
SPELLS = json.loads((DATA / 'spells.json').read_text(encoding='utf-8'))
BUILT = item_values(VALUES, GEAR, SPELLS)['values']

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


class EconomyContentTests(unittest.TestCase):
    """Class EconomyContent behaves correctly"""

    def test_every_priced_item_exists(self) -> None:
        assert isinstance(BUILT, dict)
        items = set(json.loads((DATA / 'all_items.json').read_text(encoding='utf-8'))['items'])
        self.assertEqual(sorted(set(BUILT) - items), [])

    def test_what_the_stations_make_has_no_price(self) -> None:
        """Their recipes are hidden from the economy mod, so a price could make money from cheap inputs."""
        for name in ('mana_crystal', 'magic_stone_dust', 'steel_ingot', 'black_iron_ingot', 'magic_steel_ingot'):
            self.assertNotIn('mushoku_tensei:' + name, VALUES['items'])

    def test_a_common_forged_item_sells_for_its_materials(self) -> None:
        """Common is the normal item; a unit never counts for more than it costs."""
        self.assertEqual(GEAR['qualityTimes']['1'], 1)
        for material, price in GEAR['materialPrices'].items():
            with self.subTest(material=material):
                self.assertLessEqual(price, UNIT_COSTS[material])

    def test_better_quality_pays_more_and_never_over_twice(self) -> None:
        times = [GEAR['qualityTimes'][str(quality)] for quality in range(7)]
        self.assertEqual(times, sorted(set(times)))
        self.assertLessEqual(times[-1], 2)

    def test_each_part_is_paid_by_the_units_it_took(self) -> None:
        head, handle = part_rules(GEAR['component'], {'iron': 400}, GEAR['parts']['axe'])
        self.assertEqual((head['prices'], handle['prices']), ({'iron': 1200}, {'iron': 400}))

    def test_every_material_has_a_cost_to_compare_with(self) -> None:
        self.assertEqual(set(GEAR['materialPrices']), set(UNIT_COSTS))

    def test_every_sold_spell_is_taught_once_at_its_tome_value(self) -> None:
        by_rank = VALUES['tomes']['byRank']
        wanted = sorted((spell['id'], by_rank[spell['rank']]) for spell in taught(SCHOOLS, SPELLS))
        names = json.loads((DATA / 'spell_names.json').read_text(encoding='utf-8'))
        files = school_files(SCHOOLS, by_rank, SPELLS, names)
        found = []
        for school in SCHOOLS['schools']:
            content = files[school['id'] + '.json']
            assert isinstance(content, dict)
            found += [(s['verify'][0]['of'][0], s['price']) for rank in content['ranks'] for s in rank['skills']]
        self.assertEqual(sorted(found), wanted)


if __name__ == '__main__':
    unittest.main()
