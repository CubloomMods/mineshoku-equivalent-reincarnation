import json
import unittest

from packwright.features.economy.model import GeneratorSpec
from packwright.integrations.equivalent_access import config_files

from tools.core.constants.paths import ROOT
from tools.features.economy import data


def read_ids(name: str) -> object:
    return set((ROOT / 'data' / name).read_text().split())


class GeneratorLadderTests(unittest.TestCase):
    """Class GeneratorLadder behaves correctly"""

    def test_ids_are_unique(self) -> None:
        ids = [g.id for g in data.GENERATORS]
        self.assertEqual(len(ids), len(set(ids)))

    def test_cost_and_income_rise_with_each_generator(self) -> None:
        for a, b in zip(data.GENERATORS, data.GENERATORS[1:], strict=False):
            self.assertLess(a.base_cost, b.base_cost, b.id)
            self.assertLess(a.income_per_minute, b.income_per_minute, b.id)

    def test_payback_time_grows_so_each_tier_is_a_longer_goal(self) -> None:
        payback = [g.base_cost / g.income_per_minute for g in data.GENERATORS]
        self.assertEqual(payback, sorted(payback))

    def test_invalid_specs_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            GeneratorSpec('x', 'X', 'minecraft:stone', 0, 10)
        with self.assertRaises(ValueError):
            GeneratorSpec('x', 'X', 'minecraft:stone', 10, 10, cost_growth=0.9)

    def test_committed_generators_json_matches_the_data(self) -> None:
        committed = json.loads((ROOT / 'pack/overrides/config/equivalent_access/generators.json').read_text())
        self.assertEqual(committed, config_files.generators(data.GENERATORS))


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


class MilestoneAndSigilDataTests(unittest.TestCase):
    """Class MilestoneAndSigilData behaves correctly"""

    def test_milestones_reference_real_sets_and_are_ordered(self) -> None:
        emc = [m.emc for m in data.EMC_MILESTONES]
        self.assertEqual(emc, sorted(set(emc)))
        for m in data.EMC_MILESTONES:
            self.assertIn(m.knowledge_set, data.KNOWLEDGE_SETS, m.id)

    def test_knowledge_set_items_exist(self) -> None:
        items = set(json.loads((ROOT / 'data/all_items.json').read_text())['items'])
        for name, members in data.KNOWLEDGE_SETS.items():
            for item in members:
                self.assertIn(item, items, name)

    def test_summonable_entities_exist(self) -> None:
        entities = read_ids('entity_ids.txt')
        for e in data.SUMMONABLE:
            self.assertIn('mushoku_tensei:' + e, entities, e)

    def test_conjured_items_are_real_items_nobody_can_pay_for(self) -> None:
        items = set(json.loads((ROOT / 'data/all_items.json').read_text())['items'])
        self.assertTrue(data.CONJURED_ITEMS)
        self.assertLessEqual(data.CONJURED_ITEMS, items)

    def test_summonable_has_no_duplicates(self) -> None:
        self.assertEqual(len(data.SUMMONABLE), len(set(data.SUMMONABLE)))

    def test_income_settings_are_sane(self) -> None:
        self.assertGreater(data.BASE_EMC_PER_MINUTE, 0)
        self.assertTrue(1 <= data.INCOME_INTERVAL_TICKS <= 20, 'the pack promises fast income updates')


if __name__ == '__main__':
    unittest.main()
