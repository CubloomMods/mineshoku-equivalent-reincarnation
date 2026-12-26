import unittest

from packwright.integrations.equivalent_access.rewards import Voucher
from packwright.integrations.mushoku_tensei import conditions as when
from packwright.integrations.mushoku_tensei.native_rules import NORMAL_SCHOOLS

from tests.content.detected_quests.fixtures import MAGE
from tests.fake_chapter import M
from tools.features.economy.ladder import RANKS


class MagePathTests(unittest.TestCase):
    """Class MagePath behaves correctly"""

    QUESTS = {q.key: q for q in MAGE.quests()}
    DETECTIONS = {d.quest: d for d in MAGE.detections()}

    def test_nothing_on_the_path_is_a_checkbox(self) -> None:
        for quest in self.QUESTS.values():
            self.assertFalse(any(isinstance(t, M.Check) for t in quest.tasks), quest.key)

    def test_the_path_runs_book_study_spell_cast(self) -> None:
        self.assertEqual(self.QUESTS['study'].deps, [])
        self.assertEqual(self.QUESTS['first_spell'].deps, ['study'])
        self.assertEqual(self.QUESTS['first_cast'].deps, ['first_spell'])
        self.assertEqual([type(t) for t in self.QUESTS['notes'].tasks], [M.Item])

    def test_a_rank_needs_proficiency_and_knowledge_in_the_same_school(self) -> None:
        for rank in RANKS[2:]:
            alternatives = self.DETECTIONS[rank.name].alternatives
            self.assertEqual(len(alternatives), len(NORMAL_SCHOOLS))
            for school, conditions in zip(NORMAL_SCHOOLS, alternatives, strict=True):
                self.assertEqual(
                    conditions, (when.proficiency(school, rank.proficiency), when.knowledge(school, rank.knowledge))
                )

    def test_any_school_means_one_alternative_per_school(self) -> None:
        self.assertEqual(len(self.DETECTIONS['study'].alternatives), len(NORMAL_SCHOOLS))
        self.assertEqual(self.DETECTIONS['study'].alternatives[0], (when.knowledge('water', 10),))

    def test_only_the_first_quest_pays_money_and_it_is_the_stipend(self) -> None:
        from tools.features.economy.ladder import first_spell_stipend

        vouchers = [(q.key, r.emc) for q in self.QUESTS.values() for r in q.rewards if isinstance(r, Voucher)]
        self.assertEqual(vouchers, [('notes', first_spell_stipend())])

    def test_a_spell_tome_is_not_rewarded_for_holding_one(self) -> None:
        self.assertEqual(self.QUESTS['tome'].rewards, [])

    def test_the_desk_text_says_what_the_desk_is_for(self) -> None:
        text = ' '.join(self.QUESTS['desk'].desc).lower()
        self.assertIn('circle', text)
        self.assertNotIn('advance your magic', text)

    def test_every_quest_text_line_stays_short_enough_to_read(self) -> None:
        for quest in self.QUESTS.values():
            for line in quest.desc:
                self.assertLessEqual(len(line), 420, '%s: %s' % (quest.key, line[:60]))
