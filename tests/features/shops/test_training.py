import json
import unittest

from tests.support import M
from tools.core.constants.paths import DATA, EA_CONFIG_DIR
from tools.features.economy.data import (
    BOUNTY_VALUE_LIMIT,
    SUMMON_CODE_DROP_KEEP,
    SUMMONABLE,
    TRAINING_CATEGORIES,
    TRAINING_FLOOR_EMC,
    TRAINING_MARGIN,
    TRAINING_UNLOCK_KILLS,
)
from tools.features.economy.drops import CODE_DROP_ITEMS
from tools.features.economy.drops import GREATER as STONE_GREATER
from tools.features.economy.drops import HIGH as STONE_HIGH
from tools.features.economy.drops import LESSER as STONE_LESSER
from tools.features.economy.emc_values import EmcValues
from tools.features.economy.training import TrainingPrices, table_value
from tools.features.progression.chapters import ALL
from tools.features.shops.make_training import build, drop_lines, item_name

RANKS = json.loads((DATA / 'mob_ranks.json').read_text(encoding='utf-8'))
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
        prices = TrainingPrices([Chapter([hunt('mushoku_tensei:goblin', 0)])], floor=500)
        self.assertEqual((prices.bounty('goblin'), prices.price('goblin'), prices.price('never_hunted')), (0, 500, 500))

    def test_a_bounty_does_not_raise_the_price(self):
        prices = TrainingPrices([Chapter([hunt('mushoku_tensei:red_dragon', 100_000)])], floor=500)
        self.assertEqual((prices.bounty('red_dragon'), prices.price('red_dragon')), (100_000, 500))

    def test_every_bounty_for_the_same_creature_counts(self):
        quests = [hunt('mushoku_tensei:wolf', 1_000), hunt('mushoku_tensei:wolf', 2_000)]
        self.assertEqual(TrainingPrices([Chapter(quests)], floor=1).bounty('wolf'), 3_000)

    def test_nothing_costs_less_than_the_floor(self):
        self.assertEqual(TrainingPrices([Chapter([hunt('mushoku_tensei:x', 10)])], floor=500).price('x'), 500)


class LootPriceTest(unittest.TestCase):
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

    def test_a_table_is_worth_its_expected_drops(self):
        # gem: avg 2 x 1000 = 2000; bone: 2 rolls x (3/4 x avg 1 x 10) = 15
        self.assertAlmostEqual(table_value(self.POOLS, self.EMC), 2015)

    def test_the_price_follows_the_loot(self):
        prices = TrainingPrices(
            [Chapter([hunt('mushoku_tensei:x', 100)])],
            floor=1,
            loot={'mushoku_tensei:x': self.POOLS},
            emc=self.EMC,
            loot_margin=1.2,
        )
        self.assertEqual(prices.price('x'), int(2015 * 1.2))

    def test_the_stones_a_creature_drops_in_code_are_in_the_price(self):
        ranks = {
            'mushoku_tensei:e': {'min': 'E', 'max': 'E', 'shape': 'BIPED'},
            'mushoku_tensei:b': {'min': 'B', 'max': 'B', 'shape': 'BIPED'},
        }
        prices = TrainingPrices([Chapter([])], floor=1, emc=self.EMC, ranks=ranks, loot_margin=1.0, code_keep=1.0)
        self.assertEqual((prices.price('e'), prices.price('b')), (50_000, 400_000))

    def test_a_summon_drops_the_code_drops_less_often_and_the_price_follows_that_rate(self):
        ranks = {'mushoku_tensei:e': {'min': 'E', 'max': 'E', 'shape': 'BIPED'}}
        prices = TrainingPrices([Chapter([])], floor=1, emc=self.EMC, ranks=ranks, loot_margin=0.7, code_keep=0.2)
        # a wild kill is worth 50,000; a summoned one 10,000; the sigil costs 70% of that
        self.assertEqual(prices.price('e'), 7_000)

    def test_the_loot_table_is_not_thinned_for_a_summon(self):
        prices = TrainingPrices(
            [Chapter([])], floor=1, emc=self.EMC, loot={'mushoku_tensei:x': self.POOLS}, loot_margin=1.0, code_keep=0.2
        )
        self.assertAlmostEqual(prices.expected_loot('x'), 2015)

    def test_without_emc_values_only_the_floor_counts(self):
        prices = TrainingPrices([Chapter([hunt('mushoku_tensei:x', 1_000)])], floor=500)
        self.assertEqual((prices.expected_loot('x'), prices.price('x')), (0, 500))

    def test_kills_of_other_mods_and_rewards_that_are_not_vouchers_do_not_count(self):
        quest = M.Quest(
            'q',
            'Q',
            'minecraft:stone',
            0,
            0,
            tasks=[M.Kill('minecraft:zombie')],
            rewards=[M.Give('minecraft:bread', 1)],
        )
        self.assertEqual(TrainingPrices([Chapter([quest])]).bounty('zombie'), 0)

    def test_a_creature_without_data_costs_the_floor(self):
        self.assertEqual(TrainingPrices([Chapter([])], floor=500, emc=self.EMC).price('nothing'), 500)

    def test_a_sigil_never_costs_less_than_the_creature_is_expected_to_drop(self):
        loot = json.loads((DATA / 'mob_loot.json').read_text(encoding='utf-8'))
        emc = EmcValues.load()
        prices = TrainingPrices(ALL, loot=loot, emc=emc, ranks=RANKS)
        for creature in SUMMONABLE:
            self.assertGreaterEqual(
                ENTRIES[creature]['price'], prices.expected_loot(creature) * TRAINING_MARGIN - 1, creature
            )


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

    def test_nothing_costs_less_than_the_floor(self):
        self.assertTrue(all(e['price'] >= TRAINING_FLOOR_EMC for e in ENTRIES.values()))

    def test_a_sigil_is_sold_only_after_a_kill_of_that_creature(self):
        for creature, entry in ENTRIES.items():
            self.assertEqual(
                entry['unlock'], {'stat': 'killed:mushoku_tensei:' + creature, 'value': TRAINING_UNLOCK_KILLS}, creature
            )

    def test_at_least_one_kill_unlocks_a_sigil(self):
        self.assertGreaterEqual(TRAINING_UNLOCK_KILLS, 1)


