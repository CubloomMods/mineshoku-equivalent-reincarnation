import unittest

from packwright.integrations.equivalent_access.rewards import Voucher
from packwright.integrations.mushoku_tensei.teach import Teach

from tools.features.progression.chapters import ALL


# The first quest hands over the Study for Elementary magic and one Elementary spell, so a new player can pick any school.
class FirstSpellTests(unittest.TestCase):
    """Class FirstSpell behaves correctly"""

    def first_spell_rewards(self) -> object:
        """What the first-spell quest hands out."""
        chapter = next(c for c in ALL if c.key == 'path_of_the_mage')
        return next(q for q in chapter.quests() if q.key == 'notes').rewards

    def test_the_reward_is_a_voucher_for_the_first_rank_study_and_one_spell(self) -> None:
        from tools.features.economy.ladder import first_spell_stipend

        self.assertEqual([type(r) for r in self.first_spell_rewards()], [Voucher])
        self.assertEqual(self.first_spell_rewards()[0].emc, first_spell_stipend())

    def test_the_voucher_cannot_pay_for_the_next_rank(self) -> None:
        from tools.features.economy.ladder import RANKS

        self.assertLess(self.first_spell_rewards()[0].emc, RANKS[1].study_total + RANKS[1].spell_price)

    def test_no_quest_forces_a_school_by_teaching_a_spell(self) -> None:
        for chapter in ALL:
            for q in chapter.quests():
                self.assertFalse([r for r in q.rewards if isinstance(r, Teach)], '%s/%s' % (chapter.key, q.key))
