"""Writes pack/overrides/config/equivalent_access/shops/training.json: Summoning Sigils for practice, sold as often as you like.

A sigil is sold only to a player who has defeated that creature before. What it summons keeps its normal loot, magic stones
included, so its price is a little above what it is expected to drop (economy/training.py, economy/drops.py).
"""

from collections.abc import Iterable, Sequence
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from packwright.features.quests.model import Chapter
import json

from packwright.integrations.equivalent_access import items, shops
from packwright.shared.emc_values import EmcValues

from tools.core.constants.paths import DATA, EA_CONFIG_DIR
from tools.features.economy.data import SUMMON_CODE_DROP_KEEP, SUMMONABLE, TRAINING_CATEGORIES, TRAINING_UNLOCK_KILLS
from tools.features.economy.drops import code_drop_chances
from tools.features.economy.training import TrainingPrices
from tools.features.progression.chapters import ALL
from tools.features.progression.rules import emc_values


def display_name(creature: str) -> str:
    """A creature id as a name."""
    return creature.replace('_', ' ').title()


def item_name(item: str) -> str:
    """An item id as a name."""
    name = item.split(':', 1)[1]
    if name.startswith('dragon_scale_'):
        kind = name[len('dragon_scale_') :]
        return kind.replace('_', ' ').title() + (' Dragon Scale' if kind in ('red', 'blue', 'earth') else ' Scale')
    return name.replace('_', ' ').title()


def drop_lines(creature: str, entry: dict | None, emc: 'EmcValues', keep: float = SUMMON_CODE_DROP_KEEP) -> list[str]:
    """What a summoned creature may drop beyond its usual loot, one short line each ("Lesser Magic Stone: up to 10%"), most valuable first.
    The sums are the player's: the item's own tooltip shows its EMC and the row shows the price."""
    lines = []
    for item, chance in sorted(code_drop_chances(creature, entry).items(), key=lambda kv: -emc.of(kv[0])):
        lines.append('%s: up to %d%%' % (item_name(item), max(1, round(chance * keep * 100))))
    return lines


def build(
    chapters: Sequence['Chapter'] = ALL,
    categories: Sequence = TRAINING_CATEGORIES,
    summonable: Iterable[str] = SUMMONABLE,
    loot: dict | None = None,
    emc: 'EmcValues | None' = None,
    ranks: dict | None = None,
) -> dict:
    """The Training shop."""
    loot = json.loads((DATA / 'mob_loot.json').read_text(encoding='utf-8')) if loot is None else loot
    emc = emc_values() if emc is None else emc
    ranks = json.loads((DATA / 'mob_ranks.json').read_text(encoding='utf-8')) if ranks is None else ranks
    prices = TrainingPrices(chapters, loot=loot, emc=emc, ranks=ranks)
    entries = []
    for category, _, _, creatures in categories:
        for creature in creatures:
            entries.append(
                shops.training_entry(
                    entry_id=creature,
                    category=category,
                    name=display_name(creature),
                    note='Sigil',
                    price=prices.price(creature),
                    unlock_stat='killed:mushoku_tensei:' + creature,
                    unlock_value=TRAINING_UNLOCK_KILLS,
                    details=drop_lines(creature, ranks.get('mushoku_tensei:' + creature), emc),
                    stack=items.shop_stack(items.summon_sigil('mushoku_tensei:' + creature)),
                )
            )
    return shops.shop(
        shop_id='training',
        title='Training',
        icon='minecraft:iron_sword',
        order=25,
        categories=[shops.category(c, n, i) for c, n, i, _ in categories],
        entries=entries,
    )


def main() -> None:
    shop = build()
    shops.write_shop(EA_CONFIG_DIR, shop)
    print('%d sigils in %d tabs' % (len(shop['entries']), len(shop['categories'])))


if __name__ == '__main__':
    main()
