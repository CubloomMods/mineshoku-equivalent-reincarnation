import collections
import unittest
from collections.abc import Callable

from tests.fake_chapter import M
from tests.features.progression.chapters.fixtures import (
    INFORMATIONAL_CHAPTERS,
    MAX_CHECKBOX_QUESTS,
    MAX_POSSESSION_TASKS,
)
from tools.features.progression.chapters import ALL


class RatchetTests(unittest.TestCase):
    """Class Ratchet behaves correctly"""

    def count(self, predicate: Callable) -> object:
        """How many requirements in the whole book match the test."""
        counts = collections.Counter()
        for chapter in ALL:
            for q in chapter.quests():
                counts[chapter.key] += sum(1 for t in q.tasks if predicate(t))
        return counts

    def test_possession_tasks_do_not_grow(self) -> None:
        counts = self.count(lambda t: isinstance(t, M.Item) and not t.crafted)
        for chapter, n in counts.items():
            if n:
                self.assertLessEqual(
                    n,
                    MAX_POSSESSION_TASKS.get(chapter, 0),
                    '%s: new "have the item" task; prefer crafted=True or a detection task' % chapter,
                )

    def test_manual_checkboxes_do_not_grow_outside_the_guide(self) -> None:
        counts = collections.Counter()
        for chapter in ALL:
            counts[chapter.key] = sum(1 for q in chapter.quests() if any(isinstance(t, M.Check) for t in q.tasks))
        for chapter, n in counts.items():
            self.assertLessEqual(
                n,
                MAX_CHECKBOX_QUESTS.get(chapter, 0),
                '%s: new manual checkbox; prefer real gameplay detection' % chapter,
            )

    def test_guide_chapters_are_the_only_all_checkbox_chapters(self) -> None:
        for chapter in ALL:
            quests = chapter.quests()
            if all(any(isinstance(t, M.Check) for t in q.tasks) for q in quests):
                self.assertIn(chapter.key, INFORMATIONAL_CHAPTERS)
