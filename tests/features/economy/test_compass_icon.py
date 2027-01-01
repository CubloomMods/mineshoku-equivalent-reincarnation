"""Each compass heading has its own picture."""

import json
import unittest

from tools.core.constants.paths import DATA
from tools.features.economy.compasses import ICONS, compasses


class CompassIconTests(unittest.TestCase):
    """Class CompassIcon behaves correctly"""

    def test_every_heading_has_a_picture_of_its_own(self) -> None:
        """Villages keep the mod's emerald."""
        used = {place['category'] for place in compasses()['places']}
        self.assertEqual(used - set(ICONS['categories']), {'villages'})

    def test_every_pictured_item_exists(self) -> None:
        items = set(json.loads((DATA / 'all_items.json').read_text(encoding='utf-8'))['items'])
        pictured = [*ICONS['categories'].values(), *ICONS['sources'].values()]
        self.assertEqual([item for item in pictured if item.startswith('mushoku_tensei:') and item not in items], [])


if __name__ == '__main__':
    unittest.main()
