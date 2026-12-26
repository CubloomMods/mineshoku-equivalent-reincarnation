import unittest

from packwright.integrations.mushoku_tensei.native_rules import MagicFacts

from tests.features.shops.make_library.fixtures import SHOP


class FactsTests(unittest.TestCase):
    """Class Facts behaves correctly"""

    def test_every_fact_a_row_uses_is_declared(self) -> None:
        for entry in SHOP['entries']:
            for r in (
                entry['requires'] + entry.get('verify', []) + [entry['price']]
                if isinstance(entry['price'], dict)
                else entry['requires'] + entry.get('verify', [])
            ):
                used = r.get('fact') or r.get('lacks')
                if used:
                    self.assertIn(used, SHOP['facts'], entry['id'])

    def test_every_path_is_inside_the_attachments_so_the_cheap_snapshot_applies(self) -> None:
        for fact, path in SHOP['facts'].items():
            self.assertTrue(path.startswith('neoforge:attachments.'), fact)
        self.assertEqual(SHOP['facts']['water_knowledge'], MagicFacts.knowledge('water'))
        self.assertEqual(SHOP['facts']['water_proficiency'], MagicFacts.proficiency('water'))
        self.assertEqual(SHOP['facts']['spells'], MagicFacts.SPELLS)
