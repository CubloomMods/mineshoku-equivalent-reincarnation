import unittest

from packwright.features.quests.validate import Problems

from tools.features.progression.chapters import ALL
from tools.features.progression.registry import load_registry
from tools.features.progression.rules import validator


class RealBookTests(unittest.TestCase):
    """Class RealBook behaves correctly"""

    def test_the_real_quest_book_has_no_problems(self) -> None:
        problems = Problems()
        checker = validator(load_registry(), problems)
        for chapter in ALL:
            checker.check_chapter(chapter, chapter.quests())
        self.assertEqual(list(problems), [])
