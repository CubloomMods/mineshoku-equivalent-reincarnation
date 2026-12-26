import unittest

from packwright.integrations.mushoku_tensei.constants import MANALESS_ORIGIN
from packwright.integrations.mushoku_tensei.native_rules import MagicFacts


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
