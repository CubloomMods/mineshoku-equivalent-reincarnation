"""Writes pack/overrides/config/equivalent_access/shops/training.json: Summoning Sigils for practice, sold as often as you like.

A sigil is sold only to a player who has defeated that creature before. What it summons keeps its normal loot, magic stones
included, so its price is a little above what it is expected to drop (economy/training.py).
"""

import json
from collections.abc import Sequence

from packwright.integrations.equivalent_access import shops
from packwright.integrations.mushoku_tensei import training_shop
from packwright.integrations.mushoku_tensei.training_shop import item_name
from packwright.integrations.mushoku_tensei.training_shop_builder import TrainingShopBuilder
from packwright.shared.emc_values import EmcValues

from tools.core.constants.paths import DATA, EA_CONFIG_DIR
from tools.features.economy.data import SUMMON_CODE_DROP_KEEP, SUMMONABLE, TRAINING_CATEGORIES, TRAINING_UNLOCK_KILLS
from tools.features.economy.training import training_prices
from tools.features.progression.chapters import ALL
from tools.features.progression.rules import emc_values

__all__ = ['build', 'drop_lines', 'item_name', 'main']


def drop_lines(creature: str, entry: dict, emc: EmcValues, keep: float = SUMMON_CODE_DROP_KEEP) -> list[str]:
    """The drop lines of a row at this pack's rate."""
    return training_shop.drop_lines(creature, entry, emc, keep)


def build(
    chapters: Sequence = ALL,
    categories: Sequence = TRAINING_CATEGORIES,
    summonable: Sequence[str] = SUMMONABLE,
    loot: dict | None = None,
    emc: EmcValues | None = None,
    ranks: dict | None = None,
) -> dict:
    """The Training shop with this pack's creatures and prices."""
    loot = json.loads((DATA / 'mob_loot.json').read_text(encoding='utf-8')) if loot is None else loot
    emc = emc_values() if emc is None else emc
    ranks = json.loads((DATA / 'mob_ranks.json').read_text(encoding='utf-8')) if ranks is None else ranks
    prices = training_prices(chapters, loot=loot, emc=emc, ranks=ranks)
    builder = TrainingShopBuilder(prices, emc, ranks, SUMMON_CODE_DROP_KEEP, TRAINING_UNLOCK_KILLS)
    return builder.build(categories)


def main() -> None:
    """Writes the Training shop into the pack."""
    shop = build()
    shops.write_shop(EA_CONFIG_DIR, shop)
    print('%d sigils in %d tabs' % (len(shop['entries']), len(shop['categories'])))


if __name__ == '__main__':
    main()
