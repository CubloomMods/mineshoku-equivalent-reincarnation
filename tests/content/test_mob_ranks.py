import json
import unittest

from tools.core.constants.paths import DATA
from tools.features.economy.data import SUMMONABLE

RANKS = json.loads((DATA / 'mob_ranks.json').read_text(encoding='utf-8'))


class MobRanksTests(unittest.TestCase):
    """Class MobRanks behaves correctly"""

    def bounds(self, creature: str) -> object:
        """The lowest and highest rank a creature can have."""
        entry = RANKS['mushoku_tensei:' + creature]
        return entry['min'], entry['max']

    def test_the_committed_dump_knows_what_was_observed_in_game(self) -> None:
        self.assertEqual(self.bounds('luster_grizzly'), ('B', 'B'))
        self.assertEqual(self.bounds('goblin'), ('E', 'E'))
        self.assertEqual(self.bounds('terminate_boar'), ('D', 'B'))
        self.assertEqual(RANKS['mushoku_tensei:red_dragon']['shape'], 'DRAGON')

    def test_every_summonable_creature_has_a_rank(self) -> None:
        self.assertEqual([c for c in SUMMONABLE if 'mushoku_tensei:' + c not in RANKS], [])
