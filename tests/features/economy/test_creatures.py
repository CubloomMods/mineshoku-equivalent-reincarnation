import unittest

from tools.core.constants.paths import DATA
from tools.features.economy.creatures import CREATURES, GREAT, SUMMONABLE


class CreaturesTests(unittest.TestCase):
    """Class Creatures behaves correctly"""

    def test_every_summonable_creature_exists(self) -> None:
        entities = set((DATA / 'entity_ids.txt').read_text(encoding='utf-8').split())
        self.assertEqual(sorted(set(SUMMONABLE) - entities), [])

    def test_no_person_of_the_story_can_be_summoned(self) -> None:
        for name in ('orsted', 'ghislaine', 'kishirika'):
            self.assertNotIn('mushoku_tensei:' + name, SUMMONABLE)

    def test_only_the_great_are_bosses_and_every_creature_pays_for_hunting(self) -> None:
        bosses = {creature.id for creature in CREATURES if creature.boss}
        self.assertEqual(bosses, {'mushoku_tensei:' + name for name in GREAT})
        self.assertTrue(all(len(creature.milestones) == 2 for creature in CREATURES))
        self.assertEqual(len(CREATURES), 22)


if __name__ == '__main__':
    unittest.main()
