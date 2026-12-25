import json
import tempfile
import unittest
from pathlib import Path

from tools.core.constants.paths import DATA
from tools.features.progression.registry import REMOVED_MOD_NAMESPACES, load_registry
from tools.shared.registry import Registry, StaleRegistryError


def write_dumps(
    directory, items=('minecraft:stone',), structures=('minecraft:village_plains',), entities=('minecraft:zombie',)
):
    (directory / 'all_items.json').write_text(json.dumps({'items': list(items)}))
    (directory / 'structure_ids.txt').write_text('\n'.join(structures))
    (directory / 'entity_ids.txt').write_text('\n'.join(entities))


class RegistryTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def test_loads_all_three_dumps(self):
        write_dumps(self.dir)
        reg = Registry.load(self.dir)
        self.assertTrue(reg.has_item('minecraft:stone'))
        self.assertIn('minecraft:village_plains', reg.structures)
        self.assertIn('minecraft:zombie', reg.entities)

    def test_extra_items_count_as_items(self):
        write_dumps(self.dir)
        reg = Registry.load(self.dir, extra_items=['addon:thing'])
        self.assertTrue(reg.has_item('addon:thing'))
        self.assertFalse(reg.has_item('addon:other'))

    def test_stale_dumps_are_rejected_with_the_offending_ids(self):
        write_dumps(self.dir, entities=('minecraft:zombie', 'create:contraption'), structures=('ae2:meteor',))
        with self.assertRaises(StaleRegistryError) as caught:
            Registry.load(self.dir, removed_namespaces=['create', 'ae2'])
        self.assertIn('create:contraption', str(caught.exception))
        self.assertIn('ae2:meteor', str(caught.exception))

    def test_removed_namespaces_only_match_whole_namespaces(self):
        write_dumps(self.dir, items=('creatembly:thing',))
        Registry.load(self.dir, removed_namespaces=['create'])  # must not raise

    def test_ids_in_namespaces_is_sorted(self):
        write_dumps(self.dir, items=('b:x', 'a:y', 'c:z'))
        self.assertEqual(Registry.load(self.dir).ids_in_namespaces(['a', 'b']), ['a:y', 'b:x'])


class PackRegistryTest(unittest.TestCase):
    def test_the_pack_dumps_contain_nothing_from_removed_mods(self):
        load_registry()  # raises StaleRegistryError if they do

    def test_the_pack_dumps_are_not_empty(self):
        reg = load_registry(DATA)
        self.assertGreater(len(reg.items), 2000)
        self.assertGreater(len(reg.structures), 100)
        self.assertGreater(len(reg.entities), 150)

    def test_pack_knows_the_vanilla_custom_stats(self):
        self.assertIn('minecraft:interact_with_furnace', load_registry().stats)

    def test_pack_knows_its_own_addon_items(self):
        self.assertTrue(load_registry().has_item('equivalent_access:emc_voucher_gold'))

    def test_removed_list_matches_the_documented_removals(self):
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