class TooltipTest(unittest.TestCase):
    EMC = EmcValues.load()

    def test_a_goblin_says_how_often_it_may_drop_a_stone(self):
        lines = drop_lines('goblin', RANKS['mushoku_tensei:goblin'], self.EMC)
        self.assertEqual(lines, ['Lesser Magic Stone: up to 10%'])

    def test_a_creature_whose_rank_never_drops_anything_lists_nothing(self):
        self.assertEqual(drop_lines('wing_goat', RANKS['mushoku_tensei:wing_goat'], self.EMC), [])

    def test_a_range_of_ranks_gives_a_share_of_the_time(self):
        lines = drop_lines('terminate_boar', RANKS['mushoku_tensei:terminate_boar'], self.EMC)
        self.assertEqual(lines, ['Greater Magic Stone: up to 13%'])

    def test_a_dragon_lists_its_valuable_parts_most_valuable_first(self):
        lines = drop_lines('red_dragon', RANKS['mushoku_tensei:red_dragon'], self.EMC)
        self.assertEqual(
            [line.split(':')[0] for line in lines], ['High Magic Stone', 'Red Dragon Scale', 'Dragon Bone']
        )

    def test_names_read_plainly(self):
        self.assertEqual(
            (
                item_name('mushoku_tensei:dragon_scale_snow_drake'),
                item_name('mushoku_tensei:dragon_scale_blue'),
                item_name('mushoku_tensei:greater_magic_stone'),
            ),
            ('Snow Drake Scale', 'Blue Dragon Scale', 'Greater Magic Stone'),
        )

    def test_a_tooltip_is_only_the_chances_and_each_line_is_short(self):
        for entry in ENTRIES.values():
            self.assertLessEqual(len(entry['details']), 3, entry['id'])
            for line in entry['details']:
                self.assertRegex(line, r'^[A-Za-z ]+: up to \d+%$', entry['id'])


class SummonPolicyTest(unittest.TestCase):
    def test_what_the_shop_sells_may_be_summoned(self):
        self.assertEqual(sorted(SUMMON['allowed']), sorted('mushoku_tensei:' + c for c in SUMMONABLE))

    def test_summons_keep_their_loot_but_what_the_mod_adds_in_code_drops_less_often(self):
        self.assertIs(SUMMON['noLoot'], False)
        (cut,) = SUMMON['lootCuts']
        self.assertEqual(sorted(cut['entities']), sorted('mushoku_tensei:' + c for c in SUMMONABLE))
        self.assertEqual(sorted(cut['items']), sorted(CODE_DROP_ITEMS))
        self.assertEqual(cut['keep'], SUMMON_CODE_DROP_KEEP)

    def test_a_sigil_never_loses_emc_on_average(self):
        loot = json.loads((DATA / 'mob_loot.json').read_text(encoding='utf-8'))
        prices = TrainingPrices(ALL, loot=loot, emc=EmcValues.load(), ranks=RANKS)
        for creature in SUMMONABLE:
            self.assertLessEqual(
                ENTRIES[creature]['price'],
                max(TRAINING_FLOOR_EMC, prices.expected_loot(creature) * TRAINING_MARGIN),
                creature,
            )
            if ENTRIES[creature]['price'] > TRAINING_FLOOR_EMC:
                self.assertLess(ENTRIES[creature]['price'], prices.expected_loot(creature), creature)

    def test_every_sigil_costs_exactly_the_margin_of_what_it_is_expected_to_give(self):
        loot = json.loads((DATA / 'mob_loot.json').read_text(encoding='utf-8'))
        prices = TrainingPrices(ALL, loot=loot, emc=EmcValues.load(), ranks=RANKS)
        for creature in SUMMONABLE:
            self.assertEqual(
                ENTRIES[creature]['price'],
                max(TRAINING_FLOOR_EMC, int(prices.expected_loot(creature) * TRAINING_MARGIN)),
                creature,
            )

    def test_no_kill_bounty_is_more_than_half_of_what_the_creature_is_worth(self):
        loot = json.loads((DATA / 'mob_loot.json').read_text(encoding='utf-8'))
        prices = TrainingPrices(ALL, loot=loot, emc=EmcValues.load(), ranks=RANKS)
        for creature in SUMMONABLE:
            if prices.bounty(creature):
                self.assertLessEqual(
                    prices.bounty(creature), prices.wild_value(creature) * BOUNTY_VALUE_LIMIT, creature
                )


if __name__ == '__main__':
    unittest.main()
