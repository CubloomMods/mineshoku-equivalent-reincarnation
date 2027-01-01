"""The Codex's own pictures: greys become wood and parchment; the scroll, coins and tablet."""

import unittest

from PIL import Image

from tools.features.interface.codex_art import (
    STOPS,
    coin,
    coins,
    colour,
    drawn,
    parchment,
    recoloured,
    scroll,
    tablet,
    underline,
)


class CodexArtTests(unittest.TestCase):
    """Class CodexArt behaves correctly"""

    def test_grey_levels_follow_the_stops(self) -> None:
        for level, code in STOPS:
            self.assertEqual(parchment(level), colour(code))

    def test_a_level_outside_the_range_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            parchment(256)

    def test_only_greys_are_recoloured(self) -> None:
        picture = Image.new('RGBA', (3, 1))
        picture.putpixel((0, 0), (198, 198, 198, 128))
        picture.putpixel((1, 0), (200, 40, 40, 255))
        out = recoloured(picture)
        self.assertEqual(out.getpixel((0, 0)), (*parchment(198), 128))
        self.assertEqual(out.getpixel((1, 0)), (200, 40, 40, 255))
        self.assertEqual(out.getpixel((2, 0)), (0, 0, 0, 0))

    def test_the_scroll_has_rollers_and_open_sides(self) -> None:
        out = scroll((32, 32))
        self.assertEqual(out.getpixel((1, 16)), (0, 0, 0, 0))
        self.assertEqual(out.getpixel((16, 0)), (*colour('#2a1a0c'), 255))
        self.assertEqual(out.getpixel((16, 31)), (*colour('#2a1a0c'), 255))
        self.assertEqual(out.getpixel((16, 16)), (*colour('#e2d0a8'), 255))

    def test_new_pictures_keep_the_size_of_the_mods(self) -> None:
        for name in ('codex/panel', 'skills/window', 'codex/search', 'codex/tab', 'codex/slot'):
            picture = drawn(name, (18, 16))
            assert picture is not None
            self.assertEqual(picture.size, (18, 16))

    def test_the_search_box_is_only_a_line(self) -> None:
        out = underline((16, 16))
        self.assertEqual(out.getpixel((8, 8)), (0, 0, 0, 0))
        self.assertEqual(out.getpixel((8, 14)), (*colour('#684828'), 255))

    def test_other_pictures_are_left_to_recolouring(self) -> None:
        self.assertIsNone(drawn('compass/plank', (16, 16)))

    def test_every_metal_has_its_own_shape(self) -> None:
        self.assertEqual(coins().size, (48, 8))
        shades = {coin(metal).convert('L').tobytes() for metal in ('gold', 'silver', 'copper')}
        self.assertEqual(len(shades), 3)
        self.assertEqual(tablet().size, (16, 16))


if __name__ == '__main__':
    unittest.main()
