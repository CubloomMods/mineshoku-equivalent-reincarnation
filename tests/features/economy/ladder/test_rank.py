import unittest

from tools.features.economy.ladder import Rank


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
