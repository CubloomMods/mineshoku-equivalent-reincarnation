import json
import unittest

from tests.features.economy.data.fixtures import read_ids
from tools.core.constants.paths import ROOT
from tools.features.economy import data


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
