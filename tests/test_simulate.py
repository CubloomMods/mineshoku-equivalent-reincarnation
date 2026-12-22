import unittest

import support
from economy.data import GENERATORS, SPELL_RANKS, TARGET_HOURS, TREATISE_TIERS
from economy.model import GeneratorSpec
from economy.simulate import EfficientPlayer, Snapshot, Timeline, price_rows, tutorial_emc

# What the simulation says today (hours for an efficient idle player). A retune changes these on purpose; update them with the commit.
SNAPSHOT_HOURS = {'elementary': 2.7, 'intermediate': 7.9, 'advanced': 16.3, 'saint': 31.6, 'king': 56.7, 'emperor': 100.5, 'god': 173.9}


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


class PackEconomyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.timeline = EfficientPlayer(starting_emc=tutorial_emc()).run()
        cls.hours = {r.name: cls.timeline.hours_to_afford(r.tome_price) for r in SPELL_RANKS}

    def test_the_tutorial_pays_a_known_starting_capital(self):
        self.assertEqual(tutorial_emc(), 1950)

    def test_each_rank_takes_longer_than_the_one_before(self):
        values = [self.hours[r.name] for r in SPELL_RANKS]
        self.assertEqual(values, sorted(values))

    def test_treatises_are_affordable_before_the_tomes_they_support(self):
        for tier, rank in zip(TREATISE_TIERS, SPELL_RANKS):
            self.assertLess(self.timeline.hours_to_afford(tier.price), self.hours[rank.name])

    def test_current_numbers_are_the_recorded_snapshot(self):
        for name, expected in SNAPSHOT_HOURS.items():
            self.assertAlmostEqual(self.hours[name], expected, delta=0.15, msg=name)

    def test_early_ranks_land_near_the_design_intent(self):
        for name in ('elementary', 'intermediate', 'advanced'):
            self.assertLess(abs(self.hours[name] - TARGET_HOURS[name]) / TARGET_HOURS[name], 0.4, name)

    def test_price_rows_cover_every_rank_and_tier(self):
        rows = price_rows(self.timeline)
        self.assertEqual(len(rows), len(SPELL_RANKS) + len(TREATISE_TIERS))
        self.assertEqual({r[3] for r in rows[:len(SPELL_RANKS)]}, set(TARGET_HOURS.values()))


if __name__ == '__main__':
    unittest.main()
