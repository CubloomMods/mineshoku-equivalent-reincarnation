import unittest

from tests.features.shops.make_training.fixtures import ENTRIES, RANKS
from tools.features.progression.rules import emc_values
from tools.features.shops.make_training import drop_lines, item_name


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
