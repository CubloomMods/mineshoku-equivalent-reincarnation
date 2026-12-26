import json
import unittest

from packwright.integrations.mushoku_tensei.drops import CODE_DROP_ITEMS

from tools.core.constants.paths import DATA, EA_CONFIG_DIR
from tools.features.economy.data import (
    BOUNTY_VALUE_LIMIT,
    SUMMON_CODE_DROP_KEEP,
    SUMMONABLE,
    TRAINING_FLOOR_EMC,
    TRAINING_MARGIN,
)
from tools.features.economy.training import training_prices
from tools.features.progression.chapters import ALL
from tools.features.progression.rules import emc_values
from tools.features.shops.make_training import build

RANKS = json.loads((DATA / 'mob_ranks.json').read_text(encoding='utf-8'))
SHOP = build()
ENTRIES = {e['id']: e for e in SHOP['entries']}
SUMMON = json.loads((EA_CONFIG_DIR / 'summon.json').read_text(encoding='utf-8'))


class SummonPolicyTests(unittest.TestCase):
    """Class SummonPolicy behaves correctly"""

    def test_what_the_shop_sells_may_be_summoned(self) -> None:
        self.assertEqual(sorted(SUMMON['allowed']), sorted('mushoku_tensei:' + c for c in SUMMONABLE))

    def test_summons_keep_their_loot_but_what_the_mod_adds_in_code_drops_less_often(self) -> None:
        self.assertIs(SUMMON['noLoot'], False)
        (cut,) = SUMMON['lootCuts']
        self.assertEqual(sorted(cut['entities']), sorted('mushoku_tensei:' + c for c in SUMMONABLE))
        self.assertEqual(sorted(cut['items']), sorted(CODE_DROP_ITEMS))
        self.assertEqual(cut['keep'], SUMMON_CODE_DROP_KEEP)

    def test_a_sigil_never_loses_emc_on_average(self) -> None:
        loot = json.loads((DATA / 'mob_loot.json').read_text(encoding='utf-8'))
        prices = training_prices(ALL, loot=loot, emc=emc_values(), ranks=RANKS)
        for creature in SUMMONABLE:
            self.assertLessEqual(
                ENTRIES[creature]['price'],
                max(TRAINING_FLOOR_EMC, prices.expected_loot(creature) * TRAINING_MARGIN),
                creature,
            )
            if ENTRIES[creature]['price'] > TRAINING_FLOOR_EMC:
                self.assertLess(ENTRIES[creature]['price'], prices.expected_loot(creature), creature)

    def test_every_sigil_costs_exactly_the_margin_of_what_it_is_expected_to_give(self) -> None:
        loot = json.loads((DATA / 'mob_loot.json').read_text(encoding='utf-8'))
        prices = training_prices(ALL, loot=loot, emc=emc_values(), ranks=RANKS)
        for creature in SUMMONABLE:
            self.assertEqual(
                ENTRIES[creature]['price'],
                max(TRAINING_FLOOR_EMC, int(prices.expected_loot(creature) * TRAINING_MARGIN)),
                creature,
            )

    def test_no_kill_bounty_is_more_than_half_of_what_the_creature_is_worth(self) -> None:
        loot = json.loads((DATA / 'mob_loot.json').read_text(encoding='utf-8'))
        prices = training_prices(ALL, loot=loot, emc=emc_values(), ranks=RANKS)
        for creature in SUMMONABLE:
            if prices.bounty(creature):
                self.assertLessEqual(
                    prices.bounty(creature), prices.wild_value(creature) * BOUNTY_VALUE_LIMIT, creature
                )


if __name__ == '__main__':
    unittest.main()
