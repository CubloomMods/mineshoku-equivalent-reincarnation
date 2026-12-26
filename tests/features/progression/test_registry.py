import unittest

from tools.core.constants.paths import DATA
from tools.features.progression.registry import REMOVED_MOD_NAMESPACES, load_registry


class PackRegistryTests(unittest.TestCase):
    """Class PackRegistry behaves correctly"""

    def test_the_pack_dumps_contain_nothing_from_removed_mods(self) -> None:
        load_registry()  # raises StaleRegistryError if they do

    def test_the_pack_dumps_are_not_empty(self) -> None:
        reg = load_registry(DATA)
        self.assertGreater(len(reg.items), 2000)
        self.assertGreater(len(reg.structures), 100)
        self.assertGreater(len(reg.entities), 150)

    def test_pack_knows_the_vanilla_custom_stats(self) -> None:
        self.assertIn('minecraft:interact_with_furnace', load_registry().stats)

    def test_pack_knows_its_own_addon_items(self) -> None:
        self.assertTrue(load_registry().has_item('equivalent_access:emc_voucher_gold'))

    def test_removed_list_matches_the_documented_removals(self) -> None:
        for namespace in (
            'create',
            'mekanism',
            'ae2',
            'industrialforegoing',
            'mysticalagriculture',
            'fluxnetworks',
            'pipez',
        ):
            self.assertIn(namespace, REMOVED_MOD_NAMESPACES)


if __name__ == '__main__':
    unittest.main()
