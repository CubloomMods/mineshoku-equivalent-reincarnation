import unittest

from packwright.integrations.mushoku_tensei.native_rules import FactIds, MagicFacts


class FactIdsTests(unittest.TestCase):
    """Class FactIds behaves correctly"""

    def test_ids_resolve_to_their_paths(self) -> None:
        self.assertEqual(FactIds.path('water_knowledge'), MagicFacts.knowledge('water'))
        self.assertEqual(FactIds.path('unique_proficiency'), MagicFacts.proficiency('unique'))
        self.assertEqual(FactIds.path('touki_conditioning'), 'neoforge:attachments."mushoku_tensei:touki".conditioning')
        self.assertEqual(FactIds.path('sword_techniques'), 'neoforge:attachments."mushoku_tensei:sword".techniques')
        self.assertEqual(FactIds.path('skills'), MagicFacts.SKILLS)

    def test_unknown_ids_and_fields_are_refused(self) -> None:
        with self.assertRaises(KeyError):
            FactIds.path('ghost')
        with self.assertRaises(ValueError):
            FactIds.touki('mana')

    def test_declare_is_sorted_and_deduplicated(self) -> None:
        facts = FactIds.declare(['water_knowledge', 'spells', 'water_knowledge'])
        self.assertEqual(list(facts), ['spells', 'water_knowledge'])

    def test_every_path_is_inside_the_attachments_so_the_cheap_snapshot_applies(self) -> None:
        for fact_id in (
            'water_knowledge',
            'fire_proficiency',
            'spells',
            'skills',
            'origin',
            'sword_techniques',
            'touki_discipline',
            'touki_active',
        ):
            self.assertTrue(FactIds.path(fact_id).startswith('neoforge:attachments.'), fact_id)
