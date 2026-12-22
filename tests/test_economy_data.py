import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from economy import data
from economy.model import GeneratorSpec


def read_ids(name):
    return set((ROOT / 'tools' / 'data' / name).read_text().split())


class GeneratorLadderTest(unittest.TestCase):
    def test_ids_are_unique(self):
        ids = [g.id for g in data.GENERATORS]
        self.assertEqual(len(ids), len(set(ids)))

    def test_cost_and_income_rise_with_each_generator(self):
        for a, b in zip(data.GENERATORS, data.GENERATORS[1:]):
            self.assertLess(a.base_cost, b.base_cost, b.id)
            self.assertLess(a.income_per_minute, b.income_per_minute, b.id)

    def test_payback_time_grows_so_each_tier_is_a_longer_goal(self):
        payback = [g.base_cost / g.income_per_minute for g in data.GENERATORS]
        self.assertEqual(payback, sorted(payback))

    def test_invalid_specs_are_rejected(self):
        with self.assertRaises(ValueError):
            GeneratorSpec('x', 'X', 'minecraft:stone', 0, 10)
        with self.assertRaises(ValueError):
            GeneratorSpec('x', 'X', 'minecraft:stone', 10, 10, cost_growth=0.9)

    def test_committed_generators_json_matches_the_data(self):
        committed = json.loads((ROOT / 'pack/overrides/config/equivalent_access/generators.json').read_text())
        self.assertEqual(committed, {'generators': [g.to_config() for g in data.GENERATORS]})


class LibraryPricesTest(unittest.TestCase):
    def test_spell_prices_rise_with_rank(self):
        prices = [r.price for r in data.SPELL_RANKS]
        self.assertEqual(prices, sorted(set(prices)))

    def test_proficiency_thresholds_are_mineshokus_own(self):
        """Progression.RANK_THRESHOLDS in the mod: Intermediate 25, Advanced 100, Saint 250, King 500, Emperor 1000, God 2000."""
        self.assertEqual([r.proficiency for r in data.SPELL_RANKS], [0, 25, 100, 250, 500, 1000, 2000])

    def test_the_first_rank_needs_no_proficiency(self):
        self.assertEqual(data.SPELL_RANKS[0].proficiency, 0)

    def test_every_rank_in_the_spell_dump_is_priced(self):
        spells = json.loads((ROOT / 'tools/data/spells.json').read_text(encoding='utf-8'))
        self.assertLessEqual({s['rank'] for s in spells}, {r.name for r in data.SPELL_RANKS})

    def test_prerequisite_count_is_small_and_positive(self):
        self.assertIn(data.PREREQUISITE_SPELLS, (1, 2, 3))


class MilestoneAndSigilDataTest(unittest.TestCase):
    def test_milestones_reference_real_sets_and_are_ordered(self):
        emc = [m.emc for m in data.EMC_MILESTONES]
        self.assertEqual(emc, sorted(set(emc)))
        for m in data.EMC_MILESTONES:
            self.assertIn(m.knowledge_set, data.KNOWLEDGE_SETS, m.id)

    def test_knowledge_set_items_exist(self):
        items = set(json.loads((ROOT / 'tools/data/all_items.json').read_text())['items'])
        for name, members in data.KNOWLEDGE_SETS.items():
            for item in members:
                self.assertIn(item, items, name)

    def test_summonable_entities_exist(self):
        entities = read_ids('entity_ids.txt')
        for e in data.SUMMONABLE:
            self.assertIn('mushoku_tensei:' + e, entities, e)

    def test_conjured_items_are_real_items_nobody_can_pay_for(self):
        items = set(json.loads((ROOT / 'tools/data/all_items.json').read_text())['items'])
        self.assertTrue(data.CONJURED_ITEMS)
        self.assertLessEqual(data.CONJURED_ITEMS, items)

    def test_summonable_has_no_duplicates(self):
        self.assertEqual(len(data.SUMMONABLE), len(set(data.SUMMONABLE)))

    def test_income_settings_are_sane(self):
        self.assertGreater(data.BASE_EMC_PER_MINUTE, 0)
        self.assertTrue(1 <= data.INCOME_INTERVAL_TICKS <= 20, 'the pack promises fast income updates')


if __name__ == '__main__':
    unittest.main()
