import unittest

from packwright.features.economy.model import ChapterWindow
from packwright.features.economy.rewards import RewardSchedule
from packwright.shared.emc_values import EmcValues

from tests.support import M
from tools.features.economy.data import CHAPTER_WINDOWS, GENERATORS
from tools.features.progression.chapters import ALL
from tools.features.progression.rules import emc_values

EMC = EmcValues({'minecraft:bread': 100})


class Chapter:
    def __init__(self, key: str, quests: list) -> None:
        self.key, self._q = key, quests

    def quests(self) -> object:
        return self._q


def quest(key: str, deps: tuple | list = (), rewards: tuple | list = ()) -> object:
    return M.Quest(key=key, title=key, icon='minecraft:stone', x=0, y=0, deps=list(deps), rewards=list(rewards))


def schedule(*chapters: object, windows: dict | None = None) -> object:
    return RewardSchedule(
        chapters, EMC, GENERATORS, windows if windows is not None else {c.key: ChapterWindow(2, 10) for c in chapters}
    )


class ScheduleTests(unittest.TestCase):
    """Class Schedule behaves correctly"""

    def test_every_kind_of_reward_is_valued(self) -> None:
        events = schedule(
            Chapter(
                'a',
                [quest('q', rewards=[M.Voucher(500), M.Give('minecraft:bread', 3), M.Compass('x:y'), M.Sigil('m:z')])],
            )
        ).events()
        self.assertEqual(sorted((e.kind, e.emc) for e in events), [('item', 300), ('voucher', 500)])

    def test_quests_are_paid_inside_the_window_in_the_order_they_unlock(self) -> None:
        events = schedule(
            Chapter(
                'a', [quest('late', deps=['early'], rewards=[M.Voucher(2)]), quest('early', rewards=[M.Voucher(1)])]
            )
        ).events()
        self.assertEqual([(e.quest, e.hour) for e in events], [('early', 7.0), ('late', 12.0)])

    def test_a_chapter_with_no_reward_needs_no_window(self) -> None:
        self.assertEqual(schedule(Chapter('a', [quest('q')]), windows={}).events(), [])

    def test_a_paying_chapter_without_a_window_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            schedule(Chapter('a', [quest('q', rewards=[M.Voucher(5)])]), windows={}).events()

    def test_a_deed_is_a_generator_grant_not_money(self) -> None:
        s = schedule(Chapter('a', [quest('q', rewards=[M.Deed('smithy')])]))
        self.assertEqual(s.lumps(), [])
        ((minute, index),) = s.grants()
        self.assertEqual(minute, 12 * 60)
        self.assertEqual(GENERATORS[index].id, 'smithy')

    def test_rewards_of_the_same_minute_are_added_for_the_simulator(self) -> None:
        s = schedule(Chapter('a', [quest('q', rewards=[M.Voucher(5), M.Voucher(7)])]))
        self.assertEqual(s.lumps(), [(12 * 60, 12)])

    def test_totals_are_per_chapter_and_kind(self) -> None:
        s = schedule(
            Chapter('a', [quest('q', rewards=[M.Voucher(5), M.Give('minecraft:bread', 1), M.Deed('workshop')])])
        )
        self.assertEqual(s.totals(), {'a': {'voucher': 5, 'item': 100, 'deed': 1}})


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


if __name__ == '__main__':
    unittest.main()
