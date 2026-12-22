import json
import unittest

import support
from support import M
from economy.data import SUMMONABLE, TRAINING_BOUNTY_MARGIN, TRAINING_CATEGORIES, TRAINING_FLOOR_EMC
from economy.training import TrainingPrices
from quests.chapters import ALL
from repo import EA_CONFIG_DIR
from training.make_training import build

SHOP = build()
ENTRIES = {e['id']: e for e in SHOP['entries']}
SUMMON = json.loads((EA_CONFIG_DIR / 'summon.json').read_text(encoding='utf-8'))


class Chapter:
    key = 'c'

    def __init__(self, quests):
        self._q = quests

    def quests(self):
        return self._q


def hunt(entity, paid):
    return M.Quest('q', 'Q', 'minecraft:stone', 0, 0, tasks=[M.Kill(entity)], rewards=[M.Voucher(paid)] if paid else [])


class PricesTest(unittest.TestCase):
    def test_an_unpaid_creature_costs_the_floor(self):
        prices = TrainingPrices([Chapter([hunt('mushoku_tensei:goblin', 0)])], floor=500, margin=1.5)
        self.assertEqual((prices.bounty('goblin'), prices.price('goblin'), prices.price('never_hunted')), (0, 500, 500))

    def test_a_bounty_makes_the_sigil_dearer_than_the_bounty(self):
        prices = TrainingPrices([Chapter([hunt('mushoku_tensei:red_dragon', 100_000)])], floor=500, margin=1.5)
        self.assertEqual(prices.price('red_dragon'), 150_000)

    def test_every_bounty_for_the_same_creature_counts(self):
        quests = [hunt('mushoku_tensei:wolf', 1_000), hunt('mushoku_tensei:wolf', 2_000)]
        self.assertEqual(TrainingPrices([Chapter(quests)], floor=1, margin=1.0).price('wolf'), 3_000)

    def test_a_small_bounty_never_undercuts_the_floor(self):
        self.assertEqual(TrainingPrices([Chapter([hunt('mushoku_tensei:x', 10)])], floor=500, margin=1.5).price('x'), 500)


class ShopTest(unittest.TestCase):
    def test_every_summonable_creature_has_exactly_one_sigil(self):
        self.assertEqual(sorted(ENTRIES), sorted(SUMMONABLE))
        self.assertEqual(len(SHOP['entries']), len(SUMMONABLE))

    def test_the_tabs_partition_the_creatures(self):
        listed = [c for *_, creatures in TRAINING_CATEGORIES for c in creatures]
        self.assertEqual(sorted(listed), sorted(SUMMONABLE))
        self.assertEqual({e['category'] for e in SHOP['entries']}, {c['id'] for c in SHOP['categories']})

    def test_sigils_are_sold_without_limit_and_name_the_creature(self):
        for creature, entry in ENTRIES.items():
            self.assertEqual(entry['limit'], 0, creature)
            self.assertEqual(entry['stack']['components'], {'equivalent_access:summon': 'mushoku_tensei:' + creature})
            self.assertEqual(entry['stack']['id'], 'equivalent_access:summon_sigil')

    def test_a_sigil_never_costs_less_than_the_bounty_it_could_collect(self):
        for chapter in ALL:
            for quest in chapter.quests():
                paid = sum(r.emc for r in quest.rewards if isinstance(r, M.Voucher))
                for task in quest.tasks:
                    if isinstance(task, M.Kill) and task.entity.startswith('mushoku_tensei:'):
                        creature = task.entity.split(':')[1]
                        if creature in ENTRIES:
                            self.assertGreaterEqual(ENTRIES[creature]['price'], paid * TRAINING_BOUNTY_MARGIN - 1, creature)

    def test_nothing_costs_less_than_the_floor(self):
        self.assertTrue(all(e['price'] >= TRAINING_FLOOR_EMC for e in ENTRIES.values()))

    def test_the_tooltip_says_the_creature_drops_nothing(self):
        for entry in ENTRIES.values():
            self.assertIn('It drops nothing.', entry['details'])


class SummonPolicyTest(unittest.TestCase):
    def test_what_the_shop_sells_may_be_summoned_and_drops_nothing(self):
        self.assertEqual(sorted(SUMMON['allowed']), sorted('mushoku_tensei:' + c for c in SUMMONABLE))
        self.assertIs(SUMMON['noLoot'], True)

    def test_the_committed_shop_is_what_the_generator_writes(self):
        committed = json.loads((EA_CONFIG_DIR / 'shops' / 'training.json').read_text(encoding='utf-8'))
        self.assertEqual(committed, json.loads(json.dumps(SHOP)))


if __name__ == '__main__':
    unittest.main()
