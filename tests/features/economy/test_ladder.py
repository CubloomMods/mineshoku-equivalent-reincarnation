import unittest

from packwright.integrations.mushoku_tensei.native_rules import NATIVE_RANKS

from tools.features.economy.data import RANK_PRICES
from tools.features.economy.ladder import RANKS, Rank, build_ranks, first_spell_stipend, path_cost


class RankTests(unittest.TestCase):
    """Class Rank behaves correctly"""

    R = Rank('mid', 25, 40, 10, 120, 3_000)

    def test_a_rank_spans_from_the_previous_threshold(self) -> None:
        self.assertEqual(self.R.knowledge_span, 30)
        self.assertEqual(self.R.study_total, 3_600)

    def test_study_charges_only_what_is_missing(self) -> None:
        self.assertEqual(self.R.study_price(28), 12 * 120)
        self.assertEqual(self.R.study_price(10), 3_600)
        self.assertEqual(self.R.study_price(39.5), 60)

    def test_knowledge_below_the_previous_threshold_is_priced_from_the_threshold(self) -> None:
        self.assertEqual(self.R.study_price(0), 3_600, 'the earlier rank is bought first')

    def test_nothing_is_missing_once_the_threshold_is_reached(self) -> None:
        self.assertEqual(self.R.study_price(40), 0)
        self.assertEqual(self.R.study_price(500), 0)

    def test_a_fraction_of_a_point_still_costs_an_emc(self) -> None:
        self.assertEqual(Rank('x', 0, 10, 0, 0.001, 1).study_price(9.9), 1)


class LadderTests(unittest.TestCase):
    """Class Ladder behaves correctly"""

    def test_every_native_rank_is_priced_in_order(self) -> None:
        self.assertEqual([r.name for r in RANKS], [n.name for n in NATIVE_RANKS])
        self.assertEqual([p.name for p in RANK_PRICES], [n.name for n in NATIVE_RANKS])

    def test_thresholds_come_from_mineshoku_not_from_the_prices(self) -> None:
        self.assertEqual([r.knowledge for r in RANKS], [n.knowledge for n in NATIVE_RANKS])
        self.assertEqual([r.proficiency for r in RANKS], [n.proficiency for n in NATIVE_RANKS])
        self.assertEqual([r.previous_knowledge for r in RANKS], [0] + [n.knowledge for n in NATIVE_RANKS[:-1]])

    def test_a_missing_price_is_refused(self) -> None:
        with self.assertRaises(KeyError):
            build_ranks(prices=RANK_PRICES[:-1])

    def test_prices_rise_with_rank(self) -> None:
        spells = [r.spell_price for r in RANKS]
        per_point = [r.per_knowledge for r in RANKS]
        self.assertEqual(spells, sorted(set(spells)))
        self.assertEqual(per_point, sorted(set(per_point)), 'study gets dearer per point at higher ranks')

    def test_the_whole_study_of_a_rank_rises_after_the_first_steps(self) -> None:
        totals = [r.study_total for r in RANKS]
        self.assertEqual(totals[2:], sorted(set(totals[2:])))

    def test_the_path_to_a_rank_includes_every_study_below_it_and_one_spell(self) -> None:
        self.assertEqual(path_cost(RANKS, 0), RANKS[0].study_total + RANKS[0].spell_price)
        self.assertEqual(path_cost(RANKS, 2), sum(r.study_total for r in RANKS[:3]) + RANKS[2].spell_price)

    def test_every_school_pays_for_itself(self) -> None:
        self.assertEqual(path_cost(RANKS, 3, schools=9), 9 * path_cost(RANKS, 3))

    def test_knowledge_found_in_treatises_is_not_bought(self) -> None:
        have = 170  # tiers 1 to 3: past Elementary, Intermediate and Advanced
        free = sum(r.study_price(have) for r in RANKS[:3])
        self.assertEqual(free, 0)
        self.assertEqual(path_cost(RANKS, 3, found_knowledge=have), RANKS[3].study_price(have) + RANKS[3].spell_price)
        self.assertLess(path_cost(RANKS, 3, found_knowledge=have), path_cost(RANKS, 3))

    def test_the_path_costs_more_at_every_rank(self) -> None:
        costs = [path_cost(RANKS, i) for i in range(len(RANKS))]
        self.assertEqual(costs, sorted(set(costs)))

    def test_the_first_quest_pays_the_first_rank_study_and_one_spell_and_not_the_next_rank(self) -> None:
        self.assertEqual(first_spell_stipend(), RANKS[0].study_total + RANKS[0].spell_price)
        self.assertLess(first_spell_stipend(), RANKS[1].study_total + RANKS[1].spell_price)


if __name__ == '__main__':
    unittest.main()
