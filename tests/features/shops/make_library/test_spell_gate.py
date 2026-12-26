import unittest

from packwright.integrations.mushoku_tensei.constants import MANALESS_ORIGIN
from packwright.integrations.mushoku_tensei.native_rules import NATIVE_RANKS

from tests.features.shops.make_library.fixtures import (
    RANK,
    RANK_BY_NAME,
    SCHOOL,
    SHOP,
    SPELL_ROWS,
    SPELLS,
    conditions,
    minimum,
)


# A spell can only be bought when it can be cast and found in the Magic screen: Mineshoku's proficiency and the larger Knowledge.
class SpellGateTests(unittest.TestCase):
    """Class SpellGate behaves correctly"""

    def test_the_knowledge_asked_is_enough_to_learn_the_spell_and_to_open_its_tab(self) -> None:
        native = {n.name: n for n in NATIVE_RANKS}
        for sid, entry in SPELL_ROWS.items():
            schools = [SCHOOL[sid]] + [s['secondary'] for s in SPELLS if s['id'].endswith(':' + sid) and s['secondary']]
            for school in schools:
                (asked,) = minimum(entry, school + '_knowledge')
                self.assertGreaterEqual(asked, native[RANK[sid]].learn_knowledge, sid)
                self.assertGreaterEqual(asked, native[RANK[sid]].tab_knowledge, sid)

    def test_the_proficiency_asked_is_what_mineshoku_needs_to_cast_the_rank(self) -> None:
        for sid, entry in SPELL_ROWS.items():
            rank = RANK_BY_NAME[RANK[sid]]
            asked = minimum(entry, SCHOOL[sid] + '_proficiency')
            self.assertEqual(asked, [rank.proficiency] if rank.proficiency else [], sid)

    def test_a_melded_spell_needs_both_schools_in_proficiency_and_knowledge(self) -> None:
        facts = {r['fact'] for r in conditions(SPELL_ROWS['lightning'], 'fact')}
        self.assertEqual(
            facts, {'origin', 'water_proficiency', 'water_knowledge', 'wind_proficiency', 'wind_knowledge'}
        )

    def test_no_spell_asks_for_earlier_spells(self) -> None:
        for sid, entry in SPELL_ROWS.items():
            self.assertEqual(conditions(entry, 'known'), [], sid)

    def test_elementary_asks_for_knowledge_but_not_proficiency(self) -> None:
        for sid, entry in SPELL_ROWS.items():
            if RANK[sid] == 'elementary':
                self.assertEqual(minimum(entry, SCHOOL[sid] + '_proficiency'), [], sid)
                self.assertEqual(minimum(entry, SCHOOL[sid] + '_knowledge'), [10], sid)

    def test_a_spell_already_known_is_refused_not_charged(self) -> None:
        for sid, entry in SPELL_ROWS.items():
            (lack,) = conditions(entry, 'lacks')
            self.assertEqual(lack['value'], 'mushoku_tensei:' + sid)

    def test_the_manaless_origin_cannot_buy_anything(self) -> None:
        for entry in SHOP['entries']:
            self.assertEqual(
                entry['requires'][0],
                {
                    'fact': 'origin',
                    'below': MANALESS_ORIGIN,
                    'label': 'Your origin cannot use magic',
                    'short': 'No mana',
                },
            )
