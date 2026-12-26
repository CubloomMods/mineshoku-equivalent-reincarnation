import json
import unittest

from tests import support  # noqa: F401
from tools.core.constants.paths import EA_CONFIG_DIR
from tools.features.progression.chapters import ALL
from tools.features.progression.chapters.mage import MageChapter

SHOPS = {
    name: json.loads((EA_CONFIG_DIR / 'shops' / (name + '.json')).read_text(encoding='utf-8'))
    for name in ('library', 'locator', 'training')
}
MAGE = {q.key: q for q in MageChapter().quests()}


class QuestTextTests(unittest.TestCase):
    """Class QuestText behaves correctly"""

    def test_no_quest_says_it_completes_by_itself_the_progress_bar_shows_it(self) -> None:
        said = [(c.key, q.key) for c in ALL for q in c.quests() for line in q.desc if 'completes by itself' in line]
        self.assertEqual(said, [])

    def test_the_first_mage_quest_explains_knowledge_and_proficiency_once_for_the_whole_chapter(self) -> None:
        text = ' '.join(MAGE['notes'].desc)
        self.assertIn('Knowledge', text)
        self.assertIn('Proficiency', text)

    def test_the_study_quest_says_you_pay_only_for_what_is_missing(self) -> None:
        self.assertIn('only for the Knowledge you are missing', ' '.join(MAGE['study'].desc))

    def test_a_rank_quest_is_one_short_sentence_with_its_numbers(self) -> None:
        for rank in ('advanced', 'saint', 'king', 'emperor', 'god'):
            self.assertEqual(len(MAGE[rank].desc), 1, rank)
            self.assertLessEqual(len(MAGE[rank].desc[0]), 100, rank)
            self.assertRegex(MAGE[rank].desc[0], r'\d+ Proficiency and \d+ Knowledge', rank)

    def test_no_quest_says_a_compass_costs_emc_to_use(self) -> None:
        said = [
            (c.key, q.key)
            for c in ALL
            for q in c.quests()
            for line in q.desc
            if 'compass' in line.lower() and ('costs' in line and 'EMC' in line)
        ]
        self.assertEqual(said, [])

    def test_the_compass_is_free_to_use(self) -> None:
        locator = json.loads((EA_CONFIG_DIR / 'locator.json').read_text(encoding='utf-8'))
        self.assertEqual(locator['emcCost'], 0)


class ShopRowTextTests(unittest.TestCase):
    """Class ShopRowText behaves correctly"""

    def test_a_study_row_has_one_line_naming_the_goal(self) -> None:
        study = [e for e in SHOPS['library']['entries'] if e['id'].startswith('study_')]
        self.assertEqual(len(study), 63)
        for e in study:
            self.assertEqual(len(e['details']), 1, e['id'])
            self.assertRegex(e['details'][0], r'^\w+ Knowledge up to \d+$', e['id'])

    def test_a_spell_row_has_only_its_mana_cost(self) -> None:
        for e in SHOPS['library']['entries']:
            if not e['id'].startswith('study_'):
                self.assertRegex(e['details'][0], r'^Mana cost: ', e['id'])
                self.assertEqual(len(e['details']), 1, e['id'])

    def test_a_place_row_has_no_detail_lines_using_a_compass_is_free(self) -> None:
        for e in SHOPS['locator']['entries']:
            self.assertEqual(e['details'], [], e['id'])

    def test_no_row_of_any_shop_has_more_than_three_detail_lines(self) -> None:
        for name, shop in SHOPS.items():
            for e in shop['entries']:
                self.assertLessEqual(len(e.get('details', [])), 3, (name, e['id']))


if __name__ == '__main__':
    unittest.main()
