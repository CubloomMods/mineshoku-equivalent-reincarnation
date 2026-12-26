import unittest

from tests.features.economy.simulate.fixtures import spec
from tools.features.economy.simulate import (
    EfficientPlayer,
    Snapshot,
    Timeline,
    player,
)


class SimulationMechanicsTests(unittest.TestCase):
    """Class SimulationMechanics behaves correctly"""

    def test_first_purchase_happens_when_it_becomes_affordable(self) -> None:
        timeline = EfficientPlayer([spec(100, 10)], base_income=10, starting_emc=0).run(horizon_hours=1)
        first_buy = timeline.snapshots[1]
        self.assertAlmostEqual(first_buy.minute, 10.0)
        self.assertAlmostEqual(first_buy.balance, 0.0)
        self.assertAlmostEqual(first_buy.income_per_minute, 20.0)

    def test_starting_capital_buys_immediately(self) -> None:
        timeline = EfficientPlayer([spec(100, 10)], base_income=10, starting_emc=250).run(horizon_hours=1)
        self.assertEqual(timeline.snapshots[1].minute, 0.0)

    def test_the_best_payback_is_bought_first(self) -> None:
        slow, fast = spec(100, 1, id='slow'), spec(100, 10, id='fast')
        timeline = EfficientPlayer([slow, fast], base_income=10, starting_emc=100).run(horizon_hours=0.1)
        self.assertEqual(timeline.snapshots[1].income_per_minute, 20.0)

    def test_cost_growth_slows_repeat_purchases(self) -> None:
        timeline = EfficientPlayer([spec(100, 10, growth=2.0)], base_income=10, starting_emc=0).run(horizon_hours=2)
        gaps = [b.minute - a.minute for a, b in zip(timeline.snapshots[1:], timeline.snapshots[2:], strict=False)]
        self.assertGreater(len(gaps), 3)
        self.assertEqual(gaps[:3], sorted(gaps[:3]))

    def test_hours_to_afford_chooses_the_best_moment_to_stop_investing(self) -> None:
        timeline = Timeline([Snapshot(0, 0, 10), Snapshot(10, 0, 20)])
        self.assertAlmostEqual(
            timeline.hours_to_afford(100) * 60, 10.0
        )  # stop at once: 100/10 = 10 min, beating 10 + 5
        self.assertAlmostEqual(timeline.hours_to_afford(1000) * 60, 60.0)  # keep investing: 10 + 1000/20 = 60 beats 100

    def test_snapshots_are_ordered_and_never_overdrawn(self) -> None:
        snaps = player(starting_emc=1950).run(horizon_hours=100).snapshots
        self.assertTrue(
            all(
                a.minute <= b.minute and a.income_per_minute < b.income_per_minute
                for a, b in zip(snaps, snaps[1:], strict=False)
            )
        )
        self.assertTrue(all(s.balance >= -1e-6 for s in snaps))
