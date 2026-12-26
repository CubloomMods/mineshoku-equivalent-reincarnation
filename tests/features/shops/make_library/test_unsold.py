import unittest

from tools.features.shops.make_library import sold


class UnsoldTests(unittest.TestCase):
    """Class Unsold behaves correctly"""

    def test_sold_leaves_out_formula_spells_and_stone_needle(self) -> None:
        spells = [{'id': 'mushoku_tensei:formula_fire_2'}, {'id': 'mushoku_tensei:stone_needle'}]
        self.assertEqual(sold(spells), [])

    def test_sold_keeps_every_other_spell(self) -> None:
        spells = [{'id': 'mushoku_tensei:fire_ball'}, {'id': 'mushoku_tensei:stone_needle_rain'}]
        self.assertEqual(sold(spells), spells)


if __name__ == '__main__':
    unittest.main()
