import json
import unittest

from packwright.integrations.mushoku_tensei import commands

from tools.core.constants.paths import DATA
from tools.features.economy.ladder import RANKS
from tools.features.shops.make_library import library_builder

SPELLS = json.loads((DATA / 'spells.json').read_text(encoding='utf-8'))
NAMES = json.loads((DATA / 'spell_names.json').read_text(encoding='utf-8'))
SHOP = library_builder(SPELLS, NAMES).build()
STUDY_ROWS = {e['id']: e for e in SHOP['entries'] if e['id'].startswith('study_')}
RANK_BY_NAME = {r.name: r for r in RANKS}


def minimum(entry: dict, fact: str) -> object:
    """The minimum a row asks of one player value."""
    return [r['min'] for r in entry['requires'] if r.get('fact') == fact and 'min' in r]


class StudyTests(unittest.TestCase):
    """Class Study behaves correctly"""

    def test_a_study_row_sets_the_schools_knowledge_to_the_rank_threshold(self) -> None:
        for entry in STUDY_ROWS.values():
            _, school, rank = entry['id'].split('_', 2)
            self.assertEqual(
                entry['commands'],
                [commands.set_knowledge(school, RANK_BY_NAME[rank].knowledge)],
                entry['id'],
            )

    def test_it_charges_for_what_is_missing_up_to_that_threshold_at_that_ranks_rate(self) -> None:
        for entry in STUDY_ROWS.values():
            _, school, rank = entry['id'].split('_', 2)
            self.assertEqual(
                entry['price'],
                {
                    'perMissing': RANK_BY_NAME[rank].per_knowledge,
                    'fact': school + '_knowledge',
                    'target': RANK_BY_NAME[rank].knowledge,
                },
                entry['id'],
            )

    def test_it_is_open_only_between_the_previous_threshold_and_this_one(self) -> None:
        for entry in STUDY_ROWS.values():
            _, school, rank = entry['id'].split('_', 2)
            r = RANK_BY_NAME[rank]
            self.assertEqual(
                minimum(entry, school + '_knowledge'),
                [r.previous_knowledge] if r.previous_knowledge else [],
                entry['id'],
            )
            (below,) = [
                c['below'] for c in entry['requires'] if c.get('fact') == school + '_knowledge' and 'below' in c
            ]
            self.assertEqual(below, r.knowledge)

    def test_it_needs_the_proficiency_of_the_rank_it_opens(self) -> None:
        for entry in STUDY_ROWS.values():
            _, school, rank = entry['id'].split('_', 2)
            r = RANK_BY_NAME[rank]
            self.assertEqual(
                minimum(entry, school + '_proficiency'), [r.proficiency] if r.proficiency else [], entry['id']
            )

    def test_it_never_sells_the_same_study_twice_and_checks_the_result(self) -> None:
        for entry in STUDY_ROWS.values():
            self.assertEqual(entry['limit'], 0)
            _, school, rank = entry['id'].split('_', 2)
            self.assertEqual(
                [(v['fact'], v['min']) for v in entry['verify']],
                [(school + '_knowledge', RANK_BY_NAME[rank].knowledge)],
            )

    def test_a_study_row_never_hands_out_a_spell(self) -> None:
        for entry in STUDY_ROWS.values():
            self.assertNotIn('spell', ' '.join(entry['commands']))


if __name__ == '__main__':
    unittest.main()
