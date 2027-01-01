import json
import tempfile
import unittest
from pathlib import Path

from tools.core.constants.paths import DATA, PLACES
from tools.features.economy.compasses import compasses, landmark, treasures


class CompassesTests(unittest.TestCase):
    """Class Compasses behaves correctly"""

    PLACES_LIST = compasses()['places']

    def test_every_landmark_has_a_compass_that_steadings_finds(self) -> None:
        folders = sorted(folder.name for folder in PLACES.iterdir() if (folder / 'landmark.json').is_file())
        commands = sorted(place['command'] for place in self.PLACES_LIST if 'command' in place)
        self.assertEqual(commands, ['steadings locate steadings:%s' % name for name in folders])

    def test_every_compass_is_listed_under_mineshoku(self) -> None:
        self.assertEqual({place['id'].split(':')[0] for place in self.PLACES_LIST}, {'mushoku_tensei'})

    def test_every_mineshoku_structure_has_a_compass(self) -> None:
        ids = (DATA / 'structure_ids.txt').read_text(encoding='utf-8').split()
        wanted = sorted(i for i in ids if i.startswith('mushoku_tensei:'))
        self.assertEqual(sorted(s for place in self.PLACES_LIST for s in place.get('structures', [])), wanted)

    def test_everything_shown_exists(self) -> None:
        items = set(json.loads((DATA / 'all_items.json').read_text(encoding='utf-8'))['items'])
        entities = set((DATA / 'entity_ids.txt').read_text(encoding='utf-8').split())
        for place in self.PLACES_LIST:
            self.assertEqual(sorted(set(place['loot']) - items), [], place['id'])
            self.assertEqual(sorted(set(place['residents']) - entities), [], place['id'])

    def test_a_landmark_shows_its_own_name_and_its_story_creatures_first(self) -> None:
        dojo = landmark('sword_god_dojo')
        self.assertEqual(dojo.name, 'Sword God dojo')
        self.assertEqual(dojo.residents[0], 'mushoku_tensei:ghislaine')
        self.assertTrue(dojo.loot[0].startswith('mushoku_tensei:'))

    def test_villagers_are_shown_after_everyone_else(self) -> None:
        residents = landmark('rapan').residents
        self.assertEqual(residents[-1], 'minecraft:villager')
        self.assertEqual(len(residents), len(set(residents)))

    def test_the_treasure_chest_comes_first_and_only_six_items_show(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            tables = {
                'bread': [{'name': 'minecraft:i%d' % i} for i in range(6)],
                'treasure': [{'name': 'minecraft:gold'}, {'type': 'minecraft:empty'}],
            }
            for name, entries in tables.items():
                (Path(folder) / (name + '.json')).write_text(json.dumps({'pools': [{'entries': entries}]}))
            shown = treasures(Path(folder))
        self.assertEqual(shown, ('minecraft:gold', *('minecraft:i%d' % i for i in range(5))))


if __name__ == '__main__':
    unittest.main()
