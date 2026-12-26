import json
import unittest

from packwright.core.constants.mushoku_tensei import MANALESS_ORIGIN, MINESHOKU_FILE
from packwright.integrations.mushoku_tensei.native_rules import NATIVE_RANKS, MagicFacts

from tools.core.constants.paths import DATA, ROOT

SPELLS = json.loads((DATA / 'spells.json').read_text(encoding='utf-8'))


# The numbers read from Mineshoku's code; the spell dump proves the learning ones, the rest is pinned to the build they came from.
class NativeThresholdsTests(unittest.TestCase):
    """Class NativeThresholds behaves correctly"""

    def test_proficiency_thresholds_are_progression_rank_thresholds(self) -> None:
        self.assertEqual([r.proficiency for r in NATIVE_RANKS], [0, 25, 100, 250, 500, 1_000, 2_000])

    def test_learning_knowledge_is_what_every_spell_of_the_rank_declares(self) -> None:
        for rank in NATIVE_RANKS:
            declared = {s['knowledge'] for s in SPELLS if s['rank'] == rank.name}
            if declared:
                self.assertEqual(declared, {float(rank.learn_knowledge)}, rank.name)

    def test_every_rank_of_the_dump_is_known(self) -> None:
        self.assertLessEqual({s['rank'] for s in SPELLS}, {r.name for r in NATIVE_RANKS})

    def test_tab_knowledge_is_the_tier_table_of_the_mod(self) -> None:
        self.assertEqual([r.tab_knowledge for r in NATIVE_RANKS], [0, 40, 120, 250, 600, 1_200, 2_500])

    def test_the_library_asks_for_the_larger_so_a_bought_spell_is_always_visible(self) -> None:
        self.assertEqual([r.knowledge for r in NATIVE_RANKS], [10, 40, 120, 300, 600, 1_200, 2_500])
        for rank in NATIVE_RANKS:
            self.assertGreaterEqual(rank.knowledge, rank.learn_knowledge)
            self.assertGreaterEqual(rank.knowledge, rank.tab_knowledge)

    def test_thresholds_only_rise(self) -> None:
        for attribute in ('proficiency', 'knowledge'):
            values = [getattr(r, attribute) for r in NATIVE_RANKS]
            self.assertEqual(values, sorted(set(values)))

    def test_the_numbers_were_read_from_the_pinned_mineshoku_build(self) -> None:
        lock = json.loads((ROOT / 'pack' / 'mods.lock.json').read_text(encoding='utf-8'))
        self.assertEqual(
            [m['file'] for m in lock if m['slug'] == 'mineshoku'],
            [MINESHOKU_FILE],
            'Mineshoku was updated: re-read Progression, the tier table and the commands, then update native_rules.py',
        )


class FactPathsTests(unittest.TestCase):
    """Class FactPaths behaves correctly"""

    def test_paths_point_into_the_attachments_so_the_cheap_snapshot_applies(self) -> None:
        for path in (
            MagicFacts.knowledge('water'),
            MagicFacts.proficiency('fire'),
            MagicFacts.SPELLS,
            MagicFacts.SKILLS,
            MagicFacts.ORIGIN,
        ):
            self.assertTrue(path.startswith('neoforge:attachments.'), path)

    def test_the_paths_are_the_ones_the_probe_read_in_game(self) -> None:
        self.assertEqual(MagicFacts.knowledge('water'), 'neoforge:attachments."mushoku_tensei:magic".knowledge.water')
        self.assertEqual(MagicFacts.ORIGIN, 'neoforge:attachments."mushoku_tensei:origin"')

    def test_the_manaless_origin_is_the_third_one(self) -> None:
        self.assertEqual(MANALESS_ORIGIN, 2)


if __name__ == '__main__':
    unittest.main()
