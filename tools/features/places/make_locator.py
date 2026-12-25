"""Writes pack/overrides/config/equivalent_access/shops/locator.json: a Surveyor's Compass for every place a quest hands one out for, to buy again
when one is lost. Using a compass is free (locator.json)."""

from tools.core.constants.paths import EA_CONFIG_DIR
from tools.features.economy.data import COMPASS_PLACES
from tools.features.progression import model as M
from tools.features.progression.chapters import ALL
from tools.integrations.equivalent_access import items, shops


def targets(chapters=ALL):
    """Every compass target of the book, in the order the book first hands it out."""
    seen = []
    for chapter in chapters:
        for quest in chapter.quests():
            for reward in quest.rewards:
                if isinstance(reward, M.Compass) and reward.target not in seen:
                    seen.append(reward.target)
    return seen


def place(target):
    """(name, price) of a compass target; a target the table does not know is a mistake that stops the build."""
    return COMPASS_PLACES[target]


def build(chapters=ALL):
    entries = [
        shops.locator_entry(
            entry_id=target.replace('#', 'tag_').replace(':', '__'),
            category='places',
            name=place(target)[0],
            note='Compass',
            price=place(target)[1],
            stack=items.shop_stack(items.surveyor_compass(target)),
        )
        for target in targets(chapters)
    ]
    return shops.shop(
        shop_id='locator',
        title='Places',
        icon='minecraft:compass',
        order=30,
        categories=[shops.category('places', 'Places', 'minecraft:compass')],
        entries=entries,
    )


def main():
    shop = build()
    shops.write_shop(EA_CONFIG_DIR, shop)
    print('%d compasses' % len(shop['entries']))


if __name__ == '__main__':
    main()
