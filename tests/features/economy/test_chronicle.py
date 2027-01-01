import json
import unittest

from tools.core.constants.paths import DATA
from tools.features.economy.chronicle import REPLACED, STORIES


class ChronicleTests(unittest.TestCase):
    """Class Chronicle behaves correctly"""

    def test_six_stories_replace_the_mods_five(self) -> None:
        self.assertEqual((len(STORIES), len(REPLACED)), (6, 5))
        self.assertEqual({story.id for story in STORIES} & set(REPLACED), set())

    def test_names_fit_the_page_and_icons_exist(self) -> None:
        items = set(json.loads((DATA / 'all_items.json').read_text(encoding='utf-8'))['items'])
        for story in STORIES:
            self.assertLessEqual(len(story.name), 16, story.name)
            self.assertIn(story.icon, items)

    def test_a_dearer_story_earns_more(self) -> None:
        costs = [story.base_cost for story in STORIES]
        incomes = [story.income_per_minute for story in STORIES]
        self.assertEqual((costs, incomes), (sorted(costs), sorted(incomes)))


if __name__ == '__main__':
    unittest.main()
