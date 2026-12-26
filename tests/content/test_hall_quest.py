import unittest

from packwright.integrations.equivalent_access.rewards import Compass

from tests.fake_chapter import M
from tools.core.constants.places import HALL
from tools.features.places.make_locator import targets
from tools.features.progression.chapters import ALL
from tools.features.progression.chapters.swordsman import SwordsmanChapter
from tools.features.progression.registry import load_registry


class HallQuestTests(unittest.TestCase):
    """Class HallQuest behaves correctly"""

    QUESTS = {q.key: q for q in SwordsmanChapter().quests()}

    def test_the_hall_is_a_known_structure_and_a_quest_asks_for_it(self) -> None:
        self.assertIn(HALL, load_registry().structures)
        quest = self.QUESTS['hall']
        self.assertEqual([t.structure for t in quest.tasks if isinstance(t, M.Structure)], [HALL])

    def test_the_way_arrives_before_the_place(self) -> None:
        before = self.QUESTS[self.QUESTS['hall'].deps[0]]
        self.assertEqual([r.target for r in before.rewards if isinstance(r, Compass)], [HALL])

    def test_the_quest_names_the_teacher_and_what_she_wants(self) -> None:
        text = ' '.join(self.QUESTS['hall'].desc)
        for word in ('Ghislaine', 'Battle Aura', 'sword', 'ingots', 'Intermediate'):
            self.assertIn(word, text)

    def test_the_styles_quest_no_longer_says_nobody_has_to_find_a_teacher(self) -> None:
        self.assertNotIn('nobody has to find one', ' '.join(self.QUESTS['styles'].desc))

    def test_the_hall_can_be_bought_a_compass_for(self) -> None:
        self.assertIn(HALL, targets(ALL))


if __name__ == '__main__':
    unittest.main()
