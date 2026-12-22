import unittest

import support
from economy.data import ACTIVE_STAGES, CHAIN_TARGET_HOURS, GENERATORS, HAUL_EFFICIENCY, SPELL_RANKS
from economy.model import GeneratorSpec
from economy.simulate import ActiveIncome, EfficientPlayer, Snapshot, Timeline, chain_cost, default_timeline, price_rows, tutorial_emc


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


class ChainCostTest(unittest.TestCase):
    PRICES = [10, 100, 1000]

    def test_the_first_rank_is_a_single_spell(self):
        self.assertEqual(chain_cost(self.PRICES, 0), 10)

    def test_the_first_quest_gives_one_of_the_two_first_rank_spells_away(self):
        self.assertEqual(chain_cost(self.PRICES, 1, per_rank=2, free_first=1), 100 + 1 * 10)

    def test_every_lower_rank_is_needed_per_rank_times(self):
        self.assertEqual(chain_cost(self.PRICES, 2, per_rank=2, free_first=1), 1000 + 2 * 100 + 1 * 10)

    def test_with_nothing_free_the_full_count_is_paid(self):
        self.assertEqual(chain_cost(self.PRICES, 1, per_rank=2, free_first=0), 100 + 2 * 10)


class PackPacingTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.timeline = default_timeline()
        cls.rows = {name: (price, cost, hours, target) for name, price, cost, hours, target in price_rows(cls.timeline)}

    def test_the_tutorial_pays_a_known_starting_capital(self):
        self.assertEqual(tutorial_emc(), 1950)

    def test_every_chain_is_affordable_at_its_target_hour(self):
        for name, (price, cost, hours, target) in self.rows.items():
            self.assertAlmostEqual(hours, target, delta=max(0.2, target * 0.05), msg=name)

    def test_the_first_hour_affords_one_or_two_elementary_spells(self):
        price = self.rows['elementary'][0]
        self.assertLessEqual(self.timeline.hours_to_afford(price), 1.0)
        self.assertLessEqual(self.timeline.hours_to_afford(2 * price), 1.5, 'two spells should come at about the end of hour one')

    def test_the_top_of_the_tree_comes_within_forty_hours(self):
        self.assertLessEqual(self.rows['god'][2], 40.5)

    def test_each_rank_takes_longer_than_the_one_before_and_gaps_widen_after_saint(self):
        hours = [self.rows[r.name][2] for r in SPELL_RANKS]
        self.assertEqual(hours, sorted(hours))
        gaps = [b - a for a, b in zip(hours, hours[1:])]
        self.assertGreater(gaps[-1], gaps[0], 'harder after Saint: later steps take longer than early ones')

    def test_prices_rise_every_rank(self):
        prices = [r.price for r in SPELL_RANKS]
        self.assertEqual(prices, sorted(set(prices)))

    def test_targets_cover_exactly_the_ranks(self):
        self.assertEqual(set(CHAIN_TARGET_HOURS), {r.name for r in SPELL_RANKS})


class HaulDataTest(unittest.TestCase):
    def test_stages_start_at_zero_and_go_forward(self):
        starts = [s.from_hour for s in ACTIVE_STAGES]
        self.assertEqual(starts[0], 0)
        self.assertEqual(starts, sorted(set(starts)))

    def test_each_stage_earns_more_than_the_one_before(self):
        rates = [s.emc_per_hour(HAUL_EFFICIENCY) for s in ACTIVE_STAGES]
        self.assertEqual(rates, sorted(set(rates)))

    def test_hauls_are_real_items_with_positive_values(self):
        from quests.registry import load_registry
        registry = load_registry()
        for stage in ACTIVE_STAGES:
            for haul in stage.hauls:
                self.assertTrue(registry.has_item(haul.item), haul.item)
                self.assertGreater(haul.emc, 0)
                self.assertGreater(haul.per_hour, 0)

    def test_efficiency_is_a_fraction(self):
        self.assertTrue(0 < HAUL_EFFICIENCY <= 1)


if __name__ == '__main__':
    unittest.main()
