import unittest

from tests.fake_chapter import M


class FirstSpellTests(unittest.TestCase):
    """Class FirstSpell behaves correctly"""

    def test_the_first_spell_comes_with_a_staff_to_cast_with(self) -> None:
        from tools.features.progression.chapters.mage import MageChapter

        quest = {q.key: q for q in MageChapter().quests()}['first_spell']
        self.assertEqual([r.item for r in quest.rewards if isinstance(r, M.Give)], ['mushoku_tensei:mage_staff'])
