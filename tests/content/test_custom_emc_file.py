import json
import unittest

from tools.core.constants.paths import OVERRIDES
from tools.features.progression.registry import REMOVED_MOD_NAMESPACES, load_registry

CUSTOM = json.loads((OVERRIDES / 'config' / 'ProjectE' / 'custom_emc.json').read_text(encoding='utf-8'))['entries']


class CustomEmcFileTests(unittest.TestCase):
    """Class CustomEmcFile behaves correctly"""

    def test_no_entry_is_for_air_which_projecte_cannot_value(self) -> None:
        """ProjectE logs 'Unable to deserialize key ... minecraft:air' at every world load when this entry exists."""
        self.assertNotIn('minecraft:air', [e['id'] for e in CUSTOM])

    def test_every_entry_names_a_real_item_of_the_installed_mods(self) -> None:
        registry = load_registry()
        for e in CUSTOM:
            self.assertTrue(registry.has_item(e['id']), e['id'])

    def test_nothing_is_valued_for_a_removed_mod(self) -> None:
        for e in CUSTOM:
            self.assertNotIn(e['id'].split(':')[0], REMOVED_MOD_NAMESPACES, e['id'])

    def test_ids_are_unique_and_values_positive_integers(self) -> None:
        ids = [e['id'] for e in CUSTOM]
        self.assertEqual(len(ids), len(set(ids)))
        for e in CUSTOM:
            self.assertIsInstance(e['emc'], int)
            self.assertGreater(e['emc'], 0, e['id'])

    def test_nothing_a_spell_can_conjure_has_emc(self) -> None:
        """Ice Blade makes the real ice_blade item in your hand for a few mana; at 25 million EMC it would be an unlimited money printer."""
        from tools.features.economy.data import CONJURED_ITEMS

        for e in CUSTOM:
            self.assertNotIn(e['id'], CONJURED_ITEMS)

    def test_the_rarity_table_does_not_price_conjured_items(self) -> None:
        from tools.core.constants.paths import ROOT
        from tools.features.economy.data import CONJURED_ITEMS

        text = (ROOT / 'tools' / 'features' / 'economy' / 'emc_rarity.py').read_text(encoding='utf-8')
        for item in CONJURED_ITEMS:
            self.assertNotIn("'%s'" % item, text)

    def test_our_own_items_have_no_emc(self) -> None:
        """Vouchers, deeds, scrolls and sigils are worth EMC when bought or earned; burning them back must pay nothing."""
        for e in CUSTOM:
            self.assertFalse(e['id'].startswith('equivalent_access:'), e['id'])

    def test_spell_tomes_and_treatises_have_no_emc(self) -> None:
        for e in CUSTOM:
            self.assertNotIn(e['id'], ('mushoku_tensei:spell_tome', 'mushoku_tensei:treatise'))


if __name__ == '__main__':
    unittest.main()
