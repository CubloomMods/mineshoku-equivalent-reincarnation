import json
import unittest

from tools.core.constants.paths import DATA
from tools.features.economy.magic import SCHOOLS, UNSOLD
from tools.features.economy.schools import schools
from tools.features.economy.values import TOME_VALUES


class SchoolsTests(unittest.TestCase):
    """Class Schools behaves correctly"""

    FILES = schools()

    def test_there_is_a_file_for_each_magic_school_and_dropped_school(self) -> None:
        wanted = [school + '.json' for school, _, _, _ in SCHOOLS] + ['blade.json', 'sea.json', 'wild.json']
        self.assertEqual(sorted(self.FILES), sorted(wanted))
        self.assertEqual(self.FILES['sea.json'], {'remove': True})

    def test_every_sold_spell_is_taught_once_at_its_tome_value(self) -> None:
        spells = json.loads((DATA / 'spells.json').read_text(encoding='utf-8'))
        wanted = {spell['id']: TOME_VALUES[spell['rank']] for spell in spells if not UNSOLD.match(spell['id'])}
        taught = [
            (skill['verify'][0]['of'][0], skill['price'])
            for school, _, _, _ in SCHOOLS
            for rank in self.FILES[school + '.json']['ranks']
            for skill in rank['skills']
        ]
        self.assertEqual(sorted(taught), sorted(wanted.items()))

    def test_every_school_has_all_seven_ranks(self) -> None:
        for school, name, _, _ in SCHOOLS:
            content = self.FILES[school + '.json']
            self.assertEqual((content['name'], len(content['ranks'])), (name, 7))


if __name__ == '__main__':
    unittest.main()
