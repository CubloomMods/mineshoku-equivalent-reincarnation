"""Writes pack/overrides/config/equivalent_access/shops/locator.json: a Surveyor's Compass for every place a quest hands one out for, to buy again
when one is lost. Using a compass is free (locator.json)."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from economy.data import COMPASS_PLACES
from quests import model as M
from quests.chapters import ALL
from repo import EA_CONFIG_DIR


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
        {
            'id': target.replace('#', 'tag_').replace(':', '__'),
            'category': 'places',
            'name': place(target)[0],
            'note': 'Compass',
            'limit': 0,
            'price': place(target)[1],
            'details': [],
            'stack': {
                'id': 'equivalent_access:surveyor_compass',
                'count': 1,
                'components': {'equivalent_access:locate': target},
            },
        }
        for target in targets(chapters)
    ]
    return {
        'id': 'locator',
        'title': 'Places',
        'icon': 'minecraft:compass',
        'order': 30,
        'categories': [{'id': 'places', 'name': 'Places', 'icon': 'minecraft:compass'}],
        'entries': entries,
    }


def main():
    shop = build()
    out = EA_CONFIG_DIR / 'shops'
    out.mkdir(parents=True, exist_ok=True)
    (out / 'locator.json').write_text(json.dumps(shop, indent=1), encoding='utf-8', newline='\n')
    print('%d compasses' % len(shop['entries']))


if __name__ == '__main__':
    main()
