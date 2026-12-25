import json
import unittest

from tests import support  # noqa: F401
from tools.core.constants.paths import DATA
from tools.integrations.mushoku_tensei.dump_ranks import parse

RANKS = json.loads((DATA / 'mob_ranks.json').read_text(encoding='utf-8'))


class RankDumpTests(unittest.TestCase):
    """Class RankDump behaves correctly"""

    SAMPLE = """
       0: ldc           #252                // String mushoku_tensei
       4: ldc_w         #264                // String GOBLIN
       8: ldc_w         #265                // String goblin
      11: getstatic     #269                // Field com/finndoesminecraft/mushokutensei/monster/MonsterKind$Shape.BIPED:Lx;
      14: getstatic     #270                // Field com/finndoesminecraft/mushokutensei/guild/GuildRank.E:Lx;
      17: getstatic     #271                // Field com/finndoesminecraft/mushokutensei/guild/GuildRank.D:Lx;
      40: putstatic     #300                // Field GOBLIN:Lx;
    """

    def test_a_constructor_call_is_read(self):
        self.assertEqual(parse(self.SAMPLE), {'mushoku_tensei:goblin': {'min': 'E', 'max': 'D', 'shape': 'BIPED'}})

    def test_an_entry_with_fewer_than_two_ranks_is_not_listed(self):
        self.assertEqual(
            parse(
                self.SAMPLE.replace(
                    '      17: getstatic     #271                // Field com/finndoesminecraft/mushokutensei/guild/GuildRank.D:Lx;\n',
                    '',
                )
            ),
            {},
        )

    def test_the_committed_dump_knows_what_was_observed_in_game(self):
        self.assertEqual(
            (RANKS['mushoku_tensei:luster_grizzly']['min'], RANKS['mushoku_tensei:luster_grizzly']['max']), ('B', 'B')
        )
        self.assertEqual((RANKS['mushoku_tensei:goblin']['min'], RANKS['mushoku_tensei:goblin']['max']), ('E', 'E'))
        self.assertEqual(
            (RANKS['mushoku_tensei:terminate_boar']['min'], RANKS['mushoku_tensei:terminate_boar']['max']), ('D', 'B')
        )
        self.assertEqual(RANKS['mushoku_tensei:red_dragon']['shape'], 'DRAGON')

    def test_every_summonable_creature_has_a_rank(self):
        from tools.features.economy.data import SUMMONABLE

        self.assertEqual([c for c in SUMMONABLE if 'mushoku_tensei:' + c not in RANKS], [])


if __name__ == '__main__':
    unittest.main()
