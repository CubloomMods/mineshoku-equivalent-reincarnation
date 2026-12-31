import unittest

from packwright.integrations.equivalent_access.rewards import Compass

from tests.fake_chapter import M
from tools.core.constants.places import SWORD_GOD_DOJO
from tools.features.places.make_locator import targets
from tools.features.progression.chapters import ALL
from tools.features.progression.chapters.swordsman import SwordsmanChapter
from tools.features.progression.registry import load_registry


class SwordGodDojoQuestTests(unittest.TestCase):
    """Class SwordGodDojoQuest behaves correctly"""

    QUESTS = {q.key: q for q in SwordsmanChapter().quests()}

    def test_the_school_is_a_known_structure_and_a_quest_asks_for_it(self) -> None:
        self.assertIn(SWORD_GOD_DOJO, load_registry().structures)
        quest = self.QUESTS['hall']
        self.assertEqual([t.structure for t in quest.tasks if isinstance(t, M.Structure)], [SWORD_GOD_DOJO])

    def test_the_way_arrives_before_the_place(self) -> None:
        before = self.QUESTS[self.QUESTS['hall'].deps[0]]
        self.assertEqual([r.target for r in before.rewards if isinstance(r, Compass)], [SWORD_GOD_DOJO])

    def test_the_quest_names_the_teacher_and_what_she_wants(self) -> None:
        text = ' '.join(self.QUESTS['hall'].desc)
        for word in ('Ghislaine', 'Battle Aura', 'sword', 'ingots', 'Intermediate'):
            self.assertIn(word, text)

    def test_the_styles_quest_no_longer_says_nobody_has_to_find_a_teacher(self) -> None:
        self.assertNotIn('nobody has to find one', ' '.join(self.QUESTS['styles'].desc))

    def test_the_school_can_be_bought_a_compass_for(self) -> None:
        self.assertIn(SWORD_GOD_DOJO, targets(ALL))


if __name__ == '__main__':
    unittest.main()
