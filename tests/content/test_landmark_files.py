import json
import unittest

from tools.core.constants.paths import DATA, OVERRIDES

CONFIG = OVERRIDES / 'config' / 'steadings'
ENTITIES = frozenset((DATA / 'entity_ids.txt').read_text(encoding='utf-8').split())
LANDMARKS = {p.stem: json.loads(p.read_text(encoding='utf-8')) for p in (CONFIG / 'landmarks').glob('*.json')}


class LandmarkFilesTests(unittest.TestCase):
    """Class LandmarkFiles behaves correctly"""

    def test_every_template_is_shipped(self) -> None:
        for name, landmark in LANDMARKS.items():
            self.assertTrue((CONFIG / 'templates' / landmark['template']).is_file(), name)

    def test_every_loot_table_is_shipped(self) -> None:
        for name, landmark in LANDMARKS.items():
            for chest in landmark['loot'].values():
                table = chest['table'].removeprefix('steadings:')
                self.assertTrue((CONFIG / 'loot_tables' / f'{table}.json').is_file(), f'{name}: {table}')

    def test_every_resident_is_a_real_entity(self) -> None:
        for name, landmark in LANDMARKS.items():
            for resident, entry in landmark['residents'].items():
                self.assertIn(entry['entity'], ENTITIES, f'{name}: {resident}')

    def test_no_monsters_spawn_around_any_landmark(self) -> None:
        for name, landmark in LANDMARKS.items():
            self.assertGreater(landmark['noMonsterSpawns'], 0, name)

    def test_the_sword_teacher_lives_at_the_sword_god_dojo(self) -> None:
        self.assertEqual(LANDMARKS['sword_god_dojo']['residents']['ghislaine']['entity'], 'mushoku_tensei:ghislaine')


if __name__ == '__main__':
    unittest.main()
