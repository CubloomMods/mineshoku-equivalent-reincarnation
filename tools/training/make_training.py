"""Writes pack/overrides/config/equivalent_access/shops/training.json: Summoning Sigils for practice, sold as often as you like.

A sigil is sold only to a player who has defeated that creature before. What it summons keeps its normal loot (weak creatures drop magic stones
far less often, summon.json `lootCuts`), so its price is a little above what it is expected to drop (economy/training.py).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import json

from economy.data import SUMMONABLE, TRAINING_CATEGORIES, TRAINING_UNLOCK_KILLS
from economy.emc_values import EmcValues
from economy.training import TrainingPrices
from quests.chapters import ALL
from repo import DATA, EA_CONFIG_DIR


def display_name(creature):
    return creature.replace('_', ' ').title()


def build(chapters=ALL, categories=TRAINING_CATEGORIES, summonable=SUMMONABLE, loot=None, emc=None):
    loot = json.loads((DATA / 'mob_loot.json').read_text(encoding='utf-8')) if loot is None else loot
    emc = EmcValues.load() if emc is None else emc
    prices = TrainingPrices(chapters, loot=loot, emc=emc, tab_of={c: tab for tab, _, _, creatures in categories for c in creatures})
    entries = []
    for category, _, _, creatures in categories:
        for creature in creatures:
            entry = {'id': creature, 'category': category, 'name': display_name(creature), 'note': 'Sigil', 'limit': 0,
                     'price': prices.price(creature),
                     'unlock': {'stat': 'killed:mushoku_tensei:' + creature, 'value': TRAINING_UNLOCK_KILLS},
                     'details': ['Summons one next to you.', 'It drops its usual loot.' if category != 'beasts' else 'It drops its usual loot, with far fewer magic stones.',
                                 'Sold once you have defeated one yourself.'],
                     'stack': {'id': 'equivalent_access:summon_sigil', 'count': 1,
                               'components': {'equivalent_access:summon': 'mushoku_tensei:' + creature}}}
            if prices.bounty(creature):
                entry['details'].append('A quest pays a bounty for the kill, so it costs more.')
            entries.append(entry)
    return {'id': 'training', 'title': 'Training', 'icon': 'minecraft:iron_sword', 'order': 25,
            'categories': [{'id': c, 'name': n, 'icon': i} for c, n, i, _ in categories], 'entries': entries}


def main():
    shop = build()
    out = EA_CONFIG_DIR / 'shops'
    out.mkdir(parents=True, exist_ok=True)
    (out / 'training.json').write_text(json.dumps(shop, indent=1), encoding='utf-8', newline='\n')
    print('%d sigils in %d tabs' % (len(shop['entries']), len(shop['categories'])))


if __name__ == '__main__':
    main()
