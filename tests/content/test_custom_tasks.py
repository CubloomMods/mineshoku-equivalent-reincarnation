import unittest

from packwright.integrations.ftbquests.snbt import task_snbt

from tests.support import M
from tools.features.progression.chapters import ALL


class CustomTaskTests(unittest.TestCase):
    """Class CustomTask behaves correctly"""

    def test_a_custom_task_takes_the_quests_title_and_icon_when_it_has_none(self) -> None:
        quest = M.Quest('q', 'The Title', 'minecraft:stone', 0, 0, tasks=[M.Custom()])
        task = quest.tasks[0].for_quest(quest)
        self.assertEqual((task.goal, task.icon), ('The Title', 'minecraft:stone'))

    def test_its_own_goal_wins(self) -> None:
        quest = M.Quest('q', 'The Title', 'minecraft:stone', 0, 0, tasks=[M.Custom('Reach 50')])
        self.assertEqual(quest.tasks[0].for_quest(quest).goal, 'Reach 50')

    def test_it_is_written_with_a_title_and_an_icon(self) -> None:
        text = task_snbt(M.Custom('Say "hi"', 'minecraft:stone'), 'ID')
        self.assertIn('type: "custom"', text)
        self.assertIn('title: "Say \\"hi\\""', text)
        self.assertIn('icon: {id: "minecraft:stone"}', text)

    def test_no_custom_task_in_the_book_is_left_without_a_goal_of_its_own(self) -> None:
        bare = [
            (c.key, q.key) for c in ALL for q in c.quests() for t in q.tasks if isinstance(t, M.Custom) and not t.goal
        ]
        self.assertEqual(bare, [])


class FirstSpellTests(unittest.TestCase):
    """Class FirstSpell behaves correctly"""

    def test_the_first_spell_comes_with_a_staff_to_cast_with(self) -> None:
        from tools.features.progression.chapters.mage import MageChapter

        quest = {q.key: q for q in MageChapter().quests()}['first_spell']
        self.assertEqual([r.item for r in quest.rewards if isinstance(r, M.Give)], ['mushoku_tensei:mage_staff'])


if __name__ == '__main__':
    unittest.main()
