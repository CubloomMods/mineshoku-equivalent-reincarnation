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
    def test_tome_prices_rise_with_rank(self):
        prices = [r.tome_price for r in data.SPELL_RANKS]
        self.assertEqual(prices, sorted(set(prices)))

    def test_unlock_income_never_decreases(self):
        unlocks = [r.unlock_income for r in data.SPELL_RANKS]
        self.assertEqual(unlocks, sorted(unlocks))
        self.assertEqual(unlocks[0], 0, 'the first rank must be visible from the start')

    def test_every_rank_in_the_spell_dump_is_priced(self):
        spells = json.loads((ROOT / 'tools/data/spells.json').read_text(encoding='utf-8'))
        self.assertLessEqual({s['rank'] for s in spells}, {r.name for r in data.SPELL_RANKS})

    def test_treatise_tiers_are_sequential_and_rising(self):
        self.assertEqual([t.tier for t in data.TREATISE_TIERS], [1, 2, 3, 4, 5])
        for a, b in zip(data.TREATISE_TIERS, data.TREATISE_TIERS[1:]):
            self.assertLess(a.price, b.price)
            self.assertLess(a.knowledge_gain, b.knowledge_gain)
            self.assertLess(a.needs, b.needs)

    def test_a_treatise_costs_less_than_a_tome_of_the_rank_it_unlocks_beside(self):
        for tier, rank in zip(data.TREATISE_TIERS, data.SPELL_RANKS):
            self.assertLess(tier.price, rank.tome_price)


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

    def test_summonable_has_no_duplicates(self):
        self.assertEqual(len(data.SUMMONABLE), len(set(data.SUMMONABLE)))

    def test_income_settings_are_sane(self):
        self.assertGreater(data.BASE_EMC_PER_MINUTE, 0)
        self.assertTrue(1 <= data.INCOME_INTERVAL_TICKS <= 20, 'the pack promises fast income updates')


if __name__ == '__main__':
    unittest.main()
