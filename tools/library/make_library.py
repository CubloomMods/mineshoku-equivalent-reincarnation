"""Writes pack/overrides/config/equivalent_access/shops/library.json: every Mineshoku spell tome and treatise, priced by rank.

Inputs : tools/data/spells.json (dumped from the game's spell registry), tools/data/spell_names.json (Mineshoku's English lang)
Prices : PRICE_BY_RANK / TREATISE_PRICE (EMC). Sized against a simulated efficient player: Elementary around hour 2,
         Intermediate ~7 h, Advanced ~20 h, Saint ~45 h, King ~90 h, Emperor ~200 h, God beyond 300 h.
Unlocks: a shop entry unlocks when the player's income (EMC/min) reaches UNLOCK_INCOME for its rank, so early players
         only see what suits their stage.  Mineshoku still demands the Knowledge to LEARN a tome, so buying never skips study.
"""
import json, os

RANKS = ['elementary', 'intermediate', 'advanced', 'saint', 'king', 'emperor', 'god']
PRICE_BY_RANK = [15_000, 150_000, 1_500_000, 15_000_000, 150_000_000, 1_500_000_000, 15_000_000_000]
UNLOCK_INCOME = [0, 100, 1_000, 10_000, 100_000, 1_000_000, 5_000_000]
TREATISE_PRICE = [5_000, 25_000, 250_000, 2_500_000, 25_000_000]            # tiers 1..5
TREATISE_GAIN = [10, 40, 120, 250, 500]                                       # Progression.TREATISE_KNOWLEDGE
TREATISE_NEEDS = [0, 5, 25, 100, 250]                                         # Progression.TREATISE_PREREQUISITE
SCHOOLS = [('water', 'Water', 'minecraft:water_bucket'), ('fire', 'Fire', 'minecraft:blaze_powder'),
           ('earth', 'Earth', 'minecraft:dirt'), ('wind', 'Wind', 'minecraft:feather'),
           ('healing', 'Healing', 'minecraft:golden_apple'), ('detoxification', 'Detox', 'minecraft:milk_bucket'),
           ('barrier', 'Barrier', 'minecraft:shield'), ('summoning', 'Summoning', 'minecraft:ender_pearl'),
           ('unique', 'Unique', 'minecraft:nether_star')]

spells = json.load(open('tools/data/spells.json', encoding='utf-8'))
names = json.load(open('tools/data/spell_names.json', encoding='utf-8'))


def spell_name(sid):
    return names.get('spell.' + sid.replace(':', '.'), sid.split(':')[1].replace('_', ' ').title())


def unlock(rank_index):
    return {'stat': 'income', 'value': UNLOCK_INCOME[rank_index]} if UNLOCK_INCOME[rank_index] else None


entries = []
for sch, label, icon in SCHOOLS:
    rows = []
    for t in range(5):   # treatises sort just before the tomes of the rank their tier unlocks
        e = {'id': 'treatise_%s_%d' % (sch, t + 1), 'category': sch, 'name': '%s Treatise %d' % (label, t + 1),
             'note': '+%d knowledge' % TREATISE_GAIN[t], 'price': TREATISE_PRICE[t],
             'stack': {'id': 'mushoku_tensei:treatise', 'count': 1,
                       'components': {'mushoku_tensei:school': sch, 'mushoku_tensei:tier': t + 1}}}
        if unlock(t): e['unlock'] = unlock(t)
        rows.append((t, 0, e['name'], e))
    for sp in spells:
        if sp['school'] != sch:
            continue
        ri = RANKS.index(sp['rank'])
        e = {'id': sp['id'].split(':')[1], 'category': sch, 'name': spell_name(sp['id']),
             'note': sp['rank'].title(), 'price': PRICE_BY_RANK[ri],
             'stack': {'id': 'mushoku_tensei:spell_tome', 'count': 1, 'components': {'mushoku_tensei:spell': sp['id']}}}
        if unlock(ri): e['unlock'] = unlock(ri)
        rows.append((ri, 1, e['name'], e))
    rows.sort(key=lambda r: (r[0], r[1], r[2]))
    entries += [r[3] for r in rows]

shop = {'id': 'library', 'title': 'Library', 'icon': 'mushoku_tensei:spell_tome', 'order': 20,
        'categories': [{'id': s, 'name': l, 'icon': i} for s, l, i in SCHOOLS], 'entries': entries}
out = 'pack/overrides/config/equivalent_access/shops'
os.makedirs(out, exist_ok=True)
json.dump(shop, open(out + '/library.json', 'w', encoding='utf-8', newline='\n'), indent=1)
print(len(entries), 'entries (%d tomes, %d treatises) in %d schools' % (len(spells), 5 * len(SCHOOLS), len(SCHOOLS)))
