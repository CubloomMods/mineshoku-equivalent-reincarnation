"""Writes pack/overrides/config/equivalent_access/shops/locator.json: a Surveyor's Compass for every place a quest hands one out for, to buy again
when one is lost. Using a compass is free (locator.json)."""

from collections.abc import Sequence

from packwright.integrations.equivalent_access import locator_shop, shops

from tools.core.constants.paths import EA_CONFIG_DIR
from tools.features.economy.data import COMPASS_PLACES
from tools.features.progression.chapters import ALL


def targets(chapters: Sequence = ALL) -> list[str]:
    """Every structure the quest book hands out a compass for."""
    return locator_shop.targets(chapters)


def place(target: str) -> tuple:
    """(name, price) of a compass target; a target the table does not know is a mistake that stops the build."""
    return COMPASS_PLACES[target]


def build(chapters: Sequence = ALL) -> dict:
    """The shop where a lost compass can be bought again."""
    return locator_shop.build(chapters, COMPASS_PLACES)


def main() -> None:
    """Writes the compass shop into the pack."""
    shop = build()
    shops.write_shop(EA_CONFIG_DIR, shop)
    print('%d compasses' % len(shop['entries']))


if __name__ == '__main__':
    main()
