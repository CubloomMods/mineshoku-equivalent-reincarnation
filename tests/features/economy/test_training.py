import json
import unittest

from packwright.integrations.mushoku_tensei.drops import GREATER as STONE_GREATER
from packwright.integrations.mushoku_tensei.drops import HIGH as STONE_HIGH
from packwright.integrations.mushoku_tensei.drops import LESSER as STONE_LESSER
from packwright.shared.emc_values import EmcValues

from tests.support import M
from tools.core.constants.paths import DATA
from tools.features.economy.data import SUMMONABLE, TRAINING_MARGIN
from tools.features.economy.training import table_value, training_prices
from tools.features.progression.chapters import ALL
from tools.features.progression.rules import emc_values
from tools.features.shops.make_training import build

RANKS = json.loads((DATA / 'mob_ranks.json').read_text(encoding='utf-8'))
SHOP = build()
ENTRIES = {e['id']: e for e in SHOP['entries']}


class Chapter:
    key = 'c'

    def __init__(self, quests: list) -> None:
        self._q = quests

    def quests(self) -> object:
        return self._q


def hunt(entity: str, paid: int) -> object:
    return M.Quest('q', 'Q', 'minecraft:stone', 0, 0, tasks=[M.Kill(entity)], rewards=[M.Voucher(paid)] if paid else [])


class PricesTests(unittest.TestCase):
    """Class Prices behaves correctly"""

    def test_an_unpaid_creature_costs_the_floor(self) -> None:
        prices = training_prices([Chapter([hunt('mushoku_tensei:goblin', 0)])], floor=500)
        self.assertEqual((prices.bounty('goblin'), prices.price('goblin'), prices.price('never_hunted')), (0, 500, 500))

    def test_a_bounty_does_not_raise_the_price(self) -> None:
        prices = training_prices([Chapter([hunt('mushoku_tensei:red_dragon', 100_000)])], floor=500)
        self.assertEqual((prices.bounty('red_dragon'), prices.price('red_dragon')), (100_000, 500))

    def test_every_bounty_for_the_same_creature_counts(self) -> None:
        quests = [hunt('mushoku_tensei:wolf', 1_000), hunt('mushoku_tensei:wolf', 2_000)]
        self.assertEqual(training_prices([Chapter(quests)], floor=1).bounty('wolf'), 3_000)

    def test_nothing_costs_less_than_the_floor(self) -> None:
        self.assertEqual(training_prices([Chapter([hunt('mushoku_tensei:x', 10)])], floor=500).price('x'), 500)


class LootPriceTests(unittest.TestCase):
    """Class LootPrice behaves correctly"""

    EMC = EmcValues(
        {'m:gem': 1_000, 'm:bone': 10, STONE_LESSER: 100_000, STONE_GREATER: 400_000, STONE_HIGH: 1_500_000}
    )
    POOLS = [
        {'rolls': 1, 'entries': [{'item': 'm:gem', 'weight': 1, 'min': 1, 'max': 3}]},
        {
            'rolls': 2,
            'entries': [
                {'item': 'm:bone', 'weight': 3, 'min': 0, 'max': 2},
                {'item': None, 'weight': 1, 'min': 0, 'max': 0},
            ],
        },
    ]

    def test_a_table_is_worth_its_expected_drops(self) -> None:
        # gem: avg 2 x 1000 = 2000; bone: 2 rolls x (3/4 x avg 1 x 10) = 15
        self.assertAlmostEqual(table_value(self.POOLS, self.EMC), 2015)

    def test_the_price_follows_the_loot(self) -> None:
        prices = training_prices(
            [Chapter([hunt('mushoku_tensei:x', 100)])],
            floor=1,
            loot={'mushoku_tensei:x': self.POOLS},
            emc=self.EMC,
            loot_margin=1.2,
        )
        self.assertEqual(prices.price('x'), int(2015 * 1.2))

    def test_the_stones_a_creature_drops_in_code_are_in_the_price(self) -> None:
        ranks = {
            'mushoku_tensei:e': {'min': 'E', 'max': 'E', 'shape': 'BIPED'},
            'mushoku_tensei:b': {'min': 'B', 'max': 'B', 'shape': 'BIPED'},
        }
        prices = training_prices([Chapter([])], floor=1, emc=self.EMC, ranks=ranks, loot_margin=1.0, code_keep=1.0)
        self.assertEqual((prices.price('e'), prices.price('b')), (50_000, 400_000))

    def test_a_summon_drops_the_code_drops_less_often_and_the_price_follows_that_rate(self) -> None:
        ranks = {'mushoku_tensei:e': {'min': 'E', 'max': 'E', 'shape': 'BIPED'}}
        prices = training_prices([Chapter([])], floor=1, emc=self.EMC, ranks=ranks, loot_margin=0.7, code_keep=0.2)
        # a wild kill is worth 50,000; a summoned one 10,000; the sigil costs 70% of that
        self.assertEqual(prices.price('e'), 7_000)

    def test_the_loot_table_is_not_thinned_for_a_summon(self) -> None:
        prices = training_prices(
            [Chapter([])], floor=1, emc=self.EMC, loot={'mushoku_tensei:x': self.POOLS}, loot_margin=1.0, code_keep=0.2
        )
        self.assertAlmostEqual(prices.expected_loot('x'), 2015)

    def test_without_emc_values_only_the_floor_counts(self) -> None:
        prices = training_prices([Chapter([hunt('mushoku_tensei:x', 1_000)])], floor=500)
        self.assertEqual((prices.expected_loot('x'), prices.price('x')), (0, 500))

    def test_kills_of_other_mods_and_rewards_that_are_not_vouchers_do_not_count(self) -> None:
        quest = M.Quest(
            'q',
            'Q',
            'minecraft:stone',
            0,
            0,
            tasks=[M.Kill('minecraft:zombie')],
            rewards=[M.Give('minecraft:bread', 1)],
        )
        self.assertEqual(training_prices([Chapter([quest])]).bounty('zombie'), 0)

    def test_a_creature_without_data_costs_the_floor(self) -> None:
        self.assertEqual(training_prices([Chapter([])], floor=500, emc=self.EMC).price('nothing'), 500)

    def test_a_sigil_never_costs_less_than_the_creature_is_expected_to_drop(self) -> None:
        loot = json.loads((DATA / 'mob_loot.json').read_text(encoding='utf-8'))
        emc = emc_values()
        prices = training_prices(ALL, loot=loot, emc=emc, ranks=RANKS)
        for creature in SUMMONABLE:
            self.assertGreaterEqual(
                ENTRIES[creature]['price'], prices.expected_loot(creature) * TRAINING_MARGIN - 1, creature
            )


if __name__ == '__main__':
    unittest.main()
