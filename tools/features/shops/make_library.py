"""Writes pack/overrides/config/equivalent_access/shops/library.json: Study rows and every Mineshoku spell, taught directly when bought.

Inputs : data/spells.json (dumped from the game's spell registry), data/spell_names.json (Mineshoku's English lang)
Numbers: tools/features/economy/ladder.py (ranks: proficiency, Knowledge, prices), built from packwright/integrations/mushoku_tensei/native_rules/ and tools/features/economy/data.py

A spell of rank R can be bought when, in its school (and in its second school if it is melded),
  - proficiency has reached what Mineshoku demands to cast rank R (earned by casting),
  - Knowledge has reached what Mineshoku demands to learn it and to open its Magic tab (the larger of the two; bought with Study or found in treatises),
  - the player is not of the manaless origin and does not know the spell already.
Nothing else is asked: casting lower-rank spells already earns proficiency more slowly, and Knowledge already asks for study.
Buying runs `mushoku spell give`, so the player gets the skill, not a consumable. The rows are built by Packwright.
"""

import json
import re
from collections.abc import Sequence

from packwright.integrations.equivalent_access import shops
from packwright.integrations.mushoku_tensei.library_builder import LibraryBuilder

from tools.core.constants.paths import DATA, EA_CONFIG_DIR
from tools.core.constants.spells import UNSOLD_SPELLS
from tools.features.economy.ladder import RANKS

SCHOOLS = [
    ('water', 'Water', 'minecraft:water_bucket'),
    ('fire', 'Fire', 'minecraft:blaze_powder'),
    ('earth', 'Earth', 'minecraft:dirt'),
    ('wind', 'Wind', 'minecraft:feather'),
    ('healing', 'Healing', 'minecraft:golden_apple'),
    ('detoxification', 'Detox', 'minecraft:milk_bucket'),
    ('barrier', 'Barrier', 'minecraft:shield'),
    ('summoning', 'Summoning', 'minecraft:ender_pearl'),
    ('unique', 'Unique', 'minecraft:nether_star'),
]


def sold(spells: list) -> list:
    """The spells of a dump that the Library offers."""
    return [s for s in spells if not re.match(UNSOLD_SPELLS, s['id'])]


def library_builder(
    spells: list, names: dict[str, str], ranks: Sequence = RANKS, schools: Sequence = SCHOOLS
) -> LibraryBuilder:
    """The builder with this pack's ranks and school tabs."""
    return LibraryBuilder(sold(spells), names, ranks, schools)


def main() -> None:
    """Writes the Library shop and prints how many rows and spells it holds."""
    spells = json.loads((DATA / 'spells.json').read_text(encoding='utf-8'))
    names = json.loads((DATA / 'spell_names.json').read_text(encoding='utf-8'))
    shop = library_builder(spells, names).build()
    shops.write_shop(EA_CONFIG_DIR, shop)
    print('%d rows (%d spells) in %d schools' % (len(shop['entries']), len(sold(spells)), len(shop['categories'])))


if __name__ == '__main__':
    main()
