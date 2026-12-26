import json
import unittest

from tests.content.texts.fixtures import MAGE
from tools.core.constants.paths import EA_CONFIG_DIR
from tools.features.progression.chapters import ALL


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
