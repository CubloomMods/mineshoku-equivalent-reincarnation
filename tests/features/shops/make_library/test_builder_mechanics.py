import unittest

from tools.features.shops.make_library import library_builder


class BuilderMechanicsTests(unittest.TestCase):
    """Class BuilderMechanics behaves correctly"""

    def shop(self, spells: list) -> object:
        """A Library built from made-up spells and two ranks."""
        from tools.features.economy.ladder import Rank

        ranks = (Rank('low', 0, 10, 0, 1, 10), Rank('mid', 5, 20, 10, 2, 100))
        return library_builder(spells, {}, ranks=ranks, schools=[('s', 'S', 'minecraft:stone')]).build()

    @staticmethod
    def spell(name: str, rank: str) -> object:
        """A made-up spell of one rank."""
        return {'id': 'm:' + name, 'school': 's', 'rank': rank, 'mana': 5, 'secondary': ''}

    def test_a_tiny_tree_gets_a_study_row_per_rank_then_its_spells(self) -> None:
        shop = self.shop([self.spell('b', 'mid'), self.spell('a', 'low')])
        self.assertEqual([e['id'] for e in shop['entries']], ['study_s_low', 'a', 'study_s_mid', 'b'])

    def test_names_fall_back_to_the_id(self) -> None:
        shop = self.shop([self.spell('fire_ball', 'low')])
        self.assertEqual(shop['entries'][1]['name'], 'Fire Ball')
