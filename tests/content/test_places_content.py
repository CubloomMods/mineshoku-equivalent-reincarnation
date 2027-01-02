"""The pack's compasses cover its landmarks and the mod's structures, and show only what exists."""

import json
import unittest

from packwright.integrations.mushoku_tensei.economy_content.compass_list import compass_file

from tools.core.constants.paths import DATA, PLACES, ROOT

CONTENT = json.loads((ROOT / 'content' / 'economy' / 'compasses.json').read_text(encoding='utf-8'))
LIST = compass_file(CONTENT, PLACES)['places']
ITEMS = set(json.loads((DATA / 'all_items.json').read_text(encoding='utf-8'))['items'])


class PlacesContentTests(unittest.TestCase):
    """Class PlacesContent behaves correctly"""

    def test_every_landmark_has_a_compass_that_steadings_finds(self) -> None:
        folders = sorted(folder.name for folder in PLACES.iterdir() if (folder / 'landmark.json').is_file())
        commands = sorted(place['command'] for place in LIST if 'command' in place)
        self.assertEqual(commands, [f'steadings locate steadings:{name}' for name in folders])

    def test_every_mineshoku_structure_has_a_compass(self) -> None:
        ids = (DATA / 'structure_ids.txt').read_text(encoding='utf-8').split()
        wanted = sorted(i for i in ids if i.startswith('mushoku_tensei:'))
        self.assertEqual(sorted(s for place in LIST for s in place.get('structures', [])), wanted)

    def test_everything_shown_exists(self) -> None:
        entities = set((DATA / 'entity_ids.txt').read_text(encoding='utf-8').split())
        for place in LIST:
            self.assertEqual(sorted(set(place['loot']) - ITEMS), [], place['id'])
            self.assertEqual(sorted(set(place['residents']) - entities), [], place['id'])

    def test_every_heading_has_a_picture_of_its_own(self) -> None:
        """Villages keep the mod's emerald."""
        used = {place['category'] for place in LIST}
        self.assertEqual(used - set(CONTENT['icons']['categories']), {'villages'})
        pictured = [*CONTENT['icons']['categories'].values(), *CONTENT['icons']['sources'].values()]
        self.assertEqual([item for item in pictured if item.startswith('mushoku_tensei:') and item not in ITEMS], [])


if __name__ == '__main__':
    unittest.main()
