import unittest

from tests.features.economy.training.chapter import Chapter
from tests.features.economy.training.fixtures import hunt
from tools.features.economy.training import training_prices


class PricesTests(unittest.TestCase):
    """Class Prices behaves correctly"""

    def test_an_unpaid_creature_costs_the_floor(self) -> None:
        prices = training_prices([Chapter([hunt('mushoku_tensei:goblin', 0)])], floor=500)
        self.assertEqual((prices.bounty('goblin'), prices.price('goblin'), prices.price('never_hunted')), (0, 500, 500))

    def test_a_bounty_does_not_raise_the_price(self) -> None:
        prices = training_prices([Chapter([hunt('mushoku_tensei:red_dragon', 100_000)])], floor=500)
        self.assertEqual((prices.bounty('red_dragon'), prices.price('red_dragon')), (100_000, 500))

    def test_every_bounty_for_the_same_creature_counts(self) -> None:
        quests = [hunt('mushoku_tensei:wolf', 1_000), hunt('mushoku_tensei:wolf', 2_000)]
        self.assertEqual(training_prices([Chapter(quests)], floor=1).bounty('wolf'), 3_000)

    def test_nothing_costs_less_than_the_floor(self) -> None:
        self.assertEqual(training_prices([Chapter([hunt('mushoku_tensei:x', 10)])], floor=500).price('x'), 500)
