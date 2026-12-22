"""Writes pack/overrides/config/equivalent_access/shops/training.json: Summoning Sigils for practice, sold as often as you like.

A sigil is sold only to a player who has defeated that creature before. What it summons keeps its normal loot, magic stones
included, so its price is a little above what it is expected to drop (economy/training.py, economy/drops.py).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import json

from economy.data import SUMMON_CODE_DROP_KEEP, SUMMONABLE, TRAINING_CATEGORIES, TRAINING_UNLOCK_KILLS
from economy.drops import code_drop_chances
from economy.emc_values import EmcValues
from economy.training import TrainingPrices
from quests.chapters import ALL
from repo import DATA, EA_CONFIG_DIR


def display_name(creature):
    return creature.replace('_', ' ').title()


def item_name(item):
    name = item.split(':', 1)[1]
    if name.startswith('dragon_scale_'):
        kind = name[len('dragon_scale_'):]
        return kind.replace('_', ' ').title() + (' Dragon Scale' if kind in ('red', 'blue', 'earth') else ' Scale')
    return name.replace('_', ' ').title()


def compact(emc):
    """100,000 -> '100k', 1,500,000 -> '1.5M', 2,018,000 -> '2M', 7,181 -> '7,181'."""
    if emc >= 1_000_000:
        return ('%.1f' % (emc / 1_000_000)).rstrip('0').rstrip('.') + 'M'
    return '{:,.0f}k'.format(emc / 1000) if emc >= 10_000 else '{:,}'.format(emc)


def drop_lines(creature, entry, emc, keep=SUMMON_CODE_DROP_KEEP):
    """Tooltip lines that say what a summoned creature may drop beyond its usual loot, and how often (at most), in plain words."""
    lines = []
    for item, chance in sorted(code_drop_chances(creature, entry).items(), key=lambda kv: -emc.of(kv[0])):
        percent = max(1, round(chance * keep * 100))
        lines.append('%s (%s EMC): up to %d%% of the time' % (item_name(item), compact(emc.of(item)), percent))
    return lines


def build(chapters=ALL, categories=TRAINING_CATEGORIES, summonable=SUMMONABLE, loot=None, emc=None, ranks=None):
    loot = json.loads((DATA / 'mob_loot.json').read_text(encoding='utf-8')) if loot is None else loot
    emc = EmcValues.load() if emc is None else emc
    ranks = json.loads((DATA / 'mob_ranks.json').read_text(encoding='utf-8')) if ranks is None else ranks
    prices = TrainingPrices(chapters, loot=loot, emc=emc, ranks=ranks)
    entries = []
    for category, _, _, creatures in categories:
        for creature in creatures:
            entry = {'id': creature, 'category': category, 'name': display_name(creature), 'note': 'Sigil', 'limit': 0,
                     'price': prices.price(creature),
                     'unlock': {'stat': 'killed:mushoku_tensei:' + creature, 'value': TRAINING_UNLOCK_KILLS},
                     'details': ['Summons one next to you.', 'It drops its usual loot.'] + drop_lines(creature, ranks.get('mushoku_tensei:' + creature), emc)
                     + ['Worth about %s EMC a kill on average.' % compact(int(prices.expected_loot(creature))),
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
