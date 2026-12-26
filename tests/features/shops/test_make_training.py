import json
import unittest

from tools.core.constants.paths import DATA
from tools.features.economy.data import SUMMONABLE, TRAINING_CATEGORIES, TRAINING_FLOOR_EMC, TRAINING_UNLOCK_KILLS
from tools.features.progression.rules import emc_values
from tools.features.shops.make_training import build, drop_lines, item_name

RANKS = json.loads((DATA / 'mob_ranks.json').read_text(encoding='utf-8'))
SHOP = build()
ENTRIES = {e['id']: e for e in SHOP['entries']}


class ShopTests(unittest.TestCase):
    """Class Shop behaves correctly"""

    def test_every_summonable_creature_has_exactly_one_sigil(self) -> None:
        self.assertEqual(sorted(ENTRIES), sorted(SUMMONABLE))
        self.assertEqual(len(SHOP['entries']), len(SUMMONABLE))

    def test_the_tabs_partition_the_creatures(self) -> None:
        listed = [c for *_, creatures in TRAINING_CATEGORIES for c in creatures]
        self.assertEqual(sorted(listed), sorted(SUMMONABLE))
        self.assertEqual({e['category'] for e in SHOP['entries']}, {c['id'] for c in SHOP['categories']})

    def test_sigils_are_sold_without_limit_and_name_the_creature(self) -> None:
        for creature, entry in ENTRIES.items():
            self.assertEqual(entry['limit'], 0, creature)
            self.assertEqual(entry['stack']['components'], {'equivalent_access:summon': 'mushoku_tensei:' + creature})
            self.assertEqual(entry['stack']['id'], 'equivalent_access:summon_sigil')

    def test_nothing_costs_less_than_the_floor(self) -> None:
        self.assertTrue(all(e['price'] >= TRAINING_FLOOR_EMC for e in ENTRIES.values()))

    def test_a_sigil_is_sold_only_after_a_kill_of_that_creature(self) -> None:
        for creature, entry in ENTRIES.items():
            self.assertEqual(
                entry['unlock'], {'stat': 'killed:mushoku_tensei:' + creature, 'value': TRAINING_UNLOCK_KILLS}, creature
            )

    def test_at_least_one_kill_unlocks_a_sigil(self) -> None:
        self.assertGreaterEqual(TRAINING_UNLOCK_KILLS, 1)


class TooltipTests(unittest.TestCase):
    """Class Tooltip behaves correctly"""

    EMC = emc_values()

    def test_a_goblin_says_how_often_it_may_drop_a_stone(self) -> None:
        lines = drop_lines('goblin', RANKS['mushoku_tensei:goblin'], self.EMC)
        self.assertEqual(lines, ['Lesser Magic Stone: up to 10%'])

    def test_a_creature_whose_rank_never_drops_anything_lists_nothing(self) -> None:
        self.assertEqual(drop_lines('wing_goat', RANKS['mushoku_tensei:wing_goat'], self.EMC), [])

    def test_a_range_of_ranks_gives_a_share_of_the_time(self) -> None:
        lines = drop_lines('terminate_boar', RANKS['mushoku_tensei:terminate_boar'], self.EMC)
        self.assertEqual(lines, ['Greater Magic Stone: up to 13%'])

    def test_a_dragon_lists_its_valuable_parts_most_valuable_first(self) -> None:
        lines = drop_lines('red_dragon', RANKS['mushoku_tensei:red_dragon'], self.EMC)
        self.assertEqual(
            [line.split(':')[0] for line in lines], ['High Magic Stone', 'Red Dragon Scale', 'Dragon Bone']
        )

    def test_names_read_plainly(self) -> None:
        self.assertEqual(
            (
                item_name('mushoku_tensei:dragon_scale_snow_drake'),
                item_name('mushoku_tensei:dragon_scale_blue'),
                item_name('mushoku_tensei:greater_magic_stone'),
            ),
            ('Snow Drake Scale', 'Blue Dragon Scale', 'Greater Magic Stone'),
        )

    def test_a_tooltip_is_only_the_chances_and_each_line_is_short(self) -> None:
        for entry in ENTRIES.values():
            self.assertLessEqual(len(entry['details']), 3, entry['id'])
            for line in entry['details']:
                self.assertRegex(line, r'^[A-Za-z ]+: up to \d+%$', entry['id'])


if __name__ == '__main__':
    unittest.main()
