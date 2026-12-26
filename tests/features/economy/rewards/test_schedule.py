import unittest

from tests.fake_chapter import M
from tests.features.economy.rewards.chapter import Chapter
from tests.features.economy.rewards.fixtures import quest, schedule
from tools.features.economy.data import GENERATORS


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
