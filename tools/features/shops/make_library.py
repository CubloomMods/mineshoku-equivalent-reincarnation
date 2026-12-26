"""Writes pack/overrides/config/equivalent_access/shops/library.json: Study rows and every Mineshoku spell, taught directly when bought.

Inputs : data/spells.json (dumped from the game's spell registry), data/spell_names.json (Mineshoku's English lang)
Numbers: tools/features/economy/ladder.py (ranks: proficiency, Knowledge, prices), built from packwright/integrations/mushoku_tensei/native_rules.py and tools/features/economy/data.py

A spell of rank R can be bought when, in its school (and in its second school if it is melded),
  - proficiency has reached what Mineshoku demands to cast rank R (earned by casting),
  - Knowledge has reached what Mineshoku demands to learn it and to open its Magic tab (the larger of the two; bought with Study or found in treatises),
  - the player is not of the manaless origin and does not know the spell already.
Nothing else is asked: casting lower-rank spells already earns proficiency more slowly, and Knowledge already asks for study.
Buying runs `mushoku spell give`, so the player gets the skill, not a consumable. Study rows come from library/study.py.
"""

import json
from collections.abc import Iterable, Sequence

from packwright.integrations.equivalent_access import conditions, shops
from packwright.integrations.mushoku_tensei import commands, items
from packwright.integrations.mushoku_tensei.native_rules import FactIds

from tools.core.constants.paths import DATA, EA_CONFIG_DIR
from tools.features.economy.ladder import RANKS
from tools.features.shops.gates import Conditions
from tools.features.shops.study import StudyBuilder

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


class LibraryBuilder:
    """Builds the Library shop from the spell dump."""

    def __init__(
        self,
        spells: Iterable,
        names: dict[str, str],
        ranks: Sequence = RANKS,
        schools: Sequence[tuple[str, str, str]] = SCHOOLS,
    ) -> None:
        self.spells, self.names, self.ranks, self.schools = spells, names, ranks, schools
        self.rank_index = {r.name: i for i, r in enumerate(ranks)}
        self.conditions = Conditions({sid: label for sid, label, _ in schools})
        self.study = StudyBuilder(ranks, schools)

    def spell_name(self, spell: dict) -> str:
        """The English name of a spell."""
        return self.names.get(
            'spell.' + spell['id'].replace(':', '.'), spell['id'].split(':')[1].replace('_', ' ').title()
        )

    def requirements(self, spell: dict) -> list:
        """What a player needs before buying a spell."""
        rank = self.ranks[self.rank_index[spell['rank']]]
        out = [self.conditions.can_cast()]
        for school in (spell['school'], spell.get('secondary') or None):
            if not school:
                continue
            if rank.proficiency:
                out.append(self.conditions.proficiency(school, rank.proficiency))
            out.append(self.conditions.knowledge(school, rank.knowledge))
        out.append(conditions.lacks(FactIds.SPELLS, spell['id'], 'Already learned'))
        return out

    def entry(self, spell: dict) -> dict:
        """The shop row of one spell."""
        rank = self.ranks[self.rank_index[spell['rank']]]
        return shops.library_entry(
            entry_id=spell['id'].split(':')[1],
            category=spell['school'],
            name=self.spell_name(spell),
            note=spell['rank'].title(),
            details=['Mana cost: %g' % spell['mana']],
            price=rank.spell_price,
            stack=items.spell_tome(spell['id']),
            commands=[commands.PLAYER + commands.give_spell(spell['id'])],
            requires=self.requirements(spell),
        )

    def rows(self, school: str) -> list:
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

    def facts(self) -> dict:
        """The saved-data paths the rows read."""
        ids = [FactIds.SPELLS, FactIds.ORIGIN]
        for sid, _, _ in self.schools:
            ids += [FactIds.knowledge(sid), FactIds.proficiency(sid)]
        return FactIds.declare(ids)

    def build(self) -> dict:
        """The whole Library shop."""
        entries = []
        for school, _, _ in self.schools:
            entries += self.rows(school)
        return shops.shop(
            shop_id='library',
            title='Library',
            icon='mushoku_tensei:spell_tome',
            order=20,
            facts=self.facts(),
            categories=[shops.category(s, label, i) for s, label, i in self.schools],
            entries=entries,
        )


def main() -> None:
    spells = json.loads((DATA / 'spells.json').read_text(encoding='utf-8'))
    names = json.loads((DATA / 'spell_names.json').read_text(encoding='utf-8'))
    shop = LibraryBuilder(spells, names).build()
    shops.write_shop(EA_CONFIG_DIR, shop)
    print('%d rows (%d spells) in %d schools' % (len(shop['entries']), len(spells), len(shop['categories'])))


if __name__ == '__main__':
    main()
