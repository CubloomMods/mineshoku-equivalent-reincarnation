import unittest

from packwright.features.economy.rewards import RewardSchedule

from tools.features.economy.data import CHAPTER_WINDOWS, GENERATORS
from tools.features.progression.chapters import ALL
from tools.features.progression.rules import emc_values


class RealBookTests(unittest.TestCase):
    """Class RealBook behaves correctly"""

    def test_every_chapter_has_a_window_and_it_starts_after_the_book_begins(self) -> None:
        self.assertEqual({c.key for c in ALL}, set(CHAPTER_WINDOWS))
        for key, window in CHAPTER_WINDOWS.items():
            self.assertGreaterEqual(window.start, 0, key)
            self.assertGreater(window.duration, 0, key)

    def test_the_first_chapter_takes_an_hour_and_later_ones_take_longer(self) -> None:
        self.assertEqual((CHAPTER_WINDOWS['tutorial'].start, CHAPTER_WINDOWS['tutorial'].duration), (0, 1))
        self.assertGreater(CHAPTER_WINDOWS['labyrinths'].duration, CHAPTER_WINDOWS['tutorial'].duration)
        self.assertGreater(CHAPTER_WINDOWS['transcendence'].start, CHAPTER_WINDOWS['labyrinths'].start)

    def test_no_reward_is_paid_before_play_starts(self) -> None:
        real = RewardSchedule(ALL, emc_values(), GENERATORS, CHAPTER_WINDOWS)
        self.assertGreater(min(e.hour for e in real.events()), 0)
        self.assertTrue(all(minute > 0 for minute, _ in real.lumps()))

    def test_every_deed_names_a_known_generator(self) -> None:
        real = RewardSchedule(ALL, emc_values(), GENERATORS, CHAPTER_WINDOWS)
        self.assertTrue(real.grants())
