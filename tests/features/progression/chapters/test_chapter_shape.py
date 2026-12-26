import collections
import unittest

from tests.fake_chapter import M
from tests.features.progression.chapters.fixtures import has_cycle
from tools.features.progression.chapters import ALL


class ChapterShapeTests(unittest.TestCase):
    """Class ChapterShape behaves correctly"""

    def test_chapter_keys_are_unique(self) -> None:
        keys = [c.key for c in ALL]
        self.assertEqual(len(keys), len(set(keys)))

    def test_dependencies_are_acyclic_and_every_chapter_has_a_starting_quest(self) -> None:
        for chapter in ALL:
            quests = chapter.quests()
            self.assertFalse(has_cycle(quests), chapter.key)
            self.assertTrue(any(not q.deps for q in quests), '%s has no quest to start from' % chapter.key)

    def test_no_two_quests_share_a_position(self) -> None:
        for chapter in ALL:
            seen = collections.defaultdict(list)
            for q in chapter.quests():
                seen[(q.x, q.y)].append(q.key)
            clashes = {pos: keys for pos, keys in seen.items() if len(keys) > 1}
            self.assertEqual(clashes, {}, chapter.key)

    def test_every_quest_has_a_task_a_title_and_a_description(self) -> None:
        for chapter in ALL:
            for q in chapter.quests():
                where = '%s/%s' % (chapter.key, q.key)
                self.assertTrue(q.tasks, where)
                self.assertTrue(q.title.strip(), where)
                self.assertTrue(q.desc, where)

    def test_custom_tasks_have_a_milestone_that_completes_them(self) -> None:
        from packwright.features.quests.validate import Problems
        from packwright.integrations.ftbquests.ids import quest_id

        from tools.features.progression.configs import build_milestones

        commands = ' '.join(c for m in build_milestones(ALL, Problems()) for c in m['commands'])
        for chapter in ALL:
            for q in chapter.quests():
                if any(isinstance(t, M.Custom) for t in q.tasks):
                    self.assertIn(
                        quest_id(chapter.key, q.key), commands, '%s/%s can never complete' % (chapter.key, q.key)
                    )
