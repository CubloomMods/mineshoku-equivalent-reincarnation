"""Writes pack/overrides/config/equivalent_access/shops/locator.json: a Surveyor's Compass for every place a quest hands one out for, to buy again
when one is lost. (Using a compass costs EMC on top, see locator.json.)"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from economy.data import COMPASS_PRICE_EMC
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


def display_name(target):
    name = target.split(':', 1)[-1].replace('_', ' ').title()
    return 'Any ' + name if target.startswith('#') else name


def build(chapters=ALL, price=COMPASS_PRICE_EMC):
    entries = [{'id': target.replace('#', 'tag_').replace(':', '__'), 'category': 'places', 'name': display_name(target), 'note': 'Compass',
                'limit': 0, 'price': price,
                'details': ['Points at the nearest one when you right-click it.', 'Each use costs EMC.'],
                'stack': {'id': 'equivalent_access:surveyor_compass', 'count': 1, 'components': {'equivalent_access:locate': target}}}
               for target in targets(chapters)]
    return {'id': 'locator', 'title': 'Places', 'icon': 'minecraft:compass', 'order': 30,
            'categories': [{'id': 'places', 'name': 'Places', 'icon': 'minecraft:compass'}], 'entries': entries}


def main():
    shop = build()
    out = EA_CONFIG_DIR / 'shops'
    out.mkdir(parents=True, exist_ok=True)
    (out / 'locator.json').write_text(json.dumps(shop, indent=1), encoding='utf-8', newline='\n')
    print('%d compasses' % len(shop['entries']))


if __name__ == '__main__':
    main()
