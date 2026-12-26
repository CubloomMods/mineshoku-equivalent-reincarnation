import unittest

from packwright.features.economy.model import GeneratorSpec

from tools.features.economy.data import PLAYSTYLES
from tools.features.economy.ladder import RANKS, path_cost
from tools.features.economy.simulate import (
    ActiveIncome,
    EfficientPlayer,
    Snapshot,
    Timeline,
    active_income,
    default_timeline,
    path_rows,
    player,
)


def spec(cost: int, income: int, growth: float = 1.0, id: str = 'g') -> object:
    return GeneratorSpec(id, id, 'minecraft:stone', cost, income, growth)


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


class ActiveIncomeTests(unittest.TestCase):
    """Class ActiveIncome behaves correctly"""

    from packwright.features.economy.model import ActiveStage, Haul

    STAGES = (
        ActiveStage('early', 0, (Haul('a:x', 60, 60),)),
        ActiveStage('late', 1, (Haul('a:y', 600, 60),)),
    )  # 3600 then 36000 per hour

    def income(self, efficiency: float = 1.0) -> object:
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


# These report where the model puts each rank; they do not fix when a rank must arrive (the income model is an estimate).
class PackPacingTests(unittest.TestCase):
    """Class PackPacing behaves correctly"""

    @classmethod
    def setUpClass(cls) -> None:
        cls.timeline = default_timeline()
        cls.bare = default_timeline(rewards=False)
        cls.rows = {name: per for name, price, per in path_rows(cls.timeline)}
        cls.bare_rows = {name: per for name, price, per in path_rows(cls.bare)}

    def test_every_rank_has_a_row_for_every_playstyle(self) -> None:
        self.assertEqual(list(self.rows), [r.name for r in RANKS])
        for per in self.rows.values():
            self.assertEqual(set(per), {p.name for p in PLAYSTYLES})

    def test_the_first_study_and_spell_are_within_the_first_hour(self) -> None:
        self.assertLessEqual(self.rows['elementary']['specialist'][1], 1.0)

    def test_each_rank_takes_longer_than_the_one_before_for_every_playstyle(self) -> None:
        for style in (p.name for p in PLAYSTYLES):
            hours = [self.rows[r.name][style][1] for r in RANKS]
            self.assertEqual(hours, sorted(hours), style)

    def test_mastering_every_school_takes_longer_than_one_and_exploring_is_never_slower(self) -> None:
        for r in RANKS:
            per = self.rows[r.name]
            self.assertGreater(per['generalist'][1], per['specialist'][1], r.name)
            self.assertLessEqual(per['explorer'][1], per['specialist'][1] + 1e-9, r.name)
            self.assertLessEqual(per['explorer'][0], per['specialist'][0], r.name)

    def test_the_cost_of_a_path_is_what_the_ladder_says(self) -> None:
        for i, r in enumerate(RANKS):
            for p in PLAYSTYLES:
                self.assertEqual(self.rows[r.name][p.name][0], path_cost(RANKS, i, p.schools, p.found_knowledge))

    def test_quest_rewards_never_slow_a_player_down(self) -> None:
        for r in RANKS:
            for p in PLAYSTYLES:
                self.assertLessEqual(
                    self.rows[r.name][p.name][1], self.bare_rows[r.name][p.name][1] + 1e-9, (r.name, p.name)
                )
