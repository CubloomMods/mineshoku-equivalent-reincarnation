import json
import unittest

from tools.features.economy import data


class StoneIncomeTests(unittest.TestCase):
    """Class StoneIncome behaves correctly"""

    def test_the_stone_values_are_the_ones_the_pack_sets(self) -> None:
        from tools.core.constants.paths import OVERRIDES

        custom = {
            e['id']: e['emc']
            for e in json.loads((OVERRIDES / 'config' / 'ProjectE' / 'custom_emc.json').read_text(encoding='utf-8'))[
                'entries'
            ]
        }
        for item, emc in data.STONE_EMC.items():
            self.assertEqual(custom[item], emc, item)

    def test_vanilla_hostile_kills_drop_a_lesser_stone_one_time_in_twenty(self) -> None:
        (haul,) = data.stone_hauls(40)
        self.assertEqual((haul.item, haul.per_hour), ('mushoku_tensei:lesser_magic_stone', 2.0))

    def test_a_rank_c_kill_always_drops_a_greater_stone(self) -> None:
        hauls = {h.item: h.per_hour for h in data.stone_hauls(0, 10, {'C': 1})}
        self.assertEqual(hauls, {'mushoku_tensei:greater_magic_stone': 10})

    def test_a_rank_mix_adds_up_and_rank_d_adds_nothing(self) -> None:
        hauls = {h.item: h.per_hour for h in data.stone_hauls(0, 10, {'E': 0.4, 'D': 0.2, 'S': 0.4})}
        self.assertEqual(hauls, {'mushoku_tensei:lesser_magic_stone': 2.0, 'mushoku_tensei:high_magic_stone': 4.0})

    def test_no_fighting_brings_no_stones(self) -> None:
        self.assertEqual(data.stone_hauls(0), ())

    def test_every_stage_counts_the_stones_of_its_fighting(self) -> None:
        for stage in data.ACTIVE_STAGES:
            self.assertTrue(any('magic_stone' in h.item for h in stage.hauls), stage.name)
