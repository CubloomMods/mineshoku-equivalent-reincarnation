import unittest

from tools.features.economy.simulate import (
    ActiveIncome,
    active_income,
    player,
)


class ActiveIncomeTests(unittest.TestCase):
    """Class ActiveIncome behaves correctly"""

    from packwright.features.economy.model import ActiveStage, Haul

    STAGES = (
        ActiveStage('early', 0, (Haul('a:x', 60, 60),)),
        ActiveStage('late', 1, (Haul('a:y', 600, 60),)),
    )  # 3600 then 36000 per hour

    def income(self, efficiency: float = 1.0) -> object:
        """The two made-up stages at the given efficiency."""
        return ActiveIncome(self.STAGES, efficiency)

    def test_the_rate_changes_at_each_stage_start(self) -> None:
        a = self.income()
        self.assertEqual(a.per_minute(0), 60)
        self.assertEqual(a.per_minute(59.9), 60)
        self.assertEqual(a.per_minute(60), 600)

    def test_efficiency_scales_the_rate(self) -> None:
        self.assertEqual(self.income(0.5).per_minute(0), 30)

    def test_no_active_income_adds_nothing(self) -> None:
        self.assertEqual(ActiveIncome.none().per_minute(500), 0)

    def test_saving_within_one_stage(self) -> None:
        minute, balance = self.income().advance(0, 0, 0, 300)  # 60 per minute
        self.assertAlmostEqual(minute, 5.0)
        self.assertAlmostEqual(balance, 300)

    def test_saving_across_a_stage_boundary(self) -> None:
        # 0..60 min at 60/min = 3600, then 600/min: reaching 6600 needs 3000 more = 5 minutes
        minute, _ = self.income().advance(0, 0, 0, 6600)
        self.assertAlmostEqual(minute, 65.0)

    def test_passive_income_adds_to_active(self) -> None:
        minute, _ = self.income().advance(0, 0, 40, 1000)  # 100 per minute
        self.assertAlmostEqual(minute, 10.0)

    def test_already_affordable_takes_no_time(self) -> None:
        self.assertEqual(self.income().advance(7, 500, 0, 300), (7, 500))

    def test_active_income_makes_everything_sooner(self) -> None:
        passive = player(starting_emc=1950).run(horizon_hours=60)
        active = player(starting_emc=1950, active=active_income()).run(horizon_hours=60)
        for price in (100_000, 10_000_000):
            self.assertLess(active.hours_to_afford(price), passive.hours_to_afford(price))
