import json
import unittest

import support  # noqa: F401  (puts tools/ on the path)
from lib import registry as lib_registry
from repo import DATA
from quests import model as M
from quests.chapters.swordsman import SwordsmanChapter
from quests.registry import load_registry
from training import hall, nbt
from training.make_hall import OUT, files

TEMPLATE = nbt.loads(files()['structure/training_hall/hall.nbt'])


class NbtTest(unittest.TestCase):
    def test_a_written_compound_reads_back(self):
        root = {'a': nbt.Int(-5), 'b': 'text', 'c': nbt.List(nbt.INT, [nbt.Int(1), nbt.Int(2)]), 'd': {'e': nbt.Byte(1)},
                'f': nbt.List(nbt.COMPOUND, [{'x': nbt.Int(1)}]), 'g': nbt.List(nbt.END)}
        self.assertEqual(nbt.loads(nbt.dumps(root)), {'a': -5, 'b': 'text', 'c': [1, 2], 'd': {'e': 1}, 'f': [{'x': 1}], 'g': []})

    def test_the_bytes_do_not_change_between_runs(self):
        self.assertEqual(nbt.dumps({'a': nbt.Int(1)}), nbt.dumps({'a': nbt.Int(1)}))

    def test_a_python_bool_is_refused(self):
        with self.assertRaises(TypeError):
            nbt.dumps({'a': True})


class TemplateTest(unittest.TestCase):
    def setUp(self):
        self.names = [p['Name'] for p in TEMPLATE['palette']]
        self.at = {tuple(b['pos']): self.names[b['state']] for b in TEMPLATE['blocks']}

    def test_the_template_has_the_declared_size_and_one_block_per_cell(self):
        self.assertEqual(TEMPLATE['size'], [hall.WIDTH, hall.HEIGHT, hall.DEPTH])
        self.assertEqual(len(TEMPLATE['blocks']), hall.WIDTH * hall.HEIGHT * hall.DEPTH)
        self.assertEqual(len(self.at), len(TEMPLATE['blocks']))
        self.assertEqual(TEMPLATE['DataVersion'], hall.DATA_VERSION)
        self.assertEqual(TEMPLATE['entities'], [])

    def test_the_door_lets_a_player_walk_in(self):
        for y in (1, 2):
            self.assertEqual(self.at[hall.DOOR_X, y, 0], 'minecraft:air')
        self.assertEqual(self.at[hall.DOOR_X, 0, 1], hall.FLOOR)
        self.assertEqual(self.at[hall.DOOR_X, 1, 1], 'minecraft:air')

    def test_the_room_has_a_floor_a_roof_and_walls(self):
        self.assertEqual({self.at[x, 0, z] for x in range(hall.WIDTH) for z in range(hall.DEPTH)}, {hall.FLOOR})
        self.assertEqual({self.at[x, hall.HEIGHT - 1, z] for x in range(hall.WIDTH) for z in range(hall.DEPTH)}, {hall.ROOF})
        self.assertEqual(self.at[0, 1, 5], hall.WALL)

    def test_it_uses_only_vanilla_blocks(self):
        self.assertTrue(all(n.startswith('minecraft:') for n in self.names))

    def test_palette_entries_are_unique_and_every_state_exists(self):
        self.assertEqual(len(self.names) + 0, len({(p['Name'], json.dumps(p.get('Properties', {}), sort_keys=True)) for p in TEMPLATE['palette']}))
        self.assertTrue(all(0 <= b['state'] < len(self.names) for b in TEMPLATE['blocks']))


class WorldGenerationTest(unittest.TestCase):
    def setUp(self):
        self.gen = hall.world_generation()

    def test_the_pool_points_at_the_template_that_is_written(self):
        pool = self.gen['worldgen/template_pool/training_hall/start.json']
        location = pool['elements'][0]['element']['location']
        namespace, path = location.split(':')
        self.assertEqual(namespace, hall.NAMESPACE)
        self.assertIn('structure/%s.nbt' % path, files())

    def test_the_structure_starts_from_the_pool_and_the_set_places_the_structure(self):
        structure = self.gen['worldgen/structure/training_hall.json']
        self.assertEqual(structure['start_pool'], hall.NAMESPACE + ':training_hall/start')
        self.assertEqual(self.gen['worldgen/structure_set/training_hall.json']['structures'][0]['structure'], hall.HALL)

    def test_halls_are_rare_but_the_separation_fits_the_spacing(self):
        placement = self.gen['worldgen/structure_set/training_hall.json']['placement']
        self.assertLess(placement['separation'], placement['spacing'])

    def test_it_stands_only_on_open_ground(self):
        biomes = self.gen['worldgen/structure/training_hall.json']['biomes']
        self.assertTrue(all(b.startswith('minecraft:') and 'ocean' not in b and 'river' not in b for b in biomes))

    def test_the_committed_data_pack_is_what_the_generator_writes(self):
        for path, data in files().items():
            self.assertEqual((OUT / path).read_bytes().replace(b'\r\n', b'\n'), data.replace(b'\r\n', b'\n'), path)


class QuestTest(unittest.TestCase):
    def test_the_hall_is_a_known_structure_and_a_quest_asks_for_it(self):
        self.assertIn(hall.HALL, load_registry().structures)
        quest = {q.key: q for q in SwordsmanChapter().quests()}['hall']
        self.assertEqual([t.structure for t in quest.tasks if isinstance(t, M.Structure)], [hall.HALL])
        before = {q.key: q for q in SwordsmanChapter().quests()}[quest.deps[0]]
        self.assertEqual([r.target for r in before.rewards if isinstance(r, M.Compass)], [hall.HALL], 'the way arrives before the place')

    def test_the_base_registry_does_not_know_it_without_the_pack_extra(self):
        self.assertNotIn(hall.HALL, lib_registry.Registry.load(DATA).structures)


if __name__ == '__main__':
    unittest.main()
