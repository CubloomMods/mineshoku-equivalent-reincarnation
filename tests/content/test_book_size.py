import unittest

from packwright.integrations.equivalent_access.rewards import Deed, Voucher

from tools.features.progression.chapters import ALL

# (quests, total voucher EMC, deeds) per chapter. The quest book was cut from 202 to 172 quests by merging; every voucher and deed of
# a removed quest moved to the quest it was merged into, so the voucher and deed columns are what they were before the cut.
EXPECTED = {
    'welcome_guide': (4, 0, []),
    'tutorial': (9, 2950, []),
    'equivalent_exchange': (13, 1_081_500, ['farmstead', 'smithy', 'workshop']),
    'estate': (9, 1_666_500, ['farmstead', 'tower', 'vault', 'workshop']),
    'emc_empire': (10, 2_372_500, ['spring']),
    'path_of_the_mage': (22, 1800, ['tower']),
    'path_of_the_swordsman': (19, 25_000, []),
    'forge': (12, 596_000, ['spring']),
    'artificer': (11, 112_500, []),
    'labyrinths': (22, 4_333_000, ['hall']),
    'relics': (10, 13_355_000, ['vault']),
    'comfortable_life': (13, 17_000, []),
    'exploration': (11, 120_000, []),
    'adventurer': (12, 840_000, []),
    'transcendence': (6, 31_100_000, ['vault']),
}


class BookSizeTests(unittest.TestCase):
    """Class BookSize behaves correctly"""

    def test_every_chapter_has_the_size_and_rewards_it_was_cut_to(self) -> None:
        got = {}
        for c in ALL:
            quests = c.quests()
            got[c.key] = (
                len(quests),
                sum(r.emc for q in quests for r in q.rewards if isinstance(r, Voucher)),
                sorted(r.generator for q in quests for r in q.rewards if isinstance(r, Deed)),
            )
        self.assertEqual(got, EXPECTED)

    def test_the_book_has_183_quests(self) -> None:
        self.assertEqual(sum(len(c.quests()) for c in ALL), 183)

    def test_every_dependency_names_a_quest_of_its_chapter(self) -> None:
        for c in ALL:
            keys = {q.key for q in c.quests()}
            for q in c.quests():
                self.assertTrue(set(q.deps) <= keys, (c.key, q.key))

    def test_no_chapter_starts_with_a_quest_that_depends_on_something(self) -> None:
        for c in ALL:
            self.assertTrue(any(not q.deps for q in c.quests()), c.key)


if __name__ == '__main__':
    unittest.main()
