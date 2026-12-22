"""Writes pack/overrides/config/equivalent_access/shops/library.json: every Mineshoku spell, taught directly when bought.

Inputs : tools/data/spells.json (dumped from the game's spell registry), tools/data/spell_names.json (Mineshoku's English lang)
Numbers: tools/economy/data.py (SPELL_RANKS prices and proficiency thresholds, PREREQUISITE_SPELLS)

The shop is a skill tree built from Mineshoku's own rules. To buy a spell of rank R in a school you need
  - the school proficiency Mineshoku demands for that rank (earned by casting; a melded spell needs it in both schools),
  - at least PREREQUISITE_SPELLS known spells (or all there are) of the previous rank that exists in that school,
  - and not to know the spell already.
Buying runs `mushoku spell give`, so the player gets the skill, not a consumable. Treatises are not sold: proficiency is earned.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from economy.data import PREREQUISITE_SPELLS, SPELL_RANKS
from repo import DATA, EA_CONFIG_DIR

MAGIC_DATA = 'neoforge:attachments."mushoku_tensei:magic"'
SCHOOLS = [('water', 'Water', 'minecraft:water_bucket'), ('fire', 'Fire', 'minecraft:blaze_powder'),
           ('earth', 'Earth', 'minecraft:dirt'), ('wind', 'Wind', 'minecraft:feather'),
           ('healing', 'Healing', 'minecraft:golden_apple'), ('detoxification', 'Detox', 'minecraft:milk_bucket'),
           ('barrier', 'Barrier', 'minecraft:shield'), ('summoning', 'Summoning', 'minecraft:ender_pearl'),
           ('unique', 'Unique', 'minecraft:nether_star')]
# Rank names as they appear on the narrow row beside the buy button (about sixteen characters fit).
RANK_ABBREVIATIONS = {'elementary': 'Elem.', 'intermediate': 'Inter.', 'advanced': 'Adv.', 'emperor': 'Emp.'}
TEACH_COMMAND = 'execute as %player% run mushoku spell give {spell}'
KNOWN_SPELLS_FACT = 'spells'


class LibraryBuilder:
    def __init__(self, spells, names, ranks=SPELL_RANKS, prerequisite_count=PREREQUISITE_SPELLS, schools=SCHOOLS):
        self.spells, self.names, self.ranks = spells, names, ranks
        self.prerequisite_count, self.schools = prerequisite_count, schools
        self.rank_index = {r.name: i for i, r in enumerate(ranks)}
        self.label = {sid: label for sid, label, _ in schools}

    def spell_name(self, spell):
        return self.names.get('spell.' + spell['id'].replace(':', '.'), spell['id'].split(':')[1].replace('_', ' ').title())

    def in_school(self, school, rank_index):
        return [s for s in self.spells if s['school'] == school and self.rank_index[s['rank']] == rank_index]

    def previous_rank_spells(self, school, rank_index):
        """The spells of the highest rank below `rank_index` that has any in this school (not every school has every rank)."""
        for below in range(rank_index - 1, -1, -1):
            found = self.in_school(school, below)
            if found:
                return found
        return []

    def requirements(self, spell):
        school, rank_index = spell['school'], self.rank_index[spell['rank']]
        rank = self.ranks[rank_index]
        out = []
        if rank.proficiency:
            for needed in (school, spell.get('secondary') or None):
                if needed:
                    out.append({'fact': needed, 'min': rank.proficiency, 'label': '%s proficiency' % self.label[needed],
                                'short': self.label[needed]})
        previous = self.previous_rank_spells(school, rank_index)
        if previous:
            previous_rank = self.ranks[self.rank_index[previous[0]['rank']]]
            count = min(self.prerequisite_count, len(previous))
            out.append({'known': KNOWN_SPELLS_FACT, 'count': count, 'of': [p['id'] for p in previous],
                        'label': '%s %s spells' % (previous_rank.name.title(), self.label[school]),
                        'short': 'Know %d %s' % (count, RANK_ABBREVIATIONS.get(previous_rank.name, previous_rank.name.title()))})
        out.append({'lacks': KNOWN_SPELLS_FACT, 'value': spell['id'], 'label': 'Already learned'})
        return out

    def entry(self, spell):
        rank = self.ranks[self.rank_index[spell['rank']]]
        return {'id': spell['id'].split(':')[1], 'category': spell['school'], 'name': self.spell_name(spell),
                'note': spell['rank'].title(), 'details': ['Mana cost: %g' % spell['mana']], 'price': rank.price, 'limit': 1,
                'stack': {'id': 'mushoku_tensei:spell_tome', 'count': 1, 'components': {'mushoku_tensei:spell': spell['id']}},
                'commands': [TEACH_COMMAND.format(spell=spell['id'])],
                'requires': self.requirements(spell)}

    def facts(self):
        facts = {sid: '%s.proficiency.%s' % (MAGIC_DATA, sid) for sid, _, _ in self.schools}
        facts[KNOWN_SPELLS_FACT] = '%s.spells' % MAGIC_DATA
        return facts

    def build(self):
        entries = []
        for school, _, _ in self.schools:
            rows = [s for s in self.spells if s['school'] == school]
            rows.sort(key=lambda s: (self.rank_index[s['rank']], self.spell_name(s)))
            entries += [self.entry(s) for s in rows]
        return {'id': 'library', 'title': 'Library', 'icon': 'mushoku_tensei:spell_tome', 'order': 20, 'facts': self.facts(),
                'categories': [{'id': s, 'name': l, 'icon': i} for s, l, i in self.schools], 'entries': entries}


def main():
    spells = json.loads((DATA / 'spells.json').read_text(encoding='utf-8'))
    names = json.loads((DATA / 'spell_names.json').read_text(encoding='utf-8'))
    shop = LibraryBuilder(spells, names).build()
    out = EA_CONFIG_DIR / 'shops'
    out.mkdir(parents=True, exist_ok=True)
    (out / 'library.json').write_text(json.dumps(shop, indent=1), encoding='utf-8', newline='\n')
    print('%d spells in %d schools' % (len(shop['entries']), len(shop['categories'])))


if __name__ == '__main__':
    main()
