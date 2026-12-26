import json
import unittest

from packwright.features.economy.model import GeneratorSpec
from packwright.integrations.equivalent_access import config_files

from tools.core.constants.paths import ROOT
from tools.features.economy import data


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
