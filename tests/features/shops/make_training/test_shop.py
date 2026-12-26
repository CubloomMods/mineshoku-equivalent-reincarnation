import unittest

from tests.features.shops.make_training.fixtures import ENTRIES, SHOP
from tools.features.economy.data import SUMMONABLE, TRAINING_CATEGORIES, TRAINING_FLOOR_EMC, TRAINING_UNLOCK_KILLS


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
