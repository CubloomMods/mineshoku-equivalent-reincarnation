import unittest

from packwright.integrations.mushoku_tensei.library_conditions import SHORT_SCHOOL

from tests.features.shops.make_library.fixtures import ROW_CHARS, SHOP, SPELL_ROWS, SPELLS


# The row beside the buy button fits about sixteen characters, so every reason has a brief form and the note is short.
class NarrowRowTests(unittest.TestCase):
    """Class NarrowRow behaves correctly"""

    def brief(self, r: object) -> object:
        """The short text a row shows for one requirement."""
        return r['short'] + (' %d' % r['min'] if 'min' in r else '')

    def test_every_brief_reason_fits(self) -> None:
        for entry in SHOP['entries']:
            for r in entry['requires']:
                if 'fact' in r:
                    self.assertLessEqual(len(self.brief(r)), ROW_CHARS, '%s: %s' % (entry['id'], self.brief(r)))

    def test_proficiency_and_knowledge_read_differently_in_brief(self) -> None:
        row = SPELL_ROWS['water_cannon']
        briefs = [self.brief(r) for r in row['requires'] if 'min' in r]
        self.assertEqual(briefs, ['Water prof 25', 'Water know 40'])

    def test_notes_are_short(self) -> None:
        for entry in SHOP['entries']:
            self.assertLessEqual(len(entry['note']), ROW_CHARS, entry['id'])

    def test_long_school_names_are_shortened(self) -> None:
        self.assertEqual(SHORT_SCHOOL['summoning'], 'Summon')

    def test_the_mana_cost_is_in_the_tooltip(self) -> None:
        mana = {s['id'].split(':')[1]: s['mana'] for s in SPELLS}
        for sid, entry in SPELL_ROWS.items():
            self.assertEqual(entry['details'], ['Mana cost: %g' % mana[sid]], sid)
