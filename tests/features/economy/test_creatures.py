import unittest

from tools.core.constants.paths import DATA
from tools.features.economy.creatures import SUMMONABLE


class CreaturesTests(unittest.TestCase):
    """Class Creatures behaves correctly"""

    def test_every_summonable_creature_exists(self) -> None:
        entities = set((DATA / 'entity_ids.txt').read_text(encoding='utf-8').split())
        self.assertEqual(sorted(set(SUMMONABLE) - entities), [])

    def test_no_person_of_the_story_can_be_summoned(self) -> None:
        for name in ('orsted', 'ghislaine', 'kishirika'):
            self.assertNotIn('mushoku_tensei:' + name, SUMMONABLE)


if __name__ == '__main__':
    unittest.main()
