import unittest

import support
from economy.data import ACTIVE_STAGES, GENERATORS, HAUL_EFFICIENCY
from economy.ladder import RANKS
from economy.model import GeneratorSpec
from economy.simulate import ActiveIncome, EfficientPlayer, Snapshot, Timeline, default_timeline, path_rows, tutorial_emc


def spec(cost, income, growth=1.0, id='g'):
    return GeneratorSpec(id, id, 'minecraft:stone', cost, income, growth)


class SimulationMechanicsTest(unittest.TestCase):
    def test_first_purchase_happens_when_it_becomes_affordable(self):
        timeline = EfficientPlayer([spec(100, 10)], base_income=10, starting_emc=0).run(horizon_hours=1)
        first_buy = timeline.snapshots[1]
        self.assertAlmostEqual(first_buy.minute, 10.0)
        self.assertAlmostEqual(first_buy.balance, 0.0)
        self.assertAlmostEqual(first_buy.income_per_minute, 20.0)

    def test_starting_capital_buys_immediately(self):
        timeline = EfficientPlayer([spec(100, 10)], base_income=10, starting_emc=250).run(horizon_hours=1)
        self.assertEqual(timeline.snapshots[1].minute, 0.0)

    def test_the_best_payback_is_bought_first(self):
        slow, fast = spec(100, 1, id='slow'), spec(100, 10, id='fast')
        timeline = EfficientPlayer([slow, fast], base_income=10, starting_emc=100).run(horizon_hours=0.1)
        self.assertEqual(timeline.snapshots[1].income_per_minute, 20.0)

    def test_cost_growth_slows_repeat_purchases(self):
        timeline = EfficientPlayer([spec(100, 10, growth=2.0)], base_income=10, starting_emc=0).run(horizon_hours=2)
        gaps = [b.minute - a.minute for a, b in zip(timeline.snapshots[1:], timeline.snapshots[2:])]
        self.assertGreater(len(gaps), 3)
        self.assertEqual(gaps[:3], sorted(gaps[:3]))

    def test_hours_to_afford_chooses_the_best_moment_to_stop_investing(self):
        timeline = Timeline([Snapshot(0, 0, 10), Snapshot(10, 0, 20)])
        self.assertAlmostEqual(timeline.hours_to_afford(100) * 60, 10.0)      # stop at once: 100/10 = 10 min, beating 10 + 5
        self.assertAlmostEqual(timeline.hours_to_afford(1000) * 60, 60.0)     # keep investing: 10 + 1000/20 = 60 beats 100

    def test_snapshots_are_ordered_and_never_overdrawn(self):
        snaps = EfficientPlayer(starting_emc=1950).run(horizon_hours=100).snapshots
        self.assertTrue(all(a.minute <= b.minute and a.income_per_minute < b.income_per_minute for a, b in zip(snaps, snaps[1:])))
        self.assertTrue(all(s.balance >= -1e-6 for s in snaps))


class ActiveIncomeTest(unittest.TestCase):
    from economy.model import ActiveStage, Haul
    STAGES = (ActiveStage('early', 0, (Haul('a:x', 60, 60),)), ActiveStage('late', 1, (Haul('a:y', 600, 60),)))   # 3600 then 36000 per hour

    def income(self, efficiency=1.0):
        return ActiveIncome(self.STAGES, efficiency)

    def test_the_rate_changes_at_each_stage_start(self):
        a = self.income()
        self.assertEqual(a.per_minute(0), 60)
        self.assertEqual(a.per_minute(59.9), 60)
        self.assertEqual(a.per_minute(60), 600)

    def test_efficiency_scales_the_rate(self):
        self.assertEqual(self.income(0.5).per_minute(0), 30)

    def test_no_active_income_adds_nothing(self):
        self.assertEqual(ActiveIncome.none().per_minute(500), 0)

    def test_saving_within_one_stage(self):
        minute, balance = self.income().advance(0, 0, 0, 300)         # 60 per minute
        self.assertAlmostEqual(minute, 5.0)
        self.assertAlmostEqual(balance, 300)

    def test_saving_across_a_stage_boundary(self):
        # 0..60 min at 60/min = 3600, then 600/min: reaching 6600 needs 3000 more = 5 minutes
        minute, _ = self.income().advance(0, 0, 0, 6600)
        self.assertAlmostEqual(minute, 65.0)

    def test_passive_income_adds_to_active(self):
        minute, _ = self.income().advance(0, 0, 40, 1000)             # 100 per minute
        self.assertAlmostEqual(minute, 10.0)

    def test_already_affordable_takes_no_time(self):
        self.assertEqual(self.income().advance(7, 500, 0, 300), (7, 500))

    def test_active_income_makes_everything_sooner(self):
        passive = EfficientPlayer(starting_emc=1950).run(horizon_hours=60)
        active = EfficientPlayer(starting_emc=1950, active=ActiveIncome()).run(horizon_hours=60)
        for price in (100_000, 10_000_000):
            self.assertLess(active.hours_to_afford(price), passive.hours_to_afford(price))


class PackPacingTest(unittest.TestCase):
    """These report where the model puts each rank; they do not fix when a rank must arrive (the income model is an estimate)."""

    @classmethod
    def setUpClass(cls):
        cls.timeline = default_timeline()
        cls.rows = {name: (price, cost, hours) for name, price, cost, hours in path_rows(cls.timeline)}

    def test_the_tutorial_pays_a_known_starting_capital(self):
        self.assertEqual(tutorial_emc(), 1950)

    def test_every_rank_has_a_row(self):
        self.assertEqual(list(self.rows), [r.name for r in RANKS])

    def test_the_first_study_and_spell_are_within_the_first_hour(self):
        self.assertLessEqual(self.rows['elementary'][2], 1.0)

    def test_each_rank_takes_longer_than_the_one_before(self):
        hours = [self.rows[r.name][2] for r in RANKS]
        self.assertEqual(hours, sorted(hours))
        self.assertGreater(hours[-1], hours[0])

    def test_the_cost_of_a_path_is_the_sum_of_its_study_and_one_spell(self):
        for i, r in enumerate(RANKS):
            self.assertEqual(self.rows[r.name][1], sum(x.study_total for x in RANKS[:i + 1]) + r.spell_price)
