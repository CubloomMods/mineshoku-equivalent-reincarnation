import unittest

from tests.features.economy.simulate.fixtures import spec
from tools.features.economy.simulate import (
    EfficientPlayer,
)


# A Deed is a free generator from its minute on.
class GrantsTests(unittest.TestCase):
    """Class Grants behaves correctly"""

    def test_a_granted_generator_raises_income_from_that_minute(self) -> None:
        timeline = EfficientPlayer(
            [spec(10_000_000, 10, id='dear'), spec(10_000_000, 500, id='gift')], base_income=10, grants=[(60, 1)]
        ).run(horizon_hours=3)
        after = [s for s in timeline.snapshots if s.minute >= 60][0]
        self.assertEqual(after.minute, 60)
        self.assertEqual(after.income_per_minute, 510)

    def test_the_next_one_of_the_same_kind_costs_more_because_a_deed_counts_as_owned(self) -> None:
        timeline = EfficientPlayer([spec(1000, 100, growth=2.0)], base_income=10, starting_emc=0, grants=[(1, 0)]).run(
            horizon_hours=3
        )
        purchases = [b for a, b in zip(timeline.snapshots, timeline.snapshots[1:], strict=False) if b.minute > 1]
        first_buy_gap = purchases[0].minute
        self.assertGreater(first_buy_gap, 1)

    def test_grants_make_every_later_goal_arrive_sooner(self) -> None:
        gens = [spec(100_000, 100, id='g')]
        plain = EfficientPlayer(gens, base_income=10).run(horizon_hours=10)
        gifted = EfficientPlayer(gens, base_income=10, grants=[(10, 0)]).run(horizon_hours=10)
        self.assertLess(gifted.hours_to_afford(300_000), plain.hours_to_afford(300_000))
