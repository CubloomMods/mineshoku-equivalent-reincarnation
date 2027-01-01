"""The chapter tables become quests in a chain."""

import unittest

from tools.features.quests import checks
from tools.features.quests.entry import Entry
from tools.features.quests.story_chapter import StoryChapter, task

ENTRIES = (
    Entry('a', 'A', 'minecraft:book', checks.item('journal'), 'why', 'how', ('journal',)),
    Entry('b', 'B', 'minecraft:book', checks.kill('minecraft:zombie', 3), 'why', 'how'),
)


class StoryChapterTests(unittest.TestCase):
    """Class StoryChapter behaves correctly"""

    def test_chained_quests_follow_each_other(self) -> None:
        quests = StoryChapter('c', 'C', 'minecraft:book', ENTRIES, 'road', chained=True).quests()
        self.assertEqual([quest.deps for quest in quests], [[], ['a']])

    def test_open_quests_wait_for_nothing(self) -> None:
        quests = StoryChapter('c', 'C', 'minecraft:book', ENTRIES, 'side', chained=False).quests()
        self.assertEqual([quest.deps for quest in quests], [[], []])

    def test_a_check_the_book_cannot_ask_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            task(Entry('x', 'X', 'minecraft:book', ('unknown',), 'why', 'how'))


if __name__ == '__main__':
    unittest.main()
