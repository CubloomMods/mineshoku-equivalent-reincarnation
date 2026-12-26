import unittest

from tests.features.economy.simulate.fixtures import spec
from tools.features.economy.simulate import (
    ActiveIncome,
    EfficientPlayer,
)


# Quest rewards are one-off payments at a given minute.
class LumpsTests(unittest.TestCase):
    """Class Lumps behaves correctly"""

    def test_a_lump_counts_when_the_time_reaches_it(self) -> None:
        income = ActiveIncome(stages=(), lumps=[(10, 500)])
        minute, balance = income.advance(0, 0, 10, 500)  # 10/min alone would need 50 minutes
        self.assertAlmostEqual(minute, 10.0)
        self.assertAlmostEqual(balance, 100 + 500)

    def test_a_lump_after_the_goal_changes_nothing(self) -> None:
        income = ActiveIncome(stages=(), lumps=[(100, 10_000)])
        minute, _ = income.advance(0, 0, 10, 200)
        self.assertAlmostEqual(minute, 20.0)

    def test_the_balance_at_a_minute_includes_lumps_up_to_it(self) -> None:
        income = ActiveIncome(stages=(), lumps=[(10, 500), (20, 1000)])
        self.assertAlmostEqual(income.balance_at(0, 0, 10, 10), 100 + 500)
        self.assertAlmostEqual(income.balance_at(0, 0, 10, 15), 150 + 500)
        self.assertAlmostEqual(income.balance_at(0, 0, 10, 20), 200 + 1500)

    def test_a_lump_at_the_very_start_is_refused_because_the_start_balance_already_has_it(self) -> None:
        with self.assertRaises(ValueError):
            ActiveIncome(stages=(), lumps=[(0, 5)])

    def test_the_timeline_with_a_lump_is_never_slower(self) -> None:
        plain = EfficientPlayer([spec(100, 10, growth=1.5)], base_income=10).run(horizon_hours=5)
        paid = EfficientPlayer(
            [spec(100, 10, growth=1.5)], base_income=10, active=ActiveIncome(stages=(), lumps=[(30, 5_000)])
        ).run(horizon_hours=5)
        for price in (1_000, 50_000):
            self.assertLessEqual(paid.hours_to_afford(price), plain.hours_to_afford(price))
