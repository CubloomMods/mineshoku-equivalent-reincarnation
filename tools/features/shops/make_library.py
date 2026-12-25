"""Writes pack/overrides/config/equivalent_access/shops/library.json: Study rows and every Mineshoku spell, taught directly when bought.

Inputs : data/spells.json (dumped from the game's spell registry), data/spell_names.json (Mineshoku's English lang)
Numbers: tools/features/economy/ladder.py (ranks: proficiency, Knowledge, prices), built from tools/integrations/mushoku_tensei/native_rules.py and tools/features/economy/data.py

A spell of rank R can be bought when, in its school (and in its second school if it is melded),
  - proficiency has reached what Mineshoku demands to cast rank R (earned by casting),
  - Knowledge has reached what Mineshoku demands to learn it and to open its Magic tab (the larger of the two; bought with Study or found in treatises),
  - the player is not of the manaless origin and does not know the spell already.
Nothing else is asked: casting lower-rank spells already earns proficiency more slowly, and Knowledge already asks for study.
Buying runs `mushoku spell give`, so the player gets the skill, not a consumable. Study rows come from library/study.py.
"""

import json

from tools.core.constants.paths import DATA, EA_CONFIG_DIR
from tools.features.economy.ladder import RANKS
from tools.features.shops.gates import Conditions
from tools.features.shops.study import StudyBuilder
from tools.integrations.mushoku_tensei.native_rules import FactIds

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
TEACH_COMMAND = 'execute as %player% run mushoku spell give {spell}'


class LibraryBuilder:
    def __init__(self, spells, names, ranks=RANKS, schools=SCHOOLS):
        self.spells, self.names, self.ranks, self.schools = spells, names, ranks, schools
        self.rank_index = {r.name: i for i, r in enumerate(ranks)}
        self.conditions = Conditions({sid: label for sid, label, _ in schools})
        self.study = StudyBuilder(ranks, schools)

    def spell_name(self, spell):
        return self.names.get(
            'spell.' + spell['id'].replace(':', '.'), spell['id'].split(':')[1].replace('_', ' ').title()
        )

    def requirements(self, spell):
        rank = self.ranks[self.rank_index[spell['rank']]]
        out = [self.conditions.can_cast()]
        for school in (spell['school'], spell.get('secondary') or None):
            if not school:
                continue
            if rank.proficiency:
                out.append(self.conditions.proficiency(school, rank.proficiency))
            out.append(self.conditions.knowledge(school, rank.knowledge))
        out.append({'lacks': FactIds.SPELLS, 'value': spell['id'], 'label': 'Already learned'})
        return out

    def entry(self, spell):
        rank = self.ranks[self.rank_index[spell['rank']]]
        return {
            'id': spell['id'].split(':')[1],
            'category': spell['school'],
            'name': self.spell_name(spell),
            'note': spell['rank'].title(),
            'details': ['Mana cost: %g' % spell['mana']],
            'price': rank.spell_price,
            'limit': 1,
            'stack': {
                'id': 'mushoku_tensei:spell_tome',
                'count': 1,
                'components': {'mushoku_tensei:spell': spell['id']},
            },
            'commands': [TEACH_COMMAND.format(spell=spell['id'])],
            'requires': self.requirements(spell),
        }

    def rows(self, school):
        """Study and spells of one school in the order a player meets them: each rank's Study, then that rank's spells."""
        spells = sorted(
            (s for s in self.spells if s['school'] == school),
            key=lambda s: (self.rank_index[s['rank']], self.spell_name(s)),
        )
        rows = []
        for index, _rank in enumerate(self.ranks):
            rows.append(self.study.entry(school, index))
            rows += [self.entry(s) for s in spells if self.rank_index[s['rank']] == index]
        return rows

    def facts(self):
        ids = [FactIds.SPELLS, FactIds.ORIGIN]
        for sid, _, _ in self.schools:
            ids += [FactIds.knowledge(sid), FactIds.proficiency(sid)]
        return FactIds.declare(ids)

    def build(self):
        entries = []
        for school, _, _ in self.schools:
            entries += self.rows(school)
        return {
            'id': 'library',
            'title': 'Library',
            'icon': 'mushoku_tensei:spell_tome',
            'order': 20,
            'facts': self.facts(),
            'categories': [{'id': s, 'name': label, 'icon': i} for s, label, i in self.schools],
            'entries': entries,
        }


def main():
    spells = json.loads((DATA / 'spells.json').read_text(encoding='utf-8'))
    names = json.loads((DATA / 'spell_names.json').read_text(encoding='utf-8'))
    shop = LibraryBuilder(spells, names).build()
    out = EA_CONFIG_DIR / 'shops'
    out.mkdir(parents=True, exist_ok=True)
    (out / 'library.json').write_text(json.dumps(shop, indent=1), encoding='utf-8', newline='\n')
    print('%d rows (%d spells) in %d schools' % (len(shop['entries']), len(spells), len(shop['categories'])))


if __name__ == '__main__':
    main()
