"""Boost pictures: one for every boost the book gives."""

import unittest

from tools.core.constants.paths import QUEST_ART_DIR
from tools.features.quests.boost_art import file_name, picture
from tools.features.quests.detections import CHAPTERS


class BoostArtTests(unittest.TestCase):
    """Class BoostArt behaves correctly"""

    KINDS = sorted({kind for _, _, _, entries in CHAPTERS for entry in entries for kind, _ in entry.boosts})

    def test_every_boost_in_the_book_has_its_picture(self) -> None:
        self.assertEqual([k for k in self.KINDS if not (QUEST_ART_DIR / 'boost' / file_name(k)).is_file()], [])

    def test_schools_differ_by_colour(self) -> None:
        self.assertNotEqual(picture('practice.water').tobytes(), picture('practice.earth').tobytes())

    def test_a_picture_is_square_and_drawn(self) -> None:
        image = picture('mana')
        self.assertEqual(image.size, (32, 32))
        self.assertIsNotNone(image.getbbox())


if __name__ == '__main__':
    unittest.main()
