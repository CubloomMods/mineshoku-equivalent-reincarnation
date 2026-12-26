import unittest

from packwright.features.quests.reward_policy import read_ratchet
from packwright.integrations.equivalent_access.rewards import Sigil

from tools.core.constants.paths import DATA
from tools.features.progression.chapters import ALL
from tools.features.progression.rules import reward_policy


class RewardBookTests(unittest.TestCase):
    """Class RewardBook behaves correctly"""

    def test_the_real_book_has_no_reward_error_outside_the_ratchet(self) -> None:
        report = reward_policy().check(ALL)
        ratchet = read_ratchet(DATA / 'reward_ratchet.txt')
        self.assertEqual([f.text for f in report.unexpected(ratchet)], [])
        self.assertEqual(report.stale(ratchet), [])

    def test_the_ratchet_is_empty_so_no_reward_error_is_tolerated(self) -> None:
        self.assertEqual(read_ratchet(DATA / 'reward_ratchet.txt'), set())

    def test_no_chapter_hands_out_a_sigil(self) -> None:
        given = [(c.key, q.key) for c in ALL for q in c.quests() for r in q.rewards if isinstance(r, Sigil)]
        self.assertEqual(given, [], 'sigils are sold in the Training shop')
